"""前衛・射手・重装・支援のアニメーション。これまでの型 (袈裟斬り・立ち撃ち・両拳の叩きつけ・杖の掲げ) は使わない。
手の位置は胸が起きているときのモデルの座標 (右+ 上+ 前-)。"""
from kessho_move import *

def soldier(M):
    K = kin(M, 'blade', ((0, -1, 0), (1, 0, 0)), hang=dict(cloth_front=('front', .6), cloth_back=('back', .6), cloth_right=('side', .5), cloth_left=('side', .5))); K.FOOT = (4.4, 2.4); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; B0 = K.AX; aim = lambda d, e: A.aim('blade', d, e); out = Out(); SP = ('spark_c',)
    def blade(ext, jit=lambda t: 0):
        """刃の節を ext だけ離し、すき間を稲妻でつなぐ"""
        def f(t, o, v):
            e = max(0, num(ext(t)))
            for i, (b, sp) in enumerate((('blade_2', 'spark_a'), ('blade_3', 'spark_b'))): o[b] = (rz(jit(t) * (1, -1.4)[i]), (0, -e * (1, 1.15)[i], 0), None); o[sp] = (I3, None, np.array([1 + .25 * (e > .8) * math.sin(28 * math.pi * t + i), max(.25, (e * (1, 1.15)[i] + .4) / 3) if e > .02 else 1, 1]))
        return f
    def face(jaw=lambda t: 0, core=lambda t: 1): return lambda t, o, v: (o.__setitem__('jaw', tipped(M, 'jaw', rx(-jaw(t)))), o.__setitem__('core', (I3, None, ONE * core(t))), pads(K, o))
    # ---- 待機: 結晶の腕が勝手にけいれんし、体が引っぱられる
    L = 2.6; w = lambda *a, **k: wave(L, *a, **k); tw = lambda t: bump(1.3, 1.36, 1.44, 1.62, t) + .7 * bump(1.56, 1.6, 1.68, 1.9, t)
    out.append(K.clip('idle', L, True, bl=lambda t: .4, py=lambda t: -.35 + .2 * math.sin(4 * math.pi * t / L), px=w(.5, ph=.4), lean=lambda t: 3 + w(1)(t) + 4 * tw(t), roll=lambda t: -3 + w(1)(t) - 5 * tw(t), yaw=lambda t: -7 * tw(t), hd=lambda t: -3 + w(1.5, ph=-.8)(t) - 5 * tw(t), hr=lambda t: 7 * tw(t) + w(2, ph=1)(t), hy=lambda t: w(5, ph=.5)(t) - 14 * tw(t),
        rh=lambda t: R0 + [1.4 * tw(t), 1.1 + 3.4 * tw(t) + w(.15)(t), -1.4 * tw(t)], axe=lambda t: rx(10 * tw(t)) @ rz(20 * tw(t)) @ B0, lh=lambda t: L0 + [1.5 * tw(t), 1. * tw(t) + w(.2, ph=1)(t), -1.8 * tw(t)], more=both(sparks(SP, L, True), blade(lambda t: .9 * tw(t), lambda t: 6 * tw(t) * math.sin(t * 70)), face(lambda t: w(3, c=3)(t) + 12 * tw(t), lambda t: 1.03 + .03 * math.sin(4 * math.pi * t / L) + .1 * tw(t)))))
    # ---- 移動: 重い剣の腕を後ろの床に引きずり、左足で大きく踏んで右足を引き寄せる
    L = 1.1; s = lambda *a, **k: wave(L, *a, **k); drag = aim((.42, -.52, .74), (.9, .35, -.2))
    out.append(K.clip('walk', L, True, bl=lambda t: .5, py=lambda t: -1.1 + .55 * math.sin(2 * math.pi * t / L + 2.4), px=s(.5, 1, 1), lean=s(3, 1, .6, 15), yaw=s(5, 1, .5, -15), roll=s(3, 1, 2, -5), hd=s(2, 1, -.4, -12), hy=s(-4, 1, .5, 13), fl=swing(.5, 4.2, L, .55), ll=lift(.5, 1.7, L, .55), tl=lambda t: 14 * bump(.05, .2, .3, .5, t / L), fr=swing(0, 2.2, L, .62), lr=lift(0, .35, L, .62), tr=lambda t: -10 * bump(.55, .66, .8, .95, t / L), fxr=lambda t: -14,
        rh=lambda t: np.array([9.6, 12.2 + s(.3, 2, 1)(t), 3.6 + s(.8, 1, 1.4)(t)]), axe=lambda t: ry(s(3, 1, 1.2)(t)) @ rx(s(1.5, 2)(t)) @ drag, lh=lambda t: np.array([-6.8, 13 + s(.6, 1, 2)(t), -6 + s(1.6, 1, 1.6)(t)]), more=both(sparks(SP, L, True, 1), blade(lambda t: .25 + .25 * math.sin(4 * math.pi * t / L)), face(s(4, 1, 0, 7)))))
    # ---- 連結剣の回転斬り: 沈んで後ろへためた刃が、節ごとに伸びて体のまわりを1周する (前を通るのは 0.50 秒)
    E = 1.25; sp = T((0, 0), (.14, -10), (.3, -34), (.4, 20), (.62, 270), (.72, 352), (.8, 366), (.94, 360), (E, 360)); ext = T((0, 0), (.3, 0), (.42, 2.6), (.52, 4.2), (.68, 4.2), (.8, .8), (.88, 0), (E, 0))
    def whirl(t, o, v): turnall(o, ry(num(sp(t))), (-1, 0, 0), (0, 0, -3 * bump(.3, .55, .85, 1.15, t)))
    out.append(K.clip('attack', E, bl=lambda t: .5, py=T((0, 0), (.28, -2.6), (.4, -2.2), (.66, -1.8), (.82, -2.8), (.98, -1.6), (E, 0)), lean=T((0, 0), (.28, 24), (.42, 10), (.66, 6), (.82, 26), (.98, 14), (E, 0)), yaw=T((0, 0), (.28, -34), (.4, -18), (.5, 14), (.68, 18), (.82, 6), (E, 0)), roll=T((0, 0), (.28, -4), (.46, 10), (.68, 10), (.82, -6), (E, 0)), hd=T((0, 0), (.28, -22), (.46, -4), (.82, -22), (E, 0)), hy=T((0, 0), (.28, 44), (.42, 20), (.6, 10), (.82, 0), (E, 0)),
        sr=T((0, 0), (.34, 0), (.46, 2.4), (.7, 2), (.82, 1.2), (1., 0), (E, 0)), lr=lambda t: .9 * bump(.34, .44, .64, .78, t) + .5 * bump(.86, .92, .95, 1.02, t), sl=T((0, 0), (.24, -.8), (.8, -.8), (1.1, 0), (E, 0)), fl=T((0, 0), (.24, -1.6), (.8, -1.6), (1.1, 0), (E, 0)), ll=lambda t: .8 * bump(.04, .12, .16, .26, t) + .6 * bump(.9, .98, 1.02, 1.12, t), tl=lambda t: 16 * bump(.32, .42, .62, .78, t),
        rh=P3((0, R0), (.1, R0 + [.6, 2.6, 1.6]), (.28, (9.5, 13.5, 4.6)), (.38, (12.4, 16.6, 1.5)), (.46, (14.4, 18.2, -1.5)), (.68, (14.2, 18, -2.2)), (.78, (9.6, 21, -5)), (.96, (10.2, 18, -4.6)), (E, R0)),
        axe=QT((0, B0), (.28, aim((.55, -.12, .83), (.8, -.2, -.5))), (.38, aim((.9, -.05, .5), (-.4, .2, -.9))), (.46, aim((1, -.02, .12), (-.1, .1, -1))), (.68, aim((1, -.1, -.1), (0, .1, -1))), (.8, aim((.3, -.86, -.45), (.8, .4, -.3))), (.96, aim((.35, -.8, -.45), (.8, .5, -.2))), (E, B0)),
        lh=P3((0, L0), (.28, (1, 14.2, -6.8)), (.42, (-9.5, 17.5, 2.4)), (.68, (-11, 19.5, 2)), (.82, (-10, 14.5, -4)), (E, L0)), more=both(blade(ext), face(T((0, 0), (.3, 4), (.44, 26), (.7, 24), (.9, 6), (E, 0)), lambda t: 1 + .22 * bump(.12, .34, .6, .95, t)), sparks(SP, E, False, 2, lambda t: 1 + .5 * bump(.2, .4, .7, .9, t)), whirl)))
    # ---- 被弾: 刃の節がずれ、体が片側へ崩れる
    E = .4; out.append(K.clip('hurt', E, bl=lambda t: .4, py=T((0, 0), (.09, -1.6), (.26, -.5), (E, 0)), lean=T((0, 0), (.07, -13), (.22, 8), (E, 0)), roll=T((0, 0), (.08, -13), (.24, 3), (E, 0)), yaw=T((0, 0), (.08, -20), (.26, 3), (E, 0)), hd=T((0, 0), (.07, -16), (.22, 8), (E, 0)), hr=T((0, 0), (.08, 18), (E, 0)), pz=T((0, 0), (.09, .8), (E, 0)), rh=P3((0, R0), (.1, R0 + [2.6, 6, 1]), (E, R0)), lh=P3((0, L0), (.1, (-9.6, 16.5, -3)), (E, L0)), axe=QT((0, B0), (.1, rz(38) @ rx(-10) @ B0), (E, B0)), more=both(blade(lambda t: 1.6 * bump(0, .06, .14, .34, t), lambda t: 14 * bump(0, .06, .14, .34, t) * math.sin(t * 80)), face(T((0, 0), (.08, 24), (E, 0)), lambda t: 1 + .2 * bump(0, .06, .14, .34, t)))))
    print('腕の足りない分', round(float(K.short), 2), getattr(K, 'at', '')); return make(M, out, fine=(.5, .7))

def archer(M):
    K = kin(M, 'bow', ((0, 1, 0), (0, 0, -1)), main='left', tips=dict(right=(4.25, 5.5, 0)), hang=dict(cloth_front=('front', .7), cloth_back=('back', .7), cloth_right=('side', .6), cloth_left=('side', .6))); K.FOOT = (4.4, 1.2); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; B0 = K.AX; aim = lambda d, e: A.aim('bow', d, e); out = Out()
    G = np.array(M.bones['bow']['origin'], float); N0 = np.array(M.bones['arrow']['origin'], float) - G; H0 = B0.T @ (R0 - L0); TP = {n: np.array(M.bones[f'string_{n}']['origin'], float) - G for n in 'ab'}; ZS = float(TP['a'][2])
    def bow(nock, arrow=lambda t: 1):
        """弦を nock (ローカル) まで引き、矢を arrow の大きさで番える"""
        def f(t, o, v):
            n = np.asarray(nock(t), float)
            for k, p in TP.items(): d0, d = N0 - p, n - p; o[f'string_{k}'] = (turn(unit(d0), unit(d)) @ A.local(f'string_{k}'), None, np.array([1, np.linalg.norm(d) / np.linalg.norm(d0), 1]))
            o['arrow'] = (I3, n - N0, ONE * max(.01, num(arrow(t))))
        return f
    N = lambda t: N0; extra = lambda q, sh, core=lambda t: 1: lambda t, o, v: (o.__setitem__('quiver', (rx(q(t)), None, None)), o.__setitem__('shards', (ry(sh(t)), (0, .5 * math.sin(math.radians(num(sh(t)))), 0), None)), o.__setitem__('core', (I3, None, ONE * core(t))))
    # ---- 待機: 低くうずくまり、鳥のように首だけを素早く振って獲物を探す
    L = 3.0; w = lambda *a, **k: wave(L, *a, **k); look = T((0, 0), (.5, 0), (.6, 30), (1.25, 30), (1.35, -26), (2.1, -26), (2.2, 8), (2.5, 8), (2.6, 0), (L, 0)); cock = T((0, 0), (.75, 0), (.82, 16), (1.25, 16), (1.35, -8), (1.7, -8), (1.76, -20), (2.1, -20), (2.2, 0), (L, 0))
    br = lambda t: math.sin(4 * math.pi * t / L)
    out.append(K.clip('idle', L, True, bl=lambda t: .5, py=lambda t: -1. + .25 * br(t), px=w(.35), lean=lambda t: 6 + 1.2 * br(t), yaw=lambda t: num(look(t)) * .16, hd=lambda t: -8 - 1.5 * br(t), hy=look, hr=cock, rh=lambda t: L0 + [0, .15 * br(t - .1), 0], axe=lambda t: rz(1.5 * br(t - .15)) @ B0, wl=lambda t: 1, grip=lambda t: H0, more=both(bow(N, lambda t: 1 + .04 * br(t * 2)), extra(lambda t: 1.5 * br(t - .2), lambda t: 360 * t / L, lambda t: 1.04 + .04 * br(t)))))
    # ---- 移動: 両足をそろえて低く跳ねる (獣の跳び方)
    L = .72; hop = lambda t: math.sin(math.pi * ((t / L) % 1)) ; s = lambda *a, **k: wave(L, *a, **k); fw = aim((-.88, .42, .1), (-.25, -.35, -.9))
    def leg(ph, amp=4.6):
        """着地 (前) -> 踏み切り (後ろ) は短く、宙では足をたたんで前へ"""
        def f(t): u = (t / L + ph) % 1; return -amp + 2 * amp * u / .42 if u < .42 else amp - 2 * amp * ease(.42, 1, u)
        return f
    up = lambda ph: (lambda t: 3.4 * math.sin(math.pi * max(0, (t / L + ph) % 1 - .42) / .58))
    toe = lambda ph: (lambda t: 34 * bump(.3, .42, .5, .72, (t / L + ph) % 1))
    out.append(K.clip('walk', L, True, bl=lambda t: .55, py=lambda t: -1.6 + 2.7 * math.sin(math.pi * max(0, ((t / L) % 1) - .36) / .64) ** 1.2, lean=s(9, 1, -.6, 24), yaw=s(3, 1, 1), roll=s(2.5, 1, .4), hd=s(-6, 1, -.9, -20), fr=leg(0), fl=leg(.07), lr=up(0), ll=up(.07), tr=toe(0), tl=toe(.07), wind=lambda t: 8,
        rh=lambda t: np.array([-6.8, 12.6 + s(.7, 1, 1)(t), -5.4]), axe=lambda t: rx(s(6, 1, .5)(t)) @ fw, wl=lambda t: 1, grip=lambda t: H0, more=both(bow(N), extra(s(9, 1, -1.2, 6), lambda t: 360 * t / L))))
    # ---- 側転三連射: 横へ跳んで体ごと1回転し、横・逆さ・反対横で1本ずつ撃つ (0.42 / 0.54 / 0.66 秒)
    E = 1.35; S = (.42, .54, .66); D = np.array([0, 0, 6.6]); st = np.array([0, 0, ZS]); keys = [(0, N0), (.14, N0 * .8), (.28, D)]
    for k, q in enumerate(S): keys += [(q, D), (q + .02, st, 'lin'), (q + .035, st)] + ([(S[k + 1] - .02, D)] if k < 2 else [])
    keys += [(.95, st), (1.2, N0), (E, N0)]; nk = P3(*keys); shot = lambda t: 1 - sum(bump(q, q + .012, q + .045, q + .075, t) for q in S[:2]) - bump(S[2], S[2] + .012, 1.02, 1.2, t)
    ang = T((0, 0), (.24, 0), (.3, 22), (.42, 92), (.54, 180), (.66, 268), (.8, 352), (.86, 364), (.96, 360), (E, 360)); air = lambda t: 15 * math.sin(math.pi * min(1, max(0, (t - .26) / .56))) if .26 < t < .82 else 0
    def roll_(t, o, v): turnall(o, rz(num(ang(t))), (0, 10.5, 0), (T((0, 0), (.26, 3), (.54, -2), (.82, -7), (.95, -6), (E, 0))(t)[0], air(t), 1.5 * bump(.3, .5, .8, 1.2, t)))
    tuck = lambda t: bump(.28, .4, .66, .8, t); draw = aim((-.35, .94, 0), (0, 0, -1)); reach = lambda t: bump(.8, .92, .98, 1.14, t)
    out.append(K.clip('shoot', E, bl=lambda t: .5, py=lambda t: -3.2 * bump(0, .18, .24, .32, t) - 3 * bump(.78, .86, .92, 1.2, t), lean=T((0, 0), (.18, 26), (.34, -4), (.66, -4), (.86, 30), (1.05, 14), (E, 0)), roll=T((0, 0), (.18, -14), (.34, 6), (.7, 6), (.88, -4), (E, 0)), yaw=T((0, 0), (.18, 12), (.34, 20), (.7, 20), (.9, 4), (E, 0)), hd=T((0, 0), (.18, -20), (.34, 2), (.7, 2), (.88, -24), (E, 0)), hy=T((0, 0), (.34, -20), (.7, -20), (.95, 0), (E, 0)),
        lr=lambda t: 4.4 * tuck(t), ll=lambda t: 3. * tuck(t), fr=lambda t: -3 * tuck(t), fl=lambda t: 3.6 * tuck(t), sr=lambda t: 1.4 * tuck(t), sl=lambda t: -1.4 * tuck(t), tr=lambda t: 40 * tuck(t), tl=lambda t: 55 * tuck(t), wf=lambda t: tuck(t),
        rh=P3((0, L0), (.18, (-5.6, 12.6, -5)), (.34, (-5.6, 15.6, -8)), (.7, (-5.6, 15.6, -8)), (.9, (-8.8, 11.6, -4.4)), (1.1, (-6, 10, -6)), (E, L0)), axe=QT((0, B0), (.18, B0), (.34, draw), (.7, draw), (.9, aim((-.75, .65, 0), (-.5, -.4, -.8))), (E, B0)),
        lh=P3((0, R0), (.8, (2, 14, -4)), (.9, (4.5, 19.6, 1)), (.98, (4.5, 19.6, 1)), (1.14, (1, 12.5, -4)), (E, R0)), wl=lambda t: 1 - bump(.72, .84, 1.0, 1.2, t), grip=lambda t: np.asarray(nk(t)) + (H0 - N0), more=both(bow(nk, shot), extra(lambda t: 16 * bump(.7, .86, .9, 1.1, t), lambda t: 360 * ease(.1, 1.1, t), lambda t: 1 + .3 * tuck(t)), roll_)))
    # ---- 被弾: 後ろへ跳ねとんで四つ足ぎみに着地
    E = .42; out.append(K.clip('hurt', E, bl=lambda t: .5, py=T((0, 0), (.08, 1.6), (.2, -2.4), (.3, -1.6), (E, 0)), pz=T((0, 0), (.1, 2), (.22, 2.2), (E, 0)), lean=T((0, 0), (.08, -18), (.2, 24), (E, 0)), yaw=T((0, 0), (.09, 14), (E, 0)), hd=T((0, 0), (.08, -16), (.2, -14), (E, 0)), hr=T((0, 0), (.08, -14), (.2, 8), (E, 0)), lr=lambda t: 2.4 * bump(0, .08, .1, .2, t), ll=lambda t: 1.8 * bump(.02, .1, .12, .22, t), fr=T((0, 0), (.1, 1.4), (.2, 1.4), (E, 0)), fl=T((0, 0), (.1, 1.4), (.2, 1.4), (E, 0)), tr=lambda t: 24 * bump(0, .08, .1, .2, t), rh=P3((0, L0), (.1, (-7.6, 14, -4.5)), (.24, (-7, 13.6, -5)), (E, L0)), axe=QT((0, B0), (.1, rz(18) @ B0), (.24, rx(22) @ B0), (E, B0)), wl=lambda t: 1, grip=lambda t: H0, more=both(bow(N), extra(T((0, 0), (.1, -14), (.22, 10), (E, 0)), lambda t: 0))))
    print('腕の足りない分', round(float(K.short), 2), getattr(K, 'at', '')); return make(M, out, fine=(.5, .7))

def golem(M):
    K = kin(M, 'fist', ((0, -1, 0), (0, 0, -1)), hang={}); K.FOOT = (5.2, 3.6); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; F0 = K.AX; aim = lambda d, e: A.aim('fist', d, e); out = Out(); C0 = A.rel('claw')
    fing = [f'finger_{k}' for k in range(1, 5)]
    def hand(grip, palm=lambda t: 0, L=0):
        """かぎ爪: grip 0 = 静止, 1 = 握る, -1 = 開く。palm: 手首の曲げ"""
        def f(t, o, v):
            o['claw'] = (rx(num(palm(t))), None, None)
            for k, b in enumerate(fing): g = num(grip(t - .1 * k * (t / L) * (1 - t / L) if L else t)); s = -1 if k == 3 else 1; o[b] = tipped(M, b, rz(s * (18 * g)) @ rx(16 * max(0, g))); o[b + 'b'] = tipped(M, b + 'b', rz(s * (38 * g if g > 0 else 20 * g)) @ rx(24 * max(0, g)))
        return f
    def fire(j, c): return lambda t, o, v: (o.__setitem__('jaw', tipped(M, 'jaw', rx(-num(j(t))))), o.__setitem__('core', (I3, None, np.array([1 + .5 * (num(c(t)) - 1), num(c(t)), num(c(t))]))), pads(K, o, .5))
    # ---- 待機: 胸の火をふいごのようにふくらませ、かぎ爪を1本ずつ動かす
    L = 3.2; w = lambda *a, **k: wave(L, *a, **k); br = lambda t: math.sin(2 * math.pi * t / L - .8 * math.sin(2 * math.pi * t / L))
    out.append(K.clip('idle', L, True, bl=lambda t: .35, py=lambda t: -.3 + .4 * br(t), px=w(.4, ph=1), lean=lambda t: 5 - 3 * br(t), roll=w(1.2, ph=1), hd=lambda t: -6 + 4 * br(t - .15), hy=w(6, ph=-.6), rh=lambda t: R0 + [.7 * br(t), .6 * br(t), 0], lh=lambda t: L0 + [-.7 * br(t), .9 + .6 * br(t), 0], axe=lambda t: ry(w(9)(t)) @ F0, more=both(hand(lambda t: .35 * math.sin(4 * math.pi * t / L)), fire(lambda t: 5 + 5 * br(t - .2), lambda t: 1.05 + .07 * br(t)))))
    # ---- 移動: 大猿のように拳とかぎ爪を床について歩く。右手と左足、左手と右足が組になる
    L = 1.3; s = lambda *a, **k: wave(L, *a, **k); st = .58; arm = lambda ph, x, y, a: (lambda t: np.array([x, y + lift(ph, 3.4, L, st)(t), -11.5 + swing(ph, a, L, st)(t)]))
    out.append(K.clip('walk', L, True, hw=lambda t: 1, bl=lambda t: .5, py=lambda t: -2.6 + .5 * math.sin(4 * math.pi * t / L + 1), pz=lambda t: 1.5, lean=s(2, 2, .4, 44), yaw=s(9, 1, 1.2), roll=s(4.5, 1, 2.6), hd=s(2.5, 2, 1, -34), hy=s(-6, 1, 1.2), hr=s(-3, 1, 2.6), fr=swing(.55, 3.6, L, st), fl=swing(.05, 3.6, L, st), lr=lift(.55, 1.6, L, st), ll=lift(.05, 1.6, L, st), tr=lambda t: 12 * bump(.45, .58, .62, .8, (t / L + .55) % 1), tl=lambda t: 12 * bump(.45, .58, .62, .8, (t / L + .05) % 1),
        rh=arm(0, 12.4, 5.2, 4), lh=arm(.5, -12.4, 10.6, 4), rp=lambda t: (1, .2, .5), lp=lambda t: (-1, .2, .5), wf=lambda t: 1, axe=lambda t: rx(10 * math.sin(2 * math.pi * t / L)) @ rz(8), more=both(hand(lambda t: .25 + .5 * bump(st, st + .1, .85, .98, (t / L + .5) % 1), lambda t: 58), fire(s(4, 2, 0, 8), s(.05, 2, 0, 1.05)))))
    # ---- つかみ寄せて打ち上げ: 左のかぎ爪でつかみ (0.42 秒)、引き寄せて、右の拳を下から突き上げる (0.86 秒)
    E = 1.6; G, H = .42, .86
    fx = lambda t, o, v: o.__setitem__('fx_geyser', rise(M, 'fx_geyser', 5, (3, 0, -15), H - .05, H + .28, t, .3))
    out.append(K.clip('attack', E, bl=lambda t: .45, py=T((0, 0), (.24, -1.6), (G, -1.6), (.7, -2.3), (H, 1.4, 'hit'), (1.05, 1.2), (1.3, -1.6), (E, 0)), pz=T((0, 0), (.24, 1), (G, -2.6), (.68, -.6), (H, -2.6), (1.08, -2.4), (E, 0)), lean=T((0, 0), (.24, 6), (G, 26), (.7, 34), (H, -16, 'hit'), (1.05, -18), (1.3, 10), (E, 0)), yaw=T((0, 0), (.22, 30), (G, -26, 'hit'), (.5, -26), (.7, -38), (H, 24, 'hit'), (1.05, 28), (E, 0)), roll=T((0, 0), (.24, -4), (.7, -12), (H, 14), (1.05, 14), (E, 0)), hd=T((0, 0), (G, -18), (.7, -26), (H, 8), (1.05, 14), (E, 0)), hy=T((0, 0), (.22, -20), (G, 18), (.7, 24), (H, -14), (1.05, -14), (E, 0)),
        fl=T((0, 0), (.18, 0), (.38, -5), (1.2, -5), (1.42, 0), (E, 0)), ll=lambda t: 1.6 * bump(.16, .26, .3, .4, t) + 1 * bump(1.2, 1.3, 1.34, 1.44, t), fr=T((0, 0), (.1, 0), (.24, 1.8), (1.26, 1.8), (1.46, 0), (E, 0)), tr=lambda t: 22 * bump(H - .14, H, 1.05, 1.25, t), lr=lambda t: .5 * bump(1.28, 1.36, 1.4, 1.46, t),
        lh=P3((0, L0), (.22, (-15.5, 20, 5)), (G - .06, (-7, 21, -14)), (G, (-3.5, 20.5, -16), 'hit'), (.5, (-2.5, 20, -15.6)), (.68, (-7.5, 15, -9.5)), (H - .06, (-11, 15, -8)), (H + .05, (-16.5, 20, 2)), (1.1, (-17, 18, 2)), (E, L0)), lp=pole(K, 'left', (-1, -.2, .5), E),
        rh=P3((0, R0), (.24, (15.5, 11, 2)), (G, (15, 10.5, 5)), (.7, (13.5, 9.5, 5.5)), (.78, (11.6, 12.5, -7)), (H, (7, 29, -13.5), 'hit'), (.96, (6, 38, -7)), (1.08, (6.4, 38.4, -6)), (1.3, (13, 20, -8)), (E, R0)), rp=pole(K, 'right', (1, -.3, .5), E),
        axe=QT((0, F0), (.24, F0), (.7, aim((.2, -.8, .5), (0, .5, .8))), (.78, aim((-.1, -.5, -.85), (0, .85, -.5))), (H, aim((-.1, .9, -.4), (0, .4, .9)), 'hit'), (1.08, aim((-.1, 1, .1), (0, -.1, 1))), (1.32, aim((.1, -.7, -.7), (0, .7, -.7))), (E, F0)),
        more=both(hand(T((0, 0), (.22, -1), (G - .04, -1), (G + .02, 1.1), (.74, 1.1), (H, -.7), (1.1, -.5), (E, 0)), T((0, 0), (.22, -20), (G, 24), (.7, 34), (H, -10), (E, 0)), E), fire(T((0, 0), (.24, 10), (.7, 4), (H, 26), (1.05, 26), (E, 0)), lambda t: 1 + .22 * bump(.4, .74, 1.0, 1.4, t)), fx)))
    E = .45; out.append(K.clip('hurt', E, bl=lambda t: .4, py=T((0, 0), (.1, -.9), (E, 0)), lean=T((0, 0), (.08, 14), (.24, -3), (E, 0)), roll=T((0, 0), (.09, 9), (E, 0)), yaw=T((0, 0), (.09, 12), (E, 0)), hd=T((0, 0), (.08, 14), (.26, -6), (E, 0)), hr=T((0, 0), (.09, 9), (E, 0)), rh=P3((0, R0), (.1, (13.4, 14, -7)), (E, R0)), lh=P3((0, L0), (.1, (-11, 15, -8)), (E, L0)), more=both(hand(T((0, 0), (.1, .8), (E, 0))), fire(T((0, 0), (.1, 14), (E, 0)), lambda t: 1 + .16 * bump(0, .07, .12, .4, t)))))
    print('腕の足りない分', round(float(K.short), 2), getattr(K, 'at', '')); return make(M, out, fine=(.5, .7))

def acolyte(M):
    K = kin(M, 'staff', ((0, 1, 0), (0, 0, -1)), tips=dict(left=(-4, 11.25, 0)), hang=dict(robe_front=('front', .8), robe_back=('back', .8), robe_right=('side', .8), robe_left=('side', .8), stole_right=('free', .7), stole_left=('free', .7))); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; S0 = K.AX; aim = lambda d, e: A.aim('staff', d, e); out = Out(); SP = ('spark_a', 'spark_b'); HA = {b: A.local(b) for b in ('halo_a', 'halo_b')}; SH = [b for b in M.bones if b.startswith(('halo_a_s', 'halo_b_s'))]
    def deco(L, loop, orb, spin_a, spin_b, tumble=1, crown=lambda t: 0):
        """杖の玉、2つの輪の回転、かけらの自転"""
        def f(t, o, v):
            o['orb'] = (ry(360 * t / L), (0, .3 * math.sin(2 * math.pi * t / L), 0), ONE * num(orb(t))); o['halo_a'] = (HA['halo_a'] @ ry(num(spin_a(t))), None, None); o['halo_b'] = (HA['halo_b'] @ ry(num(spin_b(t))), None, None); o['crown'] = (I3, (0, num(crown(t)), 0), None)
            for i, b in enumerate(SH): o[b] = (ry(360 * tumble * ease(0, 1, t / L) if not loop else 360 * tumble * t / L * (1 if i % 2 else -1)), (0, .4 * math.sin(2 * math.pi * t / L + i * 1.3) * (1 if loop else math.sin(math.pi * t / L)), 0), None)
        return f
    # ---- 待機: 2つの輪が別々の向きに回り、体は小さな円を描いて漂う
    L = 3.6; w = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('idle', L, True, py=lambda t: w(.7, 2, c=.7)(t), px=w(.8), pz=w(.6, ph=math.pi / 2, c=0), lean=w(2, ph=1), roll=w(-2, ph=.4), hd=w(2, 2, .5), hy=w(8, ph=2), hr=w(4, ph=.6), rh=lambda t: R0 + [0, w(.4, 2, 1)(t), 0], axe=lambda t: rz(w(2, ph=1)(t)) @ S0, lh=lambda t: L0 + [w(.5, ph=.8)(t), w(.7, 2, .6)(t), w(.4)(t)], more=both(deco(L, True, w(.06, 2, c=1.02), w(26), lambda t: -360 * t / L, 1, w(.18, 2, 1, .1)), sparks(SP, L, True, 3), tail(L, True, 12))))
    # ---- 移動: 杖を前へ突き出し、杖に引かれて体を水平近くまで倒して飛ぶ
    L = 1.2; s = lambda *a, **k: wave(L, *a, **k); fwd = aim((.05, .34, -.94), (0, .94, .34))
    out.append(K.clip('move', L, True, wind=lambda t: 26, py=s(.6, 1, 0, 1.6), pz=lambda t: 1, px=s(.4, 1, 1), bl=lambda t: .8, lean=s(2, 1, .6, 42), roll=s(4, 1, 0), hd=s(2, 1, 1, -36), rh=lambda t: np.array([3.4, 21.5 + s(.4, 1, .5)(t), -7.6]), wf=lambda t: 1, axe=lambda t: rz(s(3)(t)) @ rx(s(2, 1, 1)(t)) @ fwd, lh=lambda t: np.array([-10.4, 15 + s(.7, 1, 1.4)(t), 4.2]), more=both(deco(L, True, s(.05, 1, 0, 1.08), s(20), lambda t: -360 * t / L), sparks(SP, L, True, 2), tail(L, True, 9, 1, 26))))
    # ---- 回復: 杖を手放して宙に立たせ、2つの輪を両手の間へ縮めて握りつぶすと (0.70 秒)、輪が大きく開いて広がる
    E = 1.5; H = .7; c0 = {b: np.array(M.bones[b]['origin'], float) for b in HA}; free = lambda t: ease(.06, .26, t) * (1 - ease(1.18, 1.42, t))
    def heal(t, o, v):
        u = free(t); pads(K, o); Rw, Pw = K.dbg['X'], K.dbg['hand']; F = np.array([12.5, 17.5 + 1.2 * math.sin(3 * t), 1.5]); a = 720 * ease(.08, 1.4, t)
        if u > 1e-4: put(A, o, 'staff', ry(a) @ frac(Rw, 1 - u), Pw * (1 - u) + F * u)
        k = ease(.14, .52, t) * (1 - ease(H - .02, H + .02, t)); g = ease(H - .02, H + .02, t); back = ease(1.06, 1.42, t); hold = np.array([0, 18.6, -8.2])
        for i, (b, R) in enumerate(HA.items()):
            sq = 1 - .86 * k; big = (.2 + (1.9 - .35 * i) * ease(H, H + .24, t)) * (1 - back) + back if g > 0 else sq; flat = ease(H - .02, H, t) * (1 - ease(1.0, 1.4, t)); pos = c0[b] * (1 - k) + hold * k if g == 0 else (hold * (1 - ease(H, H + .2, t)) + np.array([0, 13 - 7 * i, 0]) * ease(H, H + .2, t)) * (1 - back) + c0[b] * back
            put(A, o, b, frac(R, 1 - flat * .95 - (.6 * k if g == 0 else 0)) @ ry((360, -360)[i] * ease(.1, 1.42, t)), pos, ONE * big)
    cup = lambda t: .6 * math.sin(60 * t) * bump(.46, .54, H - .04, H, t) * .3
    out.append(K.clip('heal', E, py=T((0, 0), (.3, .6), (H - .06, -.8), (H + .12, 2.4), (1.1, 1.8), (E, 0)), lean=T((0, 0), (.3, 8), (H - .05, 20), (H + .1, -12), (1.1, -9), (E, 0)), hd=T((0, 0), (H - .05, 14), (H + .1, -18), (1.1, -12), (E, 0)), rp=pole(K, 'right', (.7, -.7, .3), E), lp=pole(K, 'left', (-.7, -.7, .3), E),
        rh=P3((0, R0), (.16, (9.6, 17, -2)), (.4, (6.4, 20.5, -6)), (.54, (2.6, 18.2, -7.4)), (H - .03, (1.5, 18, -7.4)), (H + .12, (11.6, 22.5, -3)), (1.08, (11.8, 22, -2.4)), (1.24, (10.8, 18.5, -1.5)), (E, R0)), lh=P3((0, L0), (.4, (-6.4, 20.5, -6)), (.54, (-2.6, 18.2, -7.4)), (H - .03, (-1.5, 18, -7.4)), (H + .12, (-11.6, 22.5, -3)), (1.08, (-11.8, 22, -2.4)), (E, L0)),
        more=both(deco(E, False, lambda t: 1 + .35 * bump(.2, H, H + .3, 1.3, t), lambda t: 0, lambda t: 0, 2, lambda t: 1.1 * bump(H - .04, H + .08, 1.0, 1.3, t)), sparks(SP, E, False, 4, lambda t: 1 + .4 * bump(.2, .5, 1, 1.3, t)), tail(E, False, 12), lambda t, o, v: o.__setitem__('core', (I3, None, ONE * (1 + .8 * bump(.3, H, H + .1, 1.2, t)))), heal)))
    E = .4; out.append(K.clip('hurt', E, py=T((0, 0), (.1, -.3), (E, 0)), pz=T((0, 0), (.1, 1.6), (E, 0)), lean=T((0, 0), (.08, 16), (.24, -4), (E, 0)), roll=T((0, 0), (.08, 12), (E, 0)), hd=T((0, 0), (.08, 12), (.22, -6), (E, 0)), hr=T((0, 0), (.08, -12), (E, 0)), lh=P3((0, L0), (.1, (-4.5, 19.5, -6.5)), (E, L0)), axe=QT((0, S0), (.1, rz(-9) @ S0), (E, S0)), more=both(deco(E, False, lambda t: 1 - .3 * bump(0, .06, .14, .36, t), lambda t: 24 * math.sin(math.pi * t / E) ** 2, lambda t: -40 * math.sin(math.pi * t / E) ** 2, 0, lambda t: 1.6 * bump(0, .1, .14, .36, t)), tail(E, False, 14))))
    print('腕の足りない分', round(float(K.short), 2), getattr(K, 'at', '')); return make(M, out, fine=(.5, .7))
