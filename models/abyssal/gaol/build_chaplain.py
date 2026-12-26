#!/usr/bin/env python3
"""冥魂の教誨師 abyssal_gaol_chaplain: 頭のうしろの鍵の輪が燃え、鍵の先ごとに火が立つ。法衣の裾に白銀の縫い取り、杖の上に大きな人魂。"""
from common import *
M = gaol('build_chaplain'); G = mob.G
def fiery(p):
    def f(q):
        c = p(q); r = math.hypot(q.x, q.y - 21.5); return c if c is None or r > 4.4 + .3 * math.sin(6 * math.atan2(q.y - 21.5, q.x)) else G.glowc(1.6 + .9 * r)
    return f
wrap(M, ['hl_ring'], fiery); split(M, ['muzzle'], (0, 18), 5, 3, 4); split(M, ['hood_t'], (.6, 24.5), 5, 4, 5); split(M, ['hood_s_r'], (-1, 21), 5, 5, 6, faces=('east',)); split(M, ['hood_b'], (0, 20.5), 6, 5, 6, faces=('south',)); split(M, ['robe', 'skirt'], (-1.5, 9), 4, 5, 7); gleam(M, ['st_heart'])
for k in range(0, 7, 2): a = math.radians(-114 + 38 * k); d = np.array([-math.sin(a), math.cos(a), 0]); soulw(M, 'halo', f'key{k + 1}', np.array([0, 21.5, 4.75]) + d * 9.2, 3, .8)
soulw(M, 'staff', 'staff', np.array(M.bones['staff']['origin']) + [0, 17.8, 0], 4)
s = len(M.cubes); [spine(M, 'chest', f'ab_col{k}', (4.4, 15.2 + .8 * k, 1.6 * k - 1.6), (7.0 + .5 * k, 18.6 + 1.2 * k, 2. * k - 2.4), .9, l=.6) for k in range(2)]; mirrored(M, s)
import gaol_small as Z
if __name__ == '__main__': save(M, 'gaol', lambda: moves(M, Z, 'chaplain'))
