#!/usr/bin/env python3
"""冥魂の歌い手 abyssal_prism_cantor: 仮面の割れ目が燃え、頭のうしろに欠けた白銀の光輪。楽譜の板の上に人魂が音符のように並ぶ。"""
from common import *
M = cath('build_cantor')
rend(M, ['coif_b'], (-1.8, 18.6), (1.4, 25.2), 3, .7, 'south'); rend(M, ['coif_s_r'], (-2, 19), (1.4, 24.6), 4, .7, 'east'); rend(M, ['vl_1'], (1.8, 25.2), (-1.4, 17), 8, .75, 'south'); rend(M, ['sk_b'], (-1.6, 1.4), (1.2, 10), 5, .8, 'south'); rend(M, ['sk_s_r'], (1.6, 1.6), (-1, 9.8), 6, .75, 'east')
c = np.array([0, 24, 4.6]); R = 6.4; P = [c + [R * math.sin(a), R * math.cos(a), 0] for a in np.radians(np.linspace(-128, 100, 10))]
for i, (p, q) in enumerate(zip(P, P[1:])): mob.G.seg(M, 'head', f'ab_ring{i + 1}', p, q, 1, 1, silver(.3), (0, 0, 1), .2)
for k, a in enumerate((-96, -58, -20, 20, 58)): a = math.radians(a); d = np.array([math.sin(a), math.cos(a), 0]); horn(M, 'head', f'ab_ry{k}', [c + d * (R + .2), c + d * (R + 1.8 + .9 * (k % 2 == 0)), c + d * (R + 2.8 + 1.6 * (k % 2 == 0))], 1, .5, .6)
soulw(M, 'head', 'mask', (1.7, 22.4, -4.2), 4); soulw(M, 'head', 'halo', c + [R * math.sin(math.radians(112)), R * math.cos(math.radians(112)) - .4, 0], 3); H = np.array(M.bones['score']['origin']); [soulw(M, 'score', f'note{k}', H + [x, 8.2 + .5 * (k == 1), -.2], 3 if k != 1 else 4) for k, x in enumerate((-3.2, 0, 3.2))]
soulw(M, 'chest', 'back', (-2.4, 15.4, 4.6), 3)
import cath_small as Z
if __name__ == '__main__': save(M, 'cathedral', lambda: moves(M, Z, 'cantor'))
