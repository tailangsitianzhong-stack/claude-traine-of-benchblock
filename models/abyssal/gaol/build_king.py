#!/usr/bin/env python3
"""冥魂の巨王 abyssal_gaoler_king: 鉄仮面が斜めに割れて中から紫白の炎が噴き、破片が宙に留まる。背の檻から牢の格子が後光のように開き、鎖は8本に増えて先の枷に人魂が囚われている。戦鎚は内から焼け、角が生える。"""
from common import *
M = gaol('build_king'); G = mob.G; C = M.C
# ---- 仮面: 額から左の目を通って頬へ抜ける、1本の大きな割れ目
CK = [[(-6.4, 67.2), (-5.2, 65.4), (-3.2, 64.3), (-3.8, 63.2)], [(-6.4, 60.2), (-4.4, 59.6), (-5.4, 58.6), (-4.3, 57.2), (-5.4, 56.0), (-3.6, 54.4), (-3.0, 52.6), (-1.9, 51.4), (-2.6, 49.8)], [(-4.3, 57.2), (-2.6, 56.4), (-1.0, 56.9)]]
wrap(M, ['mask', 'cr_band', 'brow_l', 'cheek_l', 'lip', 'jaw_f', 'tusk_l', 'port_1'], lambda p: seam_(p, CK, 1.05, v=5.4))
for k, (x, y, z, w, h, r) in enumerate(((-7.8, 63.2, -11.4, 2, 2, (8, 12, 24)), (-9.4, 60.4, -10.8, 1.5, 2, (-10, 6, -18)), (-8.6, 57.0, -12.2, 1.5, 2, (6, 20, 14)), (-10.6, 63.8, -10.2, 1.5, 1.5, (0, -14, 40)))):    # 宙に留まる仮面の破片
    b = f'ab_shard_{k + 1}'; M.bone(b, 'head', (x, y, z)); C(b, b + '_p', (x - w / 2, y - h / 2, z - .5), (x + w / 2, y + h / 2, z + .5), lambda q: G.lit(G.ramp(FL, 4.2)) if q.face not in ('north', 'south') and (q.i + q.j) % 3 else G.irn(1.)(q), r, (x, y, z))
soulw(M, 'head', 'mask', (-5.4, 62.4, -11.4), 4); soulw(M, 'head', 'mask_b', (-6.2, 57.2, -11.6), 3)
# ---- 冠: 外側に高い白銀の尖り、中で燃える魂
c = np.array([0, 52.5, -3.]); P = lambda *v: c + np.array(v, float)
for g in (1, -1):
    for k, (x, z, L, o) in enumerate(((4.4, -7.4, 7.6, 2.0), (8., -4.6, 9.6, 4.2), (8., 3.4, 9.6, 4.2))): horn(M, 'head', f'ab_cr{k}{"rl"[g < 0]}', [P(x * g, 11.4, z), P((x + o * .75) * g, 11.8 + L * .5, z * 1.1), P((x + o * .9) * g, 11.8 + L, z * 1.06)], 1.5, 1, .4)
soulw(M, 'head', 'crown_a', P(0, 15.6, 0), 8)
# ---- 胴: 大錠から板へ走る割れ目
split(M, ['pec_r'], (3.2, 43), 7, 7, 3, w=.5); split(M, ['breast'], (0, 41), 7, 9, 4); split(M, ['ab_1', 'ab_2', 'ab_3'], (-1.5, 35), 7, 6.5, 5); split(M, ['trunk', 'back'], (2, 41), 8, 9, 6, faces=('south',)); split(M, ['cuisse_r'], (7, 20.5), 6, 5, 7); split(M, ['greave_r'], (6.4, 9.6), 6, 5, 8); split(M, ['vamb_r'], (16.5, 30.5), 6, 5, 9); split(M, ['pd_r'], (17.5, 48), 7, 6.5, 10, w=.5, faces=('north', 'south')); split(M, ['pd_r'], (0, 48), 7, 6.5, 11, faces=('east',)); split(M, ['hip_a_r'], (0, 23), 6, 6, 12, faces=('east',)); split(M, ['tasset_a_r', 'tasset_b_r', 'tasset_c_r'], (8.6, 19), 7, 6.5, 13)
gleam(M, ['bk_s_r', 'pd_gem_r', 'kgem_r', 'cr_key', 'cr_gr', 'cr_gl', 'cr_gsr', 'cr_gsl', 'hm_bowg'])
# ---- 肩: 外へ反る角2対と、燃える鋲
R_, O_ = (0, 0, -9), (13, 49.5, 0); t = lambda *p: turned(p, R_, O_); s = len(M.cubes)
for k, (z, L) in enumerate(((-4.4, 0), (4.4, 2.4))): horn(M, 'right_pauldron', f'ab_pd{k}', [t(21.6, 51, z), t(26.6, 53.4 + L * .4, z * 1.15), t(28.6, 58 + L, z * 1.25), t(27.4, 62 + L, z * 1.3)], 3, 1.5, .3)
soulw(M, 'right_pauldron', 'pd', t(16.5, 60.4, 0), 6); mirrored(M, s)
# ---- 背: 檻の上に扇に開く牢の格子
B = np.array([0, 40, 9.]); o = B + [0, 15.5, 1.6]
for k in range(5):
    a = math.radians(-56 + 28 * k); d = np.array([-math.sin(a), math.cos(a), 0]); L = 25 - 1.1 * abs(k - 2) ** 1.6; z = np.array([0, 0, .04 * (k % 2)]); horn(M, 'cage', f'ab_bar{k}', [o + d * 6 + z, o + d * (L - 3) + z, o + d * L + z], 2, 1, .1)
for j, r in enumerate((16.4,)):
    P_ = [o + np.array([-math.sin(a), math.cos(a), 0]) * r + [0, 0, .1] for a in np.radians(np.linspace(-56, 56, 5))]
    for i, (p, q) in enumerate(zip(P_, P_[1:])): G.seg(M, 'cage', f'ab_arc{j}_{i + 1}', p, q, 1, 1.5, G.irn(1.2), (0, 0, 1), .2)
[soulw(M, 'cage', f'cg{k}', B + [x, 23.6, z], 4) for k, (x, z) in enumerate(((9, 14), (-9, 14)))]
# ---- 鎖: 8本。先の枷に人魂が囚われている
q_ = lambda b: np.array(M.bones[b]['origin']); RING = 6.5
def tail_(b): return min(c['a'][1] for c in M.cubes if c['bone'] == b)
for k in range(1, 5): b = f'hang_{k}'; o_ = q_(b); soulw(M, b, f'hg{k}', [o_[0], tail_(b) + .9, o_[2]], 3, .7)
NEW = []
for k, (x, y, z, L) in enumerate(((11.2, 56.5, 20.5, 15), (-11.2, 56.5, 20.5, 12), (10.2, 47, 12.5, 20), (-10.2, 47, 12.5, 24))):
    n = f'hang_{k + 8}'; q = G.hang(M, n, 'chest', (x, y, z)); NEW.append(n); G.links(M, n, f'h{k + 8}_', [q, q - [0, L, 0]], 3, 5, .75); G.trinket(M, n, f'h{k + 8}_o', q - [0, L - .75, 0], G.circ(13, 2.8, (100, 150)), G.AU if k % 2 else G.IRN, (0, 40 * k, 0), 1., t=1.25); soulw(M, n, f'hg{k + 8}', q - [0, L + 4.9, 0], 3, .7)
# ---- 戦鎚: 鍵穴から火が噴き、歯が焼け、頭と石突きに角
H = q_('hammer'); A = lambda *p: H + np.array(p, float); split(M, ['hd_core', 'hd_t*', 'hd_face'], (H[0] + 7.5, H[1] + 22), 9, 9, 14, w=.5, faces=('north', 'south')); split(M, ['hd_b1'], (H[0] - 5, H[1] + 22), 6, 5, 15, faces=('north', 'south')); split(M, ['hd_edge'], (H[2], H[1] + 22), 6, 6, 16, faces=('east',))
for k, (y, e) in enumerate(((30.6, 1), (13.4, -1))):
    for j, z in enumerate((-2.8, 2.8)): horn(M, 'hammer', f'ab_fg{k}{j}', [A(12.6, y, z), A(15.8, y + 2.6 * e, z * 1.1), A(17.8, y + 6. * e, z * 1.1)], 2, 1, .4)
horn(M, 'hammer', 'ab_hb', [A(-6, 27, 0), A(-9.6, 30.4, 0), A(-10.4, 35, 0)], 2, 1, .4); horn(M, 'hammer', 'ab_hc', [A(-6, 17, 0), A(-9.6, 13.8, 0), A(-10.4, 9.4, 0)], 2, 1, .4)
soulw(M, 'hammer', 'hm_f', A(0, 24.6, -5.6), 4); soulw(M, 'hammer', 'hm_t', A(4.6, 31.4, 0), 6)
import gaol_boss as Z
V = Z.V; mem = {}
def more(K, name, L, loop, t, o, v):
    """足した4本の鎖: ふだんは揺れ、鎖の技では一緒に立ち上がって威嚇し、飛ばずに落ちて残る。仮面の破片は漂う"""
    key = (name, L); mem.setdefault(key, Z.dangle(K, NEW, L, loop, .9, dict(attack=((.7, 28),), slam=((1.1, 34),), chain=((1.2, 20), (1.5, 16)), hurt=((.05, 22),), lattice=((1.6, 32), (2.8, 34))).get(name, ())))(t, o, v); A = K.A; e = Z.env(t, L, loop)
    if name == 'chain':
        for i, b in enumerate(NEW):
            sd = 1 if i % 2 == 0 else -1; w = Z.ease(.3 + .07 * i, .8 + .07 * i, t) * (1 - Z.ease(1.18, 1.5, t))
            if w <= 0: continue
            d = Z.unit(V(sd * (1.25 - .4 * (i < 2)) + .14 * math.sin(8 * t + 2 * i), 1 - .4 * (i > 1), .5 + .14 * math.sin(7 * t + i))); a0 = V(sd * .15, -1, .25); c_ = Z.unit(a0) * math.cos(w * math.pi / 2) + V(sd * .5, .1, .9) * math.sin(math.pi * w) * .9 + d * math.sin(w * math.pi / 2); R = Z.near_pose(A, o, A.B[b]['parent'])[0]; o[b] = (R.T @ Z.turn(V(0, -1, 0), Z.unit(c_)) @ A.W0[b][0], None, None)
    g = dict(attack=lambda t: Z.bump(.66, .74, .9, 1.25, t), slam=lambda t: Z.bump(1.06, 1.14, 1.35, 1.7, t), hurt=lambda t: Z.bump(0, .08, .2, .48, t), transform=lambda t: .4 * Z.ease(.8, 1.8, t) * (1 - Z.ease(2.7, 2.95, t)), lattice=lambda t: Z.bump(1.56, 1.64, 1.8, 2.2, t) + Z.bump(2.76, 2.84, 3., 3.5, t)).get(name, lambda t: 0)(t)
    for i in range(4): s = 1.7 * i; o[f'ab_shard_{i + 1}'] = (Z.rz(6 * e * Z.sn(t, L, 1, s) + 14 * g * (-1) ** i) @ Z.ry(9 * e * Z.sn(t, L, 1, s + 1)), V((-.9, .2, -1.2, .6)[i] * 1.6 * g, .4 * e * Z.sn(t, L, 1, s) + (1.4, 2.2, -.6, -1.2)[i] * g, -.3 * e * Z.sn(t, L, 1, s + 2) - 1.6 * g), None)
def lattice(K, out):
    """戦鎚を真上へ高く掲げて止め (0.55 - 1.38)、1.60 に床を打つ。すぐに引き抜いて掲げ直し、2.80 にもう一度"""
    A = K.A; E, h1, h2 = 3.60, 1.60, 2.80; T, bump, ease = Z.T, Z.bump, Z.ease; R0 = K.arm['right']['hand']; P = Z.both(lambda t, o, v: Z.pads(K, o, .3), Z.hem(K)); D = ['keys'] + [f'hang_{k + 1}' for k in range(7)]; fx = Z.hide(M)
    up1 = dict(py=-.6, pz=3.6, lean=-13, yaw=-12, roll=4, hd=8, hy=8, rh=(14, 66, -4), axe=((.12, 1, .28), (0, .28, -1)), lh=(-14, 62, -8)); dn1 = dict(py=-7, pz=1.6, lean=32, yaw=7, roll=-2, hd=-20, hy=-4, rh=(11, 38, -19), axe=((-.1, -.04, -1), (0, -1, .04)), lh=(-22, 40, 3))
    up2 = dict(py=-.5, pz=3., lean=-14, yaw=15, roll=-5, hd=9, hy=-11, rh=(8, 67, -4), axe=((-.12, 1, .32), (0, .32, -1)), lh=(-17, 60, -5)); dn2 = dict(py=-8, pz=1., lean=36, yaw=-7, roll=3, hd=-23, hy=4, rh=(7, 39.5, -19), axe=((-.02, -.04, -1), (0, -1, .04)), lh=(-24, 38, 5)); still = lambda d, **k: dict(d, **k)
    kw = Z.poses(K, E, (.3, dict(py=-2.6, pz=1, lean=12, yaw=-10, hd=-6, hy=8, rh=(24, 40, -14), axe=((.1, 1, -.25), (1, -.1, 0)), lh=(-17, 34, -14))), (.85, still(up1, py=-.9, lean=-10)), (1.36, up1), (h1, dn1, 'hit'), (1.84, still(dn1, py=-6.7, lean=30)), (2.06, dict(py=-3, pz=2.4, lean=12, yaw=2, hd=-8, rh=(15, 50, -17), axe=((.05, .55, -.85), (0, -.85, -.55)), lh=(-16, 48, -14))), (2.36, still(up2, py=-.7)), (2.58, up2), (h2, dn2, 'hit'), (3.08, still(dn2, py=-7.6, lean=34)), (3.34, dict(py=-2.4, pz=1, lean=9, yaw=-2, hd=-4, rh=(21, 36, -14), axe=((.12, .85, -.5), (.8, -.3, -.2)), lh=(-21, 30, -8))), world_=True, rp=Z.pole(K, 'right', (1, 0, .2), E), lp=Z.pole(K, 'left', (-1, -.2, .2), E), sr=T((0, 0), (.3, 0), (.46, 2.4), (3.3, 2.4), (3.5, 0), (E, 0)), sl=T((0, 0), (.42, 0), (.58, -2.4), (3.18, -2.4), (3.36, 0), (E, 0)), lr=lambda t: 2.4 * (bump(.3, .37, .41, .46, t) + bump(3.3, 3.38, 3.43, 3.5, t)), ll=lambda t: 2.4 * (bump(.42, .49, .53, .58, t) + bump(3.18, 3.26, 3.3, 3.36, t)))
    Z.add(kw, py=lambda t: Z.jolt(t, h1, 1.) + Z.jolt(t, h2, 1.3), hr=lambda t: 1.4 * math.sin(50 * t) * (bump(.9, 1.1, 1.36, 1.5, t) + bump(2.36, 2.44, 2.6, 2.7, t)))
    def fire(t, o, v):
        for h, x, k in ((h1, 5., 1.), (h2, -1., 1.25)):
            if h - .01 < t < h + .4: u = (t - h + .01) / .41; Z.fxset(M, o, 'fx_impact', Z.ry(35 * u), V(x, .2, -38), V(2.4 + 2.6 * u, 3.4 * math.sin(math.pi * min(1, .3 + .7 * u)), 2.4 + 2.6 * u) * k * (1 - u ** 4))
            if h < t < h + .5: u = (t - h) / .5; Z.fxset(M, o, 'fx_ring', Z.ry(50 * u), V(x, .4, -38), V(1, .5, 1) * (1. + 4.4 * k * (1 - (1 - u) ** 2.4)) * (1 - ease(.7, 1, u)))
        o['jaw'] = (Z.rx(-Z.num(T((0, 0), (.85, 8), (1.36, 20), (h1, 2), (1.84, 4), (2.4, 24), (2.58, 26), (h2, 2), (3.1, 12), (E, 0))(t))), None, None); o['cage'] = (A.local('cage') @ Z.rx(Z.num(T((0, 0), (1.36, -4), (h1, 7), (1.8, -2), (2.5, -4), (h2, 8), (3.05, -2), (E, 0))(t))), None, None); e = Z.env(t, E, False)
        for k in range(3): p = 2.1 * k; o[f'soul_{k + 1}'] = (Z.ry(20 * e * Z.sn(t, E, 1, p)) @ Z.rz(9 * e * Z.sn(t, E, 2, p)), e * V(1.6 * Z.sn(t, E, 1, p), 2 * Z.sn(t, E, 2, p + 1), 1.3 * Z.sn(t, E, 1, p + 1.6)), V(1, 1 + .2 * e * Z.sn(t, E, 4, p), 1))
    base = Z.both(P, Z.dangle(K, D, E, False, 1.2, ((h1, 32), (h2, 36))), fire, fx); mk = lambda m: K.clip('lattice', E, more=Z.both(base, m), **kw); a, b = (Z.trail(K, mk, 'hammer', np.array(M.bones['hammer']['origin']) + V(0, 27, 0), h, 5.5, 52, back=.1, on=.07, off=.2) for h in (h1, h2))
    out.append(mk(lambda t, o, v: (a if t < 2.2 else b)(t, o, v)))
if __name__ == '__main__':
    def anims(): a = moves(M, Z, 'king', more, lattice); [print('   lattice 鎚の先', h, Z.far(type('K', (), dict(A=Z.ANIMS['lattice'][2].a, M=M)), 'lattice', ['hammer'], h)) for h in (1.6, 2.8)]; return a
    save(M, 'gaol', anims)
