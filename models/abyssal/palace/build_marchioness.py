#!/usr/bin/env python3
"""冥魂の女侯爵 abyssal_mirror_marchioness: 扇の襟の外に白銀の光条がもう一重開き、髪は炎を戴く。大きな手鏡は割れて縁に棘と人魂が並び、鏡の中から炎が燃え出る。肩に反り返る角、ドレスに裂け目。"""
from common import *
M = pal('build_marchioness'); G = mob.G; C = M.C
wrap(M, ['mask'], lambda p: seam_(p, [[(.8, 39), (.4, 37.6), (1.4, 36.4), (.9, 35), (1.7, 33.8), (1.2, 32)], [(1.4, 36.4), (2.6, 36.9)]], .5, keep=True))
rend(M, ['dr_or'], (4.4, 4), (3, 17), 2, .9); rend(M, ['dr_ol'], (-5.6, 5), (-3, 15), 3, .9); rend(M, ['dr_s_r'], (-3, 3.4), (1.6, 18.6), 4, 1., 'east', 3); rend(M, ['dr_b'], (4.4, 3), (-1, 18.4), 5, 1.05, 'south', 3); rend(M, ['bust'], (-2.8, 27.4), (-1.6, 31), 6, .6, br=1); rend(M, ['slv_r'], (0, 0), (0, .1), 7) if 0 else None; rend(M, ['puff_r'], (4, 29), (6, 32.4), 8, .8); rend(M, ['puff_r'], (-1.4, 29.4), (1.2, 32.4), 9, .8, 'east', 1)
# 扇の襟の外の光条
o = np.array([0, 30.5, 2.6])
for k, a in enumerate((0, 24, -24, 47, -47, 70, -70)):
    t = math.radians(a); d = np.array([math.sin(t), math.cos(t), .12]); L = 1 if k % 2 == 0 and k else 0; q = o + d * 10.4; horn(M, 'chest', f'ab_fan{k}', [o + d * 8.6 + [0, 0, .5], q + d * 1.8 + [0, 0, .7], q + d * (5.2 - 1.2 * abs(a) / 70) + [0, 0, .3]], 1.5, 1, .5)
for k, a in enumerate((35.5, -35.5, 58.5, -58.5)): t = math.radians(a); d = np.array([math.sin(t), math.cos(t), .12]); soulw(M, 'chest', f'fan{k}', o + d * 11.4 + [0, 0, .5], 3)
# 髪: 冠の角と炎
s = len(M.cubes)
for k, (x, z, L) in enumerate(((2.4, -2.2, 3.6), (2.9, -.4, 5.4))): horn(M, 'head', f'ab_tr{k}', [(x, 39.2, z), (x + 1.8, 40.4 + .2 * k, z), (x + 2.4, 40.4 + L, z + .4)], 1.5 if k else 1, 1, .5)
for k, (z, L) in enumerate(((-1.6, 0), (1.4, 1.8))): horn(M, 'right_pauldron', f'ab_pd{k}', [(5.8, 32.4, z), (8.4, 33.4 + .3 * L, z * 1.2), (9.6, 36.6 + L, z * 1.3)], 1.5, 1, .4)
soulw(M, 'right_pauldron', 'puff', (5, 33.3, 0), 3); mirrored(M, s); soulw(M, 'head', 'hair', (0, 46.2, 1.8), 6)
# 手鏡: 縁の棘、割れ目、鏡から出る炎
H = np.array(M.bones['mirror']['origin']); MC = 14.75; m = H + [0, MC, 0]
for k, a in enumerate((-150, -118, -84, -29, 29, 84, 118, 150)): t = math.radians(a); e = np.array([math.sin(t) * 5.8, math.cos(t) * 7.1, -.15]); d = e / np.linalg.norm(e); u = np.array([d[1], -d[0], 0]) * (1 if a > 0 else -1); horn(M, 'mirror', f'ab_mr{k}', [m + e, m + e + d * 1.6 - u * .5, m + e + d * 2.9 - u * 1.5], 1, 1, .5)
wrap(M, ['mr_g'], lambda p: seam_(p, [[(m[0] + x, m[1] + y) for x, y in P] for P in ([(-2.2, 5), (-1, 2.6), (-1.6, .8), (.4, -.6), (0, -2.4), (1.4, -4.8)], [(-1.6, .8), (-4, .2)], [(.4, -.6), (2.6, .4), (4, 1.8)], [(0, -2.4), (-2, -3.8)])], .6, v=5.4, keep=True))
soulw(M, 'mirror', 'glass', m + [0, -2.6, -1.2], 8); soulw(M, 'mirror', 'glass_b', m + [0, -2.6, 1.2], 6); soulw(M, 'mirror', 'crest', m + [0, 9.6, -.1], 4); [soulw(M, 'mirror', f'rim{k}', m + [6.6 * s_, 1.2, -.15], 3) for k, s_ in enumerate((1, -1))]
import palace_big as Z
if __name__ == '__main__': save(M, 'palace', lambda: moves(M, Z, 'marchioness'))
