#!/usr/bin/env python3
"""守護者 ocean_seraph: 六枚の水の翼を持つ人魚の竜。右手に水晶の槍。1ユニット = 1ドット (頭と宝石は2ドット)。"""
from ocean import *
M = Model('ocean_seraph', 256, 2, OCEAN_SHADE, uvh=256); bone = M.bone; M.pad = 1
def C(*a, **k): M.C(*a, **{'dens': 1, **k})
def S(*a, **k): M.S(*a, **{'dens': 1, **k})
TL = [(18, 52, 66), (32, 84, 98), (50, 118, 130), (78, 152, 158), (124, 192, 190)]       # 青緑のうろこ
PL_ = [(78, 128, 128), (112, 164, 156), (150, 198, 184), (190, 224, 206)]                # 腹の明るい板
AN = [(104, 50, 44), (154, 78, 64), (196, 108, 86), (230, 150, 120)]                     # 角のサンゴ
scale_ = lambda lift=0.0: rock(0, 0, lift=lift, cs=TL)
def plate(lift=0.0, chev=True):
    """腹の板: 下の縁が V 字の影になる"""
    def f(q):
        if q.face in ('up', 'down'): return ramp(PL_, 2 if q.face == 'up' else .4)
        c = abs(q.i + .5 - q.w / 2); d = q.h - 1 - q.j - (q.w / 2 - c) * .45 * (q.face == 'north')
        return ramp(PL_, 2.0 + lift + (rnd(q.i // 2, q.j, q.n) - .5) * .9 + (.7 if q.j == 0 else 0) - (1.5 if chev and d < -.2 else .5 if c < .6 else 0) * (q.face == 'north'))
    return f
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 34, 0)); bone('neck', 'body', (0, 52, .5)); bone('head', 'neck', (0, 61, -1.5)); bone('jaw', 'head', (0, 60.5, -3)); bone('heart', 'body', (0, 47, -5.5)); bone('motes', 'root', (0, 6, 0))
# ---- 胸と腹
C('body', 'chest', (-7.5, 43, -4), (7.5, 53, 5), scale_()); S('body', 'chest_plate', (.02, 44.5, -5.75), (6.75, 52, -3.5), scale_(.45), (0, -8, 0), (0, 48, -4.5)); S('body', 'chest_low', (.5, 41.5, -5), (6, 45, -2.5), scale_(.2), (0, 0, 14), (2, 43, -4)); S('body', 'collar', (2.5, 51, -4.5), (7, 54.5, 4.5), scale_(.5), (0, 0, -14), (4, 52, 0)); C('body', 'back', (-5, 40, 4), (5, 54, 6.5), scale_(-.4))
C('body', 'abdomen', (-5.5, 33, -3), (5.5, 44, 4), scale_(-.35)); S('body', 'flank', (4.5, 35, -2.5), (6.25, 43, 3), scale_(-.1), (0, 0, -6), (5, 39, 0))
for k in range(4): C('body', f'belly_{k + 1}', (-3.5, 41.25 - 3 * k - 1, -4.4 + .15 * k), (3.5, 45 - 3 * k - 1, -2.5), plate())
S('body', 'hip', (4.25, 31, -3.75), (7.5, 36.5, 3.25), scale_(.3)); C('body', 'pelvis', (-5, 30, -3.25), (5, 34, 3.75), scale_(-.2))
def dropp(q):
    if q.face != 'north': return None
    y, ax = q.y - 47, abs(q.x); w = 2.5 * math.sqrt(max(0, 1 - ((y + 1) / 2.6) ** 2)) if y < -1 else 2.5 * (1 - (y + 1) / 5.2) ** .8 if y < 4.2 else -1
    if ax > w + .5: return None
    return ramp(TL, .4) if ax > w - .1 or y < -3.4 else glo(4 if -1.6 < q.x < -.4 and -1 < y < 1 else 2.9 - .5 * abs(q.x - .5) - .35 * y / 2)
C('heart', 'drop', (-3, 43, -7), (3, 52, -6), dropp, dens=2); M.cubes[-1]['name'] = 'heart_drop'
# ---- 首: 前が明るい板
for k, (y, z, w) in enumerate([(51.5, .5, 7.5), (54.5, 0, 7), (57.5, -.75, 6.5)]): C('neck', f'neck_{k + 1}', (-w / 2, y, z - 3), (w / 2, y + 3.75, z + 3.5), scale_(-.1)); C('neck', f'neck_plate_{k + 1}', (-w / 2 + 1.25, y - .25, z - 4), (w / 2 - 1.25, y + 3.25, z - 2.5), plate(.2))
for k, (y, z) in enumerate([(54, 4), (57.5, 3.25)]): C('neck', f'neck_spine_{k + 1}', (-.5, y, z), (.5, y + 2.5, z + 2.5), coralp(AN, y, y + 3), (-25, 0, 0), (0, y, z))
# ---- 頭: 竜
s2 = rock(0, 0, lift=.15, cs=TL); hs = lambda l: rock(0, 0, lift=l, cs=TL)
C('head', 'skull', (-3.75, 60, -7), (3.75, 66.5, 2.5), s2, dens=2); C('head', 'snout', (-2.5, 61, -13), (2.5, 64.25, -6.5), hs(.3), dens=2); C('head', 'nose', (-2.75, 62.75, -13.5), (2.75, 65, -10.75), lambda q: ramp(TL, 0) if q.face == 'north' and 1 <= abs(q.x) < 2 and 63.5 <= q.y < 64.25 else hs(.55)(q), dens=2); C('head', 'bridge', (-1.5, 63.75, -11), (1.5, 66, -5), hs(.5), (10, 0, 0), (0, 64, -8), dens=2)
S('head', 'brow', (1, 65, -8.25), (4.25, 66.75, -3), hs(.75), (0, 0, -10), (2.5, 66, -6), dens=2); S('head', 'eye', (3.5, 63.25, -7), (4, 65, -4.25), lambda q: glo(4 if q.face == 'east' and q.i > 1 else 3), dens=2); S('head', 'eye_front', (1.75, 63.5, -7.25), (3.75, 65, -6.5), lambda q: glo(4) if q.face == 'north' and q.y < 65.2 - abs(q.x - 3.5) * .5 else ramp(TL, 0), dens=2); S('head', 'cheek', (3, 60, -6.5), (4.5, 63, 0), hs(.3), dens=2)
for k, z in enumerate((-12, -9.75, -7.75)): S('head', f'tooth_{k + 1}', (1.75, 60, z - .5), (2.5, 61.25, z + .25), lambda q: ramp(PL_, 3), dens=2)
C('jaw', 'jaw', (-2.25, 58.75, -12), (2.25, 60.75, -2), hs(.05), dens=2); C('jaw', 'chin', (-1.75, 57.5, -12.25), (1.75, 59.5, -9.25), hs(.35), dens=2); C('jaw', 'throat', (-2.5, 57.5, -5.5), (2.5, 60.25, 0), plate(0, False), dens=2)
for k, (y, z, h) in enumerate([(66, -4.5, 4), (66.5, -1.5, 5), (65.5, 1.5, 4)]): C('head', f'crest_{k + 1}', (-.75, y, z - .75), (.75, y + h, z + .75), water(1.4, 3.8, 'y', y, y + h), (-28 - 12 * k, 0, 0), (0, y, z), dens=2)
for k, (y, z, a, b_) in enumerate([(65, -1, 18, 40), (63.5, -.5, 2, 45), (61.75, -.5, -14, 45), (60.5, -1, -30, 40)]): S('head', f'gill_{k + 1}', (3.75, y - .5, z - .5), (3.75 + 6 - .8 * k, y + .5, z + .5), lambda q: ramp(AN, 1 + 2 * (abs(q.x) - 3.75) / 6 + (rnd(q.i, q.j, q.n) - .5) * .6), (0, -b_, a), (3.75, y, z), dens=2)
S('head', 'gill_web', (4, 60.5, -.25), (7.5, 65, .25), lambda q: None if q.w <= 1 else ramp(TL, 2.4 + .8 * rnd(q.i, 3)), (0, -42, 0), (3.75, 63, -.5), dens=2)
coral(M, 'head', 'antler_r', (2.25, 66, -2), (.42, 1, .3), 1.5, 'A', AN, 0, True, dens=1); coral(M, 'head', 'antler_l', (-2.25, 66, -2), (-.42, 1, .3), 1.5, 'A', AN, 0, False, dens=1)
rib = lambda k: water(1.6 + .3 * k, 3.4, k=2.5)
for s, n in ((1, 'right'), (-1, 'left')): tube(M, f'ribbon_{n}', 'head', [(3 * s, 64.5, 2), (5.5 * s, 65.5, 6), (6.5 * s, 68.5, 10), (9.5 * s, 70, 13), (10.5 * s, 73.5, 16)], [1.5, 1.5, 1.25, 1], rib, (0, 2), dens=2); tube(M, f'whisker_{n}', 'head', [(3 * s, 61.5, 1.5), (5.5 * s, 60, 5), (8.5 * s, 61, 8.5), (11 * s, 60, 12)], [1.25, 1.25, 1], rib, (0,), dens=2)
# ---- 尾: 右 (+X) へ曲がってから左へ巻く。前の面が水晶
def tailp(k):
    f, g = water(1.0, 2.5, k=4, rim=.6), scale_(-.1 - .05 * k); return lambda q: f(q) if q.face == 'north' or q.face in ('east', 'west') and q.w - 1 - q.i < q.w * .35 and q.face == 'west' or q.face == 'east' and q.i > q.w * .62 else g(q)
TP = [(0, 33, 0), (1, 26.5, -.5), (4, 20.5, 0), (6.5, 14.5, 1), (6.25, 9, 2), (3, 5.5, 2.5), (-2, 4.5, 3), (-6.5, 6.5, 3), (-10, 10, 3)]
TB = tube(M, 'tail', 'body', TP, [10, 8.75, 7.75, 6.75, 6, 5, 4, 3], tailp, (0, 2, 4, 6), over=.14, dens=1)
for k, (b, p, d) in enumerate([('tail_a', (3.5, 26, 3.5), (.5, .4, 1)), ('tail_b', (8.5, 18, 3.5), (.8, .5, .6)), ('tail_c', (5, 3.5, 5), (.3, -.6, .8)), ('tail_d', (-2, 6.5, 4), (-.2, 1, .3))]): bush(M, b, f'polyp_{k + 1}', p, 1, AN, 3, k, 2.5, 30, 1, d)
def fin(b, name, poly, bars, z, rot_=(0, 0, 0), o=None, cs=AN):
    web(M, b, name + '_web', 'z', poly, z, finp(cs, JE, 3), 1, rot_, o, 255, 1)
    for k, (p, q, w) in enumerate(bars): L = math.dist(p, q); a = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])); r = euler(rot(rot_) @ rot((0, 0, a))); o_ = np.array(o if o is not None else (0, 0, 0), float); c = o_ + rot(rot_) @ (np.array([*p, z]) - o_); C(b, f'{name}_bar_{k + 1}', (c[0] - .3, c[1] - w / 2, c[2] - w / 2), (c[0] + L, c[1] + w / 2, c[2] + w / 2), scale_(.1), r, c)
for s, n in ((1, 'r'), (-1, 'l')):
    m = lambda P: [(s * x, y) for x, y in P]
    fin('body', f'hipfin_{n}', m([(5, 34), (12, 29), (15.5, 21.5), (13, 23), (12, 21.5), (10.5, 24), (9, 22.5), (8, 25.5), (6.5, 24), (5, 28)]), [(m([(5.5, 34.5)])[0], m([(12, 29.5)])[0], 2), (m([(12, 30)])[0], m([(15.5, 21)])[0], 1.75)], 0, (0, -24 * s, 0), (5 * s, 33, 0))
fin('tail_b', 'tailfin_r', [(9, 17), (14, 14), (16.5, 8.5), (14, 10), (12.5, 8), (11, 11), (9, 10)], [((8.5, 17), (14, 14.5), 1.5), ((14, 15), (16.5, 8), 1.25)], 1.5); fin('tail_b', 'tailfin_l', [(2, 15), (-2, 13), (-4, 7.5), (-2, 9), (-.5, 7.5), (.5, 10), (2, 9.5)], [((2.5, 15.5), (-2, 13.5), 1.5), ((-2, 14), (-4, 7), 1.25)], 1.5)
bone('tail_fin', 'tail_d', (-10, 10, 3)); fin('tail_fin', 'fluke', [(-9.5, 9), (-8, 16), (-13, 25), (-14, 21), (-15.5, 20), (-16, 16.5), (-19, 16.5), (-19.5, 14), (-23.5, 15.5), (-19, 9.5), (-13, 8.5)], [((-9.5, 9), (-8.5, 16.5), 2), ((-8.5, 16), (-13, 25.5), 1.75), ((-10, 9), (-17.5, 9), 2), ((-17, 9), (-24, 15.5), 1.75)], 3)
# ---- 翼: 骨の折れ線と、扇に広がる羽。根元は青紫、先は白い水
WG = [(58, 78, 158), (78, 120, 200), (86, 172, 206), (138, 212, 214), (206, 242, 234)]
def feather(x0, L, seed, s):
    """x0: 根元の x。u = 0 根元 -> 1 先"""
    def f(q):
        if q.face in ('east', 'west'): return None
        u = (q.x - x0) / L; j, h = (q.j, q.h) if q.face in ('north', 'south') else ((0, 6) if q.face == 'up' else (5, 6))
        if s < 0: j = h - 1 - j                                                                  # 左の翼は 180 度近く回して置くので上下が逆
        if u > 1 - .042 * int(j * 6 / h + .5): return None                                          # 先は段々に細くなる
        i = int(u * L); v = .2 + 3.6 * u + (rnd(i // 2, j // 2, seed, 4) - .5) * 1.1 + (.9 if j == 0 else .6 if j == h // 2 and rnd(i // 4, seed) > .35 else 0)
        return glo(v, WG)
    return f
def wing(name, piv, bars, tips, sweep, k0):
    for s, n in ((1, 'right'), (-1, 'left')):
        b = f'{name}_{n}'; bone(b, 'body', (piv[0] * s, piv[1], 4.5), (0, sweep * s, 0))
        for k, (p, q, w) in enumerate(tips):                                                      # 羽 (先に描く)
            L = round(math.dist(p, q)); a = math.degrees(math.atan2(q[1] - p[1], (q[0] - p[0]) * s)); z = 5.4 + .22 * (k % 3) + .02 * k; C(b, f'{name}_f{k + 1}_{n[0]}', (p[0] * s, p[1] - w / 2, z), (p[0] * s + L, p[1] + w / 2, z + 1), feather(p[0] * s, L, k + k0, s), (0, 0, a), (p[0] * s, p[1], z))
        for k, (p, q) in enumerate(zip(bars, bars[1:])):
            L = math.dist(p, q); a = math.degrees(math.atan2(q[1] - p[1], (q[0] - p[0]) * s)); w = 3.25 - .4 * k; C(b, f'{name}_bar{k + 1}_{n[0]}', (p[0] * s - .8, p[1] - w / 2, 4.6 - .05 * k), (p[0] * s + L + .4, p[1] + w / 2, 7.1 + .05 * k), scale_(.15), (0, 0, a), (p[0] * s, p[1], 5.5))
        p = bars[-2]; C(b, f'{name}_spur_{n[0]}', (p[0] * s - 1, p[1] + .5, 4.9), (p[0] * s + 1, p[1] + 5, 6.9), water(2, 3.8, 'y', p[1], p[1] + 5), (0, 0, -8 * s), (p[0] * s, p[1], 5.9))
K_ = lambda P, c: [((x - c[0]) * .86 + c[0], (y - c[1]) * .86 + c[1]) for x, y in P]
def W_(name, c, bars, tips, sweep, k0): b = K_(bars, c); wing(name, c, b, [(K_([p], c)[0], K_([q], c)[0], w) for p, q, w in tips], sweep, k0)
W_('wing_a', (4.5, 50.5), [(5, 51), (15.5, 56), (20.5, 67), (32, 74)], [((13, 53), (21, 48.5), 6), ((15, 55), (29.5, 53.5), 6), ((17, 58), (37, 58.5), 7), ((19, 62), (42.5, 65), 7), ((21, 66.5), (46, 74), 7), ((25, 69.5), (47, 82), 5)], 20, 0)
W_('wing_b', (4.5, 46.5), [(5, 47), (18, 48.5), (28, 53.5), (39, 51.5)], [((12, 46.5), (20, 38), 6), ((17, 47.5), (27.5, 38.5), 6), ((21, 49), (35, 38.5), 6), ((24, 50.5), (42, 41), 6), ((27, 51.5), (47.5, 45), 6), ((29, 52), (52, 50), 5)], 12, 10)
W_('wing_c', (4, 39), [(4, 40), (16, 40.5), (24, 40), (30, 33.5)], [((11, 39.5), (16.5, 28.5), 5), ((15, 39.5), (23, 28), 5), ((19, 39.5), (30, 27.5), 5), ((23, 38.5), (36.5, 27), 5)], 8, 20)
# ---- 腕
AU, AF, AF2 = (.5, -.82, -.28), (.32, -.78, -.54), (.34, -.86, -.38)
for s, n, f in ((1, 'right', AF), (-1, 'left', AF2)): bone(f'{n}_arm', 'body', (9 * s, 50, 0), euler(basis((-AU[0] * s, -AU[1], -AU[2]), (0, 0, 1)))); child(M, f'{n}_forearm', f'{n}_arm', (9.5 * s, 41, 0), basis((-f[0] * s, -f[1], -f[2]), (0, 0, 1)))
S('right_arm', 'shoulder', (6, 47, -3.75), (12.5, 53, 3.75), scale_(.35)); S('right_arm', 'shoulder_top', (6.75, 52, -3), (11.5, 54, 3), scale_(.6)); S('right_arm', 'upper', (7.25, 41, -2.5), (11.75, 48, 2.5), scale_(-.05))
def cuff(q):
    u = (q.y - 30.5) / 9; k = u + (rnd(q.i, q.n, F(q)) - .5) * .5
    return ramp(AN, 1.5 + rnd(q.i, q.j) + (.6 if q.j == q.h - 1 else 0)) if k < .55 else ramp(PL_, 1 + rnd(q.i, q.j)) if k < .72 else scale_(.3)(q)
S('right_forearm', 'fore', (6.75, 30.5, -3), (12.5, 41.5, 3), cuff); S('right_forearm', 'fore_rim', (6.25, 29.5, -3.5), (13, 32, 3.5), lambda q: ramp(AN, 1.8 + rnd(q.i, q.j, q.n)))
coral(M, 'right_forearm', 'arm_coral_r', (12, 32, 0), (.5, 1, -.1), 1.25, 'Y', AN, 0, True, dens=1); coral(M, 'left_forearm', 'arm_coral_l', (-12, 32, 0), (-.5, 1, -.1), 1.25, 'Y', AN, 0, dens=1)
C('right_forearm', 'hand_r', (7.5, 25, -2.5), (11.75, 30, 2.5), scale_(.3)); C('right_forearm', 'fingers_r', (7.75, 24.5, -3.75), (11.5, 28, -1.5), scale_(.6)); C('left_forearm', 'hand_l', (-11.5, 26, -2), (-7.75, 30, 2), scale_(.3))
for k in range(3): x = -11.75 + 1.5 * k; C('left_forearm', f'finger_{k + 1}', (x, 23, -2.25), (x + 1.25, 26.75, -.75), scale_(.5), (-16, 0, 0), (x, 26.5, -1.5)); C('left_forearm', f'claw_{k + 1}', (x + .1, 20.25, -2), (x + 1.1, 23.5, -1), lambda q: ramp(PL_, 2.6), (14, 0, 0), (x, 23.5, -2.5))
C('left_forearm', 'thumb', (-7.75, 23.5, -2.5), (-6.5, 28, -1), scale_(.5), (0, 0, 12), (-7, 28, -1.5))
# ---- 槍
G = np.array([9.6, 27, -.5]); child(M, 'spear', 'right_forearm', G, basis((.68, -.5, -.54), (-.3, .4, -.8))); print('槍を持つ手', at(M, 'right_forearm', G).round(1), '穂先', (at(M, 'right_forearm', G) + 38 * unitv((.68, -.5, -.54))).round(1)); hb = tone([(84, 44, 46), (124, 66, 62), (164, 92, 82), (196, 124, 106)], base=1.7)
def K(n, x0, x1, y0, y1, t, p, r=0, o=None, **k): C('spear', n, G + (x0, y0, -t / 2), G + (x1, y1, t / 2), p, (0, 0, r), G + ((*o, 0) if o else (0, 0, 0)), **k)
K('shaft', -1, 1, -20, 14, 2, scale_(.4)); K('shaft_ring', -1.6, 1.6, -13, -9.5, 3.2, hb); K('shaft_spur', -2.2, 2.2, -11, -10, 1.4, hb); K('butt', -1.5, 1.5, -22, -19.5, 3, hb); K('socket', -1.75, 1.75, 11.5, 15, 3.5, hb); K('socket_b', -2.25, 2.25, 14.5, 17, 3, hb)
def gemp(q): return glo(3.9 - .16 * (q.i + q.j)) if q.face in ('north', 'south') and min(edge(q)) >= 2 else hb(q)
K('guard', -3, 3, 16.5, 22.5, 3.5, gemp, dens=2)
bl = lambda k: water(1.5, 3.9, 'y', G[1] + 18, G[1] + 40, k=3, rim=1.1)
for s, n in ((1, 'a'), (-1, 'b')):
    X = lambda a, b: tuple(sorted((s * a, s * b))); K(f'horn_{n}1', *X(2, 6), 16.5, 18.5, 2, hb, 18 * s, (2 * s, 17)); K(f'horn_{n}2', *X(4.5, 6.25), 12.5, 17.5, 1.9, hb, 14 * s, (5 * s, 18)); K(f'prong_{n}1', *X(2, 6.5), 21, 23.5, 1.8, bl(0), 10 * s, (2 * s, 22)); K(f'prong_{n}2', *X(5, 7), 21.5, 28.5, 1.7, bl(1), -6 * s, (6 * s, 22)); K(f'prong_{n}3', *X(4, 5.5), 27, 30, 1.6, bl(2), 22 * s, (5 * s, 28))
K('blade_a', -2.5, 2.5, 21.5, 31, 2, bl(3)); K('blade_b', -1.75, 1.75, 30.5, 35, 1.9, bl(4)); K('blade_c', -1, 1, 34.5, 37.5, 1.8, bl(5)); K('blade_d', -.5, .5, 37, 39.5, 1.2, bl(6)); K('ridge', -.5, .5, 23, 36, 2.8, lambda q: glo(3.9))
# ---- まわりの水: 渦と泡
foam = lambda q: glo(3 + 1.2 * rnd(q.i, q.j, q.n)) if rnd(q.i, q.j, q.n, 5) > .12 else None
for k, (a, y, r, L, h) in enumerate([(35, 9, 15, 5, 2), (52, 6.5, 15.5, 6, 2), (70, 4.5, 15, 5, 1.5), (-20, 3, 14.5, 6, 1.5), (-38, 4, 15, 7, 2), (-56, 6, 15, 5, 1.5), (160, 3.5, 13, 6, 1.5), (185, 5, 13, 5, 1.5)]): t = math.radians(a); p = (math.sin(t) * r, y, -math.cos(t) * r); C('motes', f'foam_{k + 1}', (p[0] - L / 2, y, p[2] - .5), (p[0] + L / 2, y + h, p[2] + .5), foam, (0, -a, 14 if a > 0 else -14), p, dens=1)
for k, (x, y, z, s) in enumerate([(-12, 20, -7, 2.5), (-15, 22.5, -4, 1.5), (-10, 25, -8, 1.5), (13, 18, -8, 1.5), (9, 3, -10, 1.5), (-7, 1.5, -9, 1.25)]): C('motes', f'bubble_{k + 1}', (x - s / 2, y - s / 2, z - s / 2), (x + s / 2, y + s / 2, z + s / 2), glass(AQ, 1.8), (0, 25 * k, 0), (x, y, z), dens=2)
geyser(M, 'fx_burst', (0, 48, 0), 5, [(0, -2, 6, 8, 40), (8, 3, 16, 6, 28), (-8, 2, 16, 6, 30), (1, 9, 18, 6, 24), (16, -5, 30, 5, 16), (-16, -4, 30, 5, 17), (6, -14, 30, 5, 18), (-7, -13, 30, 5, 15), (11, 13, 34, 4, 13), (-10, 13, 34, 4, 13)], dens=2)
if __name__ == '__main__':
    A = []
    try: import ocean_big; A = ocean_big.seraph(M)
    except ImportError: pass
    settle(M).save(HERE + '/ocean_seraph', A)
