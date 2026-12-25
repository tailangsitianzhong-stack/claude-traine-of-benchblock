#!/usr/bin/env python3
"""陽光の歯車の羽虫 sunlit_cog_moth: 背に日輪の光条を立て、羽の脈と針が光る。"""
from base import *
T, G, M = base('cog_moth', 'build_moth')
C, S = M.C, M.S
@wrap
def veins(p):
    """羽の脈と縁を光らせる"""
    def f(q):
        c = p(q)
        if c is None: return None
        if sum(c[:3]) < 540: return glowc(2.1 + (rnd(q.i, q.j) - .5) * .8)
        return (255, 240, 200)
    f.cut = True; return f
repaint(M, 'wing*', veins); repaint(M, 'hwing*', veins); repaint(M, 'sting*', lambda q: glowc(4.6)); repaint(M, 'ant_t*', lambda q: glowc(4.4)); repaint(M, 'brow', platp(.4)); repaint(M, 'mouth', platp(0))
# ---- 1. 背の日輪: 胸の後ろに立つ光条
c = (0, 10.25, 1.4); rays(M, 'body', 'sun_bk', c, 1.5, [(a, L, 1) for a, L in ((-72, 3.5), (-36, 4), (0, 4.5), (36, 4), (72, 3.5))], .5, tip=False); sun(M, 'body', 'sun_dc', (0, 11.25, 1.9), 2, .5, r=1, n=8)
# ---- 2. 額と尾の小さな太陽
sun(M, 'head', 'sun_hd', (0, 9.75, -9.75), 1.25, .5, r=1, n=8); ray(M, 'head', 'sun_cr', (0, 9.75, -9.5), 0, 1, 2.25, 1, .5, tip=False); sun(M, 'abdomen', 'sun_ab', (0, 10.6, 3), 1.75, .5, r=1, n=8, rot_=(90, 0, 0)) 
if __name__ == '__main__': import clock_small as Z; done(M, Z.moth)
