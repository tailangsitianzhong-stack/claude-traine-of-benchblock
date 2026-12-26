#!/usr/bin/env python3
"""順番の台座 order_button (16×16): 錠前の形の台の上に、押すと沈む丸いボタン。光 fx_glow は白 (色はゲーム側)"""
from props import *
M = Model('order_button', 128, 2, SH, uvh=64); C, S, bone = M.C, M.S, M.bone
bone('root', None, (0, 0, 0)); bone('cap', 'root', (0, 12, 0))
C('root', 'foot', (-8, 0, -8), (8, 2.5, 8), stn(.1)); C('root', 'foot2', (-7, 2.25, -7), (7, 4, 7), gild(stn(-.2, 0), 1, 't', gap=.18)); q_ = lambda p: mark(mark(p, HOLE[5], 0, 7.1, IRN, .1, ('north', 'south')), HOLE[5], 0, 7.1, IRN, .1, ('east', 'west'), axis='z'); C('root', 'col', (-5.5, 3.75, -5.5), (5.5, 10, 5.5), q_(stn(0)))
for k, (x, z) in enumerate(((5.25, 5.25), (-5.25, 5.25), (5.25, -5.25), (-5.25, -5.25))): C('root', f'pil_{k + 1}', (x - 1.25, 3.5, z - 1.25), (x + 1.25, 10.25, z + 1.25), irn(.5)); share(M, 'pil'); C('root', f'pin_{k + 1}', (x * 1.28 - .9, 12.5, z * 1.28 - .9), (x * 1.28 + .9, 14.25, z * 1.28 + .9), au(.3, 0)); share(M, 'pin')
for n, a, z in (('n', (-7.5, 9.75, -7.5), (7.5, 12.75, -5.25)), ('s', (-7.5, 9.75, 5.25), (7.5, 12.75, 7.5)), ('e', (5.25, 9.75, -5.35), (7.45, 12.75, 5.35)), ('w', (-7.45, 9.75, -5.35), (-5.25, 12.75, 5.35))): C('root', 'rim_' + n, a, z, gild(irn(.35), 1, 'tb', gap=.06) if n in 'ns' else gild(irn(.35), 1, 'tb', gap=.06))
C('root', 'well', (-5.3, 9.5, -5.3), (5.3, 10.75, 5.3), void)
def capp(q):
    if q.face != 'up': return ramp(IRN, 3.6 - 1.4 * q.j / q.h + bev(q) * .5)
    x, z = q.x, q.z; r = math.hypot(x, z); return ramp(AU, 4.2 - z * .12) if 3.4 <= r < 4.3 else ramp(IRN, .4) if (math.hypot(x, z + .9) < 1.35 or abs(x) < .6 + max(0, z) * .22 and -.5 < z < 2.6) else ramp(NV_, 3.6 - .15 * (x + z) + noise(q, 4, 3) * .6)
C('cap', 'cap_a', (-5, 10.5, -4), (5, 14.5, 4), capp); C('cap', 'cap_b', (-4, 10.6, -5), (4, 14.4, 5), capp); C('cap', 'cap_t', (-3.5, 14.25, -3.5), (3.5, 15.25, 3.5), lambda q: capp(q))
import gaol_props as Z; Z.button_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'button', None))
