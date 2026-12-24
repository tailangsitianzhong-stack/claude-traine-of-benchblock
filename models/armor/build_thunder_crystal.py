"""紫電の雷晶の防具4点と、全部着せた見本。使い方: python3 build_thunder_crystal.py [helmet chestplate leggings boots set ...]"""
from armorkit import *
IR = [(28, 26, 36), (52, 49, 60), (80, 76, 88), (108, 104, 118), (142, 138, 154), (184, 180, 198)]            # 黒鉄
VC = [(50, 28, 116), (84, 48, 176), (124, 76, 220), (170, 118, 246), (214, 172, 255), (248, 230, 255)]      # 雷晶 (紫の結晶)
BO = [(150, 70, 236), (206, 124, 255), (238, 190, 255), (255, 246, 255)]                                    # 稲妻
GD = [(88, 50, 28), (146, 92, 40), (200, 142, 60), (236, 188, 98), (254, 230, 164)]                         # 金
CL = [(18, 11, 32), (34, 20, 54), (54, 31, 82), (82, 46, 114), (116, 68, 148)]                              # 紫の布
SIDES = ('north', 'south', 'east', 'west')
clip = lambda v, a=0., b=1.: max(a, min(b, v))
def vio(v): c = ramp(VC, v); return lit(c) if v > 2.3 else c
def volt(v): return lit(ramp(BO, v))
def iron(base=1.9, carve=None):
    """黒鉄: 四角いまだらと赤さび、明るい上と左の縁。carve(q): 上に描くもの (色か None)"""
    def f(q):
        c = carve and carve(q)
        if c: return c
        n2 = rnd(q.i // 2, q.j // 2, q.n); v = base + (n2 - .5) * .9 + (rnd(q.i, q.j, q.n, 3) - .5) * .25 + side(q) * .85
        if min(q.w, q.h) > 2 and border(q) == 0: v += 1.15 if q.j == 0 or q.i == 0 else -.6
        elif rnd(q.i // 2, q.j // 2, q.n, 9) < .08: return mix(ramp(IR, v), (104, 62, 62), .4)
        return ramp(IR, v)
    return f
def gold(base=2.4):
    def f(q):
        e = min(q.w, q.h) > 1 and border(q) == 0; return ramp(GD, base + side(q) * .9 + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .8 + (rnd(q.i, q.j, q.n) - .5) * .25 + ((.75 if q.i == 0 or q.j == 0 else -.55) if e else 0))
    return f
def zz(j, per=5, amp=1.4): t = (j / per) % 2; return amp * (2 * abs(t - 1) - 1) if t >= 0 else 0                # 稲妻の折れ
_Z = {}
def zigzag(w, h, amp, seed):
    """面を縦に走る稲妻の折れ線 (ドット)。両はしは面のまん中に来るので、続く節どうしでつながる"""
    k = (w, h, amp, seed)
    if k not in _Z: n = max(2, round(h / 5)); _Z[k] = [((w - 1) / 2 + (0 if i in (0, n) else (1 if i % 2 else -1) * amp * w * (.10 + .16 * rnd(i, seed))), i * h / n + (0 if i in (0, n) else 1.4 * (1 if i % 2 else -1))) for i in range(n + 1)]
    return _Z[k]
def xtal(base=2.1, bolt=0, edge=3.7, tip=0., crackle=False):
    """雷晶: 斜めの切子と明るい縁。細かいドット (dens=4) の部品では、切子は 0.5 の目のまま、稲妻だけを細く描く。bolt: 縦に走る稲妻の振れ幅 (0 = なし), tip: 上ほど明るくする量, crackle: 枝分かれする稲妻"""
    def f(q):
        k = 2 if bolt or crackle else 1; I, J, W, H = q.i // k, q.j // k, max(1, q.w // k), max(1, q.h // k)
        if bolt and q.face in SIDES and W > 2:
            d = seg(q.i, q.j, zigzag(q.w, q.h, bolt, q.n * 4 + F_(q)))
            if d < .75: return volt(3.0)
            if d < 1.7: return volt(1.1)
        if crackle:
            x, y = q.i - q.w * .45, q.j - q.h * .5; R = max(q.w, q.h) * .62; d = min(seg(x, y, [(0, 0), (R * .35 * cos(a + 22), R * .35 * sin(a + 22)), (R * .6 * cos(a - 10), R * .6 * sin(a - 10)), (R * 1.1 * cos(a + 8), R * 1.1 * sin(a + 8))]) for a in (25 + 50 * rnd(q.n, F_(q)) + 120 * m for m in range(3)))
            if d < .7: return volt(3.0)
            if d < 1.5: return volt(.9)
        a, b = math.floor((I * .8 + J * .5) / 3.8 + rnd(q.n)), math.floor((I * .5 - J * .85) / 4.8 + rnd(q.n, 2)); r = rnd(a + 50, b + 50, q.n); u = J / max(1, H - 1)
        v = base + (r - .5) * 1.4 + side(q) * .75 + tip * (.5 - u) + (rnd(I, J, q.n) - .5) * .2 + (.8 if min(W, H) <= 2 else 0); e = min(I, J, W - 1 - I, H - 1 - J)
        if min(W, H) > 2 and e <= 0: v = max(v, edge - (.8 if q.face == 'down' or J >= H - 1 else 0) - .6 * rnd(I // 2, J // 2, q.n))
        return vio(v)
    return f
def crack(base=2.2): return xtal(base, crackle=True)
def seg(x, y, P):
    """折れ線までの距離"""
    m = 99
    for (a, b), (c, d) in zip(P, P[1:]): t = clip(((x - a) * (c - a) + (y - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2)); m = min(m, math.hypot(x - a - t * (c - a), y - b - t * (d - b)))
    return m
def bolts(face, polys, w=.27, sym=True, ax='x'):
    """面に走る稲妻。polys: 折れ線 (sym: 左右対称)"""
    def f(q):
        if q.face != face: return None
        x = getattr(q, ax); d = min(seg(abs(x) if sym else x, q.y, P) for P in polys); return volt(3.0) if d < w else volt(.9 + .8 * rnd(q.i, q.j)) if d < w * 2.1 else None
    return f
def rhomb(c, W, H, base=2.6, rim=None):
    """縦長のひし形の宝石を切り抜きの板に描く。rim: 金の縁の太さ"""
    def f(q):
        if q.face not in ('north', 'south'): return None
        x, y = q.x - c[0], q.y - c[1]; d = (1 - abs(x) / (W / 2) - abs(y) / (H / 2)) * W / 2
        if d < 0: return None
        if rim and d < rim: return ramp(GD, 2.9 + (.8 if y > 0 else -.6) + (rnd(q.i // 2, q.j // 2) - .5) * .5)
        return volt(2.4) if d < .2 and y > 0 or 0 < x < .25 else vio(base + (1.0 if y > 0 else -.6) + (.6 if x < 0 else -.4) + (rnd(q.i // 2, q.j // 2) - .5) * .3)
    f.holes = True; return f
def gem(M, b, name, c, W, H, t=1.0, bone=None):
    """金のひし形の枠と宝石 (正面向き)。bone: 宝石だけを動かすボーン"""
    c = V(*c); s = W / math.sqrt(2); e = (H - W) / 2
    for n, y in (('u', e), ('d', -e)): o = c + V(0, y, 0); M.put(b, f'{name}_{n}', o - V(s / 2, s / 2, t / 2), o + V(s / 2, s / 2, t / 2), gold(2.7), None, (0, 0, 45), o.tolist(), inflate=0 if n == 'u' else -.04)
    o = c - V(0, 0, t / 2 + .15); w, h = W * .72, H * .76; M.C(bone or b, name + '_g', o - V(math.ceil(w * 2) / 4, math.ceil(h * 2) / 4, .25), o + V(math.ceil(w * 2) / 4, math.ceil(h * 2) / 4, .25), rhomb(c, w, h), dens=4, inflate=0)
def zig(M, b_, name, c, up, jog, L, w, out=None):
    """稲妻の形の結晶: 上と下にとがった2本を横にずらして重ねる"""
    c, u, s = V(*c), unit(up), unit(jog); o = out if out is not None else np.cross(s, u); h = lambda v: max(.5, round(v * 4) / 4)
    for n, k in (('u', 1), ('d', -1)):
        P = [c - s * w * k * .42 - u * k * L * .07, c - s * w * k * .02 + u * k * L * .24, c + s * w * k * .42 + u * k * L * .52]
        M.bar(b_, f'{name}_{n}0', P[0], P[1], h(w), h(w * .75), xtal(2.6, 0, 4.2), o, None, ext=.1); M.bar(b_, f'{name}_{n}1', P[1] - (P[2] - P[1]) * .12, P[2], h(w * .5), h(w * .5), xtal(2.9, 0, 4.4), o, None)
def arcs(M, b, name, c, r, h, R=None, seed=0):
    """まわりを走る電気の輪"""
    def f(a, y, kind, q):
        if kind == 'cap': return None
        k = int(a // 60); m = h * .3 * zz(a / 30 + seed, 1, 1); return None if k % 3 == 2 or abs(y - m) > .38 else volt(3) if abs(y - m) < .2 else volt(1.0)
    M.hoop(b, name, c, r, r, h, f, 8, .5, R=R)

def helmet(M):
    M.snap = True; H = 'head'; C = M.C; s = len(M.cubes); Z = (0, 0, -1)
    # 頭: 黒鉄の殻と、V字の眉
    C(H, 'wall', (4.5, 24.6, -4.6), (5.5, 31.0, 5.0), iron(1.7, bolts('east', [[(4.6, 29.6), (2.8, 28.6), (1.8, 29.4), (-.4, 28.0)]], .16, False, 'z')), dens=4); C(H, 'temple', (4.6, 28.4, -5.4), (6.2, 31.6, -1.8), iron(2.1)); M.put(H, 'eave', (3.0, 30.8, -4.4), (5.6, 32.6, 4.8), iron(2.0), None, (0, 0, -28), (4.3, 31.7, 0))
    M.bar(H, 'brow', (.2, 27.9, -6.3), (5.6, 30.6, -5.5), 1.9, 1.1, iron(2.3), (.05, .1, -1), ext=.2); M.bar(H, 'brow_b', (3.3, 28.95, -6.6), (5.9, 30.5, -6.1), .5, .5, lambda q: volt(2.6 if q.j % 4 else 1.2), (.05, .1, -1))
    # 頬当て: 金のぎざぎざの縁取り
    def cheek(q):
        if q.face == 'north': e = 24.9 + .55 * zz(q.x * 2.2, 1, 1); return ramp(GD, 2.9 + (rnd(q.i // 2, q.j) - .5) * .8 + (.6 if q.y > e else -.2)) if abs(q.y - e) < .45 else ramp(IR, 1.1 + rnd(q.i, q.j) * .4) if abs(q.y - e + .7) < .3 else None
    C(H, 'cheek', (3.0, 23.6, -5.9), (5.6, 26.4, -4.7), iron(2.0, cheek)); C(H, 'jaw', (2.1, 22.6, -6.2), (3.3, 26.2, -4.9), iron(2.5)); C(H, 'fang', (1.9, 21.2, -6.7), (2.9, 24.4, -5.7), gold(2.7)); C(H, 'fang_m', (2.7, 22.2, -6.3), (3.9, 23.2, -5.3), gold(2.4)); C(H, 'fang_o', (4.6, 22.6, -6.2), (5.7, 24.8, -5.1), gold(2.5)); C(H, 'side', (4.6, 23.6, -4.8), (5.8, 24.7, 1.0), gold(2.2))
    # 後ろに開く垂れ
    a, e = V(5.4, 26.8, 3.0), V(7.0, 22.4, 4.4); O = (1, .35, .25); M.bar(H, 'flap', e, a, 3.6, 1.0, iron(1.9), O); d = unit(e - a); M.bar(H, 'flap_e', e - d * .3, e + d * .6, 4.0, 1.4, gold(2.5), O); M.bar(H, 'flap_s', a + V(.2, 0, -1.9), e + V(.2, 0, -1.9), .75, 1.4, gold(2.4), O)
    # 大きな雷晶の角と、とげの枝
    Y = (0, 0, 1); HP = [V(4.8, 30.6, .4), V(7.6, 33.2, .4), V(8.4, 36.2, .4), V(7.4, 39.4, .3), V(7.6, 42.2, .2), V(7.0, 44.8, .1), V(6.0, 47.4, 0), V(5.3, 49.0, 0)]
    for k, (p, q, w, g) in enumerate(zip(HP, HP[1:], (3.5, 3.5, 3.25, 3.0, 2.5, 1.75, 1.0), (.5, .55, .5, .4, .3, .2, .1))): M.bar(H, f'horn_{k}', p, q, w, w, xtal(1.9 + .18 * k, 1 if k < 5 else 0, 3.6 + .1 * k), Y, None, ext=g, dens=4 if k < 5 else 2)
    for n, P in (('a', ((8.8, 34.8, 0), (11.0, 36.2, -.2), (10.7, 38.6, -.2), (11.4, 40.6, -.2))), ('b', ((8.2, 39.0, .2), (10.0, 41.0, .4), (9.6, 43.4, .4), (10.4, 45.4, .4))), ('c', ((6.2, 38.6, 0), (4.6, 39.8, -.3), (4.9, 41.6, -.3)))):
        for k, (p, q) in enumerate(zip(P, P[1:])): w = (1.25, 1.0, .5)[k + (len(P) == 3)]; M.bar(H, f'barb_{n}{k}', p, q, w, w, xtal(2.7 + .4 * k, 0, 4.2), Y, None, ext=.12)
    M.bar(H, 'socket', (4.4, 30.2, .4), (6.6, 32.2, .4), 4.6, 4.8, iron(2.2), Y); M.crystal(H, 'ear', (5.4, 27.2, -1.6), (1, .85, -.25), 5.0, 2.0, xtal(2.6, 0, 4.2), 'ear'); C(H, 'ear_s', (5.2, 26.2, -3.0), (6.4, 28.6, -.2), iron(2.1)); M.crystal(H, 'ear_b', (5.4, 27.0, 1.6), (1, .3, .35), 3.4, 1.5, xtal(2.4, 0, 4.1), 'ear_b')
    # 額の金の稲妻の角
    GP = [V(1.0, 29.6, -6.6), V(2.7, 31.0, -6.7), V(2.4, 32.7, -6.7), V(3.7, 34.0, -6.5), V(3.5, 35.6, -6.3), V(4.1, 37.0, -6.1)]
    for k, (p, q, w) in enumerate(zip(GP, GP[1:], (1.5, 1.25, 1.25, 1.0, .5))): M.bar(H, f'bolt_{k}', p, q, w, max(.5, w * .8), gold(2.7 + .1 * k), Z, None, ext=.2)
    b = 'right_arc'; M.bone(b, H, (7.6, 40.4, .3)); arcs(M, b, 'arc', (7.6, 40.4, .3), 3.5, 2.5)
    M.mirror(s)
    # 顔の暗がりと、光る目
    def face(q):
        if q.face != 'north': return ramp(IR, .4)
        x, y = abs(q.x), q.y; b0 = 26.55 + .30 * (x - 1.0); t = 27.0 + .62 * (x - 1.0)
        if .9 < x < 4.4 and b0 < y < t + .15: return volt(3.0 if b0 + .25 < y and x > 1.3 else 1.6)
        return volt(.3) if .6 < x < 4.6 and b0 - .3 < y < t + .5 else ramp([(8, 6, 14), (22, 16, 36)], rnd(q.i // 2, q.j // 2) * .9)
    C(H, 'face', (-4.5, 23.0, -5.2), (4.5, 29.6, -4.5), face, dens=4); C(H, 'nose', (-.75, 26.6, -6.4), (.75, 29.2, -5.2), iron(2.4))
    C(H, 'shell', (-4.7, 29.8, -4.7), (4.7, 32.8, 5.1), iron(1.9)); C(H, 'dome', (-3.4, 32.6, -4.0), (3.4, 34.2, 4.4), iron(2.2)); C(H, 'back', (-4.6, 24.2, 4.6), (4.6, 30.4, 5.6), iron(1.8, bolts('south', [[(0, 30.4), (.9, 29.0), (-.5, 27.9), (.7, 26.6), (.1, 25.0)], [(.9, 29.0), (2.2, 28.7), (3.0, 29.6)], [(-.5, 27.9), (-2.0, 27.5), (-2.6, 26.4)], [(.7, 26.6), (1.9, 26.2), (2.5, 25.2)]], .16, False)), dens=4); C(H, 'back_e', (-4.8, 23.4, 4.7), (4.8, 24.6, 6.0), gold(2.3))
    # 頭の上の結晶と、額の宝石
    M.base = 4
    for n, p, d, l, w in (('a', (0, 32.2, -3.6), (0, 1, .10), 8.0, 3.0), ('b', (1.2, 33.4, 1.0), (.18, 1, .25), 5.0, 2.0), ('c', (-1.4, 33.4, 2.4), (-.2, 1, .4), 4.0, 1.5)): M.crystal(H, 'crest_' + n, p, d, l, w, xtal(2.4, .8, 4.1, .8), 'crest_' + n)
    M.base = 2; M.bone('gem', H, (0, 30.4, -7.2)); gem(M, H, 'gem', (0, 30.4, -6.9), 3.2, 5.0, 1.0, 'gem')

def cloth(base=1.7):
    return lambda q: ramp(CL, base + .8 * math.sin(q.x * 2.1 + .6) + (rnd(q.i, q.j // 4, q.n) - .5) * .7 - .5 * (q.face == 'north'))
def chestplate(M):
    M.snap = True; B = 'body'; C = M.C; s = len(M.cubes); A = 'right_arm'; Z = (0, 0, -1); X = 18.4
    # 金の稲妻の帯、腰の段の板、金のV
    for k, (p, q) in enumerate(zip(*(lambda P: (P, P[1:]))([V(3.6, 23.6, -3.9), V(4.3, 21.9, -4.2), V(3.3, 20.9, -4.4), V(3.9, 19.2, -4.3)]))): M.bar(B, f'strap_{k}', p, q, 1.1, .8, gold(2.6), Z, None, ext=.2)
    M.bar(B, 'vee_i', (2.2, 15.2, -4.3), (3.6, 13.9, -4.5), .9, .75, gold(2.6), Z, None, ext=.25); M.bar(B, 'vee_o', (3.6, 13.9, -4.5), (5.4, 15.2, -4.1), .9, .75, gold(2.7), Z, None, ext=.25); C(B, 'vee_s', (4.9, 14.7, -4.2), (5.7, 15.7, 3.2), gold(2.3))
    C(B, 'hip', (2.3, 11.8, -4.4), (5.5, 13.2, 4.0), iron(2.2)); M.bar(B, 'pend_s', (2.1, 11.2, -4.9), (2.1, 13.8, -4.9), 1.0, 1.2, iron(2.4), Z); M.bar(B, 'pend_d', (2.3, 11.4, -4.9), (0, 9.9, -4.9), 1.0, 1.2, iron(2.3), Z, None, ext=.25)
    # 肩: 立つ黒鉄の板、受け皿、稲妻の走る雷晶
    C(A, 'under', (4, 12, -2), (8, 24, 2), lambda q: ramp(IR, .5 + (rnd(q.i // 2, q.j // 2, q.n, F_(q)) - .5) * .7 + side(q) * .3), inflate=.25)
    C(A, 'fin', (5.6, 20.2, -4.1), (6.8, 27.0, 4.1), iron(2.1)); C(A, 'fin_t', (5.5, 25.8, -4.5), (6.9, 27.2, 4.5), iron(2.6)); C(A, 'ledge', (6.6, 19.0, -4.7), (12.0, 20.3, 4.7), iron(2.4)); C(A, 'tier', (6.9, 17.8, -3.8), (10.9, 19.2, 3.8), iron(1.2)); C(A, 'tier_d', (6.8, 16.5, -4.2), (11.4, 17.9, 4.2), iron(2.1))
    C(A, 'clasp', (5.2, 19.4, -5.5), (7.4, 21.8, -4.0), iron(2.5)); C(A, 'stud', (5.75, 20.05, -5.9), (6.85, 21.15, -5.3), gold(2.9))
    C(A, 'mass', (6.7, 20.2, -3.6), (11.0, 23.2, 3.6), crack(2.2), dens=4); M.put(A, 'mass_t', (7.0, 22.6, -2.7), (10.4, 25.2, 2.7), crack(2.5), None, (0, 0, -14), (8.7, 23.9, 0), dens=4)
    for n, P, W in (('big', (V(8.2, 24.4, .4), V(10.0, 27.4, .4), V(11.9, 27.6, .3), V(13.0, 30.2, .1), V(13.7, 32.2, 0), V(14.2, 34.0, 0)), (3.0, 2.5, 2.25, 1.5, .75)), ('low', (V(10.4, 21.6, -1.0), V(12.8, 22.8, -1.2), V(14.4, 24.6, -1.4), V(15.2, 26.4, -1.5)), (2.0, 1.5, .75)), ('back', (V(8.6, 24.0, 2.6), V(10.0, 26.0, 3.8), V(10.8, 28.4, 4.4)), (1.75, 1.0))):
        for k, (p, q, w) in enumerate(zip(P, P[1:], W)): M.bar(A, f'{n}_{k}', p, q, w, w, xtal(2.2 + .3 * k, 1 if w > 2 else 0, 3.8 + .1 * k), (0, 0, 1), None, ext=w * .18, dens=4 if w > 2 else 2)
    C(A, 'glove', (4, 12, -2), (8, 15.6, 2), xtal(2.0, 1), inflate=.5, dens=4); C(A, 'cuff', (3.4, 14.8, -2.9), (8.9, 16.0, 2.9), iron(2.2)); C(A, 'cuff_g', (7.9, 12.6, -1.5), (9.1, 15.2, 1.5), gold(2.4)); C(A, 'cuff_d', (3.4, 11.4, -2.8), (8.8, 12.5, 2.8), iron(2.0))
    M.mirror(s)
    # 胴: 核から走る稲妻
    ray = [[(3.0, 19.6), (4.0, 20.0), (3.9, 20.7), (4.8, 21.3)], [(3.0, 17.4), (3.9, 17.0), (4.0, 17.7), (5.0, 17.2)], [(1.6, 21.2), (2.2, 21.9), (1.8, 22.4), (2.4, 23.0)]]; sid = [[(-3.6, 21.3), (-1.8, 20.2), (-1.2, 21.0), (.8, 19.6)], [(-3.6, 17.2), (-2.0, 18.0), (-1.4, 17.2), (.2, 17.8)]]
    def torso(q): return bolts('north', ray, .17)(q) or bolts('east', sid, .16, False, 'z')(q) or bolts('west', sid, .16, False, 'z')(q)
    C(B, 'under', (-4, 12, -2), (4, 24, 2), lambda q: ramp(IR, .4 + (rnd(q.i // 2, q.j // 2, q.n, F_(q)) - .5) * .6), inflate=.27); C(B, 'chest', (-5.0, 16.0, -3.8), (5.0, 22.8, 3.4), iron(1.9, torso), dens=4); C(B, 'waist', (-4.5, 13.0, -3.4), (4.5, 16.2, 3.1), iron(1.2))
    M.hoop(B, 'collar', (0, 23.4, 0), 5.0, 4.5, 2.0, lambda a, y, kind, q: ramp(IR, 2.2 + (rnd(int(a) // 10, q.j // 2) - .5) * .8 + (1.2 if y > .6 or kind == 'cap' and q.d < .4 else -.5 if y < -.7 else 0)), 8, 1.0, ((18, 342),)); M.bar(B, 'collar_v', (-1.7, 23.4, -4.4), (0, 22.4, -4.7), 1.4, 1.0, iron(2.5), Z, None, ext=.2); M.bar(B, 'collar_w', (1.7, 23.4, -4.4), (0, 22.4, -4.75), 1.4, 1.0, iron(2.5), Z, None, ext=.2)
    C(B, 'pend', (-2.0, 10.6, -4.75), (2.0, 15.6, -3.3), iron(1.7, bolts('north', [[(0, 15.6), (.35, 14.5), (-.3, 13.5), (.3, 12.4), (0, 10.8)], [(1.3, 15.6), (1.5, 14.6), (1.1, 13.8), (1.4, 13.0)], [(-1.3, 15.6), (-1.1, 14.6), (-1.5, 13.8), (-1.2, 13.0)]], .2, False)), dens=4)
    # 檻の中の雷の核
    c = V(0, X, -4.6); M.bone('core', B, c.tolist())
    def orb(q):
        p = unit(V(q.x, q.y, q.z) - c); h = p @ unit((.35, .45, -.8)); a, b = p[0] * 3.3, p[1] * 3.3; d = min(seg(a, b, P) for P in ([(-.2, .2), (.8, 1.0), (.7, 1.9), (1.8, 2.6)], [(-.2, .2), (-1.2, .9), (-1.6, .5), (-2.8, 1.4)], [(-.2, .2), (.3, -1.0), (-.4, -1.7), (.2, -3.0)], [(-.2, .2), (1.4, -.4), (2.0, .1), (3.0, -.6)]))
        return volt(3.0) if d < .17 or math.hypot(a, b) < 1.0 else volt(2.7 - .5 * math.hypot(a, b) + .5 * rnd(q.i // 2, q.j // 2)) if math.hypot(a, b) < 2.7 else vio(3.2 + 1.2 * h + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .8)
    for n, e in (('x', (6, 4, 3)), ('y', (4, 6, 3)), ('c', (5, 5, 3.5)), ('z', (3.5, 3.5, 4.25))): C('core', 'core_' + n, c - V(*e) / 2, c + V(*e) / 2, orb, dens=4)
    M.hoop(B, 'cage', tuple(c), 4.0, 4.0, 1.0, lambda a, y, kind, q: ramp(IR, 2.2 + (rnd(int(a) // 12, q.j // 2) - .5) * .8 + ((1.0 if q.d < .3 else -.7 if q.d > q.t - .3 else 0) if kind == 'cap' else 0)), 12, .75, R=rot((90, 0, 0)))
    for n, u in (('v', V(0, 1, 0)), ('h', V(1, 0, 0))):
        k = -.12 if n == 'v' else 0
        for m, z in (('a', 1), ('b', -1)): M.bar(B, f'bar_{n}{m}', c + u * 3.6 * z + V(0, 0, -.4 + k), c + u * 2.0 * z + V(0, 0, -2.3 + k), .75, .6, iron(2.8), Z, None, ext=.15)
        M.bar(B, f'bar_{n}', c - u * 2.1 + V(0, 0, -2.45 + k), c + u * 2.1 + V(0, 0, -2.45 + k), .75, .6, iron(2.9), Z, None, ext=.1)
    for k, a in enumerate((45, 135, 225, 315)): u = V(sin(a), cos(a), 0); M.bar(B, f'stub_{k}', c + u * 3.6 + V(0, 0, -.6), c + u * 2.7 + V(0, 0, -1.4), .75, .6, iron(2.6), Z, None)
    # 裂けたマント: 背中の布と、脚に合わせて持ち上がる下の布
    def cape(q):
        if q.face not in ('north', 'south'): return None
        i = math.floor((q.x + 5) * 2); L_ = 2.0 + 2.8 * rnd(i // 2, 7) + 1.0 * rnd(i, 8) - 1.4 * (abs(q.x) > 3.4); return None if q.y < L_ else ramp(CL, 1.8 + .8 * math.sin(q.x * 2.1 + .6) + (rnd(i, q.j // 4) - .5) * .7 - .5 * (q.face == 'north') + (1.1 if abs(q.x) > 4.3 else 0) - .4 * (12 - q.y) / 9)
    cape.holes = True; M.bone('cape', B, (0, 12, 4.0)); M.put('cape', 'cape', (-5.0, .5, 4.3), (5.0, 12.5, 4.8), cape, None, (-12, 0, 0), (0, 12, 4.5)); M.bar(B, 'cape_u', (0, 12.0, 4.45), (0, 22.4, 3.7), 10.0, .5, lambda q: ramp(CL, 1.8 + .8 * math.sin(q.x * 2.1 + .6) + (rnd(q.i, q.j // 4) - .5) * .7 + (1.1 if q.i in (0, q.w - 1) else 0)), (0, 0, 1))
    C(B, 'yoke', (-5.2, 21.4, 3.2), (5.2, 23.4, 4.7), iron(2.2)); g = V(0, 21.8, 4.9); M.put(B, 'yoke_f', g - V(1.25, 1.25, .5), g + V(1.25, 1.25, .5), gold(2.5), None, (0, 0, 45), g.tolist()); g = g + V(0, 0, .55); M.put(B, 'yoke_g', g - V(.75, .75, .25), g + V(.75, .75, .25), lambda q: vio((3.2, 4.4, 2.0, 2.6)[fac(q)]), None, (0, 0, 45), g.tolist())

def strip(w, L_):
    """金の縁の黒紫の垂れ。下は片側へとがる"""
    def f(q):
        if q.face not in ('north', 'south', 'east', 'west'): return None
        if q.face in ('east', 'west'): return None
        x, y = q.i, q.h - 1 - q.j; k = q.w - 1; e = y - .8 * x
        if e < 0: return None
        return ramp(GD, 2.7 + (.5 if x == 0 else 0) + (rnd(x, q.j // 2, q.n) - .5) * .7) if x in (0, k) or e < .9 else ramp(CL, 1.5 + (rnd(x, q.j // 3, q.n) - .5) * .9)
    f.holes = True; return f
def leggings(M):
    M.snap = True; B = 'body'; C = M.C; s = len(M.cubes); A = 'right_leg'; X = 2.05; Z = (0, 0, -1)
    C(A, 'under', (-.1, 0, -2), (3.9, 11, 2), lambda q: ramp(IR, .5 + (rnd(q.i // 2, q.j // 2, q.n, F_(q)) - .5) * .7), inflate=.25)
    def skirt(q):
        if q.face in ('up', 'down'): return None
        i = q.i + 9 * F_(q); return None if q.y < 6.6 + 1.6 * rnd(i // 2, q.n, 7) else ramp(CL, 1.4 + .8 * math.sin(i * 1.1) + (rnd(i, q.j // 3) - .5) * .6 + side(q) * .4)
    skirt.holes = True; C(A, 'skirt', (-.1, 5.8, -3.0), (4.7, 10.6, 3.0), skirt)
    # すね: 前は雷晶、後ろは黒鉄。膝の結晶の冠
    C(A, 'shin', (.05, .9, -2.9), (4.0, 6.0, 1.0), xtal(2.1, 1), dens=4); C(A, 'calf', (.05, .6, .6), (4.5, 6.9, 3.0), iron(1.8)); C(A, 'guard', (3.7, 3.6, -2.4), (4.7, 7.2, 1.2), iron(2.2)); C(A, 'ankle', (.12, .04, -3.1), (4.75, 1.7, 2.5), iron(2.2)); M.bar(A, 'toe_v', (X - 1.4, 1.2, -3.3), (X, .7, -3.7), 1.5, .8, iron(2.5), Z); M.bar(A, 'toe_w', (X + 1.4, 1.2, -3.3), (X, .7, -3.75), 1.5, .8, iron(2.5), Z)
    M.bar(A, 'knee_i', (X - 1.9, 6.6, -3.2), (X, 5.6, -3.8), 1.0, .85, gold(2.7), Z, None, ext=.15); M.bar(A, 'knee_o', (X + 1.9, 6.6, -3.2), (X, 5.6, -3.85), 1.0, .85, gold(2.7), Z, None, ext=.15); C(A, 'knee_s', (3.9, 6.1, -3.3), (4.9, 7.1, 1.6), gold(2.3))
    for n, p, d, l, w in (('m', (X, 6.2, -3.2), (0, 1, -.10), 4.6, 2.2), ('o', (X + 1.5, 6.6, -2.8), (.42, 1, -.05), 3.2, 1.5), ('i', (X - 1.4, 6.6, -2.8), (-.25, 1, -.05), 3.0, 1.25)): M.crystal(A, 'knee_' + n, p, d, l, w, xtal(2.7, 0, 4.4, .6), 'knee_' + n)
    # 横に重なる羽: 金の縁の布、その下に雷晶2枚
    O = (1, .32, 0); d = unit((.34, -1, 0)); a = V(4.9, 10.0, 0); t = lambda u: a + d * u
    def wing(q):
        if q.face in ('north', 'south'):
            y = q.h - 1 - q.j; e = y - 1.0 - 1.2 * (1 + zz(q.i, 2, 1)); return None if e < -1 else gold(2.7)(q) if e < 1.2 or q.i in (0, q.w - 1) else ramp(CL, 2.0 + (rnd(q.i // 2, q.j // 2) - .5) * .9)
        return gold(2.2)(q) if q.face != 'down' else None
    wing.holes = True; M.bar(A, 'wing_0', t(4.2) + V(.55, 0, 0), t(-.2) + V(.55, 0, 0), 4.5, .75, wing, O)
    for n, u0, u1, w, k in (('1', 2.2, 6.0, 3.5, .15), ('2', 4.6, 8.4, 2.5, -.25)):
        M.bar(A, 'wing_' + n, t(u1) + V(k, 0, 0), t(u0) + V(k, 0, 0), w, .75, xtal(2.2, 1, 4.0), O, dens=4); e = t(u1) + V(k, 0, 0); h = w / math.sqrt(2) / 2; M.put(A, f'wing_{n}t', e - V(.3, h, h), e + V(.3, h, h), xtal(2.6, 0, 4.2), None, euler(basis(d, O) @ rot((0, 90, 0)) @ rot((45, 0, 0))), e.tolist())
    # 金の縁の垂れ (前と後ろ)
    M.bar(A, 'strip_f', (3.9, 4.7, -4.2), (3.0, 10.0, -3.6), 2.0, .5, strip(2, 5), Z); M.bar(A, 'strip_b', (1.7, 4.4, 4.2), (1.6, 10.0, 3.6), 3.0, .5, strip(3, 5), (0, 0, 1)); M.bar(A, 'strip_c', (4.0, 5.4, 3.9), (3.5, 10.0, 3.4), 2.0, .5, strip(2, 4), (.3, 0, 1))
    # 帯の横の黒鉄の羽
    M.bar(B, 'plate', (2.6, 10.4, -4.4), (4.6, 11.0, -4.0), 2.2, .9, iron(2.4), Z, None, ext=.2)
    # 腿から膝へ走る稲妻
    b = 'right_bolt'; X = 3.2; M.bone(b, A, (X, 9.8, -3.6)); P = [(X + .2, 10.0), (X - .5, 9.0), (X + .5, 8.4), (X - .1, 7.2)]
    def spark(q):
        if q.face != 'north': return None
        e = min(seg(q.x, q.y, P), seg(q.x, q.y, [P[1], (X - 1.2, 8.2), (X - 1.0, 7.4)]) + .06, seg(q.x, q.y, [P[2], (X + 1.2, 7.8)]) + .06); return volt(3) if e < .15 else volt(1.1) if e < .32 else None
    spark.holes = True; C(b, 'spark', (X - 1.5, 7.0, -4.9), (X + 1.5, 10.0, -4.4), spark, dens=4)
    M.mirror(s)
    # 帯: 金の縁と黒鉄
    def rim(q): return ramp(IR, .3 + .5 * rnd(q.i // 2, q.j // 2)) if q.face == 'up' and border(q) > 1 else gold(2.6)(q)
    C(B, 'belt_u', (-5.0, 11.7, -3.6), (5.0, 12.7, 3.6), rim); C(B, 'belt', (-5.2, 10.3, -3.9), (5.2, 11.8, 3.9), iron(2.2)); C(B, 'belt_d', (-5.0, 9.6, -3.65), (5.0, 10.5, 3.65), gold(2.3)); C(B, 'rear', (-2.6, 9.9, 3.5), (2.6, 13.0, 4.1), iron(2.3)); g = V(0, 11.4, 4.0); M.put(B, 'rear_g', g - V(.8, .8, .4), g + V(.8, .8, .4), lambda q: vio((3.2, 4.4, 2.0, 2.6)[fac(q)]), None, (0, 0, 45), g.tolist())
    # まん中の留め具: 星の形の雷晶
    gem(M, B, 'buckle', (0, 10.9, -4.6), 3.8, 5.4, 1.0); M.bone('star', B, (0, 10.9, -5.6)); M.C('star', 'star', (-1.0, 9.4, -5.95), (1.0, 12.4, -5.35), rhomb((0, 10.9), 2.0, 3.4, 3.2), dens=4)
    for k, (x, y) in enumerate(((1, 1), (-1, 1), (1, -1), (-1, -1))): p = V(x * .7, 10.9 + y * .8, -5.3); M.bar('star', f'ray_{k}', p, p + V(x * 1.0, y * .9, -.1), 1.0, .5, xtal(3.0, 0, 4.4), Z, None); M.bar('star', f'ray_{k}t', p + V(x * .9, y * .8, -.1), p + V(x * 1.9, y * 1.8, -.2), .5, .5, xtal(3.8, 0, 4.6), Z, None)
    # 前垂れ
    M.bone('tabard', B, (0, 12, 0))
    def tab(q):
        if q.face not in ('north', 'south'): return None
        x, y = abs(q.x), q.y; low = 2.8 + 1.05 * x if x < 1.3 else 4.9 - .9 * (x - 1.3)
        if y < low: return None
        v = 7.0 + .8 * x
        if x > 1.55 or y - low < .7 or abs(y - v) < .36 and x < 1.6: return ramp(GD, 2.7 + (.6 if x > 1.8 else 0) + (rnd(q.i // 2, q.j // 2) - .5) * .7)
        if y > v: return ramp(IR, 1.8 + (rnd(q.i // 2, q.j // 2) - .5) * .8)
        e = seg(x, y, [(.65, 7.0), (1.0, 6.2), (.5, 5.4), (.8, 4.6)]); return volt(3.0) if e < .14 else volt(1.0) if e < .3 else ramp(CL, 2.0 + (rnd(q.i // 2, q.j // 3) - .5) * .9)
    tab.holes = True; M.C('tabard', 'tabard', (-2.0, 2.5, -4.6), (2.0, 9.8, -4.1), tab, dens=4)

def boots(M):
    M.snap = True; C = M.C; s = len(M.cubes); A = 'right_leg'; X = 2.4; Z = (0, 0, -1)
    def cuff(q): return ramp(IR, .3 + .5 * rnd(q.i // 2, q.j // 2)) if q.face == 'up' and border(q) > 1 else iron(2.4)(q)
    C(A, 'shaft', (.05, 1.0, -3.2), (4.8, 5.6, 3.2), iron(1.7)); C(A, 'cuff', (.05, 5.3, -3.7), (5.5, 7.2, 3.8), cuff)
    # つま先の雷晶と、黒鉄の受け皿
    C(A, 'sole', (.05, 0, -7.6), (5.1, 1.3, -1.8), iron(2.4)); C(A, 'heel', (.05, 0, -2.0), (5.0, 1.2, 3.6), iron(2.0)); C(A, 'toe', (.5, 1.0, -7.1), (4.6, 2.9, -3.6), crack(2.3), dens=4); C(A, 'toe_t', (.9, 2.7, -6.5), (4.2, 3.5, -3.6), crack(2.8), dens=4); M.put(A, 'instep', (.2, 2.6, -5.0), (4.8, 4.0, -2.4), iron(2.3), None, (-22, 0, 0), (X, 3.3, -3.6)); M.bar(A, 'arch', (4.75, .8, -4.6), (4.75, 3.6, -3.4), 1.4, .8, iron(2.2), (1, 0, 0), ext=.2)
    # 金の帯: 前はまっすぐ、横はV字
    C(A, 'band', (.05, 3.8, -4.0), (5.2, 5.0, -2.7), gold(2.6)); M.bar(A, 'band_d', (5.0, 4.4, -2.8), (5.0, 2.7, -.8), 1.1, .8, gold(2.5), (1, 0, 0), None, ext=.2); M.bar(A, 'band_e', (5.0, 2.7, -.8), (5.0, 4.2, .8), 1.1, .8, gold(2.6), (1, 0, 0), None, ext=.2); C(A, 'band_b', (4.6, 3.7, .6), (5.4, 4.8, 3.5), gold(2.4)); C(A, 'band_r', (.05, 3.75, 2.8), (5.2, 4.75, 3.7), gold(2.3)); M.bar(A, 'brace', (5.1, .4, 1.4), (5.1, 2.9, 2.6), 1.8, .8, iron(2.4), (1, 0, 0), ext=.1)
    # 浮く稲妻の結晶
    b = 'right_zigs'; M.bone(b, A, (X, 6, 0)); zig(M, b, 'zig_f', (4.9, 5.8, -4.7), (.10, 1, -.05), (1, 0, 0), 5.5, 1.5, Z); zig(M, b, 'zig_o', (6.4, 7.2, 3.6), (.35, 1, .10), (0, 0, 1), 7.0, 1.75, (1, 0, 0)); zig(M, b, 'zig_s', (6.3, 3.2, 4.4), (.35, 1, .10), (0, 0, 1), 4.4, 1.25, (1, 0, 0))
    M.mirror(s)
    # 足元の雷の輪 (平たい板)
    def ring(q):
        if q.face != 'up': return None
        a, b = (q.i + .5) / q.w - .5, (q.j + .5) / q.h - .5; r = math.hypot(a, b) * 2; t = math.degrees(math.atan2(b, a)) % 360
        if abs(r - .62) < .022: return volt(3.0)
        if abs(r - .62) < .042: return volt(1.0)
        k = round(t / 45); n = rnd(k % 8, 3); e = abs((t - k * 45 + 180) % 360 - 180 - 9 * zz(r * 8 + n, 1, 1)) * r / 57.3 * 9
        if .62 < r < .80 + .19 * n: return volt(3.0) if e < .17 else volt(.9) if e < .36 else None
        return volt(1.4) if r < .60 and rnd(q.i // 2, q.j // 2, 5) < .04 else None
    ring.holes = True
    for n, sx, y in (('right', 1, .06), ('left', -1, .14)): b = f'{n}_ring'; M.bone(b, f'{n}_leg', (2.5 * sx, y, -2.0)); M.put(b, b, V(2.5 * sx - 9, y - .03, -11), V(2.5 * sx + 9, y + .03, 7), ring, dens=4)

L = 6.
def floating(t):
    w = lambda k, ph=0: math.sin(2 * math.pi * (k * t / L + ph)); up = lambda v: np.array([0, v, 0.]); r = lambda x=0, y=0, z=0: rot((x, y, z)); u = 360 * t / L; big = lambda v: np.ones(3) * (1 + v)
    return dict(gem=(None, None, big(.10 * w(4))), right_arc=(r(y=2 * u), up(1.5 * w(2)), None), left_arc=(r(y=-2 * u), up(1.5 * w(2, .5)), None), core=(None, None, big(.05 * w(4) + .03 * w(10))), cape=(r(x=-2.5 + 2.5 * w(2)), None, None), star=(None, None, big(.08 * w(4))), tabard=(r(x=1.5 + 1.5 * w(2, .3)), None, None),
        right_bolt=(None, None, big(.10 * w(12) + .08 * w(5))), left_bolt=(None, None, big(.10 * w(12, .5) + .08 * w(5, .3))), right_zigs=(None, up(.35 * w(2)), None), left_zigs=(None, up(.35 * w(2, .5)), None), right_ring=(r(y=-u), None, None), left_ring=(r(y=u), None, None))
def follow(right, left): return dict(tabard=max(0, right, left) * .9, cape=min(0, right, left) * .8)       # 脚の角度 (前へ振ると +) に合わせて、前垂れとマントを持ち上げる
RL = 'root.getChild("right_leg").xRot, root.getChild("left_leg").xRot'
JAVA = dict(helmet=[('gem', 'head', dict(scale='1 + .1F * w(s, 4, 0)')), ('right_arc', 'head', dict(yRot='-rad(120 * s)', y='-1.5F * w(s, 2, 0)')), ('left_arc', 'head', dict(yRot='rad(120 * s)', y='-1.5F * w(s, 2, .5F)'))],
    chestplate=[('core', 'body', dict(scale='1 + .05F * w(s, 4, 0) + .03F * w(s, 10, 0)')), ('cape', 'body', dict(xRot=f'rad(2.5F - 2.5F * w(s, 2, 0)) + .8F * Math.max(0, Math.max({RL}))'))],
    leggings=[('star', 'body', dict(scale='1 + .08F * w(s, 4, 0)')), ('tabard', 'body', dict(xRot=f'-rad(1.5F + 1.5F * w(s, 2, .3F)) + .9F * Math.min(0, Math.min({RL}))')), ('right_bolt', 'right_leg', dict(scale='1 + .1F * w(s, 12, 0) + .08F * w(s, 5, 0)')), ('left_bolt', 'left_leg', dict(scale='1 + .1F * w(s, 12, .5F) + .08F * w(s, 5, .3F)'))],
    boots=[('right_zigs', 'right_leg', dict(y='-.35F * w(s, 2, 0)')), ('left_zigs', 'left_leg', dict(y='-.35F * w(s, 2, .5F)')), ('right_ring', 'right_leg', dict(yRot='rad(60 * s)')), ('left_ring', 'left_leg', dict(yRot='-rad(60 * s)'))])
K = Series('thunder_crystal', '紫電の雷晶シリーズ', (helmet, chestplate, leggings, boots), floating, L, JAVA, keep=('gem', 'core', 'star'), follow=follow)
if __name__ == '__main__': K.main()
