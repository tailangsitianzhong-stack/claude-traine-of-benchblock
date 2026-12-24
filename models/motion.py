"""霊廟の敵のアニメーション共通部品。姿勢を時間の関数で書き、bbanim.bake でキーフレームにする。

胴: lean=前傾 yaw=左向き roll=右肩が上がる向き。腕と武器は「胴 (ボスは胸) の向きを基準にした行列」で決め、武器は腕の角度を打ち消して指定の向きを保つ。
足: 前後の位置 fr/fl (前が -) から脚の角度を逆算し、低い方の足がいつも床に着くように全体の高さを合わせる。
"""
import math
import numpy as np
from bbgen import rot, euler
from bbanim import Rig, track, bake, ik, turn, unit, frac, around, depth, pose_at
T = track
I3 = np.eye(3)
def rx(a): return rot((a, 0, 0))
def ry(a): return rot((0, a, 0))
def rz(a): return rot((0, 0, a))
def num(v): return float(np.ravel(v)[0])
def ease(a, b, t): u = min(1, max(0, (t - a) / (b - a))); return u * u * (3 - 2 * u)
def bump(a, b, c, d, t): return ease(a, b, t) * (1 - ease(c, d, t))

def m2q(m):
    w = np.array([1 + m[0, 0] + m[1, 1] + m[2, 2], 1 + m[0, 0] - m[1, 1] - m[2, 2], 1 - m[0, 0] + m[1, 1] - m[2, 2], 1 - m[0, 0] - m[1, 1] + m[2, 2]]); k = int(w.argmax()); s = 2 * math.sqrt(w[k])
    a, b, c = m[2, 1] - m[1, 2], m[0, 2] - m[2, 0], m[1, 0] - m[0, 1]; p, q, r = m[0, 1] + m[1, 0], m[0, 2] + m[2, 0], m[1, 2] + m[2, 1]
    return np.array([(s * s / 4, a, b, c), (a, s * s / 4, p, q), (b, p, s * s / 4, r), (c, q, r, s * s / 4)][k]) / s
def q2m(q):
    w, x, y, z = q / np.linalg.norm(q)
    return np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])
def QT(*keys):
    """向き (行列) のキーを四元数でつなぐ。track と同じ印 (hit / lin) が使える"""
    out, prev = [], None
    for k in keys:
        q = m2q(k[1]); q = -q if prev is not None and q @ prev < 0 else q; prev = q; out.append((k[0], q, *k[2:]))
    f = track(*out); return lambda t: q2m(f(t))
def frame(a, b):
    """1列目が a、2列目が b (a に直角にそろえる) の行列"""
    a = unit(a); b = np.asarray(b, float); b = unit(b - a * (a @ b)); return np.stack([a, b, np.cross(a, b)], 1)

class Actor:
    """base: 腕の付いているボーン。weapons: ボーン -> (付いている腕, 長さの軸, 刃や面の軸) [どれもボーンのローカル座標]"""
    def __init__(self, M, base='body', weapons=None, hang=None):
        self.M, self.rig, self.base = M, Rig(M), base; self.B = M.bones; self.W0 = self.rig.world({}); self.weapons = weapons or {}; self.hang = hang or {}; self.legs = {}
        for n in ('right', 'left'):
            if f'{n}_leg' not in self.B or f'{n}_shin' in self.B: continue
            o = np.array(self.B[f'{n}_leg']['origin'], float); self.legs[n] = (o, np.array([[c['a'][i] if k >> i & 1 else c['z'][i] for i in range(3)] for c in M.cubes if c['bone'] == f'{n}_leg' for k in range(8)]) - o)
        self.two = {}                                                                     # ひじのある腕
        for n in ('right', 'left'):
            if f'{n}_forearm' in self.B:
                s = 1 if n == 'right' else -1; R0 = self.W0[base][0]; sh, el = self.W0[f'{n}_arm'][1], self.W0[f'{n}_forearm'][1]
                self.two[n] = dict(sh=sh, el=el, A0=self.rel(f'{n}_arm'), F0=self.rel(f'{n}_forearm'))
    def rel(self, b): return self.W0[self.base][0].T @ self.W0[b][0]
    def local(self, b): return rot(self.B[b]['rot'])
    def arm(self, n, d, tw=0):
        """片腕 (ひじなし) を向き d (x は外側が +) へ。tw: 腕の軸まわり"""
        s = 1 if n == 'right' else -1; return turn(np.array([0, -1., 0]), unit([d[0] * s, d[1], d[2]])) @ ry(tw * s)
    def aim(self, w, a, b):
        """武器 w の長さの軸を a、刃の軸を b に向ける行列"""
        _, u, v = self.weapons[w]; return frame(a, b) @ frame(u, v).T
    def rest(self, b): return self.rel(b)

BASE = dict(x=0, y=0, z=0, ryaw=0, lean=0, yaw=0, roll=0, hd=0, hy=0, hr=0, fr=0, fl=0, lr=0, ll=0, wind=0)
class Clip:
    """keys: BASE の名前 -> 関数。mats: ボーン -> 関数 (腕と武器は胴基準の行列、それ以外はローカル行列)。more(t, out, v): 仕上げ"""
    def __init__(self, act, name, length, loop=False, mats=None, more=None, solver=None, floor=True, **keys):
        self.a, self.name, self.L, self.loop, self.mats, self.more, self.keys, self.floor = act, name, length, loop, mats or {}, more, keys, floor; self.solver = solver; self.lag = None
        if act.hang: self.lag = self.springs()
    def val(self, t):
        v = dict(BASE)
        for k, f in self.keys.items(): v[k] = num(f(t))
        return v
    def springs(self, k=60, c=9):
        """布の遅れ: 胴の動きをばねで追う [前後, 向き, 傾き, 高さ]"""
        n = 240; dt = self.L / n; h = max(o['origin'][1] for o in self.a.B.values()) * .4; V = [self.val(i * dt) for i in range(n + 1)]
        top = np.array([[v['z'] - h * math.sin(math.radians(v['lean'])), v['yaw'] + v['ryaw'], v['roll'], v['y']] for v in V]); x = top[0].copy(); vel = np.zeros(4)
        for _ in range(3 if self.loop else 1):
            out = []
            for i in range(n + 1): vel += (k * (top[i] - x) - c * vel) * dt; x = x + vel * dt; out.append(x - top[i])
        out = np.array(out)
        if self.loop: out[-1] = out[0]
        return out if self.loop else out * np.array([1 - ease(.8, 1, i / n) for i in range(n + 1)])[:, None]
    def __call__(self, t):
        a, v = self.a, self.val(t); out = {}; self.v = v
        Rb = ry(v['yaw']) @ rx(-v['lean']) @ rz(v['roll'])
        if self.solver: self.solver(self, t, v, out)
        else:
            low = 0; th = {}
            if a.legs:
                low = 9
                for n, (o, P) in a.legs.items():
                    q = n[0]; f = v['f' + q] - (v['z'] if not v['ryaw'] else 0); f = math.degrees(math.asin(max(-.75, min(.75, -f / o[1])))); th[n] = f; R = rx(f); lift = v['l' + q]
                    out[f'{n}_leg'] = (R, (0, lift, 0), None); low = min(low, (P @ R.T)[:, 1].min() + o[1] + lift)
            out['root'] = (ry(v['ryaw']), (v['x'], v['y'] - low if self.floor else v['y'], v['z']), None); out['body'] = (Rb, None, None); self.th = th
        self.Rb = Rb; out.setdefault('head', (ry(v['hy']) @ rx(-v['hd']) @ rz(v['hr']), None, None)); arms = {}
        for b, f in self.mats.items():
            m = f(t)
            if b in a.weapons: continue
            if b.endswith('_arm') and b not in out: arms[b] = m; out[b] = (m, None, None)
            elif b not in out: out[b] = (m, None, None)
        self.arms = arms
        for w, (hand, _, _) in a.weapons.items():
            if w in self.mats: H = arms.get(hand, None); H = a.rel(hand) if H is None else H; out[w] = (H.T @ self.mats[w](t), None, None)
        if a.hang: self.cloth(t, v, out)
        if self.more: self.more(t, out, v)
        return out
    def cloth(self, t, v, out):
        k = t / self.L * 240; i = min(239, int(k)); g = self.lag[i] * (1 - k + i) + self.lag[i + 1] * (k - i); th = list(getattr(self, 'th', {}).values()) or [0]; rip = math.sin(2 * math.pi * t / self.L) * (1 if self.loop else 0)
        for b, (kind, gain) in self.a.hang.items():
            r = np.array(self.a.B[b]['rot'], float); trail = max(-24, min(24, -g[0] * gain)) - v['wind']; fall = max(0, g[3]) * gain * .8; y, z = max(-12, min(12, g[1] * .25)), max(-10, min(10, g[2] * .8)) - v['roll'] * .6
            if kind == 'front': x = max(r[0] + v['lean'] + trail + fall, r[0] + max(max(th), 0) * .85, r[0] + v['lean'] - 2)
            elif kind == 'back': x = min(r[0] + v['lean'] * .9 + trail - fall, r[0] + min(min(th), 0) * .85, r[0] + 2 + max(0, v['lean']))
            elif kind == 'side': x = v['lean'] * .9 + trail * .7; z += math.copysign(min(16, fall + abs(g[1]) * .12), r[2])
            else: x = r[0] + max(-9, min(9, trail)); y *= .3; z *= .3                      # free: 揺れるだけの物
            out[b] = (rot((x + rip, r[1] + y, r[2] + z + rip * .6)), None, None)

def swing(ph, a, L, st=.5):
    """歩きの足: 接地中は一定の速さで後ろへ、浮いている間に前へ"""
    def f(t): u = (t / L + ph) % 1; return -a + 2 * a * u / st if u < st else a - 2 * a * ease(st, 1, u)
    return f
def lift(ph, h, L, st=.5): return lambda t: h * math.sin(math.pi * max(0, (t / L + ph) % 1 - st) / (1 - st))
def wave(L, a=1, k=1, ph=0, c=0): return lambda t: c + a * math.sin(2 * math.pi * k * t / L + ph)

ANIMS = {}
def make(M, clips, tol=(1.5, .1, .03), fine=(.25, .6)):
    """fine: ゆっくりした動き (待機, 移動) をどれだけ細かく残すか。全部のクリップを焼き込み、床への沈みを調べる"""
    out = []; tot = 0
    for c in clips:
        k = fine[0] if c.name == 'idle' else fine[1] if c.loop else 1; an, cv = bake(c.a.rig, c.name, c.L, c.loop, c, M.uid, tol=tuple(k * v for v in tol)); out.append(an); ANIMS[c.name] = (c.L, cv, c); low = (9, 0, '')
        tot += sum(len(k[0]) for k in cv.values())
        for i in range(61):
            t = c.L * i / 60; W = c.a.rig.world(pose_at(cv, t))
            for b in M.bones:
                if b.startswith(('fx_', 'spark')) or not c.a.rig.kids[b]: continue
                p, h = c.a.rig.fast(W, [b]); y = float((p[:, 1] - np.abs(h[:, :, 1]).sum(1)).min())
                if y < low[0]: low = (y, t, b)
        if low[0] < -.35: print('   床より下 %.2f t=%.2f %s' % low)
        if c.loop:
            a, b = (c.a.rig.world(pose_at(cv, t)) for t in (0, c.L)); d = max((float(max(np.abs(a[n][0] - b[n][0]).max() * 10, np.abs(a[n][1] - b[n][1]).max())), n) for n in M.bones)
            if d[0] > .1: print('   つなぎ目のずれ', d)
        else:
            for t in (0, c.L):
                W = c.a.rig.world(pose_at(cv, t)); d = [(b, round(float(max(np.abs(W[b][0] - c.a.W0[b][0]).max() * 10, np.abs(W[b][1] - c.a.W0[b][1]).max())), 2)) for b in M.bones if not b.startswith('fx_')]; d = [x for x in d if x[1] > .15]
                if d: print('   静止姿勢とのずれ t=%.2f' % t, d)
    print('キー合計', tot); return out

def rise(M, b, K, at, on, off, t, over=.18, xz=None):
    """床から突き出す結晶: on で一気に伸び、off で沈む。at: 出る場所"""
    o = np.array(M.bones[b]['origin']); up = ease(on, on + .09, t); g = up * (1 + over * math.sin(math.pi * ease(on + .05, on + .3, t)) * (1 - ease(on + .05, on + .3, t))) * (1 - ease(off, off + .3, t)); s = K * max(0, g)
    return (I3, np.array(at, float) - o, np.array([K * (xz or 1) if s > 1e-3 else 0, s, K * (xz or 1) if s > 1e-3 else 0]))

# ================================================================ ボス: ひじ・ひざ・足首のある人型
BD = dict(px=0, py=0, pz=0, bl=.3, fxr=0, fxl=0, tr=0, tl=0, sr=0, sl=0, wl=0, wf=0, hw=0, hip=.45, cr=1, ht=1, gx=0)
class Lord:
    """2関節の腕と脚を逆算で解く。手の位置は胸基準 (静止時の座標からのずれではなく絶対値)、hw=1 で世界基準 (反対の手は hl=1)。main: 武器を持つ腕 (rh がその手、lh が反対の手)。wl=1 で左手が斧の柄 (右手から LX + gx) を握る"""
    LX = -14; FOOT = (13, 10)                                                             # 足首からつま先 / かかとまでの長さ
    def __init__(self, M, weapon='axe', axes=((1, 0, 0), (0, -1, 0)), pulse=('crown', 'heart'), hang=None, main='right', tips=None):
        """tips: 腕ごとの手の位置 (回す前の座標)。なければ武器の原点とその左右対称"""
        self.main, self.off = main, 'left' if main == 'right' else 'right'; self.w, self.pulse = weapon, pulse; self.M = M; self.A = A = Actor(M, base='chest', weapons={weapon: (f'{main}_forearm', *axes)}, hang=hang or dict(cloth_front=('front', .5), cloth_back=('back', .5), cloth_right=('side', .5), cloth_left=('side', .5)))
        W = A.W0; self.cp = np.array(M.bones['chest']['origin'], float); self.bp = np.array(M.bones['body']['origin'], float); H = np.array(M.bones[weapon]['origin'], float) * [1 if main == 'right' else -1, 1, 1]; self.arm = {}; self.leg = {}; self.short = 0
        for s, n in ((1, 'right'), (-1, 'left')):
            q = A.two[n]; f0 = W[f'{n}_forearm'][0]; hand = q['el'] + f0 @ (np.array((tips or {}).get(n, H * [s, 1, 1]), float) - M.bones[f'{n}_forearm']['origin']); u = unit(hand - q['sh'])
            self.arm[n] = dict(q, hand=hand, L1=np.linalg.norm(q['el'] - q['sh']), L2=np.linalg.norm(hand - q['el']), a0=unit(q['el'] - q['sh']), f0=unit(hand - q['el']), pole=unit((q['el'] - q['sh']) - u * ((q['el'] - q['sh']) @ u)))
            if f'{n}_leg' not in M.bones or f'{n}_shin' not in M.bones: continue                                        # 足のない (浮いている) 敵
            hip, kn, an = W[f'{n}_leg'][1], W[f'{n}_shin'][1], W[f'{n}_foot'][1]
            self.leg[n] = dict(hip=hip, L1=np.linalg.norm(kn - hip), L2=np.linalg.norm(an - kn), an=an, S0=W[f'{n}_shin'][0], T0=W[f'{n}_leg'][0], F0=I3 if np.abs(W[f'{n}_foot'][0] - I3).max() < .02 else W[f'{n}_foot'][0], d0=unit(kn - hip), e0=unit(an - kn), s=s, D=np.linalg.norm(an - hip), pole=unit((kn - hip) - unit(an - hip) * ((kn - hip) @ unit(an - hip))))
        self.AX = A.rest(weapon)
    def clip(self, name, L, loop=False, axe=None, rh=None, lh=None, rp=None, lp=None, more=None, grip=None, **k):
        """grip(t): wl=1 のとき反対の手が握る場所 (武器のローカル座標、武器の手から)"""
        c = Clip.__new__(Clip); self.cur = c; R, Q = self.arm[self.main], self.arm[self.off]
        for f, d in BD.items(): BASE.setdefault(f, d)
        c.hands = (axe or (lambda t: self.AX), rh or (lambda t: R['hand']), lh or (lambda t: Q['hand']), rp or (lambda t: R['pole']), lp or (lambda t: Q['pole'])); c.grip = grip; Clip.__init__(c, self.A, name, L, loop, more=more, solver=self.solve, **k); return c
    def solve(self, c, t, v, out):
        a, b = v['bl'], 1 - v['bl']; pos = np.array([v['px'], v['py'], v['pz']])
        B = ry(v['yaw'] * a) @ rx(-v['lean'] * a) @ rz(v['roll'] * a); Rc = ry(v['yaw']) @ rx(-v['lean']) @ rz(v['roll']); O = self.bp + pos; Oc = O + B @ (self.cp - self.bp); w = lambda p: Oc + Rc @ (np.asarray(p, float) - self.cp)
        out['body'] = (B, pos, None); out['chest'] = (B.T @ Rc, None, None); [out.__setitem__(b, (I3, None, np.ones(3) * v[k])) for b, k in zip(self.pulse, ('cr', 'ht'))]
        axe, rh, lh, rp, lp = [f(t) for f in c.hands]; X = Rc @ axe * (1 - v['wf']) + axe * v['wf']; u_, _, vt = np.linalg.svd(X); X = u_ @ vt; hands = {}
        g = w(rh) * (1 - v['hw']) + np.asarray(rh) * v['hw']; hands[self.main] = g; hl = v.get('hl', 0); free = w(lh) * (1 - hl) + np.asarray(lh) * hl; hands[self.off] = free * (1 - v['wl']) + (g + X @ (c.grip(t) if getattr(c, 'grip', None) else np.array(self.A.weapons[self.w][1], float) * (self.LX + v['gx']))) * v['wl']; self.dbg = dict(hand=g, X=X)
        for n, q in self.arm.items():
            sh = w(q['sh']); P = Rc @ np.asarray(rp if n == self.main else lp, float); el, short = ik(sh, hands[n], q['L1'], q['L2'], P)
            if short > self.short: self.short = short; self.at = (c.name, round(t, 2), n)
            Aa = turn(q['a0'], Rc.T @ unit(el - sh)) @ q['A0']; Fa = turn(q['f0'], Rc.T @ unit(hands[n] - el)) @ q['F0']
            out[f'{n}_arm'] = (Aa, None, None); out[f'{n}_forearm'] = (Aa.T @ Fa, None, None)
            if n == self.main: out[self.w] = ((Rc @ Fa).T @ X, None, None)
        hp = ry(v['yaw'] * a * v['hip']); th = {}
        for n, q in self.leg.items():
            k = n[0]; hip = hp @ (q['hip'] * [1, 0, 1]) + [0, q['hip'][1], 0] + pos; tip = v['t' + k]; Ft = ry(v['fx' + k]) @ rx(-tip) if q['F0'] is I3 else ry(v['fx' + k]) @ q['F0'] @ rx(-tip)
            an = q['an'] + [v['s' + k], v['l' + k] + (self.FOOT[0] if tip > 0 else -self.FOOT[1]) * math.sin(math.radians(tip)) * .85, v['f' + k]]
            m = min(1, abs(q['D'] - np.linalg.norm(an - hip)) / 1.5); kn, short = ik(hip, an, q['L1'], q['L2'], hp @ (q['pole'] * (1 - m) + np.array([.35 * q['s'], 0, -1.]) * m))
            if short > self.short: self.short = short; self.at = (c.name, round(t, 2), n + '_leg')
            Tm = turn(q['d0'], unit(kn - hip)) @ q['T0']; Sm = turn(q['e0'], unit(an - kn)) @ q['S0']; d = unit(kn - hip); r0 = q['d0']; th[n] = math.degrees(math.atan2(-d[2], -d[1]) - math.atan2(-r0[2], -r0[1]))
            out[f'{n}_leg'] = (Tm, hip - q['hip'], None); out[f'{n}_shin'] = (Tm.T @ Sm, None, None); out[f'{n}_foot'] = (Sm.T @ Ft, None, None)
        c.th = th

