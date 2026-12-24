#!/usr/bin/env python3
"""深淵の魂喰らいの巨蠍 mire_crawler: 黒い甲殻に骨のとげが並ぶ大蠍。八つの目、錆びた帯のはさみ、弧を描く尾の先に魂を閉じ込めた灯籠と結晶の毒針。"""
from abyss import *
M = Model('mire_crawler', 256, 2, SH, uvh=192); C, S, bone = M.C, M.S, M.bone; M.pad = 1
ob = lambda l=0., **k: ar(l, k=4, **k); sh_ = lambda l=0.: rim(ob(l), AR, 1, lift=.3, sides='tb'); hn = lambda u=0: soft(HO, .3 + 1.2 * u, k=3); RT_ = [(84, 52, 38), (120, 74, 52), (150, 98, 70), (180, 126, 92)]
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 12, 0)); bone('head', 'body', (0, 11.5, -10)); 
LEGS = [('front', -4.5, (27, -6), 15), ('mid_front', -.5, (28.5, 3.5), 17), ('mid_hind', 4, (26.5, 14), 17), ('hind', 8.5, (21.5, 25), 16)]
# ---- 胴: 段々の背甲
for k, (z0, z1, w, y0, y1) in enumerate([(-10, -5.5, 7.5, 8, 15), (-6, -1, 8.5, 7.5, 16.5), (-1.5, 4, 9, 7.5, 17.5), (3.5, 9, 8.5, 8, 18), (8.5, 13.5, 7, 9, 18)]):
    C('body', f'shell_{k + 1}', (-w, y0 + 2, z0), (w, y1, z1), sh_(.1 + .12 * (k % 2))); C('body', f'shell_t{k + 1}', (-w + 2.5, y1 - .5, z0 + .5), (w - 2.5, y1 + 1.25, z1 - .75), ob(.5)); S('body', f'shell_s{k + 1}', (w - .5, y0, z0 + .75), (w + 1, y0 + 5, z1 - .75), ob(.2), (0, 0, 8), (w, y0 + 5, z0))
    for j, x in enumerate((3, 6.5)): path(M, 'body', f'spn_{k + 1}{j + 1}', (min(x, w - 1), y1 + (.9 if j == 0 else -.2), (z0 + z1) / 2), [((.25 + .35 * j, 1, .15), 1.5, 2), ((.1, 1, .6), .9, 2)], hn, mirror=True)
C('body', 'belly', (-6, 6.5, -9), (6, 11, 12), lambda q: glowc(2.4 + rnd(q.i, q.j)) if q.face == 'down' and q.j % 9 == 0 else ob(-.3)(q)); C('body', 'seam_g', (-7, 11, -5), (7, 14.5, 8), glowc and (lambda q: glowc(3)))
# ---- 頭: 八つの目と口器
EY = ['..............................', '..............................', '...oo....................oo...', '...oo....................oo...', '........oo..........oo........', '........oo..........oo........', '......oo..oo......oo..oo......', '......oo..oo......oo..oo......', '..............................']
C('head', 'head', (-7.5, 7.5, -18), (7.5, 14, -9.5), art(ob(.2), EY, 7.5, 14, .5, {'o': 5})); C('head', 'head_t', (-6.5, 13.5, -17), (6.5, 15.5, -9), ob(.5)); C('head', 'head_f', (-4.5, 6.5, -18.75), (4.5, 8.5, -15), ob(.5))
S('head', 'eye_c', (7, 10.75, -17), (7.75, 12.25, -15), lambda q: glowc(4.8)); S('head', 'eye_big', (2, 10, -18.6), (4, 12, -17.75), lambda q: glowc(5) if q.face == 'north' and min(edge(q)) >= 1 else ramp(LV, 1.4))
for k, (x, z) in enumerate([(2.5, -14), (5, -11.5)]): path(M, 'head', f'hsp_{k + 1}', (x, 15.2, z), [((.2, 1, -.1), 1.25, 1.75), ((.1, 1, .5), .8, 1.75)], hn, mirror=True)
for s, n in side2(): bone(f'{n}_fang', 'head', (2.75 * s, 8, -18)); path(M, f'{n}_fang', f'fa_{n[0]}', (2.75 * s, 8, -17.5), [((.4 * s, -.3, -1), 2.75, 3), ((.1 * s, -1, -.5), 2, 2.5), ((-.5 * s, -1, .1), 1.25, 2)], lambda u: ob(.4) if u < .8 else hn(.6)); bone(f'{n}_palp', 'head', (6 * s, 8, -16)); path(M, f'{n}_palp', f'pa_{n[0]}', (6 * s, 8, -16), [((.4 * s, -.5, -1), 1.75, 2.5), ((-.2 * s, -1, -.3), 1.25, 2.5)], lambda u: ob(.4 + .4 * u))
# ---- 脚 4組
for s, n in side2():
    for k, (nm, z, (fx_, fz), kh) in enumerate(LEGS):
        a, b, c = f'{n}_{nm}_leg', f'{n}_{nm}_shin', f'{n}_{nm}_foot'; h = np.array([8.5 * s, 10.5, z]); m = f'{n[0]}{k + 1}'; bone(a, 'body', h); bone(b, a, h - [0, 11, 0]); bone(c, b, h - [0, 21, 0]); f = np.array([fx_ * s, 0, fz], float); F1 = f + [-3.5 * s, 7.5, 0]
        knee = limb(M, a, b, h - [0, 21, 0], F1, (.1 * s, 1, 0)); R, t = world(M, c); M.bones[c]['rot'] = euler(R.T @ turnm(np.array([0, -1., 0]), unitv(f - t))); L3 = float(np.linalg.norm(f - t)); T_ = lambda B, nn, y0, y1, w, p, o: C(B, nn + m, o + [-w / 2, -y1, -w / 2], o + [w / 2, -y0, w / 2], p)
        T_(a, 'coxa_', -1.5, 3, 5, ob(.1), h); T_(a, 'fem_', 2, 11.5, 3.75, ob(.3), h); T_(b, 'kn_', -1.75, 1.75, 4.5, ob(.6), h - [0, 11, 0]); T_(b, 'tib_', 1, 10.5, 3.25, ob(.1), h - [0, 11, 0]); T_(c, 'tar_', -1, L3 - 2, 2.75, ob(.3), h - [0, 21, 0]); T_(c, 'clw_', L3 - 2.5, L3, 1.75, ob(.7), h - [0, 21, 0]); o = h - [0, 11, 0]; sd = np.array(world(M, b)[0].T @ [0, 1, 0]); path(M, b, f'lsp_{m}', o + sd * 1.5, [(sd, 1.25, 2.5)], hn)
        o = h - [0, 21, 0]; path(M, c, f'toe_{m}', o + [0, -L3 + 1, 0], [(world(M, c)[0].T @ [1. * s, -.18, -.2], 1.5, 2.25)], lambda u: ob(.5))
# ---- はさみ
for s, n in side2():
    A, B, Cc = f'{n}_arm', f'{n}_forearm', f'{n}_claw'; h = np.array([6. * s, 10.5, -12.5]); bone(A, 'body', h); bone(B, A, h - [0, 9, 0]); bone(Cc, B, h - [0, 18, 0]); m = n[0]; T1 = np.array([(18.5 if s > 0 else 14.5) * s, 11.5, -19.5 - 2 * (s < 0)]); limb(M, A, B, h - [0, 18, 0], T1, (.6 * s, 1, -.2)); R, _ = world(M, Cc); M.bones[Cc]['rot'] = euler(R.T @ basis((.12 * s, -.12, -1), (0, 1, 0)))
    T_ = lambda BB, nn, y0, y1, w, p, o: C(BB, nn + m, o + [-w / 2, -y1, -w / 2], o + [w / 2, -y0, w / 2], p); T_(A, 'pa1_', -1.5, 9, 4, ob(.2), h); T_(B, 'pk_', -2.25, 2.25, 5, ob(.5), h - [0, 9, 0]); T_(B, 'pa2_', 1, 8, 4.25, ob(.2), h - [0, 9, 0]); T_(B, 'pg_', 7, 10, 3, lambda q: glowc(4), h - [0, 9, 0])
    o = h - [0, 18, 0]; D = lambda nn, a, z, p, b=Cc, *r: C(b, nn + m, o + a, o + z, p, *r); ck = lambda l, sd: (lambda q: hot(q, sd, .07, .5, 5) or ob(l)(q))                      # Cc の +Y が前、+Z が上
    D('cl_', (-4.5, .5, -4.5), (4.5, 10, 4.5), ck(.2, 3)); D('cl_t_', (-3.5, 1.5, 4), (3.5, 9, 5.75), ob(.5)); D('cl_band_', (-5, 7.5, -5), (5, 10, 6.25), lambda q: ramp(BO, 1.6) if q.i % 6 in (3, ) and q.j == q.h // 2 else soft(RT_, .1)(q)); D('cl_g_', (-3.5, 9.5, -3.25), (3.5, 11, 3.25), lambda q: glowc(4.6))
    D('up_a_', (-3.5, 10, .75), (3.5, 16, 5.25), ob(.4)); D('up_b_', (-2.75, 15.5, .75), (2.75, 20, 4.25), ob(.3), Cc, (-14, 0, 0), [float(v) for v in o + [0, 15.5, 3]]); D('up_c_', (-1.75, 19.25, -.25), (1.75, 23, 2.75), ob(.6), Cc, (-26, 0, 0), [float(v) for v in o + [0, 18, 3]])
    j = f'{n}_pincer'; bone(j, Cc, o + [0, 9.5, -2.5], (-12, 0, 0)); D('lo_a_', (-3, 9.5, -4.75), (3, 15.5, -1.25), ob(.1), j); D('lo_b_', (-2.25, 15, -4.5), (2.25, 19, -1.75), ob(.4), j); D('lo_c_', (-1.25, 18.5, -4), (1.25, 21, -2), ob(.6), j)
    for i in range(4): D(f'ct_{i + 1}_', (-1.75 + .2 * i, 11.5 + 2 * i, -1.5), (1.75 - .2 * i, 12.75 + 2 * i, -.4), hn(.6), j)
    for i in range(2): D(f'cu_{i + 1}_', (-1.5, 12.5 + 3 * i, -.4), (1.5, 13.5 + 3 * i, 1), hn(.6))
    bone(f'{n}_claw_fire', Cc, o + [0, 5, 5.5]); upright(M, f'{n}_claw_fire'); flame(M, f'{n}_claw_fire', f'cf_{m}', o + [0, 5, 5.5], 4, 5, 50 + s, 2, 2)
# ---- 尾
TP = [np.array(p, float) for p in [(0, 14.5, 12), (0, 19.5, 18), (0, 26, 22), (0, 33.5, 23), (0, 40.5, 20.5), (0, 45, 14.5), (0, 46, 7)]]; tb = 'body'
for k, (p, q) in enumerate(zip(TP, TP[1:])):
    b = f'tail_{k + 1}'; bone(b, tb, p); tb = b; d = q - p; L = float(np.linalg.norm(d)); w = 9 - .55 * k; bk = np.array([0, d[2], -d[1]]) * -1; n_ = unitv(np.cross((1, 0, 0), d)); r = euler(basis(d, n_)); o = [float(v) for v in p]; bx = lambda nn, a, z, pt: C(b, f'{nn}{k + 1}', p + a, p + z, pt, r, o)
    bx('tg_', (-w * .33, -.8, -w * .33), (w * .33, 1.4, w * .33), lambda q: glowc(4.4 + rnd(q.i, q.j) * .6)); bx('ts_', (-w / 2, 1.1, -w * .42), (w / 2, L - .4, w * .42), sh_(.2 + .1 * (k % 2)))
    out = np.sign(n_ @ np.array([0, p[1] - 28, p[2] - 8]) or 1); z0 = w * .42 * out; bx('tt_', (-w * .3, 1.75, min(z0, z0 + 1.2 * out)), (w * .3, L - 1, max(z0, z0 + 1.2 * out)), ob(.6)); dd = n_ * out; m = p + d * .6 + dd * (w * .42 + 1)
    for s, mm_ in side2(): path(M, b, f'tsp_{k + 1}{mm_[0]}', m + [w * .3 * s, 0, 0], [(dd + [.35 * s, 0, 0], 1.5, 2), (dd + [.1 * s, 0, 0] + d / L * .5, .9, 2)], hn)
tip = TP[-1]; bone('stinger', tb, tip); C('stinger', 'st_cap', tip + [-3.5, -3.5, -4.5], tip + [3.5, 3.5, 2.5], ob(.4)); C('stinger', 'st_cap2', tip + [-2.5, -4.75, -4], tip + [2.5, -3, 1], ob(.7)); path(M, 'stinger', 'st_sp', tip + [0, 3.2, -2.5], [((0, 1, -.2), 1.5, 2.5), ((0, 1, .5), .9, 2)], hn)
IB = [mix(c, (24, 26, 34), .3) for c in IS]; lt = tip + [0, -4.5, -1.5]; bone('tail_lantern', 'stinger', lt, (-14, 0, 0)); lamp(M, 'tail_lantern', 'tl', lt, 7, 8, IB, post=2); C('tail_lantern', 'st_a', lt + [-1.5, -13.25, -1.5], lt + [1.5, -9.5, 1.5], lambda q: glowc(4.6 - .15 * q.j)); C('tail_lantern', 'st_b', lt + [-1, -16.5, -1], lt + [1, -13, 1], lambda q: glowc(4 - .2 * q.j), (-20, 0, 0), [float(v) for v in lt + [0, -13, 0]]); C('tail_lantern', 'st_c', lt + [-.5, -19, -.5], lt + [.5, -16.25, .5], lambda q: glowc(5), (-20, 0, 0), [float(v) for v in lt + [0, -13, 0]])
bone('lantern_fire', 'tail_lantern', lt - [0, 1.5, 0]); upright(M, 'lantern_fire'); flame(M, 'lantern_fire', 'lf', lt - [0, 9.5, 0], 14, 24, 61, 2, 5)
hangchain(M, 'tail_4', 'small_lantern', (-5, 36, 21.5), 5, IB); lamp(M, 'small_lantern', 'sl', (-5, 31, 21.5), 3.5, 4, IB)
bone('tail_chain', 'tail_1', (4, 17, 14)); chain1(M, 'tail_chain', 'tch', [(4.75, 22, 17.5), (5.75, 17, 12), (8.5, 14, 6)], IB, 1.5, 2.5)
burst_(M, 'fx_flash', (0, 30, 0), 3, [(math.sin(a) * r, y, math.cos(a) * r, w, w, 1) for a, r, y, w in ((0, 0, 0, 3), (1, 3, 2, 1.5), (2.1, 4, -2, 1.5), (3.3, 3, 3, 2), (4.4, 5, 1, 1.5), (5.4, 4, -3, 1.5), (.5, 6, 0, 1.5), (3.8, 6, -1, 1.5))])
if __name__ == '__main__':
    import abyss_big; finish(M, abyss_big.scorpion)
