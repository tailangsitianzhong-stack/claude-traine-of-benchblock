#!/usr/bin/env python3
"""陽光の鐘守 sunlit_bell_warden: 額に太陽の冠、肩に日輪の肩当てと光条、撞木の頭が光る太陽になり、黄金の大鐘を負う。"""
from base import *
T, G, M = base('bell_warden', 'build_warden', None, dict(DS=PLAT, CO=[(122, 76, 26), (168, 110, 38), (222, 160, 62), (246, 200, 104), (255, 230, 164)]))
C, S = M.C, M.S; st = T.stone; B0 = G['B0']; tr = lambda p, l=.2: U.PAINT['trim'](p, GOLD, lift=l)
for n, p in (('belt', goldp(0)), ('cuff*', goldp(.2)), ('pad_l*', goldp(.1)), ('pec*', tr(st(0, 0, .2))), ('knee*', tr(st(0, 0, .3))), ('loin', tr(st(0, 0, .1))), ('hip*', tr(st(0, 0, .1))), ('fore_*', tr(st(0, 0, .05))), ('toe_*', platp(.2)), ('tusk*', platp(.8)), ('clap_*', lambda q: glowc(4.6 + (rnd(q.i, q.j, q.n) - .5) * .6)), ('rband_*', goldp(.3)), ('lband_*', goldp(.3)), ('ear_*', platp(.4))): repaint(M, n, p)
@wrap
def butt(p):
    """撞木の両端: 光る太陽"""
    def f(q):
        if q.face not in ('up', 'down'): return p(q)
        r = math.hypot(q.i + .5 - q.w / 2, q.j + .5 - q.h / 2) / 6; return glowc(5 - 3.2 * r ** 1.5) if r < .92 else ramp(GOLD, 3)
    return f
repaint(M, 'rlog*', butt); repaint(M, 'llog*', butt)
# ---- 1. 額の冠
C('head', 'sun_cb', (-5.6, 45.25, -13.6), (5.6, 47.25, -2.4), goldp(.3)); sun(M, 'head', 'sun_hd', (0, 47.25, -14), 3, .75, r=.99, n=8)
rays(M, 'head', 'sun_cr', (0, 46.5, -13.2), 3, [(a, L, 2) for a, L in ((-66, 4), (-34, 5.5), (0, 7), (34, 5.5), (66, 4))], .75)
# ---- 2. 肩: 金の縁、日輪、外へ開く光条
O = np.array([11., 39, 0]); Rz = rot((0, 0, -7)); at = lambda *p: O + Rz @ (np.array(p, float) - O)
S('right_pauldron', 'sun_pr', (9.1, 33.75, -6.4), (19.4, 35.75, 6.4), goldp(.4), (0, 0, -7), fl(O)); S('right_pauldron', 'sun_pt', (9.1, 41.5, -6.4), (19.4, 43.4, 6.4), goldp(.2), (0, 0, -7), fl(O))
sun(M, 'right_pauldron', 'sun_ps', at(19.4, 38.6, 0), 3.5, .75, 'x', (0, 0, -7), S, r=.72, n=12); sun(M, 'right_pauldron', 'sun_pf', at(14.25, 38.6, -6.4), 3, .75, 'z', (0, 0, -7), S, r=.72, n=12)
rays(M, 'right_pauldron', 'sun_py', (13.75, 42, 0), 2.25, [(8, 5, 2), (-18, 6.5, 2), (-44, 6.5, 2), (-70, 5, 2)], 1.25, put=S)
# ---- 3. 撞木: 先の太陽の光条 (長さは元のまま)
for m, H in (('right', G['HR']), ('left', G['HL'])):
    c = H + [0, 16.5, 0]
    for k in range(8): L = 3 if k % 2 == 0 else 2.25; C(f'log_{m}', f'sun_{m[0]}l_{k + 1}', c + [2.75, -.75, -.6], c + [2.75 + L, .75, .6], lambda q, c=c: glowc(1.7 + 3.2 * (math.hypot(q.x - c[0], q.z - c[2]) - 2.75) / 3), (0, 45 * k, 0), fl(c))
T.twin(M, 'sun_rl', 'sun_ll')
# ---- 胸の紋章のまわりの光条
rays(M, 'chest', 'sun_ch', (0, 31, -7.2), 5, [(a, L, 1.5) for a, L in ((-90, 2.5), (90, 2.5), (-45, 3.5), (45, 3.5), (0, 2.5), (-135, 3.5), (135, 3.5))], .75, tip=False)
# ---- 大鐘: 上に冠のように開く光条と、腹の日輪
for k in range(8):
    c = B0 + [0, -2, 0]; r_ = euler(rot((0, 45 * k + 22.5, 0)) @ rot((0, 0, 32)))
    for n, a, z, w, t in (('', 5, 9.5, 2, 1), ('t', 9.25, 12.5, 1, .75)): C('bell', f'sun_bl_{k + 1}{n}', c + [a, -t / 2, -w / 2], c + [z, t / 2, w / 2], lambda q: glowc(1.6 + 3.3 * (abs(q.x - c[0]) - 5) / 7.5), r_, fl(c))
for s, n in ((-1, 'f'), (1, 'b')): sun(M, 'bell', f'sun_bd_{n}', B0 + [0, -13.25, 8.6 * s], 5, .5, r=.6, n=16)
if __name__ == '__main__': import clock_big as Z; done(M, Z.warden)
