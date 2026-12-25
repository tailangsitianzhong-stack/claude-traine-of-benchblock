"""霧幻の回廊の小型の敵4体のアニメーション。名前・長さ・当たる瞬間は計画書のとおり。手の位置は胸が起きているときのモデルの座標 (右+ 上+ 前-)。"""
from mist_move import *
import mist as Z
import ember

def dancer_fx(M):
    Z.crescent(M, 'fx_slash', (0, 16, 0), 6, 28, 6, n=6, cs=Z.LV); Z.crescent(M, 'fx_slash_b', (0, 16.5, 0), 6, 24, 5, n=5, cs=Z.LV)
    for k in range(3): mistball(M, f'fx_mist_{k + 1}', (.11 * k, 15.5 - .17 * k, .19 * k), 3, 1.5, 0, k)
def dancer(M):
    K = kin(M, 'sword_right', ((0, 1, 0), (0, 0, 1)), hang=dict(cloth_front=('front', .6), cloth_back=('back', .6), cloth_right=('side', .6), cloth_left=('side', .6), scabbard=('free', .5))); K.FOOT = (3.4, 1.8); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; B0 = K.AX; S0 = A.rel('sword_left'); aim = lambda d, e=(0, -1, 0): A.aim('sword_right', d, e); laim = lambda d, e=(0, 1, 0): frame(d, e) @ frame((0, 1, 0), (0, 0, 1)).T; out = Out(); fx = hide(M); RB = ropes(M); P = lambda t, o, v: pads(K, o, .3); sh = lambda f, wf=False: held(K, 'sword_left', f, wf)
    L = 2.4; w = lambda *a, **k: wave(L, *a, **k); br = lambda t: sn(t, L)
    out.append(K.clip('idle', L, True, bl=lambda t: .4, py=lambda t: -.9 + .4 * br(t), px=w(.4, ph=1), lean=lambda t: 5 - 1.6 * br(t), yaw=lambda t: 6 + 2 * sn(t, L, 1, 1), roll=w(1.4, ph=1), hd=lambda t: -4 + 2 * br(t - .2), hy=lambda t: -4 + 8 * sn(t, L, 1, 2.2), hr=w(4, ph=2.8), rh=lambda t: R0 + [.4 * br(t), .7 * br(t) + 1, -.5], lh=lambda t: L0 + [-.3 * br(t), .6 * br(t - .3) + .8, -.4], axe=lambda t: rx(4 * br(t - .3)) @ rz(3 * br(t - .1)) @ B0, more=both(P, sh(lambda t: rx(4 * br(t - .6)) @ S0), flutter(A, RB, L, True, 10), mists(M, L, True), fx)))
    L = .8; s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('walk', L, True, bl=lambda t: .5, py=lambda t: -1. + .7 * math.cos(4 * math.pi * t / L + .8), px=s(.4, 1, 2.2), lean=s(1.6, 2, .4, 15), yaw=s(8, 1, 1.2), roll=s(3, 1, 2.4), hd=s(1.5, 2, 1, -12), hy=s(-6, 1, 1.2), **legs(L, 4.4, 2.4), wf=lambda t: .7, rh=lambda t: R0 + [-.5, .6 + s(.4, 2, .4)(t), s(1.6, 1, 1.5, 3.4)(t)], lh=lambda t: L0 + [-1.6, 1.4 + s(.4, 2, .4)(t), s(1.6, 1, 1.5 + math.pi, 5.2)(t)], axe=lambda t: aim((.72, -.45, .5 + .06 * s(1)(t)), (-.3, .35, .9)), more=both(P, sh(lambda t: laim((-.62, -.5, .58 - .06 * s(1)(t)), (.4, .3, .8)), True), flutter(A, RB, L, True, 11, 1, 24), mists(M, L, True, 1.4), fx)))
    # ---- 体を右へ巻いて溜め (0.10 - 0.18)、双剣を広げてひと回りしながら斬る (0.30 秒に正面)
    E, h = .60, .30; spin = T((0, 0), (.08, -30), (.17, -52), (.2, -48), (h, 100, 'hit'), (.38, 236), (.46, 330), (.54, 360), (E, 360)); kp = keep(E, .1, .14)
    X, Y, Zz = np.eye(3); flat_ = np.stack([X, -Zz, Y], 1)
    def whirl(t, o, v):
        turnall(o, ry(num(spin(t))), (0, 0, 0)); k = ease(.21, .27, t) * (1 - ease(.4, .5, t))
        if k > .02:
            for b, a, y, q in (('fx_slash', 0, 15.6, 1.), ('fx_slash_b', 180, 13., 1.)): fxset(M, o, b, ry(a + 4) @ rx(-4) @ flat_ @ rz(-22 * (1 - ease(.21, h, t)) + 12 * ease(h, .5, t)), (0, y, 0), np.array([6, 6, 3.6 * max(.2, k)]) * q)
    out.append(K.clip('attack', E, wf=lambda t: 0, bl=lambda t: .5, py=T((0, 0), (.12, -2.2), (.18, -2.4), (h, .3, 'hit'), (.42, 0), (E, 0)), lean=T((0, 0), (.14, 12), (h, 4, 'hit'), (.44, 3), (E, 0)), yaw=T((0, 0), (.16, -16), (h, 14, 'hit'), (.44, 16), (E, 0)), roll=T((0, 0), (.16, 4), (h, -5, 'hit'), (.42, -4), (E, 0)), hd=T((0, 0), (.16, -8), (h, 0), (E, 0)), hy=T((0, 0), (.16, 30), (h, -18), (.44, -10), (E, 0)),
        fr=T((0, 0), (.18, 0), (h, 2), (E, 0)), fl=T((0, 0), (.18, 0), (h, -1.5), (.4, -2.6), (E, 0)), ll=lambda t: 4.5 * bump(.18, .27, .38, .5, t), sl=lambda t: 1.5 * bump(.18, .27, .38, .5, t), tr=lambda t: 20 * bump(.2, h, .4, .52, t), lr=lambda t: .4 * bump(.2, h, .4, .52, t),
        rh=P3((0, R0), (.1, (6.5, 13, -9)), (.17, (2.5, 13, -10)), (.23, (12, 15, -5)), (h, (13.6, 16, -.5), 'hit'), (.44, (13.4, 16, 0)), (E, R0)), rp=pole(K, 'right', (.6, -1, .3), E), lh=P3((0, L0), (.1, (-4, 15, -9)), (.17, (-1, 16, -9.5)), (.23, (-11, 14, -3)), (h, (-13.4, 13.4, 1), 'hit'), (.44, (-13.2, 13.4, 1)), (E, L0)), lp=pole(K, 'left', (-.6, -1, .3), E),
        axe=QT((0, B0), (.1, aim((-.1, -.3, -1))), (.17, aim((-.75, -.2, -.6))), (.23, aim((.85, -.1, -.5))), (h, aim((1, .02, .06)), 'hit'), (.44, aim((1, 0, .1))), (E, B0)), more=both(P, sh(QT((0, S0), (.1, laim((.2, .1, -1), (0, -1, 0))), (.17, laim((.85, .1, -.5), (0, -1, 0))), (.23, laim((-.85, -.1, .4), (0, -1, 0))), (h, laim((-1, -.05, -.06), (0, -1, 0)), 'hit'), (.44, laim((-1, 0, -.1), (0, -1, 0))), (E, S0))), flutter(A, RB, E, False, 12, 1, lambda t: 26 * bump(.16, h, .44, E, t)), mists(M, E, False, 1.), whirl, fx)))
    # ---- 両袖で顔を隠して身を縮め (0.20 秒)、回りながら霧にほどけて消える (0.40 秒)。以後は消えたまま
    E, h = .80, .40; bye = lambda t: 1 - ease(.16, h - .01, t) ** 1.6; body = ['body', 'right_leg', 'left_leg', 'mist_1', 'mist_2']; hands = lambda k: k
    out.append(K.clip('fade', E, bl=lambda t: .5, py=T((0, 0), (.2, -2.6), (h, 1), (E, 1)), lean=T((0, 0), (.2, 14), (h, 6), (E, 6)), yaw=T((0, 0), (.16, -14), (h, 40), (E, 40)), hd=T((0, 0), (.18, -14), (E, -14)), rh=P3((0, R0), (.17, (3.5, 21, -9)), (h, (1.5, 21.5, -9)), (E, (1.5, 21.5, -9))), rp=lambda t: K.arm['right']['pole'] * (1 - ease(0, .15, t)) + unit((1, -.5, 0)) * ease(0, .15, t), lh=P3((0, L0), (.17, (-3, 18.5, -9.5)), (h, (-1.5, 19, -9.5)), (E, (-1.5, 19, -9.5))), lp=lambda t: K.arm['left']['pole'] * (1 - ease(0, .15, t)) + unit((-1, -.5, 0)) * ease(0, .15, t),
        axe=QT((0, B0), (.17, aim((-.75, .65, .05))), (h, aim((-.8, .6, .1))), (E, aim((-.8, .6, .1)))), more=both(P, sh(QT((0, S0), (.17, laim((.75, .65, .05))), (h, laim((.8, .6, .1))), (E, laim((.8, .6, .1))))), flutter(A, RB, E, False, 14, 1, lambda t: -14 * bump(0, .2, .3, E, t)), mists(M, E, False, 1, lambda t: 260 * ease(0, h + .1, t)), vanish(M, body, bye), veilout(M, ('fx_mist_1', 'fx_mist_2', 'fx_mist_3'), (0, 12, 0), .14, .8, 5.2, 9, 8), fx)))
    hurts(K, out, .38, both(P, sh(QT((0, S0), (.1, rx(-14) @ S0), (.38, S0))), flutter(A, RB, .38, False, 12, 1), mists(M, .38, False), fx), .7, (.4, 1.6, 1), (-1.2, 2, 1))
    a = done(K, M, out, {}, 'sword_right'); print('   attack の届く所', [round(float(-(p[:, 2] - np.abs(q[:, :, 2]).sum(1)).min() / 16), 2) for t in (.27, .30, .33) for p, q in [A.rig.fast(A.rig.world(pose_at(ANIMS['attack'][1], t)), ['sword_right'])]]); return a

def archer_fx(M): Z.burst_(M, 'fx_flash', (0, 15.5, 0), 3, [(math.sin(1.05 * k) * 3, math.cos(1.05 * k) * 3, 0, 1.5, 4, 1) for k in range(6)])
def nockstring(M, K, b, names):
    G = np.array(M.bones[b]['origin'], float); N0 = np.array(M.bones['arrow']['origin'], float) - G; TP = {n: np.array(M.bones[n]['origin'], float) - G for n in names}
    def bow(nock, arrow=lambda t: 1):
        def f(t, o, v):
            n = np.asarray(nock(t), float)
            for k, p in TP.items(): d0, d = N0 - p, n - p; o[k] = (turn(unit(d0), unit(d)) @ K.A.local(k), None, np.array([1, np.linalg.norm(d) / np.linalg.norm(d0), 1]))
            o['arrow'] = (I3, n - N0, ONE * max(0., num(arrow(t))))
        return f
    return N0, bow, float(list(TP.values())[0][2])
def archer(M):
    K = kin(M, 'bow', ((0, 1, 0), (0, 0, -1)), main='left', hang=dict(cloth_front=('front', .5), cloth_back=('back', .6), cloth_right=('side', .4), cloth_left=('side', .4), quiver=('free', .3))); K.FOOT = (3.5, 1.8); A = K.A; Q, R = K.arm['left']['hand'], K.arm['right']['hand']; B0 = K.AX; aim = lambda d, e=(0, 0, -1): A.aim('bow', d, e); out = Out(); fx = hide(M); N0, bow, sz = nockstring(M, K, 'bow', ('string_top', 'string_low')); H0 = B0.T @ (R - Q); gr = lambda nk: lambda t: np.asarray(nk(t)) + (H0 - N0); LP_ = [b for b in M.bones if b.startswith('lamp_')]; one = lambda t: 1; g0 = lambda t: H0
    lit_ = lambda L, loop, a=1., bo=None: both(hung(K, LP_, L, loop, a), fire(K, ['flame_bow', 'flame_arrow'], L, loop, 4 if L > 1.5 else 3, .14, bo))
    L = 2.6; w = lambda *a, **k: wave(L, *a, **k); br = lambda t: sn(t, L)
    out.append(K.clip('idle', L, True, wl=one, grip=g0, bl=lambda t: .4, py=lambda t: -.5 + .3 * br(t), lean=lambda t: 4 - 1.4 * br(t), roll=w(.8, ph=1), hd=lambda t: -3 + 2 * br(t - .2), hy=lambda t: 4 + 9 * sn(t, L, 1, 2.2), rh=lambda t: Q + [0, .35 * br(t) + 1.4, 0], axe=lambda t: rx(1.5 * br(t - .3)) @ B0, more=both(bow(lambda t: N0), lit_(L, True), fx)))
    L = 1.0; s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('walk', L, True, wl=one, grip=g0, bl=lambda t: .5, py=lambda t: -.8 + .45 * math.cos(4 * math.pi * t / L + .8), px=s(.5, 1, 2.2), lean=s(1.5, 2, .4, 10), yaw=s(5, 1, 1.2), roll=s(3, 1, 2.4), hd=s(1.5, 2, 1, -8), hy=s(-4, 1, 1.2), **legs(L, 3.8, 2.), rh=lambda t: Q + [0, 2 + s(.35, 2, .4)(t), s(.4, 1, 1.5)(t)], axe=lambda t: rz(s(2.5, 1, 1)(t)) @ B0, more=both(bow(lambda t: N0), lit_(L, True, 1.6), fx)))
    # ---- 弓の火に矢じりを寄せて火を移し (0.15 - 0.42)、横向きに引き絞って (0.62 - 0.85)、放つ (0.90 秒)
    E, h = 1.30, .90; FULL = np.array([0, 0, 10.2]); ST = np.array([0, 0, sz]); nk = P3((0, N0), (.16, N0), (.3, N0 + [0, .5, .5]), (.4, N0 + [0, .3, .2]), (.5, N0), (.66, FULL), (.72, FULL), (h, FULL + [0, 0, .3]), (h + .02, ST, 'lin'), (h + .05, ST), (1.05, ST), (1.24, N0), (E, N0)); arr = lambda t: 1 - (h <= t < 1.0) - ((1 - ease(1.0, 1.2, t)) if t >= 1.0 else 0); AM = aim((.5, .87, 0)); k = lambda t: ease(.3, .55, t) * (1 - ease(1.02, 1.28, t)); LG = np.array([6.5, 19, 5.])
    boost = lambda t: 1 + .3 * ease(.3, .44, t) * (1 - ease(1.02, 1.28, t)) + .25 * bump(.3, .4, .46, .6, t)
    out.append(K.clip('shoot', E, bl=lambda t: .5, py=T((0, 0), (.3, -1.2), (.62, -.4), (h, -.4), (h + .06, -.8), (E, 0)), pz=T((0, 0), (h, 0), (h + .05, 1.), (E, 0)), yaw=T((0, 0), (.3, 8), (.62, -58), (h, -60), (h + .05, -64), (1.02, -52), (E, 0)), lean=T((0, 0), (.3, 4), (.62, 0), (h, -2), (h + .05, -6), (E, 0)), hy=T((0, 0), (.3, 12), (.62, 56), (h, 58), (1.02, 48), (E, 0)), hd=T((0, 0), (.3, 4), (.62, -1), (h, -1), (h + .05, 4), (E, 0)), hw=k, wf=k,
        fl=T((0, 0), (.4, 0), (.6, -3), (1.04, -3), (1.26, 0), (E, 0)), ll=lambda t: 1.6 * bump(.4, .47, .53, .6, t) + .8 * bump(1.04, 1.12, 1.18, 1.26, t), fr=T((0, 0), (.42, 0), (.62, 2.4), (1.06, 2.4), (1.27, 0), (E, 0)), lr=lambda t: 1. * bump(.42, .5, .55, .62, t) + .8 * bump(1.06, 1.14, 1.2, 1.27, t), fxr=T((0, 0), (.42, 0), (.62, -34), (1.06, -34), (1.27, 0), (E, 0)),
        rh=P3((0, Q), (.3, Q + [1.5, 1.6, -1.5]), (.42, Q + [2, 1.6, -1.5]), (.62, (3.8, 18, -11.8)), (h, (3.8, 18, -11.8)), (h + .04, (3.6, 18.2, -11.4)), (1.02, (2.5, 17.5, -11.5)), (E, Q)), axe=QT((0, B0), (.36, rx(-8) @ B0), (.62, AM), (h, AM), (h + .04, aim((.5, .87, .16), (0, .16, -1))), (1.04, aim((.4, .9, -.1), (0, -.1, -1))), (E, B0)), rp=pole(K, 'left', (-.6, -1, -.2), E), lp=pole(K, 'right', (.9, .15, .7), E),
        lh=P3((0, R), (h, LG), (h + .06, LG + [2, .3, 2.5]), (1.05, (6, 17, 0)), (E, R)), wl=lambda t: 1 - bump(h, h + .02, 1.05, 1.24, t), grip=gr(nk), more=both(bow(nk, arr), lit_(E, False, 1.4, boost), poof(M, 'fx_flash', (3.8, 18, -17), 1.9, h, .18), fx)))
    hurts(K, out, .42, both(bow(lambda t: N0), lit_(.42, False, 2.2), fx), .7, P3((0, Q), (.1, Q + [-.3, 1.2, .8]), (.42, Q)), P3((0, R), (.42, R)), wl=one, grip=g0, axe=QT((0, B0), (.1, rz(7) @ B0), (.42, B0)))
    return done(K, M, out, {}, 'bow')

def weaver_fx(M):
    silk(M, 'fx_silk_1', (0, 16.5, 0), 3, 3); silk(M, 'fx_silk_2', (0, 16, 0), 2, 3); silk(M, 'fx_silk_3', (0, 17, 0), 2, 3); Z.glowring(M, 'fx_ring', (0, 16.5, 0), 1.7, 6, 2, 1, Z.LV[1:]); M.bone('fx_web', 'root', (0, 9.75, 0)); rays = [[(0, 0), (math.cos(a) * 3.2, math.sin(a) * 3.2)] for a in np.arange(0, 6.28, .785)]
    def web(q):
        if q.face not in ('up', 'down'): return None
        r = math.hypot(q.x, q.z); a = math.atan2(q.z, q.x) % (math.pi / 4) - math.pi / 8; rr = r * math.cos(a) / math.cos(math.pi / 8); return Z.glowc(4.6 - r * .3) if any(near2(L, q.x, q.z) < .2 for L in rays) or min(abs(rr - k) for k in (1.5, 2.95)) < .24 else None
    M.C('fx_web', 'web_f', (-3.25, 9.5, -3.25), (3.25, 10, 3.25), Z.cut(web))
near2 = lambda L, x, y: Z.near(L, x, y)
def weaver(M):
    K = kin(M, 'spool', ((0, 1, 0), (0, 0, 1)), hang=dict(cloth_front=('front', .7), cloth_back=('back', .7), cloth_right=('side', .5), cloth_left=('side', .5))); K.FOOT = (2.8, 1.5); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; B0 = K.AX; out = Out(); fx = hide(M); a0, b0, mi = M.att; pt = {b: np.array(M.bones[b]['origin'], float) + (p - A.W0[b][1]) for b, p in (('spool', a0), ('distaff', b0))}; SAG = mi - (a0 + b0) / 2; LN = [float(np.linalg.norm(mi - p)) for p in (a0, b0)]; HANDL = np.array(M.bones['distaff']['origin'], float); D0 = float(np.linalg.norm(a0 - b0))
    def thread(sag=lambda t: 1.):
        """糸巻きと左手をつなぐ、たるんだ金の糸"""
        def f(t, o, v):
            p, q = tip_at(K, o, 'spool', pt['spool']), tip_at(K, o, 'distaff', pt['distaff']); d = float(np.linalg.norm(q - p)); m = (p + q) / 2 + SAG * num(sag(t)) * min(1.3, D0 / max(8., d))
            for n, e, l in ((1, p, LN[0]), (2, q, LN[1])): b = f'line_{n}'; u = m - e; o[b] = (turn(A.W0[b][0] @ np.array([0, 1., 0]), unit(u)) @ A.W0[b][0], e - np.array(M.bones[b]['origin']), np.array([1, float(np.linalg.norm(u)) / l, 1]))
        return f
    def spid(L, loop, a=1., spread=0., curl=0., lift=0., n=1):
        """背の蜘蛛の脚。spread: 外へ開く  curl: 先を内へ曲げる  lift: 前へ倒す"""
        g = lambda f, t: num(f(t)) if callable(f) else f
        def f(t, o, v):
            e = env(t, L, loop) * a
            for m, b in enumerate(('spider_up', 'spider_low')):
                for s, q in ((1, 'right'), (-1, 'left')):
                    p = 1.3 * m + .9 * (s > 0); o[f'{q}_{b}_1'] = (rz(-s * (g(spread, t) * (1 - .4 * m) + 2.5 * e * sn(t, L, n, p))) @ rx(-g(lift, t) + 2.5 * e * sn(t, L, n, p + 1)), None, None); o[f'{q}_{b}_2'] = (rz(-s * (g(curl, t) * .5 + 4 * e * sn(t, L, n, p - .8))), None, None); o[f'{q}_{b}_3'] = (rz(-s * (g(curl, t) + 6 * e * sn(t, L, n, p - 1.6))) @ rx(4 * e * sn(t, L, n * 2, p)), None, None)
        return f
    def webs(t, o, v):
        """足元の網は床に立ったまま、体の横ずれにだけついていく"""
        for n in ('right', 'left'): o[f'{n}_web'] = (None, np.array(o['body'][1], float) * [1, 0, 1], None)
    roll_ = lambda f: lambda t, o, v: o.__setitem__('reel', (rx(num(f(t))), None, None)); base = lambda L, loop, g=1., **k: both(lambda t, o, v: pads(K, o, .3), hung(K, ['spool', 'distaff', 'threads'], L, loop, g), webs, spid(L, loop, **k))
    L = 2.8; w = lambda *a, **k: wave(L, *a, **k); br = lambda t: sn(t, L)
    out.append(K.clip('idle', L, True, bl=lambda t: .4, py=lambda t: -.4 + .3 * br(t), lean=lambda t: 4 - 1.5 * br(t), roll=w(.9, ph=1), hd=lambda t: -3 + 2 * br(t - .2), hy=w(9, ph=2.2), hr=w(3, ph=.6), rh=lambda t: R0 + [0, .4 * br(t) + .3, 0], lh=lambda t: L0 + [-.2 * br(t), .7 * br(t - .3) + .6, 0], axe=lambda t: B0, more=both(base(L, True, .7), thread(), fx)))
    L = 1.1; s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('walk', L, True, bl=lambda t: .5, py=lambda t: -.6 + .35 * math.cos(4 * math.pi * t / L + .8), px=s(.4, 1, 2.2), lean=s(1.5, 2, .4, 9), yaw=s(5, 1, 1.2), roll=s(2.5, 1, 2.4), hd=s(1.5, 2, 1, -7), hy=s(-4, 1, 1.2), **legs(L, 2.8, 1.4), rh=lambda t: R0 + [.2, .8 + s(.4, 2, .4)(t), s(.6, 1, 1.5)(t)], lh=lambda t: L0 + [0, .8 + s(.4, 2, .4)(t), s(.8, 1, 1.5 + math.pi)(t)], axe=lambda t: B0, more=both(base(L, True, 1.2, a=1.3, lift=-6), thread(), fx)))
    # ---- 左手で糸をすくい上げ (0.20 秒)、前へふわりと掛ける (0.40 秒)。背の脚も大きく開く
    E, h = 1.0, .40; tip = lambda t, o: tip_at(K, o, 'distaff', HANDL + [0, 1, 0])
    def aura(t, o, v):
        if h - .02 < t < .95: u = (t - h + .02) / (.97 - h); q = 1 - (1 - u) ** 2; fxset(M, o, 'fx_ring', ry(60 * u), (0, 3 + 8 * u, 0), np.array([3.6 + 4.2 * q, 2.6 * (1 - u ** 3), 3.6 + 4.2 * q]))
    out.append(K.clip('heal', E, bl=lambda t: .5, wf=lambda t: 0, py=T((0, 0), (.18, -1.6), (h, .4, 'hit'), (.68, .3), (E, 0)), lean=T((0, 0), (.18, 13), (h, -4, 'hit'), (.66, -2), (E, 0)), yaw=T((0, 0), (.18, 14), (h, -12, 'hit'), (.68, -12), (E, 0)), hd=T((0, 0), (.18, -10), (h, 8), (.66, 6), (E, 0)), rh=P3((0, R0), (.18, R0 + [0, .8, .5]), (h, R0 + [1.2, 1.8, 0]), (.68, R0 + [1.2, 1.6, 0]), (E, R0)), lh=P3((0, L0), (.18, (-6.5, 11.5, -7.5)), (.3, (-6, 18, -9)), (h, (-6.5, 21.5, -8.5), 'hit'), (.68, (-6.8, 21, -8.3)), (E, L0)), lp=pole(K, 'left', (-1, -.6, .2), E), axe=lambda t: B0,
        more=both(base(E, False, 2.4, a=1.4, spread=T((0, 0), (.18, -6), (h, 17, 'hit'), (.68, 14), (E, 0)), curl=T((0, 0), (.18, 14), (h, -26, 'hit'), (.68, -20), (E, 0))), roll_(lambda t: 360 * ease(.1, .8, t)), thread(lambda t: 1 - .4 * bump(.2, h, .6, .95, t)), aura, *[shoot_silk(M, f'fx_silk_{k + 1}', tip, lambda t, k=k: np.array([(k - 1) * 8 - 4, 17 + 3 * (k == 0) + 5 * math.sin(3 * ease(h, .9, t)), -27 - 2 * k]), .3 + .02 * k, h + .04, .8, 1.) for k in range(3)], fx)))
    # ---- 糸巻きを回して糸を繰り出しながら左手を振りかぶり (0.50 - 0.78)、床へ投げつける (0.90 秒)
    E, h = 1.40, .90; FLR = np.array([-1, .8, -26.])
    def floor_(t, o, v):
        if h < t < 1.36: u = (t - h) / .46; fxset(M, o, 'fx_web', ry(20 * u), FLR, np.array([1, .6, 1]) * (3 * ease(0, .3, u)) * (1 - u ** 5))
    out.append(K.clip('weave', E, bl=lambda t: .5, wf=lambda t: 0, hl=lambda t: keep(E, .2, .3)(t), py=T((0, 0), (.3, -1), (.6, .2), (.78, .4), (h, -1.5, 'hit'), (1.12, -1.4), (E, 0)), pz=T((0, 0), (.78, 1.6), (h, -1.6, 'hit'), (1.12, -1.4), (E, 0)), lean=T((0, 0), (.5, -7), (.78, -10), (h, 22, 'hit'), (1.1, 20), (E, 0)), yaw=T((0, 0), (.5, 24), (.78, 30), (h, -20, 'hit'), (1.1, -18), (E, 0)), hd=T((0, 0), (.5, 6), (.78, 8), (h, -12), (1.1, -10), (E, 0)), hy=T((0, 0), (.5, -22), (.78, -28), (h, 16), (1.1, 14), (E, 0)), fr=T((0, 0), (.6, 0), (.86, -3.4), (1.12, -3.4), (1.32, 0), (E, 0)), lr=lambda t: 1.4 * bump(.6, .7, .78, .86, t) + .8 * bump(1.12, 1.2, 1.25, 1.32, t),
        rh=P3((0, R0), (.4, R0 + [.6, 2., -1]), (.78, R0 + [.8, 2.4, -1]), (h, R0 + [1.4, 3, 2]), (1.12, R0 + [1.4, 3, 2]), (E, R0)), lh=P3((0, L0), (.25, (-11, 15, -5)), (.5, (-10, 22, 2)), (.78, (-9, 23.5, 3.5)), (.84, (-7.5, 23, -8)), (h, (-3.5, 14, -13), 'hit'), (1.12, (-3.2, 13.5, -13)), (E, L0)), lp=pole(K, 'left', (-1, -.3, .3), E), axe=lambda t: B0,
        more=both(base(E, False, 2.6, a=1.4, spread=T((0, 0), (.5, 12), (.78, 16), (h, 3, 'hit'), (1.12, 3), (E, 0)), curl=T((0, 0), (.78, -22), (h, 24, 'hit'), (1.12, 18), (E, 0)), lift=T((0, 0), (.78, -12), (h, 4, 'hit'), (1.12, 3), (E, 0))), roll_(lambda t: -1080 * ease(.1, 1.1, t)), thread(lambda t: 1 - .75 * ease(.2, .7, t) * (1 - ease(1.1, 1.35, t))), floor_, *[shoot_silk(M, f'fx_silk_{k + 1}', tip, lambda t, k=k: FLR + [(k - 1) * 7, 0, 3 * (k == 1)], h - .05, h + .03 + .02 * k, 1.28, 1.2) for k in range(3)], fx)))
    hurts(K, out, .42, both(base(.42, False, 2.4, a=1.4, spread=T((0, 0), (.09, 14), (.24, -4), (.42, 0)), curl=T((0, 0), (.09, 24), (.42, 0))), thread(), fx), .7, (.6, 1.6, .8), (-1, 1.6, 1))
    return done(K, M, out, {}, 'spool')

def fire_fx(M):
    for k in range(3): M.bone(f'fx_burst_{k + 1}', 'root', (0, 4.5, 0)); ember.fire(M, f'fx_burst_{k + 1}', f'burst{k + 1}', (0, 4.5, 0), 3, 3.5, 5 + 3 * k, None, None, 0)
    Z.glowring(M, 'fx_ring', (0, 6.5, 0), 1.6, 6, 2, 1, Z.LV[2:])
def strayfire(M):
    A = Actor(M, base='body'); A.B = M.bones; out = []; SH_ = [b for b in M.bones if b.startswith('shard_')]; SO = {b: np.array(M.bones[b]['origin'], float) for b in SH_}; PN = dict(north=(0, 0, -1), south=(0, 0, 1), east=(1, 0, 0), west=(-1, 0, 0)); LB_, FM, FB = A.local('body'), A.local('flame'), A.local('flame_b'); BO = np.array(M.bones['body']['origin'], float)
    def base(t, o, L, loop, pos=(0, 0, 0), pitch=0., roll=0., yaw=0., size=1., flame=1., push=0., orb=1., n=4, gone=0., ham=0., trail=0.):
        """push: 外板が外へ離れる距離  gone: 飛び散って消える割合"""
        e = env(t, L, loop); k = 1 - gone; pos = np.array(pos, float); o['root'] = (I3, None, None); o['body'] = (ry(yaw) @ rx(-pitch) @ rz(roll) @ LB_, pos, ONE * size); o['roof'] = (rz(25 * gone + 2 * e * sn(t, L, 2)), np.array([0, push * 1.3 + 14 * gone, 0]), ONE * max(0., k)); o['base'] = (rx(-30 * gone), np.array([0, -push - 2 * gone, 0]), ONE * max(0., k)); o['handle'] = (rx(ham + 9 * e * sn(t, L, 1, -.7)), None, None)
        for m, d in PN.items(): d = np.array(d, float); o[f'pane_{m}'] = (rot((50 * d[2] * gone, 40 * gone, -50 * d[0] * gone)), d * (push + 15 * gone) + [0, 4 * gone, 0], ONE * max(0., k))
        o['core'] = (ry(8 * e * sn(t, L, 2)), None, ONE * max(0., k) * (1 + .05 * e * sn(t, L, n))); g = flame * (1 + .1 * e * sn(t, L, n, 1)); o['flame'] = (rx(-trail) @ FM @ rz(7 * e * sn(t, L, n // 2, .4)) @ ry(12 * e * sn(t, L, n // 2)), None, np.array([1 + .06 * e * sn(t, L, n), g * (1 + .08 * e * sn(t, L, n + 1 if loop else n, 2)), 1 + .06 * e * sn(t, L, n)])); o['flame_b'] = (FB @ rz(9 * e * sn(t, L, n // 2, 2)), None, np.array([1, g * (1 + .14 * e * sn(t, L, n, 3)), 1]))
        for i, b in enumerate(SH_): p = SO[b] - BO; th = 14 * e * sn(t, L, 1, 1.1 * i); q = ry(th) @ (p * orb); o[b] = (A.local(b) @ ry(40 * e * sn(t, L, 1, i)) @ rx(30 * e * sn(t, L, 1, i + 1)), q - p + pos * .8 + [0, 1.1 * e * sn(t, L, 1, 1.9 * i), 0], ONE * max(0., k))
        u = t / L if loop else .5; o['smoke'] = (ry(20 * e * sn(t, L)), pos * .6 + np.array([.4 * e * sn(t, L), .8 * e * sn(t, L, 1, 1), 0]), ONE * max(0., k) * (1 + .12 * e * sn(t, L, 1, 2)))
        for b in ('fx_burst_1', 'fx_burst_2', 'fx_burst_3', 'fx_ring'): o.setdefault(b, (I3, np.zeros(3), ONE * 0.))
    L = 2.0; out.append(Free(A, 'idle', L, True, lambda t, o: base(t, o, L, True, (.5 * sn(t, L, 1, 1), 1.2 + 1. * sn(t, L), 0), 3 * sn(t, L, 1, 1), 5 * sn(t, L, 1, 2), 6 * sn(t, L, 1, .4))))
    L2 = .8; out.append(Free(A, 'walk', L2, True, lambda t, o: base(t, o, L2, True, (.6 * sn(t, L2, 1, 1), 2 + .8 * sn(t, L2), 0), 14 + 3 * sn(t, L2, 1, 1), 8 * sn(t, L2, 1, 2), 5 * sn(t, L2, 1, .4), flame=1.1, ham=16, trail=22)))
    # ---- 明滅しながら4回ふくらみ (0.20 - 0.90)、弾けて消える (1.00 秒)
    E, h = 1.20, 1.00
    def burst(t, o):
        g = ease(.05, .95, t) ** 1.4; p = .5 - .5 * math.cos(2 * math.pi * (1.2 * t + 3.2 * t * t)) if t < h else 1.; sh = .55 * g * math.sin(88 * t) * (1 - ease(h, h + .03, t)); go = ease(h, 1.17, t) ** .8 if t > h else 0.; size = 1 + .42 * g * (.35 + .65 * p) + .25 * ease(.94, h, t)
        base(t, o, E, False, (sh, 6 * g, .5 * sh), 6 * g * math.sin(60 * t) * .3, 5 * sh, 0, size * (1 - ease(h + .02, 1.17, t) ** 2), (1 + .8 * g * p) * (1 - go), 1.1 * g * p, 1 + .25 * g * p + 1.2 * go, 6, go)
        if h - .03 < t < E: u = (t - h + .03) / (E - h + .03); [fxset(M, o, f'fx_burst_{k + 1}', ry(120 * k + 25 * u) @ rx(-34 - 14 * u), (2.5 * math.sin(2.094 * k), 9 + 2 * u, 2.5 * math.cos(2.094 * k)), np.array([1, .75 + .35 * u, 1]) * 5 * (.35 + .75 * (1 - (1 - u) ** 2)) * (1 - u ** 4)) for k in range(3)]; fxset(M, o, 'fx_ring', ry(80 * u), (0, 12, 0), np.array([3 + 15 * u, 3 * (1 - u ** 2), 3 + 15 * u]))
    out.append(Free(A, 'burst', E, False, burst))
    E2 = .40; z = P3((0, (0, 0, 0)), (.09, (.8, 1.6, 2.8)), (.22, (0, .4, .6)), (E2, (0, 0, 0))); q = T((0, 0), (.08, -22), (.22, 7), (E2, 0)); r = T((0, 0), (.08, 17), (.22, -8), (E2, 0)); pu = T((0, 0), (.08, 1.1), (.2, .1), (E2, 0)); fl = T((0, 1), (.08, .55), (.22, 1.2), (E2, 1)); out.append(Free(A, 'hurt', E2, False, lambda t, o: base(t, o, E2, False, z(t), num(q(t)), num(r(t)), 0, 1, num(fl(t)), num(pu(t)))))
    return make(M, out, (2, .1, .03), (.6, .8))
