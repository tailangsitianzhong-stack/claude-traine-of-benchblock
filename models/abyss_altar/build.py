#!/usr/bin/env python3
"""深淵の祭台 abyss_altar: 深淵魂を注ぐ1ブロックの台。黒曜の台に白銀の縁、四隅に魂の灯り、中央に爪に抱かれた器。石と鎖の環が浮いている。
四方は同じ形なので、北側だけを作って 90 度ずつ回して並べる (絵も共有)。使い方: python3 build.py [--rest]"""
import math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE + '/..', HERE + '/../abyssal']
from bbgen import Model, rnd, mix
from palette import FL, SV, OB, at
NAME = 'abyss_altar'
M = Model(NAME, 128, 4, dict(up=1.05, north=1, south=1, east=.97, west=.97, down=.75), uvh=64)
glow = lambda v: (*at(FL, v), 1)
def grain(q, k=2): return rnd(q.i // k, q.j // k, q.n * 7 + len(q.face)) - .5
def edge(q): return .8 * (q.j == 0) + .35 * (q.i == 0) - .9 * (q.j == q.h - 1) - .5 * (q.i == q.w - 1)
def obs(v=2.6, a=.5, e=1.): return lambda q: at(OB, v + a * grain(q) + e * edge(q) * (min(q.w, q.h) > 3) + dict(up=.7, down=-1.2).get(q.face, 0) + (.55 if (q.i + q.j * 2 + q.n * 5) % 31 < 2 else 0))
def silver(v=3.2, e=1.): return lambda q: at(SV, v + e * edge(q) + (.8 if (q.i + q.j) % 11 in (3, 4) else 0) + .3 * grain(q) + dict(up=.5, down=-1.3).get(q.face, 0))
def trim(p, w=1, sides='tb', faces=('north', 'south', 'east', 'west'), v=3.4):
    def f(q):
        if q.face in faces and (('t' in sides and q.j < w) or ('b' in sides and q.h - 1 - q.j < w) or ('s' in sides and min(q.i, q.w - 1 - q.i) < w)): return at(SV, v + (.8 if q.j == 0 else -.6 if q.j == q.h - 1 else 0) + .7 * (rnd(q.i // 3, q.n, 5) - .5))
        return p(q)
    return f
def veins(p, k=5.5, th=.34, v=3.6, seed=0, faces=None):
    """黒曜の割れ目から漏れる光"""
    def f(q):
        if faces and q.face not in faces: return p(q)
        x, y = (q.i + 40 * len(q.face)) / 1., q.j / 1.; best = 9
        cx, cy = math.floor(x / (k * 2)), math.floor(y / (k * 2)); P = sorted((math.hypot(x - (a + rnd(a, b, seed)) * k * 2, y - (b + rnd(a, b, seed + 7)) * k * 2), a, b) for a in range(cx - 1, cx + 2) for b in range(cy - 1, cy + 2))
        d = P[1][0] - P[0][0]
        i, j = sorted((P[0][1:], P[1][1:]))
        if d < th * 4 and rnd(*i, *j, seed) < .42: return glow(v - d)
        return p(q)
    return f
def side(b, name, a, z, paint, rot=(0, 0, 0), origin=None, inflate=0.):
    n0 = len(M.cubes)
    for k, s in enumerate('nesw'): M.C(f'{b}_{s}', f'{name}_{s}', a, z, paint, rot, origin or M.bones[f'{b}_{s}']['origin'], inflate, mirror_of=n0 if k else None); M.cubes[-1]['same'] = True
def pair(b, name, a, z, paint, rot=(0, 0, 0), origin=None):
    """左右対称に2つ (四方で8つ)"""
    side(b, name, a, z, paint, rot, origin); m = lambda v: (-v[0], *v[1:]); o = origin or M.bones[f'{b}_n']['origin']; side(b, name + '_m', (-z[0], *a[1:]), (-a[0], *z[1:]), paint, (rot[0], -rot[1], -rot[2]), m(o))
def bones(n, par, o, rot=(0, 0, 0)):
    for s in 'nesw': M.bone(f'{n}_{s}', f'{par}_{s}', o, rot)
def tearp(cx, y0, w, h, seed=0, hi=5.6, lo=1.5):
    """しずく形の炎の絵"""
    def f(q):
        if q.face not in ('north', 'south'): return None
        u = (q.y - y0) / h; s = .25 * math.sin(u * 5 + seed) * u; x = (q.x - cx) / (w / 2) - s; r = math.sin(math.pi * min(1, u * 1.4 + .16)) if u < .24 else (max(0, 1 - (u - .24) / .76)) ** .7
        return None if not 0 <= u <= 1 or abs(x) > r * (1.05 - .25 * rnd(int(q.y * 4), seed)) else glow(max(lo, hi - 3.0 * u - 1.5 * abs(x) / max(.2, r)))
    return f
def flame(b, name, c, w, h, seed=0, **k):
    """十字に組んだ炎の板"""
    n0 = len(M.cubes)
    for j in range(2): M.C(b, f'{name}_{"ab"[j]}', (c[0] - w / 2, c[1], c[2] - .125), (c[0] + w / 2, c[1] + h, c[2] + .125), tearp(c[0], c[1], w, h, seed, **k), (0, 45 + 90 * j, 0), c, mirror_of=n0 if j else None); M.cubes[-1]['same'] = True
C, bone = M.C, M.bone
bone('root', None, (0, 0, 0))
for k, s in enumerate('nesw'): bone(f'side_{s}', 'root', (0, 0, 0), (0, (0, -90, 180, 90)[k], 0))
# ---- 土台
C('root', 'step_a', (-7.75, .03, -7.75), (7.75, 1.25, 7.75), trim(obs(2.2), 1, 't')); C('root', 'step_b', (-6.75, 1.25, -6.75), (6.75, 2.25, 6.75), veins(obs(2.7), 6, .3, 3.2, 3, ('north', 'south', 'east', 'west')))
pair('side', 'foot', (5.75, 0, -8), (7.9, 1.75, -5.9), silver(2.9)); # ---- 胴: 四方の壁龕に、泣く顔の浮き彫り
C('root', 'body', (-4.75, 2.1, -4.75), (4.75, 8, 4.75), veins(obs(1.7), 5, .4, 3.8, 11))
side('side', 'corner', (4.0, 2.15, -6.1), (6.1, 8.05, -4.0), trim(obs(3.0, .5), 1, 's')); side('side', 'corner_b', (3.75, 2.2, -6.35), (6.35, 3.1, -3.75), silver(3.0)); side('side', 'corner_c', (3.75, 7.0, -6.35), (6.35, 8.02, -3.75), silver(3.4))
MASK = ["..#######..", ".#########.", "###########", "#oo##.##oo#", "#ooo#.#ooo#", "##o.#.#.o##", "###.###.###", ".##+###+##.", ".##+###+##.", "..#+ooo+#..", "..#+ooo+#..", "...+#o#+...", "....###...."]
def mask(q):
    """泣く顔: 目と口がうつろに光り、涙の筋が流れる"""
    if q.face != 'north': return at(SV, 1.6 + .6 * (q.face == 'up'))
    c = MASK[min(12, q.j * 13 // q.h)][min(10, q.i * 11 // q.w)]
    return None if c == '.' and (q.j < 3 or q.j > 6) else dict(o=glow(4.6 - .2 * abs(q.j - 4)), zip=0).get(c) or (glow(3.2) if c == '+' else at(SV, 1.2) if c == '.' else at(SV, 3.9 - .16 * q.j + .5 * (q.i < 5) + .5 * grain(q, 1)))
side('side', 'mask', (-1.375, 3.4, -5.45), (1.375, 6.65, -4.95), mask)
side('side', 'hood', (-1.9, 3.0, -5.15), (1.9, 7.2, -4.7), obs(3.6))
for n, s in (('arch', 1), ('arch_m', -1)): side('side', n, (-1.15 if s < 0 else -1.15, 6.55, -5.75), (1.15, 7.2, -4.7), silver(3.4), (0, 0, -36 * s), (s * 1.05, 6.9, -5.2))
pair('side', 'pillar', (2.35, 2.9, -5.7), (3.1, 6.8, -4.9), silver(2.6)); pair('side', 'pil_b', (2.2, 2.18, -5.85), (3.25, 3.0, -4.75), silver(3.4)); side('side', 'key', (-.5, 7.0, -6.05), (.5, 7.95, -4.62), lambda q: glow(3.9 - .3 * (abs(q.i - 1.5) + abs(q.j - 1.5))) if q.face == 'north' and 0 < q.i < q.w - 1 and 0 < q.j < q.h - 1 else silver(3.8)(q))
# ---- 天板: 白銀の縁と、魂の輪の彫り
def top(q):
    if q.face == 'down': return at(OB, .8)
    if q.face != 'up': return trim(obs(2.9), 1, 'tb')(q)
    x, z = q.x, q.z; r = math.hypot(x, z); m = max(abs(x), abs(z)); a = math.degrees(math.atan2(x, z)) % 45
    if m > 7.0: return at(SV, 3.4 + (1. if m > 7.25 else -.8) + .6 * grain(q))
    if 5.95 < r < 6.2 or 4.55 < r < 4.75: return at(SV, 2.9 + .8 * grain(q))
    if 4.75 <= r <= 5.95:                                                       # 輪の中の文字
        i, j = int(a / 45 * 16), int((r - 4.75) / .24); return glow(3.1 + .8 * grain(q, 1)) if (i, j) in {(2, 1), (2, 2), (2, 3), (3, 3), (4, 2), (6, 1), (6, 3), (7, 1), (7, 2), (7, 3), (9, 2), (10, 1), (10, 2), (10, 3), (11, 1), (13, 1), (13, 2), (13, 3), (14, 2)} else at(OB, 1.3 + .4 * grain(q))
    if r < 4.55 and abs((math.degrees(math.atan2(x, z)) + 22.5) % 45 - 22.5) * math.pi / 180 * r < .16: return glow(2.6 + .4 * r / 4)
    return veins(obs(3.0, .8, 0), 5, .3, 3.2, 21)(q)
C('root', 'slab', (-7.5, 7.9, -7.5), (7.5, 9.25, 7.5), top); side('side', 'slab_c', (5.6, 7.65, -7.85), (7.85, 9.5, -5.6), silver(3.5)); side('side', 'slab_m', (-1.0, 7.75, -7.8), (1.0, 9.4, -6.9), lambda q: glow(4.4 - .5 * math.hypot(q.i - 3.5, q.j - 3)) if q.face == 'north' and abs(q.i - 3.5) + abs(q.j - 3) < 2.6 else silver(3.4)(q))
# ---- 四隅の魂の灯り: 白銀の受け皿と3本の爪、しずく形の火
side('side', 'lamp_s', (6.05, 9.45, -7.4), (7.4, 10.1, -6.05), obs(3.2)); side('side', 'lamp_d', (5.85, 10.0, -7.6), (7.6, 10.5, -5.85), silver(3.8))
for k, (a, b) in enumerate(((0, 0), (1, 0), (0, 1), (1, 1))): side('side', f'claw{k}', (5.85 + 1.4 * a, 10.4, -7.6 + 1.4 * b), (6.2 + 1.4 * a, 11.5, -7.25 + 1.4 * b), silver(4.0 - .4 * k))
bones('lamp', 'side', (6.725, 10.5, -6.725))
s0 = len(M.cubes)
for k, s in enumerate('nesw'): flame(f'lamp_{s}', f'lampf_{s}', (6.725, 10.45, -6.725), 1.5, 2.75, 1)
for c in M.cubes[s0 + 1:]: c['mirror_of'] = s0
# ---- 器: 黒曜の杯を、台から伸びる白銀の爪が抱く
C('root', 'dais_a', (-2.4, 9.2, -1.5), (2.4, 9.8, 1.5), silver(3.0)); C('root', 'dais_b', (-1.5, 9.18, -2.4), (1.5, 9.76, 2.4), silver(3.0)); C('root', 'neck', (-.75, 9.7, -.75), (.75, 10.6, .75), obs(3.4))
C('root', 'bowl_a', (-1.75, 10.4, -1.75), (1.75, 11.3, 1.75), veins(obs(3.0), 3, .5, 4, 5)); C('root', 'bowl_b', (-2.375, 11.0, -2.375), (2.375, 12.0, 2.375), lambda q: glow(4.9 - 1.0 * math.hypot(q.x, q.z) + 1.2 * math.sin(3 * math.atan2(q.x, q.z) + math.hypot(q.x, q.z) * 3) * .5) if q.face == 'up' else veins(obs(3.2), 3, .5, 4, 6)(q))
side('side', 'rim', (-2.0, 11.9, -2.8), (2.0, 12.6, -2.2), lambda q: glow(2.8) if q.face == 'south' else silver(3.7)(q)); side('side', 'rim_c', (1.85, 11.85, -2.68), (2.68, 12.75, -1.85), silver(4.2))
for k, (a, z, r) in enumerate((((-.3, 9.6, -3.5), (.3, 11.2, -2.9), -14), ((-.26, 10.9, -3.85), (.26, 12.6, -3.35), 10), ((-.2, 12.3, -3.7), (.2, 13.5, -3.3), 32))): side('side', f'grip{k}', a, z, silver(3.4 + .5 * k), (r, 0, 0), (0, a[1], (a[2] + z[2]) / 2))
bone('flame', 'root', (0, 11.9, 0)); flame('flame', 'soul', (0, 11.9, 0), 2.5, 3.5, 2)
# ---- 浮く環: 文字の刻まれた石と、鎖のつなぎ (4組)
bone('ring', 'root', (0, 14.9, 0)); RR = 6.1
RUN = (["#..", "##.", "#.#", ".##", "..#"], ["..#", "###", "#..", "###", "..#"], ["##.", "#..", "###", "..#", ".##"])
def stone(k):
    def f(q):
        i, j = q.i - (q.w - 3) // 2, q.j - (q.h - 5) // 2
        if q.face in ('north', 'south') and 0 <= i < 3 and 0 <= j < 5 and RUN[k][j][i] == '#': return glow(4.2)
        return trim(obs(3.4, .7), 1, 'tb')(q)
    return f
def link(q):
    if q.face in ('up', 'down'): return at(SV, 4)
    if q.face in ('east', 'west'): return at(SV, 2.6)
    return None if 1 <= q.i < q.w - 1 and 1 <= q.j < q.h - 1 or (q.i in (0, q.w - 1) and q.j in (0, q.h - 1)) else at(SV, 4.4 - 1.8 * (q.i + q.j) / (q.w + q.h))
def orbit(name, ang, y, half, paint, rx=0, key=None, r=RR):
    o = (0, 14.9 + y, 0); M.C('ring', name, (-half[0], o[1] - half[1], -r - half[2]), (half[0], o[1] + half[1], -r + half[2]), paint, (0, ang, 0) if not rx else (0, ang, rx), o if not rx else o); 
    if key is not None: 
        if key in orbit.d: M.cubes[-1].update(mirror_of=orbit.d[key], same=True)
        else: orbit.d[key] = len(M.cubes) - 1
orbit.d = {}
for g in range(4):
    a = 90 * g
    for k, (da, h, y) in enumerate(((-21, .85, .16), (0, 1.15, -.05), (21, .85, .2))): orbit(f'stone{g}_{k}', a + da, y, (1.02, h, .5), stone(k), 0, ('s', k))
    for k, da in enumerate((36, 45, 54)):                                      # 鎖: 1つおきに立てる
        b = f'link{g}_{k}'; R = math.radians(a + da); c = np.array([-math.sin(R) * RR, 14.95, -math.cos(R) * RR]); n0 = orbit.d.get('l'); C('ring', b, c - [.75, .5, .125], c + [.75, .5, .125], link, (90 if k % 2 else 0, a + da, 0), c, mirror_of=n0); M.cubes[-1]['same'] = True; orbit.d.setdefault('l', len(M.cubes) - 1)
    M.C('ring', f'spike{g}', (-.3, 15.8, -RR - .3), (.3, 16.8, -RR + .3), silver(4.0), (0, a, 0), (0, 14.9, 0)); 
    if g: M.cubes[-1].update(mirror_of=orbit.d['p'], same=True)
    else: orbit.d['p'] = len(M.cubes) - 1
# ---- 効果。普段は大きさ 0 で台の中に隠れている
bone('fx_flame', 'root', (0, 3, 0)); flame('fx_flame', 'big', (0, 3, 0), 4.5, 5.5, 4)
C('fx_flame', 'big_core', (-.75, 3.2, -.75), (.75, 4.7, .75), lambda q: glow(5 - .5 * abs(q.i - 2.5)), (0, 0, 0))
for k in range(6): bone(f'fx_soul_{k + 1}', 'root', (0, 4, 0)); s0 = len(M.cubes); flame(f'fx_soul_{k + 1}', f'fsoul{k + 1}', (.05 * k + .06, 4 + .02 * k, 0), 1.25, 2.25, 1); [c.update(mirror_of=M.first) for c in M.cubes[s0:]] if k else setattr(M, 'first', s0)
bone('fx_ring', 'root', (0, 5, 0))
def halo(q): r = math.hypot(q.x, q.z); return None if q.face not in ('up', 'down') or not (3.35 < r < 3.7 or 4.2 < r < 4.45 and (math.degrees(math.atan2(q.x, q.z)) % 30) < 19) else glow(4.4 if r < 4 else 3.2)
C('fx_ring', 'halo', (-4.5, 4.95, -4.5), (4.5, 5.05, 4.5), halo)
# ---- 動き
from bbanim import Rig, track
import motion
I = np.eye(3); ONE = np.ones(3)
def ry(a): a = math.radians(a); return np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
def rx(a): a = math.radians(a); return np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])
def rz(a): a = math.radians(a); return np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
class Clip:
    def __init__(self, rig, name, L, loop, fn): self.a = self; self.rig, self.name, self.L, self.loop, self.fn = rig, name, L, loop, fn; self.W0 = rig.world({})
    def __call__(self, t): o = {}; self.fn(t, o); return o
def pose(o, t, L, spin=0., dy=0., k=1., tilt=0., soul=1., lamp=1., big=0., halo=0., souls=None):
    w = lambda n, p=0.: math.sin(2 * math.pi * n * t / L + p) - math.sin(p) * 0
    o['ring'] = (ry(spin) @ rx(tilt * w(1)) @ rz(tilt * w(1, 1.57)) if tilt else ry(spin), np.array([0, dy, 0]), ONE * k)
    o['flame'] = (ry(6 * w(2)) @ rz(4 * w(1, 1.)), None, np.array([1 + .05 * w(3), 1 + .1 * w(2, .7), 1 + .05 * w(3)]) * soul if soul else ONE * 0)
    for j, s in enumerate('nesw'): o[f'lamp_{s}'] = (rx(5 * w(2, 1.6 * j)) @ rz(6 * w(1, 1.6 * j)), None, np.array([1, 1 + .13 * w(2, 1.6 * j + 1), 1]) * lamp)
    o['fx_flame'] = (ry(8 * w(1)), np.array([0, 8.7, 0]), np.array([1 + .05 * w(3, 1), 1 + .06 * w(4), 1 + .05 * w(3, 1)]) * big if big else ONE * 0)
    o['fx_ring'] = (ry(-spin * .5), np.array([0, 4.6, 0]), np.array([halo, 1, halo]) if halo else ONE * 0)
    for j in range(6): p = souls(j) if souls else None; o[f'fx_soul_{j + 1}'] = (ry(60 * j), p[0], ONE * p[1]) if p and p[1] > 0 else (I, np.zeros(3), ONE * 0)
S = lambda u: u * u * (3 - 2 * u); cl = lambda u: max(0., min(1., u))
K_IN, DY_IN, BIG = .7, -2.1, 1.0
def clips(r):
    num = lambda v: float(np.ravel(v)[0]); T = lambda *k: (lambda f: lambda t: num(f(t)))(track(*k))
    def around(t, L):
        """器のまわりを回りながら、しずくの魂が昇っては戻る"""
        def f(j): u = (t / L + j / 6) % 1; a = 2 * math.pi * (u + j / 6 * 0) + j * 0; R = 3.2 - .5 * math.sin(math.pi * u * 2); return np.array([R * math.cos(a), 9.6 + 1.1 * math.sin(2 * math.pi * u * 2) - .02 * j, R * math.sin(a)]), .72
        return f
    def lit(t, o): pose(o, t, 4., 90 * t / 4 * 2, DY_IN + .15 * math.sin(2 * math.pi * t / 4), K_IN, 0, 0, 1.25, BIG, .92 + .05 * math.sin(4 * math.pi * t / 4), around(t, 4.))
    sp, kk, dy, so, la, bg, ha = T((0, 0), (.9, 200, 'lin'), (1.5, 360 - 90 + 0)), T((0, 1), (.2, 1.06), (.85, K_IN - .05, 'hit'), (1.5, K_IN)), T((0, 0), (.2, .5), (.85, DY_IN - .1, 'hit'), (1.5, DY_IN)), T((0, 1), (.6, 1.15), (.8, .5), (.9, 0)), T((0, 1), (.5, .55), (.9, 1.45), (1.5, 1.25)), T((0, 0), (.8, 0), (1.0, BIG * 1.07), (1.5, BIG)), T((0, 0), (.8, 0), (1.05, 1.02), (1.5, .92))
    A1 = around(0, 4.)
    def light(t, o):
        def f(j):
            """環から剥がれた魂が、渦を巻いて器へ吸い込まれる → 炎の後、灯った時の並びで現れる"""
            t0 = .12 + .07 * j; u = (t - t0) / .55
            if 0 < u < 1: a = 2 * math.pi * j / 6 + 4.2 * S(u); R = 6.0 * (1 - u) ** 1.1 + .1; return np.array([R * math.cos(a), 10.4 - 2.2 * u ** 2 + 1.2 * math.sin(math.pi * u) - .02 * j, R * math.sin(a)]), min(1, u * 6, (1 - u) * 5) * .95
            if t > 1.02: v = S(cl((t - 1.02) / .48)); p, s = A1(j); return p * [v, 1, v] + [0, -1.2 * (1 - v), 0], s * v
        w = 1.5; e = cl((t - 1.2) / .3); pose(o, t, 1.5, sp(t), dy(t), kk(t), 0, so(t) if t < .9 else 0, la(t), bg(t) if t > .8 else 0, ha(t) if t > .8 else 0, f)
        if t >= 1.5 - 1e-6: lit(0, o)
        elif e:                                                                # 終わりの 0.3 秒で lit の始めの形へ寄せる
            z = {}; lit(0, z)
            for b in ('fx_flame', *(f'lamp_{s}' for s in 'nesw')): o[b] = (o[b][0] if e < .5 else z[b][0], o[b][1], o[b][2] * (1 - e) + z[b][2] * e)
    return [Clip(r, 'idle', 4., True, lambda t, o: pose(o, t, 4., 90 * t / 4, .3 * math.sin(2 * math.pi * t / 4), 1, 2.2)), Clip(r, 'light', 1.5, False, light), Clip(r, 'lit', 4., True, lit)]
if __name__ == '__main__':
    print('部品', len(M.cubes)); out = HERE + '/' + NAME; os.makedirs(out, exist_ok=True); M.save(out, [] if '--rest' in sys.argv else motion.make(M, clips(Rig(M))))
