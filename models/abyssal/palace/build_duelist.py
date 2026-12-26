#!/usr/bin/env python3
"""冥魂の決闘者 abyssal_masked_duelist: 仮面の額から炎の羽根が立ち、割れた頬から光がもれる。肩に白銀の三日月の角、剣の籠は棘の鍔になり、刃先に人魂。"""
from common import *
M = pal('build_duelist'); G = mob.G
wrap(M, ['mask'], lambda p: seam_(p, [[(1.2, 24), (.6, 23), (1.3, 22), (2.2, 20.6), (1.7, 19.6), (2.2, 18.4)], [(2.2, 20.6), (2.9, 20)]], .5, keep=True))
rend(M, ['coat_b'], (-1.6, 12.6), (1.4, 17.2), 2, .7, 'south'); rend(M, ['t1_r'], (2.6, 6.4), (1, 10.6), 3, .6, 'south'); rend(M, ['thigh_r'], (.9, 6.2), (2, 10.4), 4, .6, br=1); rend(M, ['arm_r'], (-.6, 13.4), (.5, 17), 5, .6, 'east', 1)
s = len(M.cubes); horn(M, 'right_pauldron', 'ab_pd', [(4.6, 17.6, 0), (6.9, 18.6, 0), (7.5, 21.6, 0)], 1.5, 1, .5); horn(M, 'head', 'ab_hd', [(2.2, 23, -1), (3.8, 24.4, -.6), (3.9, 26.8, .2)], 1, 1, .5); mirrored(M, s)
soulw(M, 'head', 'brow', (0, 23.7, -2.6), 6); soulw(M, 'right_pauldron', 'sh_r', (4.6, 18.1, 0), 3); soulw(M, 'left_pauldron', 'sh_l', (-4.6, 18.1, 0), 3)
H = np.array(M.bones['rapier']['origin']); soulw(M, 'rapier', 'tip', H + [0, 17.2, 0], 3)
for k in range(4): a = math.radians(90 * k + 45); d = np.array([math.sin(a), 0, math.cos(a)]); horn(M, 'rapier', f'ab_g{k}', [H + d * 1.6 + [0, 1.9, 0], H + d * 3 + [0, 2.4, 0], H + d * 3.3 + [0, 4.2, 0]], 1, .5, .6)
import palace_small as Z
if __name__ == '__main__': save(M, 'palace', lambda: moves(M, Z, 'duelist'))
