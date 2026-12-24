#!/usr/bin/env python3
"""歯車の羽虫 cog_moth: 真鍮と赤銅の機械の蜂。胴の横で歯車が回り、脈の走る薄い銅の羽4枚で飛ぶ。背に欠けた太陽。"""
from clock import *
M = Model('cog_moth', 64, 2, SH, uvh=64); C, S, bone = M.C, M.S, M.bone; br, dk = met(GD, .25), tone(LB, (2, 2), .9)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 8, 0)); bone('head', 'body', (0, 8, -4)); bone('abdomen', 'body', (0, 7.5, 2), (-14, 0, 0))
C('head', 'head_box', (-2.75, 5.5, -9), (2.75, 10.25, -4), br); S('head', 'eye', (1.4, 6.25, -9.6), (3.4, 9, -6.75), lambda q: ramp(LB, .3) if min(edge(q)) == 0 else glowc(4.9 - .6 * (q.i + q.j - 2) / 2)); C('head', 'mouth', (-.75, 4.5, -10), (.75, 5.75, -8), met(CO, -.4)); C('head', 'brow', (-1.25, 9, -9.4), (1.25, 10.6, -4.5), met(CO))
for s, n in side2(): bone(f'{n}_antenna', 'head', (1.5 * s, 10, -8), (-18, 0, -14 * s))
S('right_antenna', 'ant', (1.2, 9.75, -8.3), (1.8, 12.5, -7.7), dk); S('right_antenna', 'ant_t', (1, 12.25, -10), (2, 13.1, -8), met(CO, -.5))
def top(q):
    if q.face == 'up':
        i, j = math.floor(4.5 - q.x * 2), math.floor((q.z + 1.75) * 2 + 4.5)
        if 0 <= i < 9 and 0 <= j < 9 and SUN9[j][i] == '#': return glowc(4.2 + rnd(i, j) * .6)
        return ramp(CO, .5 + .4 * rnd(q.i // 2, q.j // 2)) if min(edge(q)) > 0 else ramp(CO, 3.2)
    return ramp(CO, 3.2) if q.face in ('east', 'west') and edge(q)[0] in (1, 2) else met(CO, -.1)(q)
C('body', 'thorax', (-3, 4.75, -4.5), (3, 11, 1), top); C('body', 'thorax_b', (-2.25, 4, -3.75), (2.25, 5, 1.5), dk)
for s, n in side2(): bone(f'{n}_cog', 'body', (3.4 * s, 7.75, -1.75)); cog(M, f'{n}_cog', f'cog_{n[0]}', (3.4 * s, 7.75, -1.75), 2.4, .9, GD, 'x', teeth_=4, tw=.22, hub=.36)
stripe = lambda q: (br if (q.i if q.face in ('east', 'west') else q.j) % 4 < 2 and q.face not in ('north', 'south') else dk)(q)
C('abdomen', 'ab_1', (-2.75, 4.5, .75), (2.75, 10.25, 5.25), stripe); C('abdomen', 'ab_2', (-2.25, 4.75, 5), (2.25, 9.5, 7.75), stripe); C('abdomen', 'ab_3', (-1.5, 5.25, 7.5), (1.5, 8.5, 9.25), stripe); C('abdomen', 'sting', (-.5, 6, 9), (.5, 7, 11), met(PL, .3)); C('abdomen', 'sting_t', (-.25, 6.25, 10.75), (.25, 6.75, 12.25), met(PL, .8))
for k, z in enumerate((-3.6, -1.5, .6)):
    for s, n in side2(): bone(f'{n}_leg_{k + 1}', 'body', (1.5 * s, 4.5, z), (-10 + 10 * k, 0, 16 * s))
    S(f'right_leg_{k + 1}', f'leg_{k + 1}', (1.1, 1.75, z - .4), (1.9, 4.75, z + .4), dk); S(f'right_leg_{k + 1}', f'leg_t{k + 1}', (1.2, 0, z - .3), (1.8, 2, z + .3), met(CO, -1), (14 - 26 * (k == 2), 0, -14), (1.5, 2, z))
def wing(x0, z0, L, W, seed):
    """脈のある羽: 前の縁が太い銅、先と後ろは段々"""
    def f(q):
        if q.face not in ('up', 'down'): return None
        a, b = (abs(q.x) - x0) / L, (q.z - z0) / W; i, j = math.floor((abs(q.x) - x0) * 2), math.floor((q.z - z0) * 2); aa = (i // 2 + .5) * 2 / (L * 2); hi = min(1, .45 + aa * 1.3) * (1 if aa < .72 else 1 - (aa - .72) * 1.9); lo = .0 if aa < .8 else (aa - .8) * 1.4
        if b < lo or b > hi: return None
        if b < lo + .76 / W: return ramp(CO, 2 + .8 * rnd(i // 3, seed))
        if b > hi - .55 / W or a > .97: return ramp(CO, 2.6)
        c = (i + (3 if j // 3 % 2 else 0)) % 6; return (222, 170, 128) if c == 0 or j % 3 == 2 else ramp([(226, 194, 160), (240, 214, 182), (252, 234, 208)], .4 + 1.6 * rnd((i + (3 if j // 3 % 2 else 0)) // 6, j // 3, seed))
    return cut(f)
for s, n in side2(): bone(f'{n}_wing', 'body', (1.25 * s, 11, -2.5), (0, 14 * s, 32 * s)); bone(f'{n}_hind_wing', 'body', (1.25 * s, 10.75, -.5), (0, -20 * s, 20 * s))
S('right_wing', 'wing', (1.25, 10.8, -3.5), (13.25, 11.2, 1), wing(1.25, -3.5, 12, 4.5, 1)); S('right_hind_wing', 'hwing', (1.25, 10.6, -1), (10.25, 11, 2.5), wing(1.25, -1, 9, 3.5, 2))
import clock_small as Z
if __name__ == '__main__': finish(M, getattr(Z, 'moth', None))
