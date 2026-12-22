#!/usr/bin/env python3
"""守護者 ember_siege_beast: 背に大砲と軍旗を載せた鉄の猛獣。角と牙が赤熱している。1ユニット = 1ドット。"""
import ember
from ember import *
ember.BIG = True
M = Model('ember_siege_beast', 256, 1, EMBER_SHADE, uvh=512); C, S, bone = M.C, M.S, M.bone; M.pad = 1
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 32, 0)); bone('head', 'body', (0, 34, -20)); bone('jaw', 'head', (0, 26, -23)); bone('heart', 'body', (0, 18, -4)); bone('flame_back', 'body', (0, 46, -9))
LEG = dict(fore=((14, 34, -11), (16, 19, -9), (16, 6, -11)), hind=((12, 32, 20), (14, 18, 23), (14, 6, 21)))
for s, n in ((1, 'right'), (-1, 'left')):
    for k, (h, kn, a) in LEG.items(): bone(f'{n}_{k}', 'body', (h[0] * s, *h[1:])); bone(f'{n}_{k}_shin', f'{n}_{k}', (kn[0] * s, *kn[1:])); bone(f'{n}_{k}_foot', f'{n}_{k}_shin', (a[0] * s, *a[1:]))
plate, dark_, bright = iron(.35, ''), iron(.1, '', -1), iron(.05, '', .6)
# ---- 胴: 八角の胴に鉄の輪を重ねる
belly = lambda q: glowc(1.6 + 2.6 * noise(q, 3)) if q.face == 'down' and noise(q, 5, 3) > .52 else dark_(q)
C('body', 'trunk', (-14, 21, -14), (14, 43, 25), iron(.35, '', -.2)); C('body', 'trunk_top', (-10, 43, -13), (10, 46, 24), iron(.3, 'm', .1)); C('body', 'trunk_low', (-10, 16, -12), (10, 21, 20), belly)
for k, (z, d, g) in enumerate([(-19, 8, 2), (-3, 5, 1), (10, 5, 1)]):
    p = iron(.3, 't' if k else 'c', .3 if k == 0 else .1); C('body', f'ring_{k}_side', (-15 - g, 22 - g, z), (15 + g, 41 + g, z + d), p); C('body', f'ring_{k}_top', (-11 - g, 41 + g, z + .5), (11 + g, 45 + g, z + d - .5), iron(.2, 'm', .4)); C('body', f'ring_{k}_low', (-11 - g, 17 - g, z + .5), (11 + g, 22 - g, z + d - .5), iron(.2, '', -.4))
C('body', 'throat', (-11, 22, -21), (11, 40, -18), lambda q: glowc(.6) if min(edge(q)) == 1 and rnd(q.i, q.j) > .5 else ramp(IR, .1))
def ember_seam(q): return glowc(2 + 2.2 * noise(q, 4)) if q.j in (1, 2) and noise(q, 6, 2) > .35 else dark_(q)
C('heart', 'belly_a', (-9, 14, -11), (9, 17, 1), ember_seam); C('heart', 'belly_b', (-8, 14.5, 3), (8, 17, 14), ember_seam)
C('body', 'rump', (-12, 22, 25), (12, 41, 31), iron(.4, 'c')); C('body', 'rump_top', (-8, 41, 23), (8, 45, 30), iron(.3, 't', .3))
for k, (x, y, z, d) in enumerate([(9, 47, -15, (.5, 1, -.35)), (-9, 47, -15, (-.5, 1, -.35)), (14, 44, -13, (1, .8, -.2)), (-14, 44, -13, (-1, .8, -.2)), (9, 45, 27, (.5, 1, .5)), (-9, 45, 27, (-.5, 1, .5)), (0, 44, 30, (0, 1, .8))]): spike(M, 'body', f'back_spike_{k + 1}', (x, y, z), d, 6 if k < 2 else 4, 8 if k < 2 else 6, bright, tw=15)
fire(M, 'flame_back', 'fl_back_a', (3, 46, -10), 6, 7, 2); fire(M, 'flame_back', 'fl_back_b', (-5, 46, -8), 4, 5, 6)

# ---- 頭: 角ばった面。眉の下に赤い目
def skull(q):
    if q.face == 'north':
        ax, y = abs(q.x), q.y
        if 33 <= y < 36 and 3 <= ax < 8 and y < 33.6 + (ax - 2) * .45 + 1.4: return glowc(4.9 if 4 <= ax < 7 and y > 34 else 3.2)
        if 32 <= y < 37.4 and 2 <= ax < 9 and y < 36 + (ax - 2) * .2: return ramp(IR, .1)
        if y < 27 and int(ax) % 4 < 1: return glowc(1.2)
    return iron(.35, 'c')(q)
C('head', 'skull', (-10, 28, -37), (10, 44, -20), skull); C('head', 'snout', (-5, 27, -39.5), (5, 33, -36), iron(.25, 'c', .3)); C('head', 'brow_mid', (-2.5, 31, -41), (2.5, 46, -21), iron(.05, 'm', .7)); S('head', 'brow_side', (2.5, 38, -39), (11, 41, -30), iron(.1, 'm', .5), (0, 0, 9), (6, 39, -35))
S('head', 'cheek', (9, 25, -33), (12, 34, -22), iron(.3, 'c', .2)); C('head', 'nape', (-8, 28, -21), (8, 41, -15), dark_)
def teeth(n, up): return lambda q: (ramp(IR, 3.4 if q.i % n == n // 2 else 2.4) if (abs(q.i % n - n // 2) <= (q.j if not up else q.h - 1 - q.j) * .8) else None) if q.face in ('north', 'east', 'west', 'south') else None
C('head', 'teeth_up', (-9, 24.5, -37.5), (9, 28.5, -36.5), lambda q: ramp(IR, 3.2 - .3 * q.j) if q.face in ('north', 'south') and abs(q.i % 5 - 2) <= 2.2 - q.j * .7 else None)
C('jaw', 'maw', (-8, 20, -35.5), (8, 28.5, -22), lambda q: glowc(3.2 + (rnd(q.i, q.j) - .5) * 1.4)); C('jaw', 'jaw', (-9, 13.5, -37), (9, 20.5, -22), iron(.3, 'c', .1)); C('jaw', 'teeth_low', (-9, 20.5, -37.7), (9, 24.5, -36.7), lambda q: ramp(IR, 3.4 - .3 * (3 - q.j)) if q.face in ('north', 'south') and abs(q.i % 6 - 3) <= q.j * .9 + .2 else None)
S('jaw', 'hinge', (8.5, 18, -31), (11, 26, -23), iron(.1, 'c', .4))
def ember_horn(y0, y1): return lambda q: glowc(1.1 + 3.4 * max(0, min(1, (q.y - y0) / (y1 - y0))) + (noise(q, 2.2, 3) - .5) * 1.8 + (rnd(q.i, q.j, q.n, F(q)) - .5) * .6)
def chainof(b, name, p, segs, y0, y1):
    """曲がった角・牙: (向き, 太さ, 長さ) を順につなぐ (右側。左は鏡写し)"""
    p = np.array(p, float)
    for k, (d, w, L) in enumerate(segs):
        o = [float(v) for v in p]; S(b, f'{name}_{k + 1}', (o[0] - w / 2, o[1] - (1.5 if k else 1), o[2] - w / 2), (o[0] + w / 2, o[1] + L, o[2] + w / 2), (lambda a, z: lambda q: glowc(2.4 + 1.9 * (a + (z - a) * (q.y - o[1]) / L) + (noise(q, 2.4, 3) - .5) * 1.1))(k / len(segs), (k + 1) / len(segs)), aim(d, 0), o); p = p + unitv(d) * L
chainof('head', 'horn', (10, 38, -28), [((1, .1, -.1), 7, 7), ((.55, 1, -.15), 6, 8), ((-.1, 1, -.1), 4, 8), ((-.5, 1, .05), 2, 5)], 38, 60)
chainof('jaw', 'tusk', (9, 19, -33), [((1, -.1, -.7), 7, 7), ((.5, .45, -1), 6, 6), ((.1, 1, -.4), 5, 7), ((-.25, 1, 0), 3, 6)], 19, 40)
S('jaw', 'tusk_band', (8, 14.5, -37.5), (12, 23, -30), iron(0, 'c', .5))

# ---- 脚
def paw(b, x0, x1, z0, n):
    S(b, f'{n}_heel', (x0, 0, z0), (x1, 7, z0 + 13), iron(.3, 't', -.1)); w = (x1 - x0 + 1) / 3
    for k in range(3): S(b, f'{n}_toe{k}', (x0 + w * k - .5, 0, z0 - 7), (x0 + w * k + w - 1.75, 5.5, z0 + 1), bright)
S('right_fore', 'fore_arm', (10, 17, -16), (21, 35, -4), iron(.3, '', -.7)); S('right_fore_shin', 'fore_shin', (9.5, 5, -15.5), (22.5, 19, -3.5), iron(.45, 'c', .1)); S('right_fore_shin', 'fore_band', (9, 6.5, -16.5), (23, 10.5, -2.5), iron(.05, 'm', .5)); S('right_fore_shin', 'fore_cap', (9, 18, -16), (23, 21, -3), bright); paw('right_fore_foot', 9, 23, -16, 'fore')
spike(M, 'right_fore_shin', 'fore_stud_r', (16, 14, -15), (0, .1, -1), 4, 3, bright, 2); spike(M, 'left_fore_shin', 'fore_stud_l', (-16, 14, -15), (0, .1, -1), 4, 3, bright, 2)
S('right_fore_shin', 'fore_bolt', (22, 16, -11), (25, 23, -5), tone(GO, base=1.6), (45, 0, 0), (23, 19.5, -8))
def pad(q):
    e, t, b = edge(q); side = q.face not in ('up', 'down')
    if side and (b < 3 or e < 2): return ramp(GO, 1.9 + (.8 if (b == 2 or e == 0) else -.7 if b == 0 else 0) + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .7)
    if side and b < 9 and noise(q, 3.5, 2) > .3 + .06 * (b - 3): return glowc(3.4 - .5 * (b - 3) + (rnd(q.i, q.j) - .5))
    return iron(.35, '', .1)(q)
S('right_fore', 'pad', (12, 27, -20), (24, 44, -2), pad, (0, 0, -6), (16, 35, -10)); S('right_fore', 'pad_low', (13, 23, -16), (23, 28, -5), brass, (0, 0, -6), (16, 35, -10))
for sx, n in ((1, 'right'), (-1, 'left')):
    for k, (x, y, z, d) in enumerate([(17, 44, -14, (.2, 1, -.2)), (19, 44, -6, (.4, 1, .2)), (24, 39, -14, (1, .3, -.3)), (24, 37, -6, (1, .15, .3)), (18, 39, -20, (.1, .2, -1))]): spike(M, f'{n}_fore', f'pad_spike_{n[0]}{k + 1}', (x * sx, y, z), (d[0] * sx, d[1], d[2]), 5, 7, bright, tw=20)
vein = lambda q: glowc(3.6 + (rnd(q.i, q.j) - .5)) if q.face == 'east' and (q.w // 2 - 1 <= q.i <= q.w // 2 and 4 < q.j < 14 or 5 <= q.j < 7 and abs(q.i - q.w // 2) < 3) else iron(.4, 'c')(q)
S('right_hind', 'thigh', (8, 17, 13), (19, 37, 28), vein); S('right_hind', 'thigh_plate', (18.5, 21, 16), (20.5, 25, 25), iron(.05, '', .5)); S('right_hind_shin', 'hind_shin', (8.5, 5, 16.5), (19, 19, 27), iron(.4, '', -.1)); S('right_hind_shin', 'hind_band', (8, 15, 16), (19.5, 18.5, 27.5), bright); S('right_hind_shin', 'hind_cuff', (8, 6, 16), (19.5, 9, 27.5), iron(.05, 'm', .4)); paw('right_hind_foot', 7.5, 19.5, 16, 'hind')

# ---- 尾
bone('tail_a', 'body', (0, 36, 30), (-14, 0, 0)); bone('tail_b', 'tail_a', (0, 36, 41), (-10, 0, 0)); bone('tail_ball', 'tail_b', (0, 36, 52), (14, 0, 0))
C('tail_a', 'tail_a1', (-5, 31, 29), (5, 41, 36), plate); C('tail_a', 'tail_a2', (-4, 32, 35), (4, 40, 42), iron(.3, '', .2)); C('tail_b', 'tail_b1', (-3.5, 32.5, 41), (3.5, 39.5, 47), plate); C('tail_b', 'tail_b2', (-2.5, 33.5, 46), (2.5, 38.5, 54), iron(.1, '', -.3))
for k, (b, z, y) in enumerate([('tail_a', 32, 41), ('tail_a', 38, 40), ('tail_b', 44, 39.5)]): spike(M, b, f'tail_spike_{k + 1}', (0, y, z), (0, 1, .5), 3, 5, bright, 2)
C('tail_ball', 'ball', (-5.5, 30.5, 53), (5.5, 41.5, 64), iron(.3, 'c', .1)); hotspike = lambda q: ramp(IR, 3) if q.name.endswith('_1') else glowc(2 + rnd(q.i, q.j, q.n) * 1.6)
for k, d in enumerate([(0, 1, 0), (1, 0, 0), (-1, 0, 0), (0, -1, 0), (0, 0, 1), (.8, .8, .5), (-.8, .8, .5), (.8, -.8, .5), (-.8, -.8, .5)]): spike(M, 'tail_ball', f'ball_spike_{k + 1}', np.array([0, 36, 58.5]) + unitv(d) * (5.5 if k < 5 else 7), d, 5, 6, hotspike, tw=10)

# ---- 大砲: 砲身は前上がり
bone('turret', 'body', (0, 46, 10)); bone('cannon', 'turret', (0, 57, 13), (19, 0, 0)); bone('barrel', 'cannon', (0, 59, 6))
C('turret', 'mount', (-10, 45.5, 1), (10, 50, 22), iron(.2, 'm', .1)); S('turret', 'cheek_low', (8, 47, 3), (13, 56, 21), iron(.35, 'c')); S('turret', 'cheek_high', (8.5, 56, 8), (12.5, 62, 18), iron(.15, 'c', .3)); S('turret', 'axle', (12, 54, 10), (15, 60, 16), iron(0, 'c', .6)); S('turret', 'brace', (10, 45, 20), (14, 52, 26), tone(GO, base=1.4))
hotb = lambda q: hot(q, 1, .05, .45, 5) or iron(.35, '', 0)(q)
C('cannon', 'breech', (-8, 51, 4), (8, 67, 22), iron(.3, 'c', .1)); C('cannon', 'breech_cap', (-6, 53, 22), (6, 65, 26), iron(.1, 'c', .4)); C('cannon', 'breech_box', (-5, 67, 9), (5, 70, 19), iron(.2, 'c', .3))
C('barrel', 'barrel', (-6.5, 52.5, -17), (6.5, 65.5, 5), hotb); C('barrel', 'barrel_ring', (-7.5, 51.5, -8), (7.5, 66.5, -4), iron(.05, 'm', .5))
def muzzle(q):
    if q.face == 'north' and min(edge(q)) >= 3: return glowc(.4 + .55 * min(edge(q)) + (1.4 if q.j > 9 else -.6 if q.j < 6 else 0) + (rnd(q.i // 2, q.j // 2) - .5) * 1.4)
    return iron(.15, '', .5)(q)
C('barrel', 'muzzle', (-9, 50, -26), (9, 68, -16), muzzle); C('barrel', 'muzzle_lip_t', (-9.5, 65.5, -28), (9.5, 68.5, -25), iron(.1, '', .7)); C('barrel', 'muzzle_lip_b', (-9.5, 49.5, -28), (9.5, 52.5, -25), iron(.1, '', .3)); S('barrel', 'muzzle_lip_s', (6.5, 52.5, -28), (9.5, 65.5, -25), iron(.1, '', .5))
C('turret', 'stack_base', (-17, 47, 18), (-9, 57, 27), iron(.4, 'c')); C('turret', 'stack', (-15.5, 57, 20), (-10.5, 66, 25), tone(RU, base=1.2)); C('turret', 'stack_top', (-16.5, 66, 19), (-9.5, 70, 26), lambda q: glowc(1.4 + 2 * rnd(q.i, q.j)) if q.face == 'up' and min(edge(q)) >= 2 else iron(.05, '', .4)(q))
# ---- 軍旗
for s, n in ((1, 'right'), (-1, 'left')):
    bone(f'pole_{n}', 'body', (11 * s, 44, 17), (-2, 0, -30 * s)); bone(f'flag_{n}', f'pole_{n}', (11 * s, 77, 17), (0, 0, 30 * s))
S('pole_right', 'pole', (10, 42, 16), (12.5, 84, 18.5), wood); S('pole_right', 'pole_cap', (9, 75, 15), (13.5, 79, 19.5), iron(0, 'c', .5)); S('pole_right', 'pole_boot', (9, 42, 15), (13.5, 50, 19.5), iron(.2, 'c', .1))
S('flag_right', 'flag_bar', (4, 76, 14), (27, 78.5, 16.5), wood); S('flag_right', 'flag_tie_a', (10, 75.5, 13.5), (12, 79, 17), brass); S('flag_right', 'flag_tie_b', (22, 75.5, 13.5), (24, 79, 17), brass)
def flag(q):
    e = min(q.i, q.w - 1 - q.i)
    return ramp(GO, 1.2 + rnd(q.j // 2, q.n)) if e == 0 and q.face in ('north', 'south') else cloth(RD, .5)(q)
S('flag_right', 'flag', (10, 53, 14.75), (24, 76, 15.75), burnt(flag, 53, 11, 2, 3, 1.5, holes=.07))
# ---- 演出: 砲口の炎と、突き上げた地面の溶岩
bone('fx_flash', 'barrel', (0, 59, -20)); fx = [(-3, -2, 6, 8), (3, 2, 6, 6), (0, 0, 8, 10)]
for k, (x, y, w, L) in enumerate(fx): C('fx_flash', f'fx_flash_{k + 1}', (x / 2 - w / 4, 59 + y / 2 - w / 4, -20 - L / 2), (x / 2 + w / 4, 59 + y / 2 + w / 4, -20), lambda q: glowc(4.6 - 2.2 * min(1, max(0, (-20 - q.z) / 5)) + (rnd(q.i, q.j, q.n) - .5) * 1.4), (0, 0, 25 * k), (x / 2, 59 + y / 2, -20))
eruption(M, 'fx_burst', (0, 32, 4), 4, [(0, 0, 0, 9, 30), (9, 3, 20, 7, 22), (-9, 4, 22, 7, 20), (3, -10, 24, 7, 22), (-6, -8, 26, 6, 16), (13, -6, 36, 5, 13), (-14, -2, 38, 5, 12), (2, 11, 30, 6, 15)])
if __name__ == '__main__':
    import ember_big
    settle(M).save(HERE + '/ember_siege_beast', ember_big.beast(M))
