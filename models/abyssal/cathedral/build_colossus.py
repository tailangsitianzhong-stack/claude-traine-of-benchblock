#!/usr/bin/env python3
"""冥魂の巨像 abyssal_rose_colossus: 黒曜の聖堂。薔薇窓の輪から白銀の棘が放射し、折れた尖塔の跡から炎。壁と柱に走る割れ目が燃える。"""
from common import *
M = cath('build_colossus')
rend(M, ['wall', 'butt_13_r', 'butt_20_r', 'sill_', 'corn'][:3] + ['corn'], (8.8, 14.2), (7.4, 26.8), 2, 1.); rend(M, ['wall', 'butt_13_l', 'butt_20_l', 'corn'], (-8.2, 17), (-6.6, 26.8), 12, .9); rend(M, ['gab_1', 'gab_2', 'gab_3'], (3.4, 26.4), (.4, 32), 3, .9); rend(M, ['sh_r'], (10, 23), (13.6, 26.8), 4, .9); rend(M, ['fist_r', 'fist_b_r'], (14.8, 1.6), (13.8, 8.6), 5, 1.); rend(M, ['fist_r'], (-2.4, 3.6), (1.6, 8.6), 6, .9, 'east'); rend(M, ['col_l_r', 'neck_r', 'cap_r'], (10.4, 9), (12.6, 17.2), 7, .9); rend(M, ['col_u_r', 'ring_u_r'], (-1, 16.8), (1, 23.6), 8, .9, 'east'); rend(M, ['shin_r', 'thigh_r', 'knee_r'], (4.4, 2.4), (6, 10.4), 10, .85); rend(M, ['wall', 'gab_1'], (-6.6, 13.4), (-6, 27.6), 9, .9, 'south'); rend(M, ['side_l', 'brow', 'chin'], (-2.6, 22), (-3.4, 28.6), 11, .6)
c = np.array([0, 18.75, -5.7])
for k in range(8): a = math.radians(45 * k + 22.5); d = np.array([math.sin(a), math.cos(a), 0]); horn(M, 'chest', f'ab_ry{k}', [c + d * 6.9, c + d * 8.9 + [0, 0, -.9], c + d * 10.2 + [0, 0, -1.3]], 1.5, 1, .4) if k not in (0, 7) else None
s = len(M.cubes); horn(M, 'right_pauldron', 'ab_pd', [(15.4, 26, 0), (18.4, 28.4, 0), (18.6, 32.6, 0)], 2, 1.5, .4); mirrored(M, s)
soulw(M, 'left_pauldron', 'broken', (-11.4, 31.2, 0), 6); soulw(M, 'right_pauldron', 'spire', (11.75, 37, 0), 4); soulw(M, 'chest', 'ridge', (0, 34.4, 1.2), 4); soulw(M, 'head', 'face', (1.6, 28.6, -8.8), 4); soulw(M, 'rose', 'rose', (0, 18.2, -6.8), 6)
import cath_big as Z
if __name__ == '__main__': save(M, 'cathedral', lambda: moves(M, Z, 'colossus'))
