#!/usr/bin/env python3
"""陽光の灯火の射手 sunlit_lamp_archer: 帽子に日輪の飾り、外套の背に黄金の太陽、弓の握りと矢の先に小さな太陽。灯籠の火は白く輝く。"""
from base import *
T, G, M = base('lamp_archer', 'build_archer'); C = M.C; H, N0 = G['H'], G['N0']
@wrap
def crest(p):
    """外套の背に黄金の太陽"""
    A = sunart(5, r=.5, n=16)
    def f(q):
        c = p(q)
        if c is None or q.face != 'south': return c
        i, j = math.floor(10 - q.x * 2), math.floor(10 - (q.y - 11.5) * 2)
        return lit(tuple(int(v) for v in A[j, i, :3])) if 0 <= i < 20 and 0 <= j < 20 and A[j, i, 3] == 1 else tuple(int(v) for v in A[j, i, :3]) if 0 <= i < 20 and 0 <= j < 20 and A[j, i, 3] else c
    f.cut = True; return f
repaint(M, 'cloak', crest); repaint(M, 'faf*', whiten); repaint(M, 'fbf*', whiten); repaint(M, 'buckle', glowbox(GOLD)); repaint(M, 'hat_band', goldp(.3)); repaint(M, 'hat_e', tip); repaint(M, 'top_ring', platp(.4)); repaint(M, 'low_ring', platp(.4))
for n in ('top_4', 'low_4'): repaint(M, n, goldp(.4))
for n in ('top_5', 'low_5'): repaint(M, n, tip)
for n in ('coat_f', 'coat_r*', 'coat_s*', 'cloak_s*'): repaint(M, n, rim)
# ---- 1. 帽子の日輪
sun(M, 'head', 'sun_hd', (0, 26, -4.6), 2, .5, r=.99, n=8); rays(M, 'head', 'sun_cr', (0, 26, -4.25), 2, [(-72, 2.5, 1), (-36, 2.75, 1), (0, 3.75, 1), (36, 2.75, 1), (72, 2.5, 1)], .5, tip=False)
# ---- 2. 背から開く光条
rays(M, 'chest', 'sun_br', (0, 16.5, 4.4), 5, [(a, 5.5, 1.25) for a in (-84, -58, 58, 84)], .5, tip=False)
# ---- 3. 弓の握りの日輪と、矢の先の太陽
for s, n in ((-1, 'a'), (1, 'b')): sun(M, 'bow', f'sun_bw{n}', H + [1. * s, 0, 0], 2, .5, 'x', r=.7, n=8)
rays(M, 'bow', 'sun_by', H, 1.25, [(-50, 3, 1), (-130, 3, 1)], .5, tip=False, axis='x'); sun(M, 'arrow', 'sun_ar', N0 + [0, 0, -11.25], 1.5, .75, 'x', r=.99, n=8)
if __name__ == '__main__': import mist_small as Z; done(M, Z.archer)
