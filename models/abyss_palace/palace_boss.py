"""灯喰らいの動き。両手は世界基準で置き、闇の衣の袖は腕の骨を毎コマなぞる"""
from pal_move import *
from cath_boss import keys
from palace import ramp
ONLY = [x for x in os.environ.get('CLIP', '').split(',') if x]                              # 確認用: 指定した動きだけ組む
SW = [(f'{n}_{b}', f'shroud_{k}') for n, b, k in (('right', 'arm', 1), ('left', 'arm', 2), ('right', 'forearm', 3), ('left', 'forearm', 4))]
def eater_fx(M):
    Z.emcut(M, (0, 30, 0), 60, 14, 7, n=12, span=140); Z.fxsparks(M, 'fx_impact', (0, 30, 0), 12, 3, 5, 2); Z.fxglow(M, 'fx_burst', (0, 33, 0), 41, 5, 7, 14)
    M.bone('fx_pool', 'root', (0, 1, 0)); c = V(0, 1, 0)
    def pool(q):
        if q.face not in ('up', 'down'): return None
        r = math.hypot(q.x, q.z) + 1.8 * math.sin(5 * math.atan2(q.x, q.z)) + 1.2 * math.sin(11 * math.atan2(q.x, q.z)); return None if r > 13 else ramp(Z.SB, 1.6 + 1.4 * (r > 11.5) + .8 * rnd(q.i // 3, q.j // 3))
    M.C('fx_pool', 'fx_pl', c - [15, .25, 15], c + [15, .25, 15], Z.cut(pool))
    for k in range(3):                                                                           # 吸いこまれる光の筋: 口へ向かって縮む
        b = f'fx_pull_{k + 1}'; M.bone(b, 'root', (0, 33, 0)); p0 = V(0, 33, 0)
        for i in range(6):
            a = 60 * i + 20 * k; t = math.radians(a); L = 9 + 3 * (i % 2); p = p0 + [math.sin(t) * 13, math.cos(t) * 13, -16 - 4 * (i % 3)]; d = p0 - p; f = lambda q, p=p, L=L: None if q.face not in ('north', 'south') or abs(q.x - p[0]) > .75 * math.sin(math.pi * min(1, max(0, (q.y - p[1]) / L))) + .1 else Z.em(2.4 + 3.4 * (q.y - p[1]) / L)
            M.C(b, f'fx_pu{k + 1}_{i + 1}', p + [-.75, 0, -.25], p + [.75, L, .25], Z.cut(f), euler(Z.basis(unit(d), (0, 0, 1))), fl_(p))
    gather_fx(M); M.bone('fx_smoke', 'root', (0, 30, 0))
    for i in range(10): a = 36 * i; t = math.radians(a); w = 2 + (i % 3) * .75; p = V(math.sin(t) * 5, 30 + 1.5 * (i % 2), math.cos(t) * 5); M.C('fx_smoke', f'fx_sm{i + 1}', p - w, p + w, Z.shade(.6 + .3 * (i % 3)), (20 * (i % 3), a + 15, 25 * (i % 2)), fl_(p))
def gather_fx(M):
    """体に巻きつく闇の帯 (衣をまとい直す時)"""
    M.bone('fx_gather', 'root', (0, 33, 0))
    for i in range(14):
        a = 360 / 14 * i; h = 15 + 5 * (i % 3); y = 28 + 6 * (i % 4); f = lambda q, i=i, h=h: None if q.face not in ('north', 'south') or abs(q.y - (y0 := q_y[i])) > h * .5 * (1 - (abs(q.x) / 4.3) ** 1.4) * (.75 + .5 * rnd(q.i // 2, i)) else ramp(Z.SB, .8 + 1.5 * rnd(q.i // 2, i, 3) + (1.2 if abs(q.x) > 3.4 else 0))
        q_y[i] = y; M.C('fx_gather', f'fx_ga{i + 1}', (-4.25, y - h / 2, -21), (4.25, y + h / 2, -20.5), Z.cut(f), (0, a, 14 * (1 if i % 2 else -1)), (0, y, 0))
q_y = {}
def fl_(p): return [round(float(x), 3) for x in p]
def eater(M):
    K = kin(M, 'right_hand', ((0, 0, -1), (0, 1, 0)), hang=dict(cloth_front=('front', .5), cloth_right=('side', .5), cloth_left=('side', .5))); K.FOOT = (9, 6); A = K.A; W0 = A.W0; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; WR, WL = W0['right_hand'][0], W0['left_hand'][0]; out = Out(); hid = hide(M); one = lambda t: 1.
    # ---- 部品ごとの動き
    def sleeves(t, o, v):
        for a, b in SW: R, p = near_pose(A, o, a); put(A, o, b, R @ W0[a][0].T @ W0[b][0], p)
    CK = dict(mid=(['cloak_1', 'cloak_2', 'cloak_3'], 0, (20, 46, 86), (11.5, 10.5)), right=(['cloak_right1', 'cloak_right2'], 48, (14, 38), (12, 13)), left=(['cloak_left1', 'cloak_left2'], -48, (14, 38), (12, 13)))
    def cloak(L, loop, a=1., pull=lambda t: 0.):
        """外套: 床に着く角度を毎コマ解き、引きずって揺れる。pull: 後ろへ引かれる角度"""
        def f(t, o, v):
            e = env(t, L, loop) * a
            for i, (nm, (bs, yw, an, ln)) in enumerate(CK.items()):
                R, p = near_pose(A, o, 'body'); w = p + R @ (np.array(A.B[bs[0]]['origin'], float) - A.B['body']['origin']); fr = W0[bs[0]][1][1] - sum(l * math.cos(math.radians(x)) for l, x in zip(ln, an)); lo, hi = -min(an[:2]) - 4, 75.; pl = num(pull(t))
                g = lambda d: w[1] - sum(l * math.cos(math.radians(min(92, x + d))) for l, x in zip(ln, an)) - fr
                if g(pl) >= 0: d = pl
                else:
                    lo, hi = pl, 80.
                    for _ in range(24): m = (lo + hi) / 2; lo, hi = (m, hi) if g(m) < 0 else (lo, m)
                    d = hi
                Y = ry(v['yaw'] * v['bl']) @ ry(yw); pa = R
                for k, b in enumerate(bs):
                    x = min(92, an[k] + d) if k < 2 else 86 + (0 if g(d) < .5 else 0); X = Y @ rx(-x) @ rz((2.2 * k + 1.2) * e * sn(t, L, 1, -.8 * k + 1.3 * i)); o[b] = (pa.T @ X, None, None); pa = X
        return f
    def veil(L, loop, a=1., fl=lambda t: 0.):
        """闇の衣: 煙の房は波打ち、背の布は先ほど遅れて揺れる。fl: 外へ逆立つ角度"""
        dr = drape(K, ['shroud_6', 'shroud_7'], L, True, a if loop else 1., lambda t: num(fl(t)) * .5, .35); n = 1
        def f(t, o, v):
            dr(t, o, v); e = a if loop else 1 + (a - 1) * math.sin(math.pi * t / L) ** 2; q = num(fl(t))
            for k, s in ((8, 1), (9, -1), (10, 1), (11, -1)): o[f'shroud_{k}'] = (A.local(f'shroud_{k}') @ rx((-q * .5 if k < 10 else q * .4) + 3 * e * sn(t, L, 1, .9 * k)) @ rz(s * q * .4 + 2 * e * sn(t, L, 1, 1.7 * k)), None, None)
            for i, ch in enumerate(M.TND):
                for m, b in enumerate(ch): o[b] = (A.local(b) @ rx(-q * .3 + 8 * e * sn(t, L, 1, -.9 * m + 1.3 * i)) @ rz((9 + 3 * m) * e * sn(t, L, 1 if m < 2 else 1, -1.1 * m + 2.1 * i)), None, None)
        return f
    def belly(L, sp=1, pu=lambda t: 0.):
        """灯り: 星はゆっくり巡り、火はゆらぐ。belly_light そのものの大きさは動かさない"""
        def f(t, o, v): g = num(pu(t)); o['bl_stars'] = (rz(360 * sp * t / L if sp else 8 * sn(t, L)), None, ONE * (1 + .05 * sn(t, L, 2) + .3 * g)); o['bl_fires'] = (rz(3 * sn(t, L, 3)), None, V(1 + .05 * sn(t, L, 4), 1 + .12 * sn(t, L, 4, 1) + .4 * g, 1)); o['bl_glint'] = (rz(-360 * sp * t / L), None, ONE * (.9 + .16 * sn(t, L, 3) + .4 * g))
        return f
    jaws = lambda f: local(K, jaw_right=lambda t: (ry(-num(f(t))), None, None), jaw_left=lambda t: (ry(num(f(t))), None, None))
    def fingers(rg, lg, L, loop, tap=0.):
        def f(t, o, v):
            for n, g, s in (('right', rg, 0), ('left', lg, 2.)):
                c = num(g(t))
                for k in range(4): a = c * (1 if k < 3 else .8) + tap * max(0, sn(t, L, 2, -.7 * k + s)); b = f'{n}_f{k + 1}'; o[b] = (A.local(b) @ rx(-a), None, None); o[b + 'b'] = (A.local(b + 'b') @ rx(-a * .9), None, None)
        return f
    lefty = lambda f: held(K, 'left_hand', f, True)
    CH = dict(jw=5., rg=0., lg=0., sf=0., pull=0.)
    def act(name, E, a, b, *ks, loop=False, more=None, sp=0, pu=lambda t: 0., sw=1., wob=None, swp=None, **extra):
        """形の列から1つの動きを組む。lx: 左手の向き / jw: 腹の口 / rg lg: 指の握り / sf: 衣の逆立ち"""
        if ONLY and name not in ONLY: return
        fk = [(0, a), *ks, (E, b)]; ch = {}
        for n, d in CH.items(): ch[n] = T(*[(k[0], k[1].get(n, d) if k[0] in (0, E) else k[1][n], *k[2:]) for k in fk if k[0] in (0, E) or n in k[1]])
        lx = QT(*[(k[0], (A.aim('right_hand', *k[1]['lx']) if isinstance(k[1]['lx'], tuple) else k[1]['lx']) if 'lx' in k[1] else WL, *k[2:]) for k in fk if k[0] in (0, E) or 'lx' in k[1]]); strip = lambda d: {n: v for n, v in d.items() if n not in CH and n != 'lx'}
        rest = dict(hw=one, hl=one, rp=lambda t: K.arm['right']['pole'], lp=lambda t: K.arm['left']['pole']); kw = keys(K, E, strip(a), strip(b), *[(k[0], strip(k[1]), *k[2:]) for k in ks]); kw = {**rest, **kw, **extra}
        if wob: add(kw, **wob)
        jf = ch['jw'] if not (extra_j := getattr(act, 'jadd', None)) else (lambda t: num(ch['jw'](t)) + num(extra_j(t)))
        P = both(lambda t, o, v: pads(K, o, .22), hem(K), lefty(lx), jaws(jf), fingers(ch['rg'], ch['lg'], E, loop), cloak(E, True if 1 else loop, .7, ch['pull']), veil(E, loop, sw, ch['sf']), belly(E, sp, pu), local(K, mane=lambda t: (rx(3 * sn(t, E, 1, 1)), None, None), lock_right=lambda t: (rz(3 * sn(t, E, 1, 2)), None, None), lock_left=lambda t: (rz(3 * sn(t, E, 1, 3)), None, None)), sleeves, more, hid)
        out.append(swept(K, name, E, kw, P, *swp) if swp else K.clip(name, E, loop, more=P, **kw)); return kw
    # ---- 待機: 深い呼吸に合わせて腹の口がうすく開き、奥の灯りがもれる。長い指が床をなぞる
    L = 3.; br = lambda t: sn(t, L); act.jadd = lambda t: 6 * (.5 - .5 * math.cos(2 * math.pi * t / L)); s = lambda *a, **k: wave(L, *a, **k)
    z = lambda t: 1 - math.cos(2 * math.pi * t / L)
    act('idle', L, {}, {}, loop=True, sp=1, py=lambda t: -.5 * z(t), lean=lambda t: -1.2 * z(t), roll=lambda t: 1.1 * sn(t, L), hy=lambda t: 9 * sn(t, L), hd=lambda t: 1.6 * z(t), hr=lambda t: 5 * sn(t, L, 1), rh=lambda t: R0 + V(.5 * br(t), .5 * z(t), 1. * br(t)), lh=lambda t: L0 + V(.5 * br(t), .5 * z(t), -1. * br(t)))
    act.jadd = None
    # ---- 歩き: 長い腕を前脚のように使い、床をつかんで体を引きずる
    L = 1.4; s = lambda *a, **k: wave(L, *a, **k); hs = lambda p: (lambda t: num(swing(p, 7.5, L, .6)(t))); hl_ = lambda p: (lambda t: num(lift(p, 6., L, .6)(t)))
    act('walk', L, dict(jw=7), dict(jw=7), loop=True, sp=1, sw=1.6, more=None, py=lambda t: -1.6 + .9 * math.cos(4 * math.pi * t / L + .8), px=s(1.8, 1, 2.2), lean=s(2, 2, .4, 5), yaw=s(7, 1, 1.2), roll=s(5, 1, 2.4), hd=s(2.4, 2, 1, -4), hy=s(-6, 1, 1.2), hr=s(-4, 1, 2.2), **legs(L, 4.6, 2.6, toe=10), rh=lambda t: R0 + V(1.2, .4 + hl_(.5)(t), hs(.5)(t) - 3), lh=lambda t: L0 + V(-1.2, .4 + hl_(0)(t), hs(0)(t) - 3), axe=lambda t: rx(-4.5 * hl_(.5)(t)) @ WR)
    # ---- 右腕を後ろへ大きく引き (0.24 - 0.46)、踏みこんで長い爪で前を横になぐ (0.65 秒)
    E, h = 1.20, .65; up = (0, 1, 0)
    st = stride(E, .44, .62, .84, 1.06, 'l', 3.4, -10)
    act('attack', E, {}, {}, (.24, dict(py=-2, pz=2, lean=4, yaw=-18, roll=3, hy=14, rh=(33, 26, -2), axe=((.8, -.3, -.4), (.2, 1, .2)), lh=(-20, 12, -20), sf=6, rg=10)), (.46, dict(py=-1.6, pz=3.5, lean=0, yaw=-38, roll=5, hd=2, hy=32, rh=(36, 40, 20), axe=((.95, .2, .35), (-.2, 1, -.1)), lh=(-17, 14, -24), jw=14, sf=14, rg=16)), (h, dict(py=-4.5, pz=-5.5, lean=20, yaw=26, roll=-5, hd=-13, hy=-16, rh=(6, 22, -36), axe=((-.3, -.12, -1), (.92, .35, -.3)), lh=(-29, 18, 6), jw=2, sf=26, rg=-14), 'hit'), (.76, dict(py=-4.2, pz=-5.5, lean=19, yaw=38, roll=-6, hd=-11, hy=-24, rh=(-20, 21, -38), axe=((-1, -.1, -.45), (.35, .5, -.8)), lh=(-30, 18, 8), jw=2, sf=20, rg=-10)), (.94, dict(py=-2, pz=-4, lean=9, yaw=12, hy=-6, rh=(7, 19, -33), axe=((-.4, -.3, -1), (.3, 1, -.2)), lh=(-24, 14, -8), jw=6, sf=6, rg=0)), swp=('right_hand', H_(M, 'right_hand') + [0, 0, -14], h, 7, 60), **st)
    def boom(at, h_, k=1.):
        def f(t, o, v):
            if h_ - .01 < t < h_ + .38: u = (t - h_ + .01) / .39; fxset(M, o, 'fx_impact', ry(36 * u), at, V(1.6 + 2.6 * u, 2.4 * math.sin(math.pi * min(1, .32 + .6 * u)), 1.6 + 2.6 * u) * k * (1 - u ** 3))
        return f
    # ---- 両腕を振り上げて伸び上がり (0.40 - 0.92)、両の手のひらで床を叩く (1.10 秒)
    E, h = 1.80, 1.10; fw = ((0, -.05, -1), (0, 1, -.05))
    kw = act('slam', E, {}, {}, (.3, dict(py=-4, pz=2, lean=12, hd=-4, rh=(24, 12, -6), lh=(-24, 12, -6), axe=((.3, -.5, -1), up), lx=((-.3, -.5, -1), up), jw=0)), (.76, dict(py=1.5, pz=3.5, lean=-15, hd=8, rh=(23, 79, -8), lh=(-23, 79, -8), axe=((.2, .9, -.5), (0, .5, .9)), lx=((-.2, .9, -.5), (0, .5, .9)), jw=26, sf=10, rg=-10, lg=-10)), (.94, dict(py=2, pz=4.5, lean=-19, hd=11, rh=(20, 82, -2), lh=(-20, 82, -2), axe=((.1, 1, -.1), (0, .1, 1)), lx=((-.1, 1, -.1), (0, .1, 1)), jw=32, sf=14, rg=-10, lg=-10)), (h, dict(py=-9.5, pz=-7, lean=34, hd=-22, rh=(13, 3.2, -36), lh=(-13, 3.2, -36), axe=fw, lx=fw, jw=4, sf=34, rg=-9, lg=-9), 'hit'), (1.34, dict(py=-9, pz=-7, lean=32, hd=-20, rh=(13, 3.2, -36), lh=(-13, 3.2, -36), axe=fw, lx=fw, jw=8, sf=16, rg=-9, lg=-9)), (1.56, dict(py=-4, pz=-3, lean=14, hd=-6, rh=(18, 12, -24), lh=(-18, 12, -24), jw=6, sf=2, rg=0, lg=0)), more=boom(V(0, .5, -42), h, 1.5), wob=dict(py=lambda t: jolt(t, h, 1.), roll=lambda t: .6 * bump(.74, .84, .92, 1., t) * math.sin(48 * t)), sr=lambda t: 2. * bump(.1, .3, 1.45, 1.7, t), sl=lambda t: -2. * bump(.1, .3, 1.45, 1.7, t))
    # ---- 体を反らし、腹の口を大きく開いて吸いこむ (0.90 - 1.90)。2.00 秒に噛みしめる
    E = 2.40; suck = lambda t: ease(.78, .95, t) * (1 - ease(1.88, 1.97, t)); act.jadd = lambda t: 3.5 * suck(t) * math.sin(31 * t)
    def pull(t, o, v):
        q = suck(t)
        if q > .02:
            R, _ = near_pose(A, o, 'chest'); p = tip_at(K, o, 'chest', V(0, 33, -12))
            for k in range(3): u = ((t - .8) / .36 + k / 3) % 1; fxset(M, o, f'fx_pull_{k + 1}', R @ rz(70 * u), p, V(1, 1, 1) * q * (.12 + 1.75 * (1 - u) ** 1.2) * (1 if u > .12 else u / .12))
    act('devour', E, {}, {}, (.4, dict(py=-3.5, pz=2, lean=16, hd=-2, rh=(14, 26, -22), lh=(-14, 26, -22), axe=((-.6, .1, -.8), (.5, .8, 0)), lx=((.6, .1, -.8), (-.5, .8, 0)), jw=0, rg=14, lg=14)), (.9, dict(py=-1, pz=-1, lean=-11, hd=16, rh=(38, 38, -10), lh=(-38, 38, -10), axe=((.8, .2, -.7), (-.1, .9, .3)), lx=((-.8, .2, -.7), (.1, .9, .3)), jw=86, rg=-8, lg=-8, sf=-6)), (1.88, dict(py=-1.8, pz=-2.5, lean=-7, hd=13, rh=(36, 41, -14), lh=(-36, 41, -14), axe=((.75, .25, -.8), (-.1, .9, .3)), lx=((-.75, .25, -.8), (.1, .9, .3)), jw=92, rg=-4, lg=-4, sf=-14)), (2.0, dict(py=-4.6, pz=-5, lean=17, hd=-9, rh=(21, 24, -28), lh=(-21, 24, -28), axe=((-.7, -.1, -.8), (.3, .9, 0)), lx=((.7, -.1, -.8), (-.3, .9, 0)), jw=-1, rg=26, lg=26, sf=24), 'hit'), (2.14, dict(py=-4.2, pz=-4.6, lean=15, hd=-7, rh=(21, 23, -27), lh=(-21, 23, -27), axe=((-.7, -.2, -.8), (.3, .9, 0)), lx=((.7, -.2, -.8), (-.3, .9, 0)), jw=0, rg=20, lg=20, sf=8)), sp=2, pu=lambda t: .9 * suck(t), more=pull, sw=1., wob=dict(py=lambda t: jolt(t, 2., .6), roll=lambda t: .7 * suck(t) * math.sin(2 * math.pi * 5 * t), px=lambda t: .3 * suck(t) * math.sin(2 * math.pi * 7 * t)))
    act.jadd = None
    # ---- 四つんばいに身を沈め (0.30 - 0.58)、爪を伸ばして飛びかかる (0.80 秒)。前への移動はゲーム側
    E, h = 1.40, .80
    act('lunge', E, {}, {}, (.34, dict(py=-9.5, pz=6, lean=30, hd=-20, rh=(26, 4, -14), lh=(-26, 4, -14), axe=((.3, -.05, -1), up), lx=((-.3, -.05, -1), up), jw=0, rg=-8, lg=-8, sf=-4)), (.6, dict(py=-11, pz=8.5, lean=33, hd=-24, rh=(26, 4, -13), lh=(-26, 4, -13), axe=((.3, -.05, -1), up), lx=((-.3, -.05, -1), up), jw=0, rg=-8, lg=-8, sf=-8)), (h, dict(py=9, pz=-8, lean=40, hd=-27, rh=(11, 30, -49), lh=(-11, 33, -49), axe=((-.15, -.15, -1), (.4, 1, -.15)), lx=((.15, -.1, -1), (-.4, 1, -.1)), jw=48, rg=-12, lg=-12, sf=38), 'hit'), (.96, dict(py=-6, pz=-8, lean=36, hd=-23, rh=(12, 10, -44), lh=(-12, 11, -44), axe=((-.05, -.2, -1), (0, 1, -.2)), lx=((.05, -.2, -1), (0, 1, -.2)), jw=8, rg=10, lg=10, sf=20)), (1.16, dict(py=-4.5, pz=-3, lean=17, hd=-9, rh=(18, 12, -26), lh=(-18, 12, -26), jw=6, rg=0, lg=0, sf=2)), fr=T((0, 0), (.6, 0), (h, 7), (.9, 5), (1.2, 0), (E, 0)), fl=T((0, 0), (.6, 0), (h, 5), (.9, 4), (1.24, 0), (E, 0)), lr=lambda t: 12 * bump(.64, h, .82, .94, t) + 1 * bump(1., 1.08, 1.12, 1.2, t), ll=lambda t: 11 * bump(.64, h, .82, .94, t) + 1 * bump(1.02, 1.1, 1.16, 1.24, t), tr=T((0, 0), (.6, 0), (h, 40), (.94, 8), (1.2, 0), (E, 0)), tl=T((0, 0), (.6, 0), (h, 36), (.94, 6), (1.2, 0), (E, 0)))
    # ---- 右腕を高く伸ばし (0.42)、灯火台の上から手のひらで押しつぶす (0.70 秒 / 前へ2.5マス、高さ2マス)
    E, h = 1.20, .70
    def puff(t, o, v):
        if h - .01 < t < h + .4: u = (t - h) / .4; fxset(M, o, 'fx_smoke', ry(50 * u), V(0, 28 - 8 * u, -40), V(.7 + 1.3 * u, .5 + .6 * u, .7 + 1.3 * u) * (1 - u ** 2.4))
    act('snuff', E, {}, {}, (.24, dict(py=-1.5, pz=1.5, lean=6, yaw=-10, hd=-3, hy=8, rh=(26, 40, -18), axe=((.3, .3, -1), (0, 1, .3)), lh=(-20, 13, -20), rg=6)), (.46, dict(py=1, pz=-1, lean=6, yaw=6, hd=2, hy=-4, rh=(9, 70, -30), axe=((-.05, .35, -1), (0, 1, .35)), lh=(-22, 14, -16), rg=-16, sf=10, jw=18)), (.54, dict(py=1, pz=-2, lean=8, yaw=8, hd=0, hy=-6, rh=(6, 70, -32), axe=((-.03, .3, -1), (0, 1, .3)), lh=(-23, 14, -14), rg=-18, sf=12, jw=20)), (h, dict(py=-3, pz=-6, lean=16, yaw=27, roll=-3, hd=-3, hy=-4, hr=8, rh=(3, 33, -37), axe=((0, -.08, -1), (0, 1, -.08)), lh=(-27, 14, -4), rg=6, sf=26, jw=3), 'hit'), (.84, dict(py=-4, pz=-6.2, lean=18, yaw=27, roll=-3, hd=-3, hy=-4, hr=8, rh=(3, 31, -37), axe=((0, -.08, -1), (0, 1, -.08)), lh=(-27, 13, -4), rg=16, sf=12, jw=3)), (1.0, dict(py=-2, pz=-3, lean=12, yaw=7, hd=-6, hy=-5, rh=(12, 24, -28), axe=((.0, -.2, -1), (0, 1, -.2)), lh=(-23, 12, -11), rg=8, sf=2)), more=puff)
    # ---- 闇に溶けて床へ沈む。終わりは大きさ 0
    def melt_(sy, sx): return lambda t, o, v: (o.__setitem__('root', (I3, None, V(num(sx(t)), num(sy(t)), num(sx(t))))))
    LOW = dict(py=-13, pz=2, lean=46, hd=10, rh=(17, 8, -26), lh=(-17, 8, -26), axe=fw, lx=fw, jw=0, sf=30, rg=-16, lg=-16)
    def poolfx(k): return lambda t, o, v: fxset(M, o, 'fx_pool', I3, V(0, .5, -2), V(1, 1, 1) * max(0., num(k(t))))
    act('vanish', 1.0, {}, {**LOW}, (.34, dict(py=-7, pz=1, lean=26, hd=6, rh=(15, 24, -24), lh=(-15, 24, -24), axe=((-.6, 0, -.8), (.5, .8, 0)), lx=((.6, 0, -.8), (-.5, .8, 0)), jw=0, sf=20, rg=16, lg=16)), (.8, LOW), sw=1.8, more=both(melt_(T((0, 1), (.28, .96), (.86, .03), (.98, .02), (1., 0)), T((0, 1), (.3, 1.04), (.8, 1.18), (.98, .25), (1., 0))), poolfx(T((0, 0), (.3, 1.3), (.7, 1.9), (1., 1.9)))))
    # ---- 影だまりから伸び上がり (0.20 - 0.55)、両腕と腹の口を開いて吠える (0.70 秒)
    act('appear', 1.0, {**LOW}, {}, (.2, LOW), (.5, dict(py=-4, pz=0, lean=18, hd=12, rh=(16, 34, -22), lh=(-16, 34, -22), axe=((-.5, .3, -.8), (.5, .8, .2)), lx=((.5, .3, -.8), (-.5, .8, .2)), jw=0, sf=24, rg=20, lg=20)), (.7, dict(py=1, pz=-3, lean=-10, hd=9, rh=(37, 44, -14), lh=(-37, 44, -14), axe=((.7, .3, -.8), (-.1, .9, .3)), lx=((-.7, .3, -.8), (.1, .9, .3)), jw=52, sf=36, rg=-14, lg=-14), 'hit'), (.8, dict(py=.5, pz=-2.6, lean=-8, hd=8, rh=(36, 42, -14), lh=(-36, 42, -14), axe=((.7, .2, -.8), (-.1, .9, .2)), lx=((-.7, .2, -.8), (.1, .9, .2)), jw=46, sf=24, rg=-10, lg=-10)), sw=1.8, pu=lambda t: .8 * bump(.5, .7, .8, .98, t), more=both(melt_(T((0, 0), (.02, .02), (.2, .03), (.5, 1.06), (.7, 1.03), (1., 1)), T((0, 0), (.02, .1), (.2, 1.15), (.5, .92), (.7, 1.03), (1., 1))), poolfx(T((0, 0), (.2, 1.6), (.5, 1.5), (.8, 0), (1., 0)))))
    # ---- 闇の衣が焼け落ちる: 光を浴びてのけぞり (0.30 秒で衣が消える)、よろめいて片ひざと片手をつく
    EX = dict(py=-10, pz=0, lean=7, yaw=6, roll=7, hd=7, hy=-10, hr=12, rh=(23, 47, -17), lh=(-27, 3.6, -17), axe=((-.72, .62, -.3), (-.45, -.2, -.87)), lx=((-.25, -.05, -1), (0, 1, -.05)), jw=78, rg=16, lg=-8, fr=9, tr=38, lr=1.7, fl=-4, sf=0)
    def burst(t, o, v):
        if .28 < t < .66: u = (t - .28) / .38; p = tip_at(K, o, 'chest', V(0, 40, -4)); fxset(M, o, 'fx_burst', rz(50 * u), p + V(0, 0, -18), (.7 + 1.2 * u) * (1 - u ** 2.2)); fxset(M, o, 'fx_impact', ry(40 * u), p + V(0, -6, 0), V(1.8 + 2.6 * u, 1.4 + 1.6 * u, 1.8 + 2.6 * u) * (1 - u ** 2.5))
    act('burned', 1.20, {}, EX, (.12, dict(py=-3, pz=1, lean=10, hd=-4, rh=(17, 34, -24), lh=(-17, 34, -24), axe=((-.4, .6, -.7), (.3, .5, .8)), lx=((.4, .6, -.7), (-.3, .5, .8)), jw=0, sf=20, rg=16, lg=16)), (.3, dict(py=1, pz=6, lean=-22, yaw=-8, hd=22, hr=-8, rh=(37, 56, 0), lh=(-37, 52, 0), axe=((.7, .8, .1), (-.5, .4, .8)), lx=((-.7, .8, .1), (.5, .4, .8)), jw=40, sf=62, rg=-14, lg=-14), 'hit'), (.52, dict(py=-1, pz=7, lean=-17, yaw=6, roll=5, hd=18, hr=8, rh=(33, 47, -10), lh=(-33, 38, -8), axe=((.6, .3, -.6), (-.3, .8, .4)), lx=((-.6, .2, -.6), (.3, .8, .4)), jw=54, sf=20, rg=8, lg=4)), (.88, dict(py=-10.4, pz=0, lean=10, yaw=6, roll=9, hd=11, hy=-6, hr=6, rh=(23, 45, -18), lh=(-27, 3.6, -17), axe=((-.72, .6, -.3), (-.45, -.2, -.87)), lx=((-.25, -.05, -1), (0, 1, -.05)), jw=84, rg=14, lg=-8, fr=8.5, tr=36, lr=1.7, fl=-4)), more=burst, sw=1., pu=lambda t: .7 * bump(.2, .32, .5, 1.1, t), wob=dict(roll=lambda t: 1.4 * bump(.3, .36, .5, .7, t) * math.sin(38 * t)))
    # ---- むき出し: 片手で体を支え、開いた腹を押さえて苦しむ (繰り返し)
    L = 2.; ph = lambda t: .5 - .5 * math.cos(2 * math.pi * t / L); act.jadd = lambda t: 9 * ph(t) + 1.6 * math.sin(2 * math.pi * 7 * t) * ph(t)
    act('exposed', L, EX, EX, (1., dict(py=-11, lean=11, hd=12, hy=4, hr=-4, yaw=3, roll=8, rh=(21, 44, -19))), loop=True, sp=1, pu=lambda t: .25 * ph(t), wob=dict(px=lambda t: .3 * math.sin(2 * math.pi * 5 * t) * ph(t)))
    act.jadd = None
    # ---- 立ち上がりながら両腕で闇をかき集め (0.30 - 0.70)、胸の前へ引き寄せてまとう (0.80 秒で衣が戻る)
    act('recover', 1.20, EX, {}, (.34, dict(py=-6, pz=1, lean=14, yaw=0, roll=0, hd=4, hy=0, hr=0, rh=(35, 22, -14), lh=(-35, 20, -14), axe=((.7, -.2, -.7), (.2, 1, 0)), lx=((-.7, -.2, -.7), (-.2, 1, 0)), jw=40, rg=0, lg=0, fr=3, tr=8, lr=1, fl=-1)), (.62, dict(py=0, pz=3, lean=-9, hd=8, rh=(34, 58, -8), lh=(-34, 58, -8), axe=((.5, .8, -.4), (-.3, .3, .9)), lx=((-.5, .8, -.4), (.3, .3, .9)), jw=20, rg=6, lg=6, fr=0, tr=0, lr=0, fl=0, sf=0)), (.8, dict(py=-4, pz=0, lean=13, hd=-3, rh=(10, 33, -30), lh=(-10, 30, -31), axe=((-.8, .2, -.5), (.4, .4, -.8)), lx=((.8, .1, -.5), (-.4, .4, -.8)), jw=0, rg=20, lg=20, sf=46), 'hit'), (.94, dict(py=-3, pz=0, lean=9, hd=-1, rh=(12, 29, -28), lh=(-12, 27, -28), axe=((-.6, .0, -.7), (.4, .7, -.3)), lx=((.6, 0, -.7), (-.4, .7, -.3)), jw=1, rg=14, lg=14, sf=22)), sw=1.4, more=lambda t, o, v: (fxset(M, o, 'fx_gather', ry(420 * (t - .46)), V(0, 33, -3), V(1, 1, 1) * (1.55 - .85 * ease(.46, .84, t)) * ease(.46, .56, t) * (1 - ease(.88, 1.02, t))) if .47 < t < 1.01 else None))
    act('hurt', .5, {}, {}, (.09, dict(py=-1.4, pz=3, lean=-9, yaw=8, roll=-4, hd=-7, hr=-9, rh=R0 + V(3, 4, 3), lh=L0 + V(-3, 5, 2), jw=20, sf=26, rg=14, lg=14)), (.24, dict(lean=3, hd=5, jw=2, sf=6)))
    if ONLY: return done(K, M, out, {}, 'right_hand', tol=(1.2, .1, .02))
    a = done(K, M, out, {}, 'right_hand', tol=(1.2, .1, .02)); BN = [b for b in M.bones if not b.startswith('fx_')]; FI = [f'right_f{k}{x}' for k in (1, 2, 3, 4) for x in ('', 'b')]
    from bbanim import pose_at
    def gap(n, t, m, u): P = A.rig.fast(A.rig.world(pose_at(ANIMS[n][1], t)), BN)[0]; Q = A.rig.fast(A.rig.world(pose_at(ANIMS[m][1], u)), BN)[0]; return round(float(np.linalg.norm(P - Q, axis=1).max()), 2)
    print('   つなぎ', [gap(*x) for x in (('burned', 1.2, 'exposed', 0), ('exposed', 2., 'recover', 0), ('recover', 1.2, 'idle', 0), ('appear', 1., 'idle', 0), ('burned', 0, 'idle', 0), ('attack', 0, 'idle', 0), ('devour', 2.4, 'idle', 0), ('vanish', 0, 'idle', 0))])
    hits(K, 'attack', ['right_hand'] + FI, .65, 3.6); hits(K, 'snuff', ['right_hand'], .7, 2.5); hits(K, 'slam', ['right_hand'] + FI, 1.1, 0); print('   底', *[(n, b, low(K, n, b, ts)) for n, b, ts in (('idle', 'right_f1b', (0, 1.5)), ('walk', 'right_f1b', (0, .35, .7, 1.05)), ('slam', 'right_f1b', (1.1, 1.34)), ('snuff', 'right_hand', (.7, .84)), ('lunge', 'right_f1b', (.34, .6, .96)), ('exposed', 'left_f1b', (0, 1)), ('exposed', 'right_shin', (0, 1)), ('exposed', 'right_foot', (0, 1)), ('idle', 'cloak_3', (0, 1.5)), ('exposed', 'cloak_3', (0,)), ('slam', 'cloak_3', (.9, 1.1)))]); return a
