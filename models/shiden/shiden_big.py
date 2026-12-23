"""守護者とボスのアニメーション。"""
from motion import *
from motion import m2q, q2m
from shiden_small import sparks, both, flash, blend

def tipper(L, d=.58):
    """歩きの足首: 蹴り出しでつま先立ち、着地でかかとから"""
    def tip(ph): return lambda t: (lambda u: 20 * ease(.48, .62, u) * (1 - ease(.64, .86, u)) - 9 * ease(.84, .95, u) + 9 * (-1 if u < .06 else 0) * (1 - ease(0, .06, u)))((t / L + ph) % 1)
    return tip

def pads(A, k=.16):
    """肩当ては腕の動きの一部だけ付いていく (腕を上げても兜に食い込まないように)"""
    from bbanim import frac
    def f(t, o, v):
        for n in ('right', 'left'): R0 = A.rel(f'{n}_arm'); o[f'{n}_pauldron'] = (frac(o[f'{n}_arm'][0] @ R0.T, k) @ R0, None, None)
    return f

def seraph(M):
    B = Lord(M, 'spear', axes=((0, 1, 0), (1, 0, 0)), pulse=('core',), main='left', hang=dict(cloth_front=('front', .5), cloth_back=('back', .5), cloth_right=('side', .4), cloth_left=('side', .4))); B.FOOT = (9, 5); A = B.A; Q, R = B.arm['left'], B.arm['right']; RH, LH = Q['hand'], R['hand']; ax0 = B.AX; P, PL = Q['pole'], R['pole']; aim = lambda h, e: A.aim('spear', h, e); out = []; print('静止時の手 (槍/空)', RH.round(1), LH.round(1)); SP = ('spark_a', 'spark_b')
    WR = {b: rot(M.bones[b]['rot']) for b in ('wing_right', 'wing_left', 'wing_right_b', 'wing_left_b')}
    def wings(flap, sweep, fold=lambda t: 0, late=.1, L=1, loop=False):
        """flap: 上下 (上が +) sweep: 後ろへ倒す角度 fold: 外側の翼を内へ畳む角度。外側は少し遅れる"""
        def f(t, o, v):
            q = (t - late) % L if loop else max(0, t - late)
            for s, n in ((1, 'right'), (-1, 'left')): o[f'wing_{n}'] = (ry(-s * num(sweep(t))) @ rz(s * num(flap(t))) @ WR[f'wing_{n}'], None, None); o[f'wing_{n}_b'] = (ry(-s * num(sweep(q)) * .25) @ rz(s * (num(flap(q)) * .6 - num(fold(q)))) @ WR[f'wing_{n}_b'], None, None)
        return f
    L0 = 2.6; w = lambda *a, **k: wave(2.6, *a, **k)
    out.append(B.clip('idle', L0, True, more=both(wings(w(4, ph=-.3), w(5, ph=.8), w(3, ph=.4), .2, L0, True), sparks(SP, L0, True, 3)), py=w(.35, ph=1.2, c=-.4), lean=w(1.1, ph=.3, c=.5), hd=w(1.6, ph=-.6), hy=w(4, ph=.8), cr=w(.07, 2, c=1.02), rh=lambda t: RH + [0, w(.35, ph=-.3, c=.9)(t), 0], lh=lambda t: LH + [w(.4, ph=-.4)(t), w(.5, ph=-.4)(t), 0], axe=lambda t: rx(w(.7, ph=-.5)(t)) @ ax0))
    # ---- 移動: 翼を少し後ろへ畳み、槍を持ち上げて歩く
    L = 1.2; s = lambda *a, **k: wave(1.2, *a, **k); tip = tipper(L)
    out.append(B.clip('move', L, True, more=both(wings(s(4, 2, .5, 3), s(4, 1, .3, 16), s(3, 2, .2, 3), .08, L, True), sparks(SP, L, True, 1)), px=s(1.2, 1, 0), py=s(.7, 2, .5, -1.8), lean=s(1.3, 2, 1, 8), yaw=s(8, 1, 1.35), roll=s(-2.6, 1, 0), hd=s(1.4, 2, 2, -5), hy=s(-6, 1, 1.35), fr=swing(0, 7.5, L, .58), fl=swing(.5, 7.5, L, .58), lr=lift(0, 3.6, L, .58), ll=lift(.5, 3.6, L, .58), tr=tip(0), tl=tip(.5), wind=lambda t: 9,
        rh=lambda t: RH + [0, 4.8 + s(.6, 2)(t), s(2.4, 1, 1.35, 1)(t)], lh=lambda t: LH + [0, 1 + s(.6, 2)(t), s(5.5, 1, 1.35 + math.pi, -1)(t)], axe=lambda t: rx(s(2.5, 1, 1.2, -3)(t)) @ ax0))
    # ---- 突き: 翼を後ろへ引いて体をひねり、踏み込んで一直線に突く (0.44 秒)
    H, E = .44, 1.05; fw = aim((.13, -.02, -1), (1, 0, 0)); tl0 = aim((.12, .75, -.65), (1, -.1, 0))
    out.append(B.clip('thrust', E, more=both(wings(T((0, 0), (.26, 12), (H, -14, 'hit'), (.62, -10), (E, 0)), T((0, 0), (.2, 46), (.34, 56), (H, 50), (.62, 40), (.9, 6), (E, 0)), T((0, 0), (.28, 8), (E, 0)), .04), sparks(SP, E, False, 2, lambda t: 1 + .6 * bump(.2, .4, .56, .8, t))), wf=T((0, 0), (.22, 1), (.66, 1), (.98, 0), (E, 0)),
        yaw=T((0, 0), (.24, 34), (.33, 37), (H, -30, 'hit'), (.6, -33), (E, 0)), lean=T((0, 0), (.24, 0), (.33, -2), (H, 17, 'hit'), (.6, 16), (E, 0)), roll=T((0, 0), (.3, -3), (H, 4), (E, 0)), px=T((0, 0), (.3, -1.5), (H, 1), (.62, 1), (E, 0)), py=T((0, 0), (.24, -2.5), (.33, -3), (H, -4.5, 'hit'), (.62, -4.2), (E, 0)), pz=T((0, 0), (.3, 3), (H, -6, 'hit'), (.62, -6), (.92, 0), (E, 0)),
        hy=T((0, 0), (.3, -28), (H, 24), (.6, 26), (E, 0)), hd=T((0, 0), (.3, 2), (H, -10), (E, 0)), cr=T((0, 1), (.32, 1.25), (.6, 1.1), (E, 1)),
        fr=T((0, 0), (.16, 0), (H - .04, -9.5), (.64, -9.5), (.88, 0), (E, 0)), lr=T((0, 0), (.16, 0), (.28, 3), (H - .04, 0), (.64, 0), (.76, 1.8), (.88, 0), (E, 0)), fl=T((0, 0), (.04, 0), (.18, 4.5), (.68, 4.5), (.86, 0), (E, 0)), ll=T((0, 0), (.04, 0), (.11, 1.5), (.18, 0), (.68, 0), (.77, 1.5), (.86, 0), (E, 0)), sl=T((0, 0), (.04, 0), (.18, -1.5), (.68, -1.5), (.86, 0), (E, 0)),
        rh=T((0, RH), (.14, (-19, 35, -15)), (.26, (-20, 33, -7)), (.33, (-20, 33.5, -5)), (H, (-15, 38.5, -22.5), 'hit'), (.6, (-15, 38.5, -22.5)), (.82, (-23, 38, -15)), (E, RH)), axe=QT((0, ax0), (.14, tl0), (.26, fw), (.33, fw), (H, fw), (.62, fw), (.84, tl0), (E, ax0)),
        lh=T((0, LH), (.26, (9, 38, -19)), (.33, (9, 39, -20)), (H, (20, 28, 6)), (.62, (20, 28, 6)), (E, LH)), rp=T((0, P), (.26, (-.8, -.2, .7)), (H, (-.8, -.7, .2)), (.62, (-.8, -.7, .2)), (E, P)), lp=T((0, PL), (.3, (.8, -.7, 0)), (H, (.7, -.2, .6)), (.62, (.7, -.2, .6)), (E, PL))))
    TIP = lambda t, c: (c(t), B.dbg['hand'] + B.dbg['X'] @ np.array([0, 52.5, 0]))[1]
    # ---- 裁き: 羽ばたいて舞い上がり、槍を天に掲げ、急降下して地を突くと雷が落ちる (0.90 秒)
    H, E = .9, 1.7; up = aim((-.02, 1, -.08), (1, 0, 0)); dn = aim((0, -.52, -.85), (1, 0, 0)); fly = T((0, 0), (.14, -3), (.46, 15), (.72, 19), (H, -4.5, 'hit'), (1.16, -4.3), (1.6, 0), (E, 0)); air = lambda t: max(0, num(fly(t)))
    def fx(t, o, v): o['fx_bolt'] = flash(M, 'fx_bolt', 5, (-10, 0, -72), H, .42, t)
    out.append(B.clip('judgment', E, more=both(wings(T((0, 0), (.14, -16), (.3, 26), (.46, -10), (.62, 24), (.76, 30), (H, -20, 'hit'), (1.1, -8), (E, 0)), T((0, 0), (.14, 6), (.46, -4), (.76, 6), (H, 22), (1.1, 14), (E, 0)), T((0, 0), (.3, -8), (.46, 10), (.7, -10), (H, 6), (E, 0)), .05), sparks(SP, E, False, 4, lambda t: 1 + 1.1 * bump(.4, .7, .92, 1.3, t)), fx), wf=T((0, 0), (.3, 1), (1.25, 1), (1.6, 0), (E, 0)), hw=T((0, 0), (.74, 0), (H, 0), (E, 0)),
        lean=T((0, 0), (.14, 9), (.46, -7), (.74, -11), (H, 27, 'hit'), (1.15, 26), (1.55, 2), (E, 0)), py=fly, pz=T((0, 0), (.46, 1), (.74, 2), (H, -5), (1.2, -5), (1.6, 0), (E, 0)), hd=T((0, 0), (.14, 6), (.5, -12), (.74, -10), (H, -14), (1.15, -10), (E, 0)), cr=T((0, 1), (.5, 1.2), (.78, 1.45), (1.1, 1.2), (E, 1)),
        lr=lambda t: air(t) * .93, ll=lambda t: air(t) * .9, tr=lambda t: 34 * ease(0, 9, air(t)), tl=lambda t: 40 * ease(0, 9, air(t)), fr=T((0, 0), (.16, 0), (.5, 3), (.74, 4), (H, -6), (1.24, -6), (1.5, 0), (E, 0)), fl=T((0, 0), (.16, 0), (.5, 5), (.74, 6), (H, 3), (1.3, 3), (1.56, 0), (E, 0)),
        rh=T((0, RH), (.2, (-20, 39, -16)), (.48, (-21, 57, -12)), (.74, (-22, 58, -9)), (.82, (-17, 52, -18), 'lin'), (H, (-11, 40, -23), 'hit'), (1.18, (-11, 40, -23)), (1.42, (-20, 38, -18)), (E, RH)), axe=QT((0, ax0), (.3, up), (.6, up), (.74, aim((0, .1, -1), (1, 0, 0))), (.82, aim((0, -.36, -.93), (1, 0, 0)), 'lin'), (H, dn), (1.2, dn), (1.42, aim((-.05, .5, -.85), (1, 0, 0))), (E, ax0)),
        lh=T((0, LH), (.48, (26, 46, -4)), (.74, (27, 48, -2)), (H, (20, 32, 8)), (1.15, (19, 31, 6)), (E, LH)), rp=T((0, P), (.48, (-1, -.2, .1)), (.74, (-1, 0, .2)), (H, (-1, -.2, .3)), (1.2, (-1, -.2, .3)), (E, P))))
    print('裁きの穂先', [TIP(t, out[-1]).round(1) for t in (.86, H, 1.0, 1.2)])
    E = .4; out.append(B.clip('hurt', E, more=wings(T((0, 0), (.1, 14), (.25, -4), (E, 0)), T((0, 0), (.1, -8), (E, 0)), late=.03), lean=T((0, 0), (.08, -12), (.24, 4), (E, 0)), yaw=T((0, 0), (.08, -11), (.26, 2), (E, 0)), roll=T((0, 0), (.08, -3), (E, 0)), pz=T((0, 0), (.1, 2.4), (.24, 1.6), (E, 0)), py=T((0, 0), (.1, -1.2), (.24, -1.4), (E, 0)), hd=T((0, 0), (.08, -13), (.24, 7), (E, 0)), hy=T((0, 0), (.08, 10), (E, 0)),
        rh=T((0, RH), (.1, RH + [-1.5, 2.2, -1]), (.25, RH + [0, 1.6, 0]), (E, RH)), lh=T((0, LH), (.1, LH + [4, 4, -4]), (E, LH)), axe=QT((0, ax0), (.1, rx(6) @ ax0), (E, ax0))))
    for c in out: c.more = both(c.more, pads(A))
    res = make(M, out, tol=(1.7, .22, .03), fine=(.35, .8))
    if B.short > .2: print('   届かない', round(B.short, 2), B.at)
    return res

# ================================================================ ボス
class Flail:
    """柄の先端と鉄球の間を鎖でつなぐ。鉄球の道筋を決めると、鎖は両端を止めた時のたるみ方で形が決まる"""
    N = 240
    def __init__(self, B, mod):
        self.B, self.m = B, mod; self.NL, self.LL = mod.NL, mod.LL; self.rest = np.array(mod.P0); self.C0 = np.array(mod.BALL0, float); W = B.A.W0; self.W0 = [W[f'chain_{k + 1}'][0] for k in range(self.NL)] + [W['ball'][0]]; self.max = mod.LOOP + self.NL * self.LL; self.over = 0
    def path(self, keys, tips, ts):
        """keys: (時刻, 'w', 球の中心) か (時刻, 'r', 柄の先端からの向き, 伸び 0-1 [, 'hit'])。両端が w の区間は床の上をまっすぐ、それ以外は柄の先端のまわりを回す"""
        at = lambda t: np.array([np.interp(t, ts, tips[:, i]) for i in range(3)]); T_ = [k[0] for k in keys]; V = []
        for k in keys: V.append(np.array(k[2], float) - at(k[0]) if k[1] == 'w' else unit(k[2]) * self.max * k[3])
        # 向きは止まらずに流れるよう、差分の傾きでつなぐ
        U = np.array([np.append(unit(v), np.linalg.norm(v) / self.max) for v in V]); n = len(keys); Ls, Rs = np.zeros_like(U), np.zeros_like(U)
        for i in range(1, n - 1):
            a, b = (U[i] - U[i - 1]) / (T_[i] - T_[i - 1]), (U[i + 1] - U[i]) / (T_[i + 1] - T_[i]); h0, h1 = T_[i] - T_[i - 1], T_[i + 1] - T_[i]
            if isinstance(keys[i][-1], str): Ls[i] = 1.6 * a; continue
            Ls[i] = Rs[i] = (a * h1 + b * h0) / (h0 + h1)
        out = []
        for t, tip in zip(ts, tips):
            i = min(max(0, int(np.searchsorted(T_, t, 'right')) - 1), n - 2)
            if n == 1: out.append(self.C0); continue
            H = T_[i + 1] - T_[i]; u = (t - T_[i]) / H
            if keys[i][1] == 'w' and keys[i + 1][1] == 'w': e = u * u * (3 - 2 * u); c = np.array(keys[i][2], float) * (1 - e) + np.array(keys[i + 1][2], float) * e
            else:
                v = (2*u**3 - 3*u**2 + 1) * U[i] + (u**3 - 2*u**2 + u) * H * Rs[i] + (3*u**2 - 2*u**3) * U[i+1] + (u**3 - u**2) * H * Ls[i+1]; c = tip + unit(v[:3]) * min(1, max(.1, v[3])) * self.max
            c = c.copy(); c[1] = max(c[1], self.m.BR + (3.4 if 'r' in (keys[i][1], keys[min(i + 1, n - 1)][1]) and not isinstance(keys[min(i + 1, n - 1)][-1], str) else -2)); d = c - tip; l = np.linalg.norm(d)
            if l > self.max: self.over = max(self.over, l - self.max); self.when = (round(t, 2), round(l - self.max, 1)); c = tip + d * self.max / l
            out.append(c)
        return np.array(out)
    def solve(self, c, keys, more=None):
        """クリップ c に鎖と球の動きを足す"""
        N, B, m = self.N, self.B, self.m; ts = np.linspace(0, c.L, N + 1); X, G = [], []
        c.more = None
        for t in ts: c(t); X.append(B.dbg['X']); G.append(B.dbg['hand'])
        tips = np.array([g + x @ m.TIPL for g, x in zip(G, X)]); C = self.path(keys, tips, ts); D = []; P = self.rest.copy(); laps = 2 if c.loop else 1
        self.log = (ts, tips, C); print('   鎖の余り', c.name, getattr(self, 'when', '')); self.when = ''
        for lap in range(laps):
            D = []
            for i in range(N + 1):
                air = ease(m.BR + 3, m.BR + 12, C[i][1]); k = .35 + .65 * air; u = unit((tips[i] - C[i]) * [k, 1, k] + [0, 1e-3, 0]); eye = C[i] + u * m.LOOP
                P = m.hang(tips[i], eye, P, it=60 if i == 0 else 10); q = P
                if not c.loop: e = max(1 - ease(0, .06 * c.L, ts[i]), ease(.88 * c.L, c.L, ts[i])); q = P * (1 - e) + self.rest * e; u = unit(u * (1 - e) + unit(self.rest[-1] - self.C0) * e)
                D.append([unit(b - a) for a, b in zip(q, q[1:])] + [u])
        D = np.array(D); Rm = []
        for k in range(self.NL + 1):                                                      # 向きの列から、ねじれずに続く行列の列を作る
            down = k < self.NL; ref = self.W0[k]; ax = (lambda R: -R[:, 1]) if down else (lambda R: R[:, 1]); cur = turn(ax(ref), D[0][k]) @ ref; seq = [cur]
            for i in range(1, N + 1): cur = turn(ax(cur), D[i][k]) @ cur; seq.append(cur)
            end = seq[0]; r = seq[-1].T @ end; tw = math.degrees(math.atan2(r[0, 2], r[0, 0])); Rm.append([m2q(R @ ry(tw * i / N)) for i, R in enumerate(seq)])
        def f(t, o, v):
            if more: more(t, o, v)
            x = min(N - 1e-6, t / c.L * N); i = int(x); u = x - i; prev = B.dbg['X']
            for k in range(self.NL + 1):
                a, b = Rm[k][i], Rm[k][i + 1]; b = -b if a @ b < 0 else b; R = q2m(a * (1 - u) + b * u); o['ball' if k == self.NL else f'chain_{k + 1}'] = (prev.T @ R, None, None); prev = R
        c.more = f; return c

def boss(M):
    import sys; mod = sys.modules.get('build_boss') or sys.modules['__main__']
    B = Lord(M, 'flail', axes=((0, 1, 0), (0, 0, -1)), pulse=('core',), hang=dict(cloth_front=('front', .5), cape=('back', .45), cape_low=('free', .8), cloth_right=('side', .4), cloth_left=('side', .4))); A = B.A; R, Q = B.arm['right'], B.arm['left']; RH, LH = R['hand'], Q['hand']; ax0 = B.AX; P, PL = R['pole'], Q['pole']; aim = lambda h, e: A.aim('flail', h, e); out = []; F = Flail(B, mod); C0 = F.C0; SP = ('spark_a', 'spark_b', 'spark_c'); print('静止時の手', RH.round(1), LH.round(1), '球', C0.round(1)); E0 = np.array([0, 0, -1.])
    L0 = 3.0; w = lambda *a, **k: wave(3.0, *a, **k); rest = [(0, 'w', C0), (L0, 'w', C0)]
    out.append(F.solve(B.clip('idle', L0, True, py=w(.5, ph=1.2, c=-.6), lean=w(1.2, ph=.3, c=.6), hd=w(1.6, ph=-.6), hy=w(4, ph=.8), cr=w(.06, 2, c=1.02), rh=lambda t: RH + [w(.5, ph=.4)(t), w(.9, ph=-.3)(t), 0], lh=lambda t: LH + [w(-.6, ph=-.4)(t), w(.7, ph=-.4)(t), 0], axe=lambda t: rx(w(1.6, ph=-.5)(t)) @ ax0), rest, sparks(SP, L0, True, 3)))
    # ---- 移動: 柄を高く持ち、鉄球を床から浮かせて揺らす
    L = 1.5; s = lambda *a, **k: wave(1.5, *a, **k); tip = tipper(L); mh = aim((.45, .82, -.35), (0, .3, -1))
    pend = [(L * k / 12, 'r', (.10 + .05 * math.sin(4 * math.pi * k / 12), -1, .05 + .17 * math.sin(2 * math.pi * k / 12 - .5)), 1) for k in range(13)]
    out.append(F.solve(B.clip('move', L, True, px=s(2, 1, 0), py=s(1.1, 2, .5, -3), lean=s(1.4, 2, 1, 7), yaw=s(8, 1, 1.35), roll=s(-2.6, 1, 0), hd=s(1.4, 2, 2, -4), hy=s(-6, 1, 1.35), fr=swing(0, 12, L, .58), fl=swing(.5, 12, L, .58), lr=lift(0, 6, L, .58), ll=lift(.5, 6, L, .58), tr=tip(0), tl=tip(.5), wind=lambda t: 9,
        rh=lambda t: np.array([32, 56 + s(1, 2)(t), -20 + s(3, 1, 1.35 + math.pi)(t)]), lh=lambda t: LH + [-1, 1.5 + s(1.2, 2)(t), s(7, 1, 1.35, -1)(t)], axe=lambda t: rx(s(3, 1, 1.2)(t)) @ mh, rp=lambda t: np.array([1, -.5, .4])), pend, sparks(SP, L, True, 2)))
    # ---- なぎ払い: 鉄球を右後ろへ振り出し、腰の高さで右から左へ振り抜く (正面を通るのは 0.95 秒)
    E = 2.3; back = aim((.7, .45, .55), (.6, 0, -.8))
    c = B.clip('slash', E, yaw=T((0, 0), (.55, -40), (.74, -46), (.95, 6, 'lin'), (1.1, 38, 'hit'), (1.32, 42), (1.9, 3), (E, 0)), lean=T((0, 0), (.55, -4), (.74, -6), (.97, 14), (1.2, 11), (1.8, 4), (E, 0)), roll=T((0, 0), (.66, 5), (1.0, -5), (1.4, -2), (E, 0)),
        px=T((0, 0), (.6, 4), (.74, 4), (1.0, -2), (1.35, -2), (E, 0)), py=T((0, 0), (.55, -4), (.74, -5), (1.0, -7), (1.3, -6), (E, 0)), pz=T((0, 0), (.6, 5), (.74, 5), (1.0, -7), (1.35, -7), (1.9, 0), (E, 0)), hy=T((0, 0), (.55, 32), (.74, 36), (1.0, -12), (1.3, -26), (E, 0)), hd=T((0, 0), (.66, 3), (1.0, -7), (E, 0)),
        fr=T((0, 0), (.2, 0), (.46, 9), (1.45, 9), (1.75, 0), (E, 0)), lr=T((0, 0), (.2, 0), (.33, 3), (.46, 0), (1.45, 0), (1.6, 3), (1.75, 0), (E, 0)), sr=T((0, 0), (.2, 0), (.46, 3), (1.45, 3), (1.75, 0), (E, 0)), fl=T((0, 0), (.68, 0), (.9, -14), (1.62, -14), (1.95, 0), (E, 0)), ll=T((0, 0), (.68, 0), (.79, 4.5), (.9, 0), (1.62, 0), (1.78, 3), (1.95, 0), (E, 0)), cr=T((0, 1), (.7, 1.25), (1.1, 1.2), (E, 1)),
        rh=T((0, RH), (.25, (32, 54, -14)), (.55, (36, 57, 6)), (.74, (36, 57, 8)), (.95, (17, 53, -30), 'lin'), (1.1, (4, 52, -30), 'hit'), (1.32, (3, 52, -30)), (1.68, (18, 54, -28)), (2.0, (28, 50, -24)), (E, RH)),
        axe=QT((0, ax0), (.25, aim((.6, .75, -.2), (.2, 0, -1))), (.55, back), (.74, back), (.95, aim((.1, .25, -1), (-1, 0, -.1)), 'lin'), (1.1, aim((-.85, .15, -.5), (-.5, 0, .85)), 'hit'), (1.32, aim((-.88, .15, -.45), (-.45, 0, .88))), (1.68, aim((.1, .8, -.6), (-.6, 0, -.8))), (2.0, aim((.4, .8, -.45), (0, 0, -1))), (E, ax0)),
        lh=T((0, LH), (.55, (-24, 46, -26)), (.74, (-22, 47, -28)), (1.0, (-38, 40, 4)), (1.32, (-38, 39, 5)), (E, LH)), rp=T((0, P), (.55, (.6, -.7, .4)), (.95, (1, -.4, .3)), (1.12, (.8, -.6, -.3)), (1.68, (1, -.4, .3)), (E, P)))
    out.append(F.solve(c, [(0, 'w', C0), (.12, 'w', C0), (.34, 'r', (.2, -.95, .1), .97), (.55, 'r', (.7, -.55, .45), 1), (.74, 'r', (.85, -.1, .55), 1), (.86, 'r', (.88, -.22, -.4), 1), (.95, 'r', (.25, -.3, -.95), 1), (1.05, 'r', (-.6, -.3, -.75), 1), (1.18, 'r', (-.96, -.25, -.12), 1), (1.36, 'r', (-.93, -.35, .15), 1), (1.6, 'r', (-.5, -.85, -.3), .98), (1.86, 'r', (.1, -.97, -.22), .95), (2.1, 'w', C0 + [0, .3, 0]), (E, 'w', C0)], sparks(SP, E, False, 4, lambda t: 1 + .5 * bump(.7, .9, 1.1, 1.4, t))))
    # ---- 叩きつけ: 鉄球を頭の後ろから回し上げ、前の地面へ落とすと雷が落ちる (1.10 秒)
    H, E = 1.1, 2.5; LAND = np.array([5, mod.BR - 1.5, -88.])
    def fx(t, o, v, H=H): o['fx_burst_a'] = flash(M, 'fx_burst_a', 5, (LAND[0], 0, LAND[2]), H, .5, t); o['fx_burst_b'] = flash(M, 'fx_burst_b', 5, (LAND[0], 0, LAND[2]), H + .03, .6, t, .2)
    c = B.clip('slam', E, lean=T((0, 0), (.32, 5), (.72, -9), (.9, -11), (H, 30, 'hit'), (1.26, 32), (1.65, 28), (2.2, 3), (E, 0)), yaw=T((0, 0), (.5, -14), (.85, -10), (H, 12), (1.6, 10), (E, 0)), py=T((0, 0), (.32, -4), (.76, -.8), (.94, -.8), (H, -9, 'hit'), (1.26, -9.6), (1.65, -8.5), (2.2, -1), (E, 0)), pz=T((0, 0), (.76, 4), (.94, 5), (H, -5), (1.65, -5), (2.2, 0), (E, 0)),
        hd=T((0, 0), (.32, 4), (.82, -8), (.95, -8), (H, -14), (1.6, -8), (E, 0)), hy=T((0, 0), (.6, 8), (H, -8), (1.6, -6), (E, 0)), fr=T((0, 0), (.4, 0), (.62, 8), (1.8, 8), (2.06, 0), (E, 0)), lr=T((0, 0), (.4, 0), (.51, 3), (.62, 0), (1.8, 0), (1.93, 2.5), (2.06, 0), (E, 0)), fl=T((0, 0), (.84, 0), (1.06, -13), (1.92, -13), (2.22, 0), (E, 0)), ll=T((0, 0), (.84, 0), (.95, 6), (1.06, 0), (1.92, 0), (2.07, 3), (2.22, 0), (E, 0)), cr=T((0, 1), (.6, 1), (.98, 1.35), (1.25, 1.3), (1.8, 1), (E, 1)),
        rh=T((0, RH), (.28, (32, 58, -12)), (.55, (30, 78, 2)), (.78, (27, 84, 2)), (.94, (24, 86, -6)), (H, (11, 48, -34), 'hit'), (1.6, (11, 46, -34)), (1.95, (22, 48, -30)), (E, RH)),
        axe=QT((0, ax0), (.28, aim((.45, .85, .1), (0, 0, -1))), (.55, aim((.2, .85, .45), (0, .4, -.9))), (.78, aim((.12, .75, .65), (0, .65, -.75))), (.94, aim((.06, .98, .1), (0, .1, -1))), (1.02, aim((0, .6, -.8), (0, -.8, -.6)), 'lin'), (H, aim((-.05, .05, -1), (0, -1, -.05)), 'hit'), (1.6, aim((-.02, .12, -1), (0, -1, -.12))), (1.95, aim((.25, .55, -.8), (0, -.6, -.7))), (E, ax0)),
        lh=T((0, LH), (.5, (-31, 50, -20)), (.9, (-34, 56, -14)), (H, (-37, 40, 4)), (1.6, (-35, 38, 2)), (E, LH)), rp=T((0, P), (.55, (1, -.4, .2)), (.94, (1, -.2, .1)), (H, (1, -.2, .3)), (1.6, (1, -.3, .3)), (E, P)))
    out.append(F.solve(c, [(0, 'w', C0), (.14, 'w', C0), (.4, 'r', (.35, -.88, .3), .98), (.6, 'r', (.38, -.45, .82), 1), (.76, 'r', (.2, .3, .95), 1), (.9, 'r', (.05, .93, .38), 1), (1.0, 'r', (-.05, .72, -.7), 1), (H, 'w', LAND, 'hit'), (1.62, 'w', LAND), (2.3, 'w', C0), (E, 'w', C0)], both(sparks(SP, E, False, 4, lambda t: 1 + .25 * bump(.8, 1.05, 1.3, 1.8, t)), fx)))
    # ---- 召喚: 頭上で鉄球を2周ぶん回し、左右に雷を落として手下を呼ぶ (1.20 秒)
    ON, E = 1.2, 2.8
    def fx2(t, o, v, ON=ON):
        for q, n in ((1, 'r'), (-1, 'l')): u = ON + (.08 if q < 0 else 0); o['fx_gate_' + n] = flash(M, 'fx_gate_' + n, 5, (62 * q, 0, -18), u, .7, t, .25)
    g = lambda t: bump(.7, ON, 1.7, 2.1, t); hi = aim((.12, .98, -.1), (0, .1, -1)); a0, t0, t1, turns = 110, .62, 1.9, 2.25; whirl = []
    for k in range(int(turns * 8) + 1): u = k / (turns * 8); a = math.radians(a0 - 360 * turns * u); whirl.append((t0 + (t1 - t0) * u, 'r', (math.cos(a), .16, math.sin(a)), 1))
    c = B.clip('summon', E, lean=T((0, 0), (.4, -3), (ON, -5), (1.9, -4), (2.4, 2), (E, 0)), py=T((0, 0), (.4, -3), (ON, -2), (1.9, -2), (2.35, -3), (E, 0)), hd=T((0, 0), (.5, -4), (ON, -12), (1.85, -12), (2.5, 0), (E, 0)), px=lambda t: 1.2 * math.sin((t - .6) * 11) * bump(.5, .8, 1.7, 2.0, t), roll=lambda t: 2 * math.sin((t - .6) * 11 + 1) * bump(.5, .8, 1.7, 2.0, t),
        fr=T((0, 0), (.1, 0), (.3, 5), (2.3, 5), (2.52, 0), (E, 0)), lr=T((0, 0), (.1, 0), (.2, 2.5), (.3, 0), (2.3, 0), (2.41, 2), (2.52, 0), (E, 0)), cr=lambda t: 1 + .4 * g(t) * (1 + .15 * math.sin((t - .7) * 13)),
        rh=T((0, RH), (.26, (33, 60, -12)), (.52, (26, 86, -8)), (.8, (22, 89, -8)), (1.85, (22, 89, -8)), (2.15, (31, 66, -16)), (E, RH)), axe=QT((0, ax0), (.26, aim((.5, .8, -.1), (0, 0, -1))), (.55, hi), (1.9, hi), (2.2, aim((.45, .82, -.35), (0, .3, -1))), (E, ax0)),
        lh=T((0, LH), (.55, (-31, 46, -20)), (ON, (-43, 72, -14)), (1.75, (-43, 73, -14)), (2.3, (-34, 48, -18)), (E, LH)), rp=T((0, P), (.5, (1, -.3, .1)), (1.9, (1, -.3, .1)), (E, P)), lp=T((0, PL), (ON, (-1, -.5, 0)), (1.75, (-1, -.5, 0)), (E, PL)))
    a = math.radians(a0 - 360 * turns); out.append(F.solve(c, [(0, 'w', C0), (.12, 'w', C0), (.34, 'r', (.35, -.9, .2), .98), (.5, 'r', (.3, -.35, .9), 1)] + whirl + [(2.08, 'r', (.75, -.45, .15), 1), (2.3, 'r', (.35, -.93, -.15), .96), (2.55, 'w', C0 + [0, .3, 0]), (E, 'w', C0)], both(sparks(SP, E, False, 5, lambda t: 1 + .6 * g(t)), fx2)))
    E = .5; out.append(F.solve(B.clip('hurt', E, lean=T((0, 0), (.09, -11), (.27, 4), (.5, 0)), yaw=T((0, 0), (.09, 11), (.3, -2), (.5, 0)), roll=T((0, 0), (.09, 3), (.5, 0)), pz=T((0, 0), (.1, 3), (.28, 2), (.5, 0)), py=T((0, 0), (.1, -1.8), (.28, -2.2), (.5, 0)), hd=T((0, 0), (.09, -13), (.26, 7), (.5, 0)), hy=T((0, 0), (.09, -12), (.5, 0)), cr=T((0, 1), (.1, 1.2), (.5, 1)),
        rh=T((0, RH), (.1, RH + [2, 3, -3]), (.5, RH)), lh=T((0, LH), (.1, LH + [-3, 5, -3]), (.5, LH)), axe=QT((0, ax0), (.1, rx(7) @ ax0), (.5, ax0))), [(0, 'w', C0), (E, 'w', C0)]))
    for c in out: c.more = both(c.more, pads(A))
    res = make(M, out, tol=(3.0, .5, .06), fine=(.45, .85))
    if B.short > .2: print('   届かない', round(B.short, 2), B.at)
    if F.over > .5: print('   鎖の長さを超えた (縮めた)', round(F.over, 1))
    return res
