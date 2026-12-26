#!/usr/bin/env python3
"""運命の扉 fate_door (32×48): 両開きの鉄の扉。真ん中に3本の鍵が巴に組んだ紋章 seal。+X 側が door_right"""
from props import *
M = Model('fate_door', 256, 2, SH, uvh=96); C, S, bone = M.C, M.S, M.bone
bone('root', None, (0, 0, 0)); bone('door_right', 'root', (12.5, 0, 0)); bone('door_left', 'root', (-12.5, 0, 0)); bone('seal', 'root', (0, 22, -2.5))
S('root', 'post', (12.25, 2, -3.5), (16, 40, 3.5), stn(0)); S('root', 'base', (11.75, 0, -4), (16, 4, 4), stn(.3)); S('root', 'capi', (11.75, 36.5, -4), (16, 40, 4), gild(stn(.2, 0), 1, 'tb', gap=.12)); S('root', 'pbar', (13.4, 5, -4.25), (14.9, 35.5, -3.25), irn(.6)); S('root', 'pring', (12.75, 18.5, -4.75), (15.6, 23.5, -3.4), jewel_())
C('root', 'lint', (-16, 39.75, -4), (16, 44.5, 4), gild(stn(.1), 1, 'tb', gap=.14)); C('root', 'ped', (-10, 44.25, -3.25), (10, 46.5, 3.25), stn(.4)); C('root', 'ped2', (-4.5, 46.25, -2.5), (4.5, 48, 2.5), gild(stn(.3, 0), 1, 't', gap=.1)); C('root', 'keyst', (-3.25, 38.5, -5), (3.25, 46, -3.5), hole(gild(irn(.7, True), 1), 0, 42.3, 5)); S('root', 'arch', (8.75, 36, -2.75), (12.5, 40, 2.75), stn(-.4), (0, 0, 0)); C('root', 'sill', (-12.5, -.02, -2.5), (12.5, .75, 2.5), irn(-.2))
def leaf(q):
    """扉: 縦の鉄板。すきまの向こうに薄い魂の光"""
    if q.face in ('north', 'south'):
        a = (q.x + 40) % 4.
        if a < .5: return ramp(NV_, .3)
        n = noise(q, 5, 3); return ramp(NV_, 2.7 - .02 * (22 - q.y) + (n - .5) * 1.4 + (.9 if a < 1 else -.6 if a > 3.5 else 0) + (rnd(q.i, q.j, 3) - .5) * .4)
    return ramp(IRN, 2.2)
b = 'door_right'; S(b, 'leaf', (.1, .75, -1), (12.5, 40, 1), leaf); S(b, 'edge', (.05, .8, -1.35), (1.6, 39.9, 1.35), irn(.4)); S(b, 'edge_o', (11.1, .8, -1.3), (12.45, 39.8, 1.3), irn(.1))
for k, y in enumerate((4, 14, 27, 35)): S(b, f'strap_{k + 1}', (1.5, y, -1.9), (12.4, y + 2.5, 1.9), rivets(gild(irn(.45), 1, 'tb', gap=.1), IRN)); S(b, f'sp_{k + 1}', (5.75, y + .4, -2.75), (7.5, y + 2.1, -1.8), au(.3, 0))
S(b, 'win', (4, 29.75, -1.6), (9.5, 34.75, 1.6), lambda q: ramp(IRN, 3.4) if min(edge(q)) == 0 or (q.i % 4) in (0, 1) and q.face in ('north', 'south') else glowc(1.4 + 1.8 * noise(q, 2.5, 3))); trinket(M, b, 'hd_r', (3.4, 13.2, -2.25), circ(9, 2.2), IRN, l=.9, t=.75); trinket(M, 'door_left', 'hd_l', (-3.4, 13.2, -2.25), circ(9, 2.2), IRN, l=.9, t=.75)
o = (0, 22, -2.5); ringz(M, 'seal', 'sl', (0, 22, -2.75), 4.4, 1.75, 1.5, 8, gild(irn(.5), 1, 'tb', gap=0), a0=22.5); C('seal', 'sl_d', (-3.6, 18.4, -3.1), (3.6, 25.6, -2.1), irn(-.3)); C('seal', 'sl_h', (-1.9, 19.8, -3.9), (1.9, 24.2, -3), hole(au(.4, 0), 0, 22, 5))
for k in range(3): C('seal', f'sl_k{k + 1}', (-.65, 26.6, -3.4), (.65, 31, -2.4), au(.5, 0), (0, 0, 120. * k), o); share(M, 'sk'); C('seal', f'sl_t{k + 1}', (.6, 28.4, -3.3), (2.5, 30.7, -2.5), au(.2, 0), (0, 0, 120. * k), o); share(M, 'st')
import gaol_props as Z; Z.door_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'door', None))
