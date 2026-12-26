from gaol_move import *
from gaol import *
import gaol as Z
def droop(p, q, L, n, flr=1.):
    """長さ L の鎖が p から q へ垂れる形: n 等分の点の列 (床より下へは行かない)"""
    p, q = np.array(p, float), np.array(q, float); d = np.linalg.norm(q - p); lo, hi = 0., L; U = np.linspace(0, 1, 41)
    def cur(s): P = p + (q - p) * U[:, None]; P[:, 1] -= 4 * s * U * (1 - U); P[:, 1] = np.maximum(P[:, 1], np.minimum(flr, np.minimum(p[1], q[1]))); return P
    ln = lambda P: np.linalg.norm(np.diff(P, axis=0), axis=1).sum()
    if d < L:
        for _ in range(24):
            m = (lo + hi) / 2
            if ln(cur(m)) < L: lo = m
            else: hi = m
    P = cur(lo); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); t = np.linspace(0, s[-1], n + 1); return np.stack([np.interp(t, s, P[:, i]) for i in range(3)], 1)
def frames(P):
    """鎖の各節の向き。急に裏返らないよう、手前の節から順に最小の回転でつなぐ"""
    R = [Z.basis(P[1] - P[0], (1, 0, .3))]
    for k in range(1, len(P) - 1): R.append(turn(unit(P[k] - P[k - 1]), unit(P[k + 1] - P[k])) @ R[-1])
    return R
def brute_rest(M, n, lk, hand, ball):
    P = droop(np.array(hand), np.array(ball) + [0, 7.8, 0], n * lk, n)
    for k in range(n): M.bones[f'chain_{k + 1}']['origin'] = fl(P[k]); M.bones[f'chain_{k + 1}']['rot'] = euler(frames(P)[k])
    for c in M.cubes:
        if c['bone'].startswith('chain_'): o = np.array(M.bones[c['bone']]['origin']); d = o - np.array(c['origin']); c['a'], c['z'], c['origin'] = fl(d + c['a'] - [0, .5, 0]), fl(d + c['z'] - [0, .5, 0]), fl(o)
def brute_fx(M): Z.keycut(M, (0, 17, 0), 34, 9, 5, n=9, span=120); Z.fxflame(M, 'fx_impact', (0, 16, 0), 6, 2, 4, 2.)
def brute(M):
    K = kin(M, 'right_hand_', ((0, 1, 0), (0, 0, 1)), hang=dict(cloth_front=('front', .5), cloth_back=('back', .5))); K.FOOT = (5.5, 3.2); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; out = Out(); fx = hide(M); B0 = H_(M, 'ball'); P = both(lambda t, o, v: pads(K, o, .35), hem(K)); NL, LK = 7, 3.25; TOP = V(0, 7.8, 0); TOPL = 7.8; RB = 5.5
    grip = lambda o: tip_at(K, o, 'right_hand_', H_(M, 'right_hand_') + [0, 0, 0])
    def chain(ball, spin=None):
        """ball(t, 手) -> 鉄球の中心。鎖を手から球の輪までたるませて置き、球は輪を鎖の側へ向ける"""
        def f(t, o, v):
            h = grip(o); b = np.asarray(ball(t, h), float); d = h - b; far_ = np.linalg.norm(d); sl = ease(NL * LK + TOPL - 5., NL * LK + TOPL - .5, far_); Rt = turn(V(0, 1, 0), unit(d)); g = spin(t) if spin else I3
            Rb = frac(Rt, sl) if spin is None else Rt @ g if sl > .9 else frac(Rt, sl) @ g; put(A, o, 'ball', Rb, b); Q = droop(h, b + Rb @ TOP, NL * LK, NL, .8); F = frames(Q)
            for k in range(NL): L_ = np.linalg.norm(Q[k + 1] - Q[k]); put(A, o, f'chain_{k + 1}', F[k], Q[k], V(1, max(.35, L_ / LK), 1))
        return f
    rest = lambda t, h: B0; REACH = NL * LK + TOPL
    # ---- 待機: 肩で息をし、重い枷を持ち上げては落とす。鎖をぐいと引いて確かめる (1.6 - 2.1)
    L = 3.; br = lambda t: sn(t, L); tug = lambda t: bump(1.5, 1.72, 1.8, 2.15, t)
    out.append(K.clip('idle', L, True, bl=lambda t: .5, py=lambda t: -.6 + .4 * br(t), lean=lambda t: 5 - 2.2 * br(t), roll=lambda t: 1.5 * sn(t, L, 1, 1) - 3 * tug(t), yaw=lambda t: -5 * tug(t), hd=lambda t: -4 + 3 * br(t - .25), hy=lambda t: 6 * sn(t, L, 1, 2) - 14 * tug(t), rh=lambda t: R0 + [.3 * br(t), .7 * br(t) + .3, 0] + V(-.5, 2.6, -1) * tug(t), lh=lambda t: L0 + [-.3 * br(t), .7 * br(t) + .3, 0], more=both(P, dangle(K, ['keys'], L, True, .8), chain(rest), fx)))
    # ---- 歩き: 重く左右へ倒れこみ、鉄球を引きずる。鎖は1歩ごとに張ってゆるむ
    L = 1.3; s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('walk', L, True, bl=lambda t: .5, py=lambda t: -1.3 + .8 * math.cos(4 * math.pi * t / L + .8), px=s(1.7, 1, 2.2), lean=s(2, 2, .4, 9), yaw=s(7, 1, 1.2), roll=s(6, 1, 2.4), hd=s(2, 2, 1, -6), hy=s(-5, 1, 1.2), hr=s(-4, 1, 2.4), **legs(L, 4., 2.1, toe=9), rh=lambda t: R0 + [.5, .8 + s(.6, 2, .4)(t), s(1.6, 1, 1.5)(t) + 3], lh=lambda t: L0 + [-.2, .8 + s(.6, 2, .9)(t), s(3.4, 1, 1.5 + math.pi)(t)], more=both(P, dangle(K, ['keys'], L, True, 1.8), chain(lambda t, h: B0 + V(s(.8, 1, 1)(t), .25 * abs(math.sin(2 * math.pi * t / L)), 3.5 + s(1.8, 1, .4)(t)), lambda t: rz(s(7, 1, 2)(t)) @ rx(s(9, 1, .5)(t))), fx)))
    # ---- 鎖を引いて鉄球を後ろへ浮かせ (0.20 - 0.47)、体ごと回して前を横になぐ (0.60 秒)。球は左へ抜けて床に落ち、引き戻す
    E, h = 1.10, .60; ang = T((0, 0), (.2, 0), (.47, 0), (h, 1, 'lin'), (.7, 1.75), (.78, 1.9), (E, 1.9))
    kw = poses(K, E, (.22, dict(py=-1.6, pz=1, lean=12, yaw=-34, roll=5, hy=30, rh=(16, 13, 3), lh=(-9, 15, -9))), (.47, dict(py=-1.8, pz=1.8, lean=6, yaw=-62, roll=-6, hy=50, hd=-3, rh=(17.5, 17, 1), lh=(-6, 17, -10))), (h, dict(py=-2.2, pz=1.2, lean=12, yaw=4, roll=-3, hy=0, hd=-6, rh=(8, 17, -13), lh=(-15, 13, 2))), (.72, dict(py=-2, pz=.8, lean=12, yaw=46, roll=5, hy=-28, hd=-4, rh=(4, 16, -17), lh=(-16, 12, 5))), (.84, dict(py=-1.4, pz=.6, lean=10, yaw=32, roll=4, hy=-20, rh=(12, 14, -13), lh=(-15, 11, 3))), rp=pole(K, 'right', (1, .3, .5), E), sr=T((0, 0), (.1, 0), (.26, 1.5), (.84, 1.5), (1., 0), (E, 0)), sl=T((0, 0), (.3, 0), (.44, -1.5), (.88, -1.5), (1.04, 0), (E, 0)), fl=T((0, 0), (.3, 0), (.44, -3), (.88, -3), (1.04, 0), (E, 0)), lr=lambda t: 1.4 * (bump(.1, .16, .2, .26, t) + bump(.84, .9, .95, 1., t)), ll=lambda t: 1.4 * (bump(.3, .36, .4, .44, t) + bump(.88, .94, .98, 1.04, t)))
    ORB = P3((0, B0), (.2, B0 + V(1, .3, -1)), (.36, (27, 10, 19)), (.47, (33, 13, 9)), (.54, (31, 13.5, -19)), (h, (3, 12.5, -33)), (.66, (-23, 11.5, -26)), (.74, (-32, 7.5, -8)), (.82, (-31, 5.8, 5)), (.9, (-13, 5.8, -22)), (.98, (12, 5.8, -21)), (1.05, (26, 5.8, -4)), (E, B0))
    def orb(t, h_): p = ORB(t); d = p - h_; l = np.linalg.norm(d); return h_ + d * min(1, REACH / l)
    mk = lambda m: K.clip('attack', E, more=both(P, dangle(K, ['keys'], E, False, 1.5, ((h, 20),)), chain(orb), m, fx), **kw)
    out.append(mk(trail(K, mk, 'ball', B0, h, 5, 34, back=.07, on=.08, off=.18)))
    # ---- 鎖をたぐって頭上で2回し (0.30 - 1.05)、伸び上がり、前の床へ叩き付ける (1.20 秒)
    E, h = 1.80, 1.20; th = lambda t: 2 * math.pi * (2.25 * ease(.18, 1.32, t) / ease(.18, 1.32, 1.05)); W_ = lambda t: ease(.2, .42, t) * (1 - ease(1.05, 1.1, t))
    HUB = lambda t: V(6, 43.5, -4)
    def whirl(t): a = th(t) + math.pi * .75; r = 21 + 2 * ease(.4, .9, t); return HUB(t) + V(r * math.sin(a), 1.8 * math.sin(a + 1) - 1.5, -r * math.cos(a))
    p1 = whirl(1.05); FALL = P3((1.05, p1), (1.12, (5, 62, 4)), (1.165, (3, 48, -29)), (h, (1, 6, -47), 'hit'), (1.42, (1, 6, -47)), (1.56, (18, 13, -20)), (1.68, (25, 11, 5)), (E, B0)); LIFT = P3((0, B0), (.12, B0 + V(0, .5, -.5)), (.27, (28, 22, 10)), (.42, whirl(.42)), (E, whirl(.42)))
    def orb2(t, h_): p = whirl(t) if .42 <= t <= 1.05 else LIFT(t) if t < .42 else FALL(t); d = p - h_; l = np.linalg.norm(d); return h_ + d * min(1, REACH / l)
    q = lambda t: ease(.25, .45, t) * (1 - ease(1., 1.1, t))
    kw = poses(K, E, (.2, dict(py=-1.8, pz=.5, lean=10, yaw=-24, roll=5, hy=20, rh=(17.5, 18, -5), lh=(-10, 14, -8))), (.42, dict(py=-.6, pz=.8, lean=-4, yaw=-6, roll=0, hy=4, hd=4, rh=(13.5, 35.5, -4), lh=(-16, 15, -5))), (1.0, dict(py=-.4, pz=1.4, lean=-7, yaw=-8, roll=0, hy=6, hd=4, rh=(13, 36.5, -4), lh=(-16.5, 16, -5))), (1.12, dict(py=.6, pz=2.6, lean=-15, yaw=-10, hy=8, hd=4, rh=(8.5, 37.5, 1), lh=(-14, 22, -9))), (h, dict(py=-3.4, pz=-3.6, lean=37, yaw=12, hy=-4, hd=-20, rh=(5.5, 18.5, -14.5), lh=(-15.5, 15, -1)), 'hit'), (1.42, dict(py=-3.2, pz=-3.4, lean=35, yaw=11, hy=-4, hd=-17, rh=(5.5, 18, -14.2), lh=(-15.5, 14, -1))), (1.6, dict(py=-1.8, pz=-.6, lean=14, yaw=-6, hd=-5, rh=(12, 17, -8), lh=(-14, 12, -3))), rp=pole(K, 'right', (1, .1, .4), E), sr=T((0, 0), (.08, 0), (.22, 1.6), (1.5, 1.6), (1.68, 0), (E, 0)), lr=lambda t: 1.4 * (bump(.08, .13, .17, .22, t) + bump(1.5, 1.57, 1.62, 1.68, t)), **stride(E, 1.0, 1.17, 1.46, 1.66, 'l', 2.4, -4.5))
    add(kw, px=lambda t: 1.1 * q(t) * math.sin(th(t)), roll=lambda t: 4.5 * q(t) * math.sin(th(t) + 1), hr=lambda t: 5 * q(t) * math.sin(th(t)), py=lambda t: jolt(t, h, .6))
    kw['rh'] = (lambda g: lambda t: g(t) + q(t) * V(1.8 * math.sin(th(t) + 2.4), 0, -1.8 * math.cos(th(t) + 2.4)))(kw['rh'])
    def boom(t, o, v):
        if h - .01 < t < 1.5: u = (t - h + .01) / .31; fxset(M, o, 'fx_impact', ry(40 * u), V(1, .2, -46), V(3.5 + 3 * u, 4 * math.sin(math.pi * min(1, .25 + .75 * u)), 3.5 + 3 * u) * (1 - u ** 4))
    out.append(K.clip('slam', E, more=both(P, dangle(K, ['keys'], E, False, 1.5, ((h, 30),)), chain(orb2), boom, fx), **kw))
    hurts(K, out, .5, both(P, dangle(K, ['keys'], .5, False, 1.5, ((.06, 20),)), chain(rest), fx), 1.1, (.6, 1.6, 1), (-.6, 1.8, -1)); a = done(K, M, out, {}, 'right_hand_', tol=(1.2, .08, .02)); hits(K, 'attack', ['ball'], .6, 2.4); hits(K, 'slam', ['ball'], 1.2, 3.5)
    for n, ts in (('attack', (.36, .47, .54, .6, .66, .74, .82, .94)), ('slam', (.2, .3, .42, .6, .9, 1.05, 1.12, 1.165, 1.2, 1.56, 1.68))): W_ = [K.A.rig.world(pose_at(ANIMS[n][1], t)) for t in ts]; print('  ', n, '手と球の間 (鎖の長さ %.1f)' % REACH, [(t, round(float(np.linalg.norm(w['ball'][1] - w['right_hand_'][1])), 1), round(low(K, n, 'ball', [t])[0], 1)) for t, w in zip(ts, W_)])
    return a
def H_(M, b): return np.array(M.bones[b]['origin'], float)
def captain_fx(M):
    q = np.array(LHAND_(M)); M.bone('fx_chain', 'root', fl(q)); Z.links(M, 'fx_chain', 'fc', [q, q - [0, 13, 0]], 2, 3.75); Z.trinket(M, 'fx_chain', 'fc_o', q - [0, 12.5, 0], Z.circ(11, 2.4, (100, 150)), Z.IRN, (0, 30, 0), 1.2, t=1)
    Z.keycut(M, (0, 28, 0), 40, 10, 6, n=11, span=130); Z.fxflame(M, 'fx_wisp', (0, 28, 0), 5, 2, 3, 1.6)
def LHAND_(M): return (0, 32, 0)
def captain(M):
    K = kin(M, 'halberd', ((0, 1, 0), (1, 0, 0)), hang=dict(cloth_front=('front', .6), cloth_back=('back', .5), cloth_right=('side', .5), cloth_left=('side', .5), tail_right=('back', .6), tail_left=('back', .6))); K.FOOT = (7, 3); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; out = Out(); fx = hide(M); K.TIPR = HB_ = H_(M, 'halberd'); P = both(lambda t, o, v: pads(K, o, .35), hem(K)); B0 = K.AX; W0 = A.W0['halberd'][0]; HB = H_(M, 'halberd'); D = ['keys', 'hook', 'lantern']
    def cape(L, loop, a=1., back=lambda t: 0.): return lambda t, o, v: [o.__setitem__(b, (A.local(b) @ rx(num(back(t)) * g - v['lean'] * .5 * (b == 'cape_1') + 4 * a * env(t, L, loop) * sn(t, L, 1, p)) @ rz(2 * a * env(t, L, loop) * sn(t, L, 1, p + 1)), None, None)) for b, p, g in (('cape_1', 0, 1.), ('cape_2', -1.2, .7))]
    plant = lambda t, o, v: None
    # ---- 待機: 斧槍を杖のように立て、灯り籠をゆっくり掲げて左右を照らす
    L = 3.; br = lambda t: sn(t, L); lift_ = lambda t: bump(.5, 1.05, 1.9, 2.5, t); G0 = HB - V(0, 0, 0); hold_ = dict(wf=one, hw=one)
    out.append(K.clip('idle', L, True, **hold_, bl=lambda t: .45, py=lambda t: -.3 + .3 * br(t), lean=lambda t: 1 - 1.2 * br(t), yaw=lambda t: 5 * lift_(t), hd=lambda t: -3 + 1.5 * br(t - .25), hy=lambda t: 16 * bump(.7, 1.1, 1.3, 1.7, t) - 12 * bump(1.5, 1.8, 2.1, 2.6, t), axe=lambda t: W0, lh=lambda t: L0 + V(-1.5, 7.5, -4) * lift_(t) + [0, .5 * br(t), 0], more=both(P, dangle(K, D, L, True, .6), cape(L, True), fx)))
    # ---- 歩き: 大股で、石突きを1周に1回つく。灯り籠が揺れる
    L = 1.2; s = lambda *a, **k: wave(L, *a, **k); tap = lambda t: bump(.1, .38, .46, .62, t)
    out.append(K.clip('walk', L, True, bl=lambda t: .5, py=lambda t: -1.4 + .8 * math.cos(4 * math.pi * t / L + .8), px=s(1, 1, 2.2), lean=s(1.4, 2, .4, 5), yaw=s(5, 1, 1.2), roll=s(3, 1, 2.4), hd=s(1.4, 2, 1, -4), hy=s(-4, 1, 1.2), **legs(L, 6.5, 3., toe=16), wf=one, hw=one, rh=lambda t: R0 + V(.8 + s(.6, 1, 2.2)(t), .5 + 3 * tap(t), s(2.2, 1, 1.1)(t) - .5), axe=lambda t: rx(s(5, 1, 1.3)(t)) @ rz(-2) @ W0, lh=lambda t: L0 + [-.5, s(.6, 2, .9)(t) + .3, s(2.6, 1, 1.5 + math.pi)(t)], more=both(P, dangle(K, D, L, True, 1.8), cape(L, True, 1.6, lambda t: -8), fx)))
    # ---- 斧槍を右後ろへ寝かせて深くひねり (0.30 - 0.52)、低く踏みこんで大きく横へ薙ぐ (0.65 秒)
    E, h = 1.20, .65
    kw = poses(K, E, (.3, dict(py=-2.6, pz=2, lean=8, yaw=-42, roll=4, hy=36, hd=-2, rh=(17.5, 26, 1), axe=((.95, .25, .5), (.2, -.2, -1)), lh=(-9, 28, -13))), (.52, dict(py=-3.2, pz=2.6, lean=6, yaw=-60, roll=5, hy=50, hd=-2, rh=(16.5, 26.5, 4), axe=((.8, .2, .75), (.6, -.1, -.8)), lh=(-7, 29, -13.5))), (.6, dict(py=-3.4, pz=1.5, lean=11, yaw=-22, roll=0, hy=16, rh=(16, 26, -5), axe=((.95, .06, -.5), (-.4, 0, -1)), lh=(-11, 27, -9))), (h, dict(py=-3.6, pz=1, lean=14, yaw=12, roll=-3, hy=-12, hd=-6, rh=(10, 26, -8), axe=((.42, .02, -1), (-1, 0, -.42)), lh=(-14, 26, -1)), 'lin'), (.74, dict(py=-3.4, pz=.6, lean=13, yaw=48, roll=-5, hy=-36, hd=-4, rh=(1.5, 27, -13), axe=((-.75, .06, -.7), (-.7, 0, .75)), lh=(-14.5, 25, 4))), (.86, dict(py=-3, pz=.4, lean=11, yaw=54, roll=-4, hy=-40, rh=(0, 27, -12), axe=((-.95, .12, -.35), (-.35, 0, .95)), lh=(-14, 25, 4))), (1.04, dict(py=-1.4, pz=-.8, lean=4, yaw=18, roll=0, hy=-14, rh=(10, 25, -9), axe=((-.2, .95, -.4), (.9, .2, .1)), lh=(-12, 25, -6))), **stride(E, .48, .64, .9, 1.1, 'l', 2.6, -5), sr=T((0, 0), (.1, 0), (.26, 1.6), (.96, 1.6), (1.14, 0), (E, 0)), fr=T((0, 0), (.1, 0), (.26, 2.5), (.96, 2.5), (1.14, 0), (E, 0)), lr=lambda t: 1.6 * (bump(.1, .16, .2, .26, t) + bump(.96, 1.03, 1.08, 1.14, t)), rp=pole(K, 'right', (1, -.5, .5), E))
    out.append(swept(K, 'swing', E, kw, both(P, dangle(K, D, E, False, 1.4, ((h + .05, 24),)), cape(E, False, 1.5, T((0, 0), (.5, 4), (h, -26), (.8, -20), (E, 0))), fx), 'halberd', HB + V(8, 24, 0), h, 6, 40, back=.06, on=.07, off=.2))
    # ---- 斧槍を床に突き立てて手を離し (0.18)、腰の鎖をつかみ (0.36)、頭の横で回し (0.45 - 0.88)、前へ投げる (1.00 秒)。柄を握り直す
    E, h = 1.60, 1.00; hv = lambda t: 1.; SPOT = A.W0['halberd'][1] + V(4.5, .3, 1.5); wr = lambda t: ease(.12, .2, t) * (1 - ease(1.32, 1.4, t)); spinw = lambda t: 2 * math.pi * 2.5 * ease(.4, 1.12, t) / ease(.4, 1.12, .9)
    kw = poses(K, E, (.16, dict(yaw=-8, rh=R0 + [4., 1.7, 0])), (.36, dict(py=-1.8, pz=0, lean=12, yaw=26, roll=-3, hy=-16, hd=-6, rh=(-1.5, 25, -12), lh=(-13, 27, -5))), (.5, dict(py=-1, pz=1, lean=0, yaw=-10, roll=2, hy=8, hd=0, rh=(12.5, 38, -4), lh=(-12, 29, -8))), (.88, dict(py=-1.6, pz=2.6, lean=-9, yaw=-34, roll=4, hy=32, hd=2, rh=(13.5, 39, 1), lh=(-8.5, 32, -12))), (h, dict(py=-3, pz=-4.2, lean=18, yaw=30, roll=-4, hy=-26, hd=-6, rh=(5, 34, -14.5), lh=(-14.5, 26, 1)), 'hit'), (1.18, dict(py=-2.8, pz=-4, lean=17, yaw=28, roll=-3, hy=-24, hd=-5, rh=(5, 32.5, -14.5), lh=(-14.5, 25.5, 0))), (1.38, dict(py=-.6, pz=-.4, lean=2, yaw=-4, roll=0, hy=2, hd=0, rh=R0 + [4., .6, .5], lh=(-12, 25, -7))), **stride(E, .84, .98, 1.2, 1.36, 'l', 2.4, -7), rp=pole(K, 'right', (1, -.1, .5), E), wf=one)
    add(kw, rh=lambda t: 1.6 * bump(.45, .55, .82, .95, t) * V(0, -math.cos(spinw(t)), -math.sin(spinw(t))))
    def rope(t, o, v):
        """右手の鎖: 腰から外して頭の横で回し、投げた瞬間に消える (飛ぶ鎖はゲーム側)"""
        if t < .3: o['hook'] = (*o['hook'][:2], ONE); return
        g = 1 - ease(.36, .38, t) if t < .8 else ease(1.42, 1.56, t); o['hook'] = (*o['hook'][:2], ONE * g)
        if .36 < t < h + .012:
            k = ease(.36, .42, t); a = spinw(t); hd_ = near_pose(A, o, 'right_forearm'); p = hd_[0] @ (K.TIPR - H_(M, 'right_forearm')) + hd_[1]; w_ = ease(.42, .55, t) * (1 - ease(.93, h, t)); dn = V(0, -1, 0); d = unit(V(.16, -math.cos(a), -math.sin(a)) * w_ + dn * (1 - ease(.4, .55, t)) + V(-.05, .1, -1) * ease(.93, h, t) + 1e-3); put(A, o, 'fx_chain', Z.basis(-d, (1, 0, 0)), p, V(1, 1, 1) * k * (1.25 if t > .9 else 1.))
    more = both(P, loose(K, 'halberd', wr, lambda t: SPOT, lambda t: rz(1.2 * math.sin(16 * t) * math.exp(-5 * max(0, t - .2)) * wr(t)) @ W0), dangle(K, D, E, False, 1.2, ((.42, 14), (h, 22))), rope, cape(E, False, 1.5, T((0, 0), (.88, 5), (h, -20), (1.2, -14), (E, 0))), fx)
    out.append(K.clip('chain', E, more=more, **kw))
    hurts(K, out, .45, both(P, dangle(K, D, .45, False, 1.5, ((.05, 24),)), cape(.45, False, 2), fx), 1.2, (.8, 1.8, 1.2), (-1, 2, -1)); a = done(K, M, out, {}, 'halberd', tol=(1.2, .08, .02)); hits(K, 'swing', ['halberd'], .65, 2.8); print('   石突き', low(K, 'idle', 'halberd', (0, 1, 2)), low(K, 'walk', 'halberd', (0, .3, .42, .6, .9)), low(K, 'chain', 'halberd', (.1, .2, .5, 1.2, 1.4))); return a
