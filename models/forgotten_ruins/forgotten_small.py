"""忘却の遺跡界の小型の敵6体のアニメーション。名前・長さ・当たる瞬間は計画書のとおり。手の位置は胸が起きているときのモデルの座標 (右+ 上+ 前-)。"""
from forgotten_move import *

def sentinel(M):
    K = kin(M, 'axe', ((0, 1, 0), (0, 0, -1)), hang=dict(beard=('free', .6))); K.FOOT = (6, 4); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; B0 = K.AX; aim = lambda d, e: A.aim('axe', d, e); out = Out(); fx = hide(M)
    P = lambda t, o, v: pads(K, o, .3); H = np.array(M.bones['axe']['origin'], float)
    L = 2.8; w = lambda *a, **k: wave(L, *a, **k); br = lambda t: math.sin(2 * math.pi * t / L)
    out.append(K.clip('idle', L, True, bl=lambda t: .4, py=lambda t: -.4 + .3 * br(t), lean=lambda t: 3 - 1.5 * br(t), roll=w(.8, ph=1), hd=lambda t: -1 + 2 * br(t - .2), hy=w(7, ph=2.2), rh=lambda t: R0 + [.3 * br(t), .4 * br(t) + 2, 0], lh=lambda t: L0 + [-.4 * br(t), .5 * br(t) + .4, 0], axe=lambda t: rx(1.2 * br(t - .3)) @ B0, more=both(P, pulse(L, a=.05), fx)))
    L = 1.1; s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('walk', L, True, bl=lambda t: .5, py=lambda t: -1. + .55 * math.cos(4 * math.pi * t / L + .8), px=s(.9, 1, 2.2), lean=s(1.5, 2, .4, 9), yaw=s(7, 1, 1.2), roll=s(4, 1, 2.4), hd=s(1.5, 2, 1, -5), hy=s(-5, 1, 1.2), **legs(L, 4.6, 2.2), wf=lambda t: .7, rh=lambda t: R0 + [.5, 4 + s(.5, 2, .4)(t), s(2.2, 1, 1.5, -.5)(t)], lh=lambda t: L0 + [0, s(.6, 2, .4, .8)(t), s(3.4, 1, 1.5 + math.pi)(t)], axe=lambda t: rx(s(5, 1, 1)(t)) @ B0, more=both(P, pulse(L, a=.04, n=2), fx)))
    # ---- 右後ろへ大きく担いで、体ごと正面へ叩き割る (0.35 秒)
    E, h = .70, .35
    sl = T((0, 0), (.22, 0), (h, -6), (.5, -6), (E, 0)); slide = lambda t, o, v: o.__setitem__('axe', (o['axe'][0], o['axe'][0] @ np.array([0, num(sl(t)), 0]), None))
    def mk(m): return K.clip('attack', E, wf=lambda t: 1, bl=lambda t: .45, py=T((0, 0), (.2, .2), (.27, .2), (h, -3, 'hit'), (.46, -3), (E, 0)), pz=T((0, 0), (.22, 1.4), (h, -2.4, 'hit'), (.48, -2.4), (E, 0)), lean=T((0, 0), (.2, -11), (.27, -13), (h, 24, 'hit'), (.45, 25), (E, 0)), yaw=T((0, 0), (.2, -34), (.27, -36), (h, 14, 'hit'), (.45, 20), (E, 0)), roll=T((0, 0), (.22, 8), (h, -7), (E, 0)), hd=T((0, 0), (.24, 8), (h, -20), (.45, -20), (E, 0)), hy=T((0, 0), (.22, 28), (h, -10), (E, 0)),
        fl=T((0, 0), (.12, 0), (.31, -6), (.5, -6), (.66, 0), (E, 0)), ll=lambda t: 2.4 * bump(.12, .2, .24, .32, t) + .8 * bump(.5, .57, .6, .67, t), fr=T((0, 0), (.1, 1.5), (.55, 1.5), (E, 0)), tr=lambda t: 18 * bump(.26, .35, .46, .62, t),
        rh=P3((0, R0), (.09, (20.5, 17, -3)), (.2, (21, 30, 5)), (.27, (20.5, 31.5, 5.5)), (.31, (16, 32, -8)), (h, (6, 24, -13.5), 'hit'), (.45, (3.5, 22.5, -13)), (.58, (10, 15, -9)), (E, R0)), rp=pole(K, 'right', (1, -.4, .3), E), lh=P3((0, L0), (.22, (-13, 19, -9)), (h, (-17, 19, 4)), (.48, (-16, 17, 4)), (E, L0)), lp=pole(K, 'left', (-1, -.2, .5), E),
        axe=QT((0, B0), (.2, aim((.6, .5, .62), (.1, .75, -.65))), (.27, aim((.55, .5, .67), (.1, .8, -.6))), (.31, aim((.25, .75, -.6), (-.1, .6, .8 - 1.6))), (h, aim((-.12, -.06, -1), (-.1, -1, .06)), 'hit'), (.45, aim((-.32, -.14, -.95), (-.15, -.97, .2))), (.58, aim((-.7, .02, -.7), (.05, -.95, .1))), (E, B0)), more=both(P, slide, glow1('core', lambda t: 1 + .22 * bump(.05, .28, .4, .6, t)), m, fx))
    tr = trail(K, mk, 'axe', H + [0, 14, -8], h, 7, 30); out.append(mk(both(tr, spray(M, 'fx_chips', (-1, 0, -27), 4, h, off=.12))))
    E = .42; out.append(K.clip('hurt', E, bl=lambda t: .4, py=T((0, 0), (.1, -.8), (E, 0)), pz=T((0, 0), (.09, 1.6), (E, 0)), lean=T((0, 0), (.08, -12), (.24, 4), (E, 0)), yaw=T((0, 0), (.09, 10), (E, 0)), roll=T((0, 0), (.09, -5), (E, 0)), hd=T((0, 0), (.08, -10), (.22, 6), (E, 0)), hr=T((0, 0), (.08, -9), (E, 0)), rh=P3((0, R0), (.1, R0 + [1.5, 2.5, 1]), (E, R0)), lh=P3((0, L0), (.1, L0 + [-1, 4, -3]), (E, L0)), more=both(P, glow1('core', T((0, 1), (.07, .7), (.16, 1.2), (E, 1))), fx)))
    return done(K, M, out, dict(attack=h), 'axe')

def tomb(M):
    K = kin(M, 'axe', ((0, 1, 0), (0, 0, -1)), hang=dict(cloth_front=('front', .7), cloth_back=('back', .7), cloth_right=('side', .4), cloth_left=('side', .4), arm_chain=('free', 1), axe_chain=('free', .6))); K.FOOT = (5.2, 3); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; B0 = K.AX; aim = lambda d, e: A.aim('axe', d, e); out = Out(); fx = hide(M); H = np.array(M.bones['axe']['origin'], float); G0 = A.rel('shield')
    P = lambda t, o, v: pads(K, o, .4)
    def flame(L, a=.1, n=4): return lambda t, o, v: o.__setitem__('fire', (ry(5 * math.sin(2 * math.pi * 2 * t / L)), None, np.array([1 + .05 * math.sin(2 * math.pi * n * t / L), 1 + a * math.sin(2 * math.pi * n * t / L + 1), 1])))
    def shield(R): return lambda t, o, v: o.__setitem__('shield', (K.shield_parent(o).T @ R(t), None, None))
    def par(o): return o['left_arm'][0] @ o['left_forearm'][0]
    K.shield_parent = par
    def slide(f): return lambda t, o, v: o.__setitem__('axe', (o['axe'][0], o['axe'][0] @ np.array([0, num(f(t)), 0]), None))
    L = 2.6; w = lambda *a, **k: wave(L, *a, **k); br = lambda t: math.sin(2 * math.pi * t / L)
    out.append(K.clip('idle', L, True, bl=lambda t: .4, py=lambda t: -.3 + .25 * br(t), lean=lambda t: 2 - 1.4 * br(t), hd=lambda t: 1.5 * br(t - .2), hy=w(8, ph=1.6), hr=w(2, ph=.5), rh=lambda t: R0 + [0, .2 * br(t) + 1.3, 0], axe=lambda t: rz(.8 * br(t)) @ B0, lh=lambda t: L0 + [0, .4 * br(t) + .3, 0], more=both(P, flame(L), shield(lambda t: rx(1.5 * br(t - .2)) @ G0), fx)))
    L = 1.0; s = lambda *a, **k: wave(L, *a, **k); car = aim((.2, .94, .2), (-.6, .1, -.7))
    out.append(K.clip('walk', L, True, bl=lambda t: .5, py=lambda t: -.8 + .45 * math.cos(4 * math.pi * t / L + .8), px=s(.6, 1, 2.2), lean=s(1.4, 2, .4, 8), yaw=s(5, 1, 1.2, 6), roll=s(2.6, 1, 2.4), hd=s(1.4, 2, 1, -5), hy=s(-4, 1, 1.2, -5), **legs(L, 4.4, 1.9), rh=lambda t: np.array([13, 24 + s(.4, 2, .6)(t), -4 + s(1.2, 1, 1.4)(t)]), axe=lambda t: rx(s(3, 2, .4)(t)) @ car, lh=lambda t: np.array([-10.5, 20 + s(.5, 2, .4)(t), -6 + s(.8, 1, 4.4)(t)]), more=both(P, flame(L, .12, 2), shield(lambda t: ry(-10) @ rx(s(2, 2)(t)) @ G0), fx)))
    # ---- 頭上へ高く振りかぶり、右上から左下へ斜めに斬り下ろす (0.45 秒)
    E, h = .90, .45
    def mk(m): return K.clip('attack', E, wf=lambda t: 1, bl=lambda t: .45, py=T((0, 0), (.24, .3), (.36, .3), (h, -2.4, 'hit'), (.58, -2.6), (E, 0)), pz=T((0, 0), (.24, 1.6), (.36, 1.8), (h, -1.5, 'hit'), (.6, -1.5), (E, 0)), lean=T((0, 0), (.24, -11), (.36, -14), (h, 23, 'hit'), (.58, 24), (E, 0)), yaw=T((0, 0), (.24, -26), (.36, -30), (h, 14, 'hit'), (.58, 26), (E, 0)), roll=T((0, 0), (.3, 9), (h, -8), (E, 0)), hd=T((0, 0), (.3, 6), (h, -22), (.58, -22), (E, 0)), hy=T((0, 0), (.28, 24), (h, -10), (.58, -18), (E, 0)),
        fl=T((0, 0), (.2, 0), (.42, -7), (.64, -7), (.84, 0), (E, 0)), ll=lambda t: 2.4 * bump(.2, .29, .34, .43, t) + 1 * bump(.64, .72, .76, .85, t), fr=T((0, 0), (.16, 1.5), (.7, 1.5), (E, 0)), tr=lambda t: 22 * bump(.36, .46, .6, .78, t),
        rh=P3((0, R0), (.12, (17, 26, -7)), (.24, (14.5, 34, -1.5)), (.36, (13, 35.5, 1)), (.405, (12, 33, -8)), (h, (7.5, 26, -9.5), 'hit'), (.58, (3.5, 22, -9.5)), (.74, (10.5, 24.5, -7)), (E, R0)), rp=pole(K, 'right', (1, -.2, .5), E), axe=QT((0, B0), (.12, aim((.2, .95, .2), (-.6, .2, -.7))), (.24, aim((.3, .8, .5), (-.2, .55, -.8))), (.36, aim((.25, .62, .74), (-.15, .75, -.6))), (.405, aim((.3, .8, -.5), (-.35, -.35, -.85))), (h, aim((-.12, -.42, -.9), (-.42, -.82, .42)), 'hit'), (.58, aim((-.72, -.12, -.62), (-.6, -.5, .6))), (.74, aim((-.1, .75, -.6), (-.7, -.4, -.5))), (E, B0)),
        lh=P3((0, L0), (.26, (-9, 23, -9)), (h, (-13, 21, 1)), (.6, (-13, 20, 1.5)), (E, L0)), lp=pole(K, 'left', (-1, -.4, .5), E), more=both(P, lambda t, o, v: o.__setitem__('fire', (I3, None, np.array([1 + .1 * bump(.1, .36, .5, .8, t), 1 + .35 * bump(.1, .38, .5, .8, t), 1 + .1 * bump(.1, .36, .5, .8, t)]))), slide(T((0, 0), (.24, 1), (h, -6), (.62, -5), (E, 0))), shield(QT((0, G0), (.26, ry(-14) @ G0), (h, ry(34) @ G0), (.6, ry(36) @ G0), (E, G0))), m, fx))
    tr = trail(K, mk, 'axe', H + [0, 14, -9], h, 9, 36); out.append(mk(tr))
    E = .42; out.append(K.clip('hurt', E, bl=lambda t: .4, py=T((0, 0), (.1, -.9), (E, 0)), pz=T((0, 0), (.09, 1.4), (E, 0)), lean=T((0, 0), (.08, -12), (.24, 4), (E, 0)), yaw=T((0, 0), (.09, 9), (E, 0)), roll=T((0, 0), (.09, -5), (E, 0)), hd=T((0, 0), (.08, -8), (.22, 6), (E, 0)), hr=T((0, 0), (.08, -14), (.22, 6), (E, 0)), hy=T((0, 0), (.08, 12), (E, 0)), rh=P3((0, R0), (.1, R0 + [.5, 1.5, 1]), (E, R0)), axe=QT((0, B0), (.1, rz(-7) @ B0), (E, B0)), lh=P3((0, L0), (.1, L0 + [1.5, 2, -1.5]), (E, L0)), more=both(P, lambda t, o, v: o.__setitem__('fire', (I3, None, np.array([1, 1 - .45 * bump(0, .06, .14, .34, t), 1]))), shield(QT((0, G0), (.1, rx(-8) @ G0), (E, G0))), fx)))
    return done(K, M, out, dict(attack=h), 'axe')

def stringed(M, K, b, names, st, more_arrow=None):
    """弦と矢: names = {弦の骨}。nock(t): ローカルの弦の位置 (つかみの骨から)"""
    G = np.array(M.bones[b]['origin'], float); N0 = np.array(M.bones['arrow']['origin'], float) - G; TP = {n: np.array(M.bones[n]['origin'], float) - G for n in names}
    def bow(nock, arrow=lambda t: 1, bend=lambda t: 0):
        def f(t, o, v):
            n = np.asarray(nock(t), float)
            for k, p in TP.items(): d0, d = N0 - p, n - p; o[k] = (turn(unit(d0), unit(d)) @ K.A.local(k), None, np.array([1, np.linalg.norm(d) / np.linalg.norm(d0), 1]))
            o['arrow'] = (I3, n - N0, ONE * max(.01, num(arrow(t))))
        return f
    return N0, bow

def arbalist(M):
    K = kin(M, 'bow', ((0, 1, 0), (0, 0, 1))); K.leg = {}; A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; B0 = K.AX; aim = lambda d, e: A.aim('bow', d, e); out = Out(); fx = hide(M); H0 = B0.T @ (L0 - R0); N0, bow = stringed(M, K, 'bow', ('string_right', 'string_left'), None); ST = np.array([0, 6.25, 2.6])
    LG = {}
    for s, n in ((1, 'right'), (-1, 'left')):
        for e, z in (('', -1), ('_hind', 1)): b = n + e; W = A.W0; hip, kn, an = (W[f'{b}_{q}'][1] for q in ('leg', 'shin', 'foot')); u = unit(an - hip); LG[b] = dict(hip=hip, L1=np.linalg.norm(kn - hip), L2=np.linalg.norm(an - kn), an=an, S0=W[f'{b}_shin'][0], T0=W[f'{b}_leg'][0], F0=W[f'{b}_foot'][0], d0=unit(kn - hip), e0=unit(an - kn), pole=unit((kn - hip) - u * ((kn - hip) @ u)))
    bp = np.array(M.bones['body']['origin'], float)
    def four(foot):
        """四本脚: foot(名前, t) = 足先のずれ。付け根は胴に付いて動く"""
        def f(t, o, v):
            Rb, pos = o['body'][0], np.asarray(o['body'][1], float)
            for b, q in LG.items():
                hip = bp + pos + Rb @ (q['hip'] - bp); an = q['an'] + np.asarray(foot(b, t), float); kn, short = ik(hip, an, q['L1'], q['L2'], q['pole'])
                if short > K.short: K.short = short; K.at = (b, round(t, 2))
                Tm = turn(q['d0'], unit(kn - hip)) @ q['T0']; Sm = turn(q['e0'], unit(an - kn)) @ q['S0']; o[f'{b}_leg'] = (Tm, hip - q['hip'], None); o[f'{b}_shin'] = (Tm.T @ Sm, None, None); o[f'{b}_foot'] = (Sm.T @ q['F0'], None, None)
        return f
    still = lambda b, t: (0, 0, 0); P = lambda t, o, v: pads(K, o, .35); face = lambda y: lambda t: y
    def cogs(L, turn_, loop=True):
        """歯車: 胸・頭の輪・背中がかみ合って回る"""
        a = turn_
        def f(t, o, v): o['halo'] = (rz(num(a(t))), None, None); o['core'] = (rz(0), None, ONE * (1 + .03 * math.sin(4 * math.pi * t / L)) if loop else None); [o.__setitem__(f'{n}_gear', (rx(-3 * num(a(t))), None, None)) for n in ('right', 'left')]
        return f
    L = 3.0; w = lambda *a, **k: wave(L, *a, **k); br = lambda t: math.sin(2 * math.pi * t / L); look = T((0, 0), (.5, 0), (.62, 16), (1.3, 16), (1.44, -18), (2.2, -18), (2.34, 0), (L, 0)); tick = lambda t: 7 * sum(ease(k * .5, k * .5 + .12, t) for k in range(3)) - 7 * sum(ease(1.5 + k * .5, 1.5 + k * .5 + .12, t) for k in range(3))
    out.append(K.clip('idle', L, True, bl=lambda t: .4, py=lambda t: -.4 + .35 * br(t), lean=lambda t: 1.5 - 1 * br(t), hy=look, hd=lambda t: 1.2 * br(t - .3), rh=lambda t: R0 + [0, .25 * br(t), 0], wl=lambda t: 1, grip=lambda t: H0, axe=lambda t: rx(1.5 * br(t - .2)) @ B0, more=both(P, four(still), bow(lambda t: N0, lambda t: 1 + .02 * br(2 * t)), cogs(L, tick), fx)))
    L = 1.2; s = lambda *a, **k: wave(L, *a, **k); PH = dict(right=0, left_hind=0, left=.5, right_hind=.5); sw = {b: (swing(p, 2.6, L, .6), lift(p, 2.6, L, .6)) for b, p in PH.items()}
    out.append(K.clip('walk', L, True, bl=lambda t: .5, py=lambda t: -.7 + .4 * math.cos(4 * math.pi * t / L + .8), px=s(.4, 1, 2.2), lean=s(1.2, 2, .5, 4), yaw=s(3, 1, 1.2), roll=s(1.6, 1, 2.3), hy=s(-3, 1, 1.2), hd=s(1.2, 2, 1, -2), rh=lambda t: R0 + [0, s(.3, 2, .4)(t), 0], wl=lambda t: 1, grip=lambda t: H0, axe=lambda t: rx(s(2, 2, .2)(t)) @ B0, more=both(P, four(lambda b, t: (0, sw[b][1](t), sw[b][0](t))), bow(lambda t: N0), cogs(L, lambda t: 6 * math.sin(2 * math.pi * t / L)), fx)))
    # ---- 構え (0.70 秒でぴたり) -> 放つ (1.10 秒) -> 反動 -> 次の矢を番える
    E, h = 1.50, 1.10; AM = aim((0, .02, -1), (0, 1, 0)); nk = P3((0, N0), (h, N0), (h + .02, ST, 'lin'), (h + .05, ST), (1.18, ST), (1.42, N0), (E, N0)); arr = lambda t: 1 + .12 * bump(.7, .95, h - .03, h, t) - (1 if h <= t < 1.2 else 0) - (1 - ease(1.2, 1.4, t) if t >= 1.2 else 0); arr = (lambda g: lambda t: max(.01, g(t)))(arr)
    brace = {'right': (.8, 0, -1.2), 'left': (-.8, 0, -1.2), 'right_hind': (.8, 0, 1.2), 'left_hind': (-.8, 0, 1.2)}; put_ = {b: .06 + .1 * i for i, b in enumerate(('right', 'left_hind', 'left', 'right_hind'))}
    def plant(b, t): a = put_[b]; k = ease(a, a + .16, t) * (1 - ease(1.2 + a * .3, 1.36 + a * .3, t)); return np.array(brace[b]) * k + [0, 1.4 * bump(a, a + .07, a + .09, a + .16, t) + 1.1 * bump(1.2 + a * .3, 1.27 + a * .3, 1.29 + a * .3, 1.36 + a * .3, t), 0]
    GP = np.array([-.75, 3.75, -1.25])
    out.append(K.clip('shoot', E, bl=lambda t: .4, py=T((0, 0), (.6, -2), (.7, -2), (h, -2), (h + .06, -1.2), (1.28, -1.4), (E, 0)), pz=T((0, 0), (.7, 0), (h, 0), (h + .05, 1.8), (1.25, .8), (E, 0)), lean=T((0, 0), (.62, 5), (.7, 4), (h, 4), (h + .05, -11), (1.24, -3), (E, 0)), yaw=T((0, 0), (.62, -33), (.7, -32), (h, -32), (h + .05, -37), (1.24, -24), (E, 0)), hy=T((0, 0), (.62, 32), (h, 32), (h + .06, 34), (E, 0)), hd=T((0, 0), (.62, -4), (h, -4), (h + .05, 7), (E, 0)), hr=T((0, 0), (.62, -5), (h, -5), (E, 0)), hw=lambda t: ease(0, .55, t) * (1 - ease(1.2, 1.48, t)), wf=lambda t: ease(0, .55, t) * (1 - ease(1.2, 1.48, t)),
        rh=P3((0, R0), (.24, (3.5, 21.5, -8.5)), (.62, (1.2, 23.6, -10.7)), (.7, (1.2, 23.5, -10.5)), (h, (1.2, 23.5, -10.5)), (h + .045, (2.4, 25, -6.2)), (1.24, (3.2, 22.5, -6.2)), (E, R0)), rp=pole(K, 'right', (1, -.5, .3), E), lp=pole(K, 'left', (-1, -.7, 0), E), wl=lambda t: 1, grip=P3((0, H0), (.24, GP), (1.2, GP), (E, H0)), axe=QT((0, B0), (.62, aim((0, .05, -1), (0, 1, 0))), (.7, AM), (h, AM), (h + .045, aim((0, .26, -1), (0, 1, .2))), (1.24, aim((-.2, 0, -1), (0, 1, 0))), (E, B0)),
        more=both(P, four(plant), bow(nk, arr), cogs(E, T((0, 0), (.6, 22.5), (h, 22.5), (h + .08, -10), (1.4, 0), (E, 0)), False), poof(M, 'fx_flash', (1.5, 23.5, -23), 3, h), glow1('core', lambda t: 1 + .14 * bump(.4, .9, h, 1.3, t)), fx)))
    E = .42; out.append(K.clip('hurt', E, bl=lambda t: .4, py=T((0, 0), (.09, -1.6), (.24, -.4), (E, 0)), pz=T((0, 0), (.08, 1.4), (E, 0)), lean=T((0, 0), (.08, -9), (.24, 3), (E, 0)), roll=T((0, 0), (.09, 6), (E, 0)), hd=T((0, 0), (.08, -8), (.22, 4), (E, 0)), hr=T((0, 0), (.08, 14), (.2, -5), (E, 0)), rh=P3((0, R0), (.1, R0 + [0, 1, -1.5]), (E, R0)), wl=lambda t: 1, grip=lambda t: H0, axe=QT((0, B0), (.1, rz(8) @ B0), (E, B0)), more=both(P, four(still), bow(lambda t: N0), cogs(E, lambda t: 14 * bump(0, .07, .12, .36, t), False), fx)))
    return done(K, M, out, {}, 'bow')

def sand(M):
    K = kin(M, 'bow', ((0, 1, 0), (0, 0, -1)), hang=dict(right_leg=('side', .8), left_leg=('side', .8), scarf=('free', 1.2), quiver=('free', .2))); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; B0 = K.AX; aim = lambda d, e: A.aim('bow', d, e); out = Out(); fx = hide(M); N0, bow = stringed(M, K, 'bow', ('string_top', 'string_low'), None); H0 = B0.T @ (L0 - R0); gr = lambda nk: lambda t: np.asarray(nk(t)) + (H0 - N0); ST = np.array([0, 0, float((M.bones['string_top']['origin'][2] - M.bones['bow']['origin'][2]))]); LO = [b for b in M.bones if b.startswith('sand_')]
    def drift(L, loop, a=1., spin=0):
        """解けた包帯は上から遅れて揺れ、砂は落ちてはまた湧く。後光はゆっくり脈打つ"""
        def f(t, o, v):
            e = 1 if loop else math.sin(math.pi * t / L); p = 2 * math.pi * t / L
            for i in range(3): q = p - .9 * i; o[f'wrap_{i + 1}'] = (rx(-v['lean'] * .4 * (i == 0) + 5 * a * e * math.sin(q + 1) - v['wind'] * .35) @ ry(12 * a * e * math.sin(q)) @ rz(6 * a * e * math.sin(q)), None, None)
            for i, b in enumerate(LO): u = (t / L * (1 if loop else 1) + i * .27) % 1 if loop else (i * .27) % 1; k = min(1, 6 * u, 6 * (1 - u)) if loop else 1; o[b] = (ry(40 * u), (0, -7 * u + 2, 0), ONE * max(.01, k)) if loop else (I3, (0, -2.5 * e, 0), None)
            o['waist_sand'] = (ry(6 * e * math.sin(p)), None, None); o['halo'] = (ry(-v['yaw'] * .6) @ rz(spin * num(t) / L * 0), None, ONE * (1 + .025 * e * math.sin(2 * p)))
        return f
    L = 3.0; w = lambda *a, **k: wave(L, *a, **k); br = lambda t: math.sin(2 * math.pi * t / L)
    out.append(K.clip('idle', L, True, py=lambda t: .6 + .6 * br(t), px=w(.35, ph=1), lean=w(1.2, ph=2), roll=w(1, ph=1), hy=w(6, ph=1.4), hd=w(1.5, ph=2.2), rh=lambda t: R0 + [0, .3 * br(t - .2), 0], axe=lambda t: rz(1.2 * br(t - .2)) @ B0, wl=lambda t: 1, grip=lambda t: H0, more=both(bow(lambda t: N0), drift(L, True), fx)))
    L = 1.2; s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('walk', L, True, wind=lambda t: 14, py=s(.7, 1, 0, 1), px=s(.5, 1, 1.3), bl=lambda t: .6, lean=s(1.5, 1, .6, 13), roll=s(2.5, 1, 1.3), yaw=s(3, 1, .6), hd=s(1.5, 1, 1, -11), hy=s(-3, 1, .6), rh=lambda t: R0 + [-.5, -1 + s(.4, 1, .8)(t), 0], axe=lambda t: rz(s(2, 1, .5)(t)) @ rx(-6) @ B0, wl=lambda t: 1, grip=lambda t: H0, more=both(bow(lambda t: N0), drift(L, True, 1.3), fx)))
    # ---- 横向きに引き絞り、0.55 秒で止めて 0.90 秒に放つ
    E, h = 1.30, .90; FULL = np.array([0, 0, 12.5]); nk = P3((0, N0), (.12, N0 * .75), (.3, N0 * .75), (.5, FULL), (.55, FULL), (h, FULL + [0, 0, .4]), (h + .02, ST, 'lin'), (h + .05, ST), (1.05, ST), (1.25, N0), (E, N0)); arr = lambda t: max(.01, 1 - (h <= t < 1.02) - ((1 - ease(1.02, 1.2, t)) if t >= 1.02 else 0)); AM = aim((.05, 1, 0), (0, 0, -1)); k = lambda t: ease(0, .42, t) * (1 - ease(1.02, 1.28, t)); LG = np.array([-6.5, 25, 3.5])
    out.append(K.clip('shoot', E, bl=lambda t: .5, py=T((0, 0), (.5, .8), (h, 1), (h + .06, .4), (E, 0)), pz=T((0, 0), (h, 0), (h + .05, 1.4), (E, 0)), yaw=T((0, 0), (.5, 60), (h, 60), (h + .05, 64), (1.02, 54), (E, 0)), lean=T((0, 0), (.5, -2), (h, -3), (h + .05, -8), (E, 0)), hy=T((0, 0), (.5, -58), (h, -58), (1.02, -50), (E, 0)), hd=T((0, 0), (.5, 0), (h, 0), (h + .05, 5), (E, 0)), hw=k, wf=k,
        rh=P3((0, R0), (.22, (4.5, 25, -14)), (.42, (-4.6, 25.6, -15.2)), (.55, (-5.6, 25.5, -14)), (h, (-5.6, 25.5, -14)), (h + .04, (-5.6, 26, -13)), (1.02, (-4.6, 25, -13)), (E, R0)), axe=QT((0, B0), (.42, aim((.2, 1, 0), (-.05, 0, -1))), (.55, AM), (h, AM), (h + .04, aim((.05, 1, .14), (0, .14, -1))), (1.05, aim((.12, 1, -.1), (0, -.1, -1))), (E, B0)), rp=pole(K, 'right', (.6, -1, -.2), E), lp=pole(K, 'left', (-.8, .15, .6), E),
        lh=P3((0, L0), (h, LG), (h + .06, LG + [-1.5, .5, 3.5]), (1.05, (-5, 24, -2)), (E, L0)), wl=lambda t: 1 - bump(h, h + .02, 1.05, 1.24, t), grip=gr(nk), more=both(bow(nk, arr), drift(E, False), poof(M, 'fx_sand', (-5.6, 25.5, -18), 3, h, .26), lambda t, o, v: put(A, o, 'halo', ry(v['yaw'] * .2), np.array(M.bones['halo']['origin']) + [0, v['py'], v['pz']], ONE * (1 + .12 * bump(.3, .8, h, 1.15, t))), fx)))
    E = .42; out.append(K.clip('hurt', E, py=T((0, 0), (.1, -.6), (E, 0)), pz=T((0, 0), (.1, 2), (E, 0)), lean=T((0, 0), (.08, -13), (.24, 4), (E, 0)), roll=T((0, 0), (.08, 7), (E, 0)), hd=T((0, 0), (.08, -10), (.22, 6), (E, 0)), hr=T((0, 0), (.08, -10), (E, 0)), rh=P3((0, R0), (.1, R0 + [.5, 1.2, .5]), (E, R0)), axe=QT((0, B0), (.1, rz(-9) @ B0), (E, B0)), wl=lambda t: 1, grip=lambda t: H0, more=both(bow(lambda t: N0), drift(E, False, 1.4), fx)))
    return done(K, M, out, {}, 'bow')

def stalker(M):
    K = kin(M, 'right_sickle', ((0, 1, 0), (0, 0, -1)), hang=dict(cloth_front=('front', .8), cloth_back=('back', .8), lantern=('free', 1.2), right_chain=('free', 1.4), left_chain=('free', 1.4))); K.FOOT = (6, 3.4); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; B0 = K.AX; aim = lambda d, e: A.aim('right_sickle', d, e); out = Out(); fx = hide(M); G0 = A.rel('left_sickle'); mt = [b for b in M.bones if b.startswith('mist_')]; HR = np.array(M.bones['right_sickle']['origin'], float); HL = np.array(M.bones['left_sickle']['origin'], float); base = A.rel('left_sickle'); laim = lambda d, e: frame(d, e) @ frame((0, 1, 0), (0, 0, -1)).T
    def left(R, wd=0): return lambda t, o, v: o.__setitem__('left_sickle', (((o['body'][0] @ o['chest'][0] if wd else I3) @ o['left_arm'][0] @ o['left_forearm'][0]).T @ R(t), None, None))
    def mist(L, loop, a=1.): 
        def f(t, o, v):
            e = 1 if loop else math.sin(math.pi * t / L)
            for i, b in enumerate(mt): p = 2 * math.pi * t / L + 1.3 * i; o[b] = (rx(6 * a * e * math.sin(p) - v['wind'] * (i < 3)) @ rz(7 * a * e * math.sin(p + 1)), (0, .5 * e * math.sin(p + 2), 0), ONE * (1 + .1 * e * math.sin(p + .5)))
        return f
    def misc(j): return lambda t, o, v: (o.__setitem__('jaw', tipped(M, 'jaw', rx(-num(j(t))))), pads(K, o, .4))
    L = 2.4; w = lambda *a, **k: wave(L, *a, **k); br = lambda t: math.sin(4 * math.pi * t / L); sn = lambda t: bump(1.3, 1.4, 1.62, 1.8, t)
    out.append(K.clip('idle', L, True, bl=lambda t: .4, py=lambda t: -.6 + .4 * br(t), px=w(.4), lean=lambda t: 3 - 1.6 * br(t), yaw=w(3, ph=1), roll=w(1.2), hd=lambda t: -2 + 2 * br(t - .15) + 5 * sn(t), hy=w(9, ph=.6), hr=lambda t: 9 * sn(t), rh=lambda t: R0 + [.3 * br(t), .6 * br(t) + .4, 0], lh=lambda t: L0 + [-.3 * br(t), .6 * br(t - .1) + .4, 0], axe=lambda t: rz(3 * br(t - .2)) @ B0, more=both(mist(L, True), left(lambda t: rz(-3 * br(t - .3)) @ G0), misc(lambda t: 4 + 4 * br(t - .1) + 9 * sn(t)), fx)))
    L = .84; s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('walk', L, True, wind=lambda t: 12, bl=lambda t: .5, py=lambda t: -1.4 + .6 * math.cos(4 * math.pi * t / L + .6), px=s(.5, 1, 2.2), lean=s(2, 2, .4, 13), yaw=s(7, 1, 1.2), roll=s(3, 1, 2.4), hd=s(2, 2, 1, -13), hy=s(-6, 1, 1.2), **legs(L, 5, 2.6, 0, .52, 24), rh=lambda t: R0 + [0, 3 + s(.6, 2, .4)(t), 2.5 + s(3, 1, 1.5)(t)], lh=lambda t: L0 + [0, 2.5 + s(.6, 2, .4)(t), 2.5 + s(3, 1, 1.5 + math.pi)(t)], axe=lambda t: rx(s(8, 1, 1)(t)) @ B0, more=both(mist(L, True), left(lambda t: rx(s(-8, 1, 1)(t)) @ G0), misc(s(3, 2, 0, 8)), fx)))
    # ---- 右の鎌で、右外から左へ素早く刈る (0.30 秒)
    E, h = .60, .30
    def mk(m): return K.clip('attack', E, wf=lambda t: 1, bl=lambda t: .45, py=T((0, 0), (.17, -2.4), (.23, -2.4), (h, -1.6), (.42, -2), (E, 0)), pz=T((0, 0), (.18, 1.6), (h, -4, 'hit'), (.42, -4), (E, 0)), lean=T((0, 0), (.18, 6), (h, 18, 'hit'), (.42, 17), (E, 0)), yaw=T((0, 0), (.17, -42), (.23, -44), (h, 26, 'hit'), (.4, 38), (E, 0)), roll=T((0, 0), (.18, -7), (h, 5), (E, 0)), hd=T((0, 0), (.2, -6), (h, -14), (E, 0)), hy=T((0, 0), (.18, 38), (h, -20), (.4, -28), (E, 0)),
        fr=T((0, 0), (.1, 0), (.28, -5), (.42, -5), (.56, 0), (E, 0)), lr=lambda t: 2 * bump(.1, .17, .21, .29, t) + 1 * bump(.42, .48, .5, .57, t), tl=lambda t: 14 * bump(.2, .3, .4, .52, t), rh=P3((0, R0), (.17, (17.5, 23, 6)), (.23, (17.5, 23.5, 6.5)), (.265, (16, 23, -7)), (h, (4.5, 21, -14.5), 'hit'), (.4, (-5, 18, -11.5)), (.5, (6, 16, -11)), (E, R0)), rp=pole(K, 'right', (1, -.4, .5), E), lh=P3((0, L0), (.18, (-9, 18, -10)), (h, (-15.5, 19, 3)), (.42, (-15.5, 18.5, 3)), (E, L0)), lp=pole(K, 'left', (-1, -.3, .5), E),
        axe=QT((0, B0), (.17, aim((.6, .35, .7), (.7, .1, -.65))), (.23, aim((.5, .4, .78), (.8, .1, -.55))), (.265, aim((.9, .15, -.35), (-.3, -.1, -.95))), (h, aim((.05, -.08, -1), (-1, -.15, 0)), 'hit'), (.4, aim((-.85, -.25, -.4), (-.45, -.1, .85))), (.5, aim((-.1, -.1, -1), (-.6, -.75, 0))), (E, B0)), more=both(mist(E, False), left(QT((0, G0), (.18, rx(14) @ G0), (h, rx(-18) @ G0), (.42, rx(-18) @ G0), (E, G0)), 1), misc(T((0, 0), (.2, 4), (h, 26), (.42, 22), (E, 0))), m, fx))
    out.append(mk(trail(K, mk, 'right_sickle', HR + [0, 6, -12], h, 10, 28, back=.05)))
    # ---- 跳びかかり: 沈んで溜め、0.40 秒で踏み切り、0.80 秒の着地と同時に両の鎌を交差に斬り下ろす
    E, u, h = 1.20, .40, .80; air = lambda t: 13 * math.sin(math.pi * min(1, max(0, (t - u) / (h - u)))) ** .85 if u < t < h else 0; fl_ = lambda t: bump(u, u + .1, h - .13, h - .01, t); LA = laim
    def mk2(m): return K.clip('leap', E, wf=lambda t: 1, bl=lambda t: .5, wind=lambda t: 26 * fl_(t), py=lambda t: num(T((0, 0), (.26, -4.6), (.34, -4.8), (u, .6, 'hit'), (h - .02, 0), (h + .03, -4), (.95, -4), (E, 0))(t)) + air(t), pz=T((0, 0), (.3, 2), (u, -2), (.6, -2.5), (h, -2), (.95, -1.6), (E, 0)), lean=T((0, 0), (.28, 24), (.34, 26), (u + .03, 2), (.6, 0), (.7, -6), (h, 26, 'hit'), (.95, 24), (E, 0)), hd=T((0, 0), (.3, -24), (u, -6), (.68, 4), (h, -24), (.95, -26), (E, 0)),
        lr=lambda t: air(t) + 2.2 * fl_(t), ll=lambda t: air(t) + 4 * fl_(t), fr=lambda t: 4 * fl_(t) - 1. * bump(h - .06, h, .98, 1.12, t), fl=lambda t: -2.5 * fl_(t) + 1.5 * bump(h - .06, h, .98, 1.12, t) , tr=lambda t: 34 * bump(.32, u + .02, .58, .74, t), tl=lambda t: 24 * bump(.34, u + .03, .56, .72, t),
        rh=P3((0, R0), (.28, (16, 17, 7)), (.34, (16, 17, 7.5)), (u + .05, (14, 27, 2)), (.62, (13.5, 34.5, 1)), (.72, (13, 35.5, 1.5)), (h, (3.5, 23.5, -14), 'hit'), (.9, (-1, 22, -9)), (1.02, (8, 21, -9)), (E, R0)), lh=P3((0, L0), (.28, (-16, 17, 7)), (.34, (-16, 17, 7.5)), (u + .05, (-14, 27, 2)), (.62, (-17, 33.5, -2)), (.72, (-17, 34, -2.5)), (h, (-3.5, 25.5, -14), 'hit'), (.9, (1, 25.5, -9.5)), (1.02, (-8, 22, -9)), (E, L0)), rp=pole(K, 'right', (1, -.2, .5), E), lp=pole(K, 'left', (-1, -.2, .5), E),
        axe=QT((0, B0), (.3, aim((.5, -.2, .85), (.6, -.6, -.5))), (u + .05, aim((.7, .5, .4), (.3, .4, -.8))), (.62, aim((.35, .75, .55), (.1, .6, -.8))), (.72, aim((.3, .7, .65), (.1, .7, -.7))), (h, aim((-.05, -.15, -1), (-.55, -.85, .1)), 'hit'), (.9, aim((-.7, -.25, -.65), (-.4, -.7, .6))), (1.02, aim((.3, .35, -.9), (-.5, -.75, -.4))), (E, B0)),
        more=both(mist(E, False, 1.6), left(QT((0, G0), (.3, LA((-.5, -.2, .85), (-.6, -.6, -.5))), (u + .05, LA((-.7, .5, .4), (-.3, .4, -.8))), (.62, LA((-.35, .75, .55), (-.1, .6, -.8))), (.72, LA((-.3, .7, .65), (-.1, .7, -.7))), (h, LA((.05, -.15, -1), (.55, -.85, .1)), 'hit'), (.9, LA((.7, -.25, -.65), (.4, -.7, .6))), (1.02, LA((-.3, .35, -.9), (.5, -.75, -.4))), (E, G0)), 1), misc(T((0, 0), (.3, 2), (u, 20), (.7, 26), (h, 30), (.95, 14), (E, 0))), m, fx))
    ta, tb = trail(K, mk2, 'right_sickle', HR + [0, 6, -12], h, 10, 28, back=.05), trail(K, mk2, 'left_sickle', HL + [0, 6, -12], h, 10, 28, 'fx_slash_b', back=.05); out.append(mk2(both(ta, tb)))
    E = .38; out.append(K.clip('hurt', E, bl=lambda t: .4, py=T((0, 0), (.09, -1.4), (E, 0)), pz=T((0, 0), (.08, 1.8), (E, 0)), lean=T((0, 0), (.07, -14), (.22, 5), (E, 0)), yaw=T((0, 0), (.08, -14), (E, 0)), roll=T((0, 0), (.08, 7), (E, 0)), hd=T((0, 0), (.07, -14), (.2, 8), (E, 0)), hr=T((0, 0), (.08, 16), (E, 0)), rh=P3((0, R0), (.1, R0 + [1.5, 4, 1]), (E, R0)), lh=P3((0, L0), (.1, L0 + [-1, 5, -1]), (E, L0)), axe=QT((0, B0), (.1, rz(16) @ B0), (E, B0)), more=both(mist(E, False, 2), left(QT((0, G0), (.1, rz(-16) @ G0), (E, G0))), misc(T((0, 0), (.08, 26), (E, 0))), fx)))
    return done(K, M, out, dict(attack=.30, leap=.80), 'right_sickle')

def caller(M):
    K = kin(M, 'staff', ((0, 1, 0), (0, 0, -1)), hang=dict(robe_front=('front', .8), robe_back=('back', .8), right_leg=('side', .8), left_leg=('side', .8), right_sash=('free', .8), left_sash=('free', .8), right_sleeve=('free', .5), left_sleeve=('free', .5))); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; B0 = K.AX; aim = lambda d, e: A.aim('staff', d, e); out = Out(); fx = hide(M)
    RK = {b: np.array(M.bones[b]['origin'], float) for b in M.bones if b.startswith(('stone_', 'pebble_'))}
    def orbit(L, loop, a=1., go=lambda t: 0, sp=lambda t: 0):
        """まわりの石: 上下に漂い、go で体のまわりを回り、sp で広がる。足元の霧も回る"""
        def f(t, o, v):
            e = 1 if loop else math.sin(math.pi * t / L); p = 2 * math.pi * t / L; g = num(go(t)); q = 1 + num(sp(t))
            for i, (b, c) in enumerate(RK.items()): n = 1 if b[0] == 's' else 2; d = ry(g) @ (c * [q, 1, q] - [0, 0, 0]) - c; o[b] = (ry(g) @ ry(14 * a * e * math.sin(p + i)) @ rx(8 * a * e * math.sin(p * n + 2 * i)) @ A.local(b), d + [0, 1.1 * a * e * math.sin(p + 1.7 * i), 0], None)
            for i in range(3): o[f'mist_{i + 1}'] = (ry((1, -1, 1)[i] * (360 * t / L if loop and L > 2 else 360 * ease(0, 1, t / L) if L > 1.3 else 22 * e * math.sin(p + i))), (0, .4 * e * math.sin(p + i), 0), ONE * (1 + .05 * e * math.sin(p + 2 * i)))
            o['ring'] = (rz(5 * e * math.sin(p)) @ ry(0), None, None)
        return f
    orb = lambda f, a=lambda t: 0: lambda t, o, v: o.__setitem__('orb', (rz(num(a(t))), None, ONE * num(f(t)))); P = lambda f: lambda t, o, v: o.__setitem__('left_hand', (tipped(M, 'left_hand', rx(num(f(t))))))
    L = 3.0; w = lambda *a, **k: wave(L, *a, **k); br = lambda t: math.sin(2 * math.pi * t / L)
    out.append(K.clip('idle', L, True, py=lambda t: .6 + .7 * br(t), px=w(.4, ph=1), lean=w(1.4, ph=2), roll=w(1, ph=1), hd=w(2, ph=2), hy=w(6, ph=.5), rh=lambda t: R0 + [0, .4 * br(t - .2), 0], axe=lambda t: rz(1.4 * br(t - .3)) @ B0, lh=lambda t: L0 + [w(.3, ph=1)(t), .7 * br(t - .3) + .3, 0], more=both(orbit(L, True), orb(w(.06, 2, c=1.03), lambda t: 360 * t / L), P(w(6)), fx)))
    L = 1.2; s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('walk', L, True, wind=lambda t: 16, py=s(.6, 1, 0, 1), px=s(.4, 1, 1.3), bl=lambda t: .6, lean=s(1.4, 1, .6, 14), roll=s(2, 1, 1.2), yaw=s(3, 1, .6), hd=s(1.4, 1, 1, -12), hy=s(-3, 1, .6), rh=lambda t: R0 + [0, 1.5 + s(.4, 1, .7)(t), -1.5], wf=lambda t: .6, axe=lambda t: rx(s(3, 1, .4, -7)(t)) @ B0, lh=lambda t: L0 + [0, s(.5, 1, 1)(t), 3.5], more=both(orbit(L, True, .8), orb(s(.05, 1, c=1.03), s(20)), P(s(8)), fx)))
    # ---- 杖を掲げて光を集め、前へ振って放つ (0.90 秒)
    E, h = 1.40, .90; big = lambda t: 1 + 1.05 * ease(.25, .8, t) * (1 - ease(h - .01, h + .015, t)) - .75 * ease(h - .01, h + .015, t) * (1 - ease(1.0, 1.35, t)); OP = np.array(M.bones['orb']['origin'], float)
    def circle(t, o, v):
        k = ease(.2, .42, t) * (1 - ease(h + .05, h + .22, t))
        if k > .02: hand = tip_at(K, o, 'left_hand', np.array(M.bones['left_hand']['origin'], float)); fxset(M, o, 'fx_circle', rz(220 * t), hand + [-1, 8, -2], 1.7 * k)
    out.append(K.clip('shoot', E, py=T((0, 0), (.4, 1.8), (.78, 2.2), (h, .4, 'hit'), (1.08, .2), (E, 0)), pz=T((0, 0), (.6, 1.2), (.78, 1.8), (h, -2.6, 'hit'), (1.08, -2.4), (E, 0)), lean=T((0, 0), (.5, -7), (.78, -11), (h, 18, 'hit'), (1.08, 17), (E, 0)), yaw=T((0, 0), (.5, -10), (.78, -18), (h, 16, 'hit'), (1.08, 15), (E, 0)), hd=T((0, 0), (.5, 9), (.78, 8), (h, -13), (1.08, -12), (E, 0)), hy=T((0, 0), (.6, 8), (h, -10), (1.08, -10), (E, 0)), wf=lambda t: ease(0, .3, t) * (1 - ease(1.1, 1.36, t)),
        rh=P3((0, R0), (.38, (11, 28, -5)), (.7, (10.5, 30, -3)), (.8, (10.5, 30, -1.5)), (h, (6.5, 24.5, -12), 'hit'), (1.08, (6.5, 23.5, -11.8)), (E, R0)), rp=pole(K, 'right', (1, -.8, .3), E), axe=QT((0, B0), (.4, aim((.1, 1, 0), (0, 0, -1))), (.7, aim((.1, 1, .12), (0, .12, -1))), (.8, aim((.12, .95, .34), (0, .34, -.95))), (h, aim((-.08, .5, -.87), (0, -.87, -.5)), 'hit'), (1.08, aim((-.08, .46, -.89), (0, -.89, -.46))), (E, B0)),
        lh=P3((0, L0), (.4, (-11.5, 25.5, -7)), (.78, (-10.5, 26.5, -7.5)), (h, (-13.5, 23, 1)), (1.08, (-13.5, 22.5, 1)), (E, L0)), more=both(orbit(E, False, 1., lambda t: 360 * ease(.08, 1.32, t), lambda t: .25 * bump(.05, .3, h - .1, h, t) + .4 * bump(h - .1, h + .08, 1.05, 1.36, t)), orb(big, lambda t: 360 * ease(.1, E, t)), P(T((0, 0), (.4, -12), (h, 20), (E, 0))), circle, lambda t, o, v: poof(M, 'fx_flash', tip_at(K, o, 'staff', OP) + [0, 0, -4], 3, h)(t, o, v), fx)))
    E = .42; out.append(K.clip('hurt', E, py=T((0, 0), (.1, -.5), (E, 0)), pz=T((0, 0), (.1, 1.8), (E, 0)), lean=T((0, 0), (.08, -12), (.24, 4), (E, 0)), roll=T((0, 0), (.08, -6), (E, 0)), hd=T((0, 0), (.08, -9), (.22, 6), (E, 0)), hr=T((0, 0), (.08, 11), (E, 0)), lh=P3((0, L0), (.1, L0 + [2, 3, -1]), (E, L0)), axe=QT((0, B0), (.1, rz(7) @ B0), (E, B0)), more=both(orbit(E, False, 1.2, sp=lambda t: .18 * bump(0, .08, .14, .38, t)), orb(lambda t: 1 - .4 * bump(0, .06, .14, .36, t)), fx)))
    return done(K, M, out, {}, 'staff')
