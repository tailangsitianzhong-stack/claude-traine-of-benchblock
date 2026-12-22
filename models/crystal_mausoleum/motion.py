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
                if b.startswith('fx_') or not c.a.rig.kids[b]: continue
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
