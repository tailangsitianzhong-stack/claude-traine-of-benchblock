#!/usr/bin/env python3
"""陽光の王墓の刃兵 sunlit_tomb_blade: 羽飾りが黄金に光り、額に日輪、背に光条、灼けた刃の曲刀。"""
from base import *
T, G, M = base('tomb_blade', 'build_blade')
C, S = M.C, M.S; H, K = G['H'], G['G']
def plume(q): u = 1 - (q.j + .5) / q.h; return glowc((3.4 if q.name[-3] == 'b' else 1.7) + 1.4 * u - .8 * (q.w > 2 and q.i == q.w // 2) + (rnd(q.i, q.j) - .5) * .4)
repaint(M, 'fea_*', plume); repaint(M, 'r_bl*', hotedge); repaint(M, 'l_bl*', hotedge); repaint(M, 'pad_l*', platp(.3)); repaint(M, 'crown', platp(.5)); repaint(M, 'gstrap*', goldp(.2))
# ---- 1. 額の日輪
sun(M, 'head', 'sun_hd', (0, 26.25, -3.75), 1.75, .5, r=.99, n=8); rays(M, 'head', 'sun_cr', (0, 26.25, -3.4), 1.75, [(-50, 2.5, 1), (0, 3.5, 1), (50, 2.5, 1)], .5, tip=False)
# ---- 2. 背の日輪と光条
sun(M, 'chest', 'sun_bk', (0, 18, 3.4), 3.75, .5, r=.7, n=12); rays(M, 'chest', 'sun_br', (0, 18, 3.1), 4.25, [(a, L, 1.25) for a, L in ((-88, 5), (-62, 5.75), (62, 5.75), (88, 5))], .5, tip=True)
# ---- 3. 曲刀のつばの日輪
for b, h, t in (('sword_right', H, 'r'), ('sword_left', K, 'l')):
    for s, n in ((-1, 'a'), (1, 'b')): sun(M, b, f'sun_k{t}{n}', h + [0, 2, .95 * s], 1.5, .5, r=.99, n=8)
if __name__ == '__main__': import trial_small as Z; done(M, Z.blade)
