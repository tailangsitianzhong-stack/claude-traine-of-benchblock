#!/usr/bin/env python3
"""冥魂の助祭 abyssal_candle_deacon: ろうそくの火が冥魂の炎になり、真ん中の火は大きく燃えあがる。左右の腕は枝分かれした白銀の燭台に。背の溶けたろうの中に光。"""
from common import *
M = cath('build_deacon')
rend(M, ['cape'], (3.2, 11.8), (2.2, 14.8), 3, .6, br=1); rend(M, ['hump'], (-1.8, 11.2), (1.4, 14.8), 4, .8, 'south'); rend(M, ['torso'], (-3, 8.9), (-2, 12), 2, .6, br=1); rend(M, ['cloth_x'] if 0 else ['sk_ff'], (.6, 1.4), (-.4, 8.6), 6, .7); rend(M, ['sleeve_r'], (-1, 8.8), (1, 11.6), 7, .7, 'east', 1); rend(M, ['skirt_1', 'skirt_2'], (0, 1.6), (0, 8), 9, .7, 'east')
s = len(M.cubes)
for k, (x, y, z) in enumerate(((7.6, 23.4, 1.6), (8.6, 21.2, -2.6))):
    horn(M, 'head', f'ab_arm{k}', [(3, 18.8, z * .3), (x - 1.8, 18.6 + .3 * k, z * .9), (x, y - 1.6, z), (x, y, z)], 1, 1, .3, tip=False); M.C('head', f'ab_pan{k}', (x - 1, y - .2, z - 1), (x + 1, y + .3, z + 1), silver(.8)); soulw(M, 'head', f'arm{k}', (x, y + .2, z), 3)
mirrored(M, s); soulw(M, 'head', 'crown', (.3, 23.6, -.4), 6)
B = np.array(M.bones['votive']['origin']); soulw(M, 'chest', 'back', (0, 15.4, 5.4), 4)
import cath_small as Z
if __name__ == '__main__': save(M, 'cathedral', lambda: moves(M, Z, 'deacon'))
