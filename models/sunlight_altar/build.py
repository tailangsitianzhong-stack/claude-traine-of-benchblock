#!/usr/bin/env python3
"""陽光の集台 sunlight_altar: 1ブロック (16×16×16) に収まる台。四方の鏡が光を中央の器へ集める。
四方は同じ形なので、北側だけを作って 90 度ずつ回して並べる (絵も共有)。使い方: python3 build.py [--rest]"""
import math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE + '/..']
from bbgen import Model, rnd, mix
NAME = 'sunlight_altar'
M = Model(NAME, 128, 4, dict(up=1, north=.95, south=.95, east=.95, west=.95, down=.72), uvh=64)
STONE = [(122, 104, 72), (156, 139, 102), (186, 170, 130), (210, 196, 156), (228, 217, 180), (242, 234, 204)]
WHITE = [(188, 180, 166), (212, 205, 192), (229, 224, 213), (242, 238, 230), (250, 248, 242)]
GOLD = [(158, 88, 16), (206, 130, 26), (240, 170, 36), (255, 202, 54), (255, 226, 100), (255, 246, 184)]
BRASS = [(66, 38, 14), (98, 60, 20), (138, 88, 28), (178, 122, 38), (214, 162, 58), (242, 206, 104)]
LIGHT = [(236, 140, 24), (250, 178, 44), (255, 208, 84), (255, 230, 134), (255, 246, 196), (255, 254, 238)]
SUN = ["#..#..#", "..###..", ".#...#.", "##.o.##", ".#...#.", "..###..", "#..#..#"]
BOX = ["#######", "#.....#", "#.###.#", "#.#.#.#", "#.###.#", "#.....#", "#######"]
GLYPH = ["#.###.#", "#.#.#.#", "###.###", ".......", "##.#.##", ".#.#.#.", ".......", "#######"]

def ramp(P, v):
    v = max(0, min(len(P) - 1, v)); i = min(int(v), len(P) - 2); return mix(P[i], P[i + 1], v - i)
def glow(v): return (*ramp(LIGHT, v), 1)
def grain(q, k=2):
    """2ドット角のむら (細かくしすぎると遠目にざらつく)"""
    return rnd(q.i // k, q.j // k, q.n * 7 + len(q.face)) - .5
def edge(q):
    """上と左の縁を明るく、下と右を暗く"""
    return .7 * (q.j == 0) + .3 * (q.i == 0) - .8 * (q.j == q.h - 1) - .4 * (q.i == q.w - 1)
def mat(P, v, a=.5, e=1.):
    return lambda q: ramp(P, v + a * grain(q) + e * edge(q))
def gold(v=3.1, e=1.):
    """斜めの照り返しが入った金"""
    return lambda q: ramp(GOLD, v + e * edge(q) + (.9 if (q.i + q.j) % 9 in (3, 4) else 0) + .25 * grain(q))
def bricks(P, v, bw=8, bh=4, a=.6):
    def f(q):
        r = q.j // bh; i = q.i + (bw // 2) * (r % 2); s = q.j % bh == bh - 1 or i % bw == 0
        return ramp(P, v - (1.1 if s else 0) + a * (rnd(i // bw, r, q.n + len(q.face)) - .5) * 1.4 + .3 * grain(q) + (.35 if q.j % bh == 0 else 0))
    return f
def mark(base, bm, dv, at=None, faces=('north',), P=None, v=1.):
    """base の上に模様 bm を中央 (または at) に描く。P がなければ base を dv だけ暗く"""
    H, W = len(bm), len(bm[0])
    def f(q):
        c = base(q)
        if q.face not in faces: return c
        x, y = at or ((q.w - W) // 2, (q.h - H) // 2); i, j = q.i - x, q.j - y
        if 0 <= i < W and 0 <= j < H and bm[j][i] != '.': return ramp(P, v) if P else mix(c[:3], STONE[0], dv)
        return c
    return f
def side(b, name, a, z, paint, rot=(0, 0, 0), origin=None, inflate=0.):
    """北側の部品を四方に並べる。絵は1枚を共有"""
    n0 = len(M.cubes)
    for k, s in enumerate('nesw'):
        o = origin or M.bones[f'{b}_{s}']['origin']; M.C(f'{b}_{s}', f'{name}_{s}', a, z, paint, rot, o, inflate, mirror_of=n0 if k else None); M.cubes[-1]['same'] = True
def bones(n, par, o, rot=(0, 0, 0)):
    for s in 'nesw': M.bone(f'{n}_{s}', f'{par}_{s}', o, rot)
C, bone = M.C, M.bone
bone('root', None, (0, 0, 0))
for k, s in enumerate('nesw'): bone(f'side_{s}', 'root', (0, 0, 0), (0, (0, -90, 180, 90)[k], 0))

# ---- 土台 (石段と胴)
C('root', 'step_a', (-7.75, 0, -7.75), (7.75, 1, 7.75), lambda q: ramp(STONE, 3.6 + .5 * grain(q) + .6 * (q.face == 'up') - (.9 if q.face != 'up' and q.i % 10 == 0 or q.j == q.h - 1 else 0)))
C('root', 'step_b', (-7.25, 1, -7.25), (7.25, 2, 7.25), lambda q: ramp(STONE, 3.4 + .5 * grain(q) + .6 * (q.face == 'up') - (.9 if q.face != 'up' and q.i % 10 == 5 or q.j == q.h - 1 else 0)))
def body(q):
    """奥まった壁: 中央は平ら、脇は荒い石積み。棚の影で上ほど暗い"""
    if q.face in ('up', 'down'): return STONE[1]
    u = abs(q.i - q.w / 2 + .5) / 4; c = bricks(STONE, 2.9, 10, 6, .4)(q) if u < 2.6 else bricks(STONE, 2.1, 5, 3, 1.1)(q)
    return mix(c, (84, 70, 48), .5 * max(0, 1 - q.j / 5))
C('root', 'body', (-5.5, 1.8, -5.5), (5.5, 7.9, 5.5), body)
side('side', 'cube', (2.5, .02, -8), (4.25, 1.75, -6.25), mark(gold(), SUN, 0, None, ('north', 'up', 'east', 'west'), GOLD, 1.1))
side('side', 'cube_b', (-4.25, .02, -8), (-2.5, 1.75, -6.25), mark(gold(), SUN, 0, None, ('north', 'up', 'east', 'west'), GOLD, 1.1))
for k, (y, z) in enumerate(((1.25, -7.9), (2.25, -7.4), (3, -6.5))): side('side', f'stair_{k + 1}', (-2.5 + .02 * k, y - 1, z), (2.5 - .02 * k, y, -5.4 + .05 * k), lambda q: ramp(WHITE, 2.7 + .4 * grain(q) + (.7 if q.face == 'up' else 0) - (.8 if q.i % 7 == 3 or q.j == q.h - 1 else 0)))
for n, s in (('cheek', 1), ('cheek_b', -1)): side('side', n, (min(s * 2.44, s * 4.06), 1.75, -6.9), (max(s * 2.44, s * 4.06), 3.25, -5.25), mat(STONE, 3.8))
side('side', 'band', (-2.4, 2.75, -5.9), (2.4, 4.25, -5.35), mark(mark(mark(mat(STONE, 3.5), [r[1:6] for r in BOX[1:6]], .5, (1, 1)), [r[1:6] for r in BOX[1:6]], .5, (14, 1)), [r[1:6] for r in SUN[1:6]], .45, (7, 1)))
# ---- 柱
def pillar(q):
    c = ramp(STONE, 3.7 + .5 * grain(q) + .5 * (q.i == 0) - .6 * (q.i == q.w - 1) - (.8 if q.j % 6 == 5 else 0)); c = mix(c, (84, 70, 48), .32 * max(0, 1 - q.j / 4))
    g = GLYPH[q.j - 4][(q.i - (q.w - 7) // 2)] if 4 <= q.j < 12 and 0 <= q.i - (q.w - 7) // 2 < 7 else '.'
    return mix(c, STONE[0], .5) if g == '#' and q.face not in ('up', 'down') else c
side('side', 'corner', (5, 1.95, -7), (7, 7.8, -5), pillar); side('side', 'corner_g', (4.875, 1.9, -7.125), (7.125, 3.75, -4.875), gold(3.1)); side('side', 'corner_c', (5.1, 6.75, -7.4), (7.4, 7.7, -5.1), gold(2.6))
for n, s in (('pillar', 1), ('pillar_b', -1)): side('side', n, (min(s * 2.5, s * 4), 1.85, -6.5), (max(s * 2.5, s * 4), 7.6, -5), pillar)

# ---- 天板 (外から 石 → 金のタイル → 白い床と太陽)
def top(q):
    if q.face != 'up': return ramp(STONE, 3.9 + .45 * grain(q) + .6 * (q.j == 0) - (.9 if q.i % 8 == 6 else 0) - .9 * (q.j == q.h - 1))
    px, pz = q.i - 6, q.j - 6; cell = max(abs(q.i - 29.5), abs(q.j - 29.5)); r = math.hypot(q.x, q.z)
    if cell > 24: return ramp(STONE, 4.2 + .5 * grain(q) - (1. if (px if abs(q.j - 29.5) > 24 else pz) % 8 == 0 else 0) - .5 * (cell < 25))
    if cell > 16:                                                                 # 金のタイル (8ドット角)。1枚おきに太陽の彫り
        i, j = px % 8, pz % 8; s = i == 0 or j == 0; tile = (px // 8 + pz // 8) % 2
        if s: return ramp(GOLD, 1.7)
        if tile and SUN[j - 1][i - 1] != '.': return ramp(GOLD, 1.1 if SUN[j - 1][i - 1] == '#' else 4.5)
        return ramp(GOLD, (3.1 if tile else 3.6) + (.9 if not tile and (i + j) % 7 in (2, 3) else 0) + .4 * (i == 1 or j == 1) - .5 * (i == 7 or j == 7))
    if 2.5 < r < 2.95: return glow(2.6)
    a = (math.degrees(math.atan2(q.x, q.z)) + 360) % 30; a = min(a, 30 - a)          # 12本の光の筋
    if 2.95 <= r and math.radians(a) * r < .42 * (4.05 - r) / 1.1: return glow(1.2 + .9 * (r < 3.5))
    return ramp(WHITE, 3.1 + .4 * grain(q) - (.8 if px % 8 == 0 or pz % 8 == 0 else 0)) if r > 2.5 else GOLD[2]
C('root', 'slab', (-7.5, 7.5, -7.5), (7.5, 9.25, 7.5), top)
side('side', 'slab_g', (6, 7.375, -7.75), (7.75, 9.375, -6), gold(3.3))
for n, s in (('key', 1), ('key_b', -1)): side('side', n, (min(s * 2.25, s * 4), 6.75, -7.75), (max(s * 2.25, s * 4), 8.75, -6.5), mark(mat(STONE, 4), BOX, .5))

# ---- 旗と歯車
def flag(q):
    if q.face not in ('north', 'south'): return ramp(GOLD, 2) if q.j < 7 else None
    if q.j >= q.h - 3 and abs(q.i - (q.w - 1) / 2) < q.j - (q.h - 4): return None      # 裾の切れ込み
    if q.face == 'north' and 3 <= q.j < 8 and 0 < q.i < 6 and SUN[q.j - 2][q.i] != '.': return ramp(GOLD, .9)
    return ramp(GOLD, 3.7 + .3 * grain(q) - (1.4 if q.i in (0, q.w - 1) else 0) - .5 * (q.j == 0))
side('side', 'rod', (-2.45, 6.9, -6.3), (-.4, 7.3, -5.9), mat(BRASS, 3, .3)); side('side', 'flag', (-2.25, 4.25, -6.2), (-.5, 7, -5.95), flag)
bones('gear', 'side', (1, 5.6, -5.9))
for k in range(4): d = .02 * k; side('gear', f'tooth_{k + 1}', (-.5, 5.35, -6.05 + d), (2.5, 5.85, -5.7 + d), mat(BRASS, 3.7, 0, 0), (0, 0, (0, 45, 90, -45)[k]))
def wheel(q):
    e = max(abs(q.i - (q.w - 1) / 2), abs(q.j - (q.h - 1) / 2))
    return ramp(BRASS, 3.2) if q.face != 'north' else glow(3.8 - .5 * e) if e < 1.6 else ramp(BRASS, 2.2 if e < 2.6 else 4.6)
for k in range(2): side('gear', f'wheel_{k + 1}', (0, 4.6, -6.25 - .03 * k), (2, 6.6, -5.65), wheel, (0, 0, 45 * k))

# ---- 四方の鏡
side('side', 'foot', (-1.25, 9.2, -7), (1.25, 9.75, -5), mat(BRASS, 3.6, .3)); side('side', 'foot_b', (-.75, 9.7, -6.5), (.75, 10.55, -5.5), mat(BRASS, 3, .3))
side('side', 'yoke', (-1.75, 10.5, -6.25), (1.75, 11, -5.75), mat(BRASS, 3.4, .3))
for n, s in (('arm', 1), ('arm_b', -1)): side('side', n, (min(s * 1.375, s * 1.875), 10.75, -6.3), (max(s * 1.375, s * 1.875), 13, -5.7), mat(BRASS, 3.6, .3))
bones('mirror', 'side', (0, 12.75, -6), (-22.5, 0, 0))
def glass(q):
    e = min(q.i, q.j, q.w - 1 - q.i, q.h - 1 - q.j)
    if q.face not in ('north', 'south') or e < 2: return ramp(BRASS, (4.6 if e == 0 else 3) + .6 * edge(q) + .3 * grain(q))
    d = (q.i + q.j) % 13; v = 2.6 + 1.3 * (d in (4, 5, 6)) + 1. * (d == 9) - .06 * q.j                       # 斜めの映り込み
    return glow(v + .6) if q.face == 'south' else ramp(GOLD, v + .5)
side('mirror', 'pane', (-1.375, 11.125, -6.25), (1.375, 14.75, -5.75), glass)

# ---- 中央の器と光の立方体
C('root', 'dais_a', (-2, 9.2, -1.25), (2, 9.75, 1.25), mat(BRASS, 4, .3)); C('root', 'dais_b', (-1.25, 9.15, -2), (1.25, 9.8, 2), mat(BRASS, 4, .3)); C('root', 'neck', (-1, 9.7, -1), (1, 10.5, 1), mat(BRASS, 1.6, .3))
C('root', 'bowl_a', (-1.5, 10.25, -1.5), (1.5, 11.25, 1.5), mat(BRASS, 2.6, .4)); C('root', 'bowl_b', (-2, 11, -2), (2, 11.75, 2), lambda q: glow(3.4 + 1.2 * (1 - math.hypot(q.x, q.z) / 2) + .8 * grain(q)) if q.face == 'up' else ramp(BRASS, 3.4 + .8 * edge(q)))
side('side', 'rim', (-1.375, 11.25, -2.5), (1.375, 12.25, -1.95), lambda q: glow(2.6) if q.face == 'south' else ramp(BRASS, 4.2 + .8 * edge(q))); side('side', 'rim_c', (1.25, 11.3, -2.2), (2.2, 12.4, -1.25), mat(BRASS, 4.4, .3)); side('side', 'lug', (-.5, 11, -2.7), (.5, 12.5, -2.4), mat(GOLD, 3, .3))
bone('core', 'root', (0, 13.375, 0))
def ember(q):
    """横4面は同じ絵、上下は 90 度の回転対称 (回して元に戻るので、つなぎ目が見えない)"""
    e = min(q.i, q.j, q.w - 1 - q.i, q.h - 1 - q.j); a, b = q.i - q.w // 2, q.j - q.h // 2; up = q.face in ('up', 'down')
    for _ in range(4 * up):
        if a > 0 <= b: break
        a, b = -b, a
    return glow((1.2 if e == 0 else 2.3) + 2.6 * (rnd((a + 20) // 2, (b + 20) // 2, 5 if up else 2) - .4) + .5 * up)
C('core', 'light', (-1.125, 12.25, -1.125), (1.125, 14.5, 1.125), ember)

# ---- 光の演出。ふだんは大きさ 0。静止時は台の中に隠れている
bones('fx_ray', 'side', (0, 8.375, -5.5))
def shaft(q):
    """鏡から器へ向かう光の筋。1ドットの筋ごとに長さが違う"""
    if q.face in ('north', 'south'): return None
    n = q.i if q.face in ('up', 'down') else q.j; d = q.z + 5.5; return glow(3.4 - .8 * rnd(n, 3)) if (n + (q.face in ('up', 'down'))) % 2 == 0 and d > 2.4 * rnd(n, 7, len(q.face)) else None
side('fx_ray', 'ray', (-.75, 7.875, -5.5), (.75, 8.875, -1.25), shaft)
def beam(gap, seed):
    """器から立ちのぼる光の筋。上ほどまばら。4面とも同じ絵 (90 度回して元に戻る)"""
    def f(q):
        if q.face in ('up', 'down'): return None
        p = rnd(q.i, seed); return glow(3.6 - 1.2 * p) if q.i % gap == 0 and (7.25 - q.y) / 5 > .1 + .75 * p else None
    return f
bone('fx_beam', 'root', (0, 2.25, 0))
for n, r, g in (('beam_a', 1.5, 3), ('beam_b', .75, 2)): C('fx_beam', n, (-r, 2.25 + .1 * r, -r), (r, 7.25 - .1 * r, r), beam(g, 4 * g))
for k in range(5): a = 1.6 * k - 3.2; y = 4 + .6 * k; bone(f'fx_spark_{k + 1}', 'root', (a, y, 3)); C(f'fx_spark_{k + 1}', f'spark_{k + 1}', (a - .25, y - .25, 2.75), (a + .25, y + .25, 3.25), lambda q: glow(3.5))

# ---- 動き
from bbanim import Rig, track
import motion
I = np.eye(3); ONE = np.ones(3); num = lambda v: float(np.ravel(v)[0])
def ry(a): a = math.radians(a); return np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
def rx(a): a = math.radians(a); return np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])
def rz(a): a = math.radians(a); return np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
class Clip:
    def __init__(self, rig, name, L, loop, fn): self.a = self; self.rig, self.name, self.L, self.loop, self.fn = rig, name, L, loop, fn; self.W0 = rig.world({})
    def __call__(self, t): o = {}; self.fn(t, o); return o
def pose(o, bob=0., spin=0., size=1., gear=0., tilt=0., ray=0., beam=0., thick=1., turn=0., sparks=None):
    o['core'] = (ry(spin), np.array([0, bob, 0]), ONE * size)
    for k, s in enumerate('nesw'):
        o[f'gear_{s}'] = (rz(gear * (1 if k % 2 else -1)), None, None); o[f'mirror_{s}'] = (rx(-22.5 + tilt), None, None)
        o[f'fx_ray_{s}'] = (I, np.array([0, 5, 0]), np.array([thick, thick, ray]) if ray else ONE * 0)
    o['fx_beam'] = (ry(turn), np.array([0, 12.6, 0]), np.array([thick, beam, thick]) if beam else ONE * 0)
    for k in range(5): p = sparks(k) if sparks else None; o[f'fx_spark_{k + 1}'] = (ry(40 * k), p[0], ONE * p[1]) if p else (I, np.zeros(3), ONE * 0)
def clips(r):
    wave = lambda t, L, n=1, p=0.: math.sin(2 * math.pi * n * t / L + p) - math.sin(p); T = lambda *k: (lambda f: lambda t: num(f(t)))(track(*k)); BEAM = 1.6
    def drift(t):
        def f(k):
            u = (t / 4 * 2 + k / 5) % 1; a = 2.4 * k + 1.2 * u; return np.array([(1.2 + .5 * u) * math.cos(a), 14.2 + 7 * u, (1.2 + .5 * u) * math.sin(a)]) - M.bones[f'fx_spark_{k + 1}']['origin'], math.sin(math.pi * u) ** .6 if 0 < u < 1 else 0.
        return f
    def lit(t, o): pose(o, .1 + .12 * wave(t, 4), 180 * t / 4, 1.08 + .04 * wave(t, 4, 2), 180 * t / 4, 4, 1, BEAM + .1 * wave(t, 4, 2), 1 + .07 * wave(t, 4, 4), 90 * t / 4, drift(t))
    g, s, m, y, b = T((0, 0), (1.5, 180)), T((0, 1), (.35, .82), (.8, 1.3, 'hit'), (1.1, 1.02), (1.5, 1.08)), T((0, 0), (.3, -5), (.55, 5), (.75, 4), (1.5, 4)), T((0, 0), (.45, 0), (.8, 1), (1.5, 1)), T((0, 0), (.8, 0), (1.05, BEAM * 1.15), (1.5, BEAM))
    def light(t, o): e = max(0, (t - .9) / .6); d = drift(0); pose(o, T((0, 0), (.35, -.1), (.8, .3), (1.5, .1))(t), g(t), s(t), g(t), m(t), y(t) if t > .45 else 0, b(t) if t > .8 else 0, 1, 0, lambda k: (d(k)[0] - np.array([0, 3 * (1 - e), 0]), d(k)[1] * e))
    return [Clip(r, 'idle', 4., True, lambda t, o: pose(o, .2 * wave(t, 4), 90 * t / 4, 1, 90 * t / 4)), Clip(r, 'light', 1.5, False, light), Clip(r, 'lit', 4., True, lit)]
if __name__ == '__main__':
    out = HERE + '/' + NAME; os.makedirs(out, exist_ok=True); M.save(out, [] if '--rest' in sys.argv else motion.make(M, clips(Rig(M))))
