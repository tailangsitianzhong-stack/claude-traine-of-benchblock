"""血冥の魂の防具4点と、全部着せた見本。使い方: python3 build_blood_soul.py [helmet chestplate leggings boots set ...]"""
from armorkit import *
IR = [(24, 20, 32), (47, 41, 57), (73, 66, 83), (102, 95, 113), (138, 130, 149), (184, 176, 194)]           # 冥鉄 (紫がかった黒鉄)
RC = [(48, 10, 30), (94, 18, 38), (150, 28, 44), (204, 46, 54), (238, 96, 88), (255, 186, 166)]             # 血晶 (赤い結晶)
PK = [(40, 18, 64), (84, 36, 112), (138, 60, 152), (194, 100, 198), (234, 162, 232), (255, 228, 255)]       # 血晶の紫がかった所
GD = [(82, 36, 28), (138, 72, 42), (192, 116, 60), (230, 166, 96), (253, 218, 152)]                         # 赤銅がかった金
CL = [(30, 9, 26), (62, 15, 36), (104, 24, 42), (150, 36, 50), (190, 58, 64)]                               # 赤い布
CP = [(24, 12, 36), (44, 21, 60), (68, 31, 82), (98, 44, 104), (134, 62, 124)]                              # 布の紫の陰
SO = [(112, 30, 190), (182, 72, 242), (232, 164, 255), (255, 246, 255)]                                     # 魂の光
HT = [(150, 18, 44), (232, 48, 74), (255, 136, 160), (255, 240, 240)]                                       # 心臓の光
FL = [(140, 18, 34), (226, 58, 40), (255, 150, 66), (255, 234, 166)]                                        # 炎
SIDES = ('north', 'south', 'east', 'west')
clip = lambda v, a=0., b=1.: max(a, min(b, v))
def glow(cs, v): return lit(ramp(cs, v))
def red(v, g=0.): c = mix(ramp(RC, v), ramp(PK, v), clip(g)); return lit(c) if v > 2.9 else c
def iron(base=1.9, carve=None):
    """冥鉄: 四角いまだらと、明るい上と左の縁。carve(q): 上に描くもの (色か None)"""
    def f(q):
        c = carve and carve(q)
        if c: return c
        v = base + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .95 + (rnd(q.i, q.j, q.n, 3) - .5) * .25 + side(q) * .85
        if min(q.w, q.h) > 2 and border(q) == 0: v += 1.1 if q.j == 0 or q.i == 0 else -.6
        return ramp(IR, v)
    return f
def gold(base=2.4):
    def f(q):
        e = min(q.w, q.h) > 1 and border(q) == 0; return ramp(GD, base + side(q) * .9 + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .8 + (rnd(q.i, q.j, q.n) - .5) * .25 + ((.75 if q.i == 0 or q.j == 0 else -.55) if e else 0))
    return f
def cry(base=2.2, g=(0., 0.), edge=3.8, tip=0.):
    """血晶: 斜めの大きな切子と、桃色に光る縁。g: 紫の混じりぐあい (上, 下), tip: 上ほど明るくする量"""
    def f(q):
        a, b = math.floor((q.i * .8 + q.j * .5) / 3.6 + rnd(q.n)), math.floor((q.i * .5 - q.j * .85) / 4.4 + rnd(q.n, 2)); r = rnd(a + 50, b + 50, q.n); u = q.j / max(1, q.h - 1) if q.face in SIDES else float(q.face == 'down')
        v = base + (r - .5) * 1.6 + side(q) * .75 + tip * (.5 - u) + (rnd(q.i, q.j, q.n) - .5) * .2 + (.6 if min(q.w, q.h) <= 2 else 0); h = g[0] + (g[1] - g[0]) * u + (rnd(a + 50, b + 50, q.n, 4) - .72) * .55
        if min(q.w, q.h) > 2 and border(q) == 0: v = max(v, edge - (.9 if q.face == 'down' or q.j == q.h - 1 else 0) - .6 * rnd(q.i // 2, q.j // 2, q.n))
        elif min(q.w, q.h) > 4 and rnd(q.i, q.j, q.n, 8) > .97: v = 4.4
        return red(v, h)
    return f
def trim(p, faces=SIDES, low=False):
    """金の縁取り。low: 下の縁だけ"""
    g = gold(2.6); return lambda q: g(q) if q.face in faces and ((q.j >= q.h - 2) if low else border(q) == 0) else p(q)
def cloth(cs=CL, base=1.9): return lambda q: ramp(cs, base + .7 * math.sin(q.x * 2.1 + .6) + (rnd(q.i, q.j // 4, q.n) - .5) * .7 - .4 * (q.face == 'north'))
def seg(x, y, P):
    """折れ線までの距離"""
    m = 99
    for (a, b), (c, d) in zip(P, P[1:]): t = clip(((x - a) * (c - a) + (y - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2)); m = min(m, math.hypot(x - a - t * (c - a), y - b - t * (d - b)))
    return m
def rhomb(c, W, H, col, rim=0):
    """縦長のひし形の宝石を切り抜きの板に描く。左上が明るく、右下が暗い4つの切子"""
    def f(q):
        if q.face not in ('north', 'south'): return None
        x, y = q.x - c[0], q.y - c[1]; d = (1 - abs(x) / (W / 2) - abs(y) / (H / 2)) * W / 2
        if d < 0: return None
        if d < rim: return ramp(GD, 2.8 + (.8 if y > 0 else -.6) + (.4 if d < .15 else 0) + (rnd(q.i // 2, q.j // 2) - .5) * .5)
        d -= rim
        return col(4.3) if d < .2 and y > 0 or 0 < x < .25 else col(2.7 + (.9 if y > 0 else -.6) + (.6 if x < 0 else -.4) + (rnd(q.i // 2, q.j // 2) - .5) * .3)
    f.holes = True; return f
def gem(M, b, name, c, W, H, t=1.0, col=red, bone=None, z=1):
    """金のひし形の枠と宝石。z: 1 = 正面向き, -1 = 後ろ向き, bone: 宝石だけを動かすボーン"""
    c = V(*c); s = W * .8 / math.sqrt(2); e = (H - W) * .4
    for n, y in (('u', e), ('d', -e))[:2 if e > .1 else 1]: o = c + V(0, y, .1 * z); M.put(b, f'{name}_{n}', o - V(s / 2, s / 2, t / 2), o + V(s / 2, s / 2, t / 2), gold(2.3), None, (0, 0, 45), o.tolist(), inflate=0 if n == 'u' else -.04)
    o = c - V(0, 0, (t / 2 + .1) * z); e = V(math.ceil(W * 2) / 4, math.ceil(H * 2) / 4, .25); M.C(bone or b, name + '_g', o - e, o + e, rhomb(c, W, H, col, .5), dens=4, inflate=0)
violet = lambda v: red(v, .85)
def blade(L, W, g=(.7, .1), base=2.3):
    """血晶の羽: 上の縁がまっすぐで、下の縁が斜めに切れてとがる刃の形"""
    def f(q):
        if q.face not in ('north', 'south'): return None
        c = f.c; u = (q.x - c[0]) / W + .5; t = (q.y - c[1]) / L + .5; e = min((u - max(0, .42 - 1.3 * t)) * W, (1 - u) * W, ((1 - t) * L - (1 - u) * W * 1.35) * .6)      # u: 1 が上の縁, t: 1 が先
        if e < 0: return None
        k = math.floor((q.i * .7 + q.j * .5) / 5 + rnd(q.n)); r = rnd(k, math.floor((q.i * .6 - q.j * .6) / 7) + 50, q.n); h = g[0] + (g[1] - g[0]) * t + (r - .6) * .4
        if e < .28: return red(4.4 if u > .5 else 3.6, h * .6)
        if abs(u - .52) * W < .2 and t > .1: return red(3.9, h * .6)
        if .45 < t < .8 and .56 < u < .9 and abs((t * L - u * W * .9) % 4.6 - 1) < .3: return red(4.5, h * .5)
        return red(base + (.55 if u > .52 else -.45) + (r - .5) * 1.1 + t * .5, h)
    f.holes = True; return f
def feather(M, b, name, p, d, L, W, out, g=(.7, .1)):
    p, d = V(*p), unit(d); f = blade(L, W, g); f.c = (p + d * L / 2).tolist(); M.bar(b, name, p, p + d * L, W, .5, f, out, dens=4)

def helmet(M):
    M.snap = True; H = 'head'; C = M.C; s = len(M.cubes); Y = (0, 0, 1)
    # 頬当て: 金の縁の血晶の板を階段形に組む
    C(H, 'cheek_u', (4.1, 25.0, -5.8), (5.7, 28.4, -4.7), trim(cry(2.0), ('north',))); C(H, 'cheek_m', (3.4, 22.6, -5.95), (5.8, 25.4, -4.8), trim(cry(2.1), ('north', 'east'))); C(H, 'cheek_d', (2.2, 21.2, -6.2), (3.7, 25.9, -5.0), trim(cry(2.3), ('north', 'west'))); C(H, 'cheek_t', (2.1, 20.6, -6.1), (3.2, 21.8, -5.1), gold(2.8))
    # 横の壁、金の縁、耳の羽、後ろの垂れ
    C(H, 'wall', (4.5, 24.4, -4.7), (5.5, 28.8, 5.0), iron(1.6)); C(H, 'wall_e', (4.6, 23.6, -4.9), (5.8, 24.7, 1.4), gold(2.4)); C(H, 'wall_v', (4.7, 24.4, -.2), (5.8, 28.2, .8), gold(2.3))
    M.bar(H, 'ear_a', (5.9, 25.4, 1.0), (6.1, 27.2, 3.0), 1.75, 1.0, cry(2.4), (1, 0, 0), None, ext=.2); M.bar(H, 'ear_b', (6.1, 26.8, 2.6), (6.9, 28.8, 5.4), 1.5, .9, cry(2.7, (.3, 0)), (1, 0, 0), None, ext=.2); M.bar(H, 'ear_c', (6.9, 28.5, 5.0), (7.6, 30.2, 7.2), 1.0, .75, cry(3.0, (.6, .2)), (1, 0, 0))
    a, e = V(5.0, 26.6, 4.4), V(6.2, 22.2, 6.2); O = (.5, .35, 1); d = unit(e - a); M.bar(H, 'flap', e, a, 3.4, 1.0, iron(1.8), O); M.bar(H, 'flap_e', e - d * .2, e + d * .6, 3.8, 1.4, gold(2.4), O)
    # 鉢巻き: 冥鉄の帯と、その下の金の縁
    C(H, 'band_s', (4.4, 28.4, -5.4), (6.0, 30.3, 5.4), iron(2.2)); C(H, 'band_f', (.6, 28.5, -6.0), (5.8, 30.2, -4.9), iron(2.4)); C(H, 'band_t', (.4, 27.6, -5.9), (5.6, 28.7, -4.8), gold(2.6)); C(H, 'band_c', (5.0, 27.9, -6.3), (6.2, 30.5, -4.8), iron(2.6))
    # 段のある大きな血晶の角
    HP = [V(4.4, 30.6, .2), V(7.4, 31.6, .2), V(9.2, 34.0, .2), V(9.6, 37.2, .2), V(8.7, 40.4, .1), V(7.4, 43.2, 0), V(6.9, 45.8, 0), V(7.2, 48.0, 0)]
    for k, (p, q, w, g) in enumerate(zip(HP, HP[1:], (4.25, 4.0, 3.75, 3.25, 2.75, 2.0, 1.0), (.5, .6, .5, .45, .35, .25, .1))): M.bar(H, f'horn_{k}', p, q, w, w, cry(1.7 + .22 * k, (.0, .35 - .05 * k), 3.6 + .1 * k), Y, None, ext=g)
    M.mirror(s)
    # 顔の暗がりと、浮かぶ魂の光
    def abyss(q):
        if q.face != 'north': return ramp(IR, .3)
        d = abs(q.x) + abs(q.y - 26.0); return glow(SO, .15) if d < 2.3 and rnd(q.i, q.j) > .35 else mix((8, 5, 14), (58, 22, 84), clip(1.1 - d / 4.2) + (rnd(q.i // 2, q.j // 2) - .5) * .2)
    C(H, 'abyss', (-4.5, 22.6, -5.2), (4.5, 29.0, -4.5), abyss, dens=4); M.bone('soul', H, (0, 26.0, -5.8)); c = V(0, 26.0, -5.7)
    for n, w, z, v in (('', 2.0, 0, .9), ('_c', 1.0, -.3, 2.9)): o = c + V(0, 0, z); M.put('soul', 'soul' + n, o - V(w / 2, w / 2, .25), o + V(w / 2, w / 2, .25), (lambda v: lambda q: glow(SO, v + .5 * (border(q) > 0) + (rnd(q.i, q.j) - .5) * .3))(v), None, (0, 0, 45), o.tolist())
    # 鉢と、まん中を通る血晶の帯、額の宝石
    C(H, 'shell', (-4.8, 29.8, -4.8), (4.8, 32.0, 5.1), iron(1.7)); C(H, 'dome', (-4.3, 31.8, -4.1), (4.3, 33.4, 4.5), iron(2.1)); C(H, 'back', (-4.6, 24.2, 4.6), (4.6, 30.0, 5.6), iron(1.7)); C(H, 'back_e', (-4.8, 23.4, 4.7), (4.8, 24.6, 6.0), gold(2.3))
    stripe = lambda q: gold(2.6)(q) if q.face in ('up', 'north', 'south') and q.i in (0, q.w - 1) else cry(2.5)(q)
    C(H, 'ridge', (-1.25, 32.8, -4.6), (1.25, 34.3, 5.0), stripe); C(H, 'ridge_f', (-1.25, 30.0, -5.8), (1.25, 33.8, -4.2), stripe); C(H, 'ridge_b', (-1.25, 25.2, 5.0), (1.25, 33.9, 6.1), stripe); gem(M, H, 'gem', (0, 29.6, -6.5), 3.6, 5.8, 1.1, lambda v: red(v, .45)); gem(M, H, 'gem_b', (0, 28.6, 6.3), 2.4, 3.6, .8, red, None, -1)
    # 頭の上に浮く血晶
    M.bone('crown_gem', H, (0, 40.0, 0)); c = V(0, 40.0, 0)
    facet = lambda q: red(3.1 + dict(up=.9, north=.7, west=.2, east=-.7, south=-.5, down=-1.2)[q.face] + (q.y - 40) * .22 + (rnd(q.i, q.j, q.n) - .5) * .3, .3 * (q.y < 39))
    for n, w, l in (('', 2.0, 1.5), ('_a', 1.5, 3.0), ('_b', 1.0, 4.5), ('_c', .5, 6.0)): M.put('crown_gem', 'crown' + n, c - V(w, l, w) / 2, c + V(w, l, w) / 2, facet, None, (0, 45, 0), c.tolist())

def chestplate(M):
    M.snap = True; B = 'body'; C = M.C; s = len(M.cubes); A = 'right_arm'; Z = (0, 0, -1); X = 18.0
    # 血晶の肋骨: 胸を抱く2節の爪
    for k, (y, w) in enumerate(((20.4, 1.0), (18.4, 1.0), (16.4, 1.0), (14.7, .75))): u = 1.9 + .3 * (k in (1, 2)); M.bar(B, f'rib_{k}', (5.1, y + .8, -3.5), (3.3, y - .3, -4.6), w, 1.1, cry(2.6, (.0, .15), 4.1), Z, None, ext=.25); M.bar(B, f'rib_{k}t', (3.4, y - .3, -4.6), (u, y + .3, -4.9), .75, .9, cry(3.0, (0, 0), 4.3), Z, None, ext=.15); C(B, f'rib_{k}s', (4.6, y + .2, -3.4), (5.5, y + 1.4, 2.6 - .3 * k), cry(2.1))
    M.bar(B, 'neck', (4.2, 23.6, -3.9), (.6, 21.6, -4.7), 1.3, 1.0, trim(cry(2.6), ('north',), True), Z, None, ext=.2)
    # 腰: 冥鉄の板と金の縁、留め具の横の飾り
    C(B, 'hip', (2.0, 12.2, -4.5), (5.4, 14.2, 4.0), iron(2.2)); C(B, 'hip_e', (1.9, 11.5, -4.6), (5.5, 12.5, 4.1), gold(2.4)); C(B, 'clip', (1.1, 10.8, -5.2), (2.1, 14.4, -4.0), gold(2.6))
    # 肩: 立つ半月の板、血晶の丸い肩、金の縁の3枚の重ね
    C(A, 'under', (4, 12, -2), (8, 24, 2), lambda q: ramp(IR, .5 + (rnd(q.i // 2, q.j // 2, q.n, F_(q)) - .5) * .7 + side(q) * .3), inflate=.25)
    C(A, 'arch', (5.5, 20.4, -4.2), (6.7, 25.2, 4.2), trim(cry(2.4), ('north', 'south', 'up'))); C(A, 'arch_t', (5.4, 25.0, -2.9), (6.8, 26.4, 2.9), gold(2.7))
    C(A, 'dome', (6.5, 20.6, -4.0), (10.9, 23.2, 4.0), cry(2.2)); C(A, 'dome_m', (6.6, 23.0, -3.2), (10.0, 24.6, 3.2), cry(2.6)); C(A, 'dome_t', (6.6, 24.4, -2.0), (8.8, 25.5, 2.0), cry(3.0)); C(A, 'rim', (6.4, 20.0, -4.4), (11.6, 20.8, 4.4), gold(2.6))
    for k, (x0, x1, y, z, p) in enumerate(((7.0, 11.4, 18.3, 4.0, cry(2.4)), (7.0, 11.0, 16.7, 3.7, iron(2.2)), (6.9, 10.5, 15.1, 3.4, cry(2.2)))): o = (8.5, y, 0); M.put(A, f'lame_{k}', (x0, y, -z), (x1, y + 1.6, z), p, None, (0, 0, -9), o); M.put(A, f'lame_{k}e', (x0, y - .3, -z - .2), (x1 + .3, y + .2, z + .2), gold(2.5), None, (0, 0, -9), o)
    gem(M, A, 'clasp', (6.2, 20.6, -4.8), 3.0, 3.2, 1.0)
    C(A, 'glove', (4, 12, -2), (8, 15.2, 2), iron(1.9), inflate=.5); C(A, 'guard', (7.9, 11.8, -1.6), (9.1, 15.0, 1.6), trim(cry(2.4), ('east',))); C(A, 'cuff', (3.4, 11.4, -2.8), (8.8, 12.3, 2.8), gold(2.4))
    # 翼: 冥鉄の骨 (背中から後ろへ出て、関節から外へ開く) と、5枚の血晶の羽
    W = 'right_wing'; M.bone(W, B, (2.2, 21.0, 4.6)); z = lambda x: 10.0 + .13 * (x - 5.8); P = lambda x, y, k=0.: V(x, y, z(x) + k); O = (.13, 0, -1); bone = lambda b=1.5: iron(b)
    for k, (p, q, w) in enumerate(((V(2.2, 20.4, 4.9), V(2.8, 23.6, 6.6), 2.0), (V(2.8, 23.4, 6.5), V(4.2, 27.0, 8.8), 1.75), (V(4.2, 26.6, 8.6), P(5.8, 31.0), 1.75))): M.bar(W, f'wb_{k}', p, q, w, w, bone(1.7), O, None, ext=.35)
    M.bar(W, 'wb_arm', P(4.9, 30.2), P(12.8, 38.2), 1.75, 1.5, bone(1.8), O); M.bar(W, 'wb_x', P(4.0, 32.0), P(7.2, 29.2), 1.5, 1.75, bone(1.9), O); M.bar(W, 'wb_n', P(5.2, 31.4), P(4.9, 34.4), 1.25, 1.25, bone(2.1), O); g = P(5.8, 31.0, -1.05); M.put(W, 'wgem_f', g - V(.8, .8, .3), g + V(.8, .8, .3), iron(2.7), None, (0, 0, 45), g.tolist()); g = g + V(0, 0, -.35); M.put(W, 'wgem', g - V(.5, .5, .25), g + V(.5, .5, .25), lambda q: glow(SO, (2.4, 3.0, 1.0, 1.6)[fac(q)]), None, (0, 0, 45), g.tolist())
    for k, (x, y, a, l, w, sh, g) in enumerate(((10.6, 36.2, 41, 12.5, 4.0, 0, (.55, .0)), (8.4, 33.4, 20, 13.0, 3.5, 5.6, (.6, .0)), (7.4, 31.4, 0, 11.5, 3.25, 5.0, (.7, .05)), (6.9, 30.0, -21, 10.0, 3.0, 4.2, (.8, .15)), (6.2, 28.8, -45, 8.5, 2.5, 3.2, (1., .45)))):
        d = V(cos(a), sin(a), .13 * cos(a)); h = .22 * (k % 2) + .1 * k; feather(M, W, f'plume_{k}', P(x, y, h), d, l, w, O, g)
        if sh: M.bar(W, f'quill_{k}', P(x, y, h) - unit(d) * 1.2, P(x, y, h) + unit(d) * sh, .9, .9, bone(1.7), O)
    C(B, 'nub', (1.6, 22.6, 4.0), (2.9, 26.0, 5.4), iron(2.2))
    M.mirror(s)
    # 胴: 心臓の光が割れ目からもれる
    crk = [[(.4, 18.6), (1.2, 19.4), (.9, 20.3), (2.2, 21.2)], [(.6, 17.6), (1.5, 17.3), (2.0, 17.9), (3.6, 17.2)], [(.3, 16.9), (1.0, 16.0), (.6, 15.1), (1.6, 14.4)], [(1.5, 17.3), (1.9, 16.2), (3.0, 15.6)], [(.5, 18.4), (2.2, 19.0), (3.8, 18.9)]]
    def torso(q):
        if q.face != 'north': return None
        x, y = abs(q.x) + (.12 if q.x > 0 else 0), q.y; r = math.hypot(x, (y - X) * .85); d = min(seg(x, y, P) for P in crk)
        if r < 1.5: return glow(HT, 3.0 - r * .9)
        if d < .16: return glow(HT, 2.2 - .28 * r)
        if d < .34 or r < 2.1 and rnd(q.i, q.j) > .3: return glow(HT, 1.1 - .2 * r)
        return mix(ramp(IR, .6 + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .8), (96, 10, 40), clip(.8 - r / 5))
    C(B, 'under', (-4, 12, -2), (4, 24, 2), lambda q: ramp(IR, .4 + (rnd(q.i // 2, q.j // 2, q.n, F_(q)) - .5) * .6), inflate=.27); C(B, 'chest', (-5.0, 13.6, -3.8), (5.0, 22.8, 3.4), iron(1.5, torso), dens=4)
    M.bone('heart', B, (0, X, -4.2)); c = V(0, X, -4.2)
    for n, w, a, v in (('', 2.0, 45, 2.0), ('_c', 1.5, 0, 3.0)): M.put('heart', 'heart' + n, c - V(w, w, 1 + .3 * (a == 0)) / 2, c + V(w, w, 1 + .3 * (a == 0)) / 2, (lambda v: lambda q: glow(HT, v - .5 * (border(q) == 0)))(v), None, (0, 0, a), c.tolist())
    M.hoop(B, 'collar', (0, 23.6, 0), 4.75, 4.25, 2.0, lambda a, y, kind, q: ramp(IR, 2.3 + (rnd(int(a) // 10, q.j // 2) - .5) * .8 + (1.1 if y > .6 or kind == 'cap' and q.d < .4 else -.5 if y < -.7 else 0)), 8, 1.0)
    o = V(0, 21.5, -5.0); M.C(B, 'chest_gem', o - V(1, 1.75, .5), o + V(1, 1.75, .5), rhomb(o, 2.0, 3.5, lambda v: red(v, .6)), dens=4); M.put(B, 'chest_gem_c', o - V(.5, .5, .3), o + V(.5, .5, .3), cry(2.6, (.5, .7)), None, (0, 0, 45), o.tolist())
    C(B, 'pend', (-1.25, 9.8, -4.9), (1.25, 13.0, -4.0), cry(2.4)); o = V(0, 9.8, -4.45); M.put(B, 'pend_t', o - V(.9, .9, .4), o + V(.9, .9, .4), cry(2.6), None, (0, 0, 45), o.tolist()); gem(M, B, 'buckle', (0, 13.8, -5.3), 3.4, 3.8, 1.0)
    # 裂けたマント: 外は赤、陰は紫
    def cape(q):
        if q.face not in ('north', 'south'): return None
        i = math.floor((q.x + 5) * 2); L_ = 2.6 + 2.8 * rnd(i // 2, 7) + 1.0 * rnd(i, 8) - 2.0 * (abs(q.x) > 3.9); return None if q.y < L_ else shade(q, i)
    def shade(q, i): v = 1.9 + .8 * math.sin(q.x * 2.1 + .6) + (rnd(i, q.j // 4) - .5) * .7 + (.9 if abs(q.x) > 4.3 else 0); return mix(ramp(CL, v), ramp(CP, v), clip((.85 if q.face == 'north' else .25) + (12 - q.y) / 22 - .5 * (abs(q.x) > 3.4)))
    cape.holes = True; M.bone('cape', B, (0, 12, 4.0)); M.put('cape', 'cape', (-5.0, .5, 4.3), (5.0, 12.5, 4.8), cape, None, (-12, 0, 0), (0, 12, 4.5)); M.bar(B, 'cape_u', (0, 12.0, 4.45), (0, 22.4, 3.7), 10.0, .5, lambda q: shade(q, q.i), (0, 0, 1))
    C(B, 'yoke', (-5.2, 21.2, 3.2), (5.2, 23.2, 4.7), trim(cry(2.0), ('south',))); gem(M, B, 'yoke', (0, 21.4, 5.1), 3.0, 4.2, 1.0, red, None, -1)

def leggings(M):
    M.snap = True; B = 'body'; C = M.C; s = len(M.cubes); A = 'right_leg'; X = 2.05; Z = (0, 0, -1)
    C(A, 'under', (-.1, 0, -2), (3.9, 11, 2), lambda q: ramp(IR, .5 + (rnd(q.i // 2, q.j // 2, q.n, F_(q)) - .5) * .7), inflate=.25)
    def skirt(q):
        if q.face in ('up', 'down'): return None
        i = q.i + 9 * F_(q); return None if q.y < 6.8 + 1.6 * rnd(i // 2, q.n, 7) else ramp(CP, 1.2 + .8 * math.sin(i * 1.1) + (rnd(i, q.j // 3) - .5) * .6 + side(q) * .4)
    skirt.holes = True; C(A, 'skirt', (-.1, 6.0, -3.0), (4.7, 10.6, 3.0), skirt)
    # すね: 血晶の柱と冥鉄の帯。上に長さの違う結晶
    C(A, 'shin', (.1, .05, -2.75), (4.4, 6.0, 2.75), cry(2.1, (0, .3))); C(A, 'band_u', (.05, 4.6, -3.2), (4.9, 6.1, 3.2), iron(2.2)); C(A, 'band_d', (.05, 1.2, -3.1), (4.7, 2.5, 3.1), iron(2.0)); gem(M, A, 'knee', (X + .1, 5.2, -3.7), 2.0, 3.6, .9)
    C(A, 'prism_a', (X - 1.3, 5.8, -3.1), (X + .3, 9.0, -1.6), cry(2.7, (0, .1), 4.4)); C(A, 'prism_b', (X + .4, 5.8, -3.0), (X + 2.2, 7.9, -.8), cry(2.5, (0, .1), 4.2)); C(A, 'prism_c', (3.1, 5.8, -.6), (4.6, 7.3, 2.2), cry(2.3, (0, .2)))
    # 腰の横の板: 金の段の縁と、下にのぞく結晶の刃
    O = (1, .32, 0); d = unit((.32, -1, 0)); a = V(4.9, 10.2, 0); t = lambda u, z=0: a + d * u + V(0, 0, z)
    def panel(q):
        if q.face not in ('north', 'south'): return gold(2.3)(q) if q.face in ('east', 'west') else None
        y = q.h - 1 - q.j; st = 2 * (abs(q.i - (q.w - 1) / 2) // 2); e = y - max(0, 3 - st)                      # まん中が長い段の縁
        if y < st * .5: return None
        return gold(2.7)(q) if y < st * .5 + 1.6 or q.i in (0, q.w - 1) else ramp(IR, 1.9 + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .9)
    panel.holes = True; M.bar(A, 'panel', t(4.6) + V(.5, 0, 0), t(-.2) + V(.5, 0, 0), 5.5, .75, panel, O); g = t(1.4) + V(1.05, .1, 0); M.put(A, 'panel_g', g - V(.25, .7, .7), g + V(.25, .7, .7), cry(2.8), None, euler(basis(d, O) @ rot((0, 90, 0)) @ rot((45, 0, 0))), g.tolist())
    for k, (z, u0, u1, w, v) in enumerate(((-1.7, 3.0, 7.0, 1.75, .1), (.3, 3.0, 8.6, 2.0, .9), (2.1, 3.0, 6.4, 1.5, .5))):
        p, q = t(u0, z), t(u1, z); M.bar(A, f'shard_{k}', q, p, w, .9, cry(2.5, (v * .4, v), 4.2), O); h = w / math.sqrt(2) / 2; M.put(A, f'shard_{k}t', q - V(.38, h, h), q + V(.38, h, h), cry(2.9, (v, v), 4.4), None, euler(basis(d, O) @ rot((0, 90, 0)) @ rot((45, 0, 0))), q.tolist())
    # 前と後ろの垂れ (冥鉄に金の縁)
    def strip(q):
        if q.face not in ('north', 'south'): return None
        x, y = abs(q.i - (q.w - 1) / 2), q.h - 1 - q.j; e = y - (q.w / 2 - x)
        return None if e < -1 else gold(2.6)(q) if e < 1 or q.i in (0, q.w - 1) else ramp(IR, 1.7 + (rnd(q.i // 2, q.j // 3, q.n) - .5) * .9)
    strip.holes = True; M.bar(A, 'strip_f', (3.8, 5.0, -4.2), (3.0, 10.0, -3.6), 2.0, .5, strip, Z); M.bar(A, 'strip_b', (2.0, 4.0, 4.3), (1.8, 10.0, 3.6), 3.5, .5, strip, (0, 0, 1))
    # 脚のまわりを走る紫の電気
    def arc(ph):
        def f(a, y, kind, q):
            if kind == 'cap': return None
            k = a / 24 + ph; n = int(k); m = ((n % 2) * 2 - 1) * (.35 + .5 * rnd(n % 15, ph)); m1 = (((n + 1) % 2) * 2 - 1) * (.35 + .5 * rnd((n + 1) % 15, ph)); e = abs(y - (m + (m1 - m) * (k - n))); return None if 150 < a < 210 or e > .36 else glow(SO, 3) if e < .17 else glow(SO, 1.2)
        return f
    b = 'right_arc'; M.bone(b, A, (X + .1, 3.5, 0)); M.hoop(b, 'arc', (X + .1, 3.5, 0), 3.75, 3.75, 2.0, arc(0), 8, .5)
    C(B, 'brk', (2.0, 9.3, -5.0), (3.0, 12.4, -3.9), iron(2.5)); M.bar(B, 'brk_d', (2.5, 9.6, -4.6), (.4, 8.2, -4.9), 1.1, .9, iron(2.3), Z, None, ext=.15)
    M.mirror(s)
    # 帯: 赤い革と金の縁
    def rim(q): return ramp(IR, .3 + .5 * rnd(q.i // 2, q.j // 2)) if q.face == 'up' and border(q) > 1 else gold(2.6)(q)
    C(B, 'belt_u', (-5.0, 11.7, -3.65), (5.0, 12.7, 3.65), rim); C(B, 'belt', (-4.8, 10.3, -3.4), (4.8, 11.9, 3.4), cloth(CL, 2.4)); C(B, 'belt_d', (-5.0, 9.5, -3.65), (5.0, 10.5, 3.65), gold(2.3)); C(B, 'rear', (-1.7, 9.7, 3.3), (1.7, 12.5, 4.1), trim(iron(2.2), ('south',)))
    gem(M, B, 'buckle', (0, 10.6, -4.6), 3.6, 4.6, 1.1)
    # 前垂れ: 赤い布に金の縁。脚を前へ振ると持ち上がる
    M.bone('tabard', B, (0, 12, 0))
    def tab(q):
        if q.face not in ('north', 'south'): return None
        x, y = abs(q.x), q.y; low = 2.6 + .95 * x
        if y < low: return None
        v = 6.9 + .9 * x
        if x > 1.55 or y - low < .65 or abs(y - v) < .4: return ramp(GD, 2.7 + (.6 if x > 1.8 else 0) + (rnd(q.i // 2, q.j // 2) - .5) * .7)
        return ramp(IR, 1.9 + (rnd(q.i // 2, q.j // 2) - .5) * .8) if y > v else ramp(CL, 2.6 + (rnd(q.i // 2, q.j // 3) - .5) * .8 + (.6 if x < .5 and y < 5.6 + x else 0))
    tab.holes = True; M.C('tabard', 'tabard', (-2.0, 2.5, -4.8), (2.0, 9.5, -4.3), tab, dens=4)

def boots(M):
    M.snap = True; C = M.C; s = len(M.cubes); A = 'right_leg'; X = 2.4; Z = (0, 0, -1)
    def cuff(q): return ramp(IR, .3 + .5 * rnd(q.i // 2, q.j // 2)) if q.face == 'up' and border(q) > 1 else cry(2.4)(q)
    C(A, 'shaft', (.05, 1.0, -3.25), (4.8, 5.0, 3.25), iron(1.6, lambda q: cry(2.0)(q) if q.face == 'north' and 2 < q.i < q.w - 3 else None)); C(A, 'ring', (.05, 4.4, -3.6), (5.2, 5.5, 3.6), iron(2.3)); C(A, 'cuff', (.05, 5.3, -3.9), (5.6, 7.4, 3.9), cuff)
    # 前の盾の形の血晶
    C(A, 'crest', (X - 1.5, 5.4, -4.9), (X + 1.5, 7.9, -3.6), lambda q: red(4.4 if q.j == 0 or q.i == 0 else (3.4 if q.x < X else 2.8) - .1 * q.j + (rnd(q.i // 2, q.j // 2) - .5) * .4) if q.face == 'north' else cry(2.7)(q)); o = V(X, 5.4, -4.3); M.put(A, 'crest_d', o - V(1.05, 1.05, .55), o + V(1.05, 1.05, .55), cry(2.6), None, (0, 0, 45), o.tolist()); C(A, 'tail', (X - .75, 3.0, -4.4), (X + .75, 4.8, -3.2), cry(2.7))
    # つま先の血晶、冥鉄の受け皿、甲をまたぐ板
    C(A, 'sole', (.05, 0, -7.6), (5.1, 1.3, -1.8), iron(2.4)); C(A, 'heel', (.05, 0, -2.0), (5.0, 1.4, 3.8), iron(2.0)); C(A, 'toe', (.4, 1.0, -7.1), (4.6, 2.9, -3.4), cry(2.4)); C(A, 'toe_t', (.8, 2.7, -6.5), (4.2, 3.4, -3.4), cry(2.9)); M.put(A, 'instep', (.1, 2.5, -5.2), (4.9, 3.9, -2.7), iron(2.4), None, (-20, 0, 0), (X, 3.2, -4.0)); M.bar(A, 'strap', (5.0, 1.0, -2.6), (5.0, 3.4, -4.2), 2.2, .8, iron(2.3), (1, 0, 0))
    # 外側の羽: 筒の上に大きく、かかとに小さく
    for n, P, W, g in (('w', (V(5.6, 5.6, .6), V(6.1, 7.6, 1.8), V(6.8, 9.8, 2.6), V(7.1, 11.6, 2.9)), (2.25, 1.75, 1.0), 0), ('v', (V(5.2, 1.6, 1.4), V(5.7, 3.4, 3.0), V(6.2, 5.2, 4.6), V(6.4, 6.4, 5.4)), (2.0, 1.5, .75), .5)):
        for k, (p, q, w) in enumerate(zip(P, P[1:], W)): M.bar(A, f'{n}ing_{k}', p, q, w, .9 - .1 * k, cry(2.4 + .3 * k, (g * (k + 1) * .6, g * k * .6), 4.1), (1, 0, 0), None, ext=.2)
    M.mirror(s)
    # 足元の炎の輪: 平たい輪と、立つ炎
    def ring(q):
        if q.face != 'up': return None
        a, b = (q.i + .5) / q.w - .5, (q.j + .5) / q.h - .5; r = math.hypot(a, b) * 2; t = math.degrees(math.atan2(b, a)) % 360; w = .5 + .5 * math.sin(math.radians(3 * t)); R0 = .80 + .02 * math.sin(math.radians(8 * t)); n = rnd(q.i // 2, q.j // 2, 3)
        if abs(r - R0) < .022 + .035 * w: return glow(FL, 3.0 - abs(r - R0) * 26 + (n - .5) * .5)
        if abs(r - R0) < .06 + .05 * w and n > .3: return glow(FL, .6 + n * .5)
        if abs(r - .60) < .025 and math.sin(math.radians(2 * t + 50)) > -.5: return glow(SO, .5 + n)
        return glow(FL, .4 + n * .5) if .45 < r < .99 and n > .95 else None
    ring.holes = True
    def flame(a, y, kind, q):
        if kind == 'cap': return None
        k = round(a / 45); x = (a - 45 * k) / 14; h = (.5 + 1.4 * rnd(k % 8, 5)) * (1 - min(1, abs(x + .25 * (y + 1)))) - (y + 1); return None if h < 0 else glow(FL, .5 + 2.2 * h + (rnd(int(a) // 3, q.j) - .5) * .5)
    for n, sx, y in (('right', 1, .06), ('left', -1, .14)): b = f'{n}_ring'; M.bone(b, f'{n}_leg', (2.5 * sx, y, -2.0)); M.put(b, b, V(2.5 * sx - 7.5, y - .03, -9.5), V(2.5 * sx + 7.5, y + .03, 5.5), ring, dens=4); M.hoop(b, f'{n}_flame', (2.5 * sx, y + 1, -2.0), 6.0, 6.0, 2.0, flame, 8, .5)

L = 6.
def floating(t):
    w = lambda k, ph=0: math.sin(2 * math.pi * (k * t / L + ph)); up = lambda v: np.array([0, v, 0.]); r = lambda x=0, y=0, z=0: rot((x, y, z)); u = 360 * t / L; big = lambda v: np.ones(3) * (1 + v)
    return dict(crown_gem=(r(y=u), up(.5 * w(2)), None), soul=(None, up(.2 * w(2)), big(.12 * w(3))), heart=(None, None, big(.10 * w(6) + .06 * w(12, .1))), right_wing=(r(y=-6 * w(2)), None, None), left_wing=(r(y=6 * w(2)), None, None), cape=(r(x=-2.5 + 2.5 * w(2)), None, None), tabard=(r(x=1.5 + 1.5 * w(2, .3)), None, None),
        right_arc=(r(y=2 * u), up(.6 * w(2)), None), left_arc=(r(y=-2 * u), up(.6 * w(2, .5)), None), right_ring=(r(y=-u), None, None), left_ring=(r(y=u), None, None))
def follow(right, left): return dict(tabard=max(0, right, left) * .9, cape=min(0, right, left) * .8)       # 脚の角度 (前へ振ると +) に合わせて、前垂れとマントを持ち上げる
RL = 'root.getChild("right_leg").xRot, root.getChild("left_leg").xRot'
JAVA = dict(helmet=[('crown_gem', 'head', dict(yRot='-rad(60 * s)', y='-.5F * w(s, 2, 0)')), ('soul', 'head', dict(y='-.2F * w(s, 2, 0)', scale='1 + .12F * w(s, 3, 0)'))],
    chestplate=[('heart', 'body', dict(scale='1 + .1F * w(s, 6, 0) + .06F * w(s, 12, .1F)')), ('right_wing', 'body', dict(yRot='rad(6 * w(s, 2, 0))')), ('left_wing', 'body', dict(yRot='-rad(6 * w(s, 2, 0))')), ('cape', 'body', dict(xRot=f'rad(2.5F - 2.5F * w(s, 2, 0)) + .8F * Math.max(0, Math.max({RL}))'))],
    leggings=[('tabard', 'body', dict(xRot=f'-rad(1.5F + 1.5F * w(s, 2, .3F)) + .9F * Math.min(0, Math.min({RL}))')), ('right_arc', 'right_leg', dict(yRot='-rad(120 * s)', y='-.6F * w(s, 2, 0)')), ('left_arc', 'left_leg', dict(yRot='rad(120 * s)', y='-.6F * w(s, 2, .5F)'))],
    boots=[('right_ring', 'right_leg', dict(yRot='rad(60 * s)')), ('left_ring', 'left_leg', dict(yRot='-rad(60 * s)'))])
K = Series('blood_soul', '血冥の魂シリーズ', (helmet, chestplate, leggings, boots), floating, L, JAVA, keep=('soul', 'heart'), follow=follow)
if __name__ == '__main__': K.main()
