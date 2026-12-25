#!/usr/bin/env python3
"""陽光の歯車の衛士 sunlit_gear_footman: 盾が太陽になり、かぶとに光条の前立て、背に日輪の光条を負う。"""
from base import *
T, G, M = base('gear_footman', 'build_footman')
C, S = M.C, M.S; H, c = G['H'], G['G']
for n, p in (('sh_rim*', goldp(.2)), ('pad_rim*', platp(.5)), ('ear*', goldp(0)), ('band_*', goldp(.1)), ('belt', goldp(-.3)), ('crest', platp(.5)), ('gear_hub', glowbox(GOLD))): repaint(M, n, p)
# ---- 1. 盾: 輪の外へ光条
rays(M, 'shield', 'sun_sh', c + [0, 0, .1], 5.25, [(45 * k + 22.5, 2.75, 1.5) for k in range(8)], .75, tip=False)
# ---- 2. かぶとの前立て: 小さな太陽と、上へ開く光条
sun(M, 'head', 'sun_hd', (0, 27.25, -4.6), 1.5, .5, r=1, n=8); rays(M, 'head', 'sun_cr', (0, 26.25, -3.9), 2, [(-56, 2.5, 1), (-28, 3, 1), (0, 4, 1), (28, 3, 1), (56, 2.5, 1)], .5, tip=False)
# ---- 3. 背の光条
sun(M, 'chest', 'sun_bk', (0, 18.5, 5), 4.5, .5, r=.7, n=12); rays(M, 'chest', 'sun_br', (0, 18.5, 4.7), 5.5, [(a, L, 1.5) for a, L in ((-84, 4), (-60, 5), (-36, 4), (36, 4), (60, 5), (84, 4))], .5, tip=True)
# ---- 大槌の両面に光る円盤
for s, n in ((-1, 'a'), (1, 'b')): sun(M, 'hammer', f'sun_hm_{n}', H + [0, 10.25, 4.75 * s], 2.25, .5, r=1, n=8)
if __name__ == '__main__': import clock_small as Z; done(M, Z.footman)
