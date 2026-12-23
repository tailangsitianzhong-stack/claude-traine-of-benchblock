"""守護者とボスのアニメーション。これまでの型 (突き・急降下・なぎ払い・叩きつけ・武器を掲げる召喚) は使わない。左手が武器の手 (rh)、右手が lh。"""
from kessho_move import *

def seraph(M):
    K = kin(M, 'scythe', ((0, 1, 0), (-1, 0, 0)), main='left', tips=dict(right=(9.5, 28.5, 0)), hang=dict(cloth_front=('front', .4), cloth_back=('back', .4), cloth_right=('side', .4), cloth_left=('side', .4), veil_tail_right=('free', .5), veil_tail_left=('free', .5))); A = K.A; W0, C0 = K.arm['left']['hand'], K.arm['right']['hand']; S0 = K.AX; aim = lambda d, e: A.aim('scythe', d, e); out = Out(); SP = ('spark_a', 'spark_b')
    WB = [(n, s, w) for n, s in (('right', 1), ('left', -1)) for w in 'abc']
    def wings(fold, up, tip=lambda t: 0, spread=lambda t: 0):
        """fold: 前へ巻く角度 (- は後ろへ開く)  up: 上げ下げ (i: 上・中・下の対)  tip: 羽先だけさらに"""
        def f(t, o, v):
            for n, s, w in WB:
                i = 'abc'.index(w); b = f'wing_{n}_{w}'; o[b] = (ry(s * num(fold(t, i))) @ A.local(b) @ rz(s * num(up(t, i))), None, None)
            for n, s in (('right', 1), ('left', -1)): b = f'wing_{n}_tip'; o[b] = (ry(s * num(tip(t))) @ A.local(b) @ rz(s * num(spread(t))), None, None)
        return f
    def rest(core=lambda t: 1, spin=lambda t: 0): return lambda t, o, v: (o.__setitem__('core', (I3, None, ONE * num(core(t)))), o.__setitem__('shards', (ry(spin(t)), None, None)), pads(K, o))
    fing = lambda g: lambda t, o, v: [o.__setitem__(f'finger_{k}', tipped(M, f'finger_{k}', rx((-1 if k == 4 else 1) * 0) @ rz((1 if k == 4 else -1) * 32 * num(g(t))))) for k in range(1, 5)]
    # ---- 待機: 3対の翼が上から順にゆっくり波打つ
    L = 3.4; w = lambda *a, **k: wave(L, *a, **k); fl = lambda t, i: math.sin(2 * math.pi * t / L - .9 * i)
    out.append(K.clip('idle', L, True, py=lambda t: 1.4 + 1.6 * math.sin(2 * math.pi * t / L - 1.1), lean=w(1.5, ph=.4), roll=w(1.2, ph=1), hd=w(2, ph=-.4), hy=w(6, ph=.7), rh=lambda t: W0 + [0, w(.7, ph=.5)(t), w(.6, ph=1)(t)], axe=lambda t: rz(w(2.5, ph=.8)(t)) @ rx(w(1.5)(t)) @ S0, lh=lambda t: C0 + [w(.8, ph=1)(t), w(.8, ph=.2)(t), w(.8, ph=2)(t)],
        more=both(wings(lambda t, i: -4 + 7 * fl(t, i), lambda t, i: 8 * fl(t - .15, i), lambda t: 8 * fl(t - .4, 0), lambda t: 5 * fl(t - .5, 0)), rest(w(.06, 2, c=1.02), lambda t: 0), fing(w(.3, 2, 1)), sparks(SP, L, True, 3), tail(L, True, 13))))
    # ---- 移動: 6枚の翼を畳んで矢のように滑空し、1度だけ強く打つ
    L = 1.6; s = lambda *a, **k: wave(L, *a, **k); beat = lambda t: bump(.1, .32, .4, .85, (t / L) % 1)
    out.append(K.clip('move', L, True, wind=lambda t: 20, bl=lambda t: .7, py=lambda t: 1 + 3.5 * math.sin(2 * math.pi * t / L - 1.9), lean=lambda t: 40 - 9 * beat(t), roll=s(6, 1, .5), yaw=s(4, 1, 1), hd=lambda t: -34 + 7 * beat(t), rh=lambda t: np.array([-17.5, 40 + 1 * math.sin(2 * math.pi * t / L), 8]), axe=lambda t: rx(s(4, 1, 1)(t)) @ aim((-.25, .32, .92), (-.75, .6, -.3)), lh=lambda t: np.array([14.5, 33 + s(1, 1, 1)(t), 7]),
        more=both(wings(lambda t, i: -46 + 14 * i + (74 - 16 * i) * beat(t - .05 * i), lambda t, i: -10 + 34 * beat(t + .2 - .05 * i) - 26 * beat(t - .12 - .05 * i), lambda t: -14 + 30 * beat(t - .1), lambda t: -10 * beat(t - .1)), rest(lambda t: 1 + .1 * beat(t), lambda t: 0), fing(lambda t: .5), sparks(SP, L, True, 2), tail(L, True, 10, 1, 30))))
    # ---- 帰る大鎌: 横に回る大鎌を投げ、弧を描いて前方を往復させ、同じ手で受け止める (行き 0.72、帰り 1.12 秒)
    E = 2.0; R1, C1 = .5, 1.42; flat = aim((-.2, .05, -.98), (-.98, 0, .2)); catch = aim((-.22, .1, -.97), (-.97, 0, .22)); th = T((0, 0), (R1, 0), (R1 + .16, -200, 'lin'), (C1 - .12, -1290, 'lin'), (C1, -1440), (E, -1440)); path = P3((0, (0, 0, 0)), (R1, (0, 0, 0)), (.72, (16, 0, -46), 'lin'), (.92, (26, 0, -72)), (1.12, (8, 0, -52)), (C1, (0, 0, 0), 'hit'), (E, (0, 0, 0)))
    def boomerang(t, o, v):
        if R1 <= t <= C1: put(A, o, 'scythe', ry(num(th(t))) @ K.dbg['X'], K.dbg['hand'] + path(t))
    out.append(K.clip('reap', E, py=T((0, 0), (.36, -1.5), (.6, 3), (1.2, 3), (C1 + .05, 1), (E, 0)), pz=T((0, 0), (.36, 2.5), (.56, -4), (1.2, -2), (C1 + .05, 1.5), (E, 0)), yaw=T((0, 0), (.36, 46), (.43, 48), (.56, -40), (.8, -34), (1.25, -4), (C1, 10), (C1 + .16, 32), (E, 0)), lean=T((0, 0), (.36, -6), (.56, 22), (.85, 8), (C1, 4), (C1 + .14, -10), (E, 0)), roll=T((0, 0), (.36, 6), (.56, -10), (.9, -4), (E, 0)), hy=T((0, 0), (.36, -38), (.56, 34), (.92, 22), (C1, -8), (E, 0)), hd=T((0, 0), (.56, -14), (E, 0)),
        rh=P3((0, W0), (.36, (-24.6, 48, 7)), (.43, (-24.6, 49, 8)), (R1, (-24.5, 45, -10), 'lin'), (.58, (-9, 45, -17.5)), (.9, (-14, 47, -16)), (C1 - .06, (-24, 44, -9)), (C1 + .14, (-24, 45, 5)), (E, W0)), axe=QT((0, S0), (.34, aim((-.8, .55, .25), (.2, -.1, .97))), (.43, aim((-.5, .35, -.8), (-.8, -.2, .5))), (R1, flat), (.7, flat), (C1 - .2, catch), (C1, catch), (C1 + .16, aim((-.8, .35, .5), (-.5, 0, -.85))), (E, S0)),
        lh=P3((0, C0), (.36, (6, 44, -15)), (.56, (22, 44, 8)), (.9, (13, 49, -16)), (1.2, (11, 50, -16)), (C1 + .1, (20, 40, -4)), (E, C0)), more=both(wings(lambda t, i: num(T((0, 0), (.36, -34), (.56, 42), (.9, 4), (C1, -8), (C1 + .16, -30), (E, 0))(t - .03 * i * keep(2.0)(t))), lambda t, i: num(T((0, 0), (.36, 16), (.58, -14), (1.0, 8), (C1 + .1, 14), (E, 0))(t))), rest(lambda t: 1 + .4 * bump(.2, .45, 1.2, 1.6, t)), fing(T((0, 0), (.36, .8), (.56, -.9), (1.2, -.6), (C1, .6), (E, 0))), sparks(SP, E, False, 4, lambda t: 1 + .8 * bump(.2, .4, C1, 1.7, t)), tail(E, False, 16), boomerang)))
    # ---- 翼の繭: 6枚の翼で体を包んで縮み、はじけるように開いて羽の刃を全方向へ散らす (1.06 秒)
    E = 2.2; H = 1.06; shiver = lambda t: bump(.62, .8, H - .04, H, t) * math.sin(2 * math.pi * 14 * t); fold = [T((0, 0), (.62 + .06 * i, 106 - 8 * i), (H - .08, 112 - 8 * i), (H + .07, -14 + 4 * i, 'hit'), (1.6, -8 + 2 * i), (E, 0)) for i in range(3)]; lft = [T((0, 0), (.6, -8 + 12 * i), (H - .06, -12 + 14 * i), (H + .08, 26 - 16 * i, 'hit'), (1.6, 18 - 12 * i), (E, 0)) for i in range(3)]
    def bloom(t, o, v):
        for b, d, k in (('fx_bloom_a', 0, 1.0), ('fx_bloom_b', .05, 1.05)):
            u = t - H - d; g = ease(0, .3, u) ** .6 if u > 0 else 0; z = 1 - ease(.34, .55, u); o[b] = fly(M, b, (0, 45 + 3 * g, 0), 8 * k * (.25 + .75 * g) if 0 < u < .55 else 0, ry(50 * g * (1 if d else -1))); s = o[b][2].copy(); s[1] *= z; o[b] = (o[b][0], o[b][1], s * (1 if z > .02 else 0))
    out.append(K.clip('bloom', E, py=T((0, 0), (.6, -4), (H - .05, -5), (H + .14, 9), (1.6, 7), (E, 0)), lean=T((0, 0), (.6, 16), (H - .04, 20), (H + .08, -14), (1.6, -9), (E, 0)), hd=T((0, 0), (.6, 26), (H - .04, 32), (H + .08, -22), (1.6, -12), (E, 0)), yaw=lambda t: 1.4 * shiver(t), roll=lambda t: 1. * shiver(t + .01),
        rh=P3((0, W0), (.5, (-9, 41, -13.5)), (H - .04, (-6.5, 43, -13.5)), (H + .1, (-26, 50, -4)), (1.6, (-26, 48, -4)), (E, W0)), axe=QT((0, S0), (.5, aim((.12, .99, 0), (-.9, 0, -.4))), (H - .04, aim((.16, .98, 0), (-.9, 0, -.4))), (H + .1, aim((-.55, .83, 0), (-.83, -.55, 0))), (1.6, aim((-.45, .89, 0), (-.89, -.45, 0))), (E, S0)), lh=P3((0, C0), (.5, (6, 40, -12)), (H - .04, (3, 41, -11.5)), (H + .1, (26.4, 50, -3)), (1.6, (26, 47, -3)), (E, C0)),
        more=both(wings(lambda t, i: num(fold[i](t)) + 2.5 * shiver(t + .01 * i), lambda t, i: lft[i](t), T((0, 0), (.6, 34), (H - .06, 40), (H + .1, -14), (1.6, -8), (E, 0)), T((0, 0), (.6, -10), (H + .1, 10), (E, 0))), rest(lambda t: 1 + .3 * ease(.3, H, t) * (1 - ease(H, 1.2, t)) + 0.6 * bump(H - .06, H, H + .12, 1.7, t)), fing(T((0, 0), (.5, 1), (H - .04, 1), (H + .08, -1), (1.6, -.7), (E, 0))), sparks(SP, E, False, 4), tail(E, False, 16), bloom)))
    # ---- 被弾: 片側の翼だけが乱れて体が回る
    E = .45; out.append(K.clip('hurt', E, pz=T((0, 0), (.1, 3), (E, 0)), py=T((0, 0), (.1, -.8), (E, 0)), yaw=T((0, 0), (.1, 26), (E, 0)), roll=T((0, 0), (.1, -10), (.26, 3), (E, 0)), lean=T((0, 0), (.09, -9), (E, 0)), hd=T((0, 0), (.08, 14), (.24, -6), (E, 0)), rh=P3((0, W0), (.1, (-22, 39, -4)), (E, W0)), lh=P3((0, C0), (.1, (9, 42, -14)), (E, C0)), axe=QT((0, S0), (.1, rz(16) @ S0), (E, S0)), more=both(wings(lambda t, i: num(T((0, 0), (.1, 30 - 6 * i), (.25, -8), (.45, 0))(t)), lambda t, i: num(T((0, 0), (.1, -20 + 6 * i), (.27, 5), (.45, 0))(t))), rest(lambda t: 1 - .3 * bump(0, .06, .14, .4, t)), fing(T((0, 0), (.1, .7), (E, 0))), tail(E, False, 14))))
    print('腕の足りない分', round(float(K.short), 2), getattr(K, 'at', '')); return make(M, out, tol=(1.8, .15, .03), fine=(.6, .7))

def boss(M):
    K = kin(M, 'axe', ((0, -1, 0), (1, 0, 0)), main='left', tips=dict(right=(19, 17, -1)), hang=dict(cloth_front=('front', .4), cloth_back=('back', .4), cloth_right=('side', .3), cloth_left=('side', .3))); K.FOOT = (13, 7); A = K.A; W0, C0 = K.arm['left']['hand'], K.arm['right']['hand']; X0 = K.AX; aim = lambda d, e: A.aim('axe', d, e); out = Out(); SP = ('spark_a', 'spark_b'); TL = [f'talon_{k}' for k in range(1, 5)]
    def claw(grip, palm=lambda t: 0):
        def f(t, o, v):
            o['claw'] = (rx(num(palm(t))), None, None); g = num(grip(t))
            for k, b in enumerate(TL): s = -1 if k == 3 else 1; o[b] = tipped(M, b, rz(s * -14 * g)); o[b + 'b'] = tipped(M, b + 'b', rz(s * -26 * g))
        return f
    def body(jaw=lambda t: 0, core=lambda t: 1, crag=lambda t: 1, chain=lambda t: 1): return lambda t, o, v: (o.__setitem__('jaw', tipped(M, 'jaw', rx(-num(jaw(t))))), o.__setitem__('core', (I3, None, ONE * num(core(t)))), o.__setitem__('crag', (I3, None, ONE * max(.01, num(crag(t))))), o.__setitem__('axe_chain', (I3, None, ONE * max(.01, num(chain(t))))), pads(K, o, .4))
    # ---- 待機: 斧の刃を床に寝かせ、背中の山が息に合わせてきしむ
    L = 3.6; w = lambda *a, **k: wave(L, *a, **k); br = lambda t: math.sin(2 * math.pi * t / L - .7 * math.sin(2 * math.pi * t / L))
    out.append(K.clip('idle', L, True, bl=lambda t: .3, py=lambda t: -.9 + .8 * br(t), lean=lambda t: 3 - 3 * br(t), roll=w(.8, ph=.6), hd=lambda t: -2 + 3 * br(t - .2), hy=w(5, ph=1), rh=lambda t: W0 + [0, 5 + .5 * br(t), 0], axe=lambda t: rz(1 * br(t)) @ X0, lh=lambda t: C0 + [1.2 * br(t), 1.4 * br(t), -1], more=both(body(lambda t: 5 + 6 * br(t - .1), lambda t: 1.03 + .05 * br(t), lambda t: 1.015 + .02 * br(t - .15)), claw(lambda t: .45 * math.sin(2 * math.pi * t / L + 1)), sparks(SP, L, True, 2))))
    # ---- 移動: 斧を後ろへ引きずり、かぎ爪の手を床につきながら進む
    L = 1.7; s = lambda *a, **k: wave(L, *a, **k); st = .6; dr = aim((.3, -.2, .93), (.35, .92, .1)); ph = lambda t, p: (t / L + p) % 1
    def reach(t):
        u = ph(t, .5); z = -23 + swing(.5, 8, L, st)(t); return np.array([27, 19.5 + lift(.5, 9, L, st)(t), z])
    out.append(K.clip('walk', L, True, bl=lambda t: .45, py=lambda t: -4 + 1.1 * math.sin(4 * math.pi * t / L + 1), px=s(-1.6, 1, .3), lean=s(2, 2, .4, 24), yaw=s(7, 1, 1.4, -5), roll=s(4, 1, 2.9), hd=s(2, 2, 1.2, -20), hy=s(-5, 1, 1.4, 5), fr=swing(.02, 8.5, L, st), fl=swing(.52, 8.5, L, st), lr=lift(.02, 4, L, st), ll=lift(.52, 4, L, st), tr=lambda t: 16 * bump(.46, .6, .64, .8, ph(t, .02)) - 10 * bump(.86, .97, .985, 1, ph(t, .02)), tl=lambda t: 16 * bump(.46, .6, .64, .8, ph(t, .52)) - 10 * bump(.86, .97, .985, 1, ph(t, .52)),
        hw=lambda t: 0, wf=lambda t: 1, rh=lambda t: np.array([-27.5, 35 + s(.8, 2, 0)(t), 11 + s(1.5, 1, 1)(t)]), axe=lambda t: rx(s(1.5, 2, 1)(t)) @ dr, lh=lambda t: np.array([28, 37 + s(4, 1, 2.6)(t), -20 + s(7, 1, 1.2)(t)]), more=both(body(s(4, 2, 0, 8), s(.05, 2, 0, 1.04)), claw(s(.4, 1, 2)), sparks(SP, L, True, 2))))
    # ---- 地裂きの振り上げ: 右のかぎ爪を床に突き立て (0.46 秒)、それを支えに斧を床すれすれから天へ振り抜く (0.98 秒)。結晶が前へ走る
    E = 2.2; G, H = .46, .98; rift = [(-6, 0, -30), (-9, 0, -52), (-12, 0, -76)]
    def fx(t, o, v):
        for k, p in enumerate(rift): o[f'fx_rift_{k + 1}'] = rise(M, f'fx_rift_{k + 1}', 6, p, H - .04 + .1 * k, 1.5 + .08 * k, t, .25)
    out.append(K.clip('rend', E, bl=lambda t: .45, py=T((0, 0), (.26, 1), (G, -7, 'hit'), (.8, -7), (H, 1.5), (1.25, 2), (1.7, -1.5), (E, 0)), pz=T((0, 0), (.26, 3), (G, -5), (.8, -5), (H, -8), (1.25, -7), (E, 0)), lean=T((0, 0), (.26, -14), (G, 36, 'hit'), (.8, 38), (H, 2), (1.2, -16), (1.7, 6), (E, 0)), yaw=T((0, 0), (.26, -16), (G, 20), (.8, 30), (H, -14), (1.15, -34), (1.6, -20), (E, 0)), roll=T((0, 0), (.26, 6), (G, -8), (.8, -10), (H, 6), (1.2, 12), (E, 0)), hd=T((0, 0), (.26, 8), (G, -28), (.8, -30), (1.15, 8), (E, 0)), hy=T((0, 0), (G, -14), (.8, -22), (1.1, 14), (E, 0)),
        fr=T((0, 0), (.14, 0), (G - .04, -11), (1.6, -11), (1.95, 0), (E, 0)), lr=lambda t: 5 * bump(.12, .26, .3, G - .03, t) + 3 * bump(1.6, 1.76, 1.8, 1.96, t), fl=T((0, 0), (.6, 0), (.84, 5), (1.65, 5), (2.05, 0), (E, 0)), tl=lambda t: 26 * bump(.7, H, 1.3, 1.65, t), ll=lambda t: 1.5 * bump(1.72, 1.86, 1.9, 2.05, t), sl=T((0, 0), (.84, -3), (1.65, -3), (2.05, 0), (E, 0)),
        lh=P3((0, C0), (.26, (31, 62, -18)), (G, (18, 39, -33), 'hit'), (.8, (17, 38, -32)), (H, (24, 34, -20)), (1.25, (33, 34, 8)), (E, C0)), hw=lambda t: 0, lp=pole(K, 'right', (1, .4, .3), E),
        rh=P3((0, W0), (.13, (-27, 42, -18)), (.28, (-31, 42, 2)), (G, (-29, 38, 12)), (.76, (-31, 38, 9)), (.87, (-35, 41, -8)), (H, (-17, 52, -28)), (1.12, (-24, 79, -19)), (1.3, (-27, 80, -15)), (1.5, (-37, 63, -17)), (1.75, (-33, 44, -14)), (E, W0)), rp=pole(K, 'left', (-1, 0, .3), E), wf=T((0, 0), (.26, 1), (1.5, 1), (E, 0)),
        axe=QT((0, X0), (.1, aim((.35, 0, -.94), (0, -1, 0))), (.2, aim((-.85, .05, -.5), (-.1, -.95, .2))), (.34, aim((-.45, -.1, .9), (-.85, -.4, -.4))), (G, aim((-.2, -.2, .96), (-.95, -.05, -.2))), (.76, aim((-.5, -.3, .81), (-.85, .1, -.5))), (.87, aim((-.9, -.36, -.2), (.1, .3, -.95))), (.93, aim((-.45, -.2, -.87), (.6, .6, -.5))), (H, aim((-.1, .25, -.96), (.3, .92, .25))), (1.12, aim((.35, .92, .15), (-.2, 0, 1))), (1.3, aim((.4, .8, .45), (-.2, -.4, .9))), (1.5, aim((-.35, .2, -.9), (-.2, -.9, -.1))), (1.75, aim((.3, -.1, -.95), (-.1, -1, .1))), (E, X0)),
        more=both(body(T((0, 0), (.3, 14), (G, 2), (.8, 0), (H, 24), (1.3, 22), (E, 0)), lambda t: 1 + .25 * bump(.6, H, 1.3, 1.8, t)), claw(T((0, 0), (.26, -.9), (G, .5), (.8, .6), (1.2, -.6), (E, 0)), T((0, 0), (.26, -20), (G, 26), (.8, 26), (1.2, 0), (E, 0))), sparks(SP, E, False, 2, lambda t: 1 + .8 * bump(.6, .9, 1.2, 1.6, t)), fx)))
    # ---- 鎖の大投げ: 斧を振り回して投げ (0.80 秒)、鎖の先で床に食い込ませ (1.04 秒)、鎖を引いて引き戻す (1.46 秒)
    E = 2.7; R1, H, Y, C1 = .8, 1.04, 1.46, 1.78; far = np.array([-4, 37, -92.]); PO = 13; stuck = aim((.02, -.55, -.835), (0, -.835, .55)); thrown = aim((-.1, .1, -1), (0, -1, -.1))
    spin = T((0, 0), (.3, 0), (R1, 0), (E, 0))
    def hurl(t, o, v):
        hnd = K.dbg['hand'].copy(); u = 0
        if R1 <= t <= C1:
            Xh = K.dbg['X']
            if t < H: u = (t - R1) / (H - R1); P = hnd * (1 - u) + far * u + np.array([0, 44 * u * (1 - u), 0]); X = rx(num(T((R1, 0), (H, -360))(t))) @ frac_to(thrown, stuck, u)
            elif t < Y: P = far; X = stuck
            else: u = ease(Y, C1, t); u = (t - Y) / (C1 - Y); P = far * (1 - u) + hnd * u + np.array([0, 34 * u * (1 - u), 0]); X = frac_to(stuck, Xh, u)
            put(A, o, 'axe', X, P); d = P + X @ np.array([0, PO, 0]) - hnd; D = float(np.linalg.norm(d)); q = unit(d); g = ease(4, 20, D); o['fx_chain'] = (turn(np.array([0, 1., 0]), q), hnd - M.bones['fx_chain']['origin'], np.array([2.3 * g, D / 15.2 * g, 2.3 * g]))
        else:
            o['fx_chain'] = (I3, np.zeros(3), np.zeros(3))
        o['fx_quake'] = rise(M, 'fx_quake', 6, (far[0], 0, far[2] - 14), H - .02, 1.5, t, .3)
    out.append(K.clip('hurl', E, bl=lambda t: .45, py=T((0, 0), (.3, -3), (.62, -2), (.86, -4), (1.2, -6), (Y, -7), (1.6, -3), (C1 + .08, -3), (2.3, -1), (E, 0)), pz=T((0, 0), (.3, 3), (.62, 4), (.86, -7), (1.2, -3), (Y, 0), (1.62, 7), (C1 + .08, 8), (E, 0)), lean=T((0, 0), (.3, 8), (.62, -10), (.86, 30), (1.16, 16), (Y - .04, 24), (1.62, -20), (C1 + .06, -14), (2.2, 6), (E, 0)), yaw=T((0, 0), (.3, 42), (.6, 52), (.86, -36), (1.16, -22), (Y - .04, -34), (1.62, 30), (C1 + .1, 40), (E, 0)), roll=T((0, 0), (.6, 8), (.86, -10), (Y, -6), (1.62, 6), (E, 0)), hd=T((0, 0), (.6, 6), (.86, -22), (Y, -16), (1.62, 6), (E, 0)), hy=T((0, 0), (.3, -30), (.6, -40), (.86, 28), (Y, 26), (1.62, -20), (C1 + .1, -28), (E, 0)),
        fr=T((0, 0), (.5, 0), (.78, -12), (2.1, -12), (2.45, 0), (E, 0)), lr=lambda t: 5 * bump(.48, .62, .66, .8, t) + 3 * bump(2.1, 2.26, 2.3, 2.45, t), tr=lambda t: -8 * bump(Y, 1.6, 1.8, 2.05, t), fl=T((0, 0), (.1, 0), (.34, 9), (2.2, 9), (2.6, 0), (E, 0)), ll=lambda t: 3 * bump(.08, .2, .24, .36, t) + 2 * bump(2.2, 2.38, 2.42, 2.6, t), tl=lambda t: 22 * bump(.66, .84, 1.0, 1.3, t),
        rh=P3((0, W0), (.2, (-32, 42, 4)), (.34, (-28, 74, 12)), (.48, (-10, 86, -6)), (.6, (-30, 74, 8)), (.7, (-34, 60, 12)), (R1, (-24, 66, -26), 'lin'), (.9, (-8, 46, -31)), (1.16, (-14, 44, -30)), (Y - .04, (-14, 42, -31)), (1.62, (-32, 48, 8)), (C1, (-33, 54, -6)), (C1 + .14, (-34, 48, 10)), (2.3, (-30, 46, -8)), (E, W0)), rp=pole(K, 'left', (-1, -.1, .4), E),
        axe=QT((0, X0), (.2, aim((-.6, -.2, .75), (0, -1, -.2))), (.34, aim((-.4, .5, .77), (.3, -.7, .6))), (.48, aim((.95, .2, -.2), (0, -.3, -1))), (.6, aim((-.3, .4, -.85), (-1, -.1, .3))), (.7, aim((-.75, .3, .6), (0, -1, .3))), (R1, thrown), (.95, thrown), (1.5, thrown), (C1, aim((-.35, .5, -.8), (-.2, -.85, -.45))), (C1 + .14, aim((-.6, .1, .8), (-.1, -1, .1))), (2.3, aim((.3, -.4, -.87), (0, -.9, .4))), (E, X0)),
        lh=P3((0, C0), (.34, (22, 34, -22)), (.62, (12, 52, -30)), (.88, (34, 44, 8)), (1.12, (4, 42, -33)), (Y - .04, (0, 41, -34)), (1.62, (14, 40, -12)), (C1 + .1, (28, 38, -14)), (E, C0)), lp=pole(K, 'right', (1, .1, .3), E),
        more=both(body(T((0, 0), (.6, 4), (.86, 26), (1.2, 8), (Y, 6), (1.64, 24), (E, 0)), lambda t: 1 + .2 * bump(.4, .8, 1.6, 2.2, t), chain=lambda t: 1 - bump(.06, .16, 2.4, 2.6, t)), claw(T((0, 0), (.34, -.5), (.88, -1), (1.12, 1.1), (1.62, 1.1), (2.0, -.3), (E, 0))), sparks(SP, E, False, 1, lambda t: 1 + .6 * bump(.3, .7, 1.7, 2.2, t)), hurl)))
    # ---- 背の山を砕く: 斧を床に突き立てて両手でもたれ、背中の結晶を自分で砕き (1.06 秒)、かけらが左右に降って結晶の柱になる (1.60 秒)
    E = 3.0; H, D = 1.06, 1.6; tr = lambda t: bump(.4, 1.0, H - .02, H, t); gate = dict(r=(46, 0, -8), l=(-46, 0, -8)); stand = aim((0, -1, 0), (.15, 0, -1)); PL = np.array([-3, 51, -36.])
    def shatter(t, o, v):
        for k in range(6):
            b = f'fx_fly_{k + 1}'; s = 1 if k % 2 == 0 else -1; g = np.array(gate['r' if s > 0 else 'l'], float) + [6 * math.cos(k * 1.9), 2, 7 * math.sin(k * 1.9)]; p0 = np.array([s * (3 + 1.5 * (k // 2)), 66 + 4 * (k % 3), 12.]); d = .025 * (k // 2); u = (t - H - d) / (D - H - .04)
            if 0 < u < 1: o[b] = fly(M, b, p0 * (1 - u) + g * u + [0, 4 * u * (1 - u) * (34 + 7 * (k // 2)), 14 * u * (1 - u)], 4.2, rz(-s * 420 * u) @ rx(300 * u))
            else: o[b] = fly(M, b, p0 if u <= 0 else g, 0)
        for n in 'rl': o['fx_gate_' + n] = rise(M, 'fx_gate_' + n, 6, gate[n], D - .04, 2.35, t, .22)
        if t > .4 and t < 2.34: put(A, o, 'axe', stand, PL)
    out.append(K.clip('shatter', E, bl=lambda t: .4, py=T((0, 0), (.4, -3), (H - .06, -7), (H + .1, 2), (1.5, 1), (2.3, -2), (E, 0)), pz=T((0, 0), (.4, -1), (H - .06, 0), (H + .1, -3), (E, 0)), lean=T((0, 0), (.4, 9), (H - .06, 19), (H + .08, -22), (1.5, -18), (2.2, 8), (E, 0)), hd=T((0, 0), (.4, 3), (H - .06, 9), (H + .08, -24), (1.5, -20), (2.2, 0), (E, 0)),
        hw=T((0, 0), (.36, 1), (.96, 1), (H + .06, 0), (2.05, 0), (2.26, 1), (2.36, 1), (E, 0)), wf=T((0, 0), (.36, 1), (2.36, 1), (E, 0)), rh=P3((0, W0), (.2, (-20, 48, -30)), (.4, PL), (H - .04, PL), (H + .12, (-39, 66, -8)), (1.5, (-40, 62, -8)), (2.26, PL), (2.36, PL), (2.62, (-21, 47, -26)), (E, W0)), axe=QT((0, X0), (.2, aim((.5, -.85, -.1), (0, -.1, -1))), (.4, stand), (2.36, stand), (2.62, aim((.78, -.45, -.4), (-.3, -.7, -.6))), (E, X0)), rp=pole(K, 'left', (-1, -.2, .3), E),
        lh=P3((0, C0), (.2, (20, 44, -26)), (.4, PL + [9, 5, -4]), (H - .04, PL + [9, 5, -4]), (H + .12, (40, 66, -8)), (1.5, (40, 62, -8)), (2.2, (32, 34, -12)), (E, C0)), lp=pole(K, 'right', (1, -.2, .3), E),
        more=both(body(T((0, 0), (.4, 4), (H - .05, 0), (H + .08, 32), (1.5, 30), (2.0, 6), (E, 0)), lambda t: 1 + .3 * bump(.5, H, 1.6, 2.2, t), lambda t: (1 + .16 * tr(t) + .02 * tr(t) * math.sin(2 * math.pi * 12 * t)) * (1 - .97 * bump(H - .01, H + .05, 2.05, 2.85, t)), chain=lambda t: 1 - bump(.06, .2, 2.7, 2.94, t)), claw(T((0, 0), (.4, .9), (H - .04, 1), (H + .1, -1), (1.5, -.9), (E, 0))), sparks(SP, E, False, 0, lambda t: 1 - .99 * bump(.1, .3, 2.4, 2.7, t)), shatter)))
    E = .5; out.append(K.clip('hurt', E, bl=lambda t: .35, py=T((0, 0), (.12, -2), (E, 0)), lean=T((0, 0), (.1, 10), (.28, -2), (E, 0)), yaw=T((0, 0), (.1, -10), (E, 0)), roll=T((0, 0), (.1, -5), (E, 0)), hd=T((0, 0), (.09, 12), (.26, -8), (E, 0)), hy=T((0, 0), (.1, 16), (E, 0)), rh=P3((0, W0), (.12, W0 + [-1, 7, 2]), (E, W0)), lh=P3((0, C0), (.12, (26, 34, -20)), (E, C0)), more=both(body(T((0, 0), (.1, 16), (E, 0)), lambda t: 1 + .1 * bump(0, .08, .14, .45, t), lambda t: 1 - .05 * bump(0, .06, .12, .4, t)), claw(T((0, 0), (.1, .7), (E, 0))))))
    print('腕の足りない分', round(float(K.short), 2), getattr(K, 'at', '')); return make(M, out, tol=(4.4, .7, .13), fine=(.6, .75))
def frac_to(a, b, u): return frac(b @ a.T, u) @ a
