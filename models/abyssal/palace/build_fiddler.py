#!/usr/bin/env python3
"""冥魂の楽士 abyssal_dirge_fiddler: 帽子の先が燃え、つばに弔いの灯が3つ。割れた仮面の涙が太く流れ、ヴァイオリンの渦巻きは白銀の角になる。"""
from common import *
M = pal('build_fiddler'); G = mob.G; D = 1.25
wrap(M, ['mask'], lambda p: seam_(p, [[(-.7, 21 + D), (-1.4, 20 + D), (-.9, 19 + D), (-1.5, 17.6 + D), (-.8, 16.4 + D), (-1.1, 14.6 + D)]], .5, keep=True))
rend(M, ['sk_b'], (1.8, 1.6), (-1, 9.4), 2, .75, 'south'); rend(M, ['coat', 'hump'], (-1.8, 12.4), (1.2, 16), 3, .7, 'south', 1); rend(M, ['sk_s_r'], (1.2, 2), (-.8, 9), 4, .7, 'east'); rend(M, ['crown_1', 'crown_2'], (-1.8, 22 + D), (-.6, 26.4 + D), 5, .6, br=1)
soulw(M, 'head', 'hat', (.6, 26.6 + D, .4), 6); [soulw(M, 'head', f'brim{k}', (x, 21.4 + D, z), 3) for k, (x, z) in enumerate(((-5.2, -2.4), (5.4, -.6), (-2.8, 5.)))]
s = len(M.cubes); horn(M, 'head', 'ab_hr', [(3, 23 + D, 1), (5.4, 24 + D, 1.4), (6.2, 26.6 + D, 1.8)], 1.5, 1, .5); mirrored(M, s)
H = np.array(M.bones['violin']['origin']); horn(M, 'violin', 'ab_sc', [H + [0, 11.4, .6], H + [0, 13.2, 1.2], H + [0, 13.6, 2.9]], 1.5, 1, .6); soulw(M, 'violin', 'scroll', H + [0, 12.4, 1.8], 3)
B = np.array(M.bones['fiddle_bow']['origin']); soulw(M, 'fiddle_bow', 'bow', B + [0, 14.6, -.4], 3); soulw(M, 'chest', 'hump', (0, 15.8, 3.6), 4)
import palace_small as Z
if __name__ == '__main__': save(M, 'palace', lambda: moves(M, Z, 'fiddler'))
