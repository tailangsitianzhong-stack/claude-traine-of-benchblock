"""ボスのアニメーション。剣・胴・足の動きを決め、腕と脚は逆算 (IK) で求める。

胴の角度: lean=前傾 yaw=左向き roll。剣の角度: p=0 で真下、90 で水平、az=切っ先の向き (0=前, +=左)、tw=柄の軸まわり。
剣の位置 G は右手の握り (柄の y=43.5) の場所。world は地面基準、local は胴の向きに付いて動く座標 (胴の軸 (0,40,0) 基準、足した値で書く)。
"""
import glob, hashlib, math, multiprocessing, os, pickle, sys, tempfile
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bbgen import rot, euler, rnd
from bbanim import Rig, track, bake, ik, turn, unit, frac, around, depth, smooth_path

LENGTH = dict(idle=3.0, move=1.6, slash=1.8, slam=2.2, summon=2.4, hurt=0.5)
GY, GZ, GL = 43.5, -21.0, 52.5                                                          # 握りの高さと前後、左手の柄の位置
D = dict(pos=(0, 0, 0), lean=0, yaw=0, roll=0, hd=0, hy=0, hr=0, Gw=(0, GY, GZ), Gb=(0, GY, GZ), wb=0, az=0, p=0, tw=0,
         gr=GY, gl=GL, wr=0, wl=0, fr=(14, 40, -12), fl=(-14, 40, -12), ur=(0, 1, 0), ul=(0, 1, 0), pr=None, pl=None,
         footr=(0, 0), footl=(0, 0), liftr=0, liftl=0, turnr=0, turnl=0, tipr=0, tipl=0, hip=.5, cape=0, glow=0, xr=0, xl=0, phr=0, phl=0, tab=None, spread=.25)

class Boss:
    def __init__(self, M, B):
        self.M, self.B, self.rig = M, B, Rig(M); b = M.bones; W = self.rig.world({}); self.rest = W
        self.arm = {}
        for s, n in ((1, 'right'), (-1, 'left')):
            sh, el = W[f'{n}_arm'][1], W[f'{n}_forearm'][1]; ln = B.arms[n][1]; hand = np.array(B.RH if s > 0 else B.LH, float)
            u = unit(hand - sh); self.arm[n] = dict(sh=np.array(b[f'{n}_arm']['origin'], float), L1=np.linalg.norm(el - sh), L2=ln, pole=unit((el - sh) - np.dot(el - sh, u) * u),
                A0=W[f'{n}_arm'][0], F0=W[f'{n}_forearm'][0], d0=unit(el - sh), P0=W[f'{n}_pauldron'][0])
        self.pivot = np.array(b['body']['origin'], float); self.short = 0
        self.leg = {}
        for s, n in ((1, 'right'), (-1, 'left')):
            hip, knee = W[f'{n}_leg'][1], W[f'{n}_shin'][1]
            an = W[f'{n}_foot'][1]
            self.leg[n] = dict(hip=hip, L1=np.linalg.norm(knee - hip), L2=np.linalg.norm(an - knee), ankle=an, S0=W[f'{n}_shin'][0], T0=W[f'{n}_leg'][0], d0=unit(knee - hip), out=np.array([s, 0, 0.]), s=s,
                pts=np.array([[c['a'][i] if k >> i & 1 else c['z'][i] for i in range(3)] for c in self.rig.kids[f'{n}_foot'] for k in range(8)]) - self.M.bones[f'{n}_foot']['origin'])
            self.leg[n]['low'] = (self.leg[n]['pts'] @ self.leg[n]['S0'].T)[:, 1].min() + an[1]
    def solve(self, v):
        """v: 上の D の値 -> ボーンごとの (回転行列, 位置, 拡大)"""
        out = {}; g = lambda k: np.asarray(v[k], float); f = lambda k: float(np.ravel(v[k])[0])
        Rb = rot((0, f('yaw'), 0)) @ rot((-f('lean'), 0, 0)) @ rot((0, 0, f('roll'))); pos = g('pos'); O = self.pivot + pos
        tw = lambda q: O + Rb @ (np.asarray(q, float) - self.pivot)                       # 胴の座標 -> 世界
        out['body'] = (Rb, pos, None)
        out['head'] = (rot((0, f('hy'), 0)) @ rot((-f('hd'), 0, 0)) @ rot((0, 0, f('hr'))), None, None)
        w = f('wb'); G = g('Gw') * (1 - w) + tw(g('Gb')) * w
        S = rot((0, f('az'), 0)) @ rot((f('p'), 0, 0)) @ rot((0, f('tw'), 0)); out['greatsword'] = (S, G - np.array(self.M.bones['greatsword']['origin']), None)
        self.info = dict(G=G, S=S)
        for n, a in self.arm.items():
            q = n[0]; k = f('w' + q); grip = G + S @ np.array([f('x' + q), f('g' + q) - GY, 0]); hand = grip * (1 - k) + tw(g('f' + q)) * k
            u = unit(S[:, 1] * (1 - k) + Rb @ g('u' + q) * k); sh = tw(a['sh'])
            pole = a['pole'] if v['p' + q] is None else g('p' + q)
            if f('ph' + q): pole = Rb.T @ around(unit(hand - sh), math.radians(f('ph' + q))) @ Rb @ (pole - np.dot(pole, Rb.T @ unit(hand - sh)) * (Rb.T @ unit(hand - sh)))
            el, short = ik(sh, hand, a['L1'], a['L2'], Rb @ pole); self.short = max(self.short, short)
            A = turn(a['d0'], Rb.T @ unit(el - sh)) @ a['A0']                              # 胴から見た上腕
            Fw = turn(np.array([0, -1., 0]), unit(hand - el)); l = Fw.T @ u; Fw = Fw @ rot((0, math.degrees(math.atan2(-l[0], -l[2])), 0))
            self.info[n] = dict(W=(Fw, el), grip=math.degrees(math.acos(abs(float(np.dot(unit(hand - el), u))))), gap=np.linalg.norm(hand - grip), hand=hand)
            out[f'{n}_arm'] = (A, None, None); out[f'{n}_forearm'] = ((Rb @ A).T @ Fw, None, None)
            out[f'{n}_pauldron'] = (frac(A @ a['A0'].T, .32) @ a['P0'], None, None)          # 肩当ては腕に半分ついていく
        hipR = rot((0, f('yaw') * f('hip'), 0)); thigh = 0
        for n, l in self.leg.items():
            q = n[0]; hip = hipR @ l['hip'] * [1, 0, 1] + [0, l['hip'][1], 0] + pos
            Ft = rot((0, f('turn' + q), 0)) @ l['S0'] @ rot((-f('tip' + q), 0, 0))              # 足: tip=かかとを上げる角度。いちばん低い角が地面 (+lift) に来る高さにする
            an = l['ankle'] * [1, 0, 1] + [g('foot' + q)[0], l['low'] + f('lift' + q) - (l['pts'] @ Ft.T)[:, 1].min(), g('foot' + q)[1]]
            d = np.linalg.norm(an - hip); bend = min(1, max(0, (l['L1'] + l['L2'] - d) / 1.2))
            kn, sh = ik(hip, an, l['L1'], l['L2'], hipR @ (l['out'] * (1 - (1 - f('spread')) * bend) + [0, 0, -1.6 * bend])); u = unit(kn - an); fr = Ft[:, 2] - np.dot(Ft[:, 2], u) * u
            Sh = np.column_stack([np.cross(u, unit(fr)), u, unit(fr)]); self.info['foot' + q] = (sh, an)
            T = turn(l['d0'], unit(kn - hip)) @ l['T0']
            out[f'{n}_leg'] = (T, hip - l['hip'], None); out[f'{n}_shin'] = (T.T @ Sh, None, None); out[f'{n}_foot'] = (Sh.T @ Ft, None, None); self.short = max(self.short, sh)
            fwd = turn(l['d0'], Rb.T @ unit(kn - hip)); out[f'{n}_tasset'] = (frac(fwd, .8) @ self.rig_rot(f'{n}_tasset'), None, None)
            t = Rb.T @ unit(kn - hip); thigh = max(thigh, math.degrees(math.atan2(-t[2], -t[1])))
        out['tabard_front'] = (rot((0, -f('yaw') * (1 - f('hip')), 0)) @ rot((3 + min(48, max(0, f('lean'), thigh * .9)) if v['tab'] is None else f('tab'), 0, 0)), None, None)
        return out
    def rig_rot(self, n): return rot(self.M.bones[n]['rot'])

def ease(a, b, t): u = min(1, max(0, (t - a) / (b - a))); return u * u * (3 - 2 * u)

class Clip:
    """1つのアニメーション。keys に D の名前 -> track か関数を入れる。fx は t -> 演出ボーンの (位置, 拡大)。"""
    def __init__(self, boss, name, loop=False, fx=None, **keys):
        self.boss, self.name, self.loop, self.L, self.fx = boss, name, loop, LENGTH[name], fx or (lambda t: {}); self.keys = keys
        self.cape = self.swing(); self.hold = {}
        for i in range(400):                                                             # 隠れている間の位置と向き = 現れる瞬間の値
            for b, q in self.fx(self.L * i / 400).items(): self.hold.setdefault(b, q)
        self.auto = {}; self.settle()
    def val(self, t):
        v = dict(D)
        for k, tr in self.keys.items(): v[k] = tr(t)
        for k, tr in getattr(self, 'auto', {}).items(): v[k] = tr(t)
        return v
    def settle(self):
        """ひじ・前垂れ・マントの角度を、めり込みが最小で動きが滑らかな値に決める"""
        rig = self.boss.rig; n = int(round(self.L * 30)); ts = [self.L * i / n for i in range(n + 1)]
        W = lambda t: rig.world({b: ((np.array(euler(x[0])) - rig.B[b]['rot']) if x[0] is not None else np.zeros(3), x[1] if x[1] is not None else np.zeros(3), np.ones(3)) for b, x in self(t).items() if not b.startswith('fx_')})
        def pick(key, cand, bones, block, pen, jump, end=None, extra=None):
            cost = np.zeros((n + 1, len(cand)))
            for i, t in enumerate(ts):
                for j, c in enumerate(cand):
                    self.auto[key] = lambda t, c=c: c
                    if key[:2] == 'ph' and j: self.boss.solve(self.val(t)); w = {bones[0]: self.boss.info[bones[0].split('_')[0]]['W']}   # 動くのは前腕だけ
                    else: w = W(t)
                    if j == 0: still = rig.fast(w, block)
                    d = np.maximum(0, depth(rig.fast(w, bones), still) - .3)
                    cost[i, j] = (d ** 1.5).sum() + pen(c) + (extra() if extra else 0)
            path = [cand[j] for j in smooth_path(cost, cand, jump, self.loop, None if end is None else cand.index(end))]; q = np.array(path, float)
            if key[:2] == 'ph': q = np.degrees(np.unwrap(np.radians(q)))
            if self.loop: q[-1] = q[0]
            for _ in range(2):                                                            # 段差をならす
                e = np.concatenate([[q[-2]], q, [q[1]]]) if self.loop else np.concatenate([[q[0]], q, [q[-1]]]); m = (e[:-2] + 2 * e[1:-1] + e[2:]) / 4
                q = m if self.loop else np.concatenate([[q[0]], m[1:-1], [q[-1]]])
            self.auto[key] = track(*zip(ts, q))
        legs = [f'{a}_{b}' for a in ('right', 'left') for b in ('leg', 'shin', 'foot')]
        if self.name != 'idle':
            ang = list(range(-180, 180, 15)); wrap = lambda a, b: ((abs((a - b + 180) % 360 - 180)) / 15) ** 2 * 1.6
            for a, o in (('left', 'right'), ('right', 'left')):
                pick('ph' + a[0], ang, [f'{a}_forearm'], ['body', 'head', 'right_tasset', 'left_tasset', 'right_leg', 'left_leg', f'{o}_forearm', f'{o}_pauldron', 'cape_upper', 'cape_lower'], lambda c: abs(c) * .012, wrap, None if self.loop else 0,
                     lambda a=a: max(0, 62 - self.boss.info[a]['grip']) * .3)
        lim = list(range(0, 52, 3)); step = lambda a, b: (abs(a - b) / 3) ** 2 * .25
        pick('tab', [3] + lim[2:], ['tabard_front'], legs + ['greatsword'], lambda c: c * .02, step, None if self.loop else 3)
        if self.name != 'idle': base = self.keys.get('cape', lambda t: 0); pick('more', [0] + lim[1:], ['cape_upper', 'cape_lower'], legs + ['right_forearm', 'left_forearm', 'right_pauldron', 'left_pauldron', 'greatsword'], lambda c: c * .04, step, None if self.loop else 0)
    def swing(self):
        """マントと前垂れの遅れ: 胴の動きをばねで追いかける。[前後, 向き, 傾き]"""
        n = 240; dt = self.L / n; f = lambda v, k: float(np.ravel(v[k])[0]); V = [self.val(i * dt) for i in range(n + 1)]
        top = np.array([[f(v, 'pos') * 0 + np.ravel(v['pos'])[2] - 31 * math.sin(math.radians(f(v, 'lean'))), f(v, 'yaw'), f(v, 'roll'), np.ravel(v['pos'])[1]] for v in V])
        x = top[0].copy(); vel = np.zeros(4); out = []
        for rnd_ in range(3 if self.loop else 1):
            out = []
            for i in range(n + 1):
                vel += (55 * (top[i] - x) - 9 * vel) * dt; x = x + vel * dt; out.append(x - top[i])
        out = np.array(out)
        if not self.loop: out *= np.array([1 - ease(.86, 1, i / n) for i in range(n + 1)])[:, None]
        return out
    def __call__(self, t):
        v = self.val(t); out = self.boss.solve(v); k = t / self.L * 240; i = min(239, int(k)); lag = self.cape[i] * (1 - k + i) + self.cape[i + 1] * (k - i)
        lean = float(np.ravel(v['lean'])[0]); back = float(np.ravel(v['cape'])[0]) + float(np.ravel(v.get('more', 0))[0])
        flare = max(-3, min(22, lag[0] * 1.2 + max(0, lag[3]) * 1.4)) + back; yaw = max(-14, min(14, lag[1] * .3)); roll = max(-8, min(8, lag[2]))
        ripple = math.sin(2 * math.pi * t / self.L * (1 if self.loop else 2)) * (1.2 if self.loop else 0)
        out['cape_upper'] = (rot((-4 + min(0, lean) - .35 * max(0, flare), yaw, roll)), None, None)
        out['cape_lower'] = (rot((-3 + .7 * max(0, lean) - .8 * max(-3, flare) + ripple, yaw * .8, roll * .6 + ripple * .6)), None, None)
        F = self.fx(t)
        for b in self.boss.B.FXK:
            p, s = F.get(b, (None, 0)); K = self.boss.B.FXK[b]
            if b in self.hold and p is None: p = self.hold[b][0]
            out[b] = (F.get(b + '/rot', self.hold.get(b + '/rot')), None if p is None else np.array(p, float) - self.boss.B.FXO, np.ones(3) * np.array(s, float) * K)
        if self.name == 'summon':
            for b, sc in self.boss.B.GLOW.items(): out[b] = (None, None, np.ones(3) * (1 + (sc - 1) * float(np.ravel(v['glow'])[0])))
        return out

T = track
def clips(B, only=None):
    out = []
    def add(name, *a, **k):
        if only in (None, name): out.append(Clip(B, name, *a, **k))
    # ------------------------------------------------------------ 待機: 剣は地面に刺さったまま、重い呼吸
    w = lambda t, ph=0: math.sin(2 * math.pi * (t / 3.0) + ph)
    add('idle', True, pos=lambda t: (0, -.55 + .45 * w(t, 1.57), 0), lean=lambda t: .9 * w(t, .3), hd=lambda t: 1.5 + 1.8 * w(t, -.5), hy=lambda t: 2.5 * w(t, .9),
                    cape=lambda t: 1.5 + 1.5 * w(t, -.9))
    # ------------------------------------------------------------ 移動: 大剣を右後ろへ引きずって重く歩く
    c = lambda t, k=1, ph=0: math.sin(2 * math.pi * k * t / 1.6 + ph)
    def foot(ph):
        def f(t):
            u = (t / 1.6 + ph) % 1
            return (0, -12 + 24 * u / .6) if u < .6 else (0, 12 - 24 * ease(.6, 1, u))
        return f
    def lift(ph): return lambda t: 6.5 * math.sin(math.pi * max(0, ((t / 1.6 + ph) % 1) - .6) / .4) ** 1.3 if (t / 1.6 + ph) % 1 > .6 else 0
    def tip(ph): return lambda t: 22 * ease(.45, .62, (t / 1.6 + ph) % 1) * (1 - ease(.62, .92, (t / 1.6 + ph) % 1)) - 7 * ease(.85, .97, (t / 1.6 + ph) % 1) - 7 * (1 - ease(0, .06, (t / 1.6 + ph) % 1))
    add('move', True, pos=lambda t: (1.2 * c(t, 1, 0), -3.6 + .9 * c(t, 2, .4), 0), lean=lambda t: 7 + 1.2 * c(t, 2, 1), yaw=lambda t: 6 * c(t, 1, 1.2), roll=lambda t: -2 * c(t, 1, 0),
                    hd=lambda t: -3 + 1.2 * c(t, 2, 2), hy=lambda t: -5 * c(t, 1, 1.2), footr=foot(0), footl=foot(.5), liftr=lift(0), liftl=lift(.5), tipr=tip(0), tipl=tip(.5), hip=lambda t: .6,
                    wb=lambda t: 1, Gb=lambda t: (24.5, 35.5 + .5 * c(t, 1), -11 - 1.5 * c(t, 1, 1.2)), az=lambda t: -169 + 2 * c(t, 1, 1), p=lambda t: 45 + 1.0 * c(t, 2, 1), tw=lambda t: 90,
                    pr=lambda t: (.55, .1, 1), wl=lambda t: 1, fl=lambda t: (-23, 36 + 1.5 * c(t, 2), -9 - 9 * c(t, 1, 1.2)), ul=lambda t: (.25, .35, -1), pl=lambda t: (-.7, 0, 1),
                    cape=lambda t: 13 + 3 * c(t, 2, .5))
    # ------------------------------------------------------------ 斬り: 両手で引き抜き、右後ろへ溜めて、左後ろまで振り抜く
    add('slash',
        yaw=T((0, 0), (.16, -8), (.5, -46), (.6, -50), (.76, 10, 'lin'), (.92, 48), (1.14, 52), (1.52, 4), (1.66, 0), (1.8, 0)),
        lean=T((0, 0), (.16, -3), (.5, -5), (.6, -6), (.76, 13), (.95, 9), (1.15, 5), (1.5, 6), (1.62, 9), (1.8, 0)),
        roll=T((0, 0), (.5, -5), (.62, -5), (.8, 5), (1.1, 3), (1.6, 0), (1.8, 0)),
        pos=T((0, (0, 0, 0)), (.16, (0, -1.5, 0)), (.5, (3, -5, 3)), (.62, (3, -5.5, 3)), (.78, (-1, -6.5, -5)), (1.0, (-2, -6, -5)), (1.45, (-.5, -3, -2)), (1.62, (0, -4, 0)), (1.8, (0, 0, 0))),
        hy=T((0, 0), (.5, 32), (.62, 34), (.8, -4), (1.0, -24), (1.5, -4), (1.8, 0)), hd=T((0, 0), (.5, 2), (.76, -6), (1.1, 0), (1.62, 8), (1.8, 0)),
        wb=T((0, 0), (.1, 0), (.36, 1), (1.12, 1), (1.5, 0), (1.8, 0)),
        Gw=T((0, (0, GY, GZ)), (.12, (0, 49, GZ)), (.36, (3, 56, -28)), (1.2, (-4, 52, -32)), (1.36, (-1, 55, -31)), (1.5, (0, 58, GZ)), (1.61, (0, GY - 1, GZ), 'hit'), (1.8, (0, GY, GZ))),
        Gb=T((0, (3, 52, -25)), (.24, (5, 53, -29)), (.38, (9, 54, -26)), (.52, (12, 54, -23)), (.62, (12, 54, -23)), (.76, (2, 50, -30)), (.92, (-5, 51, -29)), (1.12, (-5, 52, -29)), (1.4, (0, 53, -32))),
        gl=T((0, GL), (.12, GL), (.3, 54.7), (1.42, 54.7), (1.55, GL), (1.8, GL)),
        az=T((0, 0), (.1, -4), (.3, -58), (.5, -122), (.61, -130), (.76, -8, 'lin'), (.88, 86), (1.04, 112), (1.13, 110), (1.26, 58), (1.4, 14), (1.5, 0), (1.8, 0)),
        p=T((0, 0), (.1, 6), (.3, 66), (.5, 103), (.61, 104), (.75, 66), (.9, 84), (1.06, 98), (1.14, 95), (1.26, 62), (1.4, 20), (1.5, 0), (1.8, 0)),
        footr=T((0, (0, 0)), (.18, (0, 0)), (.42, (3, 6)), (1.2, (3, 6)), (1.5, (0, 0)), (1.8, (0, 0))), liftr=T((0, 0), (.18, 0), (.3, 3), (.42, 0), (1.2, 0), (1.35, 3), (1.5, 0), (1.8, 0)),
        footl=T((0, (0, 0)), (.56, (0, 0)), (.74, (-3, -11)), (1.36, (-3, -11)), (1.6, (0, 0)), (1.8, (0, 0))), liftl=T((0, 0), (.56, 0), (.65, 4), (.74, 0), (1.36, 0), (1.48, 3), (1.6, 0), (1.8, 0)),
        pr=T((0, B.arm['right']['pole']), (.3, (1, -.3, .6)), (.6, (1, -.1, .7)), (.8, (1, .3, .2)), (1.1, (1, .5, 0)), (1.45, (1, -.2, .5)), (1.62, B.arm['right']['pole']), (1.8, B.arm['right']['pole'])),
        pl=T((0, B.arm['left']['pole']), (.3, (-1, -.3, .3)), (.6, (-.8, -.8, -.1)), (.8, (-1, -.5, .3)), (1.1, (-1, -.7, .5)), (1.45, (-1, -.3, .5)), (1.62, B.arm['left']['pole']), (1.8, B.arm['left']['pole'])))
    # ------------------------------------------------------------ 叩きつけ: 剣を刺す -> 両手を高く -> 柄頭へ振り下ろし、剣を打ち込んで大地を割る
    HIT = .98; TOP = 62 - GY
    def slam_fx(t):
        F = {}
        k = ease(HIT - .01, HIT + .1, t); fade = 1 - ease(1.72, 2.02, t)
        pulse = 1
        if k * fade > .001: F['fx_cracks'] = ((0, 0, GZ), (k * pulse, fade * (1 + .5 * (1 - ease(HIT, 1.3, t))), k * pulse))
        for i in range(6):
            a = 2 * math.pi * (i + .3 * rnd(i, 2)) / 6; u = t - HIT; life = .5 + .28 * rnd(i, 9); vy = 100 + 70 * rnd(i, 4); sp = 32 + 26 * rnd(i, 6)
            if -.02 < u < life + .25:
                x = max(0, min(u, life)); y = max(1.5, vy * x - vy / life * x * x + 1.5)
                F[f'fx_rock_{i}'] = ((math.cos(a) * (8 + sp * x), y, GZ + math.sin(a) * (8 + sp * x)), ease(-.02, .04, u) * (1 - ease(life + .05, life + .25, u))); F[f'fx_rock_{i}/rot'] = rot((x * 260 * (1 if i % 2 else -1), x * 140, 0))
        return F
    pole = lambda n: B.arm[n]['pole']; side = {}
    for s, n, q in ((1, 'right', 'r'), (-1, 'left', 'l')):
        g0 = GY if s > 0 else GL
        side['f' + q] = T((0, (4 * s, 66, GZ - 2)), (.46, (9 * s, 60, GZ - 4)), (.6, (13 * s, 88, -23)), (.74, (9 * s, 102, -15)), (.88, (8.5 * s, 104, -12)), (HIT - .04, (9 * s, 88, -34)), (2.2, (9 * s, 88, -34)))
        side['w' + q] = T((0, 0), (.44, 0), (.54, 1), (.88, 1), (HIT, 0, 'hit'), (2.2, 0))
        side['g' + q] = T((0, g0), (.44, g0), (.56, 66), (.9, 66.5), (HIT, 65), (1.38, 65), (1.56, g0), (2.2, g0))
        side['x' + q] = T((0, 0), (.4, 0), (.5, 7 * s), (.9, 3.8 * s), (1.36, 3.8 * s), (1.46, 8.5 * s), (1.54, 8.5 * s), (1.66, 0), (2.2, 0))
        side['u' + q] = lambda t, s=s: (-.35 * s, 1, .25)
        side['p' + q] = T((0, pole(n)), (.44, pole(n)), (.6, (s, .1, -.1)), (.88, (s, .2, -.2)), (HIT, (s, .3, .3)), (1.4, (s, .2, .3)), (1.7, (s, -.2, .5)), (2.0, pole(n)), (2.2, pole(n)))
    add('slam', fx=slam_fx, **side, spread=lambda t: .7,
        Gw=T((0, (0, GY, GZ)), (.06, (0, GY, GZ)), (.26, (0, 55, GZ)), (.38, (0, 40.5, GZ), 'hit'), (HIT - .015, (0, 40.5, GZ)), (HIT + .035, (0, 31, GZ), 'hit'), (1.6, (0, 31, GZ)), (1.98, (0, GY, GZ)), (2.2, (0, GY, GZ))),
        lean=T((0, 0), (.24, -6), (.38, 12, 'hit'), (.48, 9), (.74, -13), (.88, -16), (HIT, 27, 'hit'), (1.1, 30), (1.5, 26), (1.95, 5), (2.2, 0)),
        pos=T((0, (0, 0, 0)), (.24, (0, -.5, 0)), (.38, (0, -4, 1)), (.5, (0, -3.5, 1)), (.74, (0, -.7, 0)), (.88, (0, -.7, 0)), (HIT, (0, -8, 9)), (1.08, (0, -9.5, 9.5)), (1.5, (0, -9, 9)), (1.95, (0, -1.5, 1)), (2.2, (0, 0, 0))),
        hd=T((0, 0), (.24, 0), (.38, 8), (.74, -10), (.88, -12), (HIT, 4), (1.1, 6), (1.5, 2), (1.95, 0), (2.2, 0)),
        footr=T((0, (0, 0)), (.46, (0, 0)), (.66, (5, 2)), (1.66, (5, 2)), (1.86, (0, 0)), (2.2, (0, 0))), liftr=T((0, 0), (.46, 0), (.56, 2.5), (.66, 0), (1.66, 0), (1.76, 2), (1.86, 0), (2.2, 0)),
        footl=T((0, (0, 0)), (.6, (0, 0)), (.8, (-5, 0)), (1.8, (-5, 0)), (2.0, (0, 0)), (2.2, (0, 0))), liftl=T((0, 0), (.6, 0), (.7, 2.5), (.8, 0), (1.8, 0), (1.9, 2), (2.0, 0), (2.2, 0)))
    # ------------------------------------------------------------ 召喚: 剣を掲げ、自分の中央へ突き刺し、うつむくと鎧が緑に光って兵が現れる
    def summon_fx(t):
        F = {}; k = ease(.6, .82, t); f = 1 - ease(1.98, 2.24, t); on = k * f
        if on > .001:
            F['fx_aura'] = ((0, 0, 0), (on, max(.05, on), on)); F['fx_aura/rot'] = rot((0, 40 * t, 0))
            b = ease(.74, 1.0, t) * f; F['fx_beams'] = ((0, 0, 0), (min(1, b * 3) if b > 0 else 0, max(.001, b), min(1, b * 3) if b > 0 else 0))
        for s, n in ((1, 'r'), (-1, 'l')):
            a = .98 + (.08 if s < 0 else 0); up = ease(a, a + .34, t); f2 = 1 - ease(2.12, 2.34, t)
            if up * f2 > .001: F['fx_minion_' + n] = ((40 * s, 0, -12), (ease(a, a + .12, t), up * f2 * (1 + .1 * math.sin(math.pi * ease(a + .2, a + .5, t))), ease(a, a + .12, t)))
        return F
    add('summon', fx=summon_fx,
        Gw=T((0, (0, GY, GZ)), (.05, (0, GY, GZ)), (.38, (0, 70, GZ)), (.48, (0, 71.5, GZ)), (.6, (0, 37, GZ - 3), 'hit'), (1.95, (0, 37, GZ - 3)), (2.25, (0, GY, GZ)), (2.4, (0, GY, GZ))),
        lean=T((0, 0), (.38, -8), (.48, -10), (.6, 17, 'hit'), (.85, 14), (1.4, 15), (1.95, 14), (2.28, 0), (2.4, 0)),
        pos=T((0, (0, 0, 0)), (.38, (0, -.5, 0)), (.48, (0, -.5, 0)), (.6, (0, -6, 3)), (.85, (0, -5, 3)), (1.95, (0, -5, 3)), (2.28, (0, -.3, 0)), (2.4, (0, 0, 0))),
        hd=T((0, 0), (.38, -8), (.48, -10), (.6, 6), (.85, 25), (1.9, 25), (2.28, 0), (2.4, 0)),
        glow=lambda t: ease(.7, .84, t) * (1 - ease(1.96, 2.12, t)),
        pr=T((0, pole('right')), (.4, (1, -.3, .1)), (.6, pole('right')), (2.4, pole('right'))), pl=T((0, pole('left')), (.4, (-1, -.3, .1)), (.6, pole('left')), (2.4, pole('left'))),
        cape=lambda t: 5 * ease(.7, 1, t) * (1 - ease(1.95, 2.25, t)) * (1 + .5 * math.sin(t * 9)))
    # ------------------------------------------------------------ 被弾: 剣で踏みとどまる
    add('hurt', lean=T((0, 0), (.09, -13), (.26, 5), (.5, 0)), yaw=T((0, 0), (.09, 13), (.28, -2), (.5, 0)), roll=T((0, 0), (.09, 4), (.28, -1), (.5, 0)),
        pos=T((0, (0, 0, 0)), (.09, (0, -2, 2.5)), (.26, (0, -2.5, 1)), (.5, (0, 0, 0))), hd=T((0, 0), (.09, -16), (.25, 8), (.5, 0)), hy=T((0, 0), (.09, -16), (.3, 2), (.5, 0)))
    return out

CURVES = {}                                                                             # 名前 -> (長さ, キーの曲線)
def work(name):
    M, B = work.args; c = clips(Boss(M, B), name)[0]; a, cv = bake(c.boss.rig, c.name, c.L, c.loop, c, M.uid)
    return name, a, cv, c.boss.short
def build(M, B):
    """6つを並列に計算する。ソースが変わっていなければ前回の結果を使う。"""
    here = os.path.dirname(os.path.abspath(__file__)); h = hashlib.sha1(b''.join(open(f, 'rb').read() for f in sorted(glob.glob(here + '/*.py') + glob.glob(os.path.dirname(here) + '/bb*.py')))).hexdigest()
    path = os.path.join(tempfile.gettempdir(), f'boss_anim_{os.getuid()}_{h}.pkl')
    if os.path.exists(path): res = pickle.load(open(path, 'rb'))
    else:
        work.args = (M, B)
        with multiprocessing.get_context('fork').Pool(min(6, os.cpu_count() or 1)) as p: res = p.map(work, LENGTH, 1)
        pickle.dump(res, open(path, 'wb'))
    for n, a, cv, short in res:
        CURVES[n] = (LENGTH[n], cv)
        if short > .3: print('   届かない', n, round(short, 2))
    return [a for _, a, _, _ in res]
