"""大海の海王の防具4点と、全部着せた見本。使い方: python3 build_sea_king.py [helmet chestplate leggings boots set ...]"""
from armorkit import *
WA = [(14, 36, 80), (24, 72, 134), (44, 116, 182), (84, 168, 216), (146, 216, 238), (224, 248, 253)]        # 水・水の結晶
FO = [(88, 164, 204), (146, 206, 228), (202, 236, 244), (246, 254, 255)]                                    # 波の泡
AB = [(6, 12, 32), (11, 26, 60), (20, 52, 104), (38, 96, 160), (90, 178, 220)]                              # 深海の暗がり
AG = [(18, 98, 168), (40, 168, 220), (104, 228, 240), (216, 254, 252)]                                     # 水流の光
GD = [(92, 48, 24), (152, 90, 34), (208, 144, 54), (242, 194, 98), (255, 234, 166)]                         # 金
CR = [(92, 40, 38), (144, 72, 54), (186, 108, 72), (224, 154, 104)]                                         # サンゴの根元 (先は金)
SIDES = ('north', 'south', 'east', 'west')
clip = lambda v, a=0., b=1.: max(a, min(b, v))
def wat(v): c = ramp(WA, v); return lit(c) if v > 3.0 else c
def aqua(v): return lit(ramp(AG, v))
def water(base=2.2, up=.8, span=8, edge=3.9, foam=0):
    """水の結晶: 斜めの大きな切子に、四角いきらめき。先 (上) ほど明るい。foam: 上の縁に垂れる泡の長さ"""
    def f(q):
        if foam and q.face in SIDES and q.j < foam * (.35 + .9 * rnd(q.i // 2, q.n, 7)): return lit(ramp(FO, 2.7 - .5 * q.j / foam + (rnd(q.i, q.j, q.n) - .5) * .7))
        if foam and q.face == 'up': return lit(ramp(FO, 2.4 + (rnd(q.i // 2, q.j // 2, q.n) - .5) * 1.0))
        a, b = math.floor((q.i * .8 + q.j * .55) / 3.8 + rnd(q.n)), math.floor((q.i * .5 - q.j * .85) / 4.6 + rnd(q.n, 2)); r = rnd(a + 50, b + 50, q.n); g = 1 - q.j / max(1, min(q.h - 1, span * 2)) if q.face in SIDES else .7
        v = base + (r - .5) * 1.5 + side(q) * .8 + up * (g - .5) + (rnd(q.i, q.j, q.n) - .5) * .25
        if min(q.w, q.h) > 2 and border(q) == 0: v = max(v, edge - (.9 if q.face == 'down' or q.j == q.h - 1 else 0) - .6 * rnd(q.i // 2, q.j // 2, q.n))
        elif min(q.w, q.h) > 4 and rnd(q.i, q.j, q.n, 8) > .955: v = 4.4
        return wat(v)
    return f
def foamp(q):
    """砕ける波の泡: 上は白く、下ほど水色で、下の縁がぎざぎざに垂れる"""
    if q.face == 'down': return wat(3.2)
    y = q.j / max(1, q.h - 1) if q.face in SIDES else 0; n = rnd(q.i // 2, q.j // 2, q.n)
    if q.face in SIDES and q.h > 2 and q.j >= q.h - 1 - (q.h > 3) * (rnd(q.i, q.n, 3) > .5) and rnd(q.i, q.n, F_(q)) > .45: return wat(3.0 + n)
    return lit(ramp(FO, 2.7 + side(q) * .5 - 1.5 * y * y + (n - .5) * .9 - (.9 if rnd((q.i + q.j) // 2, (q.i - q.j) // 3, q.n, 9) > .82 else 0)))
def curlp(k, inner=()):
    """巻き上がる波の筋。k: 根元からの節の番号 (先ほど明るい), inner: 巻きの内側になる面"""
    def f(q):
        n = rnd(q.i, q.j // 3, q.n) - .5; u = (q.i + int(1.5 * math.sin(q.j * .55 + k))) % 4
        if q.face in inner: return wat(1.1 + .3 * k + (1.0 if u == 0 else 0) + n * .7)
        if q.face in SIDES: return wat(2.1 + .4 * k + (1.3 if u == 0 else -.2 if u == 2 else 0) + n * .8 + side(q) * .5)
        return wat(3.0 + n)
    return f
def gold(base=2.3):
    def f(q):
        e = min(q.w, q.h) > 1 and border(q) == 0; return ramp(GD, base + side(q) * .9 + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .9 + (rnd(q.i, q.j, q.n) - .5) * .3 + ((.75 if q.i == 0 or q.j == 0 else -.55) if e else 0))
    return f
def goldh(h):
    """輪の金"""
    return lambda a, y, kind, q: ramp(GD, 2.4 + ((.4 if q.d < .3 else -.9 if q.d > q.t - .3 else .1) if kind == 'cap' else .7 if y > h / 2 - .3 else -.7 if y < .3 - h / 2 else 0) + (rnd(int(a) // 9, q.j // 2) - .5) * .9)
def coral(t0, t1):
    """サンゴ: 赤茶の根元から金の先へ。t0, t1: この節の下と上での金の割合"""
    def f(q):
        t = t1 + (t0 - t1) * (q.j / max(1, q.h - 1) if q.face in SIDES else 0 if q.face == 'up' else 1) + (rnd(q.i, q.j // 2, q.n) - .5) * .25; v = side(q) * .8 + (rnd(q.i, q.j, q.n) - .5) * 1.0; return mix(ramp(CR, 1.8 + v), ramp(GD, 2.5 + v), clip(t))
    return f
def framed(p, w=2):
    """金の縁取りのある水の板 (縁の太さ w ドット)"""
    g = gold(2.4); return lambda q: g(q) if q.face not in ('north', 'south', 'east', 'west') or border(q) < min(w, max(1, min(q.w, q.h) // 3)) else p(q)
def gemw(q): f = tri(q); return wat((3.2, 4.2, 2.0, 2.6)[f] + (rnd(q.i, q.j, q.n) - .5) * .4 + (.5 if border(q) == 0 and f < 2 and min(q.w, q.h) > 3 else 0))
def orbp(c, d, glow=1.):
    """水の玉: 左上の白いきらめきと、右下の青緑の光"""
    c = V(*c); H, G = unit((.55, .6, -.75)), unit((-.35, -.3, -.9))
    def f(q):
        p = unit(V(q.x, q.y, q.z) - c); h, g = p @ H, p @ G
        if h > .94: return lit((250, 255, 255))
        if g > .80: return aqua(1.6 + 6 * glow * (g - .80) + (rnd(q.i, q.j, q.n) - .5) * .3)
        return wat(2.0 + 1.3 * h + 1.1 * max(0, g) + (.9 if p[2] > -.45 and p[2] < .2 else 0) + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .5)
    return f
def ball(M, b, name, c, d, paint=None):
    """丸い水の玉。箱を3つ (大きいものは4つ) 重ねて角を落とす"""
    c = V(*c); s = round(d * .7 * 2) / 2; P = paint or orbp(c, d); k = 4 if d < 2.6 else 2
    for i in range(3): e = V(s, s, s) / 2; e[i] = d / 2; M.C(b, f'{name}_{"xyz"[i]}', c - e, c + e, P, dens=k)
    if d > 2.6: e = V(1, 1, 1) * round((d + s) / 2 * 2) / 4; M.C(b, name + '_c', c - e, c + e, P, dens=k)
def bubble(M, b, name, c, w=.75): M.put(b, name, V(*c) - w / 2, V(*c) + w / 2, lambda q: lit((246, 254, 255)) if q.i + q.j == 0 and q.face in ('north', 'up', 'west') else wat(2.9 + (.8 if border(q) == 0 and q.w > 2 else 0) + .5 * rnd(q.i, q.j) + side(q) * .5), 'bb%g' % w, (35, 45, 0), list(c))
def drop(M, b, name, c, w, h, turn=45):
    """しずく: しずく形に切り抜いた板を十字に組む"""
    c = V(*c); r = w / 2; y0 = -h / 2 + r
    def f(q):
        if q.face not in ('north', 'south'): return None
        x, y = q.x - c[0], q.y - c[1]; m = math.sqrt(max(0, r * r - (y - y0) ** 2)) if y < y0 else r * max(0, 1 - (y - y0) / (h - r)) ** .8; d = max(m, .2 if y < h / 2 else 0) - abs(x)
        if d < 0: return None
        return lit((246, 254, 255)) if abs(x - r * .35) < .14 and abs(y - y0 - .1) < h * .13 else wat(4.6 if y > h * .15 else 3.1 if x < 0 and y < y0 else 3.9) if d > .25 else wat(2.3 if x < 0 else 3.3)
    f.holes = True
    for k in (0, 90): M.put(b, f'{name}_{k}', c - V(w / 2, h / 2, .1), c + V(w / 2, h / 2, .1), f, 'dr%g%g' % (w, h), (0, turn + k, 0), c.tolist(), dens=4)
def branch(M, b, name, pts, w=1.0, t=(0., 1.), end=.6, twigs=()):
    """サンゴの枝。twigs: [(何番目の点から, 先への向き (長さこみ))]"""
    n = len(pts) - 1; g = lambda i: t[0] + (t[1] - t[0]) * i / n
    for i, (p, q) in enumerate(zip(pts, pts[1:])): s = max(.5, round(w * (1 + (end - 1) * i / max(1, n - 1)) * 4) / 4); M.bar(b, f'{name}_{i}', p, q, s, s, coral(g(i), g(i + 1)), None, None, ext=s * .22)
    for k, (i, d) in enumerate(twigs): p = V(*pts[i]); s = max(.5, round(w * .7 * 4) / 4); M.bar(b, f'{name}_t{k}', p, p + V(*d), s, s, coral(g(i), min(1, g(i) + .7)), None, None)
def trident(M, b, name, p, up, right, L, W, g=gold(2.7), w=1.0, prong=1.):
    """三叉の穂。p: 分かれ目, up: 穂先の向き, right: 横の向き, L: まん中の長さ, W: 左右の開き"""
    p, u, r = V(*p), unit(up), unit(right); o = np.cross(r, u); at = lambda x, y: p + r * x + u * y
    M.bar(b, name + '_c', at(0, -.4), at(0, L * .72), w, w * .8, g, o, name); a = round(w * 2 * 2) / 2; R = basis(u, o); c = at(0, L * .74); M.put(b, name + '_h', c - V(a, a, w * .5) / 2, c + V(a, a, w * .5) / 2, g, None, euler(R @ rot((0, 0, 45))), c.tolist()); M.bar(b, name + '_p', at(0, L * .8), at(0, L), .5, .5, gold(3.3), o, None)
    for n, s in (('r', 1), ('l', -1)):
        M.bar(b, f'{name}_{n}0', at(0, .1), at(s * W, L * .22), w * .8, w * .8, g, o, None, ext=.15); M.bar(b, f'{name}_{n}1', at(s * W, L * .18), at(s * W * .86, L * .52 * prong), w * .75, w * .75, g, o, None, ext=.1); M.bar(b, f'{name}_{n}2', at(s * W * .86, L * .50 * prong), at(s * W * 1.12, L * .78 * prong), .5, .5, gold(3.2), o, None)
def vortex(c, R, k=1.7, sx=1, sy=1, calm=.0):
    """渦: 腕が2本のらせん。明るさ 0〜1"""
    def v(x, y): x, y = (x - c[0]) * sx, (y - c[1]) * sy; r = math.hypot(x, y); t = (math.degrees(math.atan2(y, x)) / 180 + k * math.log(r + .6)) % 1; return max(0, 1 - abs(t - .5) * 3.4) * clip(1.25 - r / R)
    return v

def helmet(M):
    M.snap = True; H = 'head'; C = M.C; s = len(M.cubes)
    # 顔の金の枠と、階段形の頬当て (右半分を作って写す)
    C(H, 'post', (4.3, 25.0, -5.8), (5.4, 29.4, -4.6), gold(2.5)); C(H, 'step', (3.5, 28.0, -5.7), (4.5, 29.4, -4.8), gold(2.3)); C(H, 'cheek', (2.3, 22.4, -6.3), (5.4, 24.7, -5.0), framed(water(2.6), 1)); C(H, 'cheek_u', (3.6, 24.4, -6.1), (5.5, 26.2, -4.9), framed(water(2.8), 1)); C(H, 'fang', (2.0, 21.8, -6.4), (3.0, 24.9, -5.1), gold(2.8))
    # 横の水の壁と金の縁、耳の輪とサンゴ、後ろの垂れ
    C(H, 'wall', (4.5, 25.2, -4.6), (5.5, 30.4, 4.8), water(1.9)); C(H, 'edge', (4.7, 24.4, -4.5), (5.8, 25.5, 1.6), gold(2.3)); C(H, 'edge_v', (4.7, 28.0, -4.9), (5.8, 29.8, -3.0), gold(2.4)); M.hoop(H, 'ear', (6.0, 27.4, -.6), 1.75, 1.75, 1.0, goldh(1.0), 8, .6, R=rot((0, 0, 90))); C(H, 'ear_g', (5.5, 26.4, -1.6), (6.2, 28.4, .4), lambda q: wat(3.2 + (1.2 if q.i + q.j < q.w * .8 else -.8) + (rnd(q.i, q.j) - .5) * .5))
    branch(M, H, 'ear_co', [V(6.2, 27.6, .6), V(7.2, 28.6, 3.4), V(8.6, 29.6, 5.4), V(10.2, 31.0, 6.0), V(11.2, 32.8, 6.2)], 1.25, twigs=((1, (.6, 2.0, .6)), (2, (2.2, -.6, 1.0)), (3, (2.0, .4, .4))))
    a, b = V(5.2, 26.4, 4.2), V(6.6, 22.0, 5.6); M.bar(H, 'flap', b, a, 3.2, 1.0, water(2.4, 1.2), (.8, .1, .6)); M.bar(H, 'flap_e', b + (b - a) * .02, b - (b - a) * .10, 3.6, 1.4, gold(2.6), (.8, .1, .6))
    # 大きな水の角 (根元から上へ)、サンゴが巻く。外側に小さなひれ角
    Z = (.7, 0, 1); HP = [V(4.0, 32.2, 0), V(7.2, 33.2, 0), V(9.4, 35.8, 0), V(9.9, 39.0, .1), V(8.9, 42.0, .2), V(7.8, 44.6, .2), V(7.6, 46.8, .1), V(8.4, 48.6, 0)]
    for k, (p, q, w, e) in enumerate(zip(HP, HP[1:], (4.0, 4.0, 3.5, 3.0, 2.25, 1.75, 1.0), (.5, .7, .55, .4, .3, .2, .1))): M.bar(H, f'horn_{k}', p, q, w, w, water(1.9 + .22 * k, .5), Z, None, ext=e)
    branch(M, H, 'hornco', [V(7.2, 35.0, -2.6), V(8.8, 37.2, -2.9), V(11.0, 38.8, -2.2), V(12.0, 41.2, -1.4), V(11.6, 43.4, -1.0)], 1.0, twigs=((1, (-1.2, 1.8, -.4)), (3, (1.6, 1.2, 0))))
    FP = [V(5.2, 31.0, 2.8), V(8.8, 31.4, 3.6), V(11.4, 33.2, 3.8), V(12.4, 36.0, 3.6), V(11.8, 38.0, 3.4)]
    for k, (p, q, w) in enumerate(zip(FP, FP[1:], (2.0, 1.75, 1.25, .75))): M.bar(H, f'fin_{k}', p, q, w, w, water(2.3 + .3 * k), Z, None, ext=.25)
    # 額の冠: 金の帯、外の枝、泡の波
    C(H, 'brow', (1.0, 29.2, -6.2), (5.4, 30.4, -4.9), gold(2.6)); M.bar(H, 'cr_o0', (3.0, 30.4, -6.0), (4.3, 32.6, -6.2), .9, .9, gold(2.7), (0, 0, -1), ext=.1); M.bar(H, 'cr_o1', (4.3, 32.4, -6.2), (3.9, 34.4, -6.2), .75, .75, gold(2.9), (0, 0, -1), ext=.1); M.bar(H, 'cr_o2', (3.9, 34.2, -6.2), (4.5, 35.8, -6.1), .5, .5, gold(3.3), (0, 0, -1))
    C(H, 'wave', (4.0, 30.0, -6.5), (6.2, 31.4, -4.0), water(2.6, foam=2)); C(H, 'curl', (5.4, 29.4, -7.0), (6.7, 30.9, -5.2), foamp)
    M.bone('right_drops', H, (7.2, 27, 0)); drop(M, 'right_drops', 'rd_a', (7.4, 26.4, -5.8), 2.0, 3.0); drop(M, 'right_drops', 'rd_b', (8.4, 25.6, 6.4), 1.5, 2.5); bubble(M, 'right_drops', 'rd_c', (7.8, 28.8, -5.6))
    M.mirror(s)
    # 顔の中の渦と、浮く水の玉
    V1 = vortex((0, 26.2), 5.2, 1.2)
    def abyss(q):
        if q.face != 'north': return ramp(AB, 1.0)
        g = V1(q.x, q.y); r = math.hypot(q.x, q.y - 26.2); v = .9 + 2.3 * g + 1.2 * max(0, 1 - r / 2.6) + (rnd(q.i // 2, q.j // 2) - .5) * .4; c = ramp(AB, v); return wat(4.6) if rnd(q.i, q.j, 4) > .988 else lit(c) if v > 2.3 else c
    C(H, 'abyss', (-4.5, 22.8, -5.0), (4.5, 29.6, -4.4), abyss, dens=4); M.bone('orb', H, (0, 26.3, -5.6)); ball(M, 'orb', 'orb', (0, 26.3, -5.6), 3.0); M.bone('orb_small', H, (0, 26.3, -6.0))
    for k, (x, y, w) in enumerate(((2.4, -.7, .75), (-1.9, -1.5, 1.0), (-1.4, 2.0, .5))): bubble(M, 'orb_small', f'orbs_{k}', (x, 26.3 + y, -6.2), w)
    # 頭の水の丸み、後ろの壁
    C(H, 'shell', (-4.7, 29.6, -4.7), (4.7, 32.6, 4.9), water(2.1)); C(H, 'dome', (-3.7, 32.4, -3.8), (3.7, 34.0, 4.0), water(2.5)); C(H, 'dome_t', (-2.3, 33.8, -2.4), (2.3, 34.9, 2.6), water(3.0))
    C(H, 'back', (-4.6, 24.0, 4.5), (4.6, 30.4, 5.5), water(1.8, 1.0)); C(H, 'back_e', (-4.8, 23.4, 4.6), (4.8, 24.5, 5.9), gold(2.4)); C(H, 'spine', (-.75, 24.2, 5.2), (.75, 31.6, 6.3), gold(2.4))
    # 三叉の冠 (前と後ろ) と、ひし形の宝石
    trident(M, H, 'tri', (0, 32.4, -6.3), (0, 1, .02), (1, 0, 0), 6.6, 2.2, w=1.1); g = V(0, 31.0, -6.8); M.put(H, 'gem', g - V(1.5, 1.5, .5), g + V(1.5, 1.5, .5), gold(2.9), None, (0, 0, 45), g.tolist()); g = g - V(0, 0, .55); M.put(H, 'gem_g', g - V(1, 1, .25), g + V(1, 1, .25), lambda q: aqua((1.4, 2.6, .5, 1.0)[fac(q)] + rnd(q.i, q.j) * .3), None, (0, 0, 45), g.tolist()); C(H, 'gem_d', (-.5, 28.0, -7.0), (.5, 29.4, -6.0), gold(2.8)); C(H, 'gem_v', (-.5, 30.0, -8.0), (.5, 32.0, -7.4), lambda q: aqua(2.4 if q.i == 0 else 1.2))
    trident(M, H, 'trb', (0, 32.0, 5.8), (0, 1, .05), (1, 0, 0), 6.0, 2.2, gold(2.0), w=1.0)

def chestplate(M):
    M.snap = True; B = 'body'; C = M.C; s = len(M.cubes); A = 'right_arm'
    # 肩の土台 (左右同じ): 金の半月の襟、水の板、宝石のとめ金
    C(A, 'under', (4, 12, -2), (8, 24, 2), lambda q: ramp(AB, 1.4 + (rnd(q.i // 2, q.j // 2, q.n, F_(q)) - .5) * .9 + side(q) * .4), inflate=.25)
    M.hoop(A, 'arch', (5.9, 22.2, 0), 4.5, 4.5, 1.25, goldh(1.25), 8, 1.2, ((-25, 205),), rot((0, 0, 90))); C(A, 'pad', (5.4, 20.6, -3.5), (9.4, 25.0, 3.5), water(2.2)); M.put(A, 'plate_u', (6.6, 18.2, -3.8), (10.2, 21.4, 3.8), water(2.4), None, (0, 0, -10), (8, 20, 0)); M.put(A, 'plate_l', (6.9, 15.9, -3.3), (9.9, 18.6, 3.3), water(2.0), None, (0, 0, -10), (8, 18, 0))
    C(A, 'trim', (4.6, 18.6, -4.2), (7.0, 19.8, 4.2), gold(2.5)); M.put(A, 'trim_o', (6.6, 17.8, -4.3), (11.0, 18.8, 4.3), gold(2.6), None, (0, 0, -10), (8, 18.4, 0))
    C(A, 'clasp', (5.4, 18.1, -5.0), (7.5, 20.2, -3.9), gold(2.8)); C(A, 'clasp_g', (5.95, 18.65, -5.3), (6.95, 19.65, -4.8), gemw)
    C(A, 'glove', (4, 12, -2), (8, 15.4, 2), water(2.2), inflate=.5); M.hoop(A, 'cuff', (6, 15.4, 0), 3.0, 3.0, 1.0, goldh(1.0), 8, .75); M.hoop(A, 'cuff_d', (6, 12.2, 0), 3.0, 3.0, .5, goldh(.5), 8, .75)
    # 首のうしろのサンゴ、腰の横の輪
    branch(M, B, 'neck_co', [V(2.6, 21.6, 4.6), V(3.0, 24.4, 6.4), V(3.8, 27.0, 6.8), V(3.4, 29.2, 7.0)], 1.0, twigs=((1, (-1.6, 1.8, .4)), (2, (1.6, 1.4, .2))))
    M.hoop(B, 'side_r', (5.5, 13.4, 0), 1.5, 1.5, .75, goldh(.75), 8, .6, R=rot((0, 0, 90))); C(B, 'peg', (2.6, 12.0, -4.7), (3.3, 13.0, -3.9), gold(2.4)); C(B, 'foam_d', (1.2, 20.8, -5.1), (2.4, 22.8, -4.2), foamp); C(B, 'foam_e', (2.7, 21.5, -4.9), (3.6, 22.9, -3.9), foamp)
    M.mirror(s)
    # 胴: 深海の色の下地、水の襟、金の肋骨
    V1 = vortex((0, 16.8), 6.5, 1.5)
    def body(q):
        n = (rnd(q.i // 2, q.j // 2, q.n, F_(q)) - .5)
        if q.face == 'up': r = math.hypot(q.x, q.z); v = 1.2 + (1.4 if (r * 1.1) % 1.3 < .5 else 0) + n * .5; return lit(ramp(AB, v + .4)) if v > 2 else ramp(AB, v)
        if q.face in ('north', 'south'): g = V1(q.x, q.y); r = math.hypot(q.x, (q.y - 16.4) * .8); v = 1.0 + 1.9 * g + 1.9 * max(0, 1 - r / 4.2) + n * .7; c = ramp(AB, v); return lit(c) if v > 2.4 else c
        return ramp(AB, 1.3 + n)
    C(B, 'under', (-4, 12, -2), (4, 24, 2), body, inflate=.27)
    def bowl(a, y, kind, q):
        n = (rnd(q.i // 2, q.j // 2, q.n) - .5)
        if kind == 'cap' or y > .4 - .9 * rnd(int(a) // 11, 3): return lit(ramp(FO, 2.3 + n * 1.2))
        return wat(2.4 + y * .4 + n * 1.6)
    M.hoop(B, 'bowl', (0, 23.4, 0), 4.75, 4.25, 2.0, bowl, 8, 1.0)
    for k, (y, r) in enumerate(((21.3, 4.75), (19.6, 5.0), (17.9, 5.0), (16.2, 4.75), (14.6, 4.5))): M.hoop(B, f'rib_{k}', (0, y, 0), r, r - 1.0, .85, goldh(1.0), 8, .75, ((24 + 3 * abs(k - 2), 336 - 3 * abs(k - 2)),), rot((9, 0, 0)))
    C(B, 'spine', (-.75, 13.6, 3.0), (.75, 22.6, 4.6), gold(2.2))
    M.hoop(B, 'belt', (0, 13.4, 0), 5.25, 4.25, 1.25, goldh(1.25), 12, .75); M.hoop(B, 'buckle', (0, 13.2, -4.9), 1.75, 1.75, 1.0, goldh(1.0), 8, .75, R=rot((90, 0, 0))); C(B, 'buckle_p', (-.5, 10.9, -5.2), (.5, 11.9, -4.4), gold(2.6))
    # 肋骨の奥の、大きなしずく
    c = V(0, 17.6, -4.3); M.bone('heart', B, c.tolist()); P = orbp(c - V(0, .6, 0), 3.5, 1.3); ball(M, 'heart', 'heart', c - V(0, .6, 0), 3.5, P); M.put('heart', 'heart_1', c + V(-1, .6, -1), c + V(1, 2.1, 1), P, None, (0, 45, 0), c.tolist()); M.put('heart', 'heart_2', c + V(-.5, 1.9, -.5), c + V(.5, 3.4, .5), P, None, (0, 45, 0), c.tolist())
    # 下がるしずくと泡
    M.bone('drops', B, (0, 11, 0))
    for k, (x, y, z, w, h) in enumerate(((0, 9.3, -5.2, 2.0, 3.0), (3.0, 10.4, -4.7, 1.5, 2.5), (-3.0, 10.4, -4.7, 1.5, 2.5), (2.4, 10.2, 4.8, 1.5, 2.5), (-2.4, 10.2, 4.8, 1.5, 2.5))): drop(M, 'drops', f'drop_{k}', (x, y, z), w, h)
    M.bone('bubbles', B, (0, 17, 0)); [bubble(M, 'bubbles', f'bub_{k}', p, w) for k, (p, w) in enumerate((((1.6, 14.6, -5.4), 1.0), ((-1.2, 15.0, -5.6), .5), ((-2.4, 21.6, -5.8), .75), ((2.8, 17.0, 5.2), .75), ((-2.2, 19.6, 5.4), .5)))]
    # 右肩: 砕ける大波。外を登って、頭のほうへ巻く
    WP = [V(9.2, 23.6, 0), V(11.4, 25.4, 0), V(12.3, 27.6, 0), V(11.6, 29.6, 0), V(9.8, 30.4, 0)]
    for k, (p, q, w, t) in enumerate(zip(WP, WP[1:], (6.5, 6.0, 5.5, 5.0), (2.5, 2.0, 1.75, 1.5))): M.bar(A, f'wave_{k}', p, q, t, w, curlp(k, ('west',)), (0, 0, 1), None, ext=.45)
    C(A, 'crest', (7.4, 29.3, -2.9), (10.6, 31.0, 2.9), foamp); C(A, 'crest_b', (10.2, 29.6, -3.2), (12.2, 30.9, 3.2), foamp)
    for k, (x, y, z, h, w) in enumerate(((7.6, 29.5, -2.0, 2.0, 1.5), (7.4, 29.5, .3, 1.5, 1.5), (7.7, 29.5, 2.1, 2.5, 1.0), (9.2, 29.5, -2.9, 1.0, 1.0))): C(A, f'spray_{k}', (x - .5, y - h, z - w / 2), (x + .5, y, z + w / 2), foamp)
    M.bar(A, 'wave_s0', (11.4, 24.0, -.6), (13.4, 25.6, -.8), 1.5, 4.5, curlp(1, ('west',)), (0, 0, 1), None, ext=.3); C(A, 'wave_s1', (12.7, 25.2, -3.0), (14.2, 26.6, 1.4), foamp); [bubble(M, A, f'wbub_{k}', p, w) for k, (p, w) in enumerate((((13.6, 22.8, -3.0), 1.0), ((8.8, 27.4, -3.6), .75)))]
    # 左肩: 三叉槍とサンゴ
    A = 'left_arm'; X = lambda x, y, z: V(-x, y, z); u = unit(X(.62, 1, -.12)); r = unit(X(1, -.62, 0)); p0 = X(7.6, 23.6, -1.6); top = p0 + u * 6.4
    branch(M, A, 'shaft', [p0, p0 + u * 2.4 + V(.3, 0, 0), p0 + u * 4.4 - V(.2, 0, 0), top], 1.25, (0., 1.), .8, twigs=((1, X(-1.2, 1.4, -.4)), (2, X(1.8, .4, -.4)))); trident(M, A, 'spear', top, u, r, 8.0, 3.0, w=1.0, prong=1.1); o = np.cross(r, u); g = top + o * .0; M.put(A, 'spear_g', g - V(.75, .75, .9), g + V(.75, .75, .9), gemw, None, euler(basis(u, o) @ rot((0, 0, 45))), g.tolist())
    branch(M, A, 'arm_co', [X(6.6, 20.0, -4.6), X(8.6, 21.8, -5.4), X(10.8, 22.4, -5.2), X(12.6, 23.8, -4.6), X(14.4, 24.0, -4.2)], 1.25, twigs=((1, X(-.4, 2.4, -.4)), (2, X(1.0, -2.0, -.2)), (2, X(.2, 2.4, 0)), (3, X(.4, 2.2, 0)))); branch(M, A, 'arm_cb', [X(8.4, 24.4, 2.0), X(9.8, 26.4, 2.8), X(11.8, 27.4, 3.0), X(12.6, 29.2, 3.0)], 1.0, twigs=((1, X(-.8, 2.0, .3)), (2, X(1.8, -.3, .2))))
    [bubble(M, A, f'sbub_{k}', X(*p), w) for k, (p, w) in enumerate((((14.6, 27.4, -2.0), 1.0), ((9.0, 28.6, -3.4), .75), ((15.0, 30.6, -.6), .5)))]

def skirt(L, seed, w):
    """腰から下がる水の布。下は階段状にとがり、先ほど青緑に光る"""
    def f(q):
        if q.face not in ('north', 'south'): return None
        x = abs(q.i - (q.w - 1) / 2) / (q.w / 2); y = (q.h - 1 - q.j) / 2                                         # y: 下からの高さ
        if y < 2.2 * x + .8 * rnd(q.i, seed) - .3: return None
        v = .8 + 2.2 * (1 - y / L) + (rnd(q.i, q.j // 2, seed) - .5) * 1.1 + (.6 if q.i in (0, q.w - 1) else 0) + (-.4 if q.face == 'south' else 0)
        return aqua(1.6 + rnd(q.i, q.j)) if rnd(q.i, q.j, seed, 5) > .60 + .5 * y / L and y < L * .6 else wat(4.3) if rnd(q.i, q.j, seed, 6) > .96 else wat(v)
    f.holes = True; return f
def leggings(M):
    M.snap = True; B = 'body'; C = M.C; s = len(M.cubes); A = 'right_leg'; X = 2.05
    C(A, 'under', (-.1, 0, -2), (3.9, 11, 2), lambda q: ramp(AB, 1.4 + (rnd(q.i // 2, q.j // 2, q.n, F_(q)) - .5) * .9 + side(q) * .4), inflate=.25)
    # 水の結晶の脚: 上は段のある山、下へ細くなる
    C(A, 't0', (.05, 8.3, -2.7), (4.3, 9.4, 2.7), water(2.8)); C(A, 'main', (.05, 5.4, -3.2), (4.6, 8.4, 3.2), water(2.5)); C(A, 't1', (.3, 3.6, -2.9), (4.3, 5.6, 2.9), water(2.0)); C(A, 't2', (.2, .05, -2.6), (4.25, 3.55, 2.6), water(2.3)); C(A, 'shin', (X - 1.0, .6, -3.2), (X + 1.0, 4.4, -2.5), water(2.9))
    # 金の輪と、前のV字、枝の先
    M.hoop(A, 'ring_u', (X + .2, 5.6, 0), 3.5, 3.75, .95, goldh(1.0), 8, .75, ((38, 322),)); Y = (0, 0, -1); c = X + .2
    for n, x in (('o', 1), ('i', -1)): M.bar(A, 'vee_' + n, (c + 2.1 * x, 5.7, -3.6), (c, 4.3, -4.1), 1.0, .85, gold(2.7), Y, None, ext=.25)
    M.bar(A, 'pr_o0', (5.4, 5.7, -1.6), (6.2, 7.0, -1.7), .75, .75, gold(2.6), None, None, ext=.1); M.bar(A, 'pr_o1', (6.2, 6.8, -1.7), (6.0, 8.2, -1.8), .5, .5, gold(3.2)); M.bar(A, 'pr_b', (4.6, 5.7, 2.8), (5.4, 7.6, 3.4), .75, .75, gold(2.5)); M.hoop(A, 'ring_d', (X + .1, 1.9, 0), 3.0, 3.25, .95, goldh(1.0), 8, .75); M.bar(A, 'pr_d', (4.9, 2.1, -1.0), (5.6, 3.4, -1.2), .5, .5, gold(3.0))
    # まわりを流れる水の帯
    b = 'right_stream'; M.bone(b, A, (X, 5.0, 0))
    def stream(a, y, kind, q):
        if kind == 'cap': return None
        t = (a - 20) / 300; w = .62 * math.sin(math.pi * clip(t)) ** .6; m = .45 * math.sin(a / 57.3 * 2); return aqua(1.7 + (1.0 if abs(y - m) < w * .35 else 0) + (rnd(int(a) // 6, q.j) - .5) * .9) if 0 < t < 1 and abs(y - m) < w else None
    M.hoop(b, 'stream', (X, 3.8, 0), 4.5, 4.5, 2.0, stream, 12, .5, R=rot((8, 0, -14))); bubble(M, b, 'st_b0', (X + 4.4, 5.2, -1.8), .75); bubble(M, b, 'st_b1', (X + 3.0, 2.2, 3.8), .5)
    # 腰から下がる布としずく (脚について動く)
    for k, (a, w, L, r) in enumerate(((52, 3.0, 4.5, 4.0), (100, 3.0, 4.5, 3.9), (152, 3.5, 5.0, 4.2))): o = polar(a, 1); p = V(1.9, 9.4, 0) + polar(a, r) * V(.86, 1, .98); M.bar(A, f'cloth_{k}', p + V(0, -L, 0) + o * L * .22, p, w, .5, skirt(L, k, w), o)
    C(A, 'pin', (3.0, 7.9, -4.9), (3.8, 9.0, -4.1), gold(2.6)); drop(M, A, 'hang', (3.4, 6.6, -4.7), 1.5, 2.5); 
    # 帯の横で立つ波、後ろのサンゴ
    C(B, 'wave', (4.5, 9.4, -3.9), (6.1, 11.6, -.6), water(2.7, foam=2)); C(B, 'wave_t', (5.0, 11.3, -4.1), (6.8, 12.5, -1.2), foamp); C(B, 'wave_c', (6.2, 10.4, -4.0), (7.1, 11.6, -2.0), foamp); branch(M, B, 'back_co', [V(2.6, 9.6, 4.8), V(2.9, 11.4, 5.6), V(2.4, 13.4, 5.8)], .75, twigs=((1, (1.6, 1.6, .2)),))
    M.mirror(s)
    # 金の帯。波の絵が斜めに流れる
    def belt(a, y, kind, q):
        d = min(a, 360 - a)
        if kind == 'side' and 24 < d < 62:
            t = (d - 24) / 38 * 2.2 - 1.1; e = y - t * .8
            if abs(e) < .3: return lit(ramp(FO, 2.6 + (rnd(q.i, q.j) - .5) * .6))
            if -1.0 < e < 0: return wat(2.6 + (rnd(q.i, q.j) - .5) * 1.2)
        return goldh(2.0)(a, y, kind, q)
    C(B, 'under', (-4, 8.6, -2), (4, 10.8, 2), lambda q: ramp(AB, 1.2 + (rnd(q.i // 2, q.j // 2, q.n, F_(q)) - .5) * .9), inflate=.4); M.hoop(B, 'belt', (0, 9.9, 0), 5.25, 4.5, 2.0, belt, 12, 1.0)
    M.hoop(B, 'buckle', (0, 9.8, -4.9), 2.0, 2.0, 1.25, goldh(1.25), 8, .75, R=rot((90, 0, 0))); C(B, 'buckle_g', (-1.25, 8.55, -5.3), (1.25, 11.05, -4.4), gemw); C(B, 'buckle_h', (-.75, 9.05, -5.7), (.75, 10.55, -5.2), gemw); C(B, 'back_p', (-1.5, 8.8, 4.2), (1.5, 11.2, 5.2), framed(water(2.8), 1))
    # 前垂れ。脚を前へ振ると持ち上がる
    M.bone('tabard', B, (0, 12, 0)); M.C('tabard', 'tabard', (-2.0, 3.6, -4.8), (2.0, 8.6, -4.3), skirt(5, 9, 4))

def boots(M):
    M.snap = True; C = M.C; s = len(M.cubes); A = 'right_leg'; X = 2.4; V1 = vortex((X, -3.8), 2.6, 1.3)
    # 水の足: 甲の上に渦、つま先は巻き上がる波
    def pool(q):
        if q.face == 'up': v = V1(q.x, q.z); return aqua(1.2 + 1.8 * v + (rnd(q.i, q.j) - .5) * .3) if v > .25 else wat(2.9 + (rnd(q.i // 2, q.j // 2) - .5) * .8 + (1.2 if border(q) == 0 else 0))
        return water(2.3)(q)
    C(A, 'foot', (.15, .7, -6.4), (4.7, 3.2, -.8), pool, dens=2); C(A, 'sole', (.05, 0, -6.8), (5.3, .95, 3.6), gold(2.4))
    TP = [V(X, 1.2, -5.8), V(X, 2.2, -7.4), V(X, 3.8, -8.2), V(X, 5.3, -8.0), V(X, 6.4, -7.0)]
    for k, (p, q, w, t) in enumerate(zip(TP, TP[1:], (3.5, 3.0, 2.0, 1.0), (2.0, 1.5, 1.0, .75))): M.bar(A, f'toe_{k}', p, q, w, t, curlp(k + .8, ('north',)) if k < 3 else foamp, (0, 0, -1), None, ext=.35)
    # 筒: 水の壁。前の両角から波が砕ける
    def shaft(q):
        if q.face == 'up' and border(q) > 1: return ramp(AB, .9 + .7 * rnd(q.i // 2, q.j // 2))
        return water(2.1, 1.0)(q)
    C(A, 'shaft', (.05, .8, -1.6), (4.9, 7.0, 3.3), shaft);
    for n, x in (('o', 4.35), ('i', .8)): C(A, 'surf_' + n, (x - .7, 2.8, -2.8), (x + .7, 6.6, -1.3), water(2.7)); C(A, 'surf_t' + n, (x - .75, 6.2, -4.2), (x + .75, 7.6, -1.2), foamp); C(A, 'surf_d' + n, (x - .75, 5.2, -4.7), (x + .75, 6.6, -3.7), foamp)
    # 外側のサンゴの枝とうずまき、底の小枝
    branch(M, A, 'coral', [V(5.2, .7, 2.6), V(5.5, 2.4, 2.2), V(5.5, 4.4, 1.0), V(5.7, 6.6, 1.8), V(6.4, 8.6, 2.6), V(6.2, 10.2, 3.0)], 1.25, (.95, .5), .7, twigs=((3, (.9, .8, 2.0)), (4, (.6, 1.4, -1.2)), (2, (.8, .6, 2.2)))); M.hoop(A, 'curl', (5.4, 3.0, -.4), 1.25, 1.25, .75, goldh(.75), 8, .6, ((-150, 170),), rot((0, 0, 90)))
    for k, (x, z, dx, dz, h) in enumerate(((4.7, -5.6, .5, -.2, 2.2), (3.4, -6.9, .3, -.5, 1.8), (1.0, -6.9, -.2, -.5, 1.6), (4.9, -3.2, .4, .3, 1.4))): M.bar(A, f'twig_{k}', (x, .3, z), (x + dx, .3 + h, z + dz), .75, .75, coral(.6, 1.0), None, None)
    # 浮く水の玉と、切れ目のある金の輪
    b = 'right_orb'; M.bone(b, A, (X + .6, 8.9, -5.4)); ball(M, b, 'orb', (X + .6, 8.9, -5.4), 1.5); bubble(M, b, 'hb0', (X + 2.2, 8.6, -6.4), .5); b = 'right_halo'; M.bone(b, A, (X + .6, 7.6, -5.4)); M.hoop(b, 'halo', (X + .6, 7.6, -5.4), 1.75, 1.75, .75, goldh(.75), 8, .75, ((-60, 40), (62, 150), (170, 285)))
    M.mirror(s)
    # 足元の渦 (平たい板)
    def swirl(q):
        if q.face != 'up': return None
        a, b = (q.i + .5) / q.w - .5, (q.j + .5) / q.h - .5; r = math.hypot(a, b) * 2; t = (math.degrees(math.atan2(b, a)) / 120 + 2.1 * r) % 1; e = abs(t - .5)
        if r > .98 or r < .16: return None
        w = .30 * (1 - r) + .07; return wat(4.6 - 1.2 * r) if e < w * .45 else aqua(1.5 - r + rnd(q.i, q.j) * .4) if e < w and rnd(q.i, q.j, 3) > r - .35 else wat(3.3) if rnd(q.i // 2, q.j // 2, 5) < .03 else None
    swirl.holes = True
    for n, sx, y in (('right', 1, .06), ('left', -1, .14)): b = f'{n}_swirl'; M.bone(b, f'{n}_leg', (2.5 * sx, y, -2.0)); M.put(b, b, V(2.5 * sx - 7.5, y - .03, -9.5), V(2.5 * sx + 7.5, y + .03, 5.5), swirl)

L = 6.
def floating(t):
    w = lambda k, ph=0: math.sin(2 * math.pi * (k * t / L + ph)); up = lambda v: np.array([0, v, 0.]); r = lambda x=0, y=0, z=0: rot((x, y, z)); u = 360 * t / L; big = lambda v: np.ones(3) * (1 + v)
    return dict(orb=(None, up(.25 * w(2)), big(.05 * w(4))), orb_small=(r(z=u), None, None), right_drops=(None, up(.5 * w(2)), None), left_drops=(None, up(.5 * w(2, .5)), None), heart=(None, up(.3 * w(2)), big(.05 * w(4))), drops=(None, up(.35 * w(2, .3)), None), bubbles=(None, up(.6 * w(1)), None),
        right_stream=(r(y=-2 * u), None, None), left_stream=(r(y=2 * u), None, None), tabard=(r(x=1.5 + 1.5 * w(2)), None, None), right_orb=(None, up(.35 * w(2)), None), left_orb=(None, up(.35 * w(2, .5)), None), right_halo=(r(y=u), up(.3 * w(2, .2)), None), left_halo=(r(y=-u), up(.3 * w(2, .7)), None), right_swirl=(r(y=-2 * u), None, None), left_swirl=(r(y=2 * u), None, None))
def follow(right, left): return dict(tabard=max(0, right, left) * .9)                                     # 脚の角度 (前へ振ると +) に合わせて、前垂れを持ち上げる
RL = 'root.getChild("right_leg").xRot, root.getChild("left_leg").xRot'
JAVA = dict(helmet=[('orb', 'head', dict(y='-.25F * w(s, 2, 0)', scale='1 + .05F * w(s, 4, 0)')), ('orb_small', 'head', dict(zRot='rad(60 * s)')), ('right_drops', 'head', dict(y='-.5F * w(s, 2, 0)')), ('left_drops', 'head', dict(y='-.5F * w(s, 2, .5F)'))],
    chestplate=[('heart', 'body', dict(y='-.3F * w(s, 2, 0)', scale='1 + .05F * w(s, 4, 0)')), ('drops', 'body', dict(y='-.35F * w(s, 2, .3F)')), ('bubbles', 'body', dict(y='-.6F * w(s, 1, 0)'))],
    leggings=[('right_stream', 'right_leg', dict(yRot='rad(120 * s)')), ('left_stream', 'left_leg', dict(yRot='-rad(120 * s)')), ('tabard', 'body', dict(xRot=f'-rad(1.5F + 1.5F * w(s, 2, 0)) + .9F * Math.min(0, Math.min({RL}))'))],
    boots=[x for n, g, h, p, q in (('right', '', '-', '0', '.2F'), ('left', '-', '', '.5F', '.7F')) for x in ((f'{n}_orb', f'{n}_leg', dict(y=f'-.35F * w(s, 2, {p})')), (f'{n}_halo', f'{n}_leg', dict(yRot=f'{h}rad(60 * s)', y=f'-.3F * w(s, 2, {q})')), (f'{n}_swirl', f'{n}_leg', dict(yRot=f'{g}rad(120 * s)')))])
K = Series('sea_king', '大海の海王シリーズ', (helmet, chestplate, leggings, boots), floating, L, JAVA, keep=('heart',), follow=follow)
if __name__ == '__main__': K.main()
