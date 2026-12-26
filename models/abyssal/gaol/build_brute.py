#!/usr/bin/env python3
"""冥魂の巨漢 abyssal_gaol_brute: 逆さの鍋の上へ炎が噴き、腹の縫い目が裂けて光る。首かせに白銀の杭、鉄球は中から焼けて人魂を引きずる。"""
from common import *
M = gaol('build_brute'); G = mob.G
split(M, ['belly', 'gut'], (1.2, 16.4), 8, 9, 8, w=.55); split(M, ['belly'], (0, 17.5), 8, 9, 9, w=.5, faces=('south',)); split(M, ['sh_r'], (0, 21.5), 5, 4.5, 3, faces=('east',)); split(M, ['pot'], (-.4, 31.5), 5, 5, 3); split(M, ['pot'], (-2.5, 29.5), 5, 4.5, 4, faces=('east', 'west')); split(M, ['pot'], (.5, 29.5), 5, 5, 4, faces=('south',)); split(M, ['box_r'], (10.6, 11.2), 6, 5, 5); split(M, ['box_r'], (0, 11.2), 6, 5, 5, faces=('east',)); crack(M, ['ball_*'], 4., .36, .6, 6, v=3.8); gleam(M, ['buckle'])
soulw(M, 'head', 'pot', (0, 35.8, -2.5), 6); soulw(M, 'head', 'pot_r', (2.8, 34.0, -.4), 4); soulw(M, 'head', 'pot_l', (-2.8, 34.0, -4.4), 4)
s = len(M.cubes); [spine(M, 'chest', f'ab_stake{k}', (8.9, 26.2, z), (10.6 + .5 * (k == 1), 30.4 + .8 * (k == 1), z * 1.15), 1.5, l=.5) for k, z in enumerate((-5.4, -1.6, 2.2))]; mirrored(M, s)
BC = np.array(M.bones['ball']['origin']); soulw(M, 'ball', 'ball', BC + [0, 8.6, 0], 6); soulw(M, 'ball', 'ball_b', BC + [-2.6, 4.6, 2.1], 4)
import gaol_big as Z
if __name__ == '__main__': save(M, 'gaol', lambda: moves(M, Z, 'brute'))
