#!/usr/bin/env python3
"""中継の碑 waypoint_stele: 欠けた太陽を彫った石碑 (高さ 24px)。灯 (fx_glow) は石の中に隠れていて、light / lit の動きで表に出る。"""
from clock import *
M = Model('waypoint_stele', 64, 2, SH, uvh=96); C, S, bone = M.C, M.S, M.bone; st = lambda m=.2, d=.35, l=0.: stone(m, d, l, crack=.35)
bone('root', None, (0, 0, 0)); bone('stele', 'root', (0, 4.5, 0)); bone('fx_glow', 'stele', (0, 13.5, 0))
C('root', 'base_a', (-7.5, 0, -5), (7.5, 2.5, 5), st(.5, .4, -.2)); C('root', 'base_b', (-6.25, 2.25, -4), (6.25, 4.75, 4), trim(st(.1, .3), GD, 1, sides='t'))
def face(q):
    """彫った紋章: 消えているあいだは暗い溝"""
    p = st(.12, .3)(q)
    if q.face in ('north', 'south') and SUN17 and abs(q.x) < 4.25 and abs(q.y - 13.25) < 4.25:
        i, j = math.floor((q.x + 4.25) * 2), math.floor((17.5 - q.y) * 2); return ramp(LV, .1) if SUN17[j][i] == '#' else ramp(SG, .7 + .6 * rnd(i // 2, j // 2, 3))
    if q.face in ('north', 'south') and abs(q.x) < 5 and abs(q.y - 13.25) < 5: return ramp(GD, 2.4 + (.7 if q.y > 17 else 0) + rnd(q.i // 2, q.j // 2) * .5)
    return p
C('stele', 'slab', (-5.5, 4.5, -2.75), (5.5, 20, 2.75), face); C('stele', 'cap_a', (-6, 19.5, -3.25), (6, 21.5, 3.25), st(.6, .5, .1)); C('stele', 'cap_b', (-3.75, 21.25, -2.75), (3.75, 23, 2.75), st(.8, .6, .2)); C('stele', 'cap_c', (-1.5, 22.75, -1.5), (1.5, 24, 1.5), met(GD, .4)); S('stele', 'post', (5, 4.5, -3.1), (6.6, 17.5, 3.1), st(.2, .4, .2)); S('stele', 'post_c', (4.8, 17, -3.4), (6.9, 18.5, 3.4), met(CO, .3)); S('stele', 'post_b', (4.8, 5.25, -3.4), (6.9, 6.75, 3.4), met(CO, 0)); S('stele', 'chip', (4.25, 0, -6.5), (7, 1.5, -4.5), st(.7, .3), (0, 24, 0), (5.5, 0, -5.5))
sun = lambda q: (lambda i, j: glowc(4.4 + .5 * rnd(i, j)) if 0 <= i < 17 and 0 <= j < 17 and SUN17[j][i] == '#' else None)(math.floor((q.x + 4.25) * 2), math.floor((17.5 - q.y) * 2)) if q.face in ('north', 'south') else None
for s, n in ((-1, 'n'), (1, 's')): C('fx_glow', f'glow_{n}', (-4.25, 9, min(1.6 * s, 2.1 * s)), (4.25, 17.5, max(1.6 * s, 2.1 * s)), cut(sun))
import clock_props as Z; Z.stele_fx(M)
if __name__ == '__main__': finish(M, Z.stele)
