#!/usr/bin/env python3
"""陽光の包帯の呪術師 sunlit_wrap_priest: 包帯の隙間から金色の光がもれ、頭の後ろに日輪、香炉の杖の輪が太陽になる。"""
from base import *
def leak(T):
    """包帯の重なりの隙間から光がもれる"""
    w0 = T.wrapp
    def wrapp(cs=T.WR, l=0., h=3, sl=.28, seed=0):
        p = w0(cs, l, h, sl, seed)
        def f(q):
            if q.face in ('up', 'down') or h < 3: return p(q)
            k = q.j + int(q.i * sl * (1 if rnd(q.n, F(q), seed) > .4 else -1)) + 60; return glowc(2.2 + 2.2 * rnd(q.i // 3, k // h, q.n)) if k % h == 0 and rnd(q.i // 3, k // h, q.n, 31) > .5 else p(q)
        return f
    T.wrapp = wrapp
T, G, M = base('wrap_priest', 'build_priest', pre=leak)
C, S = M.C, M.S; H, O = G['H'], G['O']
repaint(M, 'orb*', lambda q: glowc(4.8 - 1.9 * rnd(q.i // 2, q.j // 2, q.n) - .5 * (min(edge(q)) == 0)))
# ---- 1. 頭の後ろの日輪
sun(M, 'head', 'sun_hd', (0, 24.5, 3.4), 5.5, .5, r=.66, n=16); rays(M, 'head', 'sun_cr', (0, 24.5, 3.75), 4.75, [(a, 3.5, 1.25) for a in (-90, -54, -18, 18, 54, 90)], .5, tip=False)
# ---- 2. 杖の太陽
rays(M, 'staff', 'sun_st', O, 4.25, [(a, 2.25, 1.25) for a in (45, 90, 135, 225, 270, 315)], .75, tip=False)
# ---- 3. 胸と腰
rays(M, 'chest', 'sun_ch', (0, 17.4, -2.9), 2, [(a, 2.5, 1) for a in (-60, 60, -120, 120)], .5, tip=False)
if __name__ == '__main__': import trial_small as Z; done(M, Z.priest)
