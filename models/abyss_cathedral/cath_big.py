"""巨像・司祭長の動き"""
from cath_move import *
from cathedral import *
import cathedral as Z
from gaol_big import droop
def frames(P, ref=None):
    """鎖の輪の向き: 右手と左手の張る面に直角な向きを、手前の輪から順に送る (急に裏返らない)"""
    D = [unit(b - a) for a, b in zip(P, P[1:])]; n = np.cross(D[0], unit(P[-1] - P[0] + V(-.3, .2, 0))) if ref is None else ref; out = []
    for d in D: n = n - d * (n @ d); n = n / max(1e-6, np.linalg.norm(n)); out.append(np.stack([np.cross(d, n), d, n], 1))
    return out
def colossus_fx(M):
    Z.glasscut(M, (0, 20, 0), 34, 9, 5, n=9, span=115, cols='r'); Z.fxstar(M, 'fx_rose', (0, 18.75, 0), 25, 4.2, 5.4, 16, 'r'); Z.fxshards(M, 'fx_impact', (0, 17, 0), 8, 2.2, 3, 1.5, 'rrw')
def colossus(M):
    K = kin(M, 'right_fist', ((0, -1, 0), (0, 0, 1)), hang=dict(right_pauldron=('free', .0))); K.A.hang = {}; K.FOOT = (4.75, 4.5); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; out = Out(); fx = hide(M); FR = H_(M, 'right_fist'); P = lambda t, o, v: pads(K, o, .22); F0 = A.rel('left_fist'); RF = A.rel('right_fist')
    rose = lambda a, s=lambda t: 1.: local(K, rose=lambda t: (rz(num(a(t))), V(0, 0, -.35 * (num(s(t)) - 1) * 10), V(num(s(t)), num(s(t)), 1)))
    left = lambda f=lambda t: I3: held(K, 'left_fist', lambda t: f(t) @ F0); D = lambda d, n=(0, 0, 1): A.aim('right_fist', d, n)
    # ---- 待機: 石のきしむような遅い呼吸。薔薇窓が花びら1枚分ずつ、かちりと回る
    L = 3.; br = lambda t: sn(t, L); tick = lambda t: 45 * ease(1.2, 1.5, t) + 45 * ease(2.55, 2.85, t); full = lambda t: 90 * 0
    out.append(K.clip('idle', L, True, bl=lambda t: .4, py=lambda t: -.35 + .3 * br(t), lean=lambda t: 2 - 1.2 * br(t), roll=lambda t: .8 * sn(t, L, 1, 1), hd=lambda t: -2 + 1.6 * br(t - .3), hy=lambda t: 12 * (bump(.5, .9, 1.3, 1.6, t) - bump(1.7, 2.1, 2.4, 2.8, t)), rh=lambda t: R0 + [.25 * br(t), .5 * br(t) + 1.2, 0], lh=lambda t: L0 + [-.25 * br(t), .5 * br(t - .15) + 1.2, 0], axe=lambda t: RF, more=both(P, left(), rose(lambda t: 45 * ease(1.2, 1.5, t) - 45 * ease(2.55, 2.85, t)), fx)))
    # ---- 歩き: 柱を引きずるように、左右へ大きく体を倒して一歩ずつ
    L = 1.4; s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('walk', L, True, bl=lambda t: .55, py=lambda t: -1. + .7 * math.cos(4 * math.pi * t / L + .8), px=s(1.7, 1, 2.2), lean=s(1.4, 2, .4, 5), yaw=s(7, 1, 1.2), roll=s(5.5, 1, 2.4), hd=s(1.6, 2, 1, -3), hy=s(-6, 1, 1.2), hr=s(-3, 1, 2.4), **legs(L, 3.4, 2.2, toe=6), rh=lambda t: R0 + [.6, 2.4 + s(.8, 2, .4)(t), s(3.4, 1, 1.5)(t)], lh=lambda t: L0 + [-.6, 2.4 + s(.8, 2, .9)(t), s(3.4, 1, 1.5 + math.pi)(t)], axe=lambda t: rx(s(-8, 1, 1.5)(t)) @ RF, more=both(P, left(lambda t: rx(s(-8, 1, 1.5 + math.pi)(t))), rose(s(6, 1, .5) if 0 else (lambda t: 6 * math.sin(2 * math.pi * t / L))), fx)))
    # ---- 右の柱を肩の後ろまで振り上げ (0.25 - 0.48)、一歩踏みこんで前の床へ打ち下ろす (0.60 秒)
    E, h = 1.10, .60
    kw = poses(K, E, (.24, dict(py=-1.6, pz=1.2, lean=6, yaw=-20, roll=3, hy=16, rh=(20, 17, -4), lh=(-14, 7, -8), axe=((.6, -.3, -.7), (0, 1, 0)))), (.48, dict(py=.3, pz=2.2, lean=-11, yaw=-28, roll=6, hd=4, hy=24, rh=(18, 43, 3), lh=(-11.5, 9, -11), axe=((.12, 1, .2), (0, .2, -1)))), (h, dict(py=-2.6, pz=-12, lean=29, yaw=22, roll=-4, hd=-17, hy=-14, rh=(7.5, 18, -19), lh=(-16.5, 9, 1), axe=((-.05, -.55, -1), (0, 1, -.55))), 'hit'), (.76, dict(py=-2.5, pz=-12, lean=28, yaw=21, roll=-4, hd=-15, hy=-13, rh=(7.5, 17.8, -19), lh=(-16.5, 8.5, 1), axe=((-.05, -.55, -1), (0, 1, -.55)))), (.92, dict(py=-1.2, pz=-2, lean=12, yaw=4, hd=-5, rh=(15.5, 10, -12), lh=(-15, 6.5, -2), axe=((.1, -1, -.4), (0, -.4, 1)))), **stride(E, .42, .59, .8, 1.0, 'l', 2.6, -13), rp=pole(K, 'right', (1, .1, .3), E), tr=lambda t: 22 * bump(.5, h, .8, .94, t), fr=T((0, 0), (.45, 0), (h, -6), (.8, -6), (1., 0), (E, 0)))
    add(kw, py=lambda t: jolt(t, h, .7))
    def boom(at, h_, k=1., b='fx_impact'):
        def f(t, o, v):
            if h_ - .01 < t < h_ + .34: u = (t - h_ + .01) / .35; fxset(M, o, b, ry(30 * u), at(t, o) if callable(at) else at, V(1.3 + 1.7 * u, 2.6 * math.sin(math.pi * min(1, .3 + .6 * u)), 1.3 + 1.7 * u) * k * (1 - u ** 3))
        return f
    FT = lambda b: lambda t, o: V(1, 0, 1) * tip_at(K, o, b, H_(M, b) + [0, -3.5, 0]) + V(0, .3, 0)
    out.append(swept(K, 'attack', E, kw, both(P, left(), rose(T((0, 0), (.48, -20), (h, 45), (.8, 45), (E, 0)), lambda t: 1 + .06 * bump(.5, h, .7, .9, t)), boom(FT('right_fist'), h), fx), 'right_fist', FR + [0, -4, 0], h, 5, 34, back=.08, on=.06, off=.18))
    # ---- 両の柱をゆっくり頭上へ掲げ、薔薇窓が回りながら輝きを増し (0.40 - 1.05)、床を叩く (1.20 秒)
    E, h = 1.80, 1.20; ch = lambda t: ease(.35, 1.05, t)
    up = lambda sg: dict(a=(20 * sg, 13, -6), b=(14 * sg, 41, -1), c=(12.5 * sg, 45, 2.5), d=(8.4 * sg, 19.3, -17.5), e=(15 * sg, 8, -9)); r_, l_ = up(1), up(-1); LK_ = [(.3, 'a'), (.8, 'b'), (1.04, 'c'), (h, 'd', 'hit'), (1.42, 'd'), (1.62, 'e')]
    AX = dict(a=((.35, -.8, -.5), (0, -.5, .8)), b=((-.1, 1, -.1), (0, -.1, -1)), c=((-.12, 1, .25), (0, .25, -1)), d=((-.12, -.62, -.8), (0, .8, -.62)), e=((0, -1, -.2), (0, -.2, 1)))
    BDY = dict(a=dict(py=-1.8, pz=.4, lean=10, hd=-6), b=dict(py=0, pz=1.6, lean=-8, hd=5), c=dict(py=.5, pz=2.4, lean=-14, hd=8), d=dict(py=-3.4, pz=-4.2, lean=34, hd=-22), e=dict(py=-1.6, pz=-1, lean=12, hd=-5))
    kw = poses(K, E, *[(t, dict(BDY[n], rh=r_[n], lh=l_[n], axe=AX[n]), *m) for t, n, *m in LK_], rp=pole(K, 'right', (1, .1, .3), E), lp=pole(K, 'left', (-1, .1, .3), E), sr=T((0, 0), (.1, 0), (.28, 1.2), (1.56, 1.2), (1.74, 0), (E, 0)), sl=T((0, 0), (.24, 0), (.42, -1.2), (1.46, -1.2), (1.64, 0), (E, 0)), lr=lambda t: 1.4 * (bump(.1, .17, .21, .28, t) + bump(1.56, 1.64, 1.68, 1.74, t)), ll=lambda t: 1.4 * (bump(.24, .31, .35, .42, t) + bump(1.46, 1.54, 1.58, 1.64, t)))
    add(kw, py=lambda t: jolt(t, h, .9), roll=lambda t: .7 * ch(t) * math.sin(44 * t) * (1 - ease(1.05, 1.15, t)))
    mir = np.diag([-1., 1, 1]); lf = QT((0, F0), *[(t, mir @ D(*AX[n]) @ mir, *m) for t, n, *m in LK_], (E, F0))
    def glow(t, o, v):
        w = ch(t) * (1 - ease(1.5, 1.72, t))
        if w > .01: c = tip_at(K, o, 'rose', H_(M, 'rose') + [0, 0, -1.9]); R = near_pose(A, o, 'chest')[0]; g = .55 + 1.15 * w + (1.7 * bump(h - .03, h + .05, h + .14, 1.5, t)); fxset(M, o, 'fx_rose', R @ rz(-200 * ease(.35, 1.7, t)), c, V(g, g, 1) * (.35 + .65 * w))
    out.append(K.clip('slam', E, more=both(P, held(K, 'left_fist', lf), rose(T((0, 0), (.35, 0), (1.05, 200), (h, 270), (1.5, 360), (E, 360)), lambda t: 1 + .1 * ch(t) * (1 - ease(1.45, 1.7, t)) + .12 * bump(h - .02, h + .04, h + .12, 1.45, t)), glow, boom(lambda t, o: (FT('right_fist')(t, o) + FT('left_fist')(t, o)) / 2, h, 1.6), fx), **kw))
    hurts(K, out, .5, both(P, left(), rose(lambda t: 14 * math.sin(26 * t) * bump(0, .05, .15, .5, t)), fx), .8, (.6, 1.2, 1), (-.6, 1.4, -1), axe=lambda t: RF); a = done(K, M, out, {}, 'right_fist', tol=(1.2, .08, .02)); hits(K, 'attack', ['right_fist'], .6, 2.4); hits(K, 'slam', ['right_fist', 'left_fist'], 1.2, 3.5); print('   こぶしの底', low(K, 'idle', 'right_fist', (0, 1)), low(K, 'walk', 'right_fist', (0, .35, .7, 1.05)), low(K, 'attack', 'right_fist', (.24, .55, .6, .76, .92)), low(K, 'slam', 'right_fist', (.3, 1.15, 1.2, 1.4, 1.62)), low(K, 'slam', 'left_fist', (.3, 1.2, 1.4))); return a
def route(ball, hand, off_, N, LK, flr=.8):
    """鎖の節の列 (N+1 点): 香炉 ball から右手 hand まで張り、余りは左手 off_ へたるむ。届かない余りは右手から垂れる"""
    ball, hand, off_ = (np.array(v, float) for v in (ball, hand, off_)); T_ = N * LK; D = min(np.linalg.norm(hand - ball), T_ - .01); rest = T_ - D; d = np.linalg.norm(off_ - hand); P = [ball + (hand - ball) * u for u in np.linspace(0, 1, 9)]
    if rest > .3: end = off_ if d < rest else hand + V(.4, -1, .3) * min(rest, max(1., hand[1] - flr)); P += list(droop(hand, end, rest, 16, flr))[1:]
    P = np.array(P); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); t = np.linspace(0, s[-1], N + 1); return np.stack([np.interp(t, s, P[:, i]) for i in range(3)], 1)
def canon_rest(M, N, LK, RH, LH, B):
    P = route(B, RH, LH, N, LK); F = frames(P)
    for k in range(N): b = f'chain_{k + 1}'; o = np.array(M.bones[b]['origin']); M.bones[b]['origin'] = fl(P[k]); M.bones[b]['rot'] = euler(F[k]); c = next(c for c in M.cubes if c['bone'] == b); d = np.array(M.bones[b]['origin']) - np.array(c['origin']); c['a'], c['z'], c['origin'] = fl(d + c['a']), fl(d + c['z']), fl(np.array(M.bones[b]['origin']))
def canon_fx(M): Z.glasscut(M, (0, 24, 0), 40, 10, 6, n=11, span=130, cols='ry'); Z.fxshards(M, 'fx_sparks', (0, 24, 0), 10, 2., 3, 1., 'yr'); Z.fxhalo(M, 'fx_ring', (0, 25.5, 0), 4, 'ry', 12, ring_=1.6)
def canon(M):
    K = kin(M, 'grip', ((0, 1, 0), (0, 0, 1)), hang=dict(cloth_front=('front', .5), cloth_back=('back', .5), cope_r=('side', .5), cope_l=('side', .5), tab_r=('front', .6), tab_l=('front', .6))); K.FOOT = (4.4, 2.2); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; out = Out(); fx = both(hide(M), hem(K)); NL, LK = 13, 2.75; REACH = NL * LK - .5; B0 = H_(M, 'censer'); hang0 = B0 - R0; UP = V(0, 1, 0); W0 = {k: A.W0[f'chain_{k + 1}'] for k in range(NL)}
    tr = lambda *a, **k: drape(K, ['train_1', 'train_2'], *a, **k); lap = lambda *a, **k: both(drape(K, ['lappet_r'], *a, **k), drape(K, ['lappet_l'], *a, **k))
    hr_ = lambda o: near_pose(A, o, 'right_forearm')[1] + near_pose(A, o, 'right_forearm')[0] @ (A.W0['right_forearm'][0].T @ (R0 - A.W0['right_forearm'][1])); hl_ = lambda o: near_pose(A, o, 'left_forearm')[1] + near_pose(A, o, 'left_forearm')[0] @ (A.W0['left_forearm'][0].T @ (L0 - A.W0['left_forearm'][1]))
    def chain(ball, stiff=lambda t: 1., spin=lambda t: 0.):
        """ball(t, 右手) -> 香炉の吊り輪の位置。輪は1本の鎖として右手を滑り、余りが左手へたるむ。stiff: 香炉が鎖の向きに従う割合"""
        def f(t, o, v):
            h, l = hr_(o), hl_(o); b = np.asarray(ball(t, h), float); d = h - b; n = np.linalg.norm(d); b = h - d * min(1, REACH / n); put(A, o, 'censer', frac(turn(UP, unit(d)), num(stiff(t))) @ ry(num(spin(t))), b); o['ember'] = (ry(90 * t), None, V(1, 1 + .12 * math.sin(2 * math.pi * 3 * t), 1)) if 0 else (None, None, V(1, 1, 1)); Q = route(b, h, l, NL, LK); F = frames(Q)
            for k in range(NL): put(A, o, f'chain_{k + 1}', F[k], Q[k], V(1, max(.4, np.linalg.norm(Q[k + 1] - Q[k]) / LK), 1))
        return f
    pend = lambda ax, az, ln=lambda t: 1.: lambda t, h: h + rx(num(ax(t))) @ rz(num(az(t))) @ hang0 * num(ln(t))
    # ---- 待機: 香炉をゆるく揺らし、左手で余りの鎖をたぐる
    L = 3.; br = lambda t: sn(t, L)
    out.append(K.clip('idle', L, True, bl=lambda t: .45, py=lambda t: -.3 + .3 * br(t), lean=lambda t: 1 - 1.3 * br(t), yaw=lambda t: 3 * sn(t, L, 1, .8), hd=lambda t: -3 + 1.6 * br(t - .25), hy=lambda t: 12 * sn(t, L, 1, 2.4), rh=lambda t: R0 + V(.5 * sn(t, L, 1, .4), .5 * br(t) + 1., .4 * sn(t, L, 1, 1)), lh=lambda t: L0 + V(0, 1.2 * bump(1.2, 1.7, 2.1, 2.7, t) + .4 * br(t), -.5 * bump(1.2, 1.7, 2.1, 2.7, t)), more=both(chain(pend(lambda t: 9 * sn(t, L, 1, -.5), lambda t: 6 * sn(t, L, 1, .9)), spin=lambda t: 14 * sn(t, L, 1, 2)), tr(L, True, .6), lap(L, True, .6), fx)))
    # ---- 歩き: 行列の先頭のように、香炉を前後へ振りながら悠々と進む
    L = 1.2; s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('walk', L, True, bl=lambda t: .5, py=lambda t: -1.1 + .7 * math.cos(4 * math.pi * t / L + .8), px=s(.9, 1, 2.2), lean=s(1.2, 2, .4, 3), yaw=s(4, 1, 1.2), roll=s(2.6, 1, 2.4), hd=s(1.2, 2, 1, -4), hy=s(-4, 1, 1.2), **legs(L, 5.4, 2.4, toe=13), rh=lambda t: R0 + V(1.2, 2.2 + s(.6, 2, .4)(t), s(2.2, 1, 1.5)(t)), lh=lambda t: L0 + V(0, .4 + s(.5, 2, .9)(t), s(1.6, 1, 1.5 + math.pi)(t)), more=both(chain(pend(s(26, 1, .9), s(7, 1, 2)), spin=s(12, 1, 0)), tr(L, True, 1.4, lambda t: 7), lap(L, True, 1.4, lambda t: 5), fx)))
    # ---- 鎖を繰り出しながら右後ろへ香炉を振り (0.20 - 0.50)、体ごと回して前を横になぐ (0.65 秒)。左へ流れた香炉を手元へ引き戻す
    E, h = 1.20, .65
    ORB = P3((0, B0), (.2, (19, 17, -2)), (.38, (29, 17, 10)), (.5, (31, 18, 7)), (.59, (27, 17.5, -22)), (h, (4, 17, -34)), (.71, (-19, 17, -29)), (.79, (-31, 18, -9)), (.88, (-27, 18.5, 3)), (.99, (-8, 18.5, -19)), (1.09, (9, 17, -17)), (E, B0))
    kw = poses(K, E, (.2, dict(py=-1, pz=.6, lean=5, yaw=-22, roll=3, hy=18, rh=(13, 25, -5), lh=(-4, 23, -10))), (.48, dict(py=-2, pz=1.8, lean=4, yaw=-48, roll=5, hy=40, hd=-2, rh=(14.5, 27, 0), lh=(-3.5, 25, -10))), (h, dict(py=-2.8, pz=-.6, lean=11, yaw=8, roll=-3, hy=-6, hd=-5, rh=(6.5, 25, -12.5), lh=(-9.5, 25, -5))), (.8, dict(py=-2.4, pz=-.4, lean=9, yaw=44, roll=-4, hy=-32, rh=(0, 25.5, -13), lh=(-12, 26, 0))), (.92, dict(py=-1.8, pz=-.2, lean=6, yaw=34, roll=-2, hy=-24, rh=(2, 27.5, -12.5), lh=(-11, 24.5, -3))), (1.06, dict(py=-.7, pz=0, lean=2, yaw=8, hy=-6, rh=(9.5, 26.5, -10.5), lh=(-8, 22.5, -7.5))), **stride(E, .46, .63, .86, 1.06, 'l', 2.4, -5), rp=pole(K, 'right', (1, -.3, .5), E), sr=T((0, 0), (.08, 0), (.24, 1.4), (.98, 1.4), (1.14, 0), (E, 0)), lr=lambda t: 1.4 * (bump(.08, .14, .18, .24, t) + bump(.98, 1.05, 1.09, 1.14, t)))
    more = both(chain(lambda t, h_: ORB(t), T((0, 1), (E, 1))), tr(E, False, 1.4, T((0, 0), (.45, -3), (h, 20), (.85, 14), (E, 0))), lap(E, False, 1.4, T((0, 0), (h, 16), (E, 0))), fx)
    mk = lambda m: K.clip('swing', E, more=both(more, m), **kw); out.append(mk(trail(K, mk, 'censer', B0 + [0, -10, 0], h, 6, 40, back=.06, on=.07, off=.2)))
    # ---- 香炉を頭上で2回し (0.30 - 0.86)、伸び上がって目の前の床へ落とす (1.00 秒)
    E, h = 1.60, 1.00; th = lambda t: 2 * math.pi * 2.1 * ease(.12, 1.1, t) / ease(.12, 1.1, .86); HUB = V(6, 50, -3); q = lambda t: ease(.24, .4, t) * (1 - ease(.86, .94, t))
    def whirl(t): a = th(t) + math.pi * .6; r = 14 + 4 * ease(.35, .8, t); return HUB + V(r * math.sin(a), 1.6 * math.sin(a + 1), -r * math.cos(a))
    p1 = whirl(.86); LIFT = P3((0, B0), (.14, B0 + V(3, 3, 1)), (.26, (20, 34, 2)), (.36, whirl(.36)), (E, whirl(.36))); FALL = P3((.86, p1), (.93, (4, 58, -8)), (.97, (2, 44, -24)), (h, (1, 17.4, -28), 'hit'), (1.2, (1, 17.4, -28)), (1.34, (5, 21, -21)), (1.48, (10, 17.5, -12)), (E, B0))
    kw = poses(K, E, (.18, dict(py=-1.4, pz=.5, lean=8, yaw=-14, roll=3, hy=10, rh=(14.5, 27, -7), lh=(-4.5, 23, -10))), (.36, dict(py=.2, pz=.6, lean=-5, yaw=-4, hd=5, rh=(9.5, 41.5, -4), lh=(-7.5, 30, -10))), (.86, dict(py=.6, pz=1.4, lean=-8, yaw=-8, hd=6, hy=6, rh=(9, 42.5, -3), lh=(-8.5, 32, -9))), (.93, dict(py=.8, pz=1.6, lean=-10, yaw=-9, hd=6, hy=7, rh=(7.5, 42.5, -4), lh=(-8.5, 32, -8))), (h, dict(py=-3.2, pz=-3.4, lean=26, yaw=9, roll=-2, hd=-14, hy=-6, rh=(5, 28.5, -14), lh=(-10.5, 24, -4)), 'hit'), (1.2, dict(py=-3, pz=-3.3, lean=24, yaw=8, roll=-2, hd=-12, hy=-6, rh=(5, 28.8, -13.8), lh=(-10.5, 23.5, -4))), (1.38, dict(py=-1, pz=-1, lean=8, yaw=0, hd=-5, rh=(9, 28, -11), lh=(-8, 22.5, -8))), **stride(E, .84, .98, 1.22, 1.42, 'l', 2.2, -6), rp=pole(K, 'right', (1, -.1, .4), E))
    add(kw, px=lambda t: .8 * q(t) * math.sin(th(t)), roll=lambda t: 3 * q(t) * math.sin(th(t) + 1), py=lambda t: jolt(t, h, .5)); kw['rh'] = (lambda g: lambda t: g(t) + q(t) * V(1.4 * math.sin(th(t) + 2.4), 0, -1.4 * math.cos(th(t) + 2.4)))(kw['rh'])
    ball = lambda t, h_: whirl(t) if .36 <= t <= .86 else LIFT(t) if t < .36 else FALL(t)
    def boom(t, o, v):
        if h - .01 < t < h + .42: u = (t - h + .01) / .43; fxset(M, o, 'fx_sparks', ry(70 * u), V(1, .4, -28), V(2. + 2.6 * u, 4.2 * math.sin(math.pi * min(1, .25 + .7 * u)), 2. + 2.6 * u) * (1 - u ** 3))
    out.append(K.clip('incense', E, more=both(chain(ball, T((0, 1), (.93, 1), (.985, 0), (1.2, 0), (1.34, 1), (E, 1)), lambda t: 0.), boom, ring_out(M, 'fx_ring', V(1, .5, -28), h, .45, 1.4, 6.), tr(E, False, 1.3, T((0, 0), (.86, -4), (h, 18), (1.2, 10), (E, 0))), lap(E, False, 1.3, T((0, 0), (.86, -4), (h, 20), (E, 0))), fx), **kw))
    hurts(K, out, .45, both(chain(pend(lambda t: 24 * bump(0, .12, .18, .45, t), lambda t: -14 * bump(0, .1, .16, .45, t))), tr(.45, False, 1.5, lambda t: 10 * bump(0, .1, .2, .45, t)), lap(.45, False, 1.5), fx), 1.1, (1., 1.6, 1), (-1, 2, -1)); a = done(K, M, out, {}, 'grip', tol=(1.2, .08, .02)); hits(K, 'swing', ['censer'], .65, 2.8); hits(K, 'incense', ['censer'], 1., 4.); print('   香炉の底', low(K, 'idle', 'censer', (0, 1, 2)), low(K, 'walk', 'censer', (0, .3, .6, .9)), low(K, 'swing', 'censer', (.2, .38, .5, .59, .65, .71, .79, .88, .99, 1.09)), low(K, 'incense', 'censer', (.14, .26, .4, .6, .97, 1., 1.2, 1.34, 1.48))); return a
