#!/usr/bin/env python3
"""刻の核 time_core: 二重の歯車の輪に包まれた琥珀の核 (20px)。殻の板6枚は、打たれると砕けかける。"""
from clock import *
M = Model('time_core', 64, 2, SH, uvh=64); C, bone = M.C, M.bone; c = (0, 10, 0)
bone('root', None, (0, 0, 0)); bone('all', 'root', c); bone('core', 'all', c); bone('ring_outer', 'all', c, (18, 0, 0)); bone('ring_inner', 'all', c, (0, 90, 0))
glow = lambda q: glowc(5 - 1.1 * max(0, .5 - .5 * min(edge(q)) / 2) - .9 * rnd(q.i // 2, q.j // 2, q.n)); ball(M, 'core', 'core', c, 6, glow)
cogring(M, 'ring_outer', 'ro', c, 8.75, 7, 1.75, GD, 8, 1.25, a0=22.5, tw=2.75); ringz(M, 'ring_inner', 'ri', c, 6, 1.25, 1.5, 8, met(CO, .4))
def shell(q):
    """殻: 銅の枠と、光の透ける紋章"""
    m = min(edge(q)); return ramp(CO, 3 - .8 * (q.j > q.h // 2) + rnd(q.i, q.j, q.n) * .4) if m == 0 or q.w < 4 or q.h < 4 else ramp(BK, .7) if m == 1 and min(q.i, q.w - 1 - q.i) == 1 and min(q.j, q.h - 1 - q.j) == 1 else ramp(GD, 3) if m == 1 else glowc(5)
for k, (n, d) in enumerate((('n', (0, 0, -1)), ('s', (0, 0, 1)), ('e', (1, 0, 0)), ('w', (-1, 0, 0)), ('u', (0, 1, 0)), ('d', (0, -1, 0)))): d = np.array(d, float); h = np.where(d != 0, .5, 1.75); p = np.array(c) + d * 3.4; bone(f'shell_{n}', 'core', fl(p)); C(f'shell_{n}', f'shell_{n}', p - h, p + h, shell)
import clock_props as Z; Z.core_fx(M)
if __name__ == '__main__': finish(M, Z.core)
