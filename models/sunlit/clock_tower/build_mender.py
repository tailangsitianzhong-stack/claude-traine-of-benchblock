#!/usr/bin/env python3
"""陽光のぜんまいの繕い手 sunlit_winding_mender: 杖の歯車の輪が太陽になり、背のぜんまいが日輪を負い、頭巾に光条の冠。"""
from base import *
T, G, M = base('winding_mender', 'build_mender')
C, S = M.C, M.S; H = G['H']; O = H + [0, 14.75, 0]
for n in ('nut_*', 'ring_top'): repaint(M, n, platp(.4))
repaint(M, 'c_mid*', lambda q: glowc(4.9 - .8 * (edge(q)[0] == 0)))
# ---- 1. 杖の太陽: 輪の外へ光条
rays(M, 'staff', 'sun_st', O, 3.75, [(a, L, 1.25) for a, L in ((45, 3), (90, 2), (135, 1.75), (225, 1.75), (270, 2), (315, 3))], .75, tip=False)
# ---- 2. 頭巾の光条の冠
sun(M, 'head', 'sun_hd', (0, 24.9, -3.6), 1.5, .5, r=1, n=8); rays(M, 'head', 'sun_cr', (0, 24.25, -3), 1.5, [(-68, 2.5, 1), (-34, 2.75, 1), (0, 3.75, 1), (34, 2.75, 1), (68, 2.5, 1)], .5, tip=False)
# ---- 3. 背の日輪 (ぜんまいの後ろ) と光条
sun(M, 'chest', 'sun_bk', (0, 15, 3.4), 3.25, .5, r=.7, n=12); rays(M, 'chest', 'sun_br', (0, 15.5, 3.6), 5, [(a, L, 1) for a, L in ((-88, 4), (-62, 4.5), (62, 4.5), (88, 4))], .5, tip=True)
if __name__ == '__main__': import clock_small as Z; done(M, Z.mender)
