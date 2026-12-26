"""彩光の大聖堂 (abyss_cathedral) の敵と置物に共通の色・塗り・部品。
白い石と白い法衣が主役。鉛の枠にはめた色ガラス (尖頭アーチの窓・薔薇窓・菱形の格子) が光り、ひびは金で継いである。色は依頼書の表のとおり。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(HERE); sys.path[:0] = [HERE, TOP, TOP + '/abyss_gaol']
from gaol import *
import gaol as _G
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE]
WH = [(92, 85, 104), (116, 109, 126), (141, 135, 148), (174, 166, 177), (207, 198, 204), (228, 220, 225), (244, 238, 240), (255, 252, 250)]   # 白い石と法衣 (#8d8794 #cfc6cc #f4eef0)
LD = [(18, 17, 25), (28, 27, 38), (42, 41, 55), (58, 57, 70), (80, 79, 93), (102, 100, 116), (142, 140, 158)]                             # 鉛 (#1c1b26 #3a3946 #666474)
GL = dict(r=[(66, 12, 18), (110, 20, 24), (172, 42, 38), (232, 72, 60), (250, 122, 102), (255, 176, 160), (255, 228, 216)],                  # 赤 (#6e1418 #e8483c #ffb0a0)
          b=[(12, 26, 70), (20, 44, 112), (36, 80, 174), (60, 120, 232), (112, 168, 246), (180, 216, 255), (230, 243, 255)],                 # 青 (#142c70 #3c78e8 #b4d8ff)
          v=[(36, 12, 66), (53, 18, 94), (104, 46, 164), (154, 79, 230), (188, 132, 246), (220, 184, 255), (245, 230, 255)],                 # 紫 (#35125e #9a4fe6 #dcb8ff)
          y=[(76, 50, 8), (110, 74, 12), (178, 134, 32), (240, 200, 60), (250, 222, 112), (255, 242, 180), (255, 253, 228)],                 # 黄 (#6e4a0c #f0c83c #fff2b4)
          w=[(70, 70, 70), (110, 110, 110), (160, 160, 160), (205, 205, 205), (232, 232, 232), (250, 250, 250), (255, 255, 255)])            # 印の色を付ける部分 (白〜灰)
VOID = (12, 11, 19); _G.VOID = VOID
SH = dict(north=1.05, east=.96, west=.96, south=1.0, up=1.06, down=1.0)
void = lambda q: VOID
def gc(c, v): return lit(ramp(GL[c], v))
def ax_(q): return q.x if q.face in ('north', 'south') else q.z
def off(paint, dx=0., dy=0., dz=0.):
    def f(q): q.x -= dx; q.y -= dy; q.z -= dz; c = paint(q); q.x += dx; q.y += dy; q.z += dz; return c
    f.cut = getattr(paint, 'cut', 0); return f
# ---- 石・布・鉛
def mbl(l=0., gold=.5, cell=7.5, seed=0, k=1):
    """白い石: なめらかな陰と淡いすじ。大きな面のひびは金で継いである"""
    def f(q):
        u = (q.j + .5) / q.h; big = min(q.w, q.h) >= 9; n = (noise(q, 6, 3) - .5) * 1.1
        v = (6. + n * .6 if q.face == 'up' else 1.4 + n * .5 if q.face == 'down' else 5.4 - 1.7 * u + n) + bev(q, k) * .8 + l
        if gold and big and q.face != 'down' and min(edge(q)) > 0:
            c = cracks(q, cell, 40 + seed); g = noise(q, 7, 9 + seed)
            if g > 1 - gold:
                if c < .34: return ramp(AU, 4.6 + (rnd(q.i, q.j, q.n) - .5) * 1.6)
                if c < .75: v -= .9
        if big and abs(math.sin((q.x * .5 + q.y * .35 + q.z * .5) + 2.2 * noise(q, 9, 8))) < .05: v -= .5
        return ramp(WH, v + (rnd(q.i, q.j, q.n) - .5) * .3)
    return f
def robe(l=0., k=4.5, hem=None, hw=2, seed=0, cs=WH):
    """白い法衣: やわらかなひだ。hem: 裾の帯 (G=金 / 色の名前=色ガラスの帯)"""
    b = {id(WH): 5., id(LD): 2.}.get(id(cs), 2.6)
    def f(q):
        if q.face == 'up': return ramp(cs, b + 1. + l)
        if q.face == 'down': return ramp(cs, .6)
        d = q.h - 1 - q.j
        if hem and d < hw:
            if hem == 'G': return ramp(AU, (4.4 if d == hw - 1 else 3.) + (rnd(q.i // 2, q.n) - .5) * 1.4) if rnd(q.i // 3, q.n, F(q), 5) > .1 else ramp(LD, 1.)
            if d == hw - 1 or d == 0: return ramp(AU, 4. - d * .1 + (rnd(q.i // 2, q.n) - .5))
            return ramp(LD, 1.2) if q.i % 4 == 0 else gc(hem, 3.4 + 1.6 * rnd(q.i // 4, q.n, 3) - (q.i % 4 == 3) * .8)
        a = ax_(q) * 2 + 60; p = a / k + .3 * math.sin(q.y * .3 + seed) + rnd(seed, q.n) * 6; s = math.sin(2 * math.pi * p); s = s if s > 0 else s * 1.35
        return ramp(cs, b + l + .85 * s - .9 * q.j / q.h + (.6 if q.j == 0 else 0) + (rnd(q.i, q.j // 3, q.n) - .5) * .35)
    return f
def ld(l=0., rv=False, **k): return plate(LD, l, rv, .8, .4, **k)
def gi(inner, w=1, sides='tbs', gap=.1, l=.2, **k): return gild(inner, w, sides, gap=gap, l=l, **k)
def dash(paint, cs=AU, v=4., at=(2,), faces=('north', 'south', 'east', 'west')):
    """縁の内側の細い彫り線"""
    def f(q): return ramp(cs, v) if q.face in faces and min(edge(q)) in at and min(q.w, q.h) > 6 else paint(q)
    return f
def flute(l=0., s=4, gold=False):
    """縦溝の柱"""
    def f(q):
        if flat_(q): return mbl(l, 0)(q)
        a = q.i % s; v = [5.2, 6., 4.2, 2.2][a % 4] if s == 4 else 5.6 - 3.2 * abs(a / (s - 1) - .3)
        c = cracks(q, 8, 3)
        if gold and c < .32 and noise(q, 7, 4) > .52: return ramp(AU, 4.6)
        return ramp(WH, v + l - 1.1 * q.j / q.h + (noise(q, 5, 2) - .5) * .8)
    return f
def wax(l=0.):
    def f(q): u = (q.j + .5) / q.h; return ramp(WAX, (4.6 if q.face == 'up' else 1. if q.face == 'down' else 3.7 - 2.2 * u) + l + (noise(q, 3, 3) - .5) * 1.2)
    return f
WAX = [(150, 120, 84), (186, 158, 114), (214, 192, 150), (236, 220, 184), (248, 238, 212), (255, 250, 234)]
def drips(paint, y1, amp, seed=0, step=1., eyes=0):
    """溶けて垂れた縁: なめらかな丸い先"""
    def f(q):
        if q.face == 'down': return None
        if q.face == 'up' or q.w < 2: return paint(q)
        a = ax_(q) + 80; b = a / step; i = int(b); t = (b % 1 - .5) * 2; L = amp * (.15 + .85 * rnd(i, seed, 5) ** 1.6); L = min(L, .7 + .5 * rnd(i, seed, 6)) if eyes and .6 < abs(q.x) < eyes else L; d = q.y - (y1 - L + .5 * t * t)
        return None if d < 0 else paint(q)
    return cut(f)
# ---- 色ガラス
def latt(c, n=6, v=3.5, seed=0, frame_=1, k=1., rim=None):
    """菱形の格子の窓: 斜めの鉛線と、1枚ずつ濃さの違うガラス。c: 色の名前 (いくつか並べると混ぜる)"""
    def f(q):
        if flat_(q) or min(q.w, q.h) < 3: return ld(.5)(q)
        if min(edge(q)) < frame_: return (rim or ld(1.2))(q)
        I, J = math.floor(ax_(q) * 2 + 1e-6) + 400, math.floor(q.y * 2 + 1e-6); a, b = (I + J) % n, (I - J) % n
        if a == 0 or b == 0: return ramp(LD, 1.4)
        A, B = (I + J) // n, (I - J) // n; r = rnd(A, B, seed, 7); col = c[int(rnd(A, B, seed, 9) * len(c))]
        return gc(col, v + (r - .5) * 2.2 * k + (.9 if a == n - 1 or b == 1 else 0) - .5 * q.j / q.h)
    return f
def panes(cols, s=6, v=3.5, seed=0, rim=None, dia=False):
    """帯の窓: 長い向きに色ガラスを1枚ずつ並べ、間に鉛の線。dia: 1枚おきに菱形"""
    def f(q):
        if flat_(q) and min(q.w, q.h) < 3: return ld(.5)(q)
        if min(edge(q)) < 1: return (rim or au(.2, 0))(q)
        a, b, n = (q.j, q.i, q.w) if q.h >= q.w else (q.i, q.j, q.h); k, t = a // s, a % s
        if t == 0: return ramp(LD, 1.5)
        return gc(cols[k % len(cols)], v + (rnd(k, q.n, seed, 7) - .5) * 1.4 + (.9 if t == 1 or b == 1 else 0) - (.6 if t == s - 1 else 0))
    return f
def archd(x, y, w, ys, y0=-99, k=1.):
    """尖頭アーチの内側への深さ (外は負)。w: 幅 ys: アーチの始まる高さ k: 曲がりの半径 / 幅"""
    h = w / 2; R = w * k; return min(y - y0, h - abs(x) if y <= ys else R - math.hypot(abs(x) + R - h, y - ys))
def archh(w, k=1.): R = w * k; return math.sqrt(R * R - (R - w / 2) ** 2)
def rosec(x, y, R, cols, n=8, v=3.6, seed=0, hub=None, rings=(.3, .72, 1.), lw=.27):
    """薔薇窓の中 (中心からの x, y) の色。花びら n 枚、外側に小さな円窓の輪。外なら None"""
    r = math.hypot(x, y); a = (math.atan2(x, y) / (2 * math.pi)) % 1
    if r > R: return None
    if R < 2: return gc(hub or cols[0], 5.6 - 2.4 * r / R)
    L = lambda l=0.: ramp(LD, 1.5 + l); small = R < 4.5; lw = .24 if small else lw
    r1, r2 = rings[0] * R, rings[1] * R
    if r < r1 - lw: return gc(hub or cols[0], 5.6 - 1.8 * r / r1)
    if abs(r - r1) <= lw or abs(r - r2) <= lw * .9: return L(.6)
    if r < r2:
        t = a * n % 1; k = int(a * n); d = min(t, 1 - t) / n * 2 * math.pi * r
        if d < lw * .95: return L()
        return gc(cols[k % len(cols)], v + 1.5 - 1.9 * (r - r1) / (r2 - r1) + (rnd(k, seed, 3) - .5) * 1. + (.6 if t < .35 else 0))
    m = n if R < 8 else 2 * n; b = (a * m + .5) % 1; k = int(a * m + .5); d = min(b, 1 - b) / m * 2 * math.pi * r
    return L() if d < lw * .8 and not small else gc(cols[(k // 2 + k) % len(cols)], v - .5 + (rnd(k, seed, 5) - .5) * 1.6 + (.5 if b < .4 else 0))
def rosep(cx, cy, R, cols, n=8, faces=('north', 'south'), under=None, axis='x', rim=.6, **k):
    """面に丸い薔薇窓を描く。under=None なら外を切り抜く"""
    def f(q):
        if q.face in faces:
            x, y = (q.x if axis == 'x' else q.z) - cx, q.y - cy; r = math.hypot(x, y)
            if r <= R - rim: return rosec(x, y, R - rim, cols, n, **k)
            if r <= R: return ramp(AU, 4.4 + .8 * (y - x) / R + (rnd(q.i, q.j) - .5))
        elif under is None: return None
        return under(q) if under else None
    return cut(f) if under is None else f
def lancet(cx, y0, w, h, cols, style='two', under=None, faces=('north', 'south'), axis='x', rim='G', rw=.5, k=1., v=3.5, seed=0, hole_=None, n=5, fade=0.):
    """尖頭アーチの窓。style: two=二連窓に小さな薔薇 / latt=菱形 / bar=横桟と山形 / plain。under=None なら外を切り抜く。hole_(x, y): 割れて空いた所 (None 以外の色)"""
    ys = y0 + h - archh(w, k)
    def f(q):
        if q.face not in faces: return (None if under is None else under(q))
        x, y = (q.x if axis == 'x' else q.z) - cx, q.y; d = archd(x, y, w, ys, y0, k)
        if d < 0: return None if under is None else under(q)
        if d < rw: return ramp(AU, 4.2 - .8 * (y < y0 + rw) + (.7 if x > 0 and y > ys else 0) + (rnd(q.i, q.j, q.n) - .5)) if rim == 'G' else ramp(LD, 3.4 + (rnd(q.i, q.j) - .5)) if rim == 'L' else ramp(WH, 5.6 - 1.6 * (x < 0))
        if d < rw + .5 and w >= 4: return ramp(LD, 1.)
        if hole_:
            c = hole_(x, y)
            if c is not None: return c
        u = (y - y0) / h; g = lambda c, t: gc(c, v + t - fade * u)
        if style == 'two':
            r = w * .19; cy = ys + w * .22; D = math.hypot(x, y - cy)
            if D < r - .2: return g(cols[-1], 1.8 - D / r)
            if D < r + .3: return ramp(LD, 1.6)
            if abs(x) < .3 and y < cy: return ramp(LD, 2.4)
            i = int((y - y0) / 2.5); j = (y - y0) % 2.5
            if j < .5 and y < ys + .4: return ramp(LD, 1.3)
            return g(cols[(i + (x > 0)) % len(cols)], (rnd(i, x > 0, seed, 3) - .5) * 1.8 + (.8 if abs(abs(x) - w * .25) < w * .09 else 0))
        if style == 'latt':
            I, J = math.floor(q.x * 2 + q.z * 0 + 1e-6) + 400 if axis == 'x' else math.floor(q.z * 2 + 1e-6) + 400, math.floor(y * 2 + 1e-6); a, b = (I + J) % n, (I - J) % n
            if a == 0 or b == 0: return ramp(LD, 1.4)
            A, B = (I + J) // n, (I - J) // n; return g(cols[int(rnd(A, B, seed, 9) * len(cols))], (rnd(A, B, seed, 7) - .5) * 2 + (.7 if b == 1 else 0))
        if style == 'bar':
            z = (y - y0 + abs(x) * .7); i = int(z / 3); j = z % 3
            if j < .5 or abs(x) < .26: return ramp(LD, 1.4)
            return g(cols[(i + (x > 0) * (seed % 2)) % len(cols)], (rnd(i, x > 0, seed, 3) - .5) * 1.6 + (.8 if j > 2.4 else 0))
        return g(cols[0], (noise(q, 3, 4) - .5) * 1.6)
    return cut(f) if under is None else f
def shardp(c, y0, y1, cx, w, seed=0, lean_=.0, rim=True):
    """割れたガラスの片: 細長い菱形 (切り抜き)。縁は鉛、内に斜めの割れ線"""
    m = y0 + (y1 - y0) * .36
    def f(q):
        if q.face not in ('north', 'south'): return None
        y = q.y; t = (y - y0) / (m - y0) if y < m else (y1 - y) / (y1 - m); x = (q.x - cx) / (w / 2) - lean_ * (y - m) / (y1 - y0); d = t - abs(x)
        if d < 0: return None
        if rim and (d < .24 or q.i in (0, q.w - 1)): return ramp(LD, 3. + 1.4 * (x > 0))
        return gc(c, (5.4 if x > .06 * (y - m) else 3.7) - 1.3 * abs(y - m) / (y1 - y0) * 2 + (rnd(int(y * 1.2), seed, 2) - .5) * .8)
    return cut(f)
def glassbox(c, v=3.6, seed=0):
    """厚みのある割れガラス: 斜めに切った明るい面と暗い面"""
    def f(q):
        a, b = (q.i + .5) / q.w, (q.j + .5) / q.h; s = a * .9 + b * .6 + rnd(q.n, F(q), seed) * .4; return gc(c, v + 1.6 * (s < .55) - .9 * (s > 1.05) + (.8 if min(edge(q)) == 0 and q.j < q.h / 2 else 0) + (rnd(q.i, q.j, q.n) - .5) * .4)
    return f
# ---- 形
def spire(M, b, name, c, w, h, paint=None, tip=True, broken=False, r=(0, 0, 0), o=None):
    """小尖塔: 切妻の台、段々に細る四角錐、金の玉。c: 底の中心"""
    c = np.array(c, float); P = paint or mbl(.2, 0); o = fl(c if o is None else o); q = lambda v: max(.5, round(v * 2) / 2)
    M.C(b, name + '_b', c - [w / 2, 0, w / 2], c + [w / 2, h * .34, w / 2], P, r, o); y = h * .34
    for k, (a, H) in enumerate(((.8, .22), (.5, .2), (.26, .18))):
        if broken and k == 1: M.C(b, name + '_x', c + [-w * .22, y - .1, -w * .3], c + [w * .12, y + h * .1, w * .1], P, (r[0], r[1], r[2] + 14), fl(c + [0, y, 0])); return
        s = q(w * a) / 2; M.C(b, f'{name}_{k + 1}', c + [-s, y - .05, -s], c + [s, y + h * H, s], P if k else gi(P, 1, 'b', gap=0), r, o); y += h * H
    if tip: M.C(b, name + '_g', c + [-.5, y - .1, -.5], c + [.5, y + .9, .5], au(.6, 0), r, o)
def flame(M, b, name, c, w, h, col='y', seed=0, lo=.8):
    """ろうそくの火: 雫形の板を十字に。根元は白く、先は色が濃い"""
    c = np.array(c, float); g = 1 / M.D; w, h = max(2 * g, round(w / 2 / g) * 2 * g), max(3 * g, round(h / g) * g)
    def f(q):
        if q.face not in ('north', 'south'): return None
        u = (q.y - c[1]) / h; s = .2 * math.sin(u * 5 + seed) * u; x = (q.x - c[0]) / (w / 2) - s; r = (math.sin(math.pi * min(1, u * 1.35 + .16)) if u < .26 else (1 - (u - .26) / .74) ** .75) if 0 <= u <= 1 else 0
        if abs(x) > r * 1.04: return None
        return gc(col, max(lo, 6.4 - 3.4 * u - 1.8 * abs(x) / max(.15, r)))
    f = cut(f)
    for k in range(2): M.C(b, f'{name}_{"ab"[k]}', c + [-w / 2, .03 * k, -g / 2], c + [w / 2, h + .03 * k, g / 2], f, (0, 45 + 90 * k, 0), fl(c)); share(M, ('fl', w, h, seed, col))
def rod(M, b, name, p, q, w, t, paint, n=(0, 0, 1), over=.2):
    p, q = np.array(p, float), np.array(q, float); d = q - p; L = float(np.linalg.norm(d)); L = round((L + 2 * over) * 2) / 2; m = (p + q) / 2; o = fl(m); M.C(b, name, m - [w / 2, L / 2, t / 2], m + [w / 2, L / 2, t / 2], paint, euler(basis(d, n)), o)
def archrim(M, b, name, cx, ys, z, w, t, bw, paint, n=3, k=1., b2=None):
    """アーチの縁: 左右 n 本ずつの棒。w: 外の幅"""
    R = w * k - bw / 2; cc = w * k - w / 2; a1 = math.acos(cc / R) if R > cc else 0
    for s, m in side2():
        P = [np.array([cx + s * (R * math.cos(a) - cc), ys + R * math.sin(a), z]) for a in np.linspace(0, a1, n + 1)]
        for i, (p, q) in enumerate(zip(P, P[1:])): rod(M, b, f'{name}_{m[0]}{i + 1}', p, q, bw, t + .04 * (i % 2) + .02 * (s > 0), paint); share(M, (name, i))
def panel4(M, b, name, y0, y1, w, d, t, paint, sides='nsew', dz=0.):
    """前後左右の薄い板 (それぞれ別の塗り)"""
    for n in sides:
        a, z = dict(n=((-w / 2, y0, -d / 2 - t + dz), (w / 2, y1, -d / 2 + dz)), s=((-w / 2, y0, d / 2 + dz), (w / 2, y1, d / 2 + t + dz)), e=((w / 2, y0, -d / 2 + dz), (w / 2 + t, y1, d / 2 + dz)), w=((-w / 2 - t, y0, -d / 2 + dz), (-w / 2, y1, d / 2 + dz)))[n]; M.C(b, f'{name}_{n}', a, z, paint)
def nolegs(M):
    for n in ('right', 'left'):
        for k in ('leg', 'shin', 'foot'): M.bones.pop(f'{n}_{k}')
# ---- 動きの光 (普段は大きさ 0、体の中に隠す)
def glasscut(M, at, R, w=6., K=6., b='fx_slash', n=9, span=105, cols='b'):
    """斬撃の光: 割れたガラスの片を弧に並べる。1枚ごとに長さが違い、間に鉛の線。先端が +X"""
    M.bone(b, 'root', at); at = np.array(at, float); g = 1 / M.D; q_ = lambda v: max(g, round(v / g) * g)
    for k in range(n):
        u = (k + .5) / n; f = math.sin(math.pi * min(1, .1 + .72 * u)) ** 1.1 * (1. if k % 2 else .72); a = math.radians(-span * (1 - u)); W = q_(w * f / K); r = (R - .1 * w * (k % 2 == 0)) / K - W / 2; L = max(2 * g, math.ceil(2 * math.pi * R / K * span / 360 / n * 1.06 / g) * g); c = np.round(at + [math.cos(a) * r, math.sin(a) * r, 0], 3); col = cols[k % len(cols)]
        def f_(q, u=u, col=col):
            e = (q.y - c_[1]) / (L_ / 2); return gc(col, 1.4 + 3. * u + 1.5 * ((q.x - c_[0]) / W_ + .5) - 1.2 * (e < -.7) + (rnd(q.i, q.j, q.n) - .5) * .4)
        def mk(c_, L_, W_, u, col): return lambda q: gc(col, 1.5 + 2.6 * u + 1.7 * ((q.x - c_[0]) / W_ + .5) + (.9 if (q.y - c_[1]) > L_ / 2 - g else -.5) + (rnd(q.i, q.j, q.n) - .5) * .5)
        M.C(b, f'{b}_{k + 1}', c - [W / 2, L / 2, g / 2], c + [W / 2, L / 2, g / 2], mk(c.copy(), L, W, u, col), (0, 0, math.degrees(a)), fl(c))
def fxstar(M, b, at, n=17, r0=2.6, r1=4., k=8, col='b', parent='root', cross=False):
    """光の輪と先細りの光条の絵"""
    M.bone(b, parent, at); at = np.array(at, float); s = n / M.D / 2; P = pix(star(n, r0, r1, k), IRN, pal={'#': lambda q: gc(col, 5.8), 'o': lambda q: gc(col, 4.)})
    for i in range(2 if cross else 1): M.C(b, f'{b}_{i + 1}', at - [s, s, .25], at + [s, s, .25], P, (0, 90 * i, 0), fl(at)); share(M, (b, 'st'))
def fxshards(M, b, at, n=6, r=2., L=2.5, w=1., cols='b', parent='root', up=1.):
    """外へ飛び散るガラス片の束 (上と外へ向く)"""
    M.bone(b, parent, at); at = np.array(at, float)
    for k in range(n):
        a = 360 / n * k; t = math.radians(a); h = L * (1 if k % 2 else .7); h = round(h * 2) / 2; p = fl(at + [math.sin(t) * r, 0, -math.cos(t) * r]); c = cols[k % len(cols)]; M.C(b, f'{b}_{k + 1}', np.array(p) - [w / 2, 0, .25], np.array(p) + [w / 2, h, .25], shardp(c, p[1], p[1] + h, p[0], w, 0, rim=False), (-38 * up, -a, 0), p); share(M, (b, k % 2, c)) if 0 else None
def fxhalo(M, b, at, R, cols='b', n=8, parent='root', ring_=1.6):
    """床に寝かせる薔薇窓の輪の絵 (上と下から見える)"""
    M.bone(b, parent, at); at = np.array(at, float); 
    def f(q):
        if q.face not in ('up', 'down'): return None
        x, z = q.x - at[0], q.z - at[2]; r = math.hypot(x, z); a = (math.atan2(x, z) / 2 / math.pi) % 1
        if r > R or r < R - ring_: return None
        k = int(a * n); t = abs(a * n % 1 - .5) * 2; return gc(cols[k % len(cols)], 6. if r > R - .55 else 3.6) if r > R - .55 or t < (r - R + ring_) / (ring_ - .5) else None
    M.C(b, b + '_p', at - [R, .25, R], at + [R, .25, R], cut(f))
def finish(M, fn=None):
    snap(M); os.makedirs(f'{HERE}/{M.name}', exist_ok=True); settle(M); M.save(f'{HERE}/{M.name}', fn(M) if fn and '--rest' not in sys.argv else ()); print('部品', len(M.cubes))
