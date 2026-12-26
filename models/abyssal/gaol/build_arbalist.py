#!/usr/bin/env python3
"""冥魂の弩兵 abyssal_gaol_arbalist: 見張り塔の屋根に狼煙のような人魂、背の扉の格子窓の奥が燃え、弩の弓の先に魂が灯る。"""
from common import *
M = gaol('build_arbalist'); G = mob.G
def lit_window(p):
    def f(q):
        c = p(q); return G.glowc(4.9 - .8 * math.hypot(q.x * .7, q.y - 17.6) + (G.noise(q, 2.4, 4) - .5) * 1.6) if c == G.VOID and 16 <= q.y < 20 and abs(q.x) < 2.5 else c
    return f
wrap(M, ['slab'], lit_window); split(M, ['slab'], (0, 16), 7, 9.5, 2, faces=('south',)); split(M, ['breast'], (-2, 14), 5, 4, 3); split(M, ['tower'], (0, 21), 5, 5, 5, faces=('east', 'west', 'south')); split(M, ['pad_r'], (0, 15.5), 4, 3, 6, faces=('east',))
soulw(M, 'head', 'beacon', (0, 27.8, 0), 6)
s = len(M.cubes); spine(M, 'right_pauldron', 'ab_horn', (8.4, 16.4, 0), (11.2, 19.4, 0), 1.4, l=.6); M.wisps_ = 0; soulw(M, 'right_pauldron', 'pad', (6.5, 18.4, 0), 3); mirrored(M, s)
for n in ('r', 'l'): c = next(c for c in M.cubes if c['name'] == f'limb_{n}_tip'); soulw(M, f'limb_{n}', 'bow_' + n, [(a + b) / 2 for a, b in zip(c['a'], c['z'])], 3)
import gaol_small as Z
if __name__ == '__main__': save(M, 'gaol', lambda: moves(M, Z, 'arbalist'))
