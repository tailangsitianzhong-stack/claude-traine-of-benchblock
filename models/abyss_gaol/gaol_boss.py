"""看守の巨王の動き"""
from gaol_move import *
import gaol as Z
from gaol_big import H_
VENT = [('chest', (9, 50, -5)), ('chest', (-9, 50, -5)), ('chest', (15, 52, 2)), ('chest', (-15, 52, 2)), ('right_forearm', (16.5, 33, -4)), ('left_forearm', (-16.5, 33, -4)), ('chest', (6, 40, -10)), ('chest', (-6, 40, -10))]
def king_fx(M):
    Z.keycut(M, (0, 42, 0), 52, 13, 5.5, n=11, span=120); Z.fxflame(M, 'fx_impact', (0, 40, 0), 8, 3, 6, 3.); Z.fxring(M, 'fx_ring', (0, 34, 0), 5.5, 10, 4, 1.5)
    for k in range(len(VENT)): Z.fxflame(M, f'fx_vent_{k + 1}', (3.1 * (k % 4) - 4.5, 41 + .21 * k, 2 - 4.1 * (k // 4)), 2, 3, 6, 1.)
    def crk(cx, thr=1.15, cell=7.5):
        def f(q): c = Z.cracks(q, cell, cx); return Z.glowc(5.2 - 2.2 * c) if c < thr and q.face == 'north' else None
        return Z.cut(f)
    for b, p, boxes in (('chest', 'chest', (((1.5, 40.5, -10.9), (10, 47.5, -10.4)), ((-10, 40.5, -10.9), (-1.5, 47.5, -10.4)), ((-9, 33.5, -9.3), (9, 39.5, -8.8)))), ('head', 'head', (((-5.5, 56, -9.6), (5.5, 64, -9.1)),)), ('right', 'right_pauldron', (((11, 44, -8.5), (22.5, 52, -8)),)), ('left', 'left_pauldron', (((-22.5, 44, -8.5), (-11, 52, -8)),))):
        boxes = [(np.array(a) + [0, 0, 2.6], np.array(z) + [0, 0, 2.6]) for a, z in boxes]                       # 普段は鎧の中。使う時に前へ 2.6 出す
        M.bone(f'fx_crack_{b}', p, fl_c(boxes)); R, O = ((0, 0, -9), (13, 49.5, 0)) if b == 'right' else ((0, 0, 9), (-13, 49.5, 0)) if b == 'left' else ((0, 0, 0), None)
        for k, (a, z) in enumerate(boxes): M.C(f'fx_crack_{b}', f'fx_crack_{b}_{k + 1}', a, z, crk(3 + k + len(b)), R, O)
def fl_c(B): a, z = np.array([b[0] for b in B]).min(0), np.array([b[1] for b in B]).max(0); return [float(round(v, 2)) for v in (a + z) / 2]
def king(M):
    K = kin(M, 'hammer', ((0, 1, 0), (1, 0, 0)), hang=dict(cloth_front=('front', .5), cloth_back=('back', .4), cloth_right=('side', .4), cloth_left=('side', .4))); K.FOOT = (12.5, 5.5); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; out = Out(); fx = hide(M); P = both(lambda t, o, v: pads(K, o, .3), hem(K)); B0 = K.AX; W0 = A.W0['hammer'][0]; HM = H_(M, 'hammer'); HW = A.W0['hammer'][1]; D = ['keys'] + [f'hang_{k + 1}' for k in range(7)]; SW = [f'hang_{k + 1}' for k in range(4)]
    def souls(L, loop, a=1., big=lambda t: 1.):
        """檻の魂: 逃げ場を探してさまよう"""
        def f(t, o, v):
            e = env(t, L, loop) * a; g = num(big(t))
            for k in range(3): p = 2.1 * k; o[f'soul_{k + 1}'] = (ry(14 * e * sn(t, L, 1, p)) @ rz(6 * e * sn(t, L, 2, p)), e * V(1.4 * sn(t, L, 1, p), 1.6 * sn(t, L, 2, p + 1), 1.2 * sn(t, L, 1, p + 1.6)) - (0 if loop else 0), V(1, 1 + .1 * e * sn(t, L, 3, p), 1) * g)
        return f
    jaw = lambda f: lambda t, o, v: o.__setitem__('jaw', (rx(-num(f(t))), None, None)); cg = lambda f: local(K, cage=lambda t: (rx(num(f(t))), None, None))
    # ---- 待機: 戦鎚を立てて深く息をつく。面の奥で部屋を見回し、左手の枷を握り直す
    L = 3.; br = lambda t: sn(t, L)
    out.append(K.clip('idle', L, True, bl=lambda t: .4, py=lambda t: -.6 + .5 * br(t), lean=lambda t: 3 - 1.8 * br(t), roll=lambda t: .8 * sn(t, L, 1, 1), hd=lambda t: -4 + 2.2 * br(t - .3), hy=lambda t: 12 * (bump(.4, .8, 1.2, 1.5, t) - bump(1.6, 2., 2.4, 2.8, t)), rh=lambda t: R0 + [.2 * br(t),   .6 * br(t) + 1.4, 0], axe=lambda t: rz(1. * br(t - .3)) @ B0, lh=lambda t: L0 + V(.8, 2.8, -1.2) * bump(1.5, 1.85, 2.2, 2.6, t) + [-.3 * br(t), .7 * br(t), 0], more=both(P, dangle(K, D, L, True, .5), souls(L, True), jaw(lambda t: 2 + 2 * br(t - .2)), cg(lambda t: .8 * br(t - .5)), fx)))
    # ---- 歩き: 一歩ごとに体が沈み、檻と鎖が遅れて揺れる
    L = 1.4; s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('walk', L, True, bl=lambda t: .5, py=lambda t: -2.2 + 1.3 * math.cos(4 * math.pi * t / L + .8), px=s(2., 1, 2.2), lean=s(1.8, 2, .4, 8), yaw=s(6, 1, 1.2), roll=s(4.5, 1, 2.4), hd=s(1.6, 2, 1, -7), hy=s(-5, 1, 1.2), hr=s(-3, 1, 2.4), **legs(L, 8., 4., toe=10), rh=lambda t: R0 + [2.4, 3.8 + s(1., 2, .4)(t), s(2.4, 1, 1.5)(t) - .5], axe=lambda t: rx(s(3, 1, 1)(t) - 9) @ rz(-5) @ B0, lh=lambda t: L0 + [-.6, 1. + s(1., 2, .9)(t), s(5, 1, 1.5 + math.pi)(t) + 1], more=both(P, dangle(K, D, L, True, 1.5), souls(L, True, .8), jaw(s(1.5, 2, 1, 2)), cg(s(2., 2, -.6)), fx)))
    # ---- 左手で狙いをつけ、右手で背へ大きく振りかぶり、反り返って (0.30 - 0.56)、大きく踏みこみ鍵の歯を真下へ叩き付ける (0.70 秒)
    E, h = 1.30, .70
    kw = poses(K, E, (.3, dict(py=-1, pz=3, lean=-6, yaw=-26, roll=5, hd=2, hy=22, rh=(26, 58, -4), axe=((.1, .85, .5), (-.1, .5, -.85)), lh=(-16, 44, -20))), (.56, dict(py=.4, pz=4.5, lean=-14, yaw=-34, roll=7, hd=5, hy=29, rh=(26, 63, 3), axe=((.05, .2, 1), (-.05, 1, -.2)), lh=(-13, 47, -21))), (h, dict(py=-6.5, pz=3, lean=30, yaw=16, roll=-4, hd=-18, hy=-12, rh=(17.5, 39, -17), axe=((-.3, -.03, -1), (0, -1, .03)), lh=(-26, 40, 6)), 'hit'), (.96, dict(py=-6.2, pz=3, lean=28, yaw=15, roll=-4, hd=-15, hy=-11, rh=(17.5, 39, -16.5), axe=((-.3, -.03, -1), (0, -1, .03)), lh=(-26, 39, 6))), (1.14, dict(py=-2, pz=1.5, lean=9, yaw=-4, hd=-4, rh=(22, 35, -13), axe=((.15, .8, -.6), (.8, -.3, -.2)), lh=(-22, 30, -6))),
        world_=True, **stride(E, .5, .68, 1., 1.22, 'l', 4, -8), rp=pole(K, 'right', (1, 0, .2), E), tr=lambda t: 14 * bump(.6, h, .98, 1.1, t))
    add(kw, py=lambda t: jolt(t, h, .9))
    def boom(at, h_, k=1.):
        def f(t, o, v):
            if h_ - .01 < t < h_ + .36: u = (t - h_ + .01) / .37; fxset(M, o, 'fx_impact', ry(35 * u), at, V(2.2 + 2.4 * u, 3 * math.sin(math.pi * min(1, .3 + .7 * u)), 2.2 + 2.4 * u) * k * (1 - u ** 4))
        return f
    out.append(swept(K, 'attack', E, kw, both(P, dangle(K, D, E, False, 1.2, ((h, 30),)), souls(E, False), jaw(T((0, 0), (.4, 14), (.56, 22), (h, 2), (E, 0))), cg(T((0, 0), (.5, -4), (h, 7), (.85, -2), (E, 0))), boom(V(0, .2, -36), h), fx), 'hammer', HM + V(0, 27, 0), h, 5.5, 52, back=.1, on=.07, off=.2))
    # ---- 戦鎚を立てたまま真上へ高く引き上げ、左手で床を指して (0.40 - 0.95)、柄の輪で床を突く (1.10 秒)
    E, h = 1.80, 1.10; BT = 31. + .4
    kw = poses(K, E, (.4, dict(py=-2.8, pz=.6, lean=11, yaw=-6, hd=-8, hy=5, rh=(23, BT + 1.5, -17), lh=(-19, 28, -12))), (.86, dict(py=.6, pz=1.6, lean=-8, yaw=-14, roll=5, hd=6, hy=11, rh=(20, 55, -14), lh=(-21, 49, -14))), (1.0, dict(py=1., pz=2, lean=-11, yaw=-17, roll=6, hd=8, hy=13, rh=(20, 57.5, -13), lh=(-20, 52, -14))), (h, dict(py=-6, pz=-2.6, lean=20, yaw=9, roll=-4, hd=-12, hy=-6, rh=(19, BT, -23), lh=(-27, 34, 3)), 'hit'), (1.42, dict(py=-5.6, pz=-2.4, lean=18, yaw=8, roll=-4, hd=-7, hy=-6, rh=(19, BT, -23), lh=(-27, 33, 3))), (1.6, dict(py=-2, pz=-.6, lean=6, hd=-3, rh=(22, BT + 2, -15), lh=(-22, 28, -8))), wf=one, axe=lambda t: rz(1.5 * math.exp(-7 * max(0, t - h)) * math.sin(50 * (t - h)) * (t > h)) @ W0, hw=lambda t: 1., lp=pole(K, 'left', (-1, -.4, .2), E), rp=pole(K, 'right', (1, -.4, .2), E), sr=T((0, 0), (.2, 0), (.36, 2.2), (1.56, 2.2), (1.74, 0), (E, 0)), sl=T((0, 0), (.3, 0), (.46, -2.2), (1.44, -2.2), (1.62, 0), (E, 0)), lr=lambda t: 2 * (bump(.2, .27, .31, .36, t) + bump(1.56, 1.64, 1.69, 1.74, t)), ll=lambda t: 2 * (bump(.3, .37, .41, .46, t) + bump(1.44, 1.52, 1.57, 1.62, t)))
    add(kw, py=lambda t: jolt(t, h, 1.)); RP = V(19, .4, -23)
    def ringf(t, o, v):
        if h < t < h + .5: u = (t - h) / .5; fxset(M, o, 'fx_ring', ry(50 * u), RP, V(1, .5, 1) * (.8 + 4.6 * (1 - (1 - u) ** 2.4)) * (1 - ease(.7, 1, u)))
    out.append(K.clip('slam', E, more=both(P, dangle(K, D, E, False, 1.2, ((h, 38),)), souls(E, False, 1.6), jaw(T((0, 0), (.9, 18), (h, 3), (E, 0))), cg(T((0, 0), (1., -3), (h, 6), (1.25, -2), (E, 0))), boom(RP, h, .8), ringf, fx), **kw))
    # ---- 左手で命じると背の4本の鎖が蛇のように立ち上がり (0.25 - 1.05)、一斉に前へ飛ぶ (1.20 秒。飛ぶ鎖はゲーム側)。こぶしを握り、体ごと引き寄せる (1.35 - 1.75)
    E, h = 2.00, 1.20; shk = lambda t: ease(1.32, 1.4, t) * (1 - ease(1.7, 1.8, t))
    kw = poses(K, E, (.35, dict(py=-2.6, pz=1, lean=14, yaw=10, hd=-8, hy=-8, lh=(-14, 27, -15), rh=R0 + [0, 4, 1])), (.8, dict(py=0, pz=2.4, lean=-6, yaw=22, roll=-3, hd=4, hy=-18, lh=(-24, 60, 4), rh=R0 + [1, 1, 2])), (1.08, dict(py=.4, pz=3.4, lean=-11, yaw=32, roll=-4, hd=7, hy=-26, lh=(-23, 64, 8), rh=R0 + [1, 1, 2.5])), (h, dict(py=-4, pz=-5, lean=20, yaw=-24, roll=3, hd=-8, hy=20, lh=(-7, 49, -23), rh=R0 + [2, 3, 8]), 'hit'), (1.32, dict(py=-3.8, pz=-5, lean=20, yaw=-23, roll=3, hd=-8, hy=19, lh=(-7, 48, -23), rh=R0 + [2, 3, 8])), (1.56, dict(py=-3, pz=3.4, lean=-6, yaw=26, roll=-3, hd=2, hy=-22, lh=(-21, 37, -4), rh=R0 + [0, 2, 0])), (1.72, dict(py=-3, pz=3.8, lean=-7, yaw=28, roll=-3, hd=3, hy=-24, lh=(-21.5, 36, -2), rh=R0 + [0, 2, 0])), **stride(E, 1.04, 1.18, 1.36, 1.56, 'r', 3, -9), lp=pole(K, 'left', (-1, -.2, .3), E))
    add(kw, yaw=lambda t: 1.2 * shk(t) * math.sin(40 * t), lh=lambda t: V(.3, .3, .5) * shk(t) * math.sin(46 * t))
    def snakes(t, o, v):
        for i, b in enumerate(SW):
            sd = 1 if i % 2 == 0 else -1; t0 = .22 + .07 * i; w = ease(t0, t0 + .45, t)
            if w <= 0 or t > 1.98: continue
            if t < h - .02: back_ = ease(1.0, 1.12, t); d = V(sd * (.62 + .5 * (i < 2)) + .16 * math.sin(9 * t + 2 * i), 1, .35 + .55 * back_ + .14 * math.sin(8 * t + i)); d = unit(d); a0 = V(sd * .15, -1, .25); th_ = w; c = unit(a0) * math.cos(th_ * math.pi / 2) + V(sd * .35, .1, 1) * math.sin(math.pi * th_) * .9 + d * math.sin(th_ * math.pi / 2); d = unit(c); z = 1. + .6 * w
            elif t < h + .035: d = unit(V(sd * .5, 1.1, -.9)); z = 2.
            else: d = V(0, -1, 0); z = ease(1.62 + .04 * i, 1.86, t)
            R = near_pose(A, o, A.B[b]['parent'])[0]; o[b] = (R.T @ turn(V(0, -1, 0), d) @ rx(10 * bump(1.66, 1.8, 1.85, 1.98, t) * math.sin(20 * t)) @ A.W0[b][0], None, ONE * z)
    out.append(K.clip('chain', E, more=both(P, dangle(K, D, E, False, 1., ((h, 14), (1.5, 18))), snakes, souls(E, False, 1.4), jaw(T((0, 0), (.8, 10), (1.08, 16), (h, 24), (1.4, 6), (E, 0))), cg(T((0, 0), (.9, 4), (1.1, 6), (h, -7), (1.45, 5), (E, 0))), fx), **kw))
    # ---- 巨大化: 胸を押さえて身を屈め (0.00 - 0.80)、震えながらひび割れから青い火が噴き (0.80 - 1.90)、体が節ごとに膨れ上がって立ち上がり、吼えて止まる (2.70 - 3.00)
    E = 3.; tr_ = lambda t: (.25 + .75 * ease(.4, 1.8, t)) * ease(.15, .5, t) * (1 - ease(2.72, 2.85, t)); beat = lambda t: sum(bump(a, a + .05, a + .1, a + .3, t) for a in (.85, 1.25, 1.6, 1.9, 2.15)); big = lambda t: ease(1.85, 2.72, t); S_ = lambda t: 1 + .3 * big(t) + .035 * beat(t) * (1 - big(t))
    kw = poses(K, E, (.35, dict(py=-3, pz=1.5, lean=20, yaw=8, hd=-6, hy=-4, rh=(21, 35.5, -9), lh=(-8, 38, -17), axe=((.12, 1, -.35), (1, -.12, 0)))), (.8, dict(py=-8.5, pz=2, lean=36, yaw=-4, roll=3, hd=-16, hy=0, rh=(20, 36, -13), lh=(-5, 40, -18.5), axe=((.45, .9, -.7), (.8, -.4, 0)))), (1.75, dict(py=-9.5, pz=2.2, lean=40, yaw=2, roll=-2, hd=-20, hy=4, rh=(20, 37, -13), lh=(-5, 40.5, -18.5), axe=((.45, .85, -.75), (.8, -.4, 0)))), (2.1, dict(py=-7, pz=1.4, lean=24, yaw=0, roll=0, hd=-8, hy=0, rh=(27, 46, -9), lh=(-20, 40, -10), axe=((.15, 1, -.45), (1, -.15, 0)))), (2.72, dict(py=-1.5, pz=0, lean=-13, yaw=0, hd=19, rh=(31, 47, -5), lh=(-31, 47, -5), axe=((.5, 1, .1), (1, -.5, 0)))), (E, dict(py=-1.5, pz=0, lean=-12, yaw=0, hd=18, rh=(31, 47, -5), lh=(-31, 47, -5), axe=((.5, 1, .1), (1, -.5, 0)))), stay=True, sr=T((0, 0), (.5, 0), (.75, 3), (E, 3)), sl=T((0, 0), (.75, 0), (1., -3), (E, -3)), lr=lambda t: 2 * bump(.5, .6, .66, .75, t), ll=lambda t: 2 * bump(.75, .85, .91, 1., t), lp=T((0, K.arm['left']['pole']), (.5, unit(V(-1, .3, -.2))), (1.75, unit(V(-1, .3, -.2))), (2.5, unit(V(-.5, -1, .3))), (E, unit(V(-.5, -1, .3)))), rp=T((0, K.arm['right']['pole']), (1.75, unit(V(1, -.3, .3))), (2.5, unit(V(.5, -1, .3))), (E, unit(V(.5, -1, .3)))))
    add(kw, px=lambda t: .45 * tr_(t) * math.sin(61 * t), yaw=lambda t: 1.8 * tr_(t) * math.sin(47 * t), roll=lambda t: 1.2 * tr_(t) * math.sin(53 * t + 1), hr=lambda t: 3 * tr_(t) * math.sin(57 * t), lean=lambda t: -4 * beat(t) * (1 - big(t)))
    CH = np.array(M.bones['chest']['origin'], float); chs = lambda t: 1 + .1 * big(t) + .05 * beat(t); lims = dict(right_arm=(1.75, .12), left_arm=(1.95, .12), right_forearm=(2.1, .2), left_forearm=(2.3, .2), head=(2.35, .06), right_shin=(1.95, .1), left_shin=(2.15, .1))
    def swell(t, o, v):
        o['root'] = (I3, V(0, 0, 0), ONE * S_(t)); o['chest'] = (o['chest'][0], o['chest'][1], ONE * chs(t))
        for b, (t0, a) in lims.items(): u = ease(t0, t0 + .22, t); g = 1 + a * (u + .8 * math.sin(math.pi * u) * (1 - u)); o[b] = (o[b][0], o[b][1], ONE * g)
        for b in SW: o[b] = (o[b][0], o[b][1], ONE * (1 - .2 * big(t)))
        for k in ('chest', 'head', 'right', 'left'): t1 = dict(chest=.55, right=.75, left=.9, head=1.1)[k]; w = ease(t1, t1 + .08, t); o[f'fx_crack_{k}'] = (I3, V(0, 0, -2.6), V(1, 1, 1) * w)
        for i, (b, p) in enumerate(VENT):
            t0 = .8 + .12 * i; w = ease(t0, t0 + .15, t)
            if w <= 0: continue
            q = CH + (V(*p) - CH) * chs(t) if b == 'chest' else V(*p); at = tip_at(K, o, b, q); f_ = 1 + .16 * math.sin(26 * t + 1.9 * i) * (1 - ease(2.85, 3., t)) + .5 * bump(t0, t0 + .06, t0 + .1, t0 + .4, t); fxset(M, o, f'fx_vent_{i + 1}', ry(60 * i + 40 * t), at, V(.9, 1.15 * f_, .9) * w * (1.7 + .8 * ease(1.6, 2.7, t)))
        if 2.45 < t: w = ease(2.45, 2.72, t); fxset(M, o, 'fx_ring', ry(60 * t), V(0, .4, 0), V(1, .5, 1) * (1 + 4.2 * w)); fxset(M, o, 'fx_impact', ry(20 * t), V(0, .1, 0), V(5 * w, 2.4 * w * (1 + .08 * math.sin(24 * t) * (1 - ease(2.85, 3., t))), 5 * w))
    out.append(K.clip('transform', E, more=both(P, dangle(K, D, E, False, 1., tuple((a, 10) for a in (.85, 1.25, 1.6, 1.9, 2.15))), souls(E, False, 2.2, T((0, 1), (.8, 1.1), (1.8, 1.5), (2.7, 1.9), (E, 1.9))), jaw(T((0, 0), (.8, 6), (1.7, 9), (2.2, 8), (2.72, 34), (E, 33))), cg(lambda t: 2.5 * tr_(t) * math.sin(43 * t)), swell, fx), **kw))
    hurts(K, out, .5, both(P, dangle(K, D, .5, False, 1., ((.05, 22),)), souls(.5, False), jaw(T((0, 0), (.08, 16), (.5, 0))), cg(T((0, 0), (.1, 5), (.25, -2), (.5, 0))), fx), 1.4, (.6, 2, 1.5), (-1, 2.5, -1.5)); a = done(K, M, out, {}, 'hammer', tol=(1.2, .08, .02)); hits(K, 'attack', ['hammer'], .7, 3.5); print('   鎚の底', low(K, 'attack', 'hammer', (.6, .7, .9, 1.14)), '柄の端', low(K, 'slam', 'hammer', (.3, .45, 1., 1.1, 1.3, 1.6)), low(K, 'idle', 'hammer', (0, 1)), low(K, 'walk', 'hammer', (0, .4, .8, 1.2)), low(K, 'transform', 'hammer', (.4, .8, 1.5, 2., 3.))); return a
