"""大晶の霊廟の防具4点と、全部着せた見本。使い方: python3 build_great_crystal.py [helmet chestplate leggings boots set ...]"""
from armorkit import *
ST = [(80, 74, 72), (130, 122, 112), (174, 166, 150), (210, 203, 184), (233, 228, 210), (249, 246, 234)]     # 古い石
MA = [(60, 58, 66), (104, 102, 112), (146, 145, 152), (184, 183, 187), (214, 213, 213), (240, 240, 238)]    # 灰色の大理石 (枠)
SL = [(22, 24, 34), (40, 44, 58), (60, 66, 84), (86, 93, 114), (118, 126, 146)]                             # 紺の石
CY = [(26, 58, 124), (42, 104, 180), (74, 160, 220), (130, 210, 242), (198, 242, 253), (244, 254, 255)]     # 結晶 (上の水色)
PU = [(46, 24, 104), (86, 46, 168), (136, 82, 216), (182, 132, 240), (226, 200, 253), (250, 242, 255)]      # 結晶 (下の紫)
CL = [(20, 12, 34), (38, 21, 58), (60, 33, 86), (92, 50, 116), (128, 74, 150)]                              # 紫の布
SIDES = ('north', 'south', 'east', 'west')
clip = lambda v, a=0., b=1.: max(a, min(b, v))
def hue(v, g): c = mix(ramp(CY, v), ramp(PU, v), clip(g)); return lit(c) if v > 1.5 else c
def crystal(y1, y0, base=2.2, edge=3.9):
    """結晶: 斜めの大きな切子、白く光る縁、四角いきらめき。y1 (水色) から y0 (紫) へ色が変わる"""
    def f(q):
        a, b = math.floor((q.i * .8 + q.j * .55) / 3.6 + rnd(q.n)), math.floor((q.i * .5 - q.j * .85) / 4.6 + rnd(q.n, 2)); r = rnd(a + 50, b + 50, q.n)
        v = base + (r - .5) * 1.7 + side(q) * .75 + (rnd(q.i, q.j, q.n) - .5) * .2; g = (y1 - q.y) / (y1 - y0) + (rnd(a + 50, b + 50, q.n, 4) - .5) * .5
        if min(q.w, q.h) > 2 and border(q) == 0: v = max(v, edge - (.8 if q.face == 'down' or q.j == q.h - 1 else 0) - .5 * rnd(q.i // 2, q.j // 2, q.n))
        elif min(q.w, q.h) > 4 and rnd(q.i, q.j, q.n, 8) > .97: v = 4.5
        return hue(v, g)
    return f
def rock(cs=ST, base=2.7, carve=None, inner=None, brick=0):
    """石: 四角いまだらと風化、明るい上と左の縁。carve(q): 彫り込み (0〜1 の暗さか、色か、None), brick: 石積みの目地"""
    def f(q):
        c = carve and carve(q)
        if isinstance(c, tuple): return c
        if q.face == inner: return ramp(SL, .5 + rnd(q.i // 2, q.j // 2, q.n) * .5)
        n2, n1 = rnd(q.i // 2, q.j // 2, q.n), rnd(q.i, q.j, q.n, 3); v = base + (n2 - .5) * 1.0 + (n1 - .5) * .3 + side(q) * .85
        if rnd(q.i // 3, q.j // 2, q.n, 9) < .10: v -= .7
        if c is not None and c is not False: return ramp(cs, v - 1.7 * c)
        if brick and q.face in SIDES:
            r = q.j // 4; e = q.j % 4 == 3 or (q.i + 4 * (r % 2)) % 8 == 7
            if e: return ramp(cs, v - .9)
        if min(q.w, q.h) > 2 and border(q) == 0: v += .8 if q.j == 0 or q.i == 0 else -.75
        return ramp(cs, v)
    return f
def slate(base=1.7): return rock(SL, base)
def gray(base=2.9, carve=None): return rock(MA, base, carve)
def under(q): return ramp(SL, 1.0 + (rnd(q.i // 2, q.j // 2, q.n, F_(q)) - .5) * .8 + side(q) * .3)
SPIRAL = ('#######', '......#', '#####.#', '#...#.#', '#.###.#', '#.....#', '#######'); KEY = ('#####.', '#...#.', '#.#.#.', '#.###.', '#.....')
def mask(rows, i, j, wrap=False): return 0 <= j < len(rows) and (wrap or 0 <= i < len(rows[0])) and rows[j][i % len(rows[0])] == '#'
def niche(a, y, w, h, step=.5):
    """段のある壁龕。a: 中心からの横, y: 床からの高さ。-1: 外, 0: ふち, 1: 中"""
    def inside(a, y, w, h): a = abs(a); return 0 <= y < h and a < w / 2 - (0 if y < h - 2 * step else step if y < h - step else 2 * step)
    return 1 if inside(a, y, w, h) else 0 if y >= 0 and inside(a, y, w + 1, h + .5) else -1
def hexd(a, b, W, H, k=1.): return min(W / 2 - abs(a), (H / 2 - abs(b) - k * abs(a)) / math.hypot(1, k))              # 縦長の六角の内側へどれだけ入っているか
def hexpaint(c, W, H, g0=0., g1=1., k=1., depth=.32, base=2.4, rim=True):
    """六角の宝石: まん中のテーブルと、まわりの切子。切り抜きの板に描く"""
    def f(q):
        if q.face not in ('north', 'south'): return None
        a, b = q.x - c[0], q.y - c[1]; d = hexd(a, b, W, H, k)
        if d < 0: return None
        t = W * depth; g = g0 + (g1 - g0) * clip(.5 - b / H + (rnd(q.i // 4, q.j // 4, q.n) - .5) * .3); u = abs(a) * k + abs(b) > H / 2 - k * W / 2 + (W / 2 - t) * k and abs(b) > H / 2 - k * W / 2 - .2      # 上下の斜めの切子か
        if abs(d - t) < .13 or rim and d < .2: return hue(4.2 - .4 * (b < 0), g)
        if d > t: return hue(base + .5 + (1.2 if a * .7 - b > .1 * H or H > 5 and abs(a * .7 - b + .16 * H) < .2 else 0) + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .3, g)
        return hue(base + (.9 if b > 0 else -.8) * u + (.35 if a > 0 else -.45) + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .3, g)
    f.holes = True; return f
def hexgem(M, b, name, c, W, H, g=(0., 1.), t=1., rim=.5, key=None):
    """灰色の枠に入った縦長の六角の宝石 (正面向き)"""
    c = V(*c); s = W / math.sqrt(2); e = H / 2 - W / 2; k = key or name; F = gray(3.0); M.C(b, name + '_f', c - V(W / 2, e, t / 2), c + V(W / 2, e, t / 2), F, inflate=.02)
    for n, y in (('u', e), ('d', -e)): o = c + V(0, y, 0); M.put(b, name + '_' + n, o - V(s / 2, s / 2, t / 2), o + V(s / 2, s / 2, t / 2), F, k + 'q', (0, 0, 45), o.tolist(), inflate=0 if n == 'u' else -.03)
    o = c - V(0, 0, t / 2 + .1); w, h = W - 2 * rim, H - 2.6 * rim; M.C(b, name + '_g', o - V(math.ceil(w * 2) / 4, math.ceil(h * 2) / 4, .1), o + V(math.ceil(w * 2) / 4, math.ceil(h * 2) / 4, .1), hexpaint(c, w, h, *g), dens=4, inflate=0)
def spire(M, b, name, p, w, h, a, tip, paint, turn=32, both=False):
    """とがった結晶: 四角い胴と、角を上に向けた立方体の先。p: 胴の底のまん中 (both なら結晶のまん中で、下もとがる)"""
    p = V(*p) - (V(0, h / 2, 0) if both else 0); M.put(b, name, p - V(w / 2, 0, w / 2), p + V(w / 2, h, w / 2), paint, None, (0, turn, 0), p.tolist())
    for n, y, d in (('_t', h, 1), ('_b', 0, -1))[:1 + both]: M.tip(b, name + n, p + V(0, y - .15 * d, 0), (0, d, 0), a, tip, None, (sin(turn), 0, cos(turn)))
def tipf(v, g): return lambda q: hue(v + dict(up=1.0, north=.5, east=0, west=-.3, south=-.5, down=-.8)[q.face] + (rnd(q.i, q.j, q.n) - .5) * .4 + (.5 if min(q.w, q.h) > 2 and border(q) == 0 else 0), g)
def chip(M, b, name, p, w, h, turn, tilt=0):
    """小さな結晶のかけら: 縦長の六角を切り抜いた板を十字に組む"""
    p = V(*p); n = len(M.cubes); f = hexpaint(p, w, h, 0, 1, depth=.3, base=2.9); f.holes = True
    for k in (0, 90): M.put(b, f'{name}_{k}', p - V(w / 2, h / 2, .1), p + V(w / 2, h / 2, .1), f, 'chip%g%g' % (w, h), (tilt, turn + k, 0), p.tolist(), dens=4)

def helmet(M):
    M.snap = True; H = 'head'; C = M.C; s = len(M.cubes); c0 = 28.6
    # 門: 柱、柱頭、二重のアーチ (右半分を作って写す)
    C(H, 'jamb', (3.4, 23.2, -6.3), (5.4, 28.8, -4.6), rock()); C(H, 'jamb_i', (2.3, 23.0, -5.9), (3.5, 26.6, -4.7), gray(3.0)); C(H, 'jamb_s', (2.8, 26.2, -5.8), (3.6, 28.7, -4.7), gray(2.7)); C(H, 'jamb_f', (4.4, 23.3, -6.8), (5.9, 24.8, -4.9), rock(base=2.9)); C(H, 'capital', (3.4, 28.0, -6.9), (6.0, 29.5, -4.9), rock(base=3.0))
    for n, r, w, z0, z1, f in (('arch', 4.6, 1.5, -6.6, -4.4, rock(base=2.9)), ('arci', 3.45, 1.0, -6.1, -4.6, gray(2.5))):
        P = [V(sin(a) * r, c0 + cos(a) * r, (z0 + z1) / 2) for a in (84, 53, 20)]
        for k, (p, q) in enumerate(zip(P, P[1:])): M.bar(H, f'{n}_{k}', p, q, z1 - z0, w, f, unit((p + q) / 2 - V(0, c0, (z0 + z1) / 2)), n, ext=.2)
    # 横の壁と、段のある入口
    def door(q):
        if q.face != 'east': return None
        n = niche(q.z - 1.8, q.y - 23.4, 2.0, 3.6); return ramp(SL, .4 + .5 * rnd(q.i, q.j)) if n == 1 else None
    C(H, 'wall', (4.5, 23.4, -4.7), (5.5, 31.3, 5.0), rock(base=2.5, carve=door, inner='west', brick=1)); C(H, 'door_l', (5.0, 26.9, .2), (6.0, 27.9, 3.4), gray(2.9)); C(H, 'door_f', (5.0, 23.4, -.1), (6.0, 26.4, .9), gray(2.7)); C(H, 'door_b', (5.0, 23.2, 2.7), (6.1, 27.0, 3.7), gray(2.8)); C(H, 'foot_b', (4.9, 23.1, 3.6), (6.4, 24.7, 5.8), rock(base=2.9))
    M.put(H, 'eave', (3.2, 31.0, -4.5), (5.9, 32.5, 4.9), rock(base=2.8), None, (0, 0, -32), (4.6, 31.8, 0)); C(H, 'pier', (3.9, 24.4, 4.7), (5.2, 31.0, 6.0), rock(base=2.6))
    # 角: 根元は紫、先は水色。石の受け金具
    Z = (.7, 0, 1); HP = [V(5.4, 30.3, 0), V(8.4, 31.2, 0), V(10.6, 33.6, 0), V(11.2, 36.8, .1), V(10.3, 39.9, .2), V(9.0, 42.5, .2), V(8.5, 45.0, .1), V(8.8, 47.0, 0)]
    for k, (p, q, w, e) in enumerate(zip(HP, HP[1:], (3.5, 3.5, 3.25, 2.75, 2.25, 1.75, 1.0), (.6, .65, .5, .4, .3, .2, .1))): M.bar(H, f'horn_{k}', p, q, w, w, crystal(42, 32, 2.3 + .12 * k), Z, None, ext=e)
    C(H, 'socket', (4.9, 28.6, -2.7), (6.2, 32.4, 2.7), gray(2.7)); M.bar(H, 'claw_f', (6.0, 28.9, -2.3), (7.6, 31.4, -2.5), 1.1, 1.1, gray(3.0), (0, 0, -1)); M.bar(H, 'claw_b', (6.0, 28.9, 2.3), (7.6, 31.4, 2.5), 1.1, 1.1, gray(2.8), (0, 0, 1))
    M.mirror(s)
    # 結晶の顔: まん中のひし形、割れ目の光、文字
    RU = (('##.', '.#.', '.##', '..#'), ('#.#', '##.', '#..', '#..'), ('###', '..#', '.#.', '.#.'), ('#..', '##.', '.#.', '###')); RP = ((-2.0, 30.6), (1.0, 30.9), (-2.4, 26.6), (1.6, 26.2))
    def visage(q):
        if q.face != 'north': return ramp(CY, 1.0)
        x, y = q.x, q.y - 28.1; a = abs(x); d = a / 2.1 + abs(y) / 1.9; g = .15 + (30 - q.y) / 6
        for (u, w), R in zip(RP, RU):
            if mask(R, math.floor((x - u) * 4), math.floor((w - q.y) * 4)): return hue(4.8, .2)
        if d < 1: return hue(4.4 if d > .84 else 1.5 + 1.2 * (1 - d) + (.4 if (x > 0) == (y > 0) else 0), .9)
        L = min(a if y > 0 else 9, abs(y - .55 * (a - 2.1)) if a > 2 else 9, abs(a - 1.2 - (-1.0 - y) * .35) if y < -.9 else 9)
        if L < .16: return hue(4.2, g)
        k = (x > 0, y > .55 * (a - 2.1) if a > 2 else y > 0); return hue(2.5 + (.5 if k[1] else -.2) + (.35 if k[0] else -.2) + (rnd(q.i // 3, q.j // 3) - .5) * .7, g + (rnd(q.i // 4, q.j // 4, 3) - .5) * .3)
    C(H, 'visage', (-3.5, 23.4, -5.5), (3.5, 32.4, -4.5), visage, dens=4); M.bone('eye', H, (0, 28.1, -5.6)); M.put('eye', 'eye', V(-.75, 27.35, -5.9), V(.75, 28.85, -5.3), lambda q: hue(5.0 - .9 * (border(q) == 0), .3), None, (0, 0, 45), (0, 28.1, -5.6))
    M.put(H, 'chin', V(-1, 23.0, -6.5), V(1, 26.0, -4.5), lambda q: hue((4.4 if q.i in (0, q.w - 1) else 3.0 if q.face in ('north', 'up') else 2.0) + (rnd(q.i, q.j // 2, q.n) - .5) * .6, .55 + (26 - q.y) / 5), None, (0, 45, 0), (0, 24.5, -5.5)); M.put(H, 'chin_t', V(-.5, 22.2, -6.0), V(.5, 23.2, -5.0), crystal(28, 23.4, 2.5), None, (0, 45, 0), (0, 22.7, -5.5))
    # 屋根、棟、要石、背面の壁龕
    C(H, 'crown', (-1.9, c0 + 3.7, -6.7), (1.9, c0 + 5.2, -4.4), rock(base=3.0)); C(H, 'roof', (-4.6, 31.0, -4.6), (4.6, 32.7, 5.0), rock(base=2.6)); C(H, 'ridge', (-2.0, 32.5, -4.5), (2.0, 34.0, 5.3), rock(base=2.9, brick=1)); hexgem(M, H, 'key', (0, 33.4, -6.9), 2.0, 3.4, (0., .5), 1.0, .4)
    def shrine(q):
        if q.face != 'south': return None
        n = niche(q.x, q.y - 24.4, 3.0, 5.5); return hue(2.6 + (1.3 if abs(q.x) < .3 else 0) + (rnd(q.i // 2, q.j // 2) - .5), (29.5 - q.y) / 4.5) if n == 1 else .75 if n == 0 else None
    C(H, 'back', (-4.4, 23.6, 4.4), (4.4, 31.2, 5.4), rock(base=2.5, carve=shrine, inner='north', brick=1)); C(H, 'sill', (-2.5, 23.4, 5.0), (2.5, 24.5, 6.0), gray(2.8))
    # 頭の上に浮く結晶
    M.bone('crown_gem', H, (0, 38.4, 0)); spire(M, 'crown_gem', 'crown_gem', (0, 38.4, 0), 2.0, 3.5, 1.35, tipf(3.3, .45), crystal(40, 36.6, 2.7), 0, True); M.bone('crown_shards', H, (0, 38.2, 0))
    for k, (a, r, y, w, h) in enumerate(((20, 3.8, 36.8, 1.5, 3.0), (75, 4.2, 39.6, 1.0, 2.0), (140, 3.8, 37.2, 1.0, 2.0), (195, 4.0, 39.2, 1.5, 3.0), (255, 3.9, 37.0, 1.0, 2.0), (315, 4.2, 39.8, 1.0, 2.0))): chip(M, 'crown_shards', f'chip_{k}', polar(a, r, y), w, h, -a, 10)

def chestplate(M):
    M.snap = True; B = 'body'; C = M.C; s = len(M.cubes)
    # 襟 (右半分)
    C(B, 'collar_s', (3.5, 22.4, -3.4), (4.8, 24.6, 3.6), rock(base=2.8, inner='west')); M.bar(B, 'yoke', (3.0, 23.2, -4.1), (3.7, 20.6, -4.6), 3.0, 1.1, rock(base=2.9, carve=lambda q: 1. if q.face == 'south' and mask(SPIRAL, q.i, q.j) else None), (0, .1, -1), None)
    C(B, 'hip', (4.2, 11.8, -4.2), (5.4, 14.4, -2.6), rock(base=3.0)); C(B, 'hip_b', (4.2, 11.8, 2.8), (5.4, 14.4, 4.4), rock(base=2.8)); C(B, 'pilaster', (2.6, 15.6, 3.45), (4.1, 22.7, 4.65), gray(2.7))
    # 肩: 斜めの大きな板、小さな社、その上の大結晶
    A = 'right_arm'; Z = (0, 0, -1); C(A, 'under', (4, 12, -2), (8, 24, 2), under, inflate=.25)
    C(A, 'fin', (5.6, 21.0, -4.0), (6.7, 27.4, 4.0), rock(base=2.8)); M.bar(A, 'fin_d', (6.1, 21.6, 0), (7.4, 19.4, 0), 8.5, 1.1, gray(2.9), (1, .6, 0)); C(A, 'ledge', (7.0, 18.6, -4.4), (11.4, 19.8, 4.4), gray(3.0))
    def shrine(q):
        if q.face not in SIDES: return None
        a = q.x - 8.7 if q.face in ('north', 'south') else q.z; n = min(((niche(a - o, q.y - 20.2, 1.5, 3.0), o) for o in ((0,) if q.face in ('north', 'south') else (-1.75, 1.75))), key=lambda t: -t[0])[0]
        return ramp(SL, .5 + .7 * rnd(q.i, q.j) + .5 * (q.y < 20.8)) if n == 1 else .75 if n == 0 else None
    C(A, 'shrine', (6.7, 19.7, -3.5), (10.7, 23.7, 3.5), rock(base=2.7, carve=shrine)); C(A, 'cornice', (6.5, 23.5, -4.25), (11.2, 24.7, 4.25), rock(base=3.1)); C(A, 'lamp', (6.9, 16.8, -3.3), (10.4, 18.7, 3.3), crystal(18.8, 15.5, 2.0)); C(A, 'lamp_r', (6.6, 16.1, -3.6), (10.7, 17.1, 3.6), gray(2.7))
    spire(M, A, 'spire', (8.9, 24.6, 0), 3.0, 3.4, 2.0, tipf(3.4, .05), crystal(29, 24.4, 2.6))
    C(A, 'cuff', (4, 12, -2), (8, 15.4, 2), crystal(15.4, 11.6, 2.1), inflate=.5); C(A, 'cuff_t', (3.4, 14.8, -2.8), (8.8, 16.0, 2.8), rock(base=2.9)); C(A, 'cuff_d', (3.4, 11.4, -2.7), (8.7, 12.4, 2.7), rock(base=2.7))
    M.mirror(s)
    # 胴: 渦の彫りのある石、紺の石の帯、雷文の腰石
    def spiral(q):
        if q.face in ('north', 'south'): a = abs(q.x) - 3.05; return .9 if mask(SPIRAL, math.floor((a + 1.0) * 2), math.floor((20.9 - q.y) * 2)) and 0 <= a + 1.0 < 3.5 and q.face == 'north' else None
        n = niche(q.z, q.y - 16.7, 2.5, 4.0) if q.face in ('east', 'west') else -1; return ramp(SL, .5 + .6 * rnd(q.i, q.j)) if n == 1 else .7 if n == 0 else None
    def alcove(q):
        if q.face != 'south': return spiral(q)
        n = niche(q.x, q.y - 16.9, 3.0, 5.0); return hue(2.5 + (1.4 if abs(q.x) < .3 else 0) + (rnd(q.i // 2, q.j // 2) - .5), (21.5 - q.y) / 4.5) if n == 1 else .75 if n == 0 else None
    C(B, 'under', (-4, 12, -2), (4, 24, 2), under, inflate=.27); C(B, 'chest', (-5.0, 16.4, -3.8), (5.0, 22.9, 3.5), rock(base=2.7, carve=alcove)); C(B, 'slab_a', (-4.6, 15.0, -3.4), (4.6, 16.6, 3.2), slate(2.0)); C(B, 'slab_b', (-4.4, 13.8, -3.1), (4.4, 15.2, 2.9), slate(1.6))
    C(B, 'belt', (-5.0, 11.8, -3.7), (5.0, 14.1, 3.8), rock(base=2.9, carve=lambda q: .9 if q.face in SIDES and 0 < q.i < q.w - 1 and mask(KEY, q.i - 1, q.j, True) else None)); C(B, 'collar_f', (-3.6, 22.4, -4.3), (3.6, 24.0, -3.1), rock(base=3.0, inner='south')); C(B, 'collar_b', (-4.2, 22.5, 3.0), (4.2, 25.4, 4.2), rock(base=2.8, inner='north'))
    # 胸の大きな六角の宝石
    X, W, U = 18.9, 2.6, 2.2; z = -5.3; P = [(W, -U), (W, U), (0, U + W), (-W, U), (-W, -U), (0, -U - W)]
    for k in range(6): p, q = (V(a, X + b, z) for a, b in (P[k], P[(k + 1) % 6])); M.bar(B, f'frame_{k}', p, q, 1.6 - .12 * (k % 2), 1.0, gray(3.2 if k in (1, 2, 3) else 2.8), (p + q) / 2 - V(0, X, z), None, ext=.35)
    C(B, 'bezel', (-2.5, X - 3.5, -4.9), (2.5, X + 3.5, -3.7), gray(1.6)); C(B, 'gem', (-2.5, X - 4.5, -5.35), (2.5, X + 4.5, -5.1), hexpaint((0, X), 4.8, 9.2, 0, 1, depth=.2, base=1.9, rim=False), dens=4)
    M.bone('heart', B, (0, X, -5.6)); C('heart', 'heart', (-1, X - 2, -5.85), (1, X + 2, -5.55), hexpaint((0, X), 2.0, 4.0, 0, .55, depth=.3, base=3.4), dens=4)
    # 宝石から下がる、段のついた飾り
    def pend(q):
        if q.face != 'north': return None
        a, y = abs(q.x), q.y; w = 1.3 if y > 12.4 else .8 if y > 11.4 else .3
        if y > 10.9 and a < w: return hue(2.7 + (rnd(q.i // 2, q.j // 2) - .5) * 1.2, (14.5 - y) / 3.5) if abs(y - 12.9 - a) > .36 else ramp(ST, 4.4)
    for n, w, a, b in (('', 2.1, 12.1, 15.2), ('_m', 1.5, 10.9, 12.3), ('_t', .75, 10.0, 11.1)): C(B, 'pend' + n, (-w, a, -5.5), (w, b, -4.38), gray(3.0, pend))
    # 裂けたマント。脚を後ろへ振ると持ち上がる
    def cape(q):
        if q.face not in ('north', 'south'): return None
        i = math.floor((q.x + 5) * 2); L = 3.2 + 2.6 * rnd(i // 2, 7) + .9 * rnd(i, 8) - 1.4 * (abs(q.x) > 3.4)
        return None if q.y < L else ramp(CL, 1.9 + .8 * math.sin(q.x * 2.1 + .6) + (rnd(i, q.j // 4) - .5) * .7 - .5 * (q.face == 'north') + (1.0 if abs(q.x) > 4.3 else 0) - .4 * (12 - q.y) / 9)
    cape.holes = True; M.bone('cape', B, (0, 12, 3.5)); M.put('cape', 'cape', (-5.0, 1.0, 4.3), (5.0, 12.0, 4.8), cape, None, (-12, 0, 0), (0, 12, 4.5))

def leggings(M):
    M.snap = True; B = 'body'; C = M.C; s = len(M.cubes); A = 'right_leg'; X = 2.05
    C(A, 'under', (-.1, 0, -2), (3.9, 12, 2), under, inflate=.25)
    def cloth(q):
        if q.face in ('up', 'down'): return None
        i = q.i + 9 * F_(q); return None if q.y < 7.7 + 1.5 * rnd(i // 2, q.n, 7) else ramp(CL, 1.6 + .8 * math.sin(i * 1.1) + (rnd(i, q.j // 3) - .5) * .6 + side(q) * .4)
    cloth.holes = True; C(A, 'cloth', (-.1, 6.5, -3.2), (4.7, 11.0, 3.2), cloth)
    # 腿とすねの結晶、石の帯、膝の宝石
    C(A, 'thigh', (.05, 6.9, -2.9), (4.5, 8.8, 2.9), crystal(9, 5.5, 2.5)); C(A, 'shin', (.05, .3, -2.6), (4.2, 6.7, 2.6), crystal(6.8, .8, 2.4)); C(A, 'band_u', (.05, 4.8, -3.1), (4.7, 6.1, 3.1), rock(base=2.9)); C(A, 'band_d', (.05, 1.2, -2.9), (4.5, 2.5, 2.9), rock(base=2.8)); hexgem(M, A, 'knee', (X + .1, 5.5, -3.6), 2.0, 3.6, (0., 1.), 1.0, .4)
    # 腰から下がる結晶: 横の大きな板、前と後ろの小さな飾り
    d = unit((.30, -1, 0)); o = (1, .3, 0); a = V(5.3, 10.2, 0); M.bar(A, 'link', a + V(-.2, .4, 0), a + d * 1.3, 1.5, 1.4, gray(2.9), o)
    e = a + d * 5.6; M.bar(A, 'tasset', a + d * .9, e, 3.0, 1.0, crystal(4.6, 9.4, 2.4), o); R = basis(d, o); M.put(A, 'tasset_t', e - V(.45, 1.05, 1.05), e + V(.45, 1.05, 1.05), crystal(14, 5.2, 2.3), None, euler(basis(d, o) @ rot((0, 90, 0)) @ rot((45, 0, 0))), e.tolist())
    for n, z in (('f', -3.75), ('b', 3.75)):
        c = V(3.6, 7.3, z); M.bar(A, 'loop_' + n, c + V(0, 1.4, 0), c + V(0, 3.0, -.2 * np.sign(z)), .75, .75, rock(base=2.9), (0, 0, np.sign(z))); gem = hexpaint(c, 1.2, 3.2, 0, 1, depth=.3, base=3.0)
        def drop(q, c=c, gem=gem):
            e = hexd(q.x - c[0], q.y - c[1], 2.0, 4.5) if q.face in ('north', 'south') else -1; return None if e < 0 else gem(q) or ramp(MA, 3.7 if q.x > c[0] else 2.9)
        drop.holes = True; C(A, 'drop_' + n, c - V(1, 2.25, .25), c + V(1, 2.25, .25), drop, dens=4)
    M.mirror(s)
    # 帯: 石の縁と紺の石。まん中に紫の宝石
    def rim(q):
        if q.face == 'up' and border(q) > 1: return ramp(SL, .5 + .6 * rnd(q.i // 2, q.j // 2))
        return rock(base=3.1)(q)
    C(B, 'belt_u', (-5.0, 11.6, -3.6), (5.0, 12.5, 3.6), rim); C(B, 'belt', (-4.7, 10.3, -3.3), (4.7, 11.8, 3.3), slate(1.9)); C(B, 'belt_d', (-5.0, 9.6, -3.6), (5.0, 10.5, 3.6), rock(base=2.9))
    for n, sx in (('r', 1), ('l', -1)):
        for m, z in (('f', -3.5), ('b', 3.5)):
            c = V(3.1 * sx, 11.0, z)
            def link(q, c=c): e = hexd(q.y - c[1], q.x - c[0], 1.5, 2.9); return ramp(MA, 3.8) if q.face in ('north', 'south') and 0 <= e < .4 else None
            link.holes = True; C(B, f'hex_{n}{m}', c - V(1.5, .75, .15), c + V(1.5, .75, .15), link, dens=4)
    hexgem(M, B, 'buckle', (0, 10.7, -4.2), 3.0, 5.2, (.75, 1.1), 1.2, .5); hexgem(M, B, 'rear', (0, 10.8, 3.85), 2.0, 3.4, (.75, 1.1), 1.0, .4); g = M.cubes[-1]; g['a'][2], g['z'][2] = 4.35, 4.55; g['origin'] = [0, 10.8, 4.45]
    # 前垂れ: 灰色の枠の長い結晶。脚を前へ振ると持ち上がる
    M.bone('tabard', B, (0, 12, 0)); T = 'tabard'; c = (0, 6.3)
    C(T, 'tab_f', (-1.5, 4.2, -4.3), (1.5, 9.8, -3.5), gray(3.0)); o = V(0, 4.2, -3.9); M.put(T, 'tab_t', o - V(1.05, 1.05, .35), o + V(1.05, 1.05, .35), gray(2.8), None, (0, 0, 45), o.tolist(), inflate=0); C(T, 'tab_g', (-1.0, 3.0, -4.55), (1.0, 9.5, -4.35), hexpaint((0, 6.4), 2.0, 6.6, 0, 1.1, depth=.26, base=2.5), dens=4)

def boots(M):
    M.snap = True; C = M.C; s = len(M.cubes); A = 'right_leg'; X = 2.4
    C(A, 'shaft', (.05, 1.0, -3.0), (4.8, 5.8, 3.1), crystal(5.6, 1.2, 2.4))
    def cuff(q):
        if q.face == 'up' and border(q) > 1: return ramp(SL, .5 + .6 * rnd(q.i // 2, q.j // 2))
        return rock(base=3.0)(q)
    C(A, 'cuff', (.05, 5.7, -3.7), (5.5, 7.2, 3.8), cuff); C(A, 'cuff_d', (.05, 5.1, -3.4), (5.1, 5.9, 3.4), gray(2.6)); hexgem(M, A, 'gem', (X + .1, 5.8, -4.3), 2.4, 4.0, (0., 1.), 1.1, .45); C(A, 'tail', (X - .4, 3.2, -4.5), (X + .6, 4.4, -3.7), gray(2.7))
    # つま先の結晶と石の受け皿、甲をまたぐ石の帯、かかとの斜めの板
    C(A, 'toe', (.3, .9, -7.1), (4.7, 2.7, -3.0), crystal(3.6, .7, 2.4)); C(A, 'toe_t', (.8, 2.5, -6.4), (4.2, 3.4, -3.0), crystal(3.8, .7, 2.9)); C(A, 'sole', (.05, 0, -7.6), (5.0, 1.3, -1.9), gray(3.0)); C(A, 'heel', (.05, 0, -2.0), (5.1, 1.2, 3.6), rock(base=2.7))
    C(A, 'strap', (.05, 2.4, -4.2), (4.9, 3.6, -2.8), rock(base=3.0)); M.bar(A, 'strap_s', (4.7, 3.3, -3.5), (5.3, .9, -2.6), 1.6, 1.0, rock(base=2.8), (1, .2, 0)); M.bar(A, 'brace', (5.1, .9, -.8), (5.1, 4.4, 2.6), 1.5, .9, gray(2.9), (1, 0, 0), ext=.2); C(A, 'spur', (.6, 1.0, 3.0), (4.4, 3.0, 4.0), rock(base=2.7))
    M.mirror(s)
    # 足元で回る光の輪 (平たい板)
    def swirl(q):
        if q.face != 'up': return None
        a, b = (q.i + .5) / q.w - .5, (q.j + .5) / q.h - .5; r = math.hypot(a, b) * 2; t = math.degrees(math.atan2(b, a)) % 360 / 360; w = .5 + .5 * math.sin(2 * math.pi * 2 * t)
        for R0, W, v, g in ((.86, .025 + .035 * w, 4.0, .15), (.70, .045 * (1 - w), 3.3, .6), (.55, .03 + .025 * w, 4.2, .75)):
            if abs(r - R0) < W: return hue(v + (rnd(q.i, q.j) - .5) * .5, g)
        return hue(3.6, rnd(q.i // 2, 3)) if .4 < r < .98 and rnd(q.i // 2, q.j // 2, 5) < .06 else None
    swirl.holes = True
    for n, sx, y in (('right', 1, .06), ('left', -1, .14)): b = f'{n}_swirl'; M.bone(b, f'{n}_leg', (2.5 * sx, y, -2.5)); M.put(b, b, V(2.5 * sx - 7.5, y - .03, -10), V(2.5 * sx + 7.5, y + .03, 5), swirl)

L = 6.
def floating(t):
    w = lambda k, ph=0: math.sin(2 * math.pi * (k * t / L + ph)); up = lambda v: np.array([0, v, 0.]); r = lambda x=0, y=0, z=0: rot((x, y, z)); u = 360 * t / L; big = lambda v: np.ones(3) * (1 + v)
    return dict(crown_gem=(r(y=u), up(.5 * w(2)), None), crown_shards=(r(y=-u), up(.35 * w(2, .4)), None), eye=(None, None, big(.10 * w(3))), heart=(None, None, big(.10 * w(3))), cape=(r(x=-2.5 + 2.5 * w(2)), None, None), tabard=(r(x=1.5 + 1.5 * w(2, .3)), None, None), right_swirl=(r(y=-u), None, None), left_swirl=(r(y=u), None, None))
def follow(right, left):
    """脚の角度 (度。前へ振ると +) に合わせて、前垂れとマントを持ち上げる"""
    return dict(tabard=max(0, right, left) * .9, cape=min(0, right, left) * .8)
# 同じ動きの Java の式。R, L: 脚の xRot (前へ振ると -)
RL = 'root.getChild("right_leg").xRot, root.getChild("left_leg").xRot'
JAVA = dict(helmet=[('crown_gem', 'head', dict(yRot='-rad(60 * s)', y='-.5F * w(s, 2, 0)')), ('crown_shards', 'head', dict(yRot='rad(60 * s)', y='-.35F * w(s, 2, .4F)')), ('eye', 'head', dict(scale='1 + .1F * w(s, 3, 0)'))],
    chestplate=[('heart', 'body', dict(scale='1 + .1F * w(s, 3, 0)')), ('cape', 'body', dict(xRot=f'rad(2.5F - 2.5F * w(s, 2, 0)) + .8F * Math.max(0, Math.max({RL}))'))],
    leggings=[('tabard', 'body', dict(xRot=f'-rad(1.5F + 1.5F * w(s, 2, .3F)) + .9F * Math.min(0, Math.min({RL}))'))],
    boots=[('right_swirl', 'right_leg', dict(yRot='rad(60 * s)')), ('left_swirl', 'left_leg', dict(yRot='-rad(60 * s)'))])
K = Series('great_crystal', '大晶の霊廟シリーズ', (helmet, chestplate, leggings, boots), floating, L, JAVA, keep=('eye', 'heart'), follow=follow)
if __name__ == '__main__': K.main()
