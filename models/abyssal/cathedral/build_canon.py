#!/usr/bin/env python3
"""冥魂の司祭長 abyssal_censer_canon: 司教冠の割れ目から炎が噴き、両脇に白銀の翼飾り。肩に反り返る角、香炉は棘の冠をかぶって四隅が燃え、中の炎が窓を破って出る。"""
from common import *
M = cath('build_canon'); C = M.C
rend(M, ['alb_f'], (.6, 3), (-.4, 18), 4, .85); rend(M, ['cope_1', 'cope_2'], (-6, 27), (-4.4, 31), 3, .7, br=1); rend(M, ['tr_1'], (5.6, 16), (4.4, 28.6), 5, .85, 'south'); rend(M, ['tr_2'], (-6, 3), (-5, 15.4), 6, .85, 'south'); rend(M, ['cp_r'], (-2, 13.4), (1.4, 28), 7, .95, 'east', 3); rend(M, ['sleeve_r'], (-1.4, 18.2), (1.4, 23.6), 8, .8, 'east'); rend(M, ['arm_r'], (1, 22), (-1, 29), 9, .8, 'east'); rend(M, ['cn_base', 'cn_bowl'], (9, 3), (12, 4.6), 10, .6, br=1)
# 冠: 両脇の翼飾りと、割れ目から立つ炎
s = len(M.cubes)
for k, (y, x, L, z) in enumerate(((38, 6.2, 6.6, -1.4), (40, 6.2, 8.6, .8), (42.4, 5.6, 9.6, 2.6))): horn(M, 'head', f'ab_mw{k}', [(4., y, z), (x, y + L * .3, z), (x + 1.2 - .2 * k, y + L * .66, z), (x + .6 - .2 * k, y + L, z)], 1.5, 1, .5)
# 肩: 外套の上に重なる白銀の角
for k, (z, L) in enumerate(((-2.8, 0), (0, 1.6), (2.8, .4))): horn(M, 'chest', f'ab_pd{k}', [(6.4, 29.6, z), (9.6, 31.4 + L * .3, z * 1.2), (11, 34.6 + L, z * 1.3), (10.2, 37 + L, z * 1.3)], 2, 1, .4)
C('chest', 'ab_ep', (5.4, 29.4, -3.75), (8.6, 31, 3.75), silver(.2), (0, 0, -12), (6, 30, 0)); mirrored(M, s)
soulw(M, 'head', 'mitre', (1.9, 41.4, -2.2), 6); soulw(M, 'head', 'mask', (1.8, 33.6, -4.4), 4); soulw(M, 'chest', 'sh_r', (8.4, 32, 0), 3); soulw(M, 'chest', 'sh_l', (-8.4, 32, 0), 3)
# 香炉: 屋根から開く棘、四隅の火、窓から噴く炎
B = np.array(M.bones['censer']['origin']); a_ = lambda *p: B + np.array(p, float)
for k, (x, z) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1))): horn(M, 'censer', f'ab_ct{k}', [a_(2.6 * x, -7.4, 2.6 * z), a_(4.8 * x, -5.4, 4.8 * z), a_(5.4 * x, -2.8, 5.4 * z)], 1, .5, .5); horn(M, 'censer', f'ab_cb{k}', [a_(4. * x, -13.6, 4. * z), a_(5.8 * x, -14.6, 5.8 * z), a_(6.6 * x, -13, 6.6 * z)], 1.5, 1, .4)
soulw(M, 'censer', 'cn_f', a_(0, -11.8, -4.6), 4); soulw(M, 'censer', 'cn_b', a_(0, -11.8, 4.6), 4); soulw(M, 'censer', 'cn_t', a_(.3, -7., .35), 6)
import cath_big as Z
if __name__ == '__main__': save(M, 'cathedral', lambda: moves(M, Z, 'canon'))
