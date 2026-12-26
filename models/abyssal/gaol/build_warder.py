#!/usr/bin/env python3
"""冥魂の獄吏 abyssal_gaol_warder: 南京錠の頭に割れ目が走り、掛け金の輪の中で人魂が燃える。棍棒の頭は内から焼け、左の肩当てに白銀の角。"""
from common import *
M = gaol('build_warder'); G = mob.G
split(M, ['lock'], (0, 21), 6, 6.5, 3); split(M, ['lock_b'], (.5, 21), 5, 6.5, 4, faces=('south',)); split(M, ['lock'], (-2, 21.5), 4, 4, 8, faces=('east', 'west')); crack(M, ['cl_bulge', 'cl_head'], 2.6, .28, .6, 5, v=3.6); split(M, ['cap'], (-6, 16), 4, 3.5, 7); gleam(M, ['bald_seal'])
soulw(M, 'head', 'lock', (0, 28.3, -2.1), 6); soulw(M, 'club', 'club', world_at(M, 'club', M.bones['club']['origin']) * 0 + np.array(M.bones['club']['origin']) + [0, 9.4, 0], 4)
for k, z in enumerate((-1.6, 1.6)): spine(M, 'left_pauldron', f'ab_horn{k}', (-7.4, 16.6, z), (-9.8, 20.2, z * 1.5), 1.25, l=.6)
soulw(M, 'chest', 'back', (-1.5, 14.5, 5.5), 4)
import gaol_small as Z
if __name__ == '__main__': save(M, 'gaol', lambda: moves(M, Z, 'warder'))
