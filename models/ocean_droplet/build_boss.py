#!/usr/bin/env python3
"""ボス ocean_leviathan: 水面から半身を起こした海竜。右手に鎖の巻いた錨、胸に渦の水玉、足元に触手4本と尾。1ユニット = 1ドット (頭は2ドット)。"""
from ocean import *
M = Model('ocean_leviathan', 512, 2, OCEAN_SHADE, uvh=512); bone = M.bone; M.pad = 1
def C(*a, **k): M.C(*a, **{'dens': 1, **k})
def S(*a, **k): M.S(*a, **{'dens': 1, **k})
BS = [(20, 38, 52), (38, 64, 78), (60, 94, 104), (88, 126, 130), (126, 164, 160)]        # 体の青緑
BE = [(54, 108, 122), (90, 150, 156), (128, 186, 182), (176, 218, 206)]                 # 腹の明るい板
HN = CO[:3] + [(226, 134, 112), (150, 196, 196), (120, 212, 230), (206, 248, 252)]      # 角: サンゴから水晶へ
RK = lambda moss=.12, lift=0.0, pink=0.0, **k: rock(moss, .02, pink, lift, cell=3, **k)
BD_ = lambda lift=0.0, pink=.05: rock(.03, 0, pink, lift, BS, 3)
rust = lambda lift=0.0: rock(.06, .03, 0, .3 + lift, RS, 2)
def belly(k):
    """腹の板: 下の縁が V 字"""
    def f(q):
        if q.face != 'north': return ramp(BE, 2.2 if q.face == 'up' else .5 + .8 * rnd(q.i, q.j, q.n))
        c = abs(q.i + .5 - q.w / 2); d = q.h - 1 - q.j - (q.w / 2 - c) * .4
        if d < 0: return ramp(BE, .3) if d > -1 else ramp(BE, 1.5 + rnd(q.i // 2, q.j, k))
        if rnd(q.i // 2, q.j // 2, k, 5) > .965: return glo(3.6)
        return ramp(BE, 1.35 + 1.1 * (1 - q.j / q.h) + (rnd(q.i // 3, q.j // 4, k) - .5) * 1.0 + (.8 if q.j == 0 else 0) + (.35 if c < 1 else 0))
    return f
ice = lambda y0, y1, lo=1.2: water(lo, 3.9, 'y', y0, y1, k=2.4, rim=.7)
def spk(b, name, p, d, w, h, paint=None, steps=3, dens=1, tw=0):
    """段々に細くなるとげ (水晶の爪・歯・とげ)"""
    x, y, z = [float(v) for v in p]; R = aim(d, tw); g = 1 / dens; paint = paint or ice(y, y + h)
    for k in range(steps): s = max(g, round(w * (1 - k / steps) / g) * g); C(b, f'{name}_{k + 1}', (x - s / 2, y + h * k / steps - (.5 if k == 0 else .01), z - s / 2), (x + s / 2, y + h * (k + 1) / steps, z + s / 2), paint, R, (x, y, z), dens=dens)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 2, 6)); bone('belly', 'body', (0, 28, 4)); bone('chest', 'belly', (0, 45, 4)); bone('head', 'chest', (0, 67, -9)); bone('jaw', 'head', (0, 65, -14), (-27, 0, 0)); bone('heart', 'chest', (0, 46.5, -7)); bone('splash', 'root', (0, 0, 4)); bone('drops', 'head', (0, 90, -18))
# ---- 胴: 水面から立ち上がる太い柱
for b, n, w, y0, y1, z0, z1 in [('body', 'seg_1', 12.5, 0, 12, -5, 18), ('body', 'seg_2', 11.5, 11, 22, -5.5, 15.5), ('body', 'seg_3', 10.5, 21, 32, -5, 13), ('belly', 'seg_4', 9.5, 30, 41, -4, 11.5), ('belly', 'seg_5', 11, 39, 48, -3.5, 12)]:
    C(b, n, (-w, y0, z0), (w, y1, z1), BD_(-.15, .07)); S(b, n + '_side', (w - 2.5, y0 + 1, z0 + 5), (w + 1.5, y1 - 1.5, z1 - 3), BD_(.1, .1))
for k, (b, w, y0, y1, z) in enumerate([('body', 9, 0, 9, -7.5), ('body', 8.5, 7, 17, -7.9), ('body', 8, 15, 25, -7.6), ('body', 7.25, 23, 33, -7), ('belly', 6.75, 31, 40, -6.2), ('belly', 6.5, 37.5, 45, -5.6)]): C(b, f'belly_{k + 1}', (-w, y0, z), (w, y1, z + 3.5), belly(k))
S('body', 'scute', (7.5, 8, -8.5), (13.5, 21, -2), RK(.05, -.2, .16)); S('body', 'scute_b', (8.25, 22, -7), (12.5, 31, -2), RK(.05, -.1, .1)); S('belly', 'scute_c', (7, 32, -6), (11, 40, -1), RK(.05, 0, .06)); barn(M, 'body', 'barn_b1', (-10, 17, -8.5), 3, 'n', 1, 1); barn(M, 'body', 'barn_b2', (-12, 13, -8.5), 2, 'n', 1, 1)
for k, (y, z) in enumerate([(12, 17), (22, 15), (32, 12.5), (41, 12)]): spk('body' if y < 30 else 'belly', f'dorsal_low_{k + 1}', (0, y, z), (0, .5, 1), 3, 6, coralp(PK, y, y + 6), 2)
# ---- 胸と肩
C('chest', 'chest', (-16, 50, -5), (16, 67, 13), BD_(.05, .02)); C('chest', 'ribs', (-12.5, 44, -3.5), (12.5, 51, 12), BD_(-.35)); C('chest', 'hump', (-13, 65, -5), (13, 73, 13), RK(.2, .1)); C('chest', 'hump_top', (-8, 72, -3), (8, 76, 10), RK(.25, .3)); S('chest', 'back_plate', (2, 52, 12), (14, 66, 15.5), RK(.12, 0)); S('chest', 'trap', (7, 66, -9), (15, 74, 2), RK(.12, .3), (0, 0, -10), (11, 68, 0))
S('chest', 'pec', (1.5, 54, -10), (15.5, 65, -4), RK(.3, .35), (0, 0, 5), (8, 60, -6)); S('chest', 'pec_low', (6.5, 51, -9), (15, 55.5, -3.5), RK(.1, .1), (0, 0, 14), (9, 54, -6)); C('chest', 'sternum', (-3, 55, -9), (3, 66, -4), belly(8))
OC = np.array([0, 46.5, -7.])
def orb(q):
    d = np.array([q.x, q.y, q.z]) - OC; r = math.hypot(d[0], d[1])
    if q.face == 'north':
        a = math.atan2(d[1], d[0]); s = (a / (2 * math.pi) - r / 5.2) % 1; v = 1.0 + (1.9 if s < .3 else .7 if s < .5 else 0) + (.9 if r > 6 else 0) + (1.2 if r < 1.2 else 0) + (rnd(q.i // 2, q.j // 2, 5) - .5) * .5
        if 2.5 < d[0] < 5 and 2.5 < d[1] < 5 and abs(d[0] - d[1]) < 1.6: v = 4
        return glo(v)
    return glo(1.4 + .15 * d[1] + (noise(q, 3) - .5) * 1.2 + (.7 if min(edge(q)) == 0 else 0))
for k, (x, y, z) in enumerate([(7.5, 4.5, 4), (6, 6.5, 4), (4.5, 7.5, 4), (6.5, 4, 5), (5, 5.5, 5), (4, 4, 6)]): C('heart', f'orb_{k + 1}', OC - (x, y, z), OC + (x, y, z), orb, dens=2)
for s, n in ((1, 'r'), (-1, 'l')):                                                             # 水玉を抱えるあばら
    for k, (y, dy) in enumerate([(50, -.25), (46.5, -.12), (43, .08)]):
        p = (13 * s, y, -3.5); spk('chest', f'rib_{n}{k + 1}', p, (-.62 * s, dy, -1), 3.5, 11, rust(.3), 3)
fall = lambda seed: lambda q: None if q.face not in ('north', 'south') or q.y < 27 + 9 * rnd(q.i, seed, 3) else glo(1.8 + 2 * rnd(q.i, seed) + (rnd(q.i, q.j // 3, seed) - .5) * 1.3)
bone('falls', 'heart', (0, 41, -11)); [C('falls', f'fall_{k + 1}', (x, 26, z), (x + w, 41.5, z + 1), fall(k)) for k, (x, w, z) in enumerate([(-6.5, 4, -11.6), (3, 5, -11.8)])]; [M.cubes[-1 - k].update(alpha=205) for k in range(2)]
# 背びれ: とげと水の膜
def sail(q): return glo(1.0 + 2.2 * rnd((q.i + q.j) // 3, q.n, 2) + (rnd(q.i, q.j, q.n) - .5) * 1.2)
SP = [((-2, 73), (4, 92)), ((6, 73), (17, 90)), ((12, 67), (31, 77)), ((13, 58), (33, 61)), ((13, 50), (28, 47))]
for k, (p, q) in enumerate(SP):
    L = math.dist(p, q); d = (0, q[1] - p[1], q[0] - p[0]); spk('chest', f'sail_{k + 1}', (0, p[1], p[0]), d, 3.5, L, RK(0, -.6), 4)
    if k < 4: a, b_ = SP[k + 1]; m = [((q[i] * .55 + b_[i] * .45) * .86 + (p[i] + a[i]) / 2 * .14) for i in (0, 1)]; lerp = lambda u, v, t: tuple(u[i] + (v[i] - u[i]) * t for i in (0, 1)); web(M, 'chest', f'sail_web_{k + 1}', 'x', [p, lerp(p, q, .9), lerp(lerp(p, q, .8), m, .5), tuple(m), lerp(lerp(a, b_, .8), m, .5), lerp(a, b_, .9), a], 0, sail, 1, alpha=225, dens=1)
# ---- 首と頭
C('chest', 'neck_a', (-10, 59, -13), (10, 71, 0), BD_(.1)); C('chest', 'neck_plate', (-7, 57, -14.5), (7, 67, -11), belly(9)); C('head', 'neck_b', (-8.5, 62, -18), (8.5, 73, -8), BD_(.2))
hs = lambda l=0.0, moss=.06: rock(moss, 0, 0, l, OS, 2)
C('head', 'skull', (-9, 66, -27), (9, 76, -11), hs(.1), dens=2); C('head', 'skull_top', (-7, 75, -25), (7, 78.5, -11), hs(.4, .1), dens=2); C('head', 'snout', (-7, 65.5, -38), (7, 72.5, -26), hs(.15), dens=2)
def nose(q): return ramp(OS, 0) if q.face == 'north' and 1.5 <= abs(q.x) < 3.5 and 69 <= q.y < 71 - .4 * abs(q.x - 2.5) or q.face in ('east', 'west') and -40 < q.z < -38 and 69 < q.y < 70.5 else hs(.35)(q)
C('head', 'nose', (-6, 65.5, -41), (6, 72, -36), nose, dens=2); C('head', 'bridge', (-3.5, 71.5, -39), (3.5, 74.5, -24), hs(.5, .1), (7, 0, 0), (0, 72, -30), dens=2); S('head', 'lip', (5.5, 63.5, -40), (8, 67, -24), hs(.25), dens=2)
C('head', 'palate', (-6, 64.4, -38), (6, 66, -18), lambda q: ramp([(40, 24, 52), (72, 40, 78), (104, 60, 98)], 1 + rnd(q.i // 2, q.j // 2)), dens=1)
S('head', 'brow', (3, 74.5, -28.5), (11, 77.5, -18), hs(.6, .1), (0, -8, -14), (7, 75, -23), dens=2); S('head', 'brow_horn', (8.5, 75, -20), (11, 77.5, -13), hs(.4), (18, 0, 0), (9, 76, -18), dens=2)
def eye(q): return ramp(OS, 0) if min(edge(q)) == 0 and q.face != 'east' or q.j == 0 else glo(4 if q.i > q.w * .35 else 3)
S('head', 'eye', (8.5, 71, -26.5), (9.5, 74, -21.5), eye, dens=2); S('head', 'eye_front', (5.5, 71.25, -27.75), (9.25, 74, -26.5), lambda q: glo(4 if q.x and abs(q.x) < 8 else 3) if q.face == 'north' and q.y < 74 - (9 - abs(q.x)) * .35 and q.j > 0 else ramp(OS, 0), dens=2); S('head', 'cheek', (8, 64, -21), (11, 71, -11), hs(.1), dens=2)
for k, (y, z, w, h) in enumerate([(73.5, -36, 3.5, 8), (77, -25, 3, 6.5), (78, -17, 3, 6)]): spk('head', f'horn_{k + 1}', (0, y, z), (0, 1, -.15 + .25 * k), w, h, None, 3, 2)
for k, (x, z, h, w) in enumerate([(6.75, -39, 8.5, 2.5), (6.9, -36, 4, 2), (7, -33, 6, 2), (7, -29.5, 4, 2), (7, -26, 5, 2)]):
    for s, n in ((1, 'r'), (-1, 'l')): spk('head', f'fang_{n}{k + 1}', (x * s, 64.5, z), (0, -1, .1), w, h, ice(64.5, 64.5 + h, 1.6), 3 if h > 5 else 2, 2)
for k, x in enumerate((-4, -1.5, 1.5, 4)): spk('head', f'fang_f{k + 1}', (x, 65.5, -40), (0, -1, 0), 1.75, 3.5 + (k % 3 == 0), ice(65, 70, 1.6), 2, 2)
# 下あご (閉じた形で作り、軸で開く)
C('jaw', 'jaw', (-6.5, 58.5, -38), (6.5, 61.5, -14), hs(-.1), dens=2); S('jaw', 'jaw_side', (5, 59, -38.5), (8, 64, -13), hs(.15), dens=2); C('jaw', 'chin', (-5.5, 57.5, -40), (5.5, 62, -36), hs(.3), dens=2); C('jaw', 'throat', (-7, 56, -21), (7, 62, -9), belly(11))
C('jaw', 'tongue', (-4.75, 61, -36.5), (4.75, 63, -13), lambda q: glo(1.4 + 1.4 * math.sin(q.z * .5 + abs(q.x) * .6) + (rnd(q.i, q.j) - .5) * 1.2), dens=2)
for k, (x, z, h) in enumerate([(6.5, -37, 7), (6.6, -33.5, 4), (6.6, -30, 5.5), (6.6, -26, 4), (6.6, -22, 5)]):
    for s, n in ((1, 'r'), (-1, 'l')): spk('jaw', f'tusk_{n}{k + 1}', (x * s, 63.5, z), (0, 1, -.08), 2, h, ice(63.5, 63.5 + h, 1.6), 3 if h > 5 else 2, 2)
for k, x in enumerate((-3.5, -1.2, 1.2, 3.5)): spk('jaw', f'tusk_f{k + 1}', (x, 61.5, -39), (0, 1, 0), 1.75, 3 + (k % 3 == 0) * 1.5, ice(61, 66, 1.6), 2, 2)
drool = lambda seed, y0: lambda q: None if q.face in ('up', 'down') or q.y < y0 + 11 * rnd(q.i // 2, seed, F(q) % 2) ** .7 or rnd(q.i // 2, seed, 8) > .7 and q.y < y0 + 8 else glo(3 - 1.6 * rnd(q.i, q.j // 2, seed))
C('jaw', 'drool_f', (-5, 50, -39.5), (5, 58.5, -38.5), drool(1, 48)); S('jaw', 'drool_s', (6.5, 51, -36), (7.5, 59.5, -22), drool(2, 49))
for s, n in ((1, 'r'), (-1, 'l')):
    # えらのひれ、あごのサンゴ、角
    o = (9.5 * s, 69, -13); poly = [(9.5, 74), (18, 80), (21, 77), (19.5, 74), (24, 71.5), (20, 69), (22.5, 65), (18, 64.5), (18, 60), (9.5, 63)]; R = (0, 44 * s, 0)
    web(M, 'head', f'gill_{n}', 'z', [(x * s, y) for x, y in poly], -13, finp(CO, JE, 5), 1, R, o, dens=1)
    for k, (d, L) in enumerate([((8.5, 7), 13), ((14.5, 2.5), 15.5), ((13, -4), 14), ((8.5, -8), 12)]): a = math.degrees(math.atan2(d[1], d[0] * s)); r = euler(rot(R) @ rot((0, 0, a))); C('head', f'gill_{n}_bar{k + 1}', (o[0] - .5, o[1] - 1 + (2 - k) * .8, o[2] - 1), (o[0] + L, o[1] + 1 + (2 - k) * .8, o[2] + 1), hs(0, 0), r, o)
    bush(M, 'jaw', f'chin_coral_{n}', (8 * s, 61, -16), 1.5, PK, 4, 3 + s, 4, 40, 1, (s, -.2, .5))
    coral(M, 'head', f'antler_{n}', (6 * s, 77, -14), (.5 * s, 1, .6), 2.5, 'A', HN, 0, s > 0, dens=1); coral(M, 'head', f'antler_{n}s', (5 * s, 77.5, -21), (.38 * s, 1, -.1), 2, 'Y', HN, 25 * s, s < 0, dens=1)
for k, (x, y, z, s_) in enumerate([(0, 96, -20, 1.5), (-9, 91, -28, 1), (8, 90, -30, 1)]):
    for i, (w, a, c) in enumerate([(.4, 1.6, 2.6), (.75, .6, 1.6), (1.2, -.9, .6), (.7, -1.4, -.9)]): C('drops', f'drop_{k + 1}{i}', (x - w * s_, y + a * s_, z - w * s_), (x + w * s_, y + c * s_, z + w * s_), lambda q: glo(2.6 + (rnd(q.i, q.j, q.n) - .3) * 1.6), dens=2)
# ---- 腕
SH_, EL_, WR_ = (19, 64, 1), (23, 45, 1), (24, 22, 1); V = dict(right=((.5, -.72, -.5), (.42, -.36, -.83), (.1, -.96, -.25)), left=((-.5, -.82, -.24), (-.08, -.93, -.34), (-.05, -.95, -.3)))
for s, n in ((1, 'right'), (-1, 'left')):
    u, f, h = V[n]; m = lambda v: basis([-c for c in v], (0, 0, 1)); bone(f'{n}_arm', 'chest', (SH_[0] * s, *SH_[1:]), euler(m(u))); child(M, f'{n}_forearm', f'{n}_arm', (EL_[0] * s, *EL_[1:]), m(f)); child(M, f'{n}_hand', f'{n}_forearm', (WR_[0] * s, *WR_[1:]), m(h))
S('right_arm', 'pauldron', (12, 56, -8), (29, 69, 10), RK(.3, .25)); S('right_arm', 'pauldron_rim', (11.5, 66, -9), (27, 71.5, 11), RK(.2, .5)); S('right_arm', 'shingle_1', (16, 52, -7.5), (30.5, 58, 9.5), RK(.03, .1)); S('right_arm', 'shingle_2', (17, 48.5, -6.5), (29.5, 53.5, 8.5), RK(.03, -.05)); S('right_arm', 'upper', (18, 42, -5), (28, 52, 7), BD_(.1))
for k, (x, y, w) in enumerate([(17, 65, 3.5), (22, 62, 4.5), (26, 66, 3)]): [barn(M, f'{n}_arm', f'barn_{n[0]}{k + 1}', (x * s, y, -8.2), w, 'n', 1, 1) for s, n in ((1, 'right'), (-1, 'left'))]
for s, n in ((1, 'right'), (-1, 'left')):
    A_, F_, H_ = f'{n}_arm', f'{n}_forearm', f'{n}_hand'; q = n[0]
    spk(A_, f'pcrystal_{q}', (21 * s, 71, -2), (.25 * s, 1, -.1), 5, 9); coral(M, A_, f'pcoral_{q}', (15.5 * s, 71, 4), (.05 * s, 1, .1), 2, 'Y', CO, 0, s > 0, dens=1); spk(A_, f'pcoral_b{q}', (26 * s, 70.5, 6), (.4 * s, 1, 0), 2, 5, coralp(PK, 70, 76), 2)
    coral(M, F_, f'fcoral_{q}', (29.5 * s, 35, 1), (.8 * s, 1, 0), 2.25, 'Y', CO, 0, s > 0, dens=1); [spk(F_, f'fcrystal_{q}{k + 1}', (x * s, y, z), (dx * s, 1, dz), 3, h) for k, (x, y, z, dx, dz, h) in enumerate([(30, 30, -3, 1.3, -.4, 8), (30, 28, 5, 1.6, .3, 8), (24, 39, -6, .3, -.9, 6)])]
    barn(M, F_, f'fbarn_{q}1', (22 * s, 33, -6.8), 4, 'n', 1, 1); barn(M, F_, f'fbarn_{q}2', (26.5 * s, 25.5, -8.2), 3, 'n', 1, 1); barn(M, F_, f'fbarn_{q}3', (20 * s, 26, -8.2), 3.5, 'n', 1, 1)
    # 指: 錆びた鉄の節と水晶の爪
    for k, (x, z, t) in enumerate([(19.5, -4.5, 6), (24.2, -5.2, 0), (28.8, -4.2, -6)]):
        o = np.array([x * s, 13, z]); r = (16, 0, t * -s); C(H_, f'knuckle_{q}{k + 1}', o + (-2.4, -6.5, -2.75), o + (2.4, 1.5, 2.75), rust(.1), r, o); spk(H_, f'knuckle_sp_{q}{k + 1}', (x * s, 13, z - 1.5), (0, 1, -.8), 2.5, 5, None, 2); T0 = o + rot(r) @ np.array([0, -6, 0]); spk(H_, f'claw_{q}{k + 1}', T0, (-.03 * t * s, -1, .22 if n == 'right' else .12), 4, 11 if k != 1 else 12, ice(T0[1], T0[1] + 12, 1.1), 4)
    o = np.array([17.5 * s, 15, 3]); r = (6, 0, -18 * s); C(H_, f'thumb_{q}', o + (-2.25, -6, -2.5), o + (2.25, 2, 2.5), rust(.1), r, o); T0 = o + rot(r) @ np.array([0, -5.5, 0]); spk(H_, f'claw_{q}t', T0, (.1 * s, -1, -.15), 3.5, 9, ice(T0[1], T0[1] + 9, 1.1), 3)
S('right_forearm', 'fore', (17, 23, -5.5), (30, 45, 8), RK(.18, .1, .04)); S('right_forearm', 'fore_out', (16, 28, -6.5), (31, 40, 9), RK(.2, .25)); S('right_forearm', 'bracer', (15.5, 21.5, -7.5), (31.5, 29, 9.5), lambda q: rock(.05, .03, 0, .9, [(58, 40, 36), (94, 66, 54), (130, 92, 72), (166, 122, 96)], 2)(q)); S('right_hand', 'palm', (17.5, 13, -4.5), (30, 23, 6), RK(.1, -.25))
# ---- 錨: 右手からぶら下がり、先が床に着く
hw = at(M, 'right_hand', (23.5, 4, 0)); AY = 26.5; child(M, 'anchor', 'right_hand', (23.5, 4, 0), rot((0, -16, -6))); G = np.array([23.5, 4, 0.]); print('錨を下げる手', hw.round(1)); AL = hw[1] - 1.2; ir = rock(.02, .02, 0, 0, [(34, 26, 28), (56, 44, 44), (82, 64, 60), (112, 88, 80)], 3)
def K(n, a, z, p=ir, r=(0, 0, 0), o=(0, 0, 0)): C('anchor', n, G + a, G + z, p, r, G + o)
for k, (x0, x1, y0, y1) in enumerate([(-3.5, 3.5, 1.5, 3.5), (-3.5, 3.5, -3.5, -1.5), (-3.5, -1.5, -1.5, 1.5), (1.5, 3.5, -1.5, 1.5)]): K(f'ring_{k + 1}', (x0, y0, -1.25), (x1, y1, 1.25))
B0 = -AL; K('shank', (-2.25, B0 + 3, -2.25), (2.25, -3, 2.25)); K('stock', (-8.5, -8.5, -1.75), (8.5, -5.5, 1.75)); K('stock_r', (6.5, -9.25, -2.5), (9.5, -4.75, 2.5)); K('stock_l', (-9.5, -9.25, -2.5), (-6.5, -4.75, 2.5)); K('crown', (-4, B0 + .5, -2.75), (4, B0 + 6, 2.75))
for s, n in ((1, 'r'), (-1, 'l')):
    X = lambda a, b: tuple(sorted((s * a, s * b))); x = X(2, 9); K(f'arm_{n}1', (x[0], B0 + 1.5, -2), (x[1], B0 + 5, 2), ir, (0, 0, 24 * s), (3 * s, B0 + 3, 0)); x = X(8, 11); K(f'arm_{n}2', (x[0], B0 + 4.5, -1.9), (x[1], B0 + 11, 1.9), ir, (0, 0, -10 * s), (9 * s, B0 + 6, 0)); x = X(5.5, 13); K(f'fluke_{n}', (x[0], B0 + 9.5, -1.25), (x[1], B0 + 12, 1.25), ir, (0, 0, -28 * s), (9 * s, B0 + 10, 0)); x = X(9.5, 11.5); K(f'fluke_{n}t', (x[0], B0 + 11, -1), (x[1], B0 + 15, 1), ir, (0, 0, -10 * s), (9 * s, B0 + 6, 0))
def links(name, pts):
    k = 0
    for a, c in zip(pts, pts[1:]):
        a, c = np.array(a, float), np.array(c, float); L = np.linalg.norm(c - a); N = max(1, round(L / 2.6))
        for i in range(N): p = G + a + (c - a) * (i + .5) / N; R = euler(basis(c - a, (0, 0, 1)) @ rot((0, 90 * (k % 2), 0))); C('anchor', f'{name}_{k + 1}', p - (1, 1.75, .5), p + (1, 1.75, .5), lambda q: ramp([(30, 34, 40), (92, 98, 104), (136, 142, 146), (176, 182, 184)], 0 if q.face in ('north', 'south') and 1 <= q.j < q.h - 1 and q.w > 2 and 0 < q.i < q.w - 1 else 1.4 + rnd(q.i, q.j, q.n)), R, p); k += 1
links('chain_a', [(-4.5, -2, -1), (-7.5, -9, -3), (-7.2, B0 + 9, -3), (-3, B0 + 5.5, -3.8)]); links('chain_b', [(3.5, -10, -3), (-3.2, -13.5, -3.2)]); links('chain_c', [(3.2, -14, -3), (3, B0 + 8, -3.3), (8.5, B0 + 5, -3)])
# ---- 触手と尾
def tent(k):
    base = BD_(.05, .08)
    def f(q):
        if q.face in ('south',):                                                               # 内側: 明るい面に吸盤
            if q.w >= 4 and min(q.i, q.w - 1 - q.i) >= 0:
                j = (q.j + k) % 4; c = abs(q.i + .5 - q.w / 2)
                if c > q.w / 2 - 1.01: return ramp(BE, .6)
                if j in (0, 1, 2) and c < 2.1: return ramp(BE, .2) if j == 1 and c < 1 else ramp(BE, 3)
            return ramp(BE, 1.3 + rnd(q.i, q.j, k) * .6)
        return base(q)
    return f
TR = [(9, 5, 0), (20, 9.5, -3), (29, 8, -6), (36, 3.2, -8.5), (43, 3.5, -10), (47.5, 8.5, -10.5), (46, 14, -10), (41, 15, -9.5), (38.5, 11.5, -9.2)]; WT = [9, 8, 7, 6, 5, 4.25, 3.5, 2.5]
UPN = (0, -1, .01)
def tentacle(name, pts, ws, split, n0): return tube(M, name, 'root', pts, ws, tent, split, n0, over=.16, dens=1)
def curl(name, pts, ws, split, inward):
    """吸盤のある面を、巻く内側 (または床側) へ向けて節を並べる"""
    out = []; par = 'root'; pts = [np.array(p, float) for p in pts]; cen = np.array(inward, float)
    for k, (a, c) in enumerate(zip(pts, pts[1:])):
        if k in split: b = f'{name}_{"abcd"[len(out)]}'; bone(b, par, a); out.append(b); par = b
        d = c - a; L = float(np.linalg.norm(d)); w = ws[k]; e = w * .17; n = cen - (a + c) / 2 if k >= 3 else np.array([0, -1., 0]); C(b, f'{name}_{k + 1}', (a[0] - w / 2, a[1] - e, a[2] - w / 2), (a[0] + w / 2, a[1] + L + e, a[2] + w / 2), tent(k), euler(basis(d, n)), a)
    return out
curl('tent_r', TR, WT, (0, 3, 5), (42, 9.5, -10)); curl('tent_l', [(-x * .97, y + (0 if k != 1 else 1.5), z + 3) for k, (x, y, z) in enumerate(TR)], WT, (0, 3, 5), (-41, 9.5, -7)); curl('tent_b', [(9, 4, 14), (19, 5, 19), (27, 9, 23), (30.5, 17, 24), (29, 25, 24), (24, 29.5, 24), (18.5, 27.5, 24), (18, 22.5, 24), (21.5, 21, 24)], [8, 7.5, 6.5, 5.5, 5, 4.25, 3.5, 2.5], (0, 3, 5), (24, 24, 24))
TT = tube(M, 'tail', 'root', [(-6, 5, 15), (-15, 5, 24), (-26, 7, 29), (-34, 13, 31), (-37, 22, 32), (-36.5, 31, 33)], [10, 9, 7.5, 6, 5], lambda k: BD_(.1, .06), (0, 2, 4), (0, -1, 0), over=.18, dens=1)
for k, (b, p, d, h) in enumerate([('tail_a', (-12, 9.5, 21), (0, 1, .2), 5), ('tail_a', (-20, 10, 26), (0, 1, .2), 5), ('tail_b', (-28, 12.5, 29), (.2, 1, .2), 5), ('tail_b', (-32, 18, 31), (.8, .8, 0), 5), ('tail_c', (-34, 27, 32), (1, .4, 0), 4)]): spk(b, f'tail_spine_{k + 1}', p, d, 3, h, coralp(PK, p[1], p[1] + h), 2)
bone('tail_fin', 'tail_c', (-36.5, 31, 33)); web(M, 'tail_fin', 'fluke_web', 'z', [(-36, 30), (-29, 37), (-23, 51), (-28, 48), (-30, 50), (-34, 44), (-38, 47), (-41, 44), (-46, 47), (-44, 37)], 33, finp(CO, JE, 5), 1, dens=1)
for k, (p, q, w) in enumerate([((-36, 30), (-29.5, 38), 3), ((-30, 37), (-23, 52), 2.25), ((-37, 30), (-44, 38), 3), ((-43.5, 37), (-47, 49), 2.25)]): L = math.dist(p, q); C('tail_fin', f'fluke_bar_{k + 1}', (p[0] - .5, p[1] - w / 2, 33 - w / 2), (p[0] + L, p[1] + w / 2, 33 + w / 2), BD_(.1), (0, 0, math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))), (*p, 33))
# ---- 足元の水しぶき
def crest(seed):
    def f(q):
        if q.face not in ('north', 'south'): return None
        i = q.i if q.face == 'south' else q.w - 1 - q.i; top = q.h * (.45 + .3 * math.sin(i * .55 + seed) + .3 * rnd(i, seed, 2)); y = q.h - 1 - q.j
        if y > top: return None
        return glo(3.9) if y > top - 2 else glo(.8 + 2.3 * y / q.h + (rnd(i // 2, q.j // 2, seed) - .5) * 1.6)
    return f
for k in range(9):
    a = math.radians(40 * k + 10); r = 15.5; p = (math.sin(a) * r, 0, 5 - math.cos(a) * r * 1.02); h = (15, 10, 12, 9, 11, 9, 11, 10, 14)[k]; C('splash', f'wave_{k + 1}', (p[0] - 7.5, 0, p[2] - .5), (p[0] + 7.5, h, p[2] + .5), crest(k * 2.1), euler(rot((0, -math.degrees(a), 0)) @ rot((-30, 0, 0))), p); M.cubes[-1]['alpha'] = 235
def pool(q):
    if q.face != 'up': return None
    d = math.hypot(q.x / 29, (q.z - 3) / 22); w = d + (noise(q, 7) - .5) * .5
    return None if w > .95 else glo(3.4 if w > .87 or .52 < w < .57 else 1.2 + 1.3 * noise(q, 5, 3))
C('splash', 'pool', (-30, .1, -20), (30, .6, 26), pool); M.cubes[-1]['alpha'] = 190
# ---- 演出
geyser(M, 'fx_burst_a', (0, 56, 4), 4, [(0, 0, 0, 13, 48), (11, 4, 18, 9, 34), (-11, 5, 20, 9, 32), (3, -12, 18, 9, 36), (-7, -10, 22, 7, 24), (16, -7, 32, 7, 20), (-17, -2, 34, 6, 19), (2, 14, 28, 7, 22)], dens=1)
geyser(M, 'fx_burst_b', (0, 56, 4), 4, [(30 * math.cos(a), 30 * math.sin(a), 30, 6 + 2 * (k % 3 == 0), 14 + 7 * rnd(k, 3)) for k, a in enumerate(np.arange(10) * math.pi / 5 + .2)], dens=1)
for n in 'rl': geyser(M, 'fx_gate_' + n, (0, 56, 4), 4, [(0, 0, 0, 12, 56), (9, 0, 12, 8, 40), (-9, 2, 13, 8, 42), (1, -9, 16, 8, 30), (0, 10, 16, 7, 32), (13, -8, 32, 6, 16), (-13, -8, 32, 6, 17)], dens=1)
bone('fx_beam', 'head', (0, 66.5, -24)); BM = np.array([0, 66.5, -24.])                       # 口から噴く水流。頭の中に 1/6 の大きさで隠す
for k, (x, y, w, z0, z1) in enumerate([(0, 0, 1.5, 0, 5), (0, 0, 2, 5, 10), (0, 0, 2.5, 10, 15), (1, .6, 1, 1.5, 8), (-1, -.6, 1, 3, 11), (.8, -1, 1, 7, 14), (-1, 1, 1, 9, 14)]): C('fx_beam', f'fx_beam_{k + 1}', BM + (x - w / 2, y - w / 2, -z1), BM + (x + w / 2, y + w / 2, -z0), lambda q, k=k: glo((3.0 if k > 2 else 2) + (rnd(q.i, q.n, F(q)) - .5) * 1.4 + (rnd(q.i, q.j, q.n) - .5) * 1.2), (0, 0, 20 * k), BM, dens=2)
UPB = 3.5; HD = ('head', 'jaw', 'drops', 'fx_beam')                                          # 頭を持ち上げて、胸の水玉を見せる
for n in HD: M.bones[n]['origin'][1] += UPB
for c in M.cubes:
    if c['bone'] in HD:
        for k in ('a', 'z', 'origin'): c[k][1] = round(c[k][1] + UPB, 4)
        if c['name'] == 'neck_b': c['a'][1] -= UPB
        c['paint'] = (lambda p: lambda q: (setattr(q, 'y', q.y - UPB), p(q))[1])(c['paint'])
if __name__ == '__main__':
    A = []
    try: import ocean_big; A = ocean_big.boss(M)
    except ImportError: pass
    settle(M).save(HERE + '/ocean_leviathan', A)
