"""獄吏・弩兵・教誨師の動き"""
from gaol_move import *
import gaol as Z
def warder_fx(M): Z.keycut(M, (0, 13, 0), 17, 6, 4)
def warder(M):
    K = kin(M, 'club', ((0, 1, 0), (0, 0, 1)), hang=dict(cloth_front=('front', .6), cloth_back=('back', .5), cloth_right=('side', .5), cloth_left=('side', .5))); K.FOOT = (3.6, 2); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; out = Out(); fx = hide(M); P = both(lambda t, o, v: pads(K, o, .3), hem(K)); B0 = K.AX
    # ---- 待機: 左手の枷をくるくる回し (0.9 - 1.7)、鍵束を鳴らして首をかしげる
    L = 2.6; br = lambda t: sn(t, L); tw = lambda t: bump(.6, .95, 1.6, 2., t); spinr = lambda t: 720 * ease(.8, 1.75, t)
    def twirl(t, o, v): R, _ = near_pose(A, o, 'left_forearm'); q = o['manacle'][0]; o['manacle'] = (R.T @ rx(-spinr(t)) @ (R @ q), None, None)
    out.append(K.clip('idle', L, True, bl=lambda t: .5, py=lambda t: -.4 + .25 * br(t), lean=lambda t: 9 - 1.4 * br(t), hd=lambda t: 6 + 1.5 * br(t - .2), hy=lambda t: 9 * sn(t, L, 1, 2.2), hr=lambda t: 9 * tw(t), rh=lambda t: R0 + [.2 * br(t), .4 * br(t) + .3, .6], axe=lambda t: rz(3 * br(t - .2)) @ rx(-5 * br(t - .3)) @ B0, lh=lambda t: L0 + V(-.6, 2.2, -1.6) * tw(t) + [0, .3 * br(t), 0], more=both(P, dangle(K, ['keys', 'manacle'], L, True, .8, ((1.75, 10),)) if 0 else dangle(K, ['keys', 'manacle'], L, True, .9), twirl, fx)))
    # ---- 歩き: がに股で肩を左右に揺すり、棍棒を肩にかつぐ
    L = .9; s = lambda *a, **k: wave(L, *a, **k); sh = A.aim('club', (.25, .8, .75), (0, -.7, .7))
    out.append(K.clip('walk', L, True, bl=lambda t: .55, py=lambda t: -.75 + .45 * math.cos(4 * math.pi * t / L + .8), px=s(.8, 1, 2.2), lean=s(1.4, 2, .4, 9), yaw=s(8, 1, 1.2), roll=s(6, 1, 2.4), hd=s(1.5, 2, 1, 5), hy=s(-6, 1, 1.2), hr=s(4, 1, 2.4), **legs(L, 3.2, 1.7, toe=14), rh=lambda t: V(7.6, 13.6, -4.4) + [0, s(.4, 2, .4)(t), 0], axe=lambda t: rx(s(3, 2, .6)(t)) @ sh, lh=lambda t: L0 + [0, .4 + s(.3, 2, .9)(t), s(2.6, 1, 1.5 + math.pi)(t)], more=both(P, dangle(K, ['keys', 'manacle'], L, True, 2.2), fx)))
    # ---- 棍棒を右の耳の後ろまで振りかぶり、伸び上がって (0.20 - 0.33)、踏みこんで真上から振り下ろす (0.40 秒)
    E, h = .80, .40
    kw = poses(K, E, (.20, dict(py=.4, pz=1.8, lean=-9, yaw=-24, roll=5, hd=2, hy=20, rh=(7.6, 20, 1.6), axe=((.35, .75, .8), (0, -.8, .7)), lh=(-5.5, 13, -7))), (.33, dict(py=.6, pz=2.2, lean=-13, yaw=-30, roll=6, hd=3, hy=25, rh=(7.4, 21, 2.2), axe=((.35, .5, 1), (0, -1, .5)), lh=(-5, 14, -7.5))),
        (h, dict(py=-2.4, pz=-8.6, lean=31, yaw=26, roll=-5, hd=-14, hy=-14, rh=(3.6, 14.6, -8.6), axe=((-.05, .22, -1), (0, 1, .22)), lh=(-8.5, 11, 2.5)), 'hit'), (.56, dict(py=-2.2, pz=-8.4, lean=29, yaw=24, roll=-4, hd=-12, hy=-12, rh=(3.6, 14.2, -8.4), axe=((-.05, .14, -1), (0, 1, .14)), lh=(-8.5, 11, 2.5))), **stride(E, .27, .395, .58, .74, 'l', 2., -8), tr=lambda t: 18 * bump(.32, h, .56, .66, t))
    add(kw, py=lambda t: jolt(t, h, .3)); out.append(swept(K, 'attack', E, kw, both(P, dangle(K, ['keys', 'manacle'], E, False, 1.5, ((h, 26),)), fx), 'club', (H_(M, 'club') + [0, 9, 0]), h, 4, 17))
    hurts(K, out, .4, both(P, dangle(K, ['keys', 'manacle'], .4, False, 2., ((.06, 22),)), fx), 1., (1, 1.5, 1), (-1, 2, -1)); a = done(K, M, out, {}, 'club'); hits(K, 'attack', ['club'], .4, 1.8); return a
def H_(M, b): return np.array(M.bones[b]['origin'], float)

def arbalist_fx(M): Z.fxflame(M, 'fx_muzzle', (0, 13, 0), 3, 2, 3, .5); Z.fxflame(M, 'fx_load', (0, 11.6, -.9), 1, 2, 3)
def arbalist(M):
    K = kin(M, 'arbalest', ((0, 1, 0), (0, 0, 1)), hang=dict(cloth_front=('front', .6), cloth_back=('back', .5))); K.FOOT = (4, 2.2); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; out = Out(); fx = hide(M); P = both(lambda t, o, v: pads(K, o, .3), hem(K)); B0 = K.AX; g0 = A.W0['arbalest'][0].T @ (L0 - R0); hold_ = dict(wl=one, grip=lambda t: g0)
    S = {n: (H_(M, f'string_{n}'), H_(M, f'limb_{n}')) for n in 'rl'}; N0 = Z.NOCK_ if hasattr(Z, 'NOCK_') else S['r'][0] + A.local('string_r') @ V(0, next(c['z'][1] - c['a'][1] for c in M.cubes if c['name'] == 'str_r'), 0)
    def bow(d, w=lambda t: 1., cr=lambda t: 0.):
        """弦を d(t) だけ引き、腕木をたわませる。w: 矢の大きさ  cr: 巻き上げ器の角度"""
        def f(t, o, v):
            x = num(d(t)); nock = N0 - [0, x, 0]
            for n, s in (('r', 1), ('l', -1)): R = rz(-2.2 * x * s); p0, l0 = S[n]; tip = l0 + R @ (p0 - l0); o[f'limb_{n}'] = (R, None, None); e = nock - tip; ln = np.linalg.norm(e); o[f'string_{n}'] = (Z.basis(e, (0, 0, 1)), tip - p0, V(1, ln / np.linalg.norm(N0 - p0), 1))
            k = max(0., num(w(t))); o['bolt'] = (None, V(0, -x, 0), ONE * k); o['winch'] = (rx(num(cr(t))), None, None)
        return f
    L = 2.6; br = lambda t: sn(t, L)
    out.append(K.clip('idle', L, True, **hold_, bl=lambda t: .5, py=lambda t: -.35 + .22 * br(t), lean=lambda t: 3 - 1.1 * br(t), yaw=lambda t: 3 * sn(t, L, 1, 1), hd=lambda t: -1 + 1.2 * br(t - .2), hy=lambda t: 24 * (bump(.3, .55, 1., 1.25, t) - bump(1.35, 1.6, 2.05, 2.35, t)), rh=lambda t: R0 + [0, .3 * br(t - .1) + .2, 0], axe=lambda t: rx(1.5 * br(t - .3)) @ B0, more=both(P, bow(lambda t: 0.), local(K, door=lambda t: (rx(.8 * br(t - .4)), None, None)), fx)))
    L = 1.; s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('walk', L, True, **hold_, bl=lambda t: .55, py=lambda t: -.7 + .4 * math.cos(4 * math.pi * t / L + .8), px=s(.7, 1, 2.2), lean=s(1.2, 2, .4, 6), yaw=s(4, 1, 1.2), roll=s(3.5, 1, 2.4), hd=s(1.2, 2, 1, -5), hy=s(-3, 1, 1.2), **legs(L, 3, 1.6, toe=13), rh=lambda t: R0 + [.6, s(.4, 2, .4)(t) + .3, .4], axe=lambda t: ry(s(3, 1, 1)(t)) @ rx(s(2, 2, 1)(t) - 7) @ B0, more=both(P, bow(lambda t: 0.), local(K, door=lambda t: (rx(s(1.6, 2, 2)(t)) @ rz(s(1.5, 1, 1)(t)), None, None)), fx)))
    # ---- 腰を落とし (0.00 - 0.25)、巻き上げ器を2回しして弦を引き絞り (0.25 - 0.70)、窓の高さへ構えて狙い (0.70 - 1.00)、撃つ (1.00 秒)。次の矢が火から現れる
    E, h = 1.40, 1.00; wind = lambda t: ease(.24, .44, t) + ease(.48, .68, t); dr = T((0, 0), (.24, 0), (.44, 1.6), (.48, 1.6), (.68, 3.2), (h - .012, 3.3), (h + .012, -1.1), (h + .06, .5), (h + .12, 0), (E, 0)); up = B0
    kw = poses(K, E, (.24, dict(py=-1.4, pz=.8, lean=12, yaw=-10, hd=-8, hy=8, rh=(3.4, 11.4, -4), axe=((-.05, -.3, -1), (0, 1, -.3)))), (.7, dict(py=-1.5, pz=1, lean=13, yaw=-12, hd=-9, hy=10, rh=(3.4, 11.2, -3.8), axe=((-.05, -.28, -1), (0, 1, -.28)))), (.84, dict(py=-1.9, pz=.6, lean=4, yaw=-26, roll=-2, hd=-3, hy=25, hr=-7, rh=(4.3, 15.2, -5.4), axe=((-.44, -.02, -1), (0, 1, 0)))), (h - .012, dict(py=-2, pz=.6, lean=4, yaw=-27, roll=-2, hd=-3, hy=26, hr=-8, rh=(4.3, 15.4, -5.2), axe=((-.46, -.02, -1), (0, 1, 0)))),
        (h + .05, dict(py=-1.7, pz=2.6, lean=-7, yaw=-31, roll=0, hd=4, hy=27, hr=-4, rh=(4.6, 15.2, -3), axe=((-.5, .3, -1), (0, 1, .3)))), (1.16, dict(py=-1.6, pz=1.8, lean=0, yaw=-24, hd=0, hy=18, hr=0, rh=(4, 14, -4.2), axe=((-.36, .06, -1), (0, 1, .06)))), **hold_, sr=T((0, 0), (.06, 0), (.22, 1.4), (1.18, 1.4), (1.34, 0), (E, 0)), sl=T((0, 0), (.06, 0), (.22, -.8), (1.18, -.8), (1.34, 0), (E, 0)), fr=T((0, 0), (.06, 0), (.22, 3), (1.18, 3), (1.34, 0), (E, 0)), fl=T((0, 0), (.06, 0), (.22, -2.4), (1.18, -2.4), (1.34, 0), (E, 0)), lr=lambda t: 1. * (bump(.06, .11, .16, .22, t) + bump(1.18, 1.24, 1.28, 1.34, t)), ll=lambda t: .7 * (bump(.06, .11, .16, .22, t) + bump(1.18, 1.24, 1.28, 1.34, t)))
    add(kw, roll=lambda t: 3 * math.sin(2 * math.pi * wind(t)), rh=lambda t: V(0, 0, -1.5) * keep(E)(t) + V(0, .5, .3) * math.sin(2 * math.pi * wind(t)))
    more = both(P, bow(dr, lambda t: 1. if t <= h else ease(1.2, 1.36, t), lambda t: -360 * wind(t) + 720 * ease(h, h + .1, t)), local(K, door=lambda t: (rx(5 * bump(h, h + .05, h + .08, h + .3, t)), None, None)))
    def flash(t, o, v):
        if h < t < h + .16: u = (t - h) / .16; fxset(M, o, 'fx_muzzle', near_pose(A, o, 'arbalest')[0] @ rz(70 * u), tip_at(K, o, 'arbalest', N0 + [0, 11.5, .5]), 1.7 * (1 - u ** 2))
        if 1.16 < t < 1.38: u = (t - 1.16) / .22; fxset(M, o, 'fx_load', near_pose(A, o, 'arbalest')[0], tip_at(K, o, 'arbalest', N0 + [0, 2 + 7 * u, .8]), 1.3 * math.sin(math.pi * u))
    out.append(K.clip('shoot', E, more=both(more, flash, fx), **kw))
    hurts(K, out, .4, both(P, bow(lambda t: 0.), local(K, door=lambda t: (rx(6 * bump(0, .08, .1, .4, t)), None, None)), fx), 1., (1, 1.2, 1), (0, 0, 0), **hold_); a = done(K, M, out, {}, 'arbalest', tol=(1.2, .08, .02))
    c = out[2]; [print('   矢先の向き', t, np.round(near_pose(A, c(t), 'arbalest')[0] @ V(0, 1, 0), 2), '矢先', np.round(tip_at(K, c(t), 'arbalest', N0 + [0, 14, .8]), 1)) for t in (.98,)]; return a

def chaplain_fx(M): Z.fxkey(M, 'fx_key', (0, 14, 0), 1); Z.fxring(M, 'fx_ring', (0, 9.5, 0), 3.4, 8, 3, 1.5); Z.fxflame(M, 'fx_souls', (0, 9.5, 0), 5, 1.5, 2.5, 1.6)
def chaplain(M):
    K = kin(M, 'staff', ((0, 1, 0), (0, 0, 1)), hang=dict(cloth_front=('front', .5), cloth_back=('back', .5), cloth_right=('side', .5), cloth_left=('side', .5))); K.FOOT = (2.6, 1.7); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; out = Out(); fx = both(hide(M), hem(K)); B0 = K.AX
    def orbit(a, up=lambda t: 0., sz=lambda t: 1.):
        """浮く鎖2本: 互いに逆へ回る"""
        def f(t, o, v):
            for n, d, k in (('chain_a', 1, .7), ('chain_b', -1, 2.1)): o[n] = (ry(d * num(a(t))) @ A.local(n), V(0, num(up(t)) * (1 if d > 0 else .55), 0), V(1, 1, 1) * num(sz(t)))
        return f
    halo = lambda f, s=lambda t: 1.: local(K, halo=lambda t: (rz(num(f(t))), None, V(num(s(t)), num(s(t)), 1)))
    # ---- 待機: 体を囲む鎖がゆっくり1周、頭の輪が鍵のようにかちりと左右へ
    L = 3.; br = lambda t: sn(t, L); click = lambda t: 16 * (bump(.5, .62, 1.3, 1.42, t) - bump(1.9, 2.02, 2.7, 2.82, t))
    out.append(K.clip('idle', L, True, bl=lambda t: .5, py=lambda t: -.25 + .2 * br(t), lean=lambda t: 4 - 1.2 * br(t), hd=lambda t: -4 + 2.5 * br(t - .3), hy=lambda t: 7 * sn(t, L, 1, 1.6), rh=lambda t: R0 + [0, .15 * br(t) + .1, 0], lh=lambda t: L0 + [.3 * br(t), .9 * br(t - .2) + .4, -.4], axe=lambda t: rz(1.2 * br(t - .2)) @ B0, more=both(orbit(lambda t: 360 * t / L, lambda t: .7 * sn(t, L, 1, 1)), halo(click), fire(K, [], L), fx)))
    # ---- 歩き: すり足で滑るように。杖を1周に1回つく
    L = 1.2; s = lambda *a, **k: wave(L, *a, **k); tap = lambda t: bump(.12, .4, .5, .66, t)
    out.append(K.clip('walk', L, True, bl=lambda t: .5, py=s(.18, 2, .8, -.5), lean=s(1, 2, .4, 9), yaw=s(3, 1, 1.2), roll=s(2, 1, 2.4), hd=s(1.2, 2, 1, -8), **legs(L, 2.3, .8, toe=8), rh=lambda t: R0 + [.2, .7 + 1.6 * tap(t), s(1.2, 1, 1.2)(t) - .4], axe=lambda t: rx(s(5, 1, 1.4)(t)) @ B0, lh=lambda t: L0 + [0, s(.3, 2, .9)(t) + .3, s(.7, 1, 4)(t)], more=both(orbit(lambda t: 360 * t / L, lambda t: s(.5, 2, 1)(t)), halo(lambda t: s(9, 1)(t)), fx)))
    # ---- 杖を引き寄せて身を縮め (0.22 - 0.33)、高く掲げる (0.40 秒)。頭上に光の鍵が現れて回り、床に鎖の輪が広がる
    E, h = 1.00, .40
    kw = poses(K, E, (.22, dict(py=-1.5, pz=.5, lean=15, yaw=10, hd=-13, hy=-8, rh=(7.4, 15.6, -4.6), axe=((.05, 1, -.12), (0, .1, 1)), lh=(-2.2, 12.5, -6.4))), (.33, dict(py=-1.8, pz=.6, lean=17, yaw=12, hd=-15, hy=-10, rh=(7.4, 15.9, -4.2), axe=((.05, 1, -.15), (0, .1, 1)), lh=(-2, 12.2, -6.4))), (h, dict(py=.2, pz=-.6, lean=-8, yaw=-4, hd=15, hy=4, rh=(6.8, 20.5, -4.4), axe=((-.12, 1, .02), (0, 0, 1)), lh=(-9.5, 15.5, -4)), 'hit'), (.7, dict(py=.2, pz=-.6, lean=-7, yaw=-4, hd=14, hy=4, rh=(6.8, 20.3, -4.4), axe=((-.12, 1, .02), (0, 0, 1)), lh=(-9.3, 15, -4))), lp=pole(K, 'left', (-1, -.6, .3), E))
    def light(t, o, v):
        if .34 < t < .92: u = (t - .34) / .58; k = ease(.34, h + .02, t) * (1 - ease(.76, .92, t)); tn = 90 * ease(.5, .6, t); fxset(M, o, 'fx_key', ry(180 * ease(.34, .5, t)) @ rz(180 + tn), V(0, 37.5 + 1.5 * math.sin(math.pi * u), 0), 1.05 * k)
        if h < t < .95: u = (t - h) / .55; fxset(M, o, 'fx_ring', ry(60 * u), V(0, .6, 0), V(1, .5, 1) * (1. + 4.8 * (1 - (1 - u) ** 2)) * (1 - ease(.75, 1, u))); fxset(M, o, 'fx_souls', ry(110 * u), V(0, 1 + 17 * u, 0), (3.4 * math.sin(math.pi * min(1, .15 + u)) ** .6 if u < .85 else 3.4 * math.sin(math.pi * .0 + math.pi * .85 + .4) ** 0 * (1 - u) / .15 * .9))
    out.append(K.clip('heal', E, more=both(orbit(lambda t: 360 * ease(.1, .95, t), lambda t: 3.5 * bump(.3, h, .7, .95, t) - 1. * bump(.05, .2, .3, h, t), lambda t: 1 + .22 * bump(.33, h, .7, .95, t) - .12 * bump(.05, .22, .3, h, t)), halo(lambda t: 360 * ease(.28, .75, t), lambda t: 1 + .2 * bump(.3, h, .7, .9, t)), light, fx), **kw))
    hurts(K, out, .4, both(orbit(lambda t: 26 * bump(0, .09, .12, .4, t)), halo(lambda t: -30 * bump(0, .08, .14, .4, t)), fx), .9, (.8, 1.2, .8), (-1, 1.5, -1)); a = done(K, M, out, {}, 'staff'); print('   杖の下端', low(K, 'idle', 'staff', (0, .75, 1.5, 2.2)), low(K, 'walk', 'staff', (0, .2, .45, .8, 1.)), low(K, 'heal', 'staff', (.2, .33, .4))); return a
