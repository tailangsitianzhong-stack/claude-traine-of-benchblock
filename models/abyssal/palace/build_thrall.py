#!/usr/bin/env python3
"""冥魂の影の手下 abyssal_shade_thrall: 仮面のかけらの割れ口が燃え、頭から白銀の角。手の甲に炎の割れ目、指の先まで光る。"""
from common import *
M = pal('build_thrall'); G = mob.G
rend(M, ['palm_r'], (-1, 0) if 0 else (4.6, -6.4), (6.4, -3.2), 2, .6, 'up') if 0 else None
gleam(M, ['fc*'] if any(c['name'].startswith('fc') for c in M.cubes) else ['fb*'], .2)
rend(M, ['hood_1'], (-1.6, 6.8), (1.2, 10.6), 3, .7, 'south'); rend(M, ['mound_1', 'neck_1'], (-2.6, .4), (2.4, 4.8), 4, .7, 'south')
s = len(M.cubes); horn(M, 'head', 'ab_hd', [(1.9, 10.6, -.6), (3.9, 11.8, -.2), (4.5, 14.6, .4)], 1.5, 1, .4); mirrored(M, s)
soulw(M, 'head', 'crest', (-.2, 11.6, -1.2), 6); soulw(M, 'pool', 'pool_r', (4.4, .6, 3.4), 3); soulw(M, 'pool', 'pool_l', (-4.6, .6, 2.2), 3)
import palace_small as Z
if __name__ == '__main__': save(M, 'palace', lambda: moves(M, Z, 'thrall'))
