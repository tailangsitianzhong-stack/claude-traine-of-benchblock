#!/usr/bin/env python3
"""迷い火 strayfire: 傾いた四角い灯籠。前の角が割れて、芯の青白い火の玉が吹き出している。正面の紙に欠けた太陽の金具。"""
from mist import *
M = Model('strayfire', 64, 2, SH, uvh=96); C, S, bone = M.C, M.S, M.bone; ir = lambda l=0.: met(BK, l - .2); wd = grain(LR, 0.)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 6.5, 0), (4, 12, -13)); bone('roof', 'body', (0, 9.5, 0)); bone('base', 'body', (0, 3, 0)); bone('core', 'body', (-1.5, 6, -1.5))
C('base', 'base_a', (-4, 2, -4), (4, 3.25, 4), ir(.2)); C('base', 'base_b', (-3, 1, -3), (3, 2, 3), ir(0)); C('base', 'base_c', (-2, .25, -2), (2, 1, 2), lambda q: ramp(RI, 1.5 + rnd(q.i, q.j)))
C('roof', 'roof_a', (-4.75, 9.25, -4.75), (4.75, 10.25, 4.75), ir(0)); C('roof', 'roof_b', (-3.5, 10.25, -3.5), (3.5, 11.25, 3.5), ir(.3)); C('roof', 'roof_c', (-2, 11.25, -2), (2, 12, 2), ir(.5))
bone('handle', 'roof', (0, 12, 0)); C('handle', 'hand_r', (-1.75, 12, -.5), (1.75, 15, .5), cut(lambda q: ramp(BK, 1.8 + rnd(q.i, q.j)) if q.face not in ('north', 'south') or edge(q)[0] < 2 and q.j > 0 or q.j in (0, 1) and edge(q)[0] >= 1 + (q.j == 0) else None))
# 火袋: 木の柱3本と、角の折れた柱。紙はひび割れて、火の側だけ大きく破れている
W = 3.75
for k, (sx, sz) in enumerate(((1, -1), (1, 1), (-1, 1))): C('base' if 0 else 'body', f'post_{k + 1}', (min(sx * 3, sx * 4), 3.25, min(sz * 3, sz * 4)), (max(sx * 3, sx * 4), 9.25, max(sz * 3, sz * 4)), wd)
C('base', 'post_low', (-4, 3.25, -4), (-3, 5, -3), wd); C('roof', 'post_up', (-4, 7.75, -4), (-3, 9.25, -3), wd)
def paper(hole, seed):
    def f(q):
        a = q.x if q.face in ('north', 'south') else q.z
        if hole:
            r = math.hypot(a + 3.9, (q.y - 6.3) * 1.05) + 1.1 * rnd(math.floor(math.degrees(math.atan2(q.y - 6.3, a + 3.9)) / 24), seed)
            if r < 4.: return None
            if r < 4.6: return glowc(4.9)
        c = cracks(q, 3.4, seed)
        if c < .42: return ramp(RS, .1)
        return lit(ramp(HT, 3.1 + 1.2 * noise(q, 3, 2) + .4 * rnd(q.i, q.j))) if noise(q, 4, 9) > .5 else glowc(3.7 + .9 * noise(q, 3, 2))
    return cut(lambda q: f(q) if q.face in fs else ramp(LR, 1)) if 0 else cut(f)
for n, a, z, h in (('north', (-3, 3.25, -3.75), (3, 9.25, -3.25), 1), ('west', (-3.75, 3.25, -3), (-3.25, 9.25, 3), 1), ('south', (-3, 3.25, 3.25), (3, 9.25, 3.75), 0), ('east', (3.25, 3.25, -3), (3.75, 9.25, 3), 0)): bone(f'pane_{n}', 'body', [(p + q) / 2 for p, q in zip(a, z)]); C(f'pane_{n}', f'paper_{n}', a, z, paper(h, len(n) + 3))
medal(M, 'pane_north', 'sun', (1, 6.25, -4.05), BK, SUN9, 4.9)
# 火の玉: 芯は白と青、外は橙
def fcore(w):
    def f(q):
        e = min(edge(q)); v = noise(q, 2.4, 4) * 1.6 + e * .5; return lit(ramp(CY, 1.6 + v)) if v > .75 else glowc(3 + v)
    return f
FC = np.array([-1.5, 6, -1.5]); ball(M, 'core', 'fire', FC, 5, fcore(5))
d = unitv((-.8, .75, -.42)); bone('flame', 'core', fl(FC), euler(rot((4, 12, -13)).T @ basis(d, (0, 0, 1)))); g = .5
def tongue(b, n, p, w, h, seed, a):
    def paint(q):
        if q.face not in ('north', 'south'): return None
        u = (q.y - p[1]) / h; c = abs((q.x - p[0]) / (w / 2) - .3 * math.sin(3.6 * u + seed) * u); W_ = (1 - u) ** .75 * (.62 + .5 * math.sin(math.pi * min(1, u * 1.7))) + .16 * (rnd(q.j // 2, seed, 2) - .5)
        if c > W_: return None
        c /= max(.1, W_); return lit(ramp(CY, 3.2 - 2. * u - 1.4 * c)) if u < .4 - .35 * c else glowc(max(1.1, 4.9 - 2.4 * u - 1.7 * c + (rnd(q.i, q.j // 2, seed) - .5) * .8))
    C(b, n, (p[0] - w / 2, p[1], p[2] - .25), (p[0] + w / 2, p[1] + h, p[2] + .25), cut(paint), (0, a, 0), fl(p))
for k, a in enumerate((20, 110)): tongue('flame', f'ton_{k + 1}', FC + [0, .5, 0], 5, 9.5 - k, 1 + k, a)
bone('flame_b', 'core', fl(FC), euler(rot((4, 12, -13)).T @ basis(unitv((-1, .1, -.6)), (0, 1, 0)))); tongue('flame_b', 'ton_3', FC + [0, .5, 0], 3.5, 7.5, 5, 40)
# 飛び散るかけらと煙
for k, (p, w, h) in enumerate((((-8.5, 10.5, -3), 1, 1.5), ((-7, 4, -5), 1.25, 1), ((6, 3, -4), 1, 1), ((5.5, 12, 1), 1, .75), ((-6, 13, 2), .75, 1))): bone(f'shard_{k + 1}', 'root', p, (20 * k, 35 * k, 25)); C(f'shard_{k + 1}', f'shard_{k + 1}', np.array(p) - [w / 2, h / 2, .25], np.array(p) + [w / 2, h / 2, .25], (lambda q: lit(ramp(HT, 3 + rnd(q.i, q.j)))) if k % 2 == 0 else ir(.4))
bone('smoke', 'root', (-6, 13.5, 2)); [cloud(M, 'smoke', f'smk_{k + 1}', (-6 + x, 14 + y, 2.5 + z), w, w, (20 * k, 30 * k, 0), .05) for k, (x, y, z, w) in enumerate(((0, 0, 0, 2), (1, 1.75, .5, 1.5), (.25, 3, 0, 1)))]
import mist_small as Z; Z.fire_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'strayfire', None))
