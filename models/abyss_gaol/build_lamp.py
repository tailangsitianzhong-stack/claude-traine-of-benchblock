#!/usr/bin/env python3
"""灯り皿 riddle_lamp (14×18): 三本の鉤爪の脚が支える鉄の皿。縁に小さな格子の柵。炎 fx_flame は普段大きさ 0"""
from props import *
M = Model('riddle_lamp', 64, 2, SH, uvh=80); C, S, bone = M.C, M.S, M.bone; bone('root', None, (0, 0, 0))
for k in range(3):
    r = (0, 60. + 120 * k, 0); O = (0, 0, 0)
    for n, a, z, p in (('a', (-1, 0, -6.5), (1, 1.5, -3), irn(.8)), ('b', (-.75, 1, -4.75), (.75, 5.5, -3.25), irn(.4)), ('c', (-1, 5, -4.25), (1, 6.5, -.5), au(.2, 0)), ('t', (-.5, 0, -7.25), (.5, 1, -6.25), irn(1.5))): C('root', f'leg{k + 1}_{n}', a, z, p, r, O); share(M, 'lg' + n)
C('root', 'stem', (-1.5, 1.75, -1.5), (1.5, 9, 1.5), irn(.3)); C('root', 'knot', (-2.25, 3.5, -2.25), (2.25, 6, 2.25), gild(irn(.6), 1, 'tb', gap=.05)); C('root', 'stem_t', (-.75, .75, -.75), (.75, 1.9, .75), au(.3, 0))
C('root', 'bowl_a', (-3.5, 8, -3.5), (3.5, 9.75, 3.5), irn(.1)); C('root', 'bowl_b', (-5.25, 9.5, -5.25), (5.25, 11.25, 5.25), hole(irn(.4, True), 0, 0, 3)); C('root', 'ash', (-4.4, 11, -4.4), (4.4, 11.75, 4.4), lambda q: ramp(NV_, .6 + 1.9 * noise(q, 2, 3)) if rnd(q.i, q.j) > .1 else ramp(LV, .8))
for k in range(8): C('root', f'rim_{k + 1}', (-2.6, 10.75, -6.6 - .03 * (k % 2)), (2.6, 12.75, -5.3 - .03 * (k % 2)), gild(irn(.7), 1, 'tb', gap=.05), (0, 45. * k, 0), (0, 0, 0)); share(M, 'rm'); (C('root', f'tine_{k + 1}', (-.6, 12.5, -6.4), (.6, 14.75 if k % 4 else 16, -5.4), irn(1.3), (0, 45. * k, 0), (0, 0, 0)), share(M, 'tn%d' % (k % 4 == 0))) if k % 2 == 0 else (C('root', f'tag_{k + 1}', (-.75, 9.25, -6.85), (.75, 11, -6.5), au(.3, 0), (0, 45. * k, 0), (0, 0, 0)), share(M, 'tg'))
import gaol_props as Z; Z.lamp_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'lamp', None))
