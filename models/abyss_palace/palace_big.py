"""墜ちた大燭台と黒鏡の女侯爵の動き"""
from pal_move import *
def upflame(K, names, L, loop, boost=lambda i, t: 1., n=None, pre=''):
    """火: 体が傾いてもいつも上へ燃える"""
    A = K.A; n = n or (4 if L > 1.5 else 3)
    def f(t, o, v):
        for i, b in enumerate(names):
            R = near_pose(A, o, A.B[b]['parent'])[0]; g = num(boost(i, t)); o[b] = (R.T @ rz(5 * sn(t, L, n, 1.9 * i)) @ rx(-v['lean'] * .12 + 4 * sn(t, L, n - 1, 2.1 * i)), None, V(.55 + .45 * g, g * (1 + .12 * sn(t, L, n, 1.7 * i)), .55 + .45 * g))
    return f
def chandelier_fx(M):
    Z.emcut(M, (0, 16, 0), 34, 9, 5, n=9, span=110); Z.fxsparks(M, 'fx_impact', (0, 14, 0), 10, 2.2, 3.5, 1.5); Z.fxglow(M, 'fx_eye', (0, 20.5, 0), 25, 3.2, 4.2, 10)
def chandelier(M):
    K = kin(M, 'right_fist', ((0, -1, 0), (0, 0, 1)), hang={}); K.FOOT = (5, 3.5); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; out = Out(); fx = hide(M); RF, F0 = A.rel('right_fist'), A.rel('left_fist'); FR = H_(M, 'right_fist'); P = lambda t, o, v: pads(K, o, .22); left = lambda f=lambda t: I3: held(K, 'left_fist', lambda t: f(t) @ F0); D = lambda d, n=(0, 0, 1): A.aim('right_fist', d, n); FN = ['flame_2', 'flame_7']; DR = [f'drop_{k}' for k in range(1, 5)]
    lids = lambda up, lo=None: local(K, lid_up=lambda t: (None, V(0, num(up(t)), 0), None), lid_low=lambda t: (None, V(0, -num((lo or up)(t)) * .8, 0), None))
    def wheel(f): return lambda t, o, v: o.__setitem__('wheel', (rz(num(f(t))), None, None))
    sw = lambda L, loop, a=1., kick=(), w=lambda t: 0., bo=lambda i, t: 1.: both(wheel(w), dangle(K, DR + ['chain'], L, loop, a, kick), upflame(K, FN, L, loop, bo))
    # ---- 待機: 輪が小さく傾ぎ、目がまばたきしながら左右を探る
    L = 3.; br = lambda t: sn(t, L); bk = lambda t: -2.1 * (bump(1.05, 1.13, 1.17, 1.28, t) + bump(2.5, 2.58, 2.62, 2.72, t))
    look = lambda f: (lambda t, o, v: None)
    out.append(K.clip('idle', L, True, bl=lambda t: .4, py=lambda t: -.4 + .35 * br(t), lean=lambda t: 2 - 1.4 * br(t), roll=lambda t: 1.2 * sn(t, L, 1, 1), yaw=lambda t: 3 * sn(t, L, 1, 2.2), rh=lambda t: R0 + [.3 * br(t), .6 * br(t) + .9, 0], lh=lambda t: L0 + [-.3 * br(t), .6 * br(t - .15) + .9, 0], axe=lambda t: RF, more=both(P, left(), lids(bk), sw(L, True, .6, w=lambda t: 3.5 * sn(t, L, 1, 1.6)), fx)))
    # ---- 歩き: 大きな体を左右へ倒し、床を踏み抜くように歩く。輪が遅れて揺れる
    L = 1.3; s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('walk', L, True, bl=lambda t: .55, py=lambda t: -1. + .8 * math.cos(4 * math.pi * t / L + .8), px=s(1.7, 1, 2.2), lean=s(1.6, 2, .4, 6), yaw=s(9, 1, 1.2), roll=s(6.5, 1, 2.4), **legs(L, 3.4, 2.4, toe=8), rh=lambda t: R0 + [.4, 1.9 + s(.8, 2, .4)(t), s(3.6, 1, 1.5)(t)], lh=lambda t: L0 + [-.4, 1.9 + s(.8, 2, .9)(t), s(3.6, 1, 1.5 + math.pi)(t)], axe=lambda t: rx(s(-9, 1, 1.5)(t)) @ RF, more=both(P, left(lambda t: rx(s(-9, 1, 1.5 + math.pi)(t))), lids(s(.3, 2, 1, -.5)), sw(L, True, 1.8, w=s(8, 1, 1.4)), fx)))
    # ---- 体をねじって右腕を高く振りかぶり (0.22 - 0.46)、踏みこんで前の床へ叩きつける (0.60 秒)
    E, h = 1.10, .60
    kw = poses(K, E, (.22, dict(py=-1.8, pz=1.4, lean=8, yaw=-16, roll=3, rh=(18.5, 13.5, -6), lh=(-12.5, 8, -8.5), axe=((.6, -.4, -.7), (0, 1, 0)))), (.46, dict(py=.6, pz=2.6, lean=-13, yaw=-34, roll=7, rh=(17.4, 33, 1.4), lh=(-10.5, 9, -9.5), axe=((.2, 1, .3), (0, .3, -1)))), (h, dict(py=-3., pz=-15, lean=30, yaw=27, roll=-5, rh=(8., 18, -14.2), lh=(-14.5, 10, 3.5), axe=((-.05, -.62, -1), (0, 1, -.62))), 'hit'), (.76, dict(py=-2.9, pz=-15, lean=29, yaw=26, roll=-5, rh=(8., 17.8, -14.2), lh=(-14.5, 9.6, 3.5), axe=((-.05, -.62, -1), (0, 1, -.62)))), (.92, dict(py=-1.2, pz=-3, lean=12, yaw=6, rh=(13.8, 9, -9.5), lh=(-14.2, 7, -2), axe=((.1, -1, -.4), (0, -.4, 1)))), **stride(E, .4, .59, .8, 1.0, 'l', 2.8, -14.5), rp=pole(K, 'right', (1, .1, .3), E), tr=lambda t: 26 * bump(.5, h, .8, .94, t), fr=T((0, 0), (.45, 0), (h, -5), (.8, -5), (1., 0), (E, 0)))
    add(kw, py=lambda t: jolt(t, h, .8))
    def boom(at, h_, k=1., tall=2.):
        def f(t, o, v):
            if h_ - .01 < t < h_ + .34: u = (t - h_ + .01) / .35; fxset(M, o, 'fx_impact', ry(36 * u), at(t, o) if callable(at) else at, V(1.4 + 1.9 * u, tall * math.sin(math.pi * min(1, .32 + .6 * u)), 1.4 + 1.9 * u) * k * (1 - u ** 3))
        return f
    FT = lambda t, o: V(1, 0, 1) * tip_at(K, o, 'right_fist', FR + [0, -4, 0]) + V(0, .3, 0)
    out.append(swept(K, 'attack', E, kw, both(P, left(), lids(T((0, 0), (.4, .8), (h, -1.4), (.8, -.8), (E, 0))), sw(E, False, 1., ((h, 34),), T((0, 0), (.46, -16), (h + .03, 20), (.8, 6), (E, 0)), lambda i, t: 1 + .5 * bump(.2, .45, .5, h, t) - .5 * bump(h, h + .05, .7, 1., t)), boom(FT, h), fx), 'right_fist', FR + [0, -4, 0], h, 5, 34, back=.08, on=.06, off=.16))
    # ---- 深く沈んで (0.42)、跳び上がりながら前へ倒れこみ (0.88)、天井から落ちた時のように輪から床へ落ちる (1.20 秒)。手をついて起き上がる
    E, h = 1.80, 1.20
    B_ = dict(a=dict(py=-4.4, pz=1.5, lean=24, rh=(15.5, 11, 4), lh=(-15.5, 11, 4), axe=((.2, -1, .4), (0, .4, 1))), b=dict(py=12, pz=-.5, lean=2, rh=(17, 31.5, -3), lh=(-17, 31.5, -3), axe=((.35, 1, -.2), (0, -.2, -1))), c=dict(py=17, pz=-1, lean=38, rh=(19.5, 28.5, -6), lh=(-19.5, 28.5, -6), axe=((.75, .7, -.4), (0, -.4, -1))), d=dict(py=-2.6, pz=-2, lean=84, rh=(20.5, 27, -1.8), lh=(-20.5, 27, -1.8), axe=((.8, .6, -.25), (-.2, .1, 1))), e=dict(py=-2.4, pz=-2, lean=80, rh=(18.5, 25, -2.6), lh=(-18.5, 25, -2.6), axe=((.75, .5, -.45), (0, .2, 1))), f=dict(py=-3.2, pz=.5, lean=34, rh=(14.5, 17, -9.5), lh=(-14.5, 17, -9.5), axe=((.1, -.7, -.8), (0, -.8, .7))))
    seq = [(.3, 'a'), (.42, 'a'), (.72, 'b'), (.94, 'c'), (h, 'd', 'hit'), (1.36, 'd'), (1.46, 'e'), (1.64, 'f')]; kw = poses(K, E, *[(t, B_[n], *m) for t, n, *m in seq], bl=T((0, .45), (.3, .7), (.72, 1), (1.5, 1), (1.7, .5), (E, .45)), rp=pole(K, 'right', (1, .2, .5), E), lp=pole(K, 'left', (-1, .2, .5), E))
    PY = kw['py']; up_ = lambda t: max(0., (num(PY(t)) + 1.4) * .95) * ease(.44, .56, t) * (1 - ease(1.5, 1.66, t)) + 1.2 * bump(1.3, 1.45, 1.55, 1.7, t); bk_ = T((0, 0), (.46, 0), (.72, 2.5), (.94, 6), (h, 7), (1.42, 7), (1.64, 1.5), (1.76, 0), (E, 0)); kw.update(lr=up_, ll=lambda t: num(up_(t)) + .8 * bump(.5, .7, .9, 1.1, t), fr=bk_, fl=lambda t: num(bk_(t)) * .9, tr=T((0, 0), (.46, 0), (.6, 30), (.94, 40), (h, 62), (1.42, 62), (1.62, 14), (1.76, 0), (E, 0)), tl=T((0, 0), (.46, 0), (.6, 30), (.94, 40), (h, 62), (1.42, 62), (1.62, 14), (1.76, 0), (E, 0)), sr=T((0, 0), (.6, 0), (h, 2.5), (1.42, 2.5), (1.7, 0), (E, 0)), sl=T((0, 0), (.6, 0), (h, -2.5), (1.42, -2.5), (1.7, 0), (E, 0)))
    add(kw, py=lambda t: abs(jolt(t, h, .9)), roll=lambda t: .8 * bump(.3, .36, .4, .46, t) * math.sin(50 * t)); mir = np.diag([-1., 1, 1]); lf = QT((0, F0), *[(t, mir @ D(*B_[n]['axe']) @ mir, *m) for t, n, *m in seq], (E, F0))
    out.append(K.clip('slam', E, more=both(P, held(K, 'left_fist', lf), lids(T((0, 0), (.4, -1), (.8, .9), (h, .9), (h + .06, -2), (1.5, -1.2), (E, 0))), sw(E, False, .8, ((h, 30),), T((0, 0), (.42, -8), (.94, 30), (h, 60), (1.4, 60), (1.7, 0), (E, 0)) if 0 else T((0, 0), (.42, -8), (.94, 14), (h, 20), (1.4, 16), (E, 0)), lambda i, t: 1 + .7 * bump(.5, .9, 1.1, h, t) - .7 * bump(h, h + .05, 1.4, 1.7, t)), boom(lambda t, o: V(1, 0, 1) * tip_at(K, o, 'wheel', H_(M, 'wheel')) + V(0, .3, 0), h, 2.4, 1.3), fx), **kw))
    hurts(K, out, .5, both(P, left(), lids(lambda t: -2.4 * bump(0, .05, .2, .42, t)), sw(.5, False, 1., ((.04, 22),), lambda t: 12 * math.sin(24 * t) * bump(0, .05, .12, .5, t), lambda i, t: 1 - .6 * bump(0, .06, .14, .45, t)), fx), .8, (.6, 1.4, 1), (-.6, 1.6, -1), axe=lambda t: RF); a = done(K, M, out, {}, 'right_fist', tol=(1.2, .08, .02)); hits(K, 'attack', ['right_fist'], .6, 2.4); hits(K, 'slam', ['wheel', 'right_fist', 'left_fist'] + [f'cup_{k}' for k in range(1, 9)], 1.2, 3.5); print('   底', *[(n, b, low(K, n, b, ts)) for n, b, ts in (('idle', 'right_fist', (0, 1)), ('walk', 'right_fist', (0, .3, .6, .9)), ('attack', 'right_fist', (.24, .55, .6, .76, .92)), ('slam', 'right_fist', (.3, 1.2, 1.4, 1.64)), ('slam', 'cup_1', (1.2, 1.36)), ('slam', 'wheel', (1.2, 1.36)), ('slam', 'right_foot', (.42, 1.2, 1.4)))]); return a

def marchioness_fx(M):
    Z.emcut(M, (0, 24, 0), 42, 10, 6, n=11, span=135); M.bone('fx_glass', 'root', (0, 24, 0)); c = V(0, 24, 0); el = lambda q: math.hypot((q.x) / 4., (q.y - 24) / 5.)
    M.C('fx_glass', 'fx_g1', c - [4, 5, .25], c + [4, 5, .25], Z.cut(lambda q: None if q.face not in ('north', 'south') or el(q) > 1 else Z.em(6. - 2.6 * el(q) ** 2))); Z.fxglow(M, 'fx_shine', (0, 24, 0), 33, 5.2, 6.4, 12); Z.fxsparks(M, 'fx_glints', (0, 24, 0), 8, 5, 3, 1.)
def marchioness(M):
    K = kin(M, 'mirror', ((0, 1, 0), (0, 0, 1)), hang=dict(cloth_front=('front', .4), cloth_back=('back', .4), cloth_right=('side', .4), cloth_left=('side', .4), over_right=('front', .5), over_left=('front', .5), bustle_right=('back', .5), bustle_left=('back', .5))); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; B0 = K.AX; out = Out(); aim = lambda d, n: A.aim('mirror', d, n); H = H_(M, 'mirror'); GC = H + V(0, 14.75, 0); GF = V(0, 0, 1)
    def gown(f):
        """回る勢いで広がる裾。f(t): 度"""
        def g(t, o, v):
            a = num(f(t))
            for b, R in (('cloth_front', rx(a)), ('cloth_back', rx(-a)), ('over_right', rx(a) @ rz(a * .3)), ('over_left', rx(a) @ rz(-a * .3)), ('bustle_right', rx(-a)), ('bustle_left', rx(-a)), ('cloth_right', rz(a)), ('cloth_left', rz(-a))): r = o.get(b); r0 = A.local(b) if r is None or r[0] is None else r[0]; o[b] = (r0 @ R, None if r is None else r[1], None if r is None else r[2])
        return g
    P = lambda L, loop, a=1., spread=lambda t: 0., back=lambda t: 0.: both(lambda t, o, v: pads(K, o, .3), dangle(K, ['sleeve_right', 'sleeve_left'], L, loop, a), lambda t, o, v: o.__setitem__('train', (A.local('train') @ rx(-2 * a * env(t, L, loop) * (1 - sn(t, L, 1, -.6)) - num(back(t))) @ ry(5 * a * env(t, L, loop) * sn(t, L, 1, 2)), None, None)), gown(spread), hide(M))
    # ---- 待機: 手鏡を自分へ傾けてのぞき、また正面へ戻す (1.0 - 2.2)
    L = 3.; br = lambda t: sn(t, L); lk = lambda t: bump(.7, 1.2, 1.9, 2.4, t); s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('idle', L, True, bl=lambda t: .5, py=lambda t: .2 + .2 * br(t), lean=lambda t: -1 - 1.2 * br(t), yaw=lambda t: 3 * sn(t, L, 1, .5) - 6 * lk(t), roll=s(1.4, 1, 1), hd=lambda t: -2 + 1.5 * br(t - .2) - 3 * lk(t), hy=lambda t: 5 * sn(t, L, 1, 2) - 26 * lk(t), hr=lambda t: 3 * sn(t, L, 1, .4) + 6 * lk(t), rh=lambda t: R0 + [-.3 * lk(t), .4 * br(t) + .3, -.6 * lk(t)], axe=lambda t: rx(1.5 * br(t - .3)) @ B0 @ ry(-62 * lk(t)), lh=lambda t: L0 + V(1.4, 3.4, -.4) * lk(t) + [0, .4 * br(t - .1), 0], more=P(L, True, .7)))
    # ---- 歩き: ワルツの足どりですべる。左右へ大きく体をひるがえす
    L = 1.2
    out.append(K.clip('walk', L, True, bl=lambda t: .7, py=lambda t: .55 + .45 * math.cos(4 * math.pi * t / L + .8), px=wave(L, 1.3, 1, 2.2), lean=wave(L, 1, 2, .4, 3), yaw=wave(L, 14, 1, 1.2), roll=wave(L, 4.5, 1, 2.3), hd=wave(L, 1.2, 2, 1, -2), hy=wave(L, -12, 1, 1.2), hr=wave(L, -4, 1, 2.2), rh=lambda t: R0 + [.3, wave(L, .5, 2, .4)(t) + .5, wave(L, 1.2, 1, 1.5)(t)], axe=lambda t: rz(wave(L, 4, 1, 2)(t)) @ rx(wave(L, 3, 2, .5)(t)) @ B0, lh=lambda t: L0 + [-.8, wave(L, .5, 2, .9)(t) + .8, wave(L, 1.2, 1, 1.5 + math.pi)(t)], more=P(L, True, 1.3, lambda t: 4. + 2 * sn(t, L, 2, 1), lambda t: 5)))
    # ---- 右後ろへ鏡を寝かせて身をひねり (0.38)、1回転しながら鏡の縁で前を横になぐ (0.65 秒)。裾が大きく開く
    E, h = 1.20, .65; flat = lambda y=0.: ((1, y, -.28), (y, -1, 0))
    kw = poses(K, E, (.36, dict(py=-.2, pz=1.6, lean=6, yaw=-56, roll=-3, hd=-4, hy=46, rh=(9.5, 26.5, -.5), axe=flat(.08), lh=(-5, 26, -7))), (.46, dict(py=-.2, pz=1.4, lean=7, yaw=-60, roll=-3, hd=-4, hy=48, rh=(9.8, 26.5, 0), axe=flat(.06), lh=(-5, 26, -7))), (h, dict(py=-.3, pz=-8.5, lean=9, yaw=66, roll=3, hd=-5, hy=-36, rh=(11., 26.8, -4.2), axe=flat(0), lh=(-10.5, 28, 1)), 'lin'), (.78, dict(py=.2, pz=-8, lean=4, yaw=190, roll=2, hd=-2, hy=-30, rh=(10.6, 26.8, -3.), axe=flat(.06), lh=(-10.5, 28.5, -1))), (.96, dict(py=.4, pz=-3.5, lean=0, yaw=318, roll=0, hd=0, hy=-14, rh=(9.8, 25, -5), lh=(-9, 26, -4), axe=((.7, .8, -.2), (.3, -.1, 1)))))
    kw['bl'] = lambda t: 1.; kw['yaw'] = T((0, 0), (.36, -56), (.46, -60), (h, 66, 'lin'), (.78, 190, 'lin'), (.96, 318), (E, 360))
    sp = P(E, False, 1., T((0, 0), (.44, -2), (h, 11), (.84, 15), (1.05, 5), (E, 0)), T((0, 0), (.46, 0), (h, 16), (.9, 20), (E, 0)))
    out.append(swept(K, 'swing', E, kw, sp, 'mirror', GC + V(0, 5, 0), h, 6, 42, back=.07, on=.07, off=.17))
    # ---- 鏡を伏せて柄を両手で握り (0.35)、顔の前へ立てて正面へかざす (0.70)。鏡面に光がたまり、1.00 秒に強く光る
    E, h = 1.60, 1.00; X1, X2 = ((0, 1, -.06), (0, .06, 1)), ((0, 1, -.2), (0, .2, 1)); LGR = V(0, 5.5, 0)
    kw = poses(K, E, (.32, dict(py=-.4, pz=1.2, lean=12, yaw=8, hd=12, hy=0, rh=(4.5, 23, -8.4), axe=((-.1, .85, -.5), (0, .5, .85)))), (.66, dict(py=.2, pz=.4, lean=-4, yaw=-3, hd=4, hy=3, rh=(1.6, 24, -10.4), axe=X1)), (.94, dict(py=.3, pz=1.2, lean=-7, yaw=-3, hd=5, hy=3, rh=(1.6, 24.2, -10), axe=X1)), (h, dict(py=0, pz=-3.4, lean=7, yaw=0, hd=-5, hy=0, rh=(1.2, 24.2, -10.8), axe=X2), 'hit'), (1.28, dict(py=0, pz=-3.2, lean=6, yaw=0, hd=-4, hy=0, rh=(1.2, 24.2, -10.8), axe=X2))); kw['wl'] = T((0, 0), (.34, 1), (1.34, 1), (E, 0)); kw['grip'] = lambda t: LGR; kw['lh'] = lambda t: L0
    add(kw, roll=lambda t: .5 * ease(.7, .95, t) * (1 - ease(h, h + .1, t)) * math.sin(52 * t))
    def shine(t, o, v):
        w = ease(.58, .95, t) * (1 - ease(1.3, 1.5, t)); R, _ = near_pose(A, o, 'mirror'); c = tip_at(K, o, 'mirror', GC + V(0, 0, -.95)); k = bump(h - .03, h + .04, h + .12, 1.36, t)
        if w > .02: fxset(M, o, 'fx_glass', R, c, V(.2 + .8 * w, .2 + .8 * w, 1))
        if t > h - .04 and k > .01: u = (t - h) / .36; fxset(M, o, 'fx_shine', R @ rz(40 * u), c - R @ V(0, 0, .8), V(1, 1, 1) * (.7 + .75 * k)); fxset(M, o, 'fx_glints', R @ rx(-90) if 0 else R @ rx(-90), c - R @ V(0, 0, 1 + 2.5 * max(0, u)), V(1, 1.2, 1) * (.5 + 1.1 * max(0, u)) * k)
    out.append(K.clip('reflect', E, more=both(P(E, False, .8, T((0, 0), (.4, 2), (.9, 0), (h + .05, 9), (1.3, 4), (E, 0))), shine), **kw))
    hurts(K, out, .45, P(.45, False, 1., lambda t: 6 * bump(0, .1, .16, .45, t)), .5, (.8, 1.2, .8), (-.6, 1.2, -1), py=lambda t: .2 * bump(0, .1, .2, .45, t)); a = done(K, M, out, {}, 'mirror', tol=(1.2, .08, .02)); hits(K, 'swing', ['mirror'], .65, 2.8); print('   底', *[(n, b, low(K, n, b, ts)) for n, b, ts in (('idle', 'mirror', (0, 1.5)), ('walk', 'mirror', (0, .3, .6, .9)), ('swing', 'mirror', (.36, .65, .8, 1.)), ('reflect', 'mirror', (.32, 1.)), ('idle', 'cloth_front', (0, 1)), ('walk', 'cloth_front', (0, .4, .8)), ('swing', 'body', (0, .36, .65, .8)))]); return a
