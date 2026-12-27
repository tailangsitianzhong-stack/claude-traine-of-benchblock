"""巨体の動きの計算。体は腰→胴→胸→首→頭の順に傾け、腕と脚は手先・足先の世界の位置から逆算する。鎖・垂れた膜・冠は、本体の動きに遅れて付いてくる揺れを計算して足す。
値の意味 (r/l は右/左、位置は世界の px): ry 全体の上下 / px py pz 腰のずれ / hl hy hr・tl ty tr・cl cy cr = 腰・胴・胸の 前傾 左ひねり 左かたむき / nd ny nr 頭の うなずき 左向き 左かたむき、nf 頭が胸の傾きに付いていく割合 / nx nz 頭の前後左右
 rh 手首の位置 rf 指の向き rn 手の甲の向き rp ひじの向き rc 指の握り (0 伸ばす 1 拳) rs 指の開き rt 親指の握り / ra 足首の位置 rk ひざの向き ro 足の (つま先の下がり, 外向き)
 gl 大きな瞼の開き (度) ex ey 大きな目の視線 / co 冠の回り cx かけらの広がり cs 冠の大きさ"""
import math, os, sys
import numpy as np
from bbgen import rot, euler
from bbanim import Rig, track, bake, ik, turn, frac, pose_at, axis_angle, around, unit
I3, ONE = np.eye(3), np.ones(3)
def rx(a): return rot((float(a), 0, 0))
def ry(a): return rot((0, float(a), 0))
def rz(a): return rot((0, 0, float(a)))
def V(*a): return np.array(a, float)
def basis(y, z): y = unit(y); z = np.asarray(z, float); z = unit(z - y * (z @ y)); return np.stack([np.cross(y, z), y, z], 1)
def ease(a, b, t): u = min(1, max(0, (t - a) / (b - a))) if b > a else float(t >= b); return u * u * (3 - 2 * u)
def bump(a, b, c, d, t): return ease(a, b, t) * (1 - ease(c, d, t))
PAIR = {}
def mirror(p):
    """姿勢の左右を入れかえる"""
    o = {}
    for k, v in p.items():
        a = np.array(v, float)
        if k[0] in 'rl' and k not in ('ry',): q = 'lr'[k[0] == 'l'] + k[1:]; o[q] = a * V(-1, 1, 1) if k[1:] in ('h', 'f', 'n', 'p', 'a', 'k') else a
        elif k in ('px', 'hy', 'hr', 'ty', 'tr', 'cy', 'cr', 'ny', 'nr', 'nx', 'ex', 'co'): o[k] = -a
        else: o[k] = a
    return o
SCAL = dict.fromkeys('ry px py pz hl hy hr tl ty tr cl cy cr nd ny nr nx nz ny_ rc lc rs ls rt lt gl ex ey co cx hw'.split(), 0.) | dict(nf=.35, cs=1.)
class Giant:
    def __init__(self, M):
        self.M, self.rig, self.B = M, Rig(M), M.bones; self.W0 = W = self.rig.world({}); self.L0 = {b: rot(M.bones[b]['rot']) for b in M.bones}; self.off = {b: np.array(q['origin'], float) - (M.bones[q['parent']]['origin'] if q['parent'] else 0) for b, q in M.bones.items()}; self.short = {}; self.base = dict(SCAL)
        for c, n, s in (('r', 'right', 1), ('l', 'left', -1)):
            sh, el, wr = (W[f'{n}_{q}'][1] for q in ('arm', 'forearm', 'hand')); u = unit(wr - sh); bul = unit((el - sh) - u * ((el - sh) @ u)); setattr(self, c + 'A', dict(L1=np.linalg.norm(el - sh), L2=np.linalg.norm(wr - el), Ea=basis(sh - el, bul).T @ W[f'{n}_arm'][0], Ef=basis(el - wr, bul).T @ W[f'{n}_forearm'][0]))
            H = W[f'{n}_hand'][0]; self.base |= {c + 'h': wr, c + 'f': -H[:, 1], c + 'n': -H[:, 2], c + 'p': V(.75 * s, 0, 1)}
            hp, kn, an = (W[f'{n}_{q}'][1] for q in ('leg', 'shin', 'foot')); u = unit(an - hp); bul = unit((kn - hp) - u * ((kn - hp) @ u)); setattr(self, c + 'G', dict(L1=np.linalg.norm(kn - hp), L2=np.linalg.norm(an - kn), Ea=basis(hp - kn, -bul).T @ W[f'{n}_leg'][0], Ef=basis(kn - an, -bul).T @ W[f'{n}_shin'][0], D=W[f'{n}_foot'][0])); self.base |= {c + 'a': an, c + 'k': V(.28 * s, 0, -1), c + 'o': V(0, 0)}
        self.sec = [b for b in M.bones if b.startswith(('chain_', 'veil_'))]
    def solve(self, v):
        """値の表 → 骨のローカルの (回転, 位置, 拡大) と、世界での (向き, 位置)"""
        o, W = {}, {}; B = self.B
        def go(b, R=None, p=None, s=None, world=False):
            pa = B[b]['parent']; PR, pt = W[pa] if pa else (I3, V(0, 0, 0)); L = self.L0[b] if R is None else PR.T @ R if world else R; W[b] = (PR @ L, pt + PR @ (self.off[b] + (0 if p is None else p)))
            if R is not None or p is not None or s is not None: o[b] = (L, None if p is None else np.asarray(p, float), s)
        D = lambda l, y, r: ry(y) @ rx(-l) @ rz(r)
        go('root', None, V(0, v['ry'], 0)); go('hips', D(v['hl'], v['hy'], v['hr']) @ self.L0['hips'], V(v['px'], v['py'], v['pz'])); go('torso', D(v['tl'], v['ty'], v['tr']) @ self.L0['torso']); go('chest', D(v['cl'], v['cy'], v['cr']) @ self.L0['chest'])
        Dc = W['chest'][0] @ self.W0['chest'][0].T; Dh = ry(v['ny']) @ rx(-v['nd']) @ rz(v['nr']) @ frac(Dc, float(v['nf'])); Dn = frac(Dh @ Dc.T, .5) @ Dc; go('neck', Dn @ self.W0['neck'][0], world=True); go('head', Dh @ self.W0['head'][0], W['neck'][0].T @ V(v['nx'], v['ny_'], v['nz']), world=True)
        g = float(v['gl']); go('great_eye', ry(v['ex']) @ rx(-v['ey'])); go('great_lid_right', ry(-g)); go('great_lid_left', ry(g)); go('crown', rx(0) @ self.L0['crown'] @ rz(v['co']), None, ONE * float(v['cs']))
        for i in (1, 2, 3): b = f'crown_{i}'; d = self.off[b]; go(b, None, unit(d) * float(v['cx']) * (.8 + .3 * i))
        for c, n, s in (('r', 'right', 1), ('l', 'left', -1)):
            if v['hw'] > 1e-4:                                                                    # 自分の顔の瞼をつかむ手: 頭に付いて動く
                v = dict(v); hw = float(v['hw']); e = ease(0, 1, hw); G = self.grip; m = V(s, 1, 1)
                for q, x in (('h', W['head'][1] + Dh @ (G['h'] * m + V(s * .17 * float(v['gl']), 0, 0))), ('f', Dh @ (G['f'] * m)), ('n', Dh @ (G['n'] * m))): v[c + q] = np.asarray(v[c + q], float) * (1 - e) + x * e
            A = getattr(self, c + 'A'); pa = f'{n}_pauldron'; go(pa); go(f'{n}_arm'); S = W[f'{n}_arm'][1]; h = np.asarray(v[c + 'h'], float); el, sh = ik(S, h, A['L1'], A['L2'], np.asarray(v[c + 'p'], float))
            if sh > self.short.get(c, (0,))[0]: self.short[c] = (sh, getattr(self, 'now', ''))
            wr = h if sh == 0 else S + unit(h - S) * (A['L1'] + A['L2']) * .9995; u = unit(wr - S); bul = (el - S) - u * ((el - S) @ u); bul = unit(bul) if np.linalg.norm(bul) > 1e-4 else unit(np.asarray(v[c + 'p'], float)); Ra = basis(S - el, bul) @ A['Ea']; H = basis(-np.asarray(v[c + 'f'], float), -np.asarray(v[c + 'n'], float)); Rf = basis(el - wr, bul) @ A['Ef']
            ax = unit(wr - el); z1, z2 = Rf[:, 2] - ax * (Rf[:, 2] @ ax), H[:, 2] - ax * (H[:, 2] @ ax); tw = math.atan2(np.cross(z1, z2) @ ax, z1 @ z2) if np.linalg.norm(z2) > .15 else 0.; w = min(1, np.linalg.norm(z2) / .5); Rf = around(ax, max(-1.4, min(1.4, tw)) * .5 * w) @ Rf                              # 前腕も手のひねりに半分付き合う
            go(f'{n}_arm', Ra, world=True); go(f'{n}_forearm', Rf, world=True); go(f'{n}_hand', H, world=True); d = frac(W[f'{n}_arm'][0] @ (Dc @ self.W0[f'{n}_arm'][0]).T, .32); go(pa, d @ Dc @ self.W0[pa][0], world=True)
            cu, sp = float(v[c + 'c']), float(v[c + 's'])
            for i in range(4):
                k = cu * (1 + .1 * (i - 1.5) * (cu < .8)); go(f'{n}_f{i + 1}', rz((i - 1.5) * -sp * s * -1 * (1 if s > 0 else 1) * -1 + 0) @ rot((-68 * k, 0, 0)) @ self.L0[f'{n}_f{i + 1}'] if 0 else self.L0[f'{n}_f{i + 1}'] @ rz(s * sp * (i - 1.5) * .6) @ rx(-70 * k)); go(f'{n}_f{i + 1}b', rx(-88 * k)); go(f'{n}_f{i + 1}c', rx(-58 * k))
            tk = float(v[c + 't']); go(f'{n}_f5', self.L0[f'{n}_f5'] @ rx(-34 * tk) @ rz(18 * s * tk)); go(f'{n}_f5b', self.L0[f'{n}_f5b'] @ rx(-38 * tk))
            G = getattr(self, c + 'G'); go(f'{n}_leg')
            if self.legs:
                S = W['hips'][0] @ self.W0['hips'][0].T @ (self.W0[f'{n}_leg'][1] - self.W0['hips'][1]) + W['hips'][1]; h = np.asarray(v[c + 'a'], float) + V(0, v['ry'], 0); kn, sh = ik(S, h, G['L1'], G['L2'], np.asarray(v[c + 'k'], float)); 
                if sh > self.short.get(c + '脚', (0,))[0]: self.short[c + '脚'] = (sh, getattr(self, 'now', ''))
                an = h if sh == 0 else S + unit(h - S) * (G['L1'] + G['L2']) * .9995; u = unit(an - S); bul = unit((kn - S) - u * ((kn - S) @ u)); Ra, Rf = basis(S - kn, -bul) @ G['Ea'], basis(kn - an, -bul) @ G['Ef']; go(f'{n}_leg', Ra, S - V(0, v['ry'], 0) - self.W0[f'{n}_leg'][1], world=True); go(f'{n}_shin', Rf, world=True); fo = v[c + 'o']; go(f'{n}_foot', ry(-s * float(fo[1])) @ rx(-float(fo[0])) @ G['D'], world=True); d1, d2 = Ra @ self.W0[f'{n}_leg'][0].T, Rf @ self.W0[f'{n}_shin'][0].T; go(f'{n}_knee', frac(d2 @ d1.T, .5) @ d1 @ self.W0[f'{n}_knee'][0], world=True)
        for b in B:
            if b not in W: go(b)
        return o, W
    grip = dict(h=V(41, 1.5, -31), f=V(-1, .12, .1), n=V(.12, .1, -1)); body = 'ry'
    legs = False; floor = None; hole = (52., -20.)
    def sink(self, W, part):
        """床 (穴の外) より下へ出ている深さ。head: [頭] / hand: [右手, 左手]"""
        if not hasattr(self, 'grp'): B = self.B; self.grp = dict(head=[[b for b in B if b in ('head', 'shell_head', 'great_eye') or b.startswith('great_lid')]], hand=[[b for b in B if b == n + '_hand' or b.startswith(n + '_f') and b[len(n) + 2].isdigit()] for n in ('right', 'left')])
        out = []
        for G in self.grp[part]:
            p, h = self.rig.fast(W, G); e = np.abs(h).sum(1); y0, y1 = p[:, 1] - e[:, 1], p[:, 1] + e[:, 1]; m = (np.abs(p[:, 0]) > self.hole[0]) | (p[:, 2] < self.hole[1]) if self.hole else np.ones(len(p), bool)
            out.append(max(0., self.floor + (1.5 if part == 'head' else -1.5) - float(y0[m].min())) if m.any() and (y1[m] > self.floor + 4).any() else 0.)
        return out
    def fit(self, p, chin=None):
        """姿勢の手を床の上へ、顎を床から chin の高さへ合わせる"""
        p = dict(p); f = self.base
        for _ in range(3):
            if chin is not None: W = self.solve({**f, **p})[1]; self.sink(W, 'head'); q, h = self.rig.fast(W, self.grp['head'][0]); p[self.body] = p.get(self.body, 0.) + self.floor + chin - float((q[:, 1] - np.abs(h).sum(1)[:, 1]).min())
            d = self.sink(self.solve({**f, **p})[1], 'hand'); p['rh'], p['lh'] = np.asarray(p['rh']) + V(0, d[0], 0), np.asarray(p['lh']) + V(0, d[1], 0)
        return p
class Clip:
    """keys: [(時刻, {値}, 'hit' など)]。a, b: 始めと終わりの姿勢。wob(t, v): 揺れを足す。fx(t, o, W, v): 演出"""
    def __init__(self, A, name, L, a, b, keys=(), loop=False, wob=None, fx=(), lag=None):
        self.a, self.name, self.L, self.loop, self.wob, self.fx = A, name, L, loop, wob, fx; K = [(k[0], {q: np.atleast_1d(np.array(x, float)) for q, x in k[1].items()}, *k[2:]) for k in keys]; f = A.base; self.tr = {}
        for c in f:
            p, q = (np.atleast_1d(np.array(d.get(c, f[c]), float)) for d in (a, b)); T = [(0., p)] + [(k[0], k[1][c], *k[2:]) for k in K if c in k[1]]
            if T[-1][0] < L: T.append((L, q))
            if len(T) > 1 and T[1][0] <= 0: T = T[1:]
            self.tr[c] = (track(*T), max(np.abs(np.array([x[1] for x in T]) - p).max(), 0) > 1e-9)
        self.lag = lag or {}; self.run()
    def val(self, t):
        v = {}
        for c, (f, mv) in self.tr.items(): d = self.lag.get(c, 0); q = f(t - d * math.sin(math.pi * min(1, max(0, t / self.L))) if d else t); v[c] = q if c[1:] in ('h', 'f', 'n', 'p', 'a', 'k', 'o') and c[0] in 'rl' else float(q[0])
        if self.wob: self.wob(t, v)
        return v
    def run(self):
        A = self.a; N = int(round(self.L * 60)); self.F = []; Ws = []
        Vs = [self.val(i * self.L / N) for i in range(N + 1)]
        if A.floor is not None: self.ground(Vs, N)
        for i in range(N + 1): A.now = f'{self.name} {i * self.L / N:.2f}'; o, W = A.solve(Vs[i]); self.F.append((o, Vs[i])); Ws.append(W)
        self.second(Ws, N)
        for i in range(N + 1):
            o, v = self.F[i]; t = i * self.L / N
            for b in A.B:
                if b.startswith('fx_'): o[b] = (I3, None, ONE * 0.)
            for f in self.fx: f(t, o, Ws[i], v)
            self.F[i] = o
        for b in {b for o in self.F for b in o}:                                                 # 途中から使う位置・拡大は始めから値を入れておく
            u = [any(o.get(b, (None,) * 3)[k] is not None for o in self.F) for k in range(3)]; d = (A.L0[b], np.zeros(3), ONE)
            for o in self.F: q = o.get(b, (None,) * 3); o[b] = tuple(d[k] if u[k] and q[k] is None else q[k] for k in range(3))
        self.W = Ws
    def ground(self, Vs, N):
        """頭・手が床にめりこむ分だけ、体・手首を持ち上げる (前後の時刻へなめらかに広げる)"""
        A = self.a; g = np.arange(-12, 13); w = np.exp(-(g / 4.) ** 2); w /= w.sum(); sh = dict(A.short)
        for part in ('head', 'hand'):
            D = [A.sink(A.solve(v)[1], part) for v in Vs]; D = np.array(D)
            for k in range(D.shape[1]):
                d = D[:, k]
                if d.max() < .05: continue
                if self.loop: e = np.full(N + 1, d.max() if part == 'head' else 0.) if part == 'head' else d
                else: p = np.pad(d, 18, 'constant'); m = np.array([p[i + 18 - 6:i + 18 + 7].max() for i in range(-12, N + 13)]); e = np.convolve(m, w, 'valid'); q = np.arange(N + 1) / 60; e = e * np.clip(np.minimum(q, q[-1] - q) / .12, 0, 1)
                for i, v in enumerate(Vs):
                    if part == 'head': v[A.body] = v[A.body] + e[i]
                    else: c = 'rl'[k] + 'h'; v[c] = v[c] + V(0, e[i], 0)
        A.short = sh
    def second(self, Ws, N):
        """鎖と膜: 骨ごとに、向きをばねで追わせる。始めと終わりは釣り合いの形"""
        A = self.a; dt = self.L / N; laps = 3 if self.loop else 1; dn = V(0, -1, 0)
        for b in A.sec:
            R0, _ = A.W0[b]; pa = A.B[b]['parent']; kid = next((k for k in A.B if A.B[k]['parent'] == b and k in A.sec), None); ch = b.startswith('chain'); tip0 = (A.W0[kid][1] - A.W0[b][1]) if kid else R0 @ (V(0, -20, 0)); d0 = unit(tip0); ln = np.linalg.norm(tip0); back = not ch and b[5] in '23456'
            def goal(i):
                P = Ws[i][pa][0] @ A.W0[pa][0].T; f = P @ d0
                if ch: return unit(f * (.75 if kid and b not in ('chain_1', 'chain_5') else .1) + dn * .5) if kid else dn
                g = unit(f * .45 + dn * .8); q = P.T @ g                                          # 膜: 体の中へは垂れない
                if back: q[2] = max(q[2], (-.55 if b.endswith('b') else -.15) if b[5] in '56' else d0[2] * .9)
                else: q[2] = min(q[2], d0[2] * .9)
                return P @ unit(q)
            G = [goal(i) for i in range(N + 1)]; An = [Ws[i][b][1] for i in range(N + 1)]; d, w = G[0].copy(), np.zeros(3); k, c = ((60., 5.) if ch else (45., 7.)); out = []
            for lap in range(laps):
                for i in range(N + 1 if lap == laps - 1 else N):
                    if lap == laps - 1: out.append(d.copy())
                    j, m = (i - 1) % N if self.loop else max(0, i - 1), (i + 1) % N if self.loop else min(N, i + 1); acc = (An[m] - 2 * An[i % N if self.loop else i] + An[j]) / dt ** 2
                    for _ in range(4): h = dt / 4; F = k * (G[i] - d) - c * w - np.clip(acc / ln, -90, 90) * .35; w = w + F * h; d = unit(d + w * h)
            for i in range(N + 1):
                t = i * dt; e = 1.; d = out[i]
                if not self.loop: e = ease(0, min(.15, self.L * .2), t) * (1 - ease(self.L - min(.5, self.L * .4), self.L, t))
                else: e = bump(0, .35, self.L - .35, self.L, t)
                d = unit(G[i] * (1 - e) + d * e); P = Ws[i][pa][0] @ A.W0[pa][0].T; R = turn(unit(P @ d0), d) @ P @ R0 if not ch else turn(d0, d) @ R0; q = Ws[i][pa]; self.F[i][0][b] = (q[0].T @ R, None, None); Ws[i][b] = (R, q[1] + q[0] @ A.off[b])
    def __call__(self, t): return self.F[int(round(t / self.L * (len(self.F) - 1)))]
def make(A, clips, tol=(.8, .12, .02), low=None, same=()):
    """焼き込み。low: 床の高さ (体のどこがどれだけ下へ出たか)。same: [(動き, 始め/終わり, 動き, 始め/終わり)] が同じ形か確かめる"""
    import multiprocessing as mp; global _A, _C; _A, _C = A, clips
    with mp.get_context('fork').Pool(4) as P: R = P.starmap(_bake, [(i, tol) for i in range(len(clips))])
    CV = {c.name: (c.L, r[1]) for c, r in zip(clips, R)}
    for a, i, b, j in same:
        W1, W2 = (A.rig.world(pose_at(CV[n][1], CV[n][0] * k)) for n, k in ((a, i), (b, j))); d = max((float(max(np.abs(W1[n][0] - W2[n][0]).max() * 10, np.abs(W1[n][1] - W2[n][1]).max())), n) for n in A.B if not n.startswith('fx_'))
        if d[0] > .02: print('   ずれ', a, i, b, j, d)
    print('腕の足りない分', {k: (round(float(v[0]), 1), v[1]) for k, v in A.short.items()}); A.CV = CV; return [r[0] for r in R]
def _bake(i, tol):
    c = _C[i]; k = .4 if c.loop else 1; return bake(_A.rig, c.name, c.L, c.loop, c, _A.M.uid, tol=tuple(k * x for x in tol))
