#!/usr/bin/env python3
"""守護者 kessho_seraph: 結晶の刃を並べた6枚の翼と、左手の大鎌。腰から下は紅い炎と煙だけの天使。1ユニット = 1ドット。"""
from kessho import *
ember.BIG = True
M = Model('kessho_seraph', 256, 2, SHADE_, uvh=256); bone = M.bone; M.pad = 1
def C(*a, **k): M.C(*a, **{'dens': 1, **k})
def S(*a, **k): M.S(*a, **{'dens': 1, **k})
def X(b, n, p, d, w, L, tip=None, tw=20): cryst(M, b, n, p, d, w, L, tip, tw, 1, CR, 1)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 34, 0)); bone('chest', 'body', (0, 38, 0)); bone('head', 'chest', (0, 50.5, -1)); bone('core', 'chest', (0, 43.5, -5))
for s, n in ((1, 'right'), (-1, 'left')):
    bone(f'{n}_arm', 'chest', (9.5 * s, 47.5, 0)); bone(f'{n}_pauldron', 'chest', (9.5 * s, 47.5, 0), (0, 0, 6 * s)); bone(f'{n}_forearm', f'{n}_arm', (9.5 * s, 38.5, 0)); bone(f'cloth_{n}', 'body', (5.5 * s, 34, 0), (0, 0, 13 * s))
bone('cloth_front', 'body', (0, 33, -4.5), (5, 0, 0)); bone('cloth_back', 'body', (0, 33, 4.5), (-10, 0, 0)); bone('smoke_1', 'body', (0, 24, 0)); bone('smoke_2', 'smoke_1', (0, 14, 0)); bone('smoke_3', 'smoke_2', (1, 7, 0))
HR, HL = np.array([17, 29.5, -3.]), np.array([-20, 36, -7.]); limb(M, 'right_arm', 'right_forearm', (9.5, 28.5, 0), HR, (1, -.2, .5)); limb(M, 'left_arm', 'left_forearm', (-9.5, 28.5, 0), HL, (-.6, -1, .4))
WG = dict(a=((4, 46, 5.5), (0, -16, 0)), b=((4, 41, 6), (0, -24, 0)), c=((3.5, 37, 5.5), (0, -34, 0)))
for s, n in ((1, 'right'), (-1, 'left')):
    for w, (o, r) in WG.items(): bone(f'wing_{n}_{w}', 'chest', (o[0] * s, *o[1:]), (r[0], r[1] * s, r[2]))
    bone(f'wing_{n}_tip', f'wing_{n}_a', (13.5 * s, 58, 5.5), (0, -8 * s, 0))
carap, dark = tone(HN, (2, 2), 1.8), tone(FL, (2, 3), 1.3); cl = cloth([(48, 20, 38), (74, 30, 52), (104, 42, 66), (138, 58, 80)], .4); goldf = framed(tone(HN, (2, 2), 1.5), GO); limbp = raw(.4, HN, 3)
# ---- 兜: T字の覗き穴と、冠のように並ぶ角
def face(q):
    if q.face != 'north': return carap(q)
    ax = abs(q.x)
    if ax < 1 and q.y < 56.5 or ax < 3.5 and 54.25 <= q.y < 56.5: return glowc(4.8) if 1.25 <= ax < 2.75 and 54.75 <= q.y < 56 else VOID
    return ramp(HN, 2.9) if ax < 1.5 and q.y < 56.5 else carap(q)
C('head', 'helm', (-4.5, 50.5, -5.5), (4.5, 60, 4), face, dens=2); C('head', 'helm_top', (-3.5, 60, -4.5), (3.5, 62, 3), carap); S('head', 'cheek', (1.25, 49, -6.25), (4.75, 54, -3), tone(HN, (2, 2), 2.2), (0, 0, -6), (3, 52, -5)); S('head', 'visor', (.5, 57, -6.5), (5, 58.5, -4.5), tone(HN, (2, 1), 2.6), (0, 0, 16), (.5, 57, -5)); C('head', 'neck', (-2.5, 47, -2.5), (2.5, 51, 2.5), limbp)
C('head', 'brow_gem', (-1, 59, -6.5), (1, 61.5, -5), lambda q: glowc(3.8), (0, 0, 45), (0, 60.25, -6)); hr = horned(.3)
path(M, 'head', 'horn_a', (3, 60.5, -1), [((.9, 1, 0), 3, 3.5), ((.1, 1, 0), 2.5, 3.5), ((-.35, 1, 0), 2, 3), ((.2, 1, 0), 1, 2.5)], hr, 1, True); path(M, 'head', 'horn_b', (4, 57.5, 0), [((1, .35, 0), 2.5, 3.5), ((.8, 1, 0), 2, 3), ((-.15, 1, 0), 1.5, 3), ((-.4, 1, 0), 1, 2)], hr, 1, True); path(M, 'head', 'horn_c', (4.25, 53.5, 0), [((1, 0, .1), 2, 2.5), ((.8, .8, .1), 1, 2.5)], hr, 1, True)
for k, (x, w, L) in enumerate([(0, 2, 3.5), (1.75, 1.5, 2.5)]): [X('head', f'crest_{k}{"rl"[s < 0]}', (x * s, 61, -3.5), (.2 * s * (x > 0), 1, -.15), w, L) for s in ((1, -1) if x else (1,))]
# ---- 胸: 金の肋骨の奥で白く光る核。腰は細く途切れる
C('chest', 'rib_in', (-6, 39.5, -3), (6, 50, 3.5), raw(.5, HN, 3)); C('chest', 'back', (-6.5, 40, 3), (6.5, 50, 5), carap); C('chest', 'spine', (-1.5, 34, 1), (1.5, 50, 6), tone(BN, (2, 2), 1.2))
def heart(q): r = math.hypot(q.x, q.y - 43.75); return glowc(max(.9, 5.6 - .75 * r + (noise(q, 2.4, 4) - .5) * 1.8))
C('core', 'heart', (-4, 39.5, -4.25), (4, 48, -2.75), heart, dens=2); C('core', 'heart_star', (-1, 42.75, -5), (1, 44.75, -4), lambda q: glowc(5), dens=2)
ribp = tone(GO, (3, 1), 2.1)
S('chest', 'clav', (.75, 48, -5), (8.5, 49.5, -3), ribp, (0, 0, 10), (1, 48.5, -4)); C('chest', 'sternum', (-.75, 45.5, -5), (.75, 49.5, -3.75), ribp)
for k, (y, x0, w, a) in enumerate([(46.4, 1.25, 6, 14), (44.2, 2, 5.5, 12), (42, 2.25, 5, 8), (39.8, 2.75, 4, 2)]): S('chest', f'rib_{k + 1}', (x0, y, -5), (x0 + w, y + 1, -3.75), ribp, (0, 0, a), (x0 + w, y, -4)); S('chest', f'ribs_{k + 1}', (x0 + w - .75, y, -4.5), (x0 + w + .25, y + 1, 3.5), ribp, (0, 0, a), (x0 + w, y, -4))
C('body', 'waist', (-2.25, 34, -2), (2.25, 40, 2), lambda q: glowc(1 + 2.4 * noise(q, 2.2, 3))); [S('chest', f'shatter_{k}', (x, y, z), (x + 1, y + 1.5, z + 1), lambda q: ramp(CR, 1), (0, 0, 30 * k), (x, y, z)) for k, (x, y, z) in enumerate([(3.25, 37.5, -2), (4.5, 38.25, 0), (3.5, 36.5, 1)])]
# ---- 腰当てと破れた衣
C('body', 'belt', (-6, 33, -4), (6, 36, 4), tone(HN, (2, 2), 1.3)); C('body', 'belt_rim', (-6.5, 35, -4.5), (6.5, 36.25, 4.5), brass); C('body', 'buckle', (-2.5, 31.5, -5.5), (2.5, 36.5, -4), lambda q: brass(q) if q.face != 'north' or min(edge(q)) < 2 else glowc(4.4 - .22 * (q.i + q.j)), (0, 0, 45), (0, 34, -4.75), dens=2)
S('cloth_right', 'tasset_f', (1.5, 27.5, -5), (6.75, 35, -3.75), goldf, (0, 0, 4), (4, 35, -4)); S('cloth_right', 'tasset_s', (5.75, 26, -4), (7, 35, 4), goldf); S('cloth_right', 'tasset_b', (6, 23.5, -3), (6.75, 27, 3), goldf)
rg = lambda y0, amp, sd, p=cl: torn(p, y0, amp, 1, sd, RD)
C('cloth_front', 'veil_f', (-3, 13, -5), (3, 33, -4), rg(13, 8, 3)); C('cloth_back', 'veil_b', (-7, 10, 4), (7, 33, 5), rg(10, 9, 4)); S('cloth_right', 'veil_s', (6, 11, -4), (7, 34, 5), rg(11, 9, 5)); S('cloth_right', 'veil_fs', (2, 12, -4), (7, 33, -3), rg(12, 9, 6))
bone('veil_tail_right', 'cloth_right', (7, 22, 1), (0, 0, 26)); bone('veil_tail_left', 'cloth_left', (-7, 22, 1), (0, 0, -26)); S('veil_tail_right', 'veil_tail', (6.25, 8, -2), (7.25, 22, 4), rg(8, 7, 7))
mist = lambda y0, y1: lambda q: glowc(max(.1, .4 + 2 * noise(q, 3, 3) + 1.5 * rnd(q.i, q.j // 2, 4) * (q.y - y0) / (y1 - y0)))
C('smoke_1', 'sm_a', (-3.5, 21, -2.5), (3.5, 34, 2.5), mist(14, 34)); C('smoke_1', 'sm_a2', (-2, 14, -2), (4, 25, 2), mist(12, 30), (0, 0, 14), (0, 24, 0)); C('smoke_1', 'sm_a3', (-4, 17, -1.5), (0, 27, 1.5), mist(12, 30), (0, 0, -12), (-1, 24, 0)); C('smoke_2', 'sm_b', (-2, 7, -1.5), (2, 15, 1.5), mist(4, 18), (0, 0, 18), (0, 14, 0)); C('smoke_3', 'sm_c', (0, 3, -1), (3, 9, 1), mist(1, 10), (0, 0, -30), (1, 7, 0)); C('smoke_3', 'sm_d', (-1, 1.5, -.5), (.5, 5, .5), mist(0, 6), (0, 0, 24), (0, 4, 0))
# ---- 腕
S('right_arm', 'arm_up', (7.75, 38, -1.75), (11.25, 47, 1.75), limbp); S('right_forearm', 'arm_low', (7.5, 30, -2), (11.5, 39.5, 2), limbp); S('right_forearm', 'hand', (7.75, 27, -1.75), (11.25, 30.5, 1.75), carap)
S('right_pauldron', 'pl', (6.75, 44, -4.5), (13.5, 50.5, 4.5), framed(tone(HN, (2, 2), 1.7), GO)); S('right_pauldron', 'pl_low', (9, 41, -4), (14.25, 45, 4), goldf); S('right_pauldron', 'pl_rim', (5.75, 45, -5), (7.5, 53, 5), brass); S('right_pauldron', 'pl_gem', (8, 45.5, -5.25), (10, 47.5, -4), lambda q: glowc(3.6), (0, 0, 45), (9, 46.5, -5))
for s, n in ((1, 'right'), (-1, 'left')):
    for k, (x, y, z, d, w, L) in enumerate([(9, 50, 0, (.25, 1, 0), 3, 5), (12, 49.6, -1, (.9, 1, -.1), 3, 4.5), (13.2, 47, .5, (1, .5, .1), 2, 3), (10.5, 50, 2.5, (.4, 1, .6), 2, 3)]): X(f'{n}_pauldron', f'pc_{n[0]}{k + 1}', (s * x, y, z), (s * d[0], d[1], d[2]), w, L, None, 20 * k)
    for k, (x, y, z, d, w, L) in enumerate([(11, 34, 0, (.45, 1, .1), 3, 6), (11.4, 31.5, .5, (.8, 1, .2), 2, 4), (9.5, 33, 2, (0, 1, .7), 2, 4)]): X(f'{n}_forearm', f'fc_{n[0]}{k + 1}', (s * x, y, z), (s * d[0], d[1], d[2]), w, L, None, 20 * k)
for k, (x, z, a, t) in enumerate([(11, -1.25, 10, 8), (11, 0, 8, 4), (11, 1.25, 10, 0), (8, -1.5, -20, 16)]):
    p = (x, 27.5, z); f = f'finger_{k + 1}'; bone(f, 'right_forearm', p, (t, 0, a)); C(f, f'{f}_a', (x - .75, 24.5, z - .6), (x + .75, 28, z + .6), carap); C(f, f'{f}_b', (x - .5, 21.5, z - .5), (x + .5, 24.75, z + .5), crystal_paint(CR, 25, 20), (0, 0, -24 if k < 3 else 30), (x, 24.6, z))
for k in range(4): C('left_forearm', f'grip_{k + 1}', (-11.6, 27 + .9 * k, -3), (-7.6, 27.75 + .9 * k, -1.25), carap)
# ---- 翼: 甲殻の腕骨と、刃のような羽。上の一対は先だけ別に動く
wb = tone([(96, 52, 46), (134, 78, 64), (170, 108, 84), (200, 142, 112)], (2, 2), 1.4); MR = {'right': 1, 'left': -1}
def feathers(b, s, tag, L_, z0, dens=1):
    for k, (x, y, dx, dy, w, L, lay) in enumerate(L_): plume(M, b, f'{tag}{"rl"[s < 0]}{k + 1}', (x * s, y, z0 + lay * 1.1 + .12 * (k % 3)), (dx * s, dy, 0), w + (2 if w > 3 else 1), L, 1, dens, -.5 * (lay > 0) - .7 * (lay < 0))
for n, s in MR.items():
    a, tip, b, c = (f'wing_{n}_{k}' for k in ('a', 'tip', 'b', 'c')); P = lambda x, y, z=5.5: (x * s, y, z)
    seg(M, a, f'wa_{n}1', P(3.5, 45), P(9, 52), 3, 3, wb, dens=1); seg(M, a, f'wa_{n}2', P(9, 52), P(13.5, 58.5), 3.5, 3, wb, dens=1); X(a, f'wa_{n}k', P(12.5, 59.5), (-.25 * s, 1, 0), 3, 4); X(a, f'wa_{n}k2', P(11, 57), (-1 * s, .6, 0), 2, 2.5); seg(M, tip, f'wt_{n}1', P(13.5, 58), P(22, 63.5), 3, 2.5, wb, dens=1); seg(M, tip, f'wt_{n}2', P(21, 63), P(27, 67), 2, 2, brass, dens=1)
    feathers(tip, s, 'fa', [(20, 62.5, 1, .5, 6, 25, 0), (18, 61, 1, .12, 6, 27, 1), (16.5, 59.5, 1, -.28, 6, 26, 0), (15, 58, .95, -.72, 5, 24, 1), (20, 61.5, 1, .15, 4, 15, -1), (18, 60, 1, -.2, 4, 15, -1), (15.5, 58.5, 1, -.6, 4, 13, -1)], 6)
    feathers(a, s, 'fi', [(13.5, 57, .68, -1, 5, 21, 0), (11.5, 55, .42, -1, 4, 18, 1), (9.5, 52.5, .25, -1, 4, 14, 0), (13, 56.5, .75, -1, 3, 11, -1), (11, 54, .45, -1, 3, 10, -1)], 6)
    seg(M, b, f'wb_{n}1', P(3.5, 41), P(11, 43.5), 2.5, 2.5, wb, dens=1); seg(M, b, f'wb_{n}2', P(10.5, 43.5), P(20, 38), 2.5, 2.5, wb, dens=1); X(b, f'wb_{n}k', P(11, 44), (.1 * s, 1, 0), 2, 3)
    feathers(b, s, 'fb', [(18, 39, 1, -.62, 5, 23, 0), (16, 40, .9, -.85, 5, 21, 1), (14, 41, .7, -1, 5, 20, 0), (11.5, 42, .48, -1, 4, 16, 1), (9, 42, .3, -1, 4, 12, 0), (17, 39.5, 1, -.7, 3, 11, -1), (13, 41.5, .65, -1, 3, 10, -1)], 6)
    seg(M, c, f'wc_{n}1', P(3, 37), P(10, 34), 2, 2, wb, dens=1); feathers(c, s, 'fc', [(10, 34, .75, -1, 4, 17, 0), (8, 35, .5, -1, 4, 15, 1), (6, 35.5, .28, -1, 3, 11, 0)], 6)
# ---- 大鎌: 左手。絵のとおり、背骨のようなとげの柄から外へ大きな弧
T0 = rot((0, 0, 14)) @ rot((-5, 0, 0)); R, _ = world(M, 'left_forearm'); G = at_world(M, 'left_forearm', HL); bone('scythe', 'left_forearm', G, euler(R.T @ T0)); tl = rot((0, 0, -14))
def Q(dx, dy, z=0): return G + tl @ np.array([-dx, dy, 0.]) + [0, 0, z]                                       # 絵の座標 (dx: 画面の右, dy: 上。手が原点)
D = lambda dx, dy: tuple(tl @ np.array([-dx, dy, 0.])); shaft = tone([(56, 22, 30), (84, 32, 42), (114, 44, 54), (146, 62, 68)], (1, 3), 1.6); wrap = tone([(70, 54, 44), (98, 78, 60), (128, 104, 80), (156, 130, 104)], (3, 1), 1.5)
o = G; C('scythe', 'shaft', o + [-1, -30, -1], o + [1, 13, 1], shaft); C('scythe', 'wrap_a', o + [-1.4, -8, -1.4], o + [1.4, 6, 1.4], wrap); C('scythe', 'wrap_b', o + [-1.5, -26, -1.5], o + [1.5, -21, 1.5], wrap); X('scythe', 'butt', o + [0, -26, 0], (0, -1, 0), 4, 5, 4); X('scythe', 'butt_b', o + [1, -26, 0], (.35, -1, 0), 2, 4)
spine = facet(CR, 4, .25, -.7)
pts = [(3.2, 12.5), (3.8, 18), (2.8, 24), (5.5, 28.5), (10.5, 27.5), (15, 23.5), (18, 18), (19.8, 13), (20.8, 8.5)]; wd = [4, 4.5, 5, 6, 6, 5.5, 4, 2.5]
def edgep(k): return lambda q: lit(ramp(CR, 1.5 + .25 * k + (1.4 if edge(q)[0] == 0 else 0) + (rnd((q.i + q.j) // 3, q.j // 3, q.n) - .5) * 1.4)) if k >= 3 else spine(q)
for k, (p, q, w) in enumerate(zip(pts, pts[1:], wd)): seg(M, 'scythe', f'arc_{k + 1}', Q(*p), Q(*q), w, 3 if k < 4 else 2 if k < 7 else 1, edgep(k), over=1, dens=1)
for k, (x, y, dx, dy, w, L) in enumerate([(2, 28, -1, .22, 4, 9), (4, 30, -.1, 1, 3, 5), (7, 30.5, .25, 1, 3, 5), (10, 29.5, .5, 1, 3, 4), (13, 27, .7, 1, 2, 3.5), (16, 23, 1, .7, 2, 3), (2, 24, -1, .15, 2, 5), (2.5, 20, -1, .1, 2, 4), (3, 16, -1, -.25, 2, 4), (5, 19, 1, .2, 2, 3), (5.5, 15, .5, -1, 3, 9), (3, 12, -.8, -.6, 2, 3), (7, 24.5, .1, -1, 2, 3), (10.5, 24.5, -.1, -1, 2, 3), (13.5, 21.5, -.4, -1, 1, 3), (15.8, 17.5, -.6, -1, 1, 2.5)]): X('scythe', f'thorn_{k + 1}', Q(x, y), D(dx, dy), w, L, None, 0)
C('scythe', 'eye', Q(5, 26.5) + [-1.5, -1.5, -2.5], Q(5, 26.5) + [1.5, 1.5, 2.5], lambda q: glowc(4), (0, 0, 45), Q(5, 26.5))
bone('spark_a', 'scythe', G); bone('spark_b', 'scythe', G); bolt(M, 'spark_a', 'arc_a', [G + p for p in ((-1.5, -8, -1), (2.5, -11, -2), (-2, -15, -2), (2, -19, 0), (-2, -23, -2))], .8); bolt(M, 'spark_b', 'arc_b', [Q(*p, -2) for p in ((8, 26), (12, 23), (14, 24), (18, 16), (21.5, 14))], .8); bolt(M, 'spark_b', 'arc_c', [Q(*p, 2) for p in ((2, 14), (6, 18), (2, 21), (7, 24))], .8)
bone('shards', 'chest', (0, 42, 0)); [shard(M, 'shards', f'shard_{k + 1}', p, w, L, (0, 25 * k, a), 1) for k, (p, w, L, a) in enumerate([((34, 64, 9), 2, 5, 20), ((25, 40, 8), 2, 4, 60), ((31, 31, 7), 2, 5, -50), ((14, 15, -4), 2, 6, 15), ((-11, 13, -5), 2, 5, -20), ((-32, 28, 8), 2, 5, 40), ((9, 8, 2), 1, 4, 30), ((-29, 46, 9), 2, 4, -30)])]
# ---- 演出: 開いた翼から全方向へ散る羽の刃
for b, n, off, rad in (('fx_bloom_a', 12, 0, 26), ('fx_bloom_b', 12, 15, 40)):
    bone(b, 'root', (0, 43, 0)); K = 8
    for k in range(n): a = math.radians(off + 360 / n * k); d = np.array([math.cos(a), .12 * (-1) ** k, math.sin(a)]); plume(M, b, f'{b}_{k + 1}', np.array([0, 43, 0]) + d * rad / K, tuple(d), 7 / K, 20 / K, 2 / K, 2, .8, n=(0, 1, 0))
if __name__ == '__main__':
    import kessho_big; finish(M, getattr(kessho_big, 'seraph', None))
