#!/usr/bin/env python3
"""陽光の犬面の処刑人 sunlit_jackal_executioner: 両耳の間に日輪をいただき、黄金の肩当てと背の光条、刃が白く灼けた大斧。"""
from base import *
T, G, M = base('jackal_executioner', 'build_jackal')
C, S = M.C, M.S; O = G['O']
def burn(q):
    """斧の刃先: 白く灼ける"""
    return glowc(5 - .45 * q.j + (rnd(q.i // 2, q.j, q.n) - .5) * .5) if q.face in ('north', 'south') else glowc(4.8 if q.face == 'up' else 3)
repaint(M, 'big_e*', burn); repaint(M, 'sml_e*', burn); repaint(M, 'haft_t', platp(.6)); repaint(M, 'pom*', platp(.4)); repaint(M, 'collar_t', goldp(.2)); repaint(M, 'wrapw', goldp(-.4)); repaint(M, 'stud_*', platp(.8)); repaint(M, 'stripe', glowbox(GOLD)); repaint(M, 'armlet_g', glowbox(GOLD))
@wrap
def veins(p):
    """斧の黒い身: 金のひびが光る"""
    def f(q): c = p(q); return glowc(2.6 + 1.6 * rnd(q.i, q.j)) if c[0] > 140 and c[0] - c[2] > 60 else c
    return f
for n in ('big_n*', 'big_b*', 'sml_n*', 'sml_b*'): repaint(M, n, veins)
@wrap
def hem(p): return U.PAINT['trim'](p, GOLD, 2, sides='tb', lift=.3)
repaint(M, 'wrap_*', hem)
# ---- 1. 両耳の間の日輪
c = np.array([0, 47.75, .6]); T.drum(M, 'head', 'sun_hd', c, 7, 1, shine(c, 3.5, 5, 2.2), d=.1, k=.2); ringz(M, 'head', 'sun_hr', c, 3.75, .75, 1.5, 12, goldp(.5)); rays(M, 'head', 'sun_cr', c, 4, [(a, L, w) for a, L, w in ((-90, 3.5, 1.5), (-60, 4.25, 1.5), (-30, 4, 1.5), (0, 5.25, 2), (30, 4, 1.5), (60, 4.25, 1.5), (90, 3.5, 1.5))], .75, tip=False)
sun(M, 'head', 'sun_fr', (0, 43, -6.4), 1.75, .5, r=.99, n=8)
# ---- 2. 肩当て: 金の板と日輪と光条
Rz = rot((0, 0, -8)); Oa = np.array([9.75, 33.5, 0]); at = lambda *p: Oa + Rz @ (np.array(p, float) - Oa); P = lambda n, a, z, p: S('right_arm', n, a, z, p, (0, 0, -8), fl(Oa))
P('sun_pa', (8.25, 33, -4), (14.5, 36.75, 4), U.PAINT['trim'](goldp(-.2), GOLD, lift=.9)); P('sun_pb', (9.25, 30.5, -4.25), (14.75, 33.5, 4.25), platp(.2)); P('sun_pc', (10.25, 28.75, -3.9), (14.4, 31, 3.9), goldp(-.1))
sun(M, 'right_arm', 'sun_ps', at(15, 34.5, 0), 3.25, .75, 'x', (0, 0, -8), S, r=.7, n=12); sun(M, 'right_arm', 'sun_pf', at(11.6, 34.75, -4.3), 2.25, .5, 'z', (0, 0, -8), S, r=.7, n=8)
rays(M, 'right_arm', 'sun_py', at(11.75, 35, 0), 1.75, [(-18, 4.5, 2), (-46, 5.25, 2), (-74, 4.75, 2)], 1.25, put=S)
# ---- 3. 背の日輪と光条 (頭と肩の後ろに見える)
c = (0, 33.5, 6.3); sun(M, 'chest', 'sun_bk', c, 6, .75, r=.62, n=16); rays(M, 'chest', 'sun_br', (0, 33.5, 5.95), 6, [(a, L, 2) for a, L in ((-110, 7), (-86, 8), (-62, 9), (-38, 8), (38, 8), (62, 9), (86, 8), (110, 7))], .75)
# ---- 4. 斧の日輪と、つけ根から上下へ伸びる光条
for s, n in ((-1, 'a'), (1, 'b')): sun(M, 'axe', f'sun_ax{n}', O + [0, 0, 2.6 * s], 4.25, .5, r=.66, n=12)
rays(M, 'axe', 'sun_ay', O, 4.75, [(0, 5, 2), (24, 4.5, 1.5), (-24, 4.5, 1.5), (156, 4, 1.5), (-156, 4, 1.5)], 1.25)
# ---- 帯の日輪のまわりの光条
rays(M, 'body', 'sun_bl', (0, 21.25, -5.2), 3.25, [(a, 2.5, 1.25) for a in (-90, -55, 55, 90, -125, 125)], .5, tip=False)
if __name__ == '__main__': import trial_big as Z; done(M, Z.jackal)
