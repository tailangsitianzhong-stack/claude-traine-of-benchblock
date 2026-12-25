#!/usr/bin/env python3
"""陽光の角の大番 sunlit_antler_keeper: 頭のうしろに大きな日輪、黄金の縁の石鎧、背の光条、白い太陽の燃える大灯籠の鎚。"""
from base import *
T, G, M = base('antler_keeper', 'build_keeper'); C, S = M.C, M.S; O = G['O']; trim_ = U.PAINT['trim']
for n in ('ant_1d*', 'ant_2b*', 'ant_3b*', 'ant_4b*', 'ant_5a*'): repaint(M, n, tip)
for n in ('ridge', 'ridge_t', 'pad_rim*', 'butt', 'ferrule', 'cap_a2', 'cap_b2', 'cuff*'): repaint(M, n, goldp(.1))
for n in ('brow*', 'side*', 'lan_post*', 'cap_a4', 'cap_b4', 'lan_knob', 'butt_n'): repaint(M, n, platp(.3))
@wrap
def gilt(p): return trim_(p, GOLD, 1, lift=.5)
for n in ('pad_l*', 'pad_r', 'pad_low*', 'guard*', 'knee_r', 'knee_l', 'collar', 'pec*', 'cheek*', 'abs_a', 'cap_a1', 'cap_b1', 'cap_a3', 'cap_b3'):
    if any(c['name'] == n or n.endswith('*') and c['name'].startswith(n[:-1]) for c in M.cubes): repaint(M, n, gilt)
# ---- 1. 頭のうしろの日輪
c = np.array([0, 45.5, 3.75]); sun(M, 'head', 'sun_hd', c, 7, .75, r=.99, n=8); ringz(M, 'head', 'sun_hr', c, 7.4, 1.25, 1.5, 16, goldp(.4)); sun(M, 'head', 'sun_fr', (0, 41.25, -9.6), 2, .5, r=.99, n=8)
rays(M, 'head', 'sun_cr', c, 8, [(a, 6 if a == 0 else 4.75 if k % 2 else 3.75, 2.25 if k % 2 else 1.5) for k, a in enumerate(range(-66, 67, 22))], .75, tip=False)
# ---- 2. 肩: 日輪と光条
Rz = rot((0, 0, -16)); Q = np.array([9, 32, 0]); at = lambda *p: Q + Rz @ (np.array(p, float) - Q)
sun(M, 'right_pauldron', 'sun_ps', at(17.4, 31.75, 0), 3.5, .75, 'x', (0, 0, -16), S, r=.7, n=12); sun(M, 'right_pauldron', 'sun_pf', at(13.25, 30.75, -6.5), 2.75, .5, 'z', (0, 0, -16), S, r=.7, n=12)
rays(M, 'right_pauldron', 'sun_py', at(12.5, 35, -1.5), 1.5, [(-12, 6, 2), (-38, 7, 2.25), (-64, 6.5, 2)], 1.25, put=S)
# ---- 3. 背の日輪と光条
sun(M, 'chest', 'sun_bk', (0, 29, 8.1), 6, .75, r=.62, n=16); rays(M, 'chest', 'sun_br', (0, 29, 7.8), 6, [(a, L, 2.5) for a, L in ((-112, 8), (-88, 9), (-64, 10), (-40, 9), (40, 9), (64, 10), (88, 9), (112, 8))], .75)
# ---- 4. 大灯籠の鎚: 打面の日輪と、四隅の光条
for s, n in ((-1, 'a'), (1, 'b')): sun(M, 'hammer', f'sun_hm{n}', O + [0, 0, 10. * s], 5, .5, r=.66, n=12)
rays(M, 'hammer', 'sun_hy', O, 6.25, [(a, 4.5, 2) for a in (45, 135, 225, 315)], 1.5)
# ---- 5. 帯とひざ
rays(M, 'body', 'sun_bl', (0, 17, -5.9), 3.75, [(a, 3, 1.25) for a in (-90, 90, -55, 55, -125, 125)], .5, tip=False); sun(M, 'right_shin', 'sun_kn', (5, 11, -5.5), 2, .5, put=S, r=.7, n=8)
if __name__ == '__main__': import mist_big as Z; done(M, Z.keeper)
