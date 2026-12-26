#!/usr/bin/env python3
"""冥魂の大燭台 abyssal_fallen_chandelier: 消えていた6つの火皿にも冥魂の炎が灯る。輪の外へ白銀の棘、影の腕と体は割れて燃える。"""
from common import *
M = pal('build_chandelier'); G = mob.G; CO = np.array([0, 20.5, -3.5])
for k, a in enumerate((-22, 22, 58, 100, 138, 222, 260, 302)):
    if k in (1, 6): continue
    t = math.radians(a); p = CO + [10.4 * math.sin(t), 10.4 * math.cos(t), 0]; u = p + [1.7 * math.sin(t), max(.5, 1.6 * math.cos(t) + .6), 0]; soulw(M, f'cup_{k + 1}', f'cup{k + 1}', u + [0, 1.5, .12 * (k % 3) - .1], 4 if k in (0, 2, 7) else 3)
for k, a in enumerate((40, 79, 119, 241, 281, 320)): t = math.radians(a); d = np.array([math.sin(t), math.cos(t), 0]); horn(M, 'wheel', f'ab_ry{k}', [CO + d * 10, CO + d * 12 + [0, 0, -.8], CO + d * 13.6 + [0, .4, -1.6]], 1.5, 1, .4)
rend(M, ['sh_r'], (9, 18.6), (13, 23.4), 2, .9); rend(M, ['fore_r'], (10.4, 7.4), (14.6, 11.6), 3, .9); rend(M, ['fore_r', 'arm_r'], (-1.8, 8), (1.8, 19.4), 4, .9, 'east'); rend(M, ['palm_r'], (14.6, 2), (13, 7), 5, .8); rend(M, ['back', 'back_t'], (-3.4, 15), (2.2, 26.6), 6, 1.05, 'south', 3); rend(M, ['shin_r', 'thigh_r'], (3, 2), (5.8, 9.6), 7, .8); rend(M, ['thigh_r'], (-1.6, 5), (1.4, 9.8), 8, .8, 'east', 1)
s = len(M.cubes); horn(M, 'right_pauldron', 'ab_pd', [(13.6, 23.4, 0), (17, 25, 0), (18, 29, 0)], 2, 1.5, .4); soulw(M, 'right_pauldron', 'sh', (10.6, 24.2, .4), 4); mirrored(M, s)
soulw(M, 'head', 'eye', (0, 22.6, -6.4), 6); soulw(M, 'chest', 'back', (0, 25, 5.4), 6)
import palace_big as Z
if __name__ == '__main__': save(M, 'palace', lambda: moves(M, Z, 'chandelier'))
