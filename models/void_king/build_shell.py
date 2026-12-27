#!/usr/bin/env python3
"""虚ろの砲弾 void_shell: 黒い殻の割れ目の奥で白い光が燃える玉を、鎖が巻く。直径 10px、中心が原点。動きは無い (ゲームが回す)。"""
import void as _v
from void import *
_v.TALL = 0.; M = VModel('void_shell', 128, 2, uvh=32); M.gap = .06; C = M.C; M.bone('root', None, (0, 0, 0))
C('root', 'core_a', (-3, -3, -3), (3, 3, 3), glowp(6.1, seed=1), noao=True); C('root', 'core_b', (-2.6, -2.6, -2.6), (2.6, 2.6, 2.6), glowp(5., seed=2), (45, 0, 45), noao=True)
k = 0
for x in (1, -1):
    for y in (1, -1):
        for z in (1, -1): k += 1; a = np.array([x, y, z]); q = np.sort(np.stack([a * .65, a * (3.5 + .1 * (k % 3))]), 0); C('root', f'sh{k}', q[0], q[1], flesh(.9 + .35 * (y > 0), 1.2, .6), noao=True)
for n, d in (('n', (0, 0, -1)), ('s', (0, 0, 1)), ('e', (1, 0, 0)), ('w', (-1, 0, 0)), ('u', (0, 1, 0)), ('d', (0, -1, 0))):
    d = np.array(d, float); w = 1 - np.abs(d); m = d * 3.7; h = np.abs(d) * .7 + w * (2. if n == 'n' else 1.3); C('root', f'cap_{n}', m - h, m + h, iris((0, 0, -3.7), 1.9, slit=.6, pupil=.34) if n == 'n' else flesh(1.5, 1.2, .6), noao=True)
R = rot((24, 0, 38)); P = [R @ np.array([4.15 * math.cos(math.pi / 4 * i), 0, 4.15 * math.sin(math.pi / 4 * i)]) for i in range(9)]; chain(M, ['root'], 'ch', P, w=2.25, L=4.6, t=.75)
if __name__ == '__main__': finish(M)
