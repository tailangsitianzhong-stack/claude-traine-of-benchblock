#!/usr/bin/env python3
"""守護者 crystal_mausoleum_seraph: 石と結晶の四枚翼、浮かぶ光輪、結晶の大剣。1ユニット = 1ドット。"""
from crystal import *
M = Model('crystal_mausoleum_seraph', 256, 2, SHADE); bone = M.bone
def C(*a, **k): M.C(*a, **{'dens': 1, **k})
def S(*a, **k): M.S(*a, **{'dens': 1, **k})
def X(b, name, p, d, w, L, cs, tip=0, tw=0, sink=1): crystal(M, b, name, p, d, w, L, cs, tip, tw, sink, u=1, dens=1)
M.pad = 1
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 28, 0)); bone('head', 'body', (0, 45, 0)); bone('halo', 'head', (0, 60, 0), (6, 0, 0))
RA, LA = (14, 0, 17), (-3, 0, -9)
SHR = (10, 41, 0)
bone('right_arm', 'body', SHR, RA); bone('left_arm', 'body', (-10, 41, 0), LA)
bone('robe_front', 'body', (0, 27, -5), (4, 0, 0)); bone('robe_back', 'body', (0, 27, 4), (-9, 0, 0)); bone('motes', 'root', (0, 3, 0))
for s, n in ((1, 'right'), (-1, 'left')):
    bone(f'robe_{n}', 'body', (6.5 * s, 27, 0), (0, 0, 11 * s))
    bone(f'wing_{n}', 'body', (5 * s, 42, 5), (0, 24 * s, 0)); bone(f'pinion_{n}', 'body', (5 * s, 38, 4.5), (0, 16 * s, 0))
def carved(*sp, moss=.12, lift=.1, glow=None, trim='', big=False):
    """渦の彫り。sp: (面の中での左上 i, j, 反転)。glow があれば渦が光る。"""
    base = stone(moss=moss, lift=lift)
    def f(q):
        e, t, b = edge(q)
        if q.face not in ('up', 'down') and ('b' in trim and b == 0 or 't' in trim and t == 0 or 's' in trim and e == 0): return gold(q)
        if q.face in ('north', 'south'):
            for i, j, fl in sp:
                if spiral(q, i, j, big, fl): return lit(ramp(MX, 1.4 + 2.4 * rnd(q.i // 2, q.j // 2, q.n))) if glow else ramp(ST, .6)
        elif q.face in ('east', 'west') and q.w >= 7 and q.h >= 7 and spiral(q, q.w // 2 - 3, q.h // 2 - 3, True): return ramp(ST, .7)
        return base(q)
    return f

# ---- 頭
def face(q):
    if q.face == 'north' and 50 <= q.y < 51.5 and 1.5 <= abs(q.x) < 4: return lit((240, 253, 255) if abs(q.x) < 3.5 else (128, 200, 244))
    return VOID
def cheek(q):                                                                             # 口と目の開口部に沿って金の線
    if q.face == 'north' and (abs(q.x) < 2.5 or q.y > 48.5): return gold(q)
    return stone(lift=.3)(q)
C('head', 'head_core', (-4, 44.5, -4.25), (4, 54.3, 4), face, dens=2)
S('head', 'helm_side', (4, 45, -4), (5, 53, 5), stone(lift=.1)); C('head', 'helm_back', (-4, 45, 4), (4, 53, 5), stone())
S('head', 'helm_cheek', (2, 45, -5), (5, 49, -4), cheek, dens=2); S('head', 'helm_temple', (4.5, 49, -5), (5, 53, -4), gold, dens=2)
C('head', 'helm_nose', (-.75, 49.5, -5.25), (.75, 53, -4), gold, dens=2)
C('head', 'helm_band', (-5.5, 53, -5.5), (5.5, 54.5, 5.5), gold, dens=2)
C('head', 'helm_dome', (-5, 54.5, -5), (5, 57, 5), stone(moss=.1, lift=.25)); C('head', 'helm_ridge', (-1.5, 57, -4), (1.5, 58, 5), stone(lift=.4))
C('head', 'helm_crest', (-1, 55, -5.75), (1, 59, -4), gold, dens=2)
C('head', 'helm_gem', (-2, 52, -7), (2, 56, -5.5), jewel(MX), (0, 0, 45), (0, 54, -6), dens=2)
S('head', 'helm_ear', (5, 50, -2), (6, 54, 2), gold)
for k, (z, y, L) in enumerate([(-1, 53, 7), (0.5, 52, 6), (2, 51, 5), (3.5, 50, 3)]):                  # 耳の後ろの結晶の羽
    S('head', f'fin_{k + 1}', (5.5, y, z), (6.5, y + L, z + 2), shine(MX, 'y', 48, 61, k), (38, 0, -24), (6, y, z))
# 光輪: 八角形の輪と結晶
for k in range(8):
    a = 45 * k; C('halo', f'halo_ring_{k + 1}', (-2.75, 60, -6.5), (2.75, 61, -5.5), gold, (0, a, 0), (0, 60.5, 0))
    r = math.radians(a + 22.5); px, pz = -6.6 * math.sin(r), -6.6 * math.cos(r); h = 2 if k in (0, 7) else 1.5
    X('halo', f'halo_cr_{k + 1}', (px, 60.5, pz), (0, 1, 0), 1, (2, 1.5, 3, 2, 3, 2, 3, 1.5)[k], (CY, MX)[k % 2], 0, 0, 1)
C('halo', 'halo_gem', (-1.5, 58.5, -7.75), (1.5, 61.5, -6.25), shine(MX, 'y', 58, 62), (0, 0, 45), (0, 60, -7))

# ---- 胴
def chest(q):
    if q.face == 'north':
        ax, y = abs(q.x), q.y
        if y > 44 or abs(y - (41.5 + ax * .55)) < .8 and ax < 7: return gold(q)                    # 襟
        if y < 34 and ax > 3: return gold(q) if y > 33 else stone(lift=.1)(q)
        i, j = q.i, q.j
        if spiral(q, 0, 4, False, False) or spiral(q, q.w - 5, 4, False, True): return ramp(ST, .6)
    return stone(moss=.12, lift=.15)(q)
C('body', 'chest', (-8, 32, -5), (8, 45, 5), chest)
C('body', 'waist', (-5.5, 28, -3.5), (5.5, 32, 3.5), dark)
def core(q):
    if q.face != 'north': return None
    ax, ay = abs(q.x), abs(q.y - 38); k = max(ax, ax * .8 + ay * .52)
    if k > 4.25: return gold(q) if ax < .5 and ay < 8 else None
    if k > 3.6: return gold(q)
    d = math.hypot(q.x + .8, (q.y - 39) * .8)
    return lit(mix(ramp(MX, .3 + d * .7 + (rnd(q.i // 2, q.j // 2, 4) - .5) * 1.6), (240, 253, 255), max(0, .95 - d * .3)))
C('body', 'core', (-4.5, 30.5, -6.5), (4.5, 45, -5.5), core, dens=2)
C('body', 'belt', (-7, 25, -5), (7, 29, 5), lambda q: gold(q) if q.face in ('up', 'down') or min(q.j, q.h - 1 - q.j) == 0 else purple(q))
C('body', 'belt_gem', (-3, 24, -7.5), (3, 30, -5.5), jewel(MX), (0, 0, 45), (0, 27, -6), dens=2)
C('body', 'collar', (-6, 44, -4), (6, 46, 5), gold, inflate=.05)
C('body', 'back_plate', (-6, 33, 5), (6, 44, 6), carved((3, 2, False), big=True, trim='b'))

# ---- 肩と腕
S('right_arm', 'pauldron', (6.5, 37, -5), (15.5, 46, 5), carved((1, 1, False), big=True, lift=.25), (0, 0, -6), (10, 41, 0))
S('right_arm', 'pauldron_trim', (6.25, 36, -5.5), (16, 37.5, 5.5), gold, (0, 0, -6), (10, 41, 0)); S('right_arm', 'pauldron_edge', (6, 37.5, -5.5), (7, 46.5, 5.5), gold, (0, 0, -6), (10, 41, 0))
def arm(q):
    if q.face in ('up', 'down'): return ramp(ST, .8)
    if q.y >= 32: return dark(q) if q.y > 33 else gold(q)
    if q.y > 30: return ramp(ST, .5)
    if q.y > 29 or 22 < q.y < 23: return gold(q)
    return stone(moss=.2, lift=.1)(q)
S('right_arm', 'arm_upper', (7.5, 30, -3), (12.5, 38, 3), arm); S('right_arm', 'forearm', (7, 22, -3.5), (13, 30, 3.5), arm)
S('right_arm', 'hand', (7.5, 17, -3), (12.5, 22, 3), lambda q: ramp(ST, .7) if q.face in ('north', 'east', 'west') and q.j in (2,) else stone(lift=.1)(q))
X('left_arm', 'cr_arm_l', (-13, 27, -1), (-.35, 1, -.1), 3, 5, MX, 0, 0); X('right_arm', 'cr_arm_r', (13, 27.5, 1), (.45, 1, .1), 2, 4, MX, 0, 0)

# ---- 腰布
def panel(stripe):
    def f(q):
        ax = abs(q.x); fade = (12 - q.y) / 9 + (rnd(q.i, q.j // 3, q.n) - .5) * .5
        if stripe and q.face in ('north', 'south'):
            if 4 <= ax < 5: return gold(q)
            if 2 <= ax < 3 and q.y > 15 or q.y > 13 and abs(q.y - 13 - ax) < .8 and ax < 3: return gold(q)
            return purple(q)
        return purple(q) if fade > .45 else (stone(moss=.15, lift=-.7) if q.face in ('north', 'south', 'east', 'west') else dark)(q)
    return f
C('robe_front', 'tabard', (-5, 2, -7), (5, 26, -6), tatter(panel(True), 2, 8, 1, 1))
S('robe_front', 'robe_front', (3, 4, -5.5), (9, 26, -4.5), tatter(panel(False), 4, 8, 1, 2), (0, 0, 8), (5, 26, -5))
S('robe_right', 'robe_side', (6.5, 4, -5), (7.5, 26, 5), tatter(panel(False), 4, 9, 1, 3))
C('robe_back', 'robe_back', (-8, 3, 4), (8, 26, 5), tatter(panel(False), 3, 9, 1, 4)); C('body', 'robe_inner', (-5, 12, -3.5), (5, 26, 3.5), tatter(dark, 12, 6, 1, 5))
def tasset(q):
    e, t, b = edge(q)
    if q.face in ('up', 'down') or min(e, t, b) == 0: return gold(q)
    if q.face in ('east', 'west') and q.w >= 7:
        c = abs(q.i - (q.w - 1) / 2)
        if c == 1.5 and 3 <= t < 8 or c == .5 and t in (9, 10): return gold(q)
    return purple(q)
S('robe_right', 'tasset', (7.75, 14, -5), (9.25, 27, 3), tasset, (0, 0, 7), (8, 27, 0))

# ---- 翼: 肩の後ろの付け根から、(x, y) 平面に部品を並べる。a: 向き (度)
def E(b, name, p, a, L, w, z0, th, paint): S(b, name, (p[0], p[1] - w / 2, z0), (p[0] + L, p[1] + w / 2, z0 + th), paint, (0, 0, a), (p[0], p[1], z0))
def feather(b, n, p, a, L, w, z, seed, cs=MX, tip=2):
    E(b, n, p, a, L, w, z, 2, shine(cs, 'x', p[0], p[0] + L, seed, .9, 3.5, 3))
    if tip: r = rot((0, 0, a)) @ np.array([L, 0, 0]); E(b, n + '_tip', (p[0] + r[0] - .02, p[1] + r[1]), a, tip, w - 1, z, 2, shine(cs, 'x', p[0] - L, p[0] + tip, seed + 1, 0, 3.1))
bar = lambda seed: (lambda q: MO[int(rnd(q.i, q.j, q.n) * 2.99)] if patch(q, 4) < .3 and q.face not in ('up', 'down') else ramp(ST, (.7 if q.face in ('north', 'south') and q.j == q.h // 2 and 1 < q.i < q.w - 2 else 1.7) + (.7 if q.j == 0 else 0) + (rnd(q.i // 3, q.j, q.n, seed) - .5)))
w = 'wing_right'
E(w, 'wing_root', (4, 41), 50, 17, 5, 4.5, 3, bar(1))
E(w, 'wing_bar', (14.5, 54.5), 27, 15, 5, 4.5, 3, bar(2)); E(w, 'wing_cap', (13, 53.5), 27, 3, 6, 4, 4, gold)
X(w, 'wing_cap_cr_r', (14.5, 56, 5.5), (-.35, 1, -.2), 3, 5, MX, 0, 0); X('wing_left', 'wing_cap_cr_l', (-14.5, 56, 5.5), (.35, 1, -.2), 3, 5, MX, 0, 0)
feather(w, 'wing_f1', (26.5, 60.5), 23, 12, 5, 5, 1, tip=4)
E(w, 'wing_plate_a', (16.5, 52), 4, 12, 6, 5.5, 2, carved((2, 0, False), (7, 0, True), glow=True, moss=.1)); feather(w, 'wing_f2', (27.5, 52.8), 3, 9, 5, 6, 2, CY, tip=3)
E(w, 'wing_plate_b', (13, 47.5), -15, 12, 8, 5, 2, carved((2, 0, False), glow=True, moss=.1, big=True)); feather(w, 'wing_f3', (24, 45.2), -17, 9, 4, 5.5, 3, tip=3)
feather(w, 'wing_f4', (19, 42.5), -29, 9, 3, 6, 4, CY); feather(w, 'wing_f5', (13, 43), -44, 8, 4, 5.5, 5, tip=0); feather(w, 'wing_f6', (9, 44), -58, 8, 3, 6, 6, CY, tip=0)
p = 'pinion_right'
E(p, 'pinion_root', (4, 37.5), 10, 11, 5, 4, 3, bar(3)); E(p, 'pinion_bar', (12.5, 40), -33, 15, 5, 3.5, 3, bar(4))
feather(p, 'pinion_f1', (23, 33), -37, 12, 5, 4, 7, tip=4)
E(p, 'pinion_plate_a', (12, 36.5), -50, 11, 6, 4.5, 2, carved((2, 0, False), glow=True, moss=.1)); feather(p, 'pinion_f2', (18, 29.5), -55, 9, 4, 5, 8, CY, tip=3)
E(p, 'pinion_plate_b', (8.5, 35.5), -68, 9, 5, 5, 2, carved((2, 0, True), glow=True, moss=.1)); feather(p, 'pinion_f3', (11.5, 28.5), -70, 9, 4, 5.5, 9, tip=3); feather(p, 'pinion_f4', (7, 33), -82, 9, 3, 6, 10, CY, tip=0)

# ---- 大剣: 刃は +Y。右手から前・外・下へ
H = np.array([10, 19.5, -.5]); hand = np.array(SHR) + rot(RA) @ (H - SHR)
W = basis((.62, -.42, -.66), (-.1, -.75, .5)); bone('greatsword', 'right_arm', H, euler(rot(RA).T @ W)); print('手', hand.round(1), '切っ先の高さ', round(float(hand[1] + W[1, 1] * 38), 1))
def K(name, x0, x1, y0, y1, th, paint, r=0, o=None, **k): C('greatsword', name, H + (x0, y0, -th / 2), H + (x1, y1, th / 2), paint, (0, 0, r), list(map(float, H + ((*o, 0) if o else (0, 0, 0)))), **k)
def bl(cs, seed): return shine(cs, 'y', H[1] + 8, H[1] + 38, seed, 0, 2.6)
K('sword_grip', -1, 1, -7, 5, 2, leather); K('sword_pommel', -2, 2, -10, -7, 3, gold); K('sword_pommel_gem', -1, 1, -9.5, -7.5, 3.5, lambda q: lit(CY[3]))
gs = stone(lift=-.5)
K('guard_core', -3, 3, 4, 9, 3.5, gs); K('guard_neck', -2, 2, 9, 14, 3.5, gs)
for s, n in ((1, 'a'), (-1, 'b')):
    def g(name, x0, x1, y0, y1, th): K(f'guard_{name}_{n}', min(s * x0, s * x1), max(s * x0, s * x1), y0, y1, th, gs)
    g('arm', 3, 6, 5, 8, 3); g('head', 5, 8, 3, 10, 2.5); g('horn', 7, 9, 7, 12, 2); g('hook', 7, 9, 1, 5, 2); g('spur', 3, 5, 8, 11, 2)
    K(f'spike_{n}1', min(0, s * 2), max(0, s * 2), 13, 20, 1.5, shine(CY, 'y', H[1] + 12, H[1] + 20, 3), -s * 48, (s * 1, 14)); K(f'spike_{n}2', min(0, s * 2), max(0, s * 2), 17, 25, 1.6, shine(PU, 'y', H[1] + 16, H[1] + 25, 4), -s * 42, (s * 1, 18)); K(f'spike_{n}3', min(0, s * 1), max(0, s * 1), 26, 31, 1.5, shine(CY, 'y', H[1] + 25, H[1] + 31, 5), -s * 38, (s * 1.5, 27))
K('guard_gem_a', -2, 2, 4.5, 8.5, 4.5, lambda q: jewel(MX)(q) if q.face == 'north' else (lit(MX[1]) if q.face == 'south' and min(edge(q)) else gold(q))); K('guard_gem_b', -1.5, 1.5, 10, 13, 4.5, lambda q: jewel(CY)(q) if q.face == 'north' else gold(q))
K('blade_a', -2.5, 2.5, 14, 24, 2, shine(MX, 'y', H[1] + 30, H[1] + 10, 1, .2, 3)); K('blade_b', -2.5, 2.5, 24, 33, 2, shine(CY, 'y', H[1] + 20, H[1] + 38, 2, 1.2, 3.6)); K('blade_c', -1.5, 1.5, 33, 36, 2, shine(CY, 'y', H[1] + 28, H[1] + 40, 3, 1, 3.4)); K('blade_d', -.5, .5, 36, 38, 2, shine(CY, 'y', H[1] + 30, H[1] + 38, 4))
K('blade_ridge', -.5, .5, 15, 35, 3, shine(CY, 'y', H[1] + 8, H[1] + 34, 5, 1.6, 4)); K('blade_edge_a', 2.5, 3.5, 15, 22, 1, shine(PU, 'y', H[1] + 10, H[1] + 24, 6)); K('blade_edge_b', -3.5, -2.5, 18, 28, 1, shine(CY, 'y', H[1] + 10, H[1] + 30, 7))

# ---- 裾の下に浮く結晶
for k, (x, y, z, L, cs) in enumerate([(5, 1.5, -4, 3, MX), (-4, .5, -5, 4, PU), (1, 1, 4, 3, CY)]):
    C('motes', f'mote_{k + 1}', (x - 1, y + 1, z - 1), (x + 1, y + 1 + L, z + 1), shine(cs, 'y', y, y + 6, k), (0, 45, 0), (x, y, z)); C('motes', f'mote_{k + 1}_top', (x - .5, y + 1 + L, z - .5), (x + .5, y + 2 + L, z + .5), lambda q: lit(CY[4]), (0, 45, 0), (x, y, z)); C('motes', f'mote_{k + 1}_low', (x - .5, y, z - .5), (x + .5, y + 1, z + .5), lambda q: lit(PU[1]), (0, 45, 0), (x, y, z))
# ---- 演出: 裁きの一撃で地面から突き出す結晶 (胸の中に隠してある)

burst(M, 'fx_burst', (0, 35, 0), 5, [(0, -3, 8, 0, 6, 26), (7, 2, 22, 1, 5, 19), (-7, 1, 22, 1, 5, 20), (1, 8, 22, 0, 5, 16), (15, -4, 34, 0, 4, 12), (-15, -3, 34, 0, 4, 13), (9, 13, 36, 1, 4, 11), (-9, 13, 36, 0, 4, 11), (5, -14, 34, 1, 4, 13), (-6, -13, 34, 0, 4, 12)], dens=2)
if __name__ == '__main__':
    import anim_big
    M.save(HERE + '/crystal_mausoleum_seraph', anim_big.seraph(M))
