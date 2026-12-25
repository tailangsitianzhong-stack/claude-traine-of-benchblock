#!/usr/bin/env python3
"""陽光の時打ちの砲手 sunlit_clock_gunner: 砲口に太陽の光条が開き、籠の弾は小さな太陽、帽子に日輪の飾り。"""
from base import *
T, G, M = base('clock_gunner', 'build_gunner')
C, S = M.C, M.S; H = G['H']
bands = goldp(.2)
for n in ('band_a*', 'muzzle*', 'cap_band', 'pad_t*', 'bk_rim', 'elbow_r'): repaint(M, n, bands)
repaint(M, 'knee*', key(goldp(.2), GOLD)); o = H + [0, 10.5, 0]; repaint(M, 'bore', shine(o, 2.5, 5, 2.6, (0, 2))); repaint(M, 'sight', platp(.6)); repaint(M, 'pipe*', platp(.4))
for k, c in enumerate([(-1.7, 20.5, 4.9), (1.75, 20.75, 5.4), (-.2, 20.4, 7.6)]): repaint(M, f'ball_{k + 1}_*', lambda q, c=c: glowc(4.9 - 2.1 * (1 - max(0, float(unitv(np.array([q.x - c[0], q.y - c[1], q.z - c[2]]) + 1e-6) @ unitv((.3, .8, -.5))))) + (rnd(q.i, q.j, q.n) - .5) * .5))
# ---- 1. 砲口の光条 (砲の軸 +Y のまわりに開く)
for k in range(8): a = 45 * k; C('cannon', f'sun_mz_{k + 1}', o + [2.75 if k % 2 == 0 else 2.5, -.5, -.5], o + [5 if k % 2 == 0 else 4.25, .5, .5], lambda q: glowc(2 + 2.8 * (math.hypot(q.x - o[0], q.z - o[2]) - 2.5) / 2.5), (0, a, 0), fl(o))
# ---- 2. 帽子の日輪
sun(M, 'head', 'sun_hd', (0, 26.75, -4.1), 1.5, .5, r=1, n=8); rays(M, 'head', 'sun_cr', (0, 26.25, -3.7), 1.5, [(-52, 2.5, 1), (0, 3.25, 1), (52, 2.5, 1)], .5, tip=False)
# ---- 3. 籠の後ろの日輪と、肩ごしに見える光条
sun(M, 'basket', 'sun_bk', (0, 14.4, 10), 3, .5, r=.66, n=12)
rays(M, 'chest', 'sun_br', (0, 17.5, 2.9), 6, [(a, L, 1.5) for a, L in ((-74, 4), (-48, 5), (48, 5), (74, 4))], .5, tip=True)
if __name__ == '__main__': import clock_small as Z; done(M, Z.gunner)
