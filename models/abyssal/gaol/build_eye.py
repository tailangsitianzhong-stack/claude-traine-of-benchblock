#!/usr/bin/env python3
"""冥魂の壁の目 abyssal_gaol_eye: 輪から白銀の棘が光のように開き、上に人魂が3つ。輪と瞼に割れ目。"""
from common import *
M = gaol('build_eye'); G = mob.G
crack(M, ['rim*'], 3.6, .3, .4, 4, v=4.4); split(M, ['lid_t1'], (0, 0), 6, 6, 3); split(M, ['lid_b1'], (2, 0), 6, 6, 4)
for k, a in enumerate((26, 52, 128, 154, 206, 232, 308, 334)):
    d = np.array([math.cos(math.radians(a)), math.sin(math.radians(a)), 0]); L = 14.6 if k % 2 == (k // 2) % 2 else 12.2; horn(M, 'root', f'ab_ry{k}', [d * 8.6 + [0, 0, -.6], d * (L - 1.6) + [0, 0, -1.4], d * L + [0, 0, -1.9]], 1.5, 1, .5)
soulw(M, 'root', 'top', (0, 10.2, -1), 4); soulw(M, 'root', 'top_r', (4.4, 9.6, -1.4), 3); soulw(M, 'root', 'top_l', (-4.4, 9.6, -1.4), 3)
import gaol_giant as Z
if __name__ == '__main__': save(M, 'gaol', lambda: moves(M, Z, 'eye'))
