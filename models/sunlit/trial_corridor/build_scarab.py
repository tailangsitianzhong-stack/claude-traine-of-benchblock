#!/usr/bin/env python3
"""陽光の墓の甲虫 sunlit_tomb_scarab: 背に太陽の円盤をかかげ、甲羅のひびから金色の光がもれる。"""
from base import *
T, G, M = base('tomb_scarab', 'build_scarab')
C, S = M.C, M.S; LP, GD = T.LP, T.GD
plate = lambda q: ramp(LP, .7 + .7 * rnd(q.i // 2, q.j // 2)) if min(edge(q)) > 0 else ramp(GD, 3)
def top(q):
    if q.face != 'up': return goldp(.3)(q)
    i, j = math.floor(4.5 - q.x * 2), math.floor((q.z + 5.6) * 2); k = FULL[9][j][i] if 0 <= i < 9 and 0 <= j < 9 else '.'
    return glowc(4.8) if k == '#' else glowc(3.1) if k == 'o' else plate(q)
repaint(M, 'pron_t', top); repaint(M, 'plate', platp(.4)); repaint(M, 'jaw_b*', platp(.6)); repaint(M, 'scute', glowbox(GOLD)); repaint(M, 'claw_*', platp(.4))
repaint(M, 'eye*', lambda q: glowc(4.9 - .3 * (q.i + q.j)) if q.w > 2 and q.h > 2 and min(edge(q)) > 0 else ramp(T.OB, 1.4))
# ---- 背にかかげた太陽の円盤と光条
c = (0, 12.5, -.75); sun(M, 'body', 'sun_dc', c, 3, 1, r=.99, n=12); rays(M, 'body', 'sun_ry', c, 3, [(-84, 2.5, 1.25), (-42, 2.75, 1.25), (0, 3.25, 1.25), (42, 2.75, 1.25), (84, 2.5, 1.25)], .5, tip=False)
if __name__ == '__main__': import trial_small as Z; done(M, Z.scarab)
