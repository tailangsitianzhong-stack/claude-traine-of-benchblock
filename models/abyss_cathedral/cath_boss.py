"""裁きの大司教の動き"""
from cath_move import *
import cathedral as Z
SD = dict(red=(1, 1), blue=(-1, 1), violet=(1, -1), yellow=(-1, -1)); FAN = {1: (8, 24, 41, 59, 77), -1: (107, 124, 141, 158)}; MID = {1: 42, -1: 132}
def archbishop_fx(M):
    Z.glasscut(M, (0, 38, 0), 52, 13, 7, n=12, span=125, cols='rbvy'); Z.fxshards(M, 'fx_impact', (0, 36, 0), 12, 2.2, 3, 1.5, 'rbvy'); Z.fxhalo(M, 'fx_ring', (0, 28.75, 0), 3, 'rbvy', 16, ring_=1.1); Z.fxstar(M, 'fx_call', (0, 39.5, .6), 17, 2.6, 4, 8, 'w')
    for k, (n, c) in enumerate(zip(SD, 'rbvy')): Z.fxstar(M, f'fx_ray_{n}', (0, 39.5, -.9 - .6 * k), 17, 2.4, 3.6, 8, c)
def keys(K, E, a, b, *ks, **extra):
    """始めの形 a から終わりの形 b まで。a, b に無い名前は静止時の値。武器の向きは世界基準"""
    R, L = K.arm['right'], K.arm['left']; rest = dict(rh=R['hand'], lh=L['hand'], rp=R['pole'], lp=L['pole'], bl=.45); out = {}; ks = [(0, a), *ks, (E, b)]
    for n in {n for k in ks for n in k[1]}:
        q = [(k[0], k[1][n], *k[2:]) for k in ks if n in k[1]]; z = K.A.W0[K.w][0] if n == 'axe' else rest.get(n, 0)
        if n not in a: q = [(0, z)] + q
        if n not in b: q = q + [(E, z)]
        out[n] = QT(*[(t, K.A.aim(K.w, *v) if isinstance(v, tuple) else v, *m) for t, v, *m in q]) if n == 'axe' else P3(*q) if n in HANDS else T(*q)
    out.setdefault('bl', lambda t: .45); out.setdefault('axe', lambda t: K.A.W0[K.w][0]); out['wf'] = one; out.update(extra); return out
def archbishop(M):
    K = kin(M, 'crosier', ((0, 1, 0), (0, 0, 1)), hang=dict(cloth_front=('front', .5), cloth_rf=('front', .4), cloth_lf=('front', .4), cloth_right=('side', .5), cloth_left=('side', .5))); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; out = Out(); hid = hide(M); W0 = A.W0['crosier'][0]; HC = H_(M, 'crosier'); UPR = ((0, 1, 0), (0, 0, 1)); RO = V(5, 24.5, 0)
    def wings(L, sp=lambda t: 1., fl=lambda t: 0., q=lambda t: 0., dn=lambda t: 0., big=lambda t: 1., a=1.):
        """翼。sp: 羽の開き具合 / fl: 前へ回す角度 / q: 1 で背にたたむ / dn: 羽ばたき (＋で打ち下ろす) / big: 大きさ"""
        def f(t, o, v):
            s_, f_, q_, d_, b_ = [num(g(t)) for g in (sp, fl, q, dn, big)]
            for n, (s, u) in SD.items():
                o[f'wing_{n}'] = (ry(s * (-14 + f_ * (1 if u > 0 else .7) + 2 * a * sn(t, L, 1, 0))), None, ONE * b_)
                for k, an in enumerate(FAN[u]): x = MID[u] + (an - MID[u]) * s_ + d_ * (1 if u > 0 else .45) * (1 + .1 * (k - 2)) + 1.4 * a * sn(t, L, 1, -.45 * k); x = x * (1 - q_) + (148 + 5.5 * k if u > 0 else 158 + 5 * k) * q_; o[f'wing_{n}_{k + 1}'] = (rz(-s * x), None, None)
        return f
    def robe(L, orb=180., back=lambda t: 0., spin=lambda t: 0.):
        """裾の中の聖堂は体が傾いても下へ垂れ、沈む時は縮む。まわりの片は体の下をめぐる"""
        dr = drape(K, ['train_1', 'train_2'], L, True, .8, back); lp = [drape(K, [f'lappet_{s}'], L, True, .7) for s in 'rl']; sl = dangle(K, ['slv_r', 'slv_l'], L, True, .9)
        def f(t, o, v):
            dr(t, o, v); [g(t, o, v) for g in lp]; sl(t, o, v); R, p = near_pose(A, o, 'body'); X = frac(R.T, .65) @ rx(-.5 * num(back(t))) @ rz(1.2 * sn(t, L, 1, 0)); o['skirt'] = (X, None, None); y = near_pose(A, o, 'skirt')[1][1]; o['skirt'] = (X, None, V(1, min(1, max(.4, (y - .15) / 25)), 1)); o['orbit'] = (R.T @ ry(orb * t / L), V(0, max(0, -v['py'] - .5), 0), None); o['halo'] = (rz(3 * sn(t, L, 1, 0) + num(spin(t))), None, None)
            R2, p2 = near_pose(A, o, 'train_2'); c = (p2[1] - .4) / (12.6 * max(.3, abs(R2[1, 1])) + .5 * abs(R2[1, 2])); o['train_2'] = (o['train_2'][0], None, V(1, min(1, max(.4, c)), 1))
        return f
    slide = lambda g: lambda t, o, v: o.__setitem__('crosier', (o['crosier'][0], o['crosier'][0] @ V(0, num(g(t)), 0), None)); hm = hem(K); fx = both(lambda t, o, v: pads(K, o, .3), hid, hm)
    J = dict(py=8, lean=5, hd=15, rh=V(5.5, 38, -14), lh=V(-20.5, 38, -7), axe=UPR, sp=1.16, fl=6, lp=unit(V(-1, -.3, .5)), rp=unit(V(1, -.4, .3))); jb = {k: v for k, v in J.items() if k not in ('sp', 'fl')}; JS, JF = (lambda t: J['sp']), (lambda t: J['fl'])
    # ---- 待機: 宙で静かに上下し、翼がゆっくり息をする。面だけが左右を見る
    L = 3.; br = lambda t: sn(t, L)
    out.append(K.clip('idle', L, True, wf=one, bl=lambda t: .45, py=lambda t: .9 * (1 - math.cos(2 * math.pi * t / L)), lean=lambda t: -1.2 * br(t), roll=lambda t: .7 * br(t), hd=lambda t: 1.6 * br(t), hy=lambda t: 13 * (bump(.4, .8, 1.2, 1.5, t) - bump(1.7, 2.1, 2.4, 2.8, t)), rh=lambda t: R0 + V(0, .8 * br(t), 0), axe=lambda t: rz(.8 * br(t)) @ W0, lh=lambda t: L0 + V(-.6 * br(t), 1. * br(t), 0), more=both(wings(L, sp=lambda t: 1 + .05 * br(t), dn=lambda t: 3 * br(t)), robe(L), fx)))
    # ---- 歩き: 足音なく滑る。体を前へ傾け、裾と翼が後ろへ流れる
    L = 1.4; s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('walk', L, True, wf=one, bl=lambda t: .55, py=lambda t: 1.6 + 1. * math.sin(2 * math.pi * t / L), px=s(1.1, 1, 1), lean=s(1.4, 1, .6, 8), yaw=s(3, 1, 1.6), roll=s(2.4, 1, 2.4), hd=s(1.2, 1, .2, -5), hy=s(-3, 1, 1.6), rh=lambda t: R0 + V(.5, 1.6 + s(.8, 1, .4)(t), s(1.6, 1, 1.5)(t) - .6), axe=lambda t: rx(s(2.4, 1, 1)(t) - 5) @ W0, lh=lambda t: L0 + V(-1.6, .6 + s(.8, 1, 2)(t), s(1.8, 1, 1.5 + math.pi)(t) + 1.5), more=both(wings(L, sp=lambda t: .86, fl=lambda t: -16, dn=s(8, 1, .8, 6)), robe(L, back=lambda t: 13), fx)))
    # ---- 杖を背へ高く振りかぶり (0.26 - 0.54)、宙を滑りこんで前の床へ打ち下ろす (0.70 秒)
    E, h = 1.30, .70; N = (1, 0, 0)
    kw = keys(K, E, {}, {}, (.26, dict(py=-.6, pz=1.5, lean=5, yaw=-20, roll=3, hd=0, hy=17, rh=(17, 47, -8), axe=((.12, 1, -.1), (.75, 0, .65)), lh=(-14, 40, -13))), (.54, dict(py=5, pz=3.5, lean=-13, yaw=-28, roll=6, hd=6, hy=25, rh=(13.5, 57, -3), axe=((.05, .74, .67), N), lh=(-12, 45, -14))), (h, dict(py=-2.5, pz=-6, lean=25, yaw=15, roll=-4, hd=-15, hy=-11, rh=(11, 34, -15), axe=((-.16, -.4, -1), N), lh=(-20.5, 40, -3)), 'hit'), (.94, dict(py=-2.4, pz=-6, lean=23.5, yaw=14, roll=-4, hd=-13, hy=-10, rh=(11, 34, -15), axe=((-.16, -.4, -1), N), lh=(-20.5, 39.5, -3))), (1.12, dict(py=-.6, pz=-3.5, lean=8, yaw=0, hd=-4, rh=(15.5, 36, -13), axe=((.05, .9, -.6), (.6, 0, .6)), lh=(-16, 37, -6))), rp=pole(K, 'right', (1, 0, .2), E))
    add(kw, py=lambda t: jolt(t, h, .7))
    def boom(at, h_, k=1.):
        def f(t, o, v):
            if h_ - .01 < t < h_ + .36: u = (t - h_ + .01) / .37; fxset(M, o, 'fx_impact', ry(30 * u), at, V(1.8 + 2.4 * u, 3.6 * math.sin(math.pi * min(1, .3 + .62 * u)), 1.8 + 2.4 * u) * k * (1 - u ** 4))
        return f
    out.append(swept(K, 'attack', E, kw, both(wings(E, sp=T((0, 1), (.54, .8), (h, 1.12), (.94, 1.1), (E, 1)), fl=T((0, 0), (.54, -26), (h, 0), (.94, -4), (E, 0)), dn=T((0, 0), (.54, -10), (h, 26), (.94, 18), (E, 0))), robe(E, back=T((0, 0), (.54, -4), (h, 24), (.92, 10), (E, 0))), slide(T((0, 0), (.3, 0), (h, 7.5), (.94, 7.5), (1.16, 0), (E, 0))), boom(V(6, .3, -48), h), fx), 'crosier', HC + V(0, 29, 0), h, 7, 52, back=.09, on=.07, off=.2))
    # ---- 杖をまっすぐ高く引き上げ、翼をすぼめて力をため (0.40 - 0.98)、石突きで床を突く (1.10 秒)。同時に翼が開く
    E, h = 1.80, 1.10; BT = 33.6
    kw = keys(K, E, {}, {}, (.38, dict(py=-1.2, lean=7, yaw=-5, hd=3, hy=4, rh=(14, BT + 6, -14.5), axe=UPR, lh=(-15, 34, -13))), (.84, dict(py=5, pz=1, lean=-7, yaw=-10, roll=3, hd=-4, hy=8, rh=(12.5, 58, -11), axe=UPR, lh=(-19, 47, -11))), (.99, dict(py=6, pz=1.4, lean=-10, yaw=-12, roll=4, hd=-6, hy=9, rh=(12.5, 60.5, -10), axe=UPR, lh=(-18.5, 50, -10))), (h, dict(py=-3, pz=-3, lean=17, yaw=7, roll=-3, hd=-6, hy=-5, rh=(11.5, BT, -19), axe=UPR, lh=(-20.5, 37, 1)), 'hit'), (1.42, dict(py=-2.7, pz=-2.8, lean=15, yaw=6, roll=-3, hd=-4, hy=-5, rh=(11.5, BT, -19), axe=UPR, lh=(-20.5, 36, 1))), (1.62, dict(py=-.8, pz=-.6, lean=5, hd=0, rh=(14, BT + 2, -14.5), axe=UPR, lh=(-16, 35, -7))), hw=one, rp=pole(K, 'right', (1, -.3, .2), E), lp=pole(K, 'left', (-1, -.4, .2), E)); kw['rh'] = (lambda g: lambda t: g(t))(kw['rh'])
    add(kw, py=lambda t: jolt(t, h, .8))
    out.append(K.clip('slam', E, more=both(wings(E, sp=T((0, 1), (.9, .45), (1.02, .4), (h + .03, 1.22), (1.45, 1.16), (E, 1)), fl=T((0, 0), (.95, -18), (h + .02, 4), (1.45, 2), (E, 0)), dn=T((0, 0), (.95, -14), (h + .03, 12), (1.45, 5), (E, 0)), big=T((0, 1), (1., 1), (h + .03, 1.1), (1.4, 1.07), (E, 1))), robe(E, 180, T((0, 0), (.95, -3), (h, 14), (1.35, 4), (E, 0)), T((0, 0), (.4, 0), (h, 180), (1.6, 360), (E, 360))), boom(V(11.5, .3, -19), h, .85), ring_out(M, 'fx_ring', V(11.5, .4, -19), h, .5, 2.5, 13.), fx), **kw))
    # ---- 翼で身を包み、腕を抱いて光をため (0.40 - 1.05)、翼を一気に広げて4色の光を放つ (1.20 秒。光線はゲーム側)
    E, h = 2.00, 1.20; hold_ = lambda a, b, c, d: lambda t: ease(a, b, t) * (1 - ease(c, d, t))
    kw = keys(K, E, {}, {}, (.45, dict(py=-.8, pz=1, lean=14, hd=12, rh=(9.5, 37, -13), axe=((-.05, 1, .02), (0, 0, 1)), lh=(-7, 38, -12.5))), (1.04, dict(py=1.5, pz=2.4, lean=19, yaw=-3, hd=16, rh=(8, 38, -13.5), axe=((-.08, 1, .05), (0, 0, 1)), lh=(-5, 39.5, -13))), (h, dict(py=6.5, pz=-3, lean=-13, yaw=0, hd=7, rh=(23, 46, -4), axe=((.3, 1, -.05), (0, 0, 1)), lh=(-23, 46, -4)), 'hit'), (1.58, dict(py=6, pz=-2.6, lean=-11, hd=6, rh=(23, 45, -4), axe=((.28, 1, -.05), (0, 0, 1)), lh=(-23, 45, -4))), (1.8, dict(py=1.8, pz=-.6, lean=-2, hd=1, rh=(18, 38, -8), axe=((.1, 1, 0), (0, 0, 1)), lh=(-17, 38, -8))), rp=pole(K, 'right', (1, -.3, .5), E), lp=pole(K, 'left', (-1, -.3, .5), E))
    add(kw, px=lambda t: .3 * hold_(.6, 1., 1.1, 1.17)(t) * math.sin(58 * t), roll=lambda t: .5 * hold_(.6, 1., 1.1, 1.17)(t) * math.sin(47 * t))
    def rays(t, o, v):
        for k, n in enumerate(SD):
            a = .5 + .09 * k; w = ease(a, 1.1, t) * (1 - ease(h + .38, h + .55, t))
            if w > .01: c = tip_at(K, o, f'wing_{n}_{3 if k < 2 else 2}', H_(M, f'wing_{n}_{3 if k < 2 else 2}') + V(0, 17 if k < 2 else 13, 0)); g = (.25 + .45 * w) + 1.6 * bump(h - .03, h + .05, h + .14, h + .5, t); fxset(M, o, f'fx_ray_{n}', rz((70 if k % 2 else -70) * t), c + V(0, 0, -2.5), V(g, g, 1) * (.4 + .6 * w))
    out.append(K.clip('rays', E, more=both(wings(E, sp=T((0, 1), (.45, .62), (1.05, .5), (h, 1.28), (1.6, 1.24), (E, 1)), fl=T((0, 0), (.45, 34), (1.05, 46), (h, 0), (1.6, 0), (E, 0)), dn=T((0, 0), (.5, 16), (1.05, 24), (h, -4), (1.6, -2), (E, 0)), big=T((0, 1), (1.05, 1), (h + .03, 1.16), (1.55, 1.12), (E, 1))), robe(E, 180, T((0, 0), (1.05, -3), (h, 18), (1.5, 5), (E, 0)), T((0, 0), (.4, 0), (1.05, 120), (1.5, 360), (E, 360))), rays, fx), **kw))
    # ---- 翼をたたんで身を沈め (0.35 - 0.95)、大きく打ち下ろして舞い上がる (1.20 秒)。そのまま高台の構えで止まる
    E, h = 1.60, 1.20
    kw = keys(K, E, {}, jb, (.4, dict(py=-3, pz=.6, lean=14, hd=4, rh=(14, 40, -12.5), axe=UPR, lh=(-12, 33, -13))), (.96, dict(py=-6, pz=1.4, lean=24, hd=8, rh=(13, 46.5, -11), axe=((0, 1, -.06), (0, 0, 1)), lh=(-9, 34, -14.5))), (h, dict(py=13, pz=-1, lean=-9, hd=-8, rh=(12, 52, -9), axe=UPR, lh=(-20, 33, 2)), 'hit'), (1.36, dict(py=11.5, pz=-.4, lean=-4, hd=4, rh=(10, 45, -12), axe=UPR, lh=(-21, 35, -2))))
    up = lambda t, o, v: None
    out.append(K.clip('ascend', E, more=both(wings(E, sp=T((0, 1), (.5, .6), (1., .6), (h, 1.2), (E, J['sp'])), fl=T((0, 0), (.5, -10), (1., -12), (h, 16), (E, J['fl'])), q=T((0, 0), (.42, 1), (.96, 1), (1.1, 0), (E, 0)), dn=T((0, 0), (.96, 0), (1.1, -34), (h + .04, 40), (1.42, -6), (E, 0)), big=T((0, 1), (1., 1), (h, 1.12), (E, 1))), robe(E, 180, T((0, 0), (.96, -3), (h, -6), (1.4, 3), (E, 0))), ring_out(M, 'fx_ring', V(0, .4, 0), 1.08, .45, 3., 13.), fx), **kw))
    # ---- 高台の構え: 杖を胸の前に立て、翼を広げて見下ろす
    L = 2.; br = lambda t: sn(t, L); c_ = lambda n: (lambda t: J[n]); B = K.A.aim('crosier', *UPR)
    out.append(K.clip('judge_idle', L, True, wf=one, bl=lambda t: .45, py=lambda t: 8 + .8 * (1 - math.cos(2 * math.pi * t / L)), lean=lambda t: 5 - .9 * br(t), hd=lambda t: 15 + 1.2 * br(t), hy=lambda t: 5 * br(t), rh=lambda t: J['rh'] + V(0, .5 * br(t), 0), lh=lambda t: J['lh'] + V(-.4 * br(t), .9 * br(t), 0), rp=c_('rp'), lp=c_('lp'), axe=lambda t: B, more=both(wings(L, JS, JF, dn=lambda t: 5 * br(t)), robe(L), fx)))
    # ---- 杖を高く掲げて色を示す (0.50 秒)
    E, h = 1.00, .50
    kw = keys(K, E, jb, jb, (.24, dict(py=6.8, lean=11, hd=17, rh=(10.5, 34, -14), axe=((.03, 1, -.1), (0, 0, 1)), lh=(-14, 33, -13))), (h, dict(py=10.5, lean=-7, yaw=-3, hd=20, rh=(9.5, 60, -6), axe=((.02, 1, -.03), (0, 0, 1)), lh=(-23, 43, -5)), 'hit'), (.72, dict(py=10.2, lean=-6, yaw=-3, hd=19.5, rh=(9.5, 59.5, -6), axe=((.02, 1, -.03), (0, 0, 1)), lh=(-23, 42.5, -5))))
    def call(t, o, v):
        if h - .03 < t < h + .42: u = (t - h + .03) / .45; g = 1.5 + 1.3 * math.sin(math.pi * min(1, .2 + .55 * u)); fxset(M, o, 'fx_call', rz(80 * u), tip_at(K, o, 'crosier', HC + RO) + V(0, 0, -1.6), V(g, g, 1) * (1 - u ** 3))
    out.append(K.clip('judge_call', E, more=both(wings(E, sp=T((0, J['sp']), (.26, 1.), (h, 1.27), (.72, 1.25), (E, J['sp'])), fl=T((0, J['fl']), (.26, 16), (h, 0), (.72, 0), (E, J['fl'])), dn=T((0, 0), (.26, 12), (h, -9), (.72, -7), (E, 0)), big=T((0, 1), (.3, 1), (h, 1.1), (.72, 1.08), (E, 1))), robe(E, 180, T((0, 0), (.24, 3), (h, -4), (E, 0))), call, fx), **kw))
    # ---- 翼を大きく張って降り (0.20 - 0.80)、着地 (0.90 秒)。沈んでから待機の形へ
    E, h = 1.20, .90
    kw = keys(K, E, jb, {}, (.24, dict(py=11, pz=.6, lean=-5, hd=12, rh=(12, 43, -12), axe=UPR, lh=(-21.5, 44, -4))), (.7, dict(py=9, pz=.6, lean=-8, hd=16, rh=(15, 43, -11), axe=UPR, lh=(-21.5, 46, -3))), (h, dict(py=0, pz=-.6, lean=8, hd=2, rh=(15.5, 35, -12), axe=UPR, lh=(-19, 36, -6)), 'hit'), (.98, dict(py=-3.4, pz=-.8, lean=13, hd=0, rh=(15, 40, -11.5), axe=UPR, lh=(-18, 33.5, -8))))
    out.append(K.clip('descend', E, more=both(wings(E, sp=T((0, J['sp']), (.3, 1.2), (.74, 1.22), (.98, .9), (E, 1)), fl=T((0, J['fl']), (.3, 14), (.74, 18), (.98, -12), (E, 0)), dn=T((0, 0), (.3, -26), (.74, -20), (.96, 32), (E, 0)), big=T((0, 1), (.3, 1.08), (.74, 1.08), (E, 1))), robe(E, 180, T((0, 0), (.4, -5), (.8, -6), (.98, 4), (E, 0))), ring_out(M, 'fx_ring', V(0, .4, 0), h, .28, 3., 12.), fx), **kw))
    hurts(K, out, .5, both(wings(.5, sp=T((0, 1), (.08, 1.15), (.24, .9), (.5, 1)), fl=T((0, 0), (.08, -20), (.25, 6), (.5, 0))), robe(.5, 0, T((0, 0), (.08, -10), (.25, 4), (.5, 0))), fx), 1.1, (.6, 1.8, 1.5), (-1, 2.5, -1.5), wf=one, axe=lambda t: W0)
    a = done(K, M, out, {}, 'crosier', tol=(1.2, .08, .02)); hits(K, 'attack', ['crosier'], .7, 3.5); print('   杖の底', [(n, low(K, n, 'crosier', ts)) for n, ts in (('idle', (0, 1, 2)), ('walk', (0, .5, 1)), ('attack', (.26, .54, .62, .7, .9, 1.12, 1.2)), ('slam', (.2, .38, .99, 1.1, 1.3, 1.62)), ('ascend', (.4, .96, 1.2)), ('descend', (.7, .9, .98, 1.1)))])
    BN = [b for b in M.bones if not b.startswith('fx_') and b != 'orbit']
    def gap(n, t, m, u):
        P = A.rig.fast(A.rig.world(pose_at(ANIMS[n][1], t)), BN)[0]; Q = A.rig.fast(A.rig.world(pose_at(ANIMS[m][1], u)), BN)[0]; return round(float(np.linalg.norm(P - Q, axis=1).max()), 2)
    print('   つなぎ', [gap(*x) for x in (('ascend', 1.6, 'judge_idle', 0), ('judge_idle', 2., 'judge_call', 0), ('judge_call', 1., 'judge_idle', 0), ('judge_idle', 0, 'descend', 0), ('descend', 1.2, 'idle', 0), ('attack', 0, 'idle', 0), ('ascend', 0, 'idle', 0), ('rays', 2., 'idle', 0), ('walk', 0, 'idle', 0))]); return a
def sigil(M):
    """裁きの印: 枠と fx_glow の光を同じ動きで回す。4つに分かれた輪と紋章は、burst で砕けて散る"""
    P = Prop(M); num_ = lambda f: (lambda t: num(f(t))); Tn = lambda *k: num_(T(*k)); Q4 = (1, 2, 3, 4)
    def pose(st, y=0., ring=(I3, 1.), crest=(I3, 1.), shard=(I3, 1.), gem=(I3, 1.), flash_=0., tip=None, fly=lambda n, k: ((0, 0, 0), I3, 1.)):
        st('fx_glow', None, (0, 0, 0), 1)
        for n, (R, s) in (('ring', ring), ('crest', crest), ('shard', shard)):
            for k in Q4:
                p, F_, z = fly(n, k); q = np.array(p) + [0, y, 0]; R_ = F_ @ R; S_ = np.asarray(s, float) * ONE * z
                if n != 'shard': st(f'{n}_{k}', R_, q, S_)
                st(f'glow_{n}_{k}', R_, q, S_)
        st('glow_gem', gem[0], (0, y, 0), gem[1]); st('tip', None, (0, y, 0), crest[1] if tip is None else tip); st('glow_flash', None, (0, y, 0), flash_)
    # ---- 出現: 紋章が縦の細い光から開き、輪が回りながら広がる
    E = .5; a, b, c = Tn((0, .02), (.12, .1), (.34, 1.1), (E, 1)), Tn((0, .02), (.2, 1.05), (.36, .97), (E, 1)), Tn((0, .02), (.14, .12), (.3, 1.15), (E, 1)); g = Tn((0, 0), (.1, 2.4), (.28, 1.2), (.4, 0), (E, 0)); w = lambda t: (1 - ease(0, E, t))
    P.clip('appear', E, lambda t, st, o: pose(st, 0, (ry(-200 * w(t)), V(a(t), 1, a(t))), (ry(170 * w(t)), V(c(t), b(t), c(t))), (ry(-260 * w(t)), max(.02, ease(.2, .46, t))), (ry(300 * w(t)), max(.02, b(t))), g(t), V(b(t), b(t), b(t))))
    # ---- 浮かぶ: 輪と紋章が互いに逆へゆっくり回る (4つ同じ形なので 90 度で始めに戻る)
    L = 2.
    P.clip('idle', L, lambda t, st, o: pose(st, .5 * (1 - math.cos(math.pi * t)), (ry(90 * t / L), 1.), (ry(-90 * t / L), 1.), (ry(180 * t / L), 1 + .06 * math.sin(math.pi * t)), (ry(-180 * t / L), 1 + .08 * math.sin(math.pi * t))), True)
    # ---- 砕ける: きしみながら縮んで光をため、0.20 で4つに割れて飛び散る
    E, h = .6, .2; m = Tn((0, 1), (h - .03, .84), (h, .9), (E, .9)); u_ = lambda t: max(0., (t - h) / (E - h))
    def burst(t, st, o):
        u = u_(t); k_ = 1 - (1 - u) ** 2.2; z = max(.001, 1 - u ** 2.2 if t > h else 1.); sh = ease(.02, .15, t) * (t < h)
        def fly(n, k):
            if t <= h: return ((.5 * sh * math.sin(90 * t + k), .4 * sh * math.sin(80 * t + 2 * k), .5 * sh * math.cos(85 * t + 3 * k)), I3, 1.)
            an = math.radians(90 * k - (45 if n == 'ring' else 90 if n == 'crest' else 22)); d = dict(ring=17, crest=13, shard=25)[n]; up = dict(ring=(3, -4), crest=(7, 9), shard=(10, -7))[n][k % 2]
            v_ = V(math.sin(an), 0, -math.cos(an)); ax = np.cross(V(0, 1, 0), v_); r = dict(ring=60, crest=-75, shard=150)[n] * k_; K_ = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]); q = math.radians(r); return (v_ * d * k_ + V(0, up * k_ - 3 * u * u, 0), I3 + math.sin(q) * K_ + (1 - math.cos(q)) * K_ @ K_, z)
        s = m(t); w_ = 14 * ease(0, h, t); pose(st, 0, (ry(w_), s), (ry(-w_), s), (ry(2 * w_), s), (ry(200 * t), max(.001, s * (1 + .5 * bump(.05, h, h + .02, h + .1, t)) * (1 if t < h else 1 - ease(h, h + .14, t)))), 3.8 * bump(h - .05, h + .03, h + .1, h + .3, t), s * z, fly)
    P.clip('burst', E, burst); a = P.done((1., .08, .02))
    def ext(n, t): p, q = P.A.rig.fast(P.A.rig.world(pose_at(ANIMS[n][1], t)), list(M.bones)); e = np.abs(q).sum(2) if 0 else np.abs(q).sum(1); return [round(float(x), 1) for x in ((p - e)[:, 1].min(), (p + e)[:, 1].max(), np.abs(p[:, [0, 2]]).max())]
    print('   高さと広さ', [(n, t, ext(n, t)) for n, t in (('idle', 0), ('idle', 1), ('appear', .2), ('burst', .4))]); return a
