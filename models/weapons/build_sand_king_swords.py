"""砂王の双剣。sand_king_sun (右手、金の太陽) と sand_king_wind (左手、石の翼)。
寸法は元の絵を剣の軸で起こした画面から写した (刃が +Y、斬る側が -X、鍔の芯が (0, 13.6))。絵の画素が剣の軸にそろっているので、階段状の輪郭は回さない箱だけで作る。
使い方: python3 build_sand_king_swords.py [名前]"""
import math, os, sys
import numpy as np
from itemgen import Item, hexc, ramp, rnd, rot
HERE = os.path.dirname(os.path.abspath(__file__)); R_ = lambda *h: [hexc(x) for x in h]; G = 4      # 塗りの細かさ (1マスに4ドット)
GO = R_('#4a2609', '#7f4a12', '#b57a1f', '#dba336', '#f2c95c', '#ffe99a')                          # 金
PG = R_('#6b3a08', '#97590f', '#bd7c1c', '#d39632', '#e6b048', '#ffd878')                          # 刃の中の濃い金
ED = R_('#c97a1a', '#e59a2c', '#f7bb48', '#ffd970', '#fff0a4', '#fffbdc')                          # 光る刃
NV = R_('#0f1638', '#1b2a63', '#28408a', '#3a5cae', '#6385cc'); BL = R_('#12266e', '#1c49b0', '#2f74dc', '#64a6f4', '#b4dcff')        # 紺の布 / 青い石
CO = R_('#6e3208', '#a9560f', '#d8831c', '#f4ad3c', '#ffd980')                                     # 房
SU = R_('#e8952a', '#ffc44c', '#ffe27c', '#fff3b8', '#fffef0')                                     # 太陽の石
ST = R_('#1f1a14', '#322a20', '#463b2d', '#5d503d', '#7d6d53', '#9d8a69')                          # 暗い石の刃
SA = R_('#4c3a22', '#7a6140', '#a1845a', '#bfa273', '#d8c092', '#efdfb8')                          # 砂岩
RU = R_('#6a3d1c', '#8c5527', '#ad7235', '#cd9549', '#efbf6c', '#ffe6a0')                          # 砂の刃 (中)
SE = R_('#e09a48', '#ffc870', '#ffe09a', '#fff2c8'); BR = R_('#1c130d', '#2e2118', '#443325', '#5a4631'); LE = R_('#47200f', '#6d3419', '#924a26', '#b4663a')
AM = R_('#7a4412', '#b87428', '#e2a444', '#ffd27a', '#fff0bc'); GLY = R_('#ffd873', '#fff2b0', '#fffce4')
n_ = lambda q, k=0: rnd(q.i, q.j, q.n, k) - .5
blob = lambda q, s, k=0: rnd(math.floor(q.x * s + 90), math.floor(q.y * s + 90), 5 + k) - .5       # 部品をまたいで続くむら
side = lambda q: dict(up=.6, down=-.9, west=-.45, east=-.45).get(q.face, 0)
front = lambda q: q.face in ('north', 'south')
lit = lambda q: 0 if not front(q) or min(q.w, q.h) < 3 else .8 if q.j == 0 else -.8 if q.j == q.h - 1 else .45 if q.i == 0 else -.45 if q.i == q.w - 1 else 0
def metal(C, v, a=.7): return lambda q: ramp(C, v + n_(q) * a + side(q) + lit(q))
# ---------------- 刃の輪郭 (y0, y1, x0, x1)。2本とも同じ形で、斬る側の縁だけが違う
PANEL = [(18, 22, -.75, 1.5), (22, 23, -1, 1.5), (23, 23.5, -1.5, 1.25), (23.5, 24, -1.75, .75), (24, 24.5, -2, .5), (24.5, 25.25, -2.5, .25), (25.25, 26, -2.5, -.25), (26, 31, -2.75, -.25), (31, 32.5, -2.5, 0), (32.5, 33.25, -2.25, .5), (33.25, 34, -2, .5), (34, 34.75, -1.75, 1),
         (34.75, 35.5, -1.25, 1.5), (35.5, 36.25, -1, 2.25), (36.25, 37, -.75, 3.25), (37, 37.5, -.25, 3.25), (37.5, 38, 0, 3.25), (38, 38.5, .5, 3.25), (38.5, 39, 1, 3.25), (39, 39.5, 1.5, 3.25), (39.5, 40, 2.25, 3.25)]
SPINE = [(18, 24, 1.25, 2.5), (24, 24.25, 1, 2), (24.25, 24.75, .5, 1.5), (24.75, 25.5, .25, 1.25), (25.5, 31, -.5, .75), (31, 32.5, -.25, 1), (32.5, 33.5, 0, 1.5), (33.5, 34.5, .5, 2), (34.5, 35, .75, 2.25), (35, 35.5, 1.25, 2.75), (35.5, 36.25, 2, 4.5), (36.25, 40, 3, 4.5), (40, 40.25, 2.25, 4.5)]
TIP = [(40, 40.5, 0, 4.75), (40.5, 41, .25, 4.75), (41, 41.5, .75, 4.75), (41.5, 42, 1.25, 4.75), (42, 42.5, 2.5, 4.75), (42.5, 43, 3.25, 4.75), (43, 43.5, 4, 4.75)]
LOW = [(18, 22, -2, -.5), (22, 22.5, -2.25, -.5), (22.5, 23, -2.75, -.75)]
SUNE = LOW + [(23, 26, -4.5, -1.25), (26, 29, -4.75, -2.5), (29, 31, -4.5, -2.5), (31, 33.5, -4.25, -1.75), (33.5, 36.25, -3.25, -.75), (36.25, 38.25, -2.25, 0), (38.25, 39, -1.5, .75), (39, 39.5, -1, 1.25), (39.5, 40, -.5, 2.5)] + TIP
WINE = LOW + [(23, 25, -4.5, -1.25), (25, 25.5, -4.25, -2.25), (25.5, 26.25, -3.75, -2.25), (26.25, 27.5, -5, -2.5), (27.5, 28, -4.5, -2.5), (28, 28.75, -3.75, -2.5), (28.75, 30.25, -5, -2.5), (30.25, 30.75, -4.25, -2.5), (30.75, 31.25, -3.5, -2.25), (31.25, 32.5, -4.75, -2), (32.5, 33, -4, -2), (33, 33.5, -3.25, -1.75), (33.5, 34.5, -4.25, -1.5),
         (34.5, 35, -3.5, -1), (35, 35.75, -2.5, -.75), (35.75, 36.75, -3.5, -.5), (36.75, 37.25, -2.5, 0), (37.25, 38, -1.5, .25), (38, 38.75, -2.25, .75), (38.75, 39.25, -1.75, 1.25), (39.25, 40, -.75, 2.5)] + TIP
# ---- 刃に彫った光る文字 (1文字 = 0.25マス)。(中心 x, 中心 y, 絵)
WAVE = '.##..#. #..##..|.##..#. #..##..|.##..#. #..##..'.replace(' ', '|')
SUN_G = [(.4, 20.4, '.##..##|#..##..|.......|.##..##|#..##..'), (.4, 22.4, '#..#..#|.#...#.|..###..|#.###.#|..###..|.#...#.|#..#..#'), (-.75, 24.4, '.##.|#..#|...#|.##.'), (-1.5, 26.5, '#..#..#|..###..|.#...#.|##...##|.#...#.|..###..|#..#..#'), (-1.5, 28.6, '.##...|.###..|..###.|..####|..#.#.|.##.##'), (-1.5, 30.7, '######|.....#|.###.#|#...#.|#...#.|.###..'),
         (-1.1, 32.7, '#.#.##|#.#.#.|#.###.|.##.#.|#.#.##'), (-.4, 34.7, '#.#.#.#|#.#.#.#|#.#.#.#|#.#.#.#|#.#.#.#'), (.75, 36.5, '..####.|.#....#|#..##.#|.#....#|..####.|.#..#..'), (2.1, 38.5, '..#..|..#.#|####.|..#..|.#.#.|#...#')]
WIN_G = [(.4, 20.5, WAVE), (.4, 22.8, '.####.|#....#|#.##.#|#.#..#|#.####|#.....|.#....'), (-.8, 24.7, '..##|.#..|..#.|##..'), (-1.5, 26.7, '######|#....#|#.##.#|#.#..#|#.####|#.....'), (-1.5, 28.7, '######|#....#|#.##.#|#.#..#|#.####|#.....'), (-1.5, 30.9, '.####.|#....#|#.##.#|#.#..#|..##.#|#...#.|.###..'),
         (-1, 32.9, '##..#|..##.|#...#'), (-.4, 34.7, '#######|#.....#|#.###.#|#.#.#.#|#.###.#|#.....#|#######'), (.9, 36.5, '.#..#..#|#..#..#.|.#..#..#|#..#..#.|.#..#..#'), (2.1, 38.4, '.####.|#....#|#.##.#|#.#..#|#.###.|#....#|.####.')]
class Blade:
    """刃の輪郭を 1/4 マスの升目で持ち、縁からの距離や文字を塗りで引けるようにする"""
    def __init__(self, edge, gl):
        cell = lambda T: {(i, j) for y0, y1, x0, x1 in T for j in range(round(y0 * G), round(y1 * G)) for i in range(round(x0 * G), round(x1 * G))}
        self.P, self.S = cell(PANEL), cell(SPINE); self.E = cell(edge); A = self.P | self.S | self.E; nb = lambda C: {(i + a, j + b) for i, j in C for a in (-1, 0, 1) for b in (-1, 0, 1)}
        rows = {}; [rows.setdefault(j, []).append(i) for i, j in A]; inside = {(i, j) for j, L in rows.items() for i in range(max(i for i, y in self.E if y == j) if any(y == j for _, y in self.E) else min(L), max(L)) if (i, j) not in A}      # 段の所のすき間 (あとで埋まる) は縁とみなさない
        out = nb(A) - A - inside; self.t1 = nb(out) & self.E; self.t2 = nb(self.t1) & self.E; self.r1 = nb((nb(self.S) - self.S) - self.E) & self.S; self.b1 = nb(nb(self.P) - self.P) & self.P; self.gl = set()
        for x, y, art in gl:
            L = art.split('|'); w = max(map(len, L)); i0, j0 = round(x * G - w / 2), round(y * G + len(L) / 2) - 1; self.gl |= {(i0 + i, j0 - j) for j, r in enumerate(L) for i, c in enumerate(r) if c == '#'}
        self.gl &= self.P - self.b1; self.halo = nb(self.gl) & self.P
    c = staticmethod(lambda q: (math.floor(q.x * G + 1e-6), math.floor(q.y * G + 1e-6)))
    def holes(self, M):
        from collections import Counter
        C = {(i, j) for c in M.cubes if c['name'].startswith(('edge', 'panel', 'spine')) for i in range(round(c['a'][0] * G), round(c['z'][0] * G)) for j in range(round(c['a'][1] * G), round(c['z'][1] * G))}; R = {}; [R.setdefault(j, []).append(i) for i, j in C]; print('刃のすき間', [(j / G, i / G) for j, L in R.items() for i in range(min(L), max(L)) if (i, j) not in C])
    def build(self, M, edge, pe, pp, ps, lights):
        def fill(T, inner):                                                                        # 段の所にできるすき間は、背の側の箱を刃の側へ伸ばして埋める
            o = []
            for y0, y1, x0, x1 in T:
                for j in range(round(y0 * G), round(y1 * G)):
                    row = {i for i, y in inner if y == j}; k = round(x0 * G)
                    while k - 1 not in row and k > round(x0 * G) - 8: k -= 1
                    x0 = min(x0, k / G) if k > round(x0 * G) - 8 else x0
                o.append((y0, y1, x0, x1))
            return o
        for nm, T, d, p, l in (('edge', edge, .7, pe, lights[0]), ('panel', fill(PANEL, self.E), 1.15, pp, lights[1]), ('spine', fill(SPINE, self.P | self.E), 1.6, ps, lights[2])):
            for k, (y0, y1, x0, x1) in enumerate(T): M.box(f'{nm}_{k}', ((x0 + x1) / 2, (y0 + y1) / 2, 0), (x1 - x0, y1 - y0, d), p, light=l)
        self.holes(M)
def B(M, n, x0, x1, y0, y1, d, p, mirror=True, **k): return M.box(n, ((x0 + x1) / 2, (y0 + y1) / 2, 0), (abs(x1 - x0), abs(y1 - y0), d), p, mirror=mirror, **k)

# ================ 金の太陽の剣
def sun():
    M = Item('sand_king_sun', tex=128, oy=-12.5, D=G); Z = Blade(SUNE, SUN_G); gold = metal(GO, 2.9); gd = metal(GO, 2.0); gl = metal(GO, 3.7); blue = metal(BL, 1.7, .9)
    def pe(q):
        c = Z.c(q)
        if not front(q): return ramp(ED, 3.6 + n_(q) * .8)
        return ramp(ED, 4.5 + n_(q) * .6 if c in Z.t1 else 3.5 + n_(q) if c in Z.t2 else 1.7 + blob(q, .9) * 1.6 + n_(q) * .7 + (.8 if q.y > 40 else 0))
    def pp(q):
        c = Z.c(q)
        if not front(q): return ramp(PG, 1.2 + n_(q) * .5)
        if c in Z.gl: return ramp(GLY, 1.3 + n_(q) * 1.2)
        return ramp(PG, .7 + n_(q) * .5 if c in Z.b1 else (3.0 if c in Z.halo else 2.5) + blob(q, .8) * .8 + n_(q) * .5)
    def ps(q):
        c = Z.c(q); return ramp(GO, 2.6 + n_(q) * .6 + side(q)) if not front(q) else ramp(GO, 4.3 + n_(q) * .5 if c in Z.r1 else 2.1 + blob(q, .7) * 1.1 + n_(q) * .5)
    M.group = 'blade'; Z.build(M, SUNE, pe, pp, ps, (13, 9, 3))
    M.group = 'guard'; C = (0, 13.6)
    B(M, 'collar_a', -2.3, -.9, 16, 18.4, 2.5, gold, False); B(M, 'collar_b', 1, 2.8, 16, 18.4, 2.5, gold, False); B(M, 'collar_lip_a', -2.4, -.9, 17.9, 18.5, 2.8, gl, False); B(M, 'collar_lip_b', 1, 2.9, 17.9, 18.5, 2.8, gl, False)
    for k, (w, y) in enumerate(((1.25, 17.9), (.85, 18.7), (.4, 19.5))): B(M, f'crest_{k}', -w, w, 16, y, 2.9 - .2 * k, metal(GO, 2.7 + k * .5), False)
    B(M, 'crest_gem', -.55, .55, 16.6, 17.75, 3.2, blue, False); B(M, 'crest_gem_top', -.3, .3, 17.7, 18.75, 3.1, metal(BL, 2.0, .9), False)
    M.box('disc', (*C, 0), (4.4, 4.4, 2.3), gd); M.box('disc_x', (*C, 0), (4.3, 4.3, 2.36), gd, rot=45)
    M.ring('rim', C, 2.95, 2.4, 12, 3.1, gl, start=15)
    for k in range(8): a = math.radians(45 * k); M.box(f'cell_{k}', (C[0] - math.sin(a) * 2.02, C[1] + math.cos(a) * 2.02, 0), (.72, .72, 2.75), blue, rot=(45 * k + 180) % 360 - 180 if k % 2 else 0)
    B(M, 'core_a', -1.25, 1.25, 12.0, 15.2, 2.9, gold, False); B(M, 'core_b', -1.6, 1.6, 12.4, 14.8, 2.85, gold, False)
    glow = lambda v: (lambda q: ramp(SU, v - (abs(q.lx) + abs(q.ly)) * .75 + n_(q) * .5) if front(q) else ramp(SU, 1 + n_(q)))
    B(M, 'sun_a', -.8, .8, 12.35, 14.85, 3.3, glow(3.4), False, light=15); B(M, 'sun_b', -1.2, 1.2, 12.8, 14.4, 3.35, glow(3.6), False, light=15); B(M, 'sun_c', -.6, .6, 13, 14.2, 3.7, glow(4.6), False, light=15)
    for k, (x0, x1, y0, y1, d) in enumerate(((2.6, 4.1, 12.5, 14.9, 1.9), (4.0, 5.2, 12.9, 14.6, 1.7), (5.1, 6.2, 13.2, 14.3, 1.5), (6.1, 6.9, 13.6, 14.7, 1.4), (6.8, 7.4, 14.1, 15.5, 1.3))): B(M, f'ray_{k}', x0, x1, y0, y1, d, gold)
    B(M, 'ray_gem', 2.9, 4.0, 13.1, 14.15, 2.3, blue); B(M, 'ray_gem_tip', 3.9, 4.9, 13.4, 13.9, 2.1, metal(BL, 2.1, .9))
    for s, nm in ((1, 'up'), (-1, 'low')):
        Y = lambda v: 13.6 + s * v
        for k, (x0, x1, a, b, d) in enumerate(((1.9, 3.0, 1.9, 3.1, 1.8), (2.9, 3.8, 2.3, 3.4, 1.6), (3.5, 4.1, 2.9, 3.9, 1.5), (3.7, 5.0, 3.4, 4.0, 1.4))): B(M, f'flare_{nm}_{k}', x0, x1, *sorted((Y(a), Y(b))), d, gold)
    B(M, 'guard_low', -1.7, 1.7, 10, 11.2, 2.6, gold, False)
    M.group = 'grip'
    def cloth(q):                                                                                 # 紺の布に、金の段々の斜め線
        if q.face in ('up', 'down'): return ramp(NV, 1)
        u = q.x if front(q) else q.z + 2.6; k = math.floor((u + 6) / .66); v = (q.y + k * .3) % 1.7; return ramp(GO, 3.6 + n_(q)) if v < .3 else ramp(NV, 1.9 + (rnd(k, math.floor(q.y / .55 + k), 8) - .5) * 1.7 + n_(q) * .4 - (.7 if v < .55 else 0))
    B(M, 'handle', -1.3, 1.3, 3.2, 10.2, 2.2, cloth, False, full=True); B(M, 'band', -1.5, 1.5, 6.9, 7.8, 2.6, gold, False); B(M, 'band_low', -1.7, 1.7, 2.3, 3.4, 2.9, gold, False)
    M.group = 'pommel'
    B(M, 'scarab', -1.0, 1.0, .2, 2.4, 1.7, gd, False); B(M, 'shell', .08, 1.0, .3, 2.0, 2.5, metal(GO, 3.2)); B(M, 'thorax', -.95, .95, -.3, .35, 2.2, gl, False); B(M, 'head', -.5, .5, -.8, -.25, 1.7, gold, False)
    for k, (x0, x1, y0, y1, d) in enumerate(((.9, 1.45, -.9, -.2, 1.4), (1.1, 1.6, -1.4, -.8, 1.2), (.6, 1.2, -1.75, -1.3, 1.1))): B(M, f'horn_{k}', x0, x1, y0, y1, d, gold)
    for k, (x0, x1, y0, y1, d) in enumerate(((.9, 2.2, .5, 1.6, 1.5), (1.4, 2.0, 1.5, 2.1, 1.2), (1.8, 2.6, -.4, .9, 1.4), (2.0, 2.5, -.9, -.3, 1.1), (2.5, 3.0, -.1, 1.0, 1.3), (2.6, 3.0, .9, 1.7, 1.1))): B(M, f'leg_{k}', x0, x1, y0, y1, d, gold)
    M.group = 'tassel'; cord = metal(CO, 1.6); fr = lambda q: ramp(CO, 2.6 + n_(q) * .7 + (rnd(q.i, q.n, 9) - .5) * 1.4 + side(q) * .5)
    for k, (p, q, z) in enumerate((((-1.3, 2.2), (-3.5, 5.6), .35), ((-1.4, 1.9), (-4.3, 3.4), -.35))):      # 手に持つと斬る側が下になるので、そちらへ垂れる
        p, q = np.array(p), np.array(q); u = (q - p) / np.linalg.norm(q - p); r = np.array([-u[1], u[0]]); M.seg(f'cord_{k}', p, q, .45, .45, cord, z=z); M.seg(f'knot_{k}', q - u * .1, q + u * .75, .95, .95, metal(BL, 1.2), z=z); M.seg(f'tuft_{k}', q + u * .7, q + u * 1.8, 1.15, 1.0, fr, z=z)
        for j, s in enumerate((-1, 0, 1)): M.seg(f'thread_{k}{j}', q + u * 1.7 + r * s * .36, q + u * (2.5 + .3 * (s == 0)) + r * s * .55, .36, .6, fr, z=z)
    return M

# ================ 石の翼の剣
def wind():
    M = Item('sand_king_wind', tex=128, oy=-12.5, D=G); Z = Blade(WINE, WIN_G); sand = metal(SA, 3.0, .8); sd = metal(SA, 1.9, .8); sl = metal(SA, 3.7, .7); stone = metal(ST, 2.6, .7); blue = metal(BL, 1.6, 1.1); amber = metal(AM, 2.0)
    def pe(q):
        c = Z.c(q)
        if not front(q): return ramp(SE, 1.4 + n_(q))
        return ramp(SE, 2.2 + n_(q) * .8 if c in Z.t1 else 1.1 + n_(q)) if c in Z.t2 and (c in Z.t1 or rnd(*c, 3) > .25) else ramp(RU, 1.6 + blob(q, .9) * 1.6 + n_(q) * 1.1 + (1.7 if rnd(*c, 11) > .93 else 0))
    def pp(q):
        c = Z.c(q)
        if not front(q): return ramp(ST, 1 + n_(q) * .5)
        if c in Z.gl: return ramp(GLY, .8 + n_(q) * 1.2)
        return ramp(ST, .5 + n_(q) * .5) if c in Z.b1 else ramp(RU, .9 + n_(q) * .7) if c in Z.halo else ramp(ST, 2.1 + blob(q, .8) * .9 + n_(q) * .5)
    def ps(q):
        c = Z.c(q); crack = front(q) and rnd(math.floor(q.y / 2.3), 7) > .5 and (q.y % 2.3) < .25
        return ramp(ST, 2.6 + n_(q) * .6 + side(q)) if not front(q) else ramp(ST, 4.1 + n_(q) * .6 if c in Z.r1 else .7 if crack else 2.3 + blob(q, .6) * 1.2 + n_(q) * .5)
    M.group = 'blade'; Z.build(M, WINE, pe, pp, ps, (12, 7, 0))
    M.group = 'guard'
    B(M, 'shield', -2.4, 2.4, 15.2, 18, 2.2, stone, False); B(M, 'shield_top', -1.6, 1.6, 17.9, 18.5, 2.15, stone, False); B(M, 'shield_side', 2.3, 2.9, 16.8, 18, 2.1, stone)
    M.seg('trim_top', (3.05, 17.85), (.0, 19.05), .5, 2.7, sd, mirror=True); B(M, 'trim_side', 2.75, 3.2, 16.7, 18.05, 2.7, sd); M.seg('trim_low', (3.05, 16.9), (1.6, 16.0), .45, 2.65, sd, mirror=True); B(M, 'key_a', 1.3, 2.4, 17.0, 17.3, 2.5, sd); B(M, 'key_b', 1.3, 1.6, 16.5, 17.3, 2.45, sd)
    B(M, 'gem_frame', -.85, .85, 16.6, 18.4, 2.95, sand, False); B(M, 'gem_frame_v', -.5, .5, 16.3, 18.75, 2.9, sand, False); B(M, 'gem', -.5, .5, 16.85, 18.2, 3.3, blue, False, light=5); B(M, 'gem_lit', -.25, .25, 16.65, 18.4, 3.25, metal(BL, 2.7), False, light=5)
    B(M, 'under', -1.9, 1.9, 11.2, 15.4, 2.0, stone, False)
    TP = [(1.9, 11.75), (2.8, 11.65), (3.7, 11.75), (4.7, 12.2), (5.75, 12.95), (6.5, 13.8), (7.0, 14.75), (7.2, 16.5)]; BS = [(1.8, 13.1), (2.45, 13.1), (3.1, 13.2), (3.65, 13.4), (4.1, 13.7), (4.5, 14.1), (4.7, 14.6), (4.8, 15.3)]        # 扇に開く羽
    for k, (b, t) in enumerate(zip(BS, TP)): M.seg(f'feather_{k}', b, t, .82, 1.35 + .16 * (k % 2), sand if k % 2 else sl, mirror=True)
    for k, (x, y) in enumerate(((1.7, 13.35), (2.4, 13.35), (3.05, 13.5), (3.6, 13.8), (4.05, 14.2), (4.5, 14.65))): M.box(f'lapis_{k}', (x, y, 0), (.72, .72, 2.0 + .06 * (k % 2)), metal(BL, 1.4 + .5 * (k % 2), 1.1), mirror=True)
    B(M, 'wing_plate', 1.2, 3.5, 13.95, 15.0, 1.9, amber); B(M, 'wing_rim', 1.2, 3.8, 14.95, 15.3, 2.2, sd); B(M, 'wing_rim_b', 3.45, 3.85, 14.3, 15.3, 2.25, sand); B(M, 'wing_cap', 3.75, 5.25, 15.05, 15.65, 2.1, sand); B(M, 'wing_line', 1.2, 3.1, 13.7, 14.0, 2.15, sand)
    B(M, 'wing_back', 1.2, 4.5, 13.3, 15.2, 1.5, stone)
    B(M, 'scarab', -1.15, 1.15, 11.9, 14.0, 2.3, sd, False); B(M, 'shell', .08, 1.1, 11.8, 13.8, 3.1, sl); B(M, 'thorax', -1.05, 1.05, 13.85, 14.75, 2.9, sand, False); B(M, 'head', -.65, .65, 14.7, 15.4, 2.5, sl, False)
    for k, (x, y) in enumerate(((1.0, 16.05), (1.35, 15.7), (1.6, 15.2), (1.55, 11.75), (1.2, 11.4))): M.box(f'bead_{k}', (x, y, 0), (.42, .42, 2.6), sl, rot=45, mirror=True)
    B(M, 'claw', 1.3, 1.75, 14.4, 15.1, 2.5, sand); B(M, 'collar', -1.8, 1.8, 10.2, 11.3, 2.8, sand, False)
    M.group = 'grip'; B(M, 'handle', -1.25, 1.25, 3.2, 10.3, 2.1, metal(BR, 1.5, 1.2), False, full=True)
    for k, (y, a) in enumerate(((9.1, 24), (7.75, -18), (7.0, 24), (5.75, -18), (4.3, 24))): M.box(f'strap_{k}', (0, y, 0), (2.9, .78, 2.4 + .08 * (k % 3)), metal(LE, 1.7 if a > 0 else 1.35, .9), rot=a)
    B(M, 'band_low', -1.75, 1.75, 2.2, 3.3, 2.9, sand, False)
    M.group = 'pommel'; B(M, 'block', -1.2, 1.2, .1, 2.3, 2.3, amber, False); B(M, 'block_low', -.85, .85, -.3, .15, 2.1, amber, False); B(M, 'eye', -.7, .7, .45, 1.75, 2.7, lambda q: ramp(AM, 3.6 - (abs(q.lx) + abs(q.ly)) * 1.3 + n_(q) * .9), False, light=8)
    for k, (b, t) in enumerate(zip([(1.3, 1.75), (1.4, 1.45), (1.5, 1.1), (1.6, .75), (1.5, .8)], [(2.35, 2.35), (3.05, 1.8), (3.4, 1.05), (3.5, .05), (3.0, -1.65)])): M.seg(f'plume_{k}', b, t, .72, 1.1 + .15 * (k % 2), sand if k % 2 else sl, mirror=True)
    return M
GRIP, TPS = 6.8, .56                                                                              # 握りの高さ、3人称の大きさ
def holds(M, left=False):
    """右手用と、刃の向き (斬る側が下) がそろう左手用。ゲームは左手で y と z の回転を反転するが形は反転しないので、左手は y に 180 足し z を反転しておく"""
    M.displays(y=GRIP, tp=TPS, fp=.4, ground=.42, fixed=.6, shelf=.45, gui=(12, 158, 45), tprot=(0, -90, 0))
    for s in ('thirdperson', 'firstperson'):
        d = M.display[s + '_righthand']; x, y, z = d['rotation']; M.display[s + '_lefthand'] = dict(rotation=[x, y + 180 if y <= 0 else y - 180, -z], translation=list(d['translation']), scale=list(d['scale']))
    for s in ('gui', 'fixed', 'on_shelf', 'ground'):                                              # 持ち物欄・額縁・棚・地面では、左の剣を左右反対に置く。2本を重ねて描くと X に交差する
        d = M.display[s]; (x, y, z), (a, b, c) = d['rotation'], d['translation']; M.display[s] = dict(rotation=[x, 180 - y, z], translation=[-a, b, round(c - .8, 2)], scale=d['scale']) if left else dict(d, translation=[a, b, round(c + .8, 2)])
if __name__ == '__main__':
    for n, f in (('sand_king_sun', sun), ('sand_king_wind', wind)):
        if len(sys.argv) < 2 or sys.argv[1] == n: M = f(); holds(M, f is wind); M.save(f'{HERE}/{n}')
