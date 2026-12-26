#!/usr/bin/env python3
"""冥魂の巨王の手 abyssal_gaoler_hand_right / _left: こぶしの節に曲がった白銀の棘と火、甲の宝石の上に大きな人魂、指輪の石にも火。鎖の枷に人魂。使い方: build_hand.py [--left]"""
from common import *
M = gaol('build_hand'); G = mob.G; LEFT = '--left' in sys.argv; g = -1 if LEFT else 1; X = lambda x, y, z: (x * g, y, z)
mx = lambda *P: [[(x * g, z) for x, z in p] for p in P]
wrap(M, ['back'], lambda p: seam_(p, mx([(-15, -28), (-11, -25), (-12.5, -20), (-9.5, -15), (-12, -9), (-9, -6)], [(18.5, -10), (13.5, -13), (15.5, -19), (12.5, -24), (15, -31)], [(-12.5, -20), (-15, -18)]), 1.2, 'up')); wrap(M, ['back_p'], lambda p: seam_(p, mx([(-8, -24), (-5, -21.5), (-3.5, -24)], [(11, -13), (8, -15), (6, -12)]), .9, 'up'))
wrap(M, ['vamb'], lambda p: seam_(p, mx([(-11, 26), (-5, 22), (-7, 17), (1, 13), (-2, 10)], [(11, 20), (5, 18), (4, 11)], [(-5, 22), (3, 25), (6, 28)]), 1.3, 'up')); split(M, ['cuff'], (4, 12), 7, 9, 5, w=.5, faces=('east', 'west'))
FG = (('index', -12.5, 0), ('middle', -3, 1), ('ring', 6.8, .4), ('little', 16, -1.4))
for k, (n, x, L) in enumerate(FG):
    z = -31 + abs(k - 1) * .8; y = 20 - .3 * k; horn(M, 'hand', f'ab_ks{k}', [X(x, y, z), X(x + .25 * (k - 1.4), y + 5 + L, z - .6), X(x + .5 * (k - 1.4), y + 8 + L, z + 1.2), X(x + .7 * (k - 1.4), y + 10.2 + L, z + 4)], 2.5, 1, .4)
    b = f"{n}_1"; o = M.bones[b]["origin"]; soulw(M, b, n, (o[0], o[1] + 4.9, o[2]), 3, .8)
soulw(M, 'hand', 'gem', X(1.5, 21.6, -18), 10); soulw(M, 'ring_1', 'band', X(6.8, 17.6, -39.2), 6)
for x, k in ((14.5, 'a'), (-14.5, 'b')): horn(M, 'arm', f'ab_cf{k}', [X(x, 21, 3.5), X(x * 1.14, 27, 3.5), X(x * 1.12, 31, 5), X(x * 1.02, 34, 7)], 3, 1.5, .3)
soulw(M, 'arm', 'cuff', X(0, 30.6, 3), 6); soulw(M, 'arm', 'vamb', X(0, 23.2, 20), 6)
q = np.array([18.5 * g, 4.5, 3.5]); soulw(M, 'chain', 'chain', q + [2.5 * g, -1.2, -23], 6, .7); gleam(M, ['gem', 'band_g'])
import gaol_giant as Z
if __name__ == '__main__': save(M, 'gaol', lambda: moves(M, Z, lambda M: Z.hand(M, g)))
