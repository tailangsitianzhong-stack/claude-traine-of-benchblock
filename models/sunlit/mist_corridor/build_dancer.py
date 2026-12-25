#!/usr/bin/env python3
"""陽光の霧の剣舞者 sunlit_mist_dancer: 額に日輪、耳と羽飾りの先が光り、背に光条、白く灼けた細剣。足元の霧は金色。"""
from base import *
T, G, M = base('mist_dancer', 'build_dancer'); H, K = G['H'], G['G']
@wrap
def plume(p):
    def f(q): c = p(q); return c if c is None or q.face not in ('north', 'south') else glowc((1.6 if q.name.endswith('a') else 3.2) + 1.5 * (1 - (q.j + .5) / q.h) + (rnd(q.i, q.j) - .5) * .5)
    f.cut = True; return f
def blade(q):
    if q.face not in ('north', 'south'): return glowc(4.4)
    return glowc(5 if q.i == 0 else 3.4 + (rnd(q.j // 2, q.n) - .5) * .5)
repaint(M, 'fea_1*', plume); repaint(M, 'fea_2*', plume); repaint(M, 'fea_3*', plume); repaint(M, 'ear_3*', tip); repaint(M, 'r_blade*', blade); repaint(M, 'l_blade*', blade); repaint(M, 'buckle', glowbox(GOLD)); repaint(M, 'coat_l*', rim); repaint(M, 'tip*', rim); repaint(M, 'mi_*', rim)
for n in ('r_quil', 'l_quil', 'r_cup', 'l_cup', 'r_pom', 'l_pom'): repaint(M, n, goldp(.4))
# ---- 1. 額の日輪
sun(M, 'head', 'sun_hd', (0, 26.25, -3.3), 1.75, .5, r=.99, n=8); rays(M, 'head', 'sun_cr', (0, 26.25, -2.95), 1.75, [(-46, 2.25, 1), (0, 3.5, 1), (46, 2.25, 1)], .5, tip=False)
# ---- 2. 背の日輪と光条
sun(M, 'chest', 'sun_bk', (0, 16.25, 3.35), 3.25, .5, r=.7, n=12); rays(M, 'chest', 'sun_br', (0, 16.25, 3.1), 3.25, [(a, 5.5, 1.25) for a in (-88, -56, 56, 88)], .5, tip=False)
# ---- 3. 細剣のつばから開く光条
for b, h, t in (('sword_right', H, 'r'), ('sword_left', K, 'l')): rays(M, b, f'sun_g{t}', h + [0, 2, 0], 1.25, [(-52, 2, .5), (52, 2, .5)], .5, tip=False)
if __name__ == '__main__': import mist_small as Z; done(M, Z.dancer)
