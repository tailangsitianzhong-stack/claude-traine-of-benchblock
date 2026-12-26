"""決闘者・射手・楽士・影の手下の動き"""
from pal_move import *
def duelist_fx(M):
    Z.fxglow(M, 'fx_tip', (0, 14, 0), 17, 0, 1.4, 4); M.bone('fx_thrust', 'root', (0, 14, 0)); c = np.array([0, 14, 0.])
    def lens(q):
        if q.face not in ('north', 'south'): return None
        u = (q.y - 6) / 16; w = 1.7 * math.sin(math.pi * u ** 1.7); x = abs(q.x); return None if x > w else Z.em(2.2 + 3.6 * u - .8 * x) if x < .3 or x > w - .55 or rnd(q.i, q.j // 2, 3) < u - .35 else None
    for k in range(2): M.C('fx_thrust', f'fx_th_{k + 1}', c + [-2, -8 + .02 * k, -.25], c + [2, 8 + .02 * k, .25], Z.cut(lens), (0, 90 * k, 0), c); Z.share(M, 'thr')
def duelist(M):
    K = kin(M, 'rapier', ((0, 1, 0), (0, 0, 1)), hang={}); K.FOOT = (3, 1.5); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; B0 = K.AX; out = Out(); aim = lambda d, e=(0, 1, 0): A.aim('rapier', d, e); H = H_(M, 'rapier'); TIP = H + [0, 18, 0]
    P = lambda L, loop, a=1., back=lambda t: 0.: both(lambda t, o, v: pads(K, o, .35), fan(K, [('tail_r1', 'tail_r2')], L, loop, a, back), fan(K, [('tail_l1', 'tail_l2')], L, loop, a * .8, lambda t: num(back(t)) * 1.15), hide(M))
    # ---- 待機: つま先で拍を取り、剣先で小さな円を描く
    L = 2.4; br = lambda t: sn(t, L); s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('idle', L, True, bl=lambda t: .5, py=lambda t: -.45 + .3 * sn(t, L, 2), px=s(.35, 1, 1), lean=lambda t: 1 - 1.2 * br(t), yaw=s(3, 1, .5, 5), roll=s(1.5, 1, 1), hd=lambda t: 2 + 1.5 * br(t - .2), hy=s(6, 1, 2.4, -5), hr=s(4, 1, .9), rh=lambda t: R0 + [.4 * sn(t, L, 2, 1.57), .4 + .4 * sn(t, L, 2), 0], axe=lambda t: rx(5 * sn(t, L, 2)) @ ry(5 * sn(t, L, 2, 1.57)) @ B0, tl=lambda t: 7 * max(0, sn(t, L, 4, 0)) * bump(0, .3, 1., 1.3, t), more=P(L, True)))
    # ---- 歩き: ワルツのように、かかとを浮かせて左右へ踏みかえる
    L = .8; s = lambda *a, **k: wave(L, *a, **k); G = legs(L, 3.1, 1.9, toe=20)
    out.append(K.clip('walk', L, True, bl=lambda t: .5, py=lambda t: -.5 + .75 * math.cos(4 * math.pi * t / L + .8), px=s(1., 1, 2.2), lean=s(1, 2, .4, 4), yaw=s(9, 1, 1.2), roll=s(4.5, 1, 2.4), hd=s(1.2, 2, 1, 0), hy=s(-8, 1, 1.2), hr=s(-5, 1, 2.2), **G, sr=s(.5, 1, 2.2), sl=s(.5, 1, 2.2), rh=lambda t: R0 + [.3, s(.6, 2, .4)(t) + .7, s(.9, 1, 1.5)(t)], axe=lambda t: rx(s(6, 2, 1)(t)) @ ry(s(5, 1, 1)(t)) @ B0, more=P(L, True, 2.2, lambda t: 8.)))
    # ---- 剣を顔の前に立てて一礼し (0.12 - 0.19)、ひじを引いて沈み (0.32)、一直線に突く (0.40 秒)
    E, h = .80, .40; up = ((-.02, 1, -.06), (0, .06, 1)); fw = lambda x=0., y=0.: ((x, y, -1), (0, 1, y))
    kw = poses(K, E, (.13, dict(py=-.7, pz=.6, lean=20, yaw=8, hd=13, hy=-4, rh=(1.4, 15.2, -6.2), axe=up)), (.2, dict(py=-.7, pz=.6, lean=21, yaw=8, hd=14, hy=-4, rh=(1.4, 15.2, -6.2), axe=up)), (.33, dict(py=-2.2, pz=2.6, lean=2, yaw=-34, roll=-3, hd=0, hy=31, rh=(5.4, 16.4, 1.6), axe=fw(.05, .06), lh=(-7.2, 15.5, -3.4))),
        (h, dict(py=-3.1, pz=-9.5, lean=20, yaw=36, roll=3, hd=-15, hy=-30, rh=(-.6, 18.2, -7.2), axe=fw(.03, .02), lh=(-7.8, 18.6, 4.6)), 'hit'), (.52, dict(py=-3.1, pz=-9.8, lean=20, yaw=36, roll=3, hd=-15, hy=-30, rh=(-.6, 18.2, -7.2), axe=fw(.03, .02), lh=(-7.8, 19., 4.8))), world_=True, **stride(E, .3, .4, .56, .74, 'r', 2.4, -11), tl=T((0, 0), (.32, 0), (h, 46), (.56, 46), (.72, 0), (E, 0)), fl=T((0, 0), (.33, 0), (h, -1.5), (.56, -1.5), (.74, 0), (E, 0)))
    add(kw, py=lambda t: jolt(t, h, .2))
    def fx_(t, o, v):
        if h - .03 < t < h + .2:
            u = (t - h + .03) / .23; R, p = near_pose(A, o, 'rapier'); tip = tip_at(K, o, 'rapier', TIP)
            fxset(M, o, 'fx_thrust', R, tip - R @ V(0, 6.5 - 1.5 * u, 0), V(1.25 * (1 - u) + .05, 1.15, 1.25 * (1 - u) + .05))
            if t > h - .001: w = (t - h) / .2; fxset(M, o, 'fx_tip', rz(45 * w), tip, 1.25 * (.6 + .6 * w) * (1 - w ** 2))
    out.append(K.clip('attack', E, more=both(P(E, False, 1.4, T((0, 0), (.15, 4), (.33, 28), (h + .03, 44), (.6, 22), (E, 0))), fx_), **kw))
    hurts(K, out, .4, P(.4, False, 1, lambda t: 14 * bump(0, .1, .16, .4, t)), .9, (1, 2, .8), (-.4, 0, 0)); a = done(K, M, out, {}, 'rapier'); hits(K, 'attack', ['rapier'], .4, 2.2); return a

def archer_fx(M): Z.fxglow(M, 'fx_flash', (0, 14, 0), 19, 1.7, 2.4, 6)
def archer(M):
    K = kin(M, 'bow', ((0, 1, 0), (0, 0, -1)), main='left', hang={}); K.FOOT = (3, 1.); A = K.A; Q, R = K.arm['left']['hand'], K.arm['right']['hand']; B0 = K.AX; aim = lambda d, e=(0, 0, -1): A.aim('bow', d, e); out = Out(); fx = hide(M); G = H_(M, 'bow'); TP = {n: H_(M, n) - G for n in ('string_u', 'string_d')}; N0 = V(0, 0, TP['string_u'][2]); M0 = Z.basis((0, 0, -1), (0, 1, 0)); AO = H_(M, 'arrow')
    def string(nock):
        def f(t, o, v):
            n = np.asarray(nock(t), float)
            for k, p in TP.items(): d0, d = N0 - p, n - p; o[k] = (turn(unit(d0), unit(d)) @ A.local(k), None, V(1, np.linalg.norm(d) / np.linalg.norm(d0), 1))
        return f
    cape = lambda L, loop, a=1., back=lambda t: 0.: drape(K, ['cape_1', 'cape_2', 'cape_d'], L, loop, a, back)
    # ---- 待機: 吊られた人形のように、体の向きをゆっくり変える (横を向くほど細い線になる)
    L = 3.; br = lambda t: sn(t, L); s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('idle', L, True, bl=lambda t: .6, py=lambda t: .05 + .25 * br(t), yaw=s(15, 1, .3), lean=lambda t: -.8 * br(t), roll=s(2, 1, 1.3), hd=lambda t: 1.5 * br(t - .2), hy=s(16, 1, 2.2), hr=s(7, 1, .4), rh=lambda t: Q + [0, .5 + .4 * br(t), .4 * sn(t, L, 1, 1)], lh=lambda t: R + [.2 * br(t), .35 * br(t - .2), .5 * sn(t, L, 1, 2)], axe=lambda t: rz(2.5 * br(t - .3)) @ B0, more=both(string(lambda t: N0), cape(L, True, 1.3), fx)))
    # ---- 歩き: 糸で吊られたように、ひざを高く上げてかくかくと進む
    L = .9; s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('walk', L, True, bl=lambda t: .5, py=lambda t: -.3 + .55 * math.cos(4 * math.pi * t / L + .8), px=s(.5, 1, 2.2), lean=s(1, 2, .4, 5), yaw=s(13, 1, 1.2), roll=s(3.5, 1, 2.4), hd=s(1.5, 2, 1, -2), hy=s(-11, 1, 1.2), hr=s(-7, 1, 2.2), **legs(L, 3.2, 2.6, toe=10), rh=lambda t: Q + [0, 1.2 + s(.4, 2, .4)(t), s(1.4, 1, 1.5 + math.pi)(t)], axe=lambda t: rz(s(4, 1, 1)(t)) @ B0, lh=lambda t: R + [.2, s(.4, 2, .9)(t), s(1.6, 1, 1.5)(t)], more=both(string(lambda t: N0), cape(L, True, 1.8, lambda t: 8.), fx)))
    # ---- 弓を立てて矢をつがえ (0.36)、体を細い線になるまで横へ向けながら大きく引き絞る (0.46 - 0.80)。止めて、放つ (1.00 秒)
    E, h = 1.40, 1.00; FULL = V(0, 0, 11.6); LB = V(-.6, 17.4, -10.2); nk = P3((0, N0), (.42, N0), (.8, FULL), (.88, FULL), (h, FULL + V(0, 0, .5)), (h + .02, N0 - V(0, 0, .9), 'lin'), (h + .05, N0 + V(0, 0, .6)), (h + .08, N0 - V(0, 0, .3)), (h + .12, N0), (E, N0)); AM = aim((.02, 1, .02))
    kw = dict(bl=lambda t: .5, py=T((0, 0), (.34, -.6), (.8, -1), (h, -1.1), (h + .05, -.6), (E, 0)), pz=T((0, 0), (.8, .4), (h, .5), (h + .05, 1.4), (1.2, .8), (E, 0)), yaw=T((0, 0), (.34, -30), (.8, -72), (h, -74), (h + .05, -78), (1.16, -66), (E, 0)), lean=T((0, 0), (.34, 3), (.8, -1), (h, -2), (h + .05, -6), (E, 0)), hy=T((0, 0), (.34, 28), (.8, 70), (h, 72), (1.16, 62), (E, 0)), hd=T((0, 0), (.34, 5), (.8, 0), (h, -1), (h + .05, 3), (E, 0)), hw=lambda t: ease(.12, .36, t) * (1 - ease(1.12, 1.38, t)), wf=lambda t: ease(.12, .36, t) * (1 - ease(1.12, 1.38, t)),
        rh=P3((0, Q), (.36, LB + V(-.6, -.8, 2.)), (.8, LB), (h, LB), (h + .05, LB + V(0, .3, .5)), (1.12, LB + V(0, -.4, .8)), (E, Q)), axe=QT((0, B0), (.36, AM), (h, AM), (h + .05, aim((.03, 1, -.12), (0, -.12, -1))), (1.12, AM), (E, B0)), rp=pole(K, 'left', (-.6, -1, -.2), E), lp=pole(K, 'right', (.9, .5, .9), E),
        fl=T((0, 0), (.3, 0), (.5, -3.2), (1.14, -3.2), (1.34, 0), (E, 0)), ll=lambda t: 1.8 * bump(.3, .37, .43, .5, t) + 1. * bump(1.14, 1.2, 1.26, 1.34, t), fr=T((0, 0), (.44, 0), (.64, 2.6), (1.16, 2.6), (1.36, 0), (E, 0)), lr=lambda t: 1.2 * bump(.44, .52, .57, .64, t) + 1. * bump(1.16, 1.22, 1.28, 1.36, t), fxr=T((0, 0), (.44, 0), (.64, -40), (1.16, -40), (1.36, 0), (E, 0)))
    nw = lambda t: LB if t is None else None
    def handr(t):
        """右手: 矢をつがえてから放すまで弦の中点に付く"""
        g = P3((0, Q), (.36, LB + V(-.6, -.8, 2.)), (.8, LB), (h, LB), (E, Q))(t); return g + V(.1, -.2, 0) + np.asarray(nk(min(t, h))) + V(0, 0, .6)
    kw['lh'] = P3(*[(0, R), (.18, R + V(-.3, 2.6, -2.2))] + [(t, handr(t)) for t in np.arange(.38, h + .001, .04)] + [(h + .04, handr(h) + V(.8, .4, 2.2)), (1.14, handr(h) + V(1.5, -.8, 1.2)), (E, R)]); kw['hl'] = lambda t: ease(.12, .36, t) * (1 - ease(1.12, 1.36, t))
    k_ = lambda t: ease(.2, .38, t) if t <= h else 0.
    def arrow(t, o, v):
        Rb, pb = near_pose(A, o, 'bow'); R1, p1 = near_pose(A, o, 'arrow'); w = k_(t); X = Rb @ M0; put(A, o, 'arrow', frac(X @ R1.T, w) @ R1, p1 * (1 - w) + (pb + Rb @ np.asarray(nk(min(t, h)))) * w + V(0, 1.6, 0) * math.sin(math.pi * w), ONE * (1 if t <= h - 1e-6 else ease(1.2, 1.34, t)))
    out.append(K.clip('shoot', E, more=both(string(nk), arrow, cape(E, False, 1., T((0, 0), (.8, 4), (h, 4), (h + .06, 26), (1.2, 10), (E, 0))), flash(M, 'fx_flash', lambda t, o: tip_at(K, o, 'bow', G + V(0, 0, -2.5)), h, .2, 1.2), fx), **kw))
    hurts(K, out, .4, both(string(lambda t: N0), cape(.4, False, 1, lambda t: 16 * bump(0, .1, .16, .4, t)), fx), .9, P3((0, Q), (.1, Q + V(-.5, 1.5, .8)), (.4, Q)), P3((0, R), (.1, R + V(.6, 1.2, -.6)), (.4, R)), yaw=T((0, 0), (.09, 24), (.2, -8), (.4, 0))); return done(K, M, out, {}, 'bow', tol=(1.2, .08, .02))

def fiddler_fx(M):
    M.bone('fx_ring', 'root', (0, 6, 0)); R = 5.75
    def f(q):
        if q.face not in ('up', 'down'): return None
        r = math.hypot(q.x, q.z); a = math.atan2(q.x, q.z); w = .35 * math.sin(6 * a); d = [abs(r - k - w) for k in (2.2, 3.3, 4.4, 5.4)]; n = min(range(4), key=lambda i: d[i]); return Z.em(4.6 - .5 * (3 - n), .9) if d[n] < .26 and rnd(int(math.degrees(a) // 9), n) > .16 else None
    M.C('fx_ring', 'fx_r', (-R - .25, 5.75, -R - .25), (R + .25, 6.25, R + .25), Z.cut(f)); Z.fxsparks(M, 'fx_spark', (0, 12, 0), 8, 1.6, 2.5)
def fiddler(M):
    K = kin(M, 'fiddle_bow', ((0, 1, 0), (0, 0, 1)), hang=dict(cloth_front=('front', .5), cloth_back=('back', .5), cloth_right=('side', .5), cloth_left=('side', .5))); K.FOOT = (2.9, 1.2); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; B0 = K.AX; out = Out(); D = near_pose(A, {b: (A.local(b), None, None) for b in M.bones}, 'fiddle_bow')[0] @ V(0, 1, 0); fx = both(hide(M), hem(K)); ST = [f'string_{k}' for k in range(1, 5)]; VH = H_(M, 'violin')
    strs = lambda g, L=1.1: (lambda t, o, v: [o.__setitem__(b, (A.local(b), None, V(1 + num(g(t)) * (1 + .5 * math.sin(2 * math.pi * round(11 * L) / L * t + 2 * i)), 1, 1 + num(g(t))))) for i, b in enumerate(ST)])
    vio = lambda f: lambda t, o, v: o.__setitem__('violin', (f(t) @ A.local('violin'), None, None))
    # ---- 待機: 目を閉じるようにうつむき、葬送の曲をゆっくり弾く
    L = 3.; br = lambda t: sn(t, L); s = lambda *a, **k: wave(L, *a, **k); st = lambda t: 2.2 * sn(t, L, 1, .4)
    out.append(K.clip('idle', L, True, bl=lambda t: .5, py=lambda t: -.3 + .22 * sn(t, L, 2), px=s(.4, 1, .8), lean=lambda t: 3 + 2 * sn(t, L, 1, .4), yaw=s(4, 1, .8), roll=s(2.4, 1, .8), hd=lambda t: 4 + 3 * br(t - .3), hy=s(5, 1, 2.6, -4), hr=s(6, 1, .2, -4), rh=lambda t: R0 + D * st(t), axe=lambda t: rz(3 * sn(t, L, 1, 1.4)) @ B0, more=both(strs(lambda t: .25 + .25 * sn(t, L, 1, 1.9), L), fx)))
    # ---- 歩き: 引きずるような足どりで、細かく弾きながら進む
    L = 1.1; s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('walk', L, True, bl=lambda t: .5, py=lambda t: -.5 + .3 * math.cos(4 * math.pi * t / L + .8), px=s(.6, 1, 2.2), lean=s(1.2, 2, .4, 7), yaw=s(5, 1, 1.2), roll=s(4, 1, 2.4), hd=s(1.6, 2, 1, 0), hy=s(-5, 1, 1.2), hr=s(-6, 1, 2.2, -3), **legs(L, 2.5, 1.1, toe=9), rh=lambda t: R0 + D * s(1.6, 2, .4)(t), axe=lambda t: rz(s(3, 2, 1)(t)) @ B0, more=both(strs(s(.2, 2, .4, .2), L), fx)))
    # ---- 弓を根元まで寄せて身をかがめ (0.28)、のけぞって一気に引き抜く (0.40 秒)。4本の弦が太く光り、床に弦の波紋が広がる
    E, h = 1.00, .40; vr = lambda t: jolt(t, h, 1., 60, .45)
    kw = poses(K, E, (.2, dict(py=-1.2, lean=15, yaw=12, roll=-4, hd=9, hy=-6, hr=-8, rh=R0 + D * 3.2)), (.3, dict(py=-1.4, lean=17, yaw=14, roll=-5, hd=10, hy=-7, hr=-9, rh=R0 + D * 3.4 + [0, .2, 0])), (h, dict(py=.1, pz=.4, lean=-9, yaw=-13, roll=5, hd=-10, hy=8, hr=9, rh=R0 - D * 4.6 + [0, .8, .6]), 'hit'), (.66, dict(py=0, pz=.4, lean=-8, yaw=-12, roll=4, hd=-9, hy=7, hr=8, rh=R0 - D * 4.4 + [0, .6, .6])), rp=pole(K, 'right', (1, -.1, .5), E))
    add(kw, roll=lambda t: .8 * vr(t)); vf = lambda t: rx(6 * bump(.1, .24, .32, h, t)) @ rz(-7 * bump(h - .05, h + .02, .66, .95, t))
    lh_ = lambda t: L0
    out.append(K.clip('heal', E, more=both(strs(lambda t: .15 * bump(0, .1, .3, h, t) + .9 * bump(h - .04, h + .03, h + .1, .9, t)), flash(M, 'fx_spark', lambda t, o: tip_at(K, o, 'violin', VH + V(0, 3.5, 2)), h, .3, 1.5), ring_out(M, 'fx_ring', V(0, .6, 0), h, .5, .5, 3.4, 1.), fx), **kw))
    hurts(K, out, .4, both(strs(lambda t: .8 * bump(0, .05, .12, .36, t)), fx), .8, (1.4, .6, .4), (0, 0, 0)); return done(K, M, out, {}, 'fiddle_bow', tol=(1.2, .08, .02))

def thrall_fx(M):
    M.bone('fx_claw', 'root', (0, 5, 0)); c = V(0, 5, 0)
    def f(q):
        if q.face not in ('north', 'south'): return None
        u = (q.y - 1) / 8; v = q.x + 1.4 * math.sin(math.pi * u) - .7; k = [abs(v - x) for x in (-1.9, 0, 1.9)]; i = min(range(3), key=lambda j: k[j]); w = .62 * math.sin(math.pi * min(1, max(0, u + .08 * (i - 1)))) ** .7; return None if k[i] > w else Z.em(3. + 2.6 * (1 - u) - 1.2 * k[i])
    M.C('fx_claw', 'fx_c', c - [3.5, 4, .25], c + [3.5, 4, .25], Z.cut(f))
def thrall(M):
    K = kin(M, 'right_hand', ((0, 1, 0), (0, 0, 1)), hang={}); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; B0 = K.AX; LH0 = A.rel('left_hand'); out = Out(); fx = both(hide(M), lambda t, o, v: o.__setitem__('pool', (ry(v['yaw'] * .6), V(v['px'], 0, v['pz']), None))); F1 = [f'{n}_f{k}' for n in ('right', 'left') for k in (1, 2, 3, 4)]
    def grip(f):
        """指: f(t, 指の番号 0-3, 右か) -> 曲げる角度 (+ で握る)"""
        def g(t, o, v):
            for i, b in enumerate(F1): a = num(f(t, i % 4, i < 4)); o[b] = (A.local(b) @ rx(-a), None, None); o[b + 'b'] = (A.local(b + 'b') @ rx(-a * .8), None, None)
        return g
    mist = lambda L, loop, a=1.: both(swayer(K, ['wisp_1', 'wisp_2', 'wisp_3'], L, loop, 9 * a, 1, 'y', 0.), swayer(K, ['curl_1', 'curl_2', 'curl_3'], L, loop, 9 * a, 1, 'x')); lhd = lambda f: held(K, 'left_hand', lambda t: f(t) @ LH0)
    one = lambda t: 1.
    # ---- 待機: 床に手をついて、首をかしげながら指で床をたたく
    L = 2.; br = lambda t: sn(t, L); s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('idle', L, True, bl=lambda t: .6, py=lambda t: .35 * br(t), px=s(.4, 1, 1), lean=lambda t: 3 * br(t), yaw=s(4, 1, .8), hd=lambda t: -2 - 4 * br(t - .2), hy=s(14, 1, 2.2), hr=s(13, 1, .5), hw=one, hl=one, wf=one, axe=lambda t: A.W0['right_hand'][0], more=both(held(K, 'left_hand', lambda t: A.W0['left_hand'][0], True), grip(lambda t, i, r: 9 * max(0, sn(t, L, 4, -.8 * i + (0 if r else 2.5)))), mist(L, True), fx)))
    # ---- 歩き: 両手を交互に伸ばし、床をつかんで体を引き寄せる
    L = .8; s = lambda *a, **k: wave(L, *a, **k); sw = lambda p: (lambda t: num(swing(p, 2.3, L, .55)(t))); lf = lambda p: (lambda t: num(lift(p, 3., L, .55)(t)))
    W = A.W0['right_hand'][0]; WL = A.W0['left_hand'][0]
    out.append(K.clip('walk', L, True, bl=lambda t: .6, py=lambda t: .2 + .5 * sn(t, L, 2, 1), pz=s(.7, 2, .4), px=s(.7, 1, 2.2), lean=s(3, 2, .4, 9), yaw=s(13, 1, 1.2), roll=s(4, 1, 2.4), hd=s(3, 2, 1, -10), hy=s(-10, 1, 1.2), hr=s(8, 1, 2.2), hw=one, hl=one, wf=one, rh=lambda t: R0 + [0, lf(0)(t), sw(0)(t) - .5], lh=lambda t: L0 + [0, lf(.5)(t), sw(.5)(t) - .5], axe=lambda t: rx(-6 * lf(0)(t)) @ W, more=both(held(K, 'left_hand', lambda t: rx(-6 * lf(.5)(t)) @ WL, True), grip(lambda t, i, r: 16 * bump(.08, .2, .4, .55, (t / L + (0 if r else .5)) % 1) - 7 * lf(0 if r else .5)(t)), mist(L, True, 1.4), fx)))
    # ---- 縮こまって両手を振りかぶり (0.22)、跳びついて両の爪で上からかきむしる (0.35 秒)
    E, h = .70, .35; hp = lambda n: lambda k: k
    up = lambda s_: rx(62) @ rz(8 * s_) @ (W if s_ > 0 else WL); dn = lambda s_: rx(-6) @ rz(-10 * s_) @ (W if s_ > 0 else WL)
    kw = poses(K, E, (.17, dict(py=-1.4, pz=2.4, lean=-14, yaw=8, hd=10, rh=(7., 11.4, 1.8), lh=(-7., 10.6, 1.8), axe=up(1))), (.24, dict(py=-1.2, pz=2.6, lean=-17, yaw=9, hd=12, rh=(7., 12, 2.2), lh=(-7., 11.2, 2.2), axe=up(1))), (h, dict(py=3.4, pz=-13, lean=26, yaw=-7, hd=-20, rh=(2.8, 7., -6.6), lh=(-3.2, 7.6, -6.2), axe=dn(1)), 'hit'), (.42, dict(py=1.2, pz=-13.4, lean=26, yaw=-9, hd=-18, rh=(2.4, 7.4, -6.4), lh=(-3, 7.8, -6), axe=dn(1))), (.5, dict(py=.2, pz=-11, lean=18, yaw=-5, hd=-12, rh=(3.6, 5.6, -5.6), lh=(-4, 5.8, -5.2), axe=rx(-4) @ W)), rp=pole(K, 'right', (1, .4, .4), E), lp=pole(K, 'left', (-1, .4, .4), E))
    lq = QT((0, WL), (.17, up(-1)), (.24, up(-1)), (h, dn(-1)), (.42, dn(-1)), (.5, rx(-4) @ WL), (E, WL))
    out.append(K.clip('attack', E, more=both(held(K, 'left_hand', lq), grip(lambda t, i, r: -26 * bump(.04, .16, .26, h, t) + 14 * bump(h - .02, h + .05, .5, .66, t)), mist(E, False, 1.5), flash(M, 'fx_claw', lambda t, o: (tip_at(K, o, 'right_hand', H_(M, 'right_hand')) + tip_at(K, o, 'left_hand', H_(M, 'left_hand'))) / 2 + V(0, -1.5, -5.5), h, .2, 1.35, lambda u: rx(-20) @ rz(-8)), fx), **kw))
    # ---- 出現: 床に影のしみが広がり (0.22)、両手から先に伸び上がって、行き過ぎてから落ち着く
    E = .8; sy = T((0, .03), (.2, .05), (.52, 1.18), (.64, .94), (E, 1)); sx = T((0, .15), (.2, 1.15), (.5, .9), (.64, 1.04), (E, 1)); g = lambda t: 1 - ease(.5, .78, t)
    def rise(t, o, v): o['root'] = (I3, None, V(num(sx(t)), num(sy(t)), num(sx(t))))
    out.append(K.clip('emerge', E, bl=lambda t: .6, lean=T((0, -14), (.4, -18), (.6, 8), (E, 0)), hd=T((0, 16), (.42, 14), (.6, -8), (E, 0)), hr=T((0, 14), (.5, -8), (E, 0)), yaw=T((0, 14), (.5, -6), (E, 0)), rh=lambda t: R0 + V(-.6, 6.5, 1.5) * num(g(t)), lh=lambda t: L0 + V(.6, 5.5, 1.5) * num(g(t)), axe=lambda t: rx(58 * num(g(t))) @ W, more=both(held(K, 'left_hand', lambda t: rx(58 * num(g(t))) @ WL), grip(lambda t, i, r: -22 * bump(.1, .3, .46, .66, t)), mist(E, False, 1.4), rise, fx)))
    hurts(K, out, .4, both(lhd(lambda t: rx(20 * bump(0, .08, .14, .4, t))), grip(lambda t, i, r: 26 * bump(0, .07, .16, .4, t)), mist(.4, False, 1.4), fx), .6, (-.8, 2.4, .8), (.8, 2.8, .8), py=T((0, 0), (.1, -.6), (.4, 0))); a = done(K, M, out, {}, 'right_hand', tol=(1.2, .08, .02)); hits(K, 'attack', ['right_hand', 'left_hand'] + F1 + [b + 'b' for b in F1], .35, 1.6); return a
