#!/usr/bin/env python3
"""陽光の迷い火 sunlit_strayfire: 芯の火が白い太陽になり、灯籠の上に日輪、うしろに光の輪。"""
from base import *
T, G, M = base('strayfire', 'build_strayfire', None, dict(CY=[(246, 186, 78), (255, 224, 138), (255, 244, 204), (255, 254, 246)], BK=[(66, 46, 26), (104, 74, 38), (148, 108, 54), (194, 148, 78), (234, 194, 118)]))
for n in ('roof_c', 'base_c'): repaint(M, n, platp(.4))
repaint(M, 'ton_*', whiten)
def face(q):
    """割れた窓の紋章: 焼けた黄金の円に、白く光る完全な太陽"""
    if q.face != 'north': return None
    d = math.hypot(q.i - 4, q.j - 4); k = FULL[9][q.j][q.i]; return glowc(5) if k == '#' else glowc(3.4) if k == 'o' else ramp(GOLD, .1) if d < 4.7 else None
face.cut = True; repaint(M, 'sun', face)
repaint(M, 'post_*', goldp(-.2))
c = (0, 16.5, 0); sun(M, 'handle', 'sun_tp', c, 2, .5, r=.99, n=8); rays(M, 'handle', 'sun_ty', c, 2, [(a, 2.75 if a else 3.5, 1) for a in (-84, -42, 0, 42, 84)], .5 - .01, tip=False)
sun(M, 'body', 'sun_hl', (0, 6.25, 4.3), 6.5, .5, r=.72, n=12, open_=True, thick=2.)
if __name__ == '__main__': import mist_small as Z; done(M, Z.strayfire)
