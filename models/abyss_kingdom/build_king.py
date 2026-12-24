#!/usr/bin/env python3
"""深淵の王 abyss_king: 枝のように伸びた黒い冠をいただく骸骨の王。胸の肋骨の奥で魂の火が燃え、頭の後ろに炎の翼、裾の燃える外套。右手に逆手の大剣、左手に王笏、肩から鎖でつながれた二つの冠が浮く。"""
from abyss import *
M = Model('abyss_king', 512, 2, SH, uvh=256); C, S, bone = M.C, M.S, M.bone; M.pad = 1
P = lambda l=0., **k: ar(l, k=7, **k); gr = lambda p, w=2, **k: rim(p, GL, w, **k); PU = [(48, 28, 74), (84, 46, 128), (134, 82, 188), (190, 144, 232)]
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 49, 0)); bone('chest', 'body', (0, 54, 0)); bone('head', 'chest', (0, 73, -1)); bone('core', 'chest', (0, 58, 0)); bone('crown_fire', 'head', (0, 93, -2)); bone('cloth_front', 'body', (0, 47, -7)); bone('cloth_back', 'chest', (0, 72, 8), (-9, 0, 0))
for s, n in side2():
    bone(f'{n}_arm', 'chest', (20 * s, 68.5, 0)); bone(f'{n}_pauldron', 'chest', (15 * s, 71, 0)); bone(f'{n}_forearm', f'{n}_arm', (20 * s, 54, 0)); bone(f'{n}_leg', 'root', (7.5 * s, 47, 0)); bone(f'{n}_shin', f'{n}_leg', (7.5 * s, 26, -.5)); bone(f'{n}_foot', f'{n}_shin', (7.5 * s, 5.5, 0))
    bone(f'{n}_wingfire', 'head', (7 * s, 84, 6), (0, 16 * s, 0)); bone(f'cloth_{n}', 'body', (8 * s, 48, 0), (0, 0, 7 * s)); bone(f'{n}_cape', 'chest', (13 * s, 72, 6), (-7, 0, 13 * s))
RH, LH = np.array([36.5, 58, -11]), np.array([-37, 55, -11]); limb(M, 'right_arm', 'right_forearm', (20, 39, 0), RH, (1, -.8, .7)); limb(M, 'left_arm', 'left_forearm', (-20, 39, 0), LH, (-1, -.8, .7)); feet(M, 7.5, 5.5, lambda s: (12 * s, 5.5, -2 * s), 16)
# ---- 頭蓋と冠
skull(M, 'head', (0, 76, -2), 2, open_=.15); C('chest', 'neck', (-4, 66, -5), (4, 76, 3), tone(BO, (6, 2), .6))
def band(q):
    if q.face in ('up', 'down'): return VOID if q.face == 'up' else P(0)(q)
    if q.j in (0, 1, q.h - 1): return P(.8)(q)
    k = q.i % 12
    if 4 <= k < 8 and 4 <= q.j < 8: return glowc(4.7 - .4 * (k + q.j - 8) / 2) if q.i // 12 % 2 == 0 else lit(ramp(PU, 3 - (k + q.j - 8) * .4))
    return P(.2)(q)
C('head', 'crown_band', (-9, 88.5, -11), (9, 94.5, 7), band); C('head', 'crown_gem', (-2.5, 88.5, -12.75), (2.5, 93.5, -10.5), gemsq(AR, 1, 5.2), (0, 0, 45), (0, 91, -11.5)); C('head', 'crown_drop', (-1.75, 85, -12), (1.75, 89, -10.75), P(.5)); C('head', 'crown_drop2', (-.75, 83, -11.75), (.75, 85.5, -10.75), P(.7))
for k, x in enumerate((-90, 90, 180)): r = rot((0, x, 0)); o = np.array([0, 91.5, -2]) + r @ [0, 0, -9]; C('head', f'crown_gem{k + 2}', o - [1.75, 1.75, .75], o + [1.75, 1.75, .75], gemsq(AR, 1, 5), (0, x, 0), [float(v) for v in o])
sp = lambda u: P(.2 + .7 * u)
def spike(n, x, z, H, w, out, mir): path(M, 'head', f'spike_{n}', (x, 93.5, z), [((out[0], 1, out[1]), w, H * .4), ((-out[0] * .6, 1, -out[1] * .6), w * .8, H * .33), ((out[0] * .2, 1, out[1] * .2), w * .55, H * .27)], sp, mirror=mir)
spike('f', 0, -10, 19, 3, (.0, -.25), 0); spike('b', 0, 6, 17, 3, (0, .25), 0); spike('s', 8.25, -2, 18, 2.75, (.3, 0), 1); spike('cf', 8, -10, 14, 2.5, (.3, -.2), 1); spike('cb', 8, 6, 14, 2.5, (.3, .2), 1)
for k, (x, z) in enumerate([(4.25, -10.4), (4.25, 6.4), (8.4, -6), (8.4, 2.25)]): S('head', f'spike_l{k + 1}', (x - .75, 93.5, z - .75), (x + .75, 99, z + .75), sp(.6))
S('head', 'twig_a', (9.25, 99, -10.75), (12.25, 100.5, -9.25), sp(.6), (0, 0, 40), (9.25, 99.5, -10)); C('head', 'twig_b', (-3.5, 101, -11.5), (0, 102.5, -10.25), sp(.6), (0, 0, -38), (0, 101.5, -11)); flame(M, 'crown_fire', 'cf', (0, 93, -2), 14, 13, 3, 3, 4)
# ---- 炎の翼
def wfire(s, x0, y0, W, H, seed):
    def f(q):
        if q.face not in ('north', 'south'): return None
        u, v = abs(q.x - x0) / W, (q.y - y0) / H; k = int((v * H - u * H * .85 + 60) / 1.5); d = v - .62 * u - .06; r = rnd(k, seed); lim = .55 + .45 * r
        if u > lim or d < -.16 or d > .44 - .16 * u or (u > lim * .6 and rnd(int(u * W), k, seed) > .8): return None
        return glowc(max(.8, 4.9 - 3.4 * u - 2.6 * abs(d - .08) + (rnd(int(u * W / 2), k, seed, 3) - .5) * 1.6))
    f.cut = True; return f
for s, n in side2():
    for k, (z, t, W, H) in enumerate([(6, 0, 36, 34), (8, 14, 30, 28)]): x0 = 5 * s; C(f'{n}_wingfire', f'wf_{n[0]}{k + 1}', *mm(s, (5, 78 + 2 * k, z), (5 + W, 78 + 2 * k + H, z + .5)), wfire(s, x0, 78 + 2 * k, W, H, 5 + k), (0, t * s, -14 * k * s), (5 * s, 82, z))
# ---- 胴: 肋骨と魂の火
C('chest', 'back', (-12, 52, 3), (12, 72, 8), P(0)); C('chest', 'back_in', (-9, 50, 2), (9, 69, 3.5), void); fc = fires((0, 56, -5), 5.3, .4, 5)
C('core', 'fire_a', (-7.5, 50, -3.5), (7.5, 63, 2), fc); C('core', 'fire_b', (-4, 60, -4), (4, 69, 1), fires((0, 58, -5), 5.2, .32, 5)); C('core', 'fire_c', (-5, 49, -4.75), (5, 55, -3), lambda q: glowc(4.9 + .3 * rnd(q.i // 2, q.j // 2)))
for k, y in enumerate((64.5, 61, 57.5, 54)): S('chest', f'rib_{k + 1}', (2.5 + .5 * (k == 3), y, -7), (11 - .5 * k, y + 2, -4), P(.35), (0, 7, -8), (2, y, -6)); S('chest', f'ribs_{k + 1}', (9.5 - .5 * k, y + .5, -6), (12 - .5 * k, y + 2.75, 4), P(.1))
C('chest', 'sternum', (-1.5, 60, -7.75), (1.5, 69, -5.75), P(.5)); C('chest', 'sternum_t', (-.75, 57, -7.5), (.75, 60.5, -6.25), P(.6))
dots = lambda q: glowc(4.6) if q.face == 'north' and q.i % 9 in (4, 5) and q.j in (3, 4) else P(.5)(q)
S('chest', 'collar', (.25, 68.5, -8.5), (11, 72.5, -5), dots, (0, 0, 16), (0, 69, -7)); S('chest', 'collar_t', (6, 71, -6), (10, 76, 6), P(.2), (0, 0, -18), (7, 71, 0)); C('chest', 'collar_c', (-2.5, 66, -9), (2.5, 70, -6), P(.7), (0, 0, 45), (0, 68, -8)); C('chest', 'collar_b', (-9, 70, 6), (9, 77, 8), P(.2))
for s, n in side2(): hangchain(M, 'chest', f'{n}_chest_chain', (12.5 * s, 70, -9), 15, IS, 3, 5, 1)
# ---- 腰
C('body', 'waist', (-8, 46, -4.5), (8, 52, 5), P(-.2)); C('body', 'belt', (-9.5, 45.5, -6), (9.5, 49.5, 6), lambda q: lb(q)); C('body', 'buckle', (-3, 44, -8), (3, 51, -5.5), gemsq(GL, 2, 5)); C('body', 'buckle_s', (-4, 45.5, -7.5), (4, 49.5, -5.75), gold); C('body', 'buckle_d', (-1.5, 42.5, -7.75), (1.5, 44.5, -6), gold); C('body', 'pelvis', (-8.5, 41, -5), (8.5, 46, 5), P(-.2))
step_ = lambda q: ramp(GL, 2.5 + (rnd(q.i // 2, q.j // 2, q.n) - .5)) if q.face == 'north' and (lambda y, x: y < 31 + x * 1. + 2 or edge(q)[1] < 2)(q.y, math.floor(abs(q.x - 4.5) / 3) * 3) or q.face != 'north' and min(edge(q)) < 1 else P(.3)(q)
S('cloth_right', 'tasset', (3.5, 30, -8.5), (12, 49, -6.5), step_, (-7, 0, 0), (8, 49, -7)); S('cloth_right', 'tasset_s', (10.5, 34, -7), (12.5, 48, 6), gr(P(.1), 2), (0, 0, 8), (11, 48, 0)); S('cloth_right', 'tasset_k', (10, 46.5, -9), (13.5, 51, -5.5), gold)
S('cloth_right', 'coat', (3.5, 16, -6), (13, 44, -5.5), soulrag(TL, 16, 8, 26, 5, 1, .2), (-6, 0, 0), (8, 44, -6)); S('cloth_right', 'coat_s', (12.5, 12, -6), (13, 46, 8), soulrag(TL, 12, 9, 24, 6, 1, .1), (0, 0, 10), (12.5, 46, 0))
pt = lambda y0, w, cs, l: (lambda f: (setattr(f, 'cut', True), f)[1])(lambda q: None if q.y < y0 + abs(q.x) * 1.6 + 2.5 * rnd(q.i // 2, 7) else ember.cloth(cs, l)(q)); C('cloth_front', 'tabard', (-6, 17, -7.5), (6, 46, -7), rag(TL, 17, 9, 4, 1, .3)); C('cloth_front', 'tabard_b', (-3.5, 26, -8.5), (3.5, 44.5, -8), pt(26, 3.5, PC, .2))
# ---- 肩
for s, n in side2():
    b, m, r, o = f'{n}_pauldron', n[0], (0, 0, -10 * s), (15 * s, 71, 0); B = lambda nm, a, z, p, b=b, r=r, o=o: C(b, nm + m, *mm(s, a, z), p, r, o)
    B('pd_', (11, 72, -9), (25, 79, 9), P(.3)); B('pd_t_', (12, 79, -7), (22, 82, 7), P(.5)); B('pd_u_', (13, 82, -5), (18.5, 84, 5), P(.7)); B('pd_l_', (12, 68, -8), (24, 72, 8), P(0)); B('pd_r_', (10.5, 70.75, -10), (27, 73, 10), gold); B('pd_e_', (25.5, 72, -7), (27.5, 76, 7), gold); B('pd_i_', (9.5, 72, -9.5), (12, 85, 9.5), gold); B('pd_k_', (9, 69.5, -11.5), (14.5, 75.5, -9), gemsq(GL, 2, 5))
    for k, (x, z, h, t) in enumerate([(14.5, 1, 8, .1), (18.5, -2, 9, .25), (22, 1, 8, .5)]): path(M, b, f'horn_{m}{k + 1}', (x * s, 81 - 1.2 * k, z), [((t * s, 1, .1), 3, h * .45), ((-.12 * s, 1, .05), 2.25, h * .4), ((-.35 * s, 1, 0), 1.25, h * .3)], lambda u: soft(AR, .2) if u < .4 else soft(HG, u))
    C(b, f'pd_rag_{m}', *mm(s, (12, 57, -8), (26, 69, -7.5)), rag(TL, 57, 7, 11, 1, .3), (0, 0, 2 * s), (18 * s, 69, -8)); C(b, f'pd_rag2_{m}', *mm(s, (25, 56, -7), (25.5, 69, 8)), rag(TL, 56, 7, 12, 1, .2), (0, 0, 8 * s), (25 * s, 69, 0)); C(b, f'pd_rag3_{m}', *mm(s, (12, 56, 8), (26, 69, 8.5)), rag(TL, 56, 7, 13, 1, .1))
    # 鎖でつながれて浮く小さな冠
    ct = np.array([33. * s, 88 + 4 * (s < 0), 2]); c0 = np.array([24. * s, 77, 3]); bone(f'{n}_crown_chain', b, c0); chain1(M, f'{n}_crown_chain', f'cc_{m}', [c0, c0 + [5 * s, -.5, 0], ct - [2 * s, 1, 0]], IS, 3, 5, 1); bone(f'{n}_crown', b, ct, (0, 0, -12 * s)); D = lambda nm, a, z, p, r=(0, 0, 0), o=None: C(f'{n}_crown', nm + m, ct + a, ct + z, p, r, o and [float(v) for v in ct + o])
    D('sc_band_', (-5, 0, -5), (5, 4, 5), lambda q: VOID if q.face == 'up' else glowc(4.6) if q.face != 'down' and abs(q.i - q.w / 2 + .5) < 2 and 2 <= q.j < 6 else P(.3)(q)); D('sc_bot_', (-5.5, -1, -5.5), (5.5, .75, 5.5), P(.6))
    for k, (x, z, h) in enumerate([(-4.25, -4.25, 8), (4.25, -4.25, 8), (-4.25, 4.25, 8), (4.25, 4.25, 8), (0, -4.5, 10), (0, 4.5, 10)]): D(f'sc_sp{k + 1}_', (x - .75, 3.5, z - .75), (x + .75, h, z + .75), P(.7))
# ---- 外套
C('cloth_back', 'cape', (-15, 4, 8.5), (15, 74, 9), soulrag(TL, 4, 16, 28, 21, 1, .1))
for s, n in side2(): C(f'{n}_cape', f'cape_{n[0]}', *mm(s, (11, 3, 6), (28, 73, 6.5)), soulrag(TL, 3, 18, 30, 22, 1, .25), (0, -18 * s, 0), (13 * s, 72, 6)); bone(f'{n}_hip_chain', f'{n}_cape', (20 * s, 42, 4)); R, _ = world(M, f'{n}_hip_chain'); M.bones[f'{n}_hip_chain']['rot'] = euler(R.T); q = np.array([20. * s, 42, 4]); chain1(M, f'{n}_hip_chain', f'hc_{n[0]}', [q, q + [6 * s, -7, -2], q + [14 * s, -12, -3]], IS, 3, 5, 1)
# ---- 腕
S('right_arm', 'arm', (16, 52, -4), (24, 69, 4), P(.1)); S('right_forearm', 'fore', (15.5, 42, -4.5), (24.5, 55, 4.5), P(.2)); S('right_forearm', 'fore_r', (15, 41.5, -5), (25, 44, 5), gold); S('right_forearm', 'fore_t', (15, 53, -5), (25, 55, 5), gold); S('right_forearm', 'fore_s', (24, 45, -2.5), (25.5, 52, 2.5), P(.5)); S('right_forearm', 'hand', (16, 35.5, -4), (24, 42, 4), P(.1))
for k in range(4): S('right_forearm', f'finger_{k + 1}', (14.5, 35.5, -4.25 + 2.15 * k), (17.5, 40.5, -2.4 + 2.15 * k), P(.7 - .3 * (k % 2)))
# ---- 脚
S('right_leg', 'thigh', (3, 25, -4.5), (12, 46, 4.5), P(-.1)); S('right_shin', 'shin', (3, 6, -4.5), (12, 26, 4.5), P(.1)); S('right_shin', 'knee', (2.5, 23, -6.5), (12.5, 31, -4), gemsq(GL, 2, 0) if 0 else gr(P(.4))); S('right_shin', 'knee_g', (5.5, 24.5, -7.5), (9.5, 29.5, -6), gemsq(GL, 1, 4.6)); S('right_shin', 'knee_l', (4.5, 18, -6), (10.5, 23.5, -4), gr(P(.3), 1)); S('right_shin', 'knee_d', (6.5, 15, -5.75), (8.5, 18.5, -4), gold); S('right_shin', 'ankle', (2.25, 7, -5.25), (12.75, 9.5, 5.25), gold)
S('right_foot', 'foot', (2, 0, -7), (13, 7.5, 6.5), P(0)); S('right_foot', 'toe', (2.5, 0, -13), (12.5, 5, -6.5), P(.3)); S('right_foot', 'toe_t', (3.5, 4.5, -10), (11.5, 6.75, -6), P(.5))
# ---- 大剣 (逆手)
H = hold(M, 'sword', 'right_forearm', RH, (.02, -1, -.05), (0, -.05, 1)); A = lambda n, a, z, p, *r: C('sword', n, H + a, H + z, p, *r); fz = lambda v: [float(x) for x in v]
A('grip', (-1.5, -17, -1.5), (1.5, 6, 1.5), lb); A('pommel', (-3, -23, -2.5), (3, -17, 2.5), gemsq(AR, 2, 5), (0, 0, 45), fz(H + [0, -20, 0])); A('pommel_a', (-1.5, -26, -1.5), (1.5, -23, 1.5), P(.6)); A('pommel_s', (-5, -21.5, -1.5), (5, -18.5, 1.5), P(.5)); A('neck_s', (-2.5, 5, -2.5), (2.5, 8, 2.5), P(.5))
A('boss', (-4, 8, -2.75), (4, 16, 2.75), gemsq(AR, 2, 5.2), (0, 0, 45), fz(H + [0, 12, 0])); A('boss_b', (-6, 9, -2), (6, 16, 2), P(.2))
for s, m in ((1, 'a'), (-1, 'b')): path(M, 'sword', f'quillon_{m}', H + [5 * s, 12, 0], [((1 * s, -.1, 0), 4.5, 4), ((1 * s, .1, 0), 3.75, 3.5), ((.4 * s, 1, 0), 3, 5), ((-.15 * s, 1, 0), 1.75, 3)], lambda u: P(.2 + .4 * u)); path(M, 'sword', f'quillon_t{m}', H + [8 * s, 11, 0], [((.4 * s, -1, 0), 2, 3)], lambda u: P(.7))
A('rica', (-4.5, 15, -1.75), (4.5, 23, 1.75), lambda q: glowc(4.6) if q.face in ('north', 'south') and abs(q.i - q.w / 2 + .5) < 2 and rnd(q.j // 2, 5) > .25 else P(.2)(q)); A('rica_s', (-6.5, 18, -1.5), (6.5, 21, 1.5), P(.4)); soulblade(M, 'sword', 'bl', H + [0, 21, 0], 35.5, 15, 2.5, .58, 5, .3)
# ---- 王笏
G = hold(M, 'scepter', 'left_forearm', LH, (0, 1, 0)); B = lambda n, a, z, p, b='scepter', *r: C(b, n, G + a, G + z, p, *r); win = gemsq(GL, 2, 5)
B('rod', (-1.25, -48, -1.25), (1.25, 17, 1.25), P(.3)); B('sfoot', (-2.75, -52.5, -2.75), (2.75, -46.5, 2.75), lambda q: glowc(4.8) if min(edge(q)) >= 3 and q.face not in ('up', 'down') else gold(q)); B('sfoot_b', (-1.75, -54, -1.75), (1.75, -52.5, 1.75), gold); B('sfoot_t', (-2, -46.5, -2), (2, -44.5, 2), gold)
B('node', (-3, 17, -3), (3, 23, 3), lambda q: glowc(4.8) if min(edge(q)) >= 3 and q.face not in ('up', 'down') else gold(q)); B('node_t', (-3.75, 22.5, -3.75), (3.75, 24.5, 3.75), gold); B('node_b', (-2, 15, -2), (2, 17, 2), gold); B('cup', (-3.5, 24.5, -3.5), (3.5, 27, 3.5), P(.4))
for k in range(4): a = math.radians(45 + 90 * k); d = np.array([math.cos(a), 0, math.sin(a)]); path(M, 'scepter', f'prong_{k + 1}', G + [0, 25.5, 0] + d * 4, [(d + [0, .6, 0], 2.25, 3), ((d * .1 + [0, 1, 0]), 2, 4.5), ((-d * .5 + [0, 1, 0]), 1.25, 2)], lambda u: P(.3 + .4 * u))
OB = G + [0, 31.5, 0]; bone('orb', 'scepter', OB); ORB = ['............', '............', '.##..##.....', '.##..##..#..', '............', '...#........', '..####......', '..#.#.#.....', '............', '............', '............', '............']
C('orb', 'orb_a', OB - 3, OB + 3, lambda q: lit(LV[1]) if q.face != 'up' and 0 <= q.j - 2 < 12 and ORB[(q.j) % 12][q.i % 12] == '#' else glowc(3.7 + 1.6 * rnd(q.i // 3, q.j // 3, F(q)))); C('orb', 'orb_b', OB + [-2.5, 3, -2.5], OB + [2.5, 4.25, 2.5], lambda q: glowc(4.9 - rnd(q.i, q.j) * .5))
for k, (x, y, z) in enumerate([(26, 16, -14), (-24, 24, -12), (-20, 10, -16), (28, 34, 8), (-44, 40, 6), (20, 104, 6), (-22, 108, 8)]): bone(f'spark_{k + 1}', 'root', (x, y, z), (0, 30 * k, 0)); C(f'spark_{k + 1}', f'spark_{k + 1}_c', (x - 1, y - 1, z - 1), (x + 1, y + 1, z + 1), lambda q, k=k: glowc(2 + k % 3))
import abyss_big; abyss_big.king_fx(M)
if __name__ == '__main__': finish(M, abyss_big.king)
