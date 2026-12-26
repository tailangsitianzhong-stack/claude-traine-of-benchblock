"""聖騎士・歌い手・助祭の動き"""
from cath_move import *
import cathedral as Z
def templar_fx(M): Z.glasscut(M, (0, 13, 0), 19, 6, 4)
def templar(M):
    K = kin(M, 'sword', ((0, 1, 0), (0, 0, 1)), hang=dict(cloth_front=('front', .6), cloth_back=('back', .5), cloth_right=('side', .5), cloth_left=('side', .5))); K.FOOT = (3.4, 2); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; out = Out(); fx = hide(M); B0 = K.AX; S0 = A.rel('shield'); P = both(lambda t, o, v: pads(K, o, .3), hem(K)); shd = lambda f=lambda t: I3: held(K, 'shield', lambda t: f(t) @ S0)
    # ---- 待機: 盾を前に立て、剣を胸の前へ掲げて祈るように一礼 (0.8 - 1.7)
    L = 2.6; br = lambda t: sn(t, L); pr = lambda t: bump(.6, 1., 1.5, 1.95, t); up = A.aim('sword', (-.05, 1, -.12), (0, .1, -1)); q = QT((0, B0), (.6, B0), (1., up), (1.5, up), (1.95, B0), (L, B0))
    out.append(K.clip('idle', L, True, bl=lambda t: .5, py=lambda t: -.35 + .22 * br(t), lean=lambda t: 2 - 1.1 * br(t) + 4 * pr(t), hd=lambda t: 1.4 * br(t - .2) + 11 * pr(t), hy=lambda t: 8 * sn(t, L, 1, 2.6) * (1 - pr(t)), rh=lambda t: R0 + V(-4.2, 1.6, -1.2) * pr(t) + [0, .3 * br(t) + .1, 0], axe=lambda t: rx(1.5 * br(t - .3)) @ q(t), lh=lambda t: L0 + V(-1.2, -.4, 1) * pr(t) + [0, .25 * br(t - .1), 0], more=both(P, shd(), fx)))
    # ---- 歩き: 盾の陰に身を入れ、足並みをそろえた行進
    L = .9; s = lambda *a, **k: wave(L, *a, **k); lo = A.aim('sword', (.3, .35, -.9), (0, .9, .35))
    out.append(K.clip('walk', L, True, bl=lambda t: .5, py=lambda t: -.55 + .4 * math.cos(4 * math.pi * t / L + .8), px=s(.5, 1, 2.2), lean=s(1, 2, .4, 6), yaw=s(5, 1, 1.2, 4), roll=s(2.5, 1, 2.4), hd=s(1.2, 2, 1, -4), hy=s(-4, 1, 1.2, -4), **legs(L, 3.1, 1.6, toe=14), rh=lambda t: R0 + [.4, s(.3, 2, .4)(t) - .6, s(1.8, 1, 1.5)(t) + .6], axe=lambda t: rx(s(5, 1, 1)(t)) @ lo, lh=lambda t: L0 + [1., .6 + s(.3, 2, .9)(t), -.4 + s(.6, 1, 1.5 + math.pi)(t)], more=both(P, shd(lambda t: rz(s(2, 1, 1)(t)) @ rx(s(2, 2, 1)(t))), fx)))
    # ---- 盾を押し出し、その陰の左肩口へ剣を引いて (0.18 - 0.31)、盾を払い除けながら左から右へ大きく斬る (0.40 秒)
    E, h = .80, .40
    kw = poses(K, E, (.18, dict(py=-1, pz=.8, lean=6, yaw=20, roll=-3, hd=-3, hy=-16, rh=(-1.5, 16.4, -6), axe=((-.75, .6, .3), (.6, .7, 0)), lh=(-4, 12.5, -7.5))), (.31, dict(py=-1.3, pz=1.4, lean=4, yaw=34, roll=-4, hd=-3, hy=-28, rh=(-2.6, 17, -5), axe=((-.75, .5, .65), (.6, .75, 0)), lh=(-4.5, 12.8, -7))),
        (h, dict(py=-1.8, pz=-7, lean=15, yaw=-12, roll=3, hd=-7, hy=9, rh=(4.2, 14.2, -8.6), axe=((-.1, .02, -1), (1, .1, -.1)), lh=(-8.6, 14, -1)), 'lin'), (.47, dict(py=-1.8, pz=-7.4, lean=14, yaw=-34, roll=4, hd=-5, hy=28, rh=(8.4, 13, -6.5), axe=((.9, -.12, -.45), (.45, 0, .9)), lh=(-8.8, 14, 1))), (.57, dict(py=-1.6, pz=-7, lean=12, yaw=-38, roll=4, hd=-4, hy=30, rh=(8.8, 12.4, -4.5), axe=((1, -.2, -.1), (.1, 0, 1)), lh=(-8.6, 13.8, 1))), **stride(E, .25, .39, .56, .73, 'l', 2., -7.5), sr=T((0, 0), (.05, 0), (.16, .8), (.6, .8), (.72, 0), (E, 0)))
    ss = QT((0, I3), (.18, ry(4) @ rx(-6)), (.31, ry(6) @ rx(-8)), (h, ry(58)), (.57, ry(66)), (E, I3)); add(kw, py=lambda t: jolt(t, h, .25)); out.append(swept(K, 'attack', E, kw, both(P, shd(ss), fx), 'sword', H_(M, 'sword') + [0, 11, 0], h, 4, 19, back=.06, on=.06))
    hurts(K, out, .4, both(P, shd(lambda t: rz(9 * bump(0, .07, .12, .4, t))), fx), .9, (.8, 1.2, .8), (.6, 1.2, -1)); a = done(K, M, out, {}, 'sword'); hits(K, 'attack', ['sword'], .4, 1.8); print('   盾の下', [low(K, n, 'shield', ts) for n, ts in (('idle', (0, 1.2)), ('walk', (0, .2, .5)), ('attack', (.2, .4, .57)))]); return a

def cantor_fx(M): Z.fxstar(M, 'fx_note', (0, 14, 0), 17, 1.8, 2.6, 6, 'v', cross=True); Z.fxhalo(M, 'fx_voice', (0, 9, 0), 3.5, 'vw', 8)
def cantor(M):
    K = kin(M, 'score', ((0, 1, 0), (0, 0, 1)), hang=dict(cloth_front=('front', .5), cloth_back=('back', .5), cloth_right=('side', .5), cloth_left=('side', .5))); K.FOOT = (2.75, 1.5); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; out = Out(); fx = both(hide(M), hem(K)); B0 = K.AX; SH_ = {k: H_(M, f'shard_{k}') for k in (1, 2, 3)}; W0 = {k: A.W0[f'shard_{k}'][0] for k in SH_}; HD = H_(M, 'head')
    def orb(a, up=lambda t: 0., r=lambda t: 1., skip=(), tilt=lambda t: 0.):
        """頭のまわりを回る3枚。a(t): 度"""
        def f(t, o, v):
            hp = near_pose(A, o, 'chest')[1] - A.W0['chest'][1]
            for k, p in SH_.items():
                if k in skip and skip[k](t): continue
                R = ry(-num(a(t))); q = p * [num(r(t)), 1, num(r(t))]; put(A, o, f'shard_{k}', R @ W0[k] @ rx(num(tilt(t))), R @ q + hp + [0, num(up(t)) + .8 * (math.sin(math.radians(num(a(t))) + 2.1 * k) - math.sin(2.1 * k)), 0], V(1, 1, 1))
        return f
    sing = lambda f: local(K, jaw=lambda t: (rx(-num(f(t))), None, None)); veil = lambda *a, **k: drape(K, ['veil_1', 'veil_2'], *a, **k)
    # ---- 待機: 歌いながら左手で拍をとる。片は3秒で頭を1周
    L = 3.; br = lambda t: sn(t, L); beat = lambda t: V(1.3 * sn(t, L, 2, 0), 1.5 * abs(sn(t, L, 1, 0)) + .5 * sn(t, L, 4), .5 * sn(t, L, 2, 1.5)); la = lambda t: 7 + 6 * sn(t, L, 2, 1) + 4 * sn(t, L, 3)
    out.append(K.clip('idle', L, True, bl=lambda t: .5, py=lambda t: -.2 + .2 * br(t), lean=lambda t: 1 - 1.4 * br(t), roll=lambda t: 1.4 * sn(t, L, 1, 1), hd=lambda t: 3 + 3 * br(t - .2), hy=lambda t: 9 * sn(t, L, 1, .6), hr=lambda t: 5 * sn(t, L, 1, 2), rh=lambda t: R0 + [0, .35 * br(t - .1) + .1, 0], axe=lambda t: rx(2 * br(t - .3)) @ B0, lh=lambda t: L0 + beat(t), more=both(orb(lambda t: 360 * t / L), sing(la), veil(L, True), fx)))
    # ---- 歩き: 小またで、体を左右にゆるく揺らす
    L = 1.; s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('walk', L, True, bl=lambda t: .5, py=lambda t: -.4 + .3 * math.cos(4 * math.pi * t / L + .8), px=s(.5, 1, 2.2), lean=s(1, 2, .4, 5), yaw=s(4, 1, 1.2), roll=s(3.5, 1, 2.4), hd=s(1.2, 2, 1, 0), hy=s(-4, 1, 1.2), hr=s(-3, 1, 2.4), **legs(L, 2.4, 1., toe=9), rh=lambda t: R0 + [.2, s(.3, 2, .4)(t) + .2, .3], axe=lambda t: rx(s(3, 2, 1)(t)) @ B0, lh=lambda t: L0 + [0, s(.4, 2, .9)(t) - 1.2, s(1.6, 1, 1.5 + math.pi)(t)], more=both(orb(lambda t: 360 * t / L if 0 else 360 * t / L), sing(s(4, 1, 0, 5)), veil(L, True, 1.5, lambda t: 7), fx)))
    # ---- 左手で片を1枚呼び寄せ (0.15 - 0.50)、のけぞって息を吸い、手の前で回して (0.55 - 0.95)、大きく歌って放つ (1.00 秒)。1.20 秒から新しい片が頭のまわりに戻る
    E, h = 1.40, 1.00; ang = T((0, 0), (.3, 40), (h, 420), (E, 720)); g = lambda t: near_pose(A, o_[0], 'left_forearm'); LT = K.arm['left']
    kw = poses(K, E, (.2, dict(py=-.2, lean=-2, yaw=-6, hd=3, hy=6, lh=(-8.6, 21.5, -5.5))), (.5, dict(py=-.9, pz=.8, lean=2, yaw=-14, hd=2, hy=14, lh=(-4.5, 17.5, -8.2), rh=(5, 11.5, -5.5))), (.93, dict(py=-.6, pz=.9, lean=-9, yaw=-30, roll=3, hd=9, hy=27, lh=(-5.2, 18.4, -5), rh=(6, 11.6, -4))), (h, dict(py=-1.2, pz=-2.6, lean=13, yaw=20, roll=-3, hd=-1, hy=-17, lh=(-3.2, 16.6, -9.6), rh=(6.2, 12.4, -3)), 'hit'), (1.14, dict(py=-1.1, pz=-2.4, lean=11, yaw=17, roll=-2, hd=1, hy=-15, lh=(-3.4, 16.8, -9.5), rh=(6, 12.2, -3.4))), **stride(E, .84, .98, 1.16, 1.34, 'l', 1.6, -4.5), lp=pole(K, 'left', (-1, -.5, .3), E))
    AIM = lambda sp: rx(90) @ ry(sp)                                                                     # 片の先 (+Y) を前へ
    def bolt(t, o, v):
        """shard_1: 頭の輪から左手の前へ。1.00 秒で消える"""
        hp = near_pose(A, o, 'chest')[1] - A.W0['chest'][1]; R, p = near_pose(A, o, 'left_forearm'); hand = p + R @ (np.array(LT['tipm']) if 'tipm' in LT else (A.W0['left_forearm'][0].T @ (L0 - A.W0['left_forearm'][1]))); a = ry(-num(ang(t))); home = a @ SH_[1] + hp; w = ease(.14, .5, t)
        if t <= h: tgt = hand + V(.3, 1.4, -4.4); f_ = home * (1 - w) + tgt * w + V(-3, 2.5, -1) * math.sin(math.pi * w); put(A, o, 'shard_1', frac(AIM(900 * ease(.5, h, t) ** 2) @ (a @ W0[1]).T, w) @ (a @ W0[1]), f_, V(1, 1, 1) * (1 + .18 * ease(.6, .95, t)) if t < h - 1e-6 else V(0, 0, 0))
        else: put(A, o, 'shard_1', a @ W0[1] @ ry(360 * (1 - ease(1.2, E, t))), home, V(1, 1, 1) * ease(1.2, 1.36, t))
    palm = lambda t, o: tip_at(K, o, 'left_forearm', (0, 0, 0)) if 0 else near_pose(A, o, 'left_forearm')[1] + near_pose(A, o, 'left_forearm')[0] @ (A.W0['left_forearm'][0].T @ (L0 - A.W0['left_forearm'][1])) + V(0, 1, -7)
    out.append(K.clip('shoot', E, more=both(orb(ang, lambda t: 1.4 * bump(.4, .9, h, 1.3, t), lambda t: 1 - .16 * bump(.5, .92, .97, h, t) + .3 * bump(h - .02, h + .06, h + .12, 1.35, t), {1: lambda t: True}, lambda t: -16 * bump(.5, .9, h, 1.2, t)), bolt, sing(T((0, 3), (.5, 4), (.93, 12), (h, 34), (1.18, 28), (E, 3)) if 0 else T((0, 0), (.5, 4), (.93, 10), (h, 32), (1.18, 26), (E, 0))), veil(E, False, 1., T((0, 0), (.93, -8), (h, 22), (1.2, 8), (E, 0))), flash(M, 'fx_note', palm, h, .2, 1.3), ring_out(M, 'fx_voice', V(0, 20, -7), h, .3, .4, 2.) if 0 else (lambda t, o, v: fxset(M, o, 'fx_voice', rx(90) @ ry(80 * (t - h)), V(-1, 19.5, -9 - 24 * (t - h)), (.35 + 5. * (t - h)) * (1 - ease(h + .2, h + .3, t))) if h < t < h + .3 else None), fx), **kw))
    hurts(K, out, .4, both(orb(lambda t: 0, lambda t: 0, lambda t: 1 + .35 * bump(0, .09, .14, .4, t), (), lambda t: 25 * bump(0, .08, .14, .4, t)), sing(lambda t: 26 * bump(0, .06, .14, .36, t)), veil(.4, False, 1, lambda t: 14 * bump(0, .1, .16, .4, t)), fx), .9, (.8, 1.2, .8), (-1, 2, -1)); return done(K, M, out, {}, 'score', tol=(1.2, .08, .02))

def deacon_fx(M): Z.fxhalo(M, 'fx_ring', (0, 9.5, 0), 5, 'y', 16, ring_=2.); Z.fxstar(M, 'fx_chime', (0, 12, 0), 17, 1.8, 2.6, 8, 'y', cross=True)
def deacon(M):
    K = kin(M, 'bell', ((0, 1, 0), (0, 0, 1)), hang=dict(cloth_front=('front', .5), cloth_back=('back', .5), cloth_right=('side', .5), cloth_left=('side', .5))); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; out = Out(); fx = both(hide(M), hem(K)); B0 = K.AX; FL = [f'flame_{k}' for k in range(1, 11)]
    clap = lambda f: local(K, clapper=lambda t: (rz(num(f(t))), None, None)); vot = lambda *a, **k: dangle(K, ['votive'], *a, **k)
    def fires(L, loop=True, n=5, up=lambda i, t: (1., 1.)):
        """火: いつも上へ。up(i, t) -> (高さ, 太さ)"""
        def f(t, o, v):
            e = env(t, L, loop) if not loop else 1
            for i, b in enumerate(FL): R = near_pose(A, o, A.B[b]['parent'])[0].T @ A.W0[b][0]; hgt, wd = up(i, t); m = n + (i % 3); o[b] = (R @ rz(7 * e * sn(t, L, n, 1.9 * i) - v['roll'] * .4) @ rx(v['lean'] * .25 + 5 * e * sn(t, L, n - 1, 2.3 * i)), None, V(wd * (1 + .06 * e * sn(t, L, m, i)), hgt * (1 + .14 * e * sn(t, L, m, 1.7 * i) + .06 * e * sn(t, L, 2 * n + 1, i)), wd * (1 + .06 * e * sn(t, L, m, i))))
        return f
    # ---- 待機: 首をかしげると火がなびく。鐘を2度、小さく鳴らす (1.5 - 2.0)
    L = 2.8; br = lambda t: sn(t, L); tk = lambda t: bump(1.4, 1.55, 1.95, 2.15, t) * math.sin(2 * math.pi * 3.2 * (t - 1.4))
    out.append(K.clip('idle', L, True, bl=lambda t: .5, py=lambda t: .12 + .12 * br(t), lean=lambda t: 5 - 1.4 * br(t), roll=lambda t: 1.6 * sn(t, L, 1, .8), hd=lambda t: -3 + 2 * br(t - .2), hy=lambda t: 7 * sn(t, L, 1, 2.2), hr=lambda t: 6 * sn(t, L, 1, .4), rh=lambda t: R0 + [0, .3 * br(t), 0] + V(0, 1., -.4) * bump(1.3, 1.5, 1.95, 2.25, t), axe=lambda t: rz(15 * tk(t)) @ rx(2 * br(t - .2)) @ B0, lh=lambda t: L0 + [0, .4 * br(t - .3), 0], more=both(clap(lambda t: -24 * tk(t - .06)), vot(L, True, .3), fires(L), fx)))
    # ---- 歩き: 釣鐘そのもののように、裾を左右へ振って進む (足は見えない)
    L = 1.1; s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('walk', L, True, bl=lambda t: 1., py=lambda t: .75 + .4 * math.cos(4 * math.pi * t / L + .8), px=s(.8, 1, 2.2), lean=s(1.4, 2, .4, 5), yaw=s(6, 1, 1.2), roll=s(6, 1, 2.2), hd=s(1.4, 2, 1, -2), hy=s(-6, 1, 1.2), hr=s(-7, 1, 2.), rh=lambda t: R0 + [.2, s(.4, 2, .4)(t) + .2, s(.9, 1, 1.5)(t)], axe=lambda t: rz(s(9, 1, 2)(t)) @ rx(s(5, 1, .5)(t)) @ B0, lh=lambda t: L0 + [0, s(.4, 2, .9)(t) + .2, s(.9, 1, 1.5 + math.pi)(t)], more=both(clap(s(-22, 1, 1.2)), vot(L, True, 1.), fires(L, n=3), fx)))
    # ---- 鐘を引き寄せて身を縮め (0.20 - 0.31)、高く掲げて振り鳴らす (0.40 秒)。ろうそくの火が端から順に高く燃え上がり、床に光の輪
    E, h = 1.00, .40; rg = lambda t: math.exp(-5 * max(0, t - h)) * math.sin(2 * math.pi * 5 * (t - h)) * (t > h) * (1 - ease(.85, E, t))
    kw = poses(K, E, (.2, dict(py=.6, lean=13, yaw=10, roll=0, hd=-9, hy=-6, rh=(4, 12.4, -6.4), lh=(-4.8, 9, -6.2), axe=((.35, .9, -.4), (0, .4, .9)))), (.31, dict(py=.7, lean=15, yaw=14, hd=-11, hy=-8, rh=(3.6, 12.2, -6.4), lh=(-4.8, 8.8, -6.2), axe=((.5, .85, -.4), (0, .4, .9)))), (h, dict(py=.6, lean=-8, yaw=-10, roll=3, hd=12, hy=6, rh=(7.6, 20.4, -4.2), lh=(-8.4, 13.6, -4.4), axe=((-.35, 1, .1), (0, 0, 1))), 'hit'), (.74, dict(py=.5, lean=-6, yaw=-8, roll=2, hd=10, hy=5, rh=(7.4, 20, -4.4), lh=(-8.2, 13.2, -4.6), axe=((-.1, 1, 0), (0, 0, 1)))), lp=pole(K, 'left', (-1, -.6, .3), E))
    kw['axe'] = (lambda g: lambda t: rz(30 * rg(t)) @ g(t))(kw['axe'])
    def rise_(i, t): d = .03 * (i if i < 7 else 2) ; k = bump(h - .03 + d, h + .09 + d, .72, .95, t); dip = bump(.06, .24, .3, h, t); return 1 + 1.9 * k * (1 + .12 * math.sin(38 * t + 2 * i) * (1 - ease(.7, .95, t))) - .45 * dip, 1 + .35 * k - .15 * dip
    out.append(K.clip('heal', E, more=both(clap(lambda t: -45 * rg(t - .02)), vot(E, False, 1., ((h, 12),)), fires(E, False, 4, rise_), flash(M, 'fx_chime', lambda t, o: tip_at(K, o, 'bell', H_(M, 'bell') + [0, -4, 0]), h, .28, 1.4), ring_out(M, 'fx_ring', V(0, .5, 0), h, .5, .8, 4.4), fx), **kw))
    hurts(K, out, .4, both(clap(lambda t: 26 * math.sin(30 * t) * bump(0, .05, .15, .4, t)), vot(.4, False, 1., ((.05, 16),)), fires(.4, False, 3, lambda i, t: (1 - .6 * bump(0, .06, .12, .36, t), 1.)), fx), .5, (.8, 1.2, .8), (-1, 1.5, -1), py=lambda t: .3 * bump(0, .1, .2, .4, t)); a = done(K, M, out, {}, 'bell', tol=(1.2, .08, .02)); print('   高さの底', [low(K, n, b, ts) for b in ('body', 'cloth_front', 'cloth_right') for n, ts in (('idle', (0, 1)), ('walk', (0, .2, .5)), ('heal', (.3, .4, .7)))]); return a
