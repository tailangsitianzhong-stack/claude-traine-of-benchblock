#!/usr/bin/env python3
"""陽光の樹脂の織り手 sunlit_resin_weaver: 背に大きな光輪、樹脂の脚が黄金に輝き、糸は光の糸になる。"""
from base import *
T, G, M = base('resin_weaver', 'build_weaver')
@wrap
def glowres(p):
    """樹脂の脚: 中に光がともる"""
    def f(q):
        c = p(q); m = min(edge(q)[0], 9); return glowc(3 + 1.6 * noise(q, 3, 4)) if q.w > 2 and 0 < m and noise(q, 3.4, 9) > .42 and q.face not in ('up', 'down') else c
    return f
for n in ('uleg_*', 'lleg_*'): repaint(M, n, glowres)
for n in ('uknot_*', 'lknot_*', 'pad_s*'): repaint(M, n, glowbox(GOLD))
for n in ('robe_f', 'robe_r*', 'robe_s*', 'robe_b'): repaint(M, n, rim)
repaint(M, 'disc_*', goldp(.1)); repaint(M, 'axle_*', platp(.4)); repaint(M, 'rope_a', goldp(.2)); repaint(M, 'thr_*', lambda q: glowc(4.6)); repaint(M, 'line_*', lambda q: glowc(4.6)); repaint(M, 'uclaw*', lambda q: glowc(5)); repaint(M, 'lclaw*', lambda q: glowc(5))
# ---- 背の光輪と光条
c = (0, 21, 7.4); sun(M, 'chest', 'sun_hl', c, 8, .5, r=.68, n=16, open_=True, thick=2.2); rays(M, 'chest', 'sun_hr', c, 5.75, [(-64, 4.5, 1.5), (-32, 5, 1.5), (0, 6, 1.5), (32, 5, 1.5), (64, 4.5, 1.5)], .75, tip=False)
if __name__ == '__main__': import mist_small as Z; done(M, Z.weaver)
