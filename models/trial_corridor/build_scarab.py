#!/usr/bin/env python3
"""墓の甲虫 tomb_scarab: 黄金と瑠璃の背の大きな甲虫。ひびから黄緑の光がもれる。前の背板に欠けた太陽。"""
from trial import *
M = Model('tomb_scarab', 64, 2, SH, uvh=96); C, S, bone = M.C, M.S, M.bone; bk = lambda l=0.: met(BZ, l - .9)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 4.5, 0)); bone('head', 'body', (0, 4.5, -5.5))
for s, n in side2(): bone(f'{n}_shell', 'body', (.5 * s, 7.5, -1)); bone(f'{n}_jaw', 'head', (1.5 * s, 3.75, -8.5))
def shell(l=0.):
    def f(q):
        if q.face in ('up', 'south', 'east', 'west') and min(q.w, q.h) > 6:
            n = cracks(q, 4.2, 5); hot_ = noise(q, 5, 3)
            if n < .42: return lit(ramp(GR, .9 + 3.6 * hot_)) if hot_ > .36 else ramp(BZ, .5)
            if n < .9 and hot_ > .55: return ramp(GR, .6 + 1.4 * hot_) if rnd(q.i, q.j, q.n) > .5 else met(GD, l + .5, 1.3)(q)
        return met(GD, l, 1.3)(q)
    return f
def plate(n, p, q, z0, z1, t, l=0., e=.4):
    """右の背板: (x, y) の p から q へ渡す板。t: 内側への厚み"""
    d = np.subtract(q, p); a = math.degrees(math.atan2(d[1], d[0])); L = math.ceil((np.linalg.norm(d) + e) * 2) / 2; S('right_shell', n, (p[0], p[1] - t, z0), (p[0] + L, p[1], z1), shell(l), (0, 0, a), (p[0], p[1], 0))
plate('sh_a', (.2, 10), (3.7, 9.2), -1, 5.75, 2, .5); plate('sh_b', (3.4, 9.4), (6.4, 7.1), -1.25, 5.5, 2.5, .2); plate('sh_c', (6.2, 7.4), (7.7, 4.1), -1, 5, 2, -.1, 0); S('right_shell', 'sh_core', (.3, 4.25, 3), (5.75, 7.5, 7), shell(-.2))
S('right_shell', 'sh_d', (.25, 7.6, 5.25), (4.75, 9.6, 8.25), shell(.2), (38, 0, 0), (0, 9.6, 5.25)); S('right_shell', 'sh_e', (.2, 4.2, 6.5), (4.5, 7.4, 8), shell(-.4))
def pron(q):
    if q.face == 'down': return bk()(q)
    if min(edge(q)) == 0: return ramp(GD, 3)
    return ramp(LP, 1.8 + (noise(q, 3, 2) - .5) * 2.4) if noise(q, 4, 7) > .5 else met(GD, .1)(q)
def top(q):
    if q.face == 'up':
        i, j = math.floor(4.5 - q.x * 2), math.floor((q.z + 5.6) * 2)
        if 0 <= i < 9 and 0 <= j < 9 and SUN9[j][i] == '#': return glowc(4.4)
        return ramp(LP, .7 + .7 * rnd(q.i // 2, q.j // 2)) if min(edge(q)) > 0 else ramp(GD, 3)
    return met(GD, .3)(q)
C('body', 'pron', (-5.75, 4.25, -5.25), (5.75, 7.75, -1), pron); C('body', 'pron_t', (-3.5, 7, -6.25), (3.5, 8.75, -.5), top, (-22, 0, 0), (0, 8, -3)); C('body', 'scute', (-1.25, 9, -1.75), (1.25, 10.25, .25), gemp(LP, .4)); C('body', 'belly', (-5, 2.75, -4.5), (5, 5, 6.5), met(CU, -1.1))
C('head', 'head_box', (-2.75, 3, -8.75), (2.75, 6, -5), bk(.5)); C('head', 'plate', (-1.75, 3.5, -9.25), (1.75, 6.75, -5.75), met(GD, .5)); S('head', 'eye', (2, 3.75, -8.25), (3.5, 5.75, -6), lambda q: glowc(3.9 - .5 * (q.i + q.j)) if q.w > 2 and q.h > 2 and min(edge(q)) > 0 else ramp(OB, 1.4)); S('right_jaw', 'jaw_a', (1.5, 2.6, -10.75), (3, 4.1, -8.25), bk(.8), (0, -24, 0), (2, 3.5, -8.5)); S('right_jaw', 'jaw_b', (1, 2.75, -12.5), (2.25, 3.9, -10.5), bk(1.3), (0, 22, 0), (2.5, 3.5, -10.5))
for k, (z, a) in enumerate(((-3.5, 28), (.5, -4), (4, -34))):
    for s, n in side2(): bone(f'{n}_leg_{k + 1}', 'body', (4.75 * s, 3.9, z), (0, a * s, 0)); bone(f'{n}_shin_{k + 1}', f'{n}_leg_{k + 1}', (7.75 * s, 5, z))
    b = f'right_leg_{k + 1}'; S(b, f'leg_{k + 1}', (4.5, 3.75, z - .5), (8.25, 4.75, z + .5), bk(.5), (0, 0, 18), (4.75, 3.9, z)); S(f'right_shin_{k + 1}', f'shin_{k + 1}', (7.25, 1.75, z - .75), (8.75, 5.5, z + .75), met(GD, .1), (0, 0, 16), (8, 5, z)); S(f'right_shin_{k + 1}', f'claw_{k + 1}', (8.6, 0, z - .4), (9.35, 2, z + .4), bk(.3))
for s, n in side2():
    b = f'{n}_spark'; bone(b, f'{n}_shell', (3 * s, 8.5, 2), (0, 25 * s, 0))
    def zap(q, L=[(0, 0), (-1, 1.6), (.9, 2.3), (-.3, 3.9), (1.2, 4.6), (.8, 5.6)]): return None if q.face not in ('north', 'south') or not near(L, abs(q.x) - 3, q.y - 8.5) < .26 else lit(ramp(GR, 3.8 - .35 * (q.y - 8.5)))
    if s > 0: S(b, 'zap', (1, 8.5, 1.75), (5, 14, 2.25), cut(zap))
import trial_small as Z; Z.scarab_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'scarab', None))
