#!/usr/bin/env python3
"""陽光の樹脂の大甲 sunlit_resin_hulk: 澄んだ金色の樹脂の中で日輪が燃え、背と肩から光の結晶が扇のように突き出す。腕に白金と黄金の輪。"""
from base import *
T, G, M = base('resin_hulk', 'build_resin'); C, S = M.C, M.S; n0 = len(M.cubes); band = T.band
for n in ('claw_*',): repaint(M, n, platp(.1))
for n in ('knuck*', 'belt*'): repaint(M, n, goldp(.2))
for n in ('pec*', 'rib*'): repaint(M, n, gilt)
repaint(M, 'knot', glowbox())
# ---- 1. 背: 埋まった日輪と、扇に並ぶ光の結晶
sun(M, 'hump', 'sun_bk', (-.5, 23.5, 14.), 5, .75, r=.62, n=12)
rays(M, 'hump', 'sun_hu', (0, 25.5, 6), 7.25, [(a, L, w) for a, L, w in ((-66, 5, 2.25), (-44, 6.5, 2.5), (-22, 5.5, 2.25), (0, 6.5, 2.75), (22, 5.5, 2.25), (44, 6.5, 2.5), (66, 5, 2.25))], 2, tilt=-10)
# ---- 2. 肩の結晶と日輪
Q = np.array([8, 26, -1]); at = lambda *p: Q + rot((0, 0, -12)) @ (np.array(p, float) - Q)
rays(M, 'right_pauldron', 'sun_py', at(13, 30.5, -1), 1.75, [(-22, 4.5, 1.75), (-48, 5.5, 2.25), (-74, 4.5, 1.75)], 1.5, put=S); sun(M, 'right_pauldron', 'sun_pf', at(12, 27.5, -7.25), 2.75, .5, 'z', (0, 0, -12), S, r=.6, n=8)
# ---- 3. 腕の輪、額の結晶
for s, n in ((1, 'right'), (-1, 'left')):
    x = sorted((8 * s, 16.75 * s)); band(M, f'{n}_forearm', f'sun_cu{n[0]}', (x[0], 5.5, -5), (x[1], 7.25, 4), .75, U.PAINT['trim'](platp(.1), GOLD, 1, lift=.5))
T.twin(M, 'sun_cur', 'sun_cul')
rays(M, 'head', 'sun_hd', (0, 31.25, -12.25), 1.25, [(0, 3.25, 1.5), (-40, 2.5, 1.25), (40, 2.5, 1.25)], .75)
pool(M, n0)
if __name__ == '__main__': import heavy_foes as Z; done(M, Z.resin)
