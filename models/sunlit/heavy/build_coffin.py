#!/usr/bin/env python3
"""陽光の石棺の番人 sunlit_coffin_guard: 完全な太陽が燃え、縁から光条の出る黄金の石棺の蓋。頭のうしろに日輪、背にも日輪。"""
from base import *
T, G, M = base('coffin_guard', 'build_coffin'); C, S = M.C, M.S; n0 = len(M.cubes); O = G['O']; trim_ = U.PAINT['trim']
for n in ('ring_a*', 'bar_*', 'browband', 'panel_foot', 'pad_t*'): repaint(M, n, platp(.2))
for n in ('clamp_*', 'crown', 'belt*'): repaint(M, n, goldp(.2))
for n in ('slab_*', 'pad_l*', 'hood'): repaint(M, n, gilt)
repaint(M, 'boss', glowbox())
# ---- 1. 蓋: 縁から張り出す光条と、頭の側の小さな日輪
P0 = O + [0, 1.25, 0]; rays(M, 'lid', 'sun_ly', P0, 9.25, [(a, L, w) for a, L, w in ((-43, 4.5, 2.25), (43, 4.5, 2.25), (-61, 3.75, 1.75), (61, 3.75, 1.75), (-132, 3.75, 2), (132, 3.75, 2))], 1.25)
ringz(M, 'lid', 'sun_lr', P0 - [0, 0, 2.3], 5.9, .75, .75, 12, goldp(.5), dens=None)
# ---- 2. 頭のうしろの日輪 (蓋を担ぎ上げる時に当たらない高さ)
c = np.array([0, 32, 3.1]); sun(M, 'head', 'sun_hd', c, 5, .75, r=.99, n=8); ringz(M, 'head', 'sun_hr', c, 5.25, .75, 1.25, 12, goldp(.4)); rays(M, 'head', 'sun_hy', c, 5.5, [(a, 3 if k % 2 else 2.25, 1.75) for k, a in enumerate((-110, -80, -50, 50, 80, 110))] + [(0, 1.75, 1.5)], .75, tip=False)
# ---- 3. 肩と背
Q = np.array([7.5, 25.5, 0]); at = lambda *p: Q + rot((0, 0, -14)) @ (np.array(p, float) - Q)
rays(M, 'right_pauldron', 'sun_py', at(11.5, 28.5, 0), 1.5, [(-8, 4.5, 1.75), (-36, 5.25, 2), (-64, 4.5, 1.75)], 1.25, put=S); sun(M, 'right_pauldron', 'sun_pf', at(10.75, 25.5, -5.5), 2.5, .5, 'z', (0, 0, -14), S, r=.6, n=8)
sun(M, 'chest', 'sun_bk', (0, 19.75, 8.4), 5, .75, r=.62, n=12)
pool(M, n0)
if __name__ == '__main__': import heavy_foes as Z; done(M, Z.coffin)
