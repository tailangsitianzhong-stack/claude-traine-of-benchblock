#!/usr/bin/env python3
"""冥魂の聖騎士 abyssal_glass_templar: 兜の割れた窓から炎が立ち、小尖塔の先・剣・盾の頂に人魂。兜と盾に白銀の角。"""
from common import *
M = cath('build_templar')
rend(M, ['helm_1'], (-2, 17.4), (1.6, 21.4), 4, .7, 'east'); rend(M, ['pd_r'], (4.4, 14.6), (6.6, 16.6), 3, .6, br=1); rend(M, ['tab_b'], (-1.6, 3.4), (1., 9), 6, .7, 'south'); rend(M, ['torso', 'back'], (2.6, 11.4), (1.8, 16.4), 2, .6, 'south', 1); rend(M, ['sleeve_r', 'fore_r'] if any(c['name'] == 'sleeve_r' for c in M.cubes) else ['fore_r'], (4, 9), (5.6, 12.2), 7, .6, br=1)
s = len(M.cubes); horn(M, 'head', 'ab_hh', [(3.4, 21.6, -3.6), (5.6, 23.4, -3.7), (6.4, 26.4, -3.5)], 1.5, 1, .5); mirrored(M, s)
soulw(M, 'head', 'ridge', (0, 26.4, .2), 6); soulw(M, 'head', 'window', (1.7, 20.2, -4.3), 3); soulw(M, 'right_pauldron', 'spire', (6.2, 22.6, 0), 3); soulw(M, 'left_pauldron', 'broken', (-5.6, 19.6, 0), 4)
H = np.array(M.bones['sword']['origin']); soulw(M, 'sword', 'blade', H + [0, 11.6, 0], 3); B = np.array(M.bones['shield']['origin']); soulw(M, 'shield', 'shield', B + [0, 10.4, 0], 3); [horn(M, 'shield', f'ab_sh{k}', [B + [x * 4.4, 3.4, -.2], B + [x * 6, 6.2, -.4], B + [x * 5.8, 9, -.4]], 1, 1, .5) for k, x in enumerate((1, -1))]
import cath_small as Z
if __name__ == '__main__': save(M, 'cathedral', lambda: moves(M, Z, 'templar'))
