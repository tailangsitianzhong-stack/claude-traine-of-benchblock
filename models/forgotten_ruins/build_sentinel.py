#!/usr/bin/env python3
"""苔の衛兵 moss_sentinel: 苔むした石の巨兵。右肩に崩れた祠、左肩に琥珀の結晶、腹の裂け目に欠けた太陽の歯車。右手に緑青の大斧。"""
from forgotten import *
M = Model('moss_sentinel', 256, 2, SH, uvh=128); C, S, bone = M.C, M.S, M.bone; M.pad = 1
st = lambda moss=.22, drip=.3, lift=0., **k: rock(SG, moss, drip, lift=lift, **k); joint = tone(WD_, (1, 2), .9)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 16.5, 0)); bone('chest', 'body', (0, 21, 0)); bone('head', 'chest', (0, 31, -3)); bone('core', 'chest', (.5, 21.5, -4)); bone('shrine', 'chest', (12.5, 32, 3)); bone('beard', 'head', (0, 32, -8.5))
for s, n in ((1, 'right'), (-1, 'left')):
    bone(f'{n}_arm', 'chest', (11.5 * s, 28.5, 0)); bone(f'{n}_pauldron', 'chest', (10 * s, 29, 0)); bone(f'{n}_forearm', f'{n}_arm', (11.75 * s, 20.5, 0)); bone(f'{n}_leg', 'root', (5 * s, 16, 0)); bone(f'{n}_shin', f'{n}_leg', (5 * s, 9, -.5)); bone(f'{n}_foot', f'{n}_shin', (5 * s, 2.5, 0))
limb(M, 'right_arm', 'right_forearm', (11.75, 10, 0), (14, 11, -4.5), (1, -.2, .7)); limb(M, 'left_arm', 'left_forearm', (-11.75, 10, 0), (-15, 11, -2.5), (-1, -.2, .7))
for s, n in ((1, 'right'), (-1, 'left')): Fs = limb(M, f'{n}_leg', f'{n}_shin', (5 * s, 2.5, 0), (6.5 * s, 2.5, 0), (.5 * s, 0, -1)); M.bones[f'{n}_foot']['rot'] = euler(Fs.T @ rot((0, -8 * s, 0)))
# ---- 頭
def face(q):
    if q.face == 'up' and abs(q.x) < 1.5: return moss_c(q)
    return eyes(st(.16, .1), 1, 3.5, 35, 36, 0, 4.3, SG)(q)
C('head', 'skull', (-4, 30.5, -8.5), (4, 39, -.5), face); C('head', 'crown', (-3.5, 38.5, -7.5), (3.5, 40, -1.5), st(.45, .2, .2)); C('head', 'nose', (-1, 33.5, -9.5), (1, 37, -8), st(0, 0, .5))
S('head', 'brow', (.5, 36, -9.75), (4.75, 37.25, -7.75), st(.1, 0, .6), (0, 0, 7), (.5, 36, -8.5)); C('head', 'mouth', (-3, 31.75, -9.25), (3, 33.5, -8), lambda q: ramp(SG, .2) if q.face == 'north' and 32.25 <= q.y < 32.75 and abs(q.x) < 2 else st(0, 0, .35)(q)); S('head', 'cheek', (3, 31.5, -9), (4.5, 35, -5), st(.1, 0, .1))
for k, (x, y0, y1, z, t) in enumerate([(0, 25.5, 32, -9.5, 4), (2.75, 26.5, 34, -9.1, 3), (-2.75, 27, 34, -9.1, 3), (4, 28, 35, -7.6, 2), (-4, 28, 35, -7.6, 2)]): C('beard', f'beard_{k + 1}', (x - t / 2, y0, z), (x + t / 2, y1, z + 1), vine(y0, 2.6, k + 3, 1))
S('beard', 'beard_side', (4, 28.5, -7.5), (5, 34.5, -3.5), vine(28.5, 2.5, 9, 1)); C('beard', 'beard_in', (-3.5, 28.5, -8.5), (3.5, 32, -6), moss_(-.6)); C('beard', 'beard_up', (-3, 31, -9.75), (3, 32, -8.75), moss_(.5))
S('head', 'ear', (4, 34, -5.5), (6.5, 37.5, -2), st(.4, .3)); S('head', 'horn', (5, 37, -5), (7, 40, -2.5), st(.45, .5, .1)); S('head', 'horn_tip', (5.5, 39.5, -4.5), (7, 42, -3), st(.35, .4, .4))
# ---- 胴: 胸の石板の下が裂け、土と火の中で歯車が光る
C('chest', 'chest_in', (-6, 18, -2.5), (6, 26, 3.5), lambda q: hot(q, 1, .07, .35, 3) or tone(WD_, (2, 2), .7)(q)); C('chest', 'back', (-9, 22.5, -1), (9, 32, 5.5), st(.35, .4)); C('chest', 'back_up', (-7.5, 27, 4.5), (7.5, 33.5, 7.5), st(.5, .4, .1))
S('chest', 'pec', (.25, 24.5, -5.75), (9.75, 32, 1), st(.2, .3, .15), (0, 0, 0)); C('chest', 'collar', (-6, 31, -4), (6, 33, 3), st(.4, .3)); S('chest', 'rib', (5.5, 20.5, -4.75), (9, 24.5, 2.5), st(.12, .2, .05), (0, 0, -8), (7, 24, 0)); S('chest', 'rib_low', (4.75, 18.75, -3.75), (7.5, 21, 2), st(.1, 0, -.2), (0, 0, -12), (6, 21, 0))
C('chest', 'pec_chip', (1.5, 23, -5.25), (4, 24.5, -3), st(.1, 0, -.2)); C('chest', 'pec_chip_b', (-8.5, 22.75, -5), (-6, 24.5, -2.5), st(.2, 0, -.2))
gear_p = lambda q: glowc(3.6 + .9 * (math.hypot(q.x - .5, q.y - 21.5) < 1.6) + (rnd(q.i, q.j) - .5) * .9)
ringz(M, 'core', 'core_ring', (.5, 21.5, -4.25), 2.25, .75, 1, 8, gear_p, a0=22.5); teeth(M, 'core', 'core_tooth', (.5, 21.5, -4.25), 2.5, [(45 * k, 1.25, 1) for k in range(8) if k != 4], .9, gear_p); C('core', 'core_seed', (-.5, 20.5, -4.75), (1.5, 22.5, -3.5), amber(5, 3.4)); C('chest', 'core_glow', (-3.5, 18.5, -3), (4.5, 24.5, -2.25), fire_c((.5, 21.5, -3), .75, 3.4))
sunp = lambda q: stamp(lambda r: None, SUN11, 6.75, 28.25, v=4.2, halo=False)(q); sunp.cut = True; C('chest', 'sun_mark', (4, 25.5, -6), (9.5, 31, -5.5), sunp); C('chest', 'sun_vein', (6.5, 24.5, -6), (7, 26, -5.5), amber(3.6, 3)); C('chest', 'sun_vein_b', (3, 24, -6), (7, 24.5, -5.5), amber(3.4, 3))
for k, (x, y, r) in enumerate([(3, 31.5, 20), (5.5, 32.25, 12), (4.25, 33.5, 16)]): C('chest', f'beam_{k + 1}', (x - 1, y, -2), (x + 2.5, y + 1.5, 5), grain(), (0, 0, r), (x, y, 0))
# ---- 腰
C('body', 'pelvis', (-7, 14.5, -3.75), (7, 18.75, 3.75), st(.15, .2, -.05)); C('body', 'belt', (-7.75, 16.5, -4.5), (7.75, 18.75, 4.25), st(.3, .3, .3)); C('body', 'plate', (-3.5, 13.5, -5.25), (3.5, 18.5, -3.5), st(.2, .2, .35)); C('body', 'plate_tip', (-2, 11.75, -5), (2, 13.75, -3.75), st(0, 0, .1)); C('body', 'plate_back', (-4, 12.5, 3.5), (4, 18, 4.75), st(.35, .3))
# ---- 肩: 右は祠を載せた大きな板、左は琥珀の結晶
C('right_pauldron', 'sh_r', (8.5, 25.5, -5.5), (17.5, 32.5, 5.5), st(.42, .6, .1), (0, 0, -9), (10, 30, 0)); C('right_pauldron', 'sh_r_low', (10, 23.5, -4.5), (16.75, 26.5, 4.5), st(.2, .3, -.15), (0, 0, -9), (10, 30, 0)); C('left_pauldron', 'sh_l', (-16.5, 26, -5), (-9, 33, 5), st(.45, .6, .1), (0, 0, 7), (-10, 30, 0)); C('left_pauldron', 'sh_l_top', (-15, 32.5, -4), (-9.5, 34, 4), moss_(.2), (0, 0, 7), (-10, 30, 0))
for k, (x, y, z, d, w, L) in enumerate([(-12.5, 34, 0, (-.05, 1, 0), 2, 4.5), (-14.5, 33.5, -1, (-.4, 1, -.1), 1.5, 2.25), (-10.7, 34, -1, (.35, 1, -.1), 1.5, 2), (-13, 33.6, 2.2, (-.1, 1, .4), 1.5, 2.5)]): ambers(M, 'left_pauldron', f'amb_{k + 1}', (x, y, z), d, w, L)
for k, (b, a, z, y0, amp) in enumerate([('left_pauldron', (-17.25, 24.5, -4), (-16.75, 32, 4), 24.5, 4), ('left_pauldron', (-15.5, 27, -5.75), (-10, 33, -5.25), 27, 4), ('right_pauldron', (17.75, 23, -4.5), (18.25, 31, 4.5), 23, 5), ('right_pauldron', (11, 26, -6.25), (17, 31.5, -5.75), 26, 4), ('right_pauldron', (10.5, 25, 5.5), (17.5, 32, 6), 25, 4)]): C(b, f'vine_sh{k + 1}', a, z, vine(y0, amp, k + 20))
# ---- 祠
sh = lambda lift=0., m=.28: st(m, .5, lift)
C('shrine', 'sr_base', (6.5, 32.5, -1.5), (19, 34, 9), st(.55, .5)); C('shrine', 'sr_step', (7.5, 34, -.5), (18, 35, 8.5), sh(.2)); C('shrine', 'sr_step_f', (9.5, 33.5, -2.5), (16, 34.5, -1.5), sh(.1))
for k, (x, z) in enumerate([(9, 1), (16.5, 1), (9, 7), (16.5, 7)]): C('shrine', f'sr_col{k + 1}', (x - 1, 35, z - 1), (x + 1, 41.5, z + 1), sh(.25, .14)); C('shrine', f'sr_cap{k + 1}', (x - 1.5, 40.75, z - 1.5), (x + 1.5, 41.5, z + 1.5), sh(.4, 0)); C('shrine', f'sr_foot{k + 1}', (x - 1.5, 35, z - 1.5), (x + 1.5, 35.75, z + 1.5), sh(0, .2))
C('shrine', 'sr_lintel', (6.5, 41.5, -1.5), (19, 43, 9.5), sh(.25)); C('shrine', 'sr_roof', (8, 43, -.5), (17.5, 44.5, 8.5), sh(.1, .35)); C('shrine', 'sr_roof_b', (9.5, 44.5, .5), (16, 45.75, 7.5), sh(.25, .4)); C('shrine', 'sr_roof_c', (12.5, 45.75, 1.5), (15.5, 46.5, 6), sh(.3, .3)); C('shrine', 'sr_gable', (11.5, 43, -1), (14, 44.5, -.5), lambda q: ramp(SG, .3))
C('shrine', 'candle', (13, 35, 1.5), (14, 37.5, 2.5), amber(5, 3)); C('shrine', 'candle_b', (14.5, 35, 2), (15.25, 36, 2.75), amber(4.6, 3)); C('shrine', 'sr_vine_a', (17, 34.5, -2), (19.5, 42.5, -1.5), vine(34.5, 6, 31)); C('shrine', 'sr_vine_b', (11, 38, -2), (13.5, 43.5, -1.5), vine(38, 3, 32)); C('shrine', 'sr_vine_c', (19, 33.5, 1), (19.5, 42.5, 6), vine(33.5, 6, 33)); C('shrine', 'sr_vine_d', (8, 36, 9.5), (17, 43, 10), vine(36, 5, 34)); C('shrine', 'sr_hang', (18.75, 24, -1), (19.25, 33.5, 5), vine(24, 7, 35))
# ---- 腕
S('right_arm', 'arm_in', (9.75, 19.5, -2), (13.75, 27.5, 2), joint); S('right_arm', 'arm_up', (9, 20.5, -2.75), (14.5, 26.5, 2.75), st(.12, .2)); S('right_forearm', 'elbow', (10, 18, -2), (13.5, 21, 2), grain()); S('right_forearm', 'fore', (8.75, 11.5, -3.5), (14.75, 19, 3.25), st(.18, .3, .05)); S('right_forearm', 'fore_rim', (8.5, 17, -3.75), (15, 19.25, 3.5), st(.25, .3, .3))
S('right_forearm', 'fur_side', (14.75, 9.5, -3), (15.25, 19.5, 3), vine(9.5, 5, 51, .9)); S('right_forearm', 'fur_front', (11, 12, -4), (15, 19.5, -3.5), vine(12, 4.5, 52, .85)); S('right_forearm', 'fur_top', (13, 18.5, -2.5), (15.5, 20.5, 2.5), moss_(.3)); C('right_forearm', 'fore_gem', (13, 14.5, -4.75), (14.25, 16, -4), amber(4.8, 3.6))
S('right_forearm', 'hand', (9.25, 8.5, -2.75), (14.25, 12, 2.5), st(.1, .1, .1)); S('right_forearm', 'thumb', (9, 7.5, -3.75), (10.75, 10.5, -1.75), st(0, 0, .3))
for k in range(4): S('right_forearm', f'finger_{k + 1}', (13, 7, -2.75 + 1.4 * k), (14.75, 10.5, -1.5 + 1.4 * k), st(0, 0, .25 - .1 * (k % 2))); S('right_forearm', f'grip_{k + 1}', (10.5, 6.5, -2.75 + 1.4 * k), (14, 7.75, -1.5 + 1.4 * k), st(0, 0, .1 * (k % 2)))
# ---- 脚
S('right_leg', 'thigh_in', (3.25, 8, -1.75), (6.75, 15.5, 1.75), joint); S('right_leg', 'thigh', (2.25, 9.75, -2.75), (7.75, 16.25, 2.75), st(.16, .3)); S('right_shin', 'knee', (3, 7.75, -4.25), (7, 11, -1.25), st(.12, .2, .45)); S('right_shin', 'shin', (2.25, 2.5, -3), (7.75, 9.25, 3), st(.16, .3, .05)); S('right_shin', 'shin_rim', (2, 7, -3.25), (8, 9, 3.25), st(.25, .3, .2))
S('right_foot', 'foot', (1.75, 0, -4), (8.25, 3, 3.75), st(.18, .2, 0)); [S('right_foot', f'toe_{k + 1}', (x, 0, -5.75), (x + 2, 2.25, -3.5), st(.08, 0, .3)) for k, x in enumerate((1.75, 4, 6.25))]
# ---- 大斧: ローカルの +Y が斧頭の向き、-Z が刃
H = at_world(M, 'right_forearm', (14, 9.5, -4.5)); H = [round(float(v) * 2) / 2 for v in H]; R, _ = world(M, 'right_forearm'); bone('axe', 'right_forearm', H, euler(R.T @ basis((-.85, .07, -.52), (.1, .92, .3)))); A = lambda n, a, z, p, **k: C('axe', n, np.array(H) + a, np.array(H) + z, p, **k)
A('haft', (-.75, -7, -.75), (.75, 15, .75), lambda q: moss_c(q) if noise(q, 3, 9) < .3 else grain()(q)); A('butt', (-1.5, -9.5, -1.5), (1.5, -7, 1.5), metal(DS, lift=.9)); A('butt_in', (-1, -9.75, -1), (1, -9, 1), lambda q: ramp(DS, .3)); A('haft_end', (-1, 15, -1), (1, 17, 1), grain(WD_, .4)); A('wrap', (-1, 5, -1), (1, 7, 1), joint)
A('socket', (-1.5, 10, -2), (1.5, 15, 2), st(.1, 0, .2)); A('socket_mark', (-1.75, 11.5, -1), (1.75, 13.5, 1), lambda q: ramp(MS_, 1.5))
bl = lambda q: moss_c(q) if noise(q, 3.4, 8) < .2 else ramp(CU, 3.6) if q.z < H[2] - 8 + .0 and q.face in ('east', 'west') and q.i < 2 else metal(mixr, lift=.35)(q); mixr = [mix(a, b, .55) for a, b in zip(CU, SG)]
profile(M, 'axe', 'blade', H, [(6.5, 7.5, -9.5, -7), (7.5, 8.5, -9.75, -5.5), (8.5, 10, -9.5, -3.5), (10, 11.5, -9.25, -2), (11.5, 13.5, -9, -2), (13.5, 15, -9.5, -2), (15, 16.5, -9.75, -3.5), (16.5, 17.5, -10, -5.5), (17.5, 18.5, -9.75, -7.5)], 1, bl)
profile(M, 'axe', 'edge', H, [(7, 8.5, -10, -9.5), (9, 11, -10.25, -9), (11.5, 14, -10, -9), (14.5, 16.5, -10.5, -9.5), (17, 18, -10.75, -9.75)], .5, metal(CU, lift=1.6)); profile(M, 'axe', 'horn', H, [(10.5, 14.5, 2, 4), (11, 15.5, 4, 6), (12.5, 17, 6, 7.5), (14.5, 18, 7.5, 8.5)], 1, bl)
crescent(M, 'fx_slash', (0, 25, 1.5), 7, 30, 8); burst_(M, 'fx_chips', (0, 23, 1.5), 4, [(math.sin(a) * r, 0, math.cos(a) * r, w, h, g) for a, r, w, h, g in ((0, 2, 3, 6, 0), (1.2, 5, 2, 5, 0), (2.4, 4, 3, 6, 0), (3.6, 5, 2, 4, 0), (4.9, 5, 3, 5, 0), (.6, 7, 2, 2, 1), (3, 7, 2, 2, 1), (5.4, 7, 2, 2, 1), (2, 8, 2, 3, 0), (4.2, 8, 2, 3, 0))])
if __name__ == '__main__':
    import forgotten_small; finish(M, getattr(forgotten_small, 'sentinel', None))
