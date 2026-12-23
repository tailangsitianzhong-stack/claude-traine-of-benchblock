"""大海の雫の敵に共通の色・塗り・部品 (海の石・サンゴ・フジツボ・水)。lit() の色を返したドットは発光用画像 (_glow.png) にも入る。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(HERE), os.path.join(os.path.dirname(HERE), 'crystal_mausoleum'), os.path.join(os.path.dirname(HERE), 'ember_fortress')]
from ember import *
from ember import noise
HERE = os.path.dirname(os.path.abspath(__file__))

OS = [(26, 38, 48), (54, 72, 80), (82, 104, 110), (110, 134, 136), (152, 172, 168)]          # 海の石
DS = [(16, 22, 34), (28, 38, 52), (42, 56, 72), (60, 78, 92)]                           # 関節の暗い石
AQ = [(26, 66, 112), (36, 108, 164), (62, 160, 204), (120, 212, 230), (206, 248, 252)]  # 光る水・結晶
JE = [(40, 88, 112), (62, 128, 148), (94, 168, 180), (142, 206, 208), (206, 240, 238)]  # くらげの体
CO = [(116, 48, 50), (166, 76, 70), (208, 110, 98), (240, 160, 140)]                    # サンゴ 赤
PK = [(120, 40, 74), (174, 66, 104), (212, 104, 138), (240, 158, 178)]                  # サンゴ 桃
OR = [(134, 64, 34), (194, 100, 54), (232, 144, 84), (248, 184, 124)]                   # サンゴ 橙
GR = [(16, 78, 74), (32, 122, 106), (66, 168, 140), (120, 208, 172)]                    # サンゴ 緑
SC = [(84, 84, 82), (118, 118, 110), (152, 150, 138), (186, 180, 162)]                  # 二枚貝の殻
BT = [(88, 74, 64), (150, 128, 108), (206, 184, 156)]                                   # フジツボ
CU = [(92, 56, 38), (142, 92, 60), (188, 134, 90), (226, 180, 130)]                     # 銅
RS = [(44, 34, 34), (72, 54, 50), (102, 78, 70), (136, 106, 94)]                        # 錆びた鉄
VG = [(20, 58, 62), (34, 92, 92), (56, 128, 122), (92, 164, 152)]                       # 緑青
WO = [(58, 40, 32), (88, 62, 46), (122, 88, 62), (154, 116, 82)]                        # 杖の木
CLP = [(36, 32, 72), (56, 48, 104), (80, 70, 138), (108, 98, 166)]                      # 布 紫
CLT = [(22, 62, 82), (34, 96, 112), (54, 134, 140), (92, 172, 166)]                     # 布 青緑
MOS = [(58, 72, 40), (84, 100, 50), (112, 126, 66)]                                     # 藻
VOID = (10, 16, 26)
OCEAN_SHADE = dict(north=1.12, east=1.16, west=1.16, south=1.1, up=1.06, down=1.2)
def glo(v, cs=AQ): return lit(ramp(cs, v))

def rock(moss=.1, tan=.0, pink=0.0, lift=0.0, cs=OS, cell=2, outline=True, py=None):
    """まだらの海の石。moss: 藻 / tan: 黄土の斑 / pink: サンゴが付いた割合 (py=(y0, y1) なら y0 ほど濃い) / cell: むらの大きさ"""
    def f(q):
        e, t, b = edge(q); side = q.face not in ('up', 'down'); big = min(q.w, q.h) >= 4; m = min(e, t, b); s = (rnd(q.i // cell, q.j // cell, q.n, F(q)) - .5); u = rnd(q.i, q.j, q.n, F(q)) - .5
        if pink and q.face != 'up':
            p = pink * (1 if py is None else max(0, 1 - (q.y - py[0]) / (py[1] - py[0]))) * 1.5
            if noise(q, 3.2, 13) + u * .25 < p: return ramp(CO, 1.5 + 1.4 * s + u * .7 + (.6 if t == 0 else 0))
        v = 1.95 + lift + s * 1.25 + u * .55
        if q.face == 'up': v += .75 + (.4 if big and m == 0 else 0)
        elif q.face == 'down': v = .5
        elif big and outline: v += .95 if t == 0 else -.85 if b == 0 else .4 if e == 0 else 0
        c = ramp(cs, v); h = rnd((q.i + 1) // (cell + 1), (q.j + q.n) // cell, q.n, F(q), 77)                    # 色みのむら: 青緑・紫がかった灰
        if h > .74: c = mix(c, (74, 122, 122), .38)
        elif h < .16: c = mix(c, (74, 78, 112), .34)
        if moss and q.face != 'down' and noise(q, 3.6, 3) < .08 + moss * (.75 if q.face == 'up' else .55) and rnd(q.i, q.j, q.n, 5) > .15: return ramp(MOS, .3 + v * .55)
        if tan and m > 0 and noise(q, 3.3, 6) < .07 + tan * .5: return mix(ramp(BT, .7 + 1.1 * rnd(q.i, q.j, 3)), (206, 150, 84), .45)
        return c
    return f
dark = lambda q: ramp(DS, 1.3 + (rnd(q.i // 2, q.j // 2, q.n, F(q)) - .5) * 1.1 + (.7 if q.face == 'up' else -.6 if q.face == 'down' else .4 if q.j == 0 else 0))
def seams(paint, fn, col=None):
    """fn(q) が真の所を暗い目地にする"""
    return lambda q: (col or ramp(OS, .15 + .4 * rnd(q.i, q.j, q.n))) if fn(q) else paint(q)
def water(lo=.8, hi=3.4, axis='y', a=0.0, b=1.0, glow=True, cs=AQ, rim=.9, k=3.0, streak=0):
    """光る水・氷のような結晶。a から b へ明るくなり、縁と斜めの反射が光る。streak: 縦のすじの強さ"""
    def f(q):
        u = max(0, min(1, (getattr(q, axis) - a) / ((b - a) or 1))); m = min(edge(q)); big = min(q.w, q.h) >= 4
        v = lo + (hi - lo) * u + (noise(q, k, 4) - .5) * 1.9 + (rnd(q.i, q.j, q.n, F(q)) - .5) * .5 + (rnd(q.i, q.n, F(q), 3) - .5) * streak
        if big: v += rim if m == 0 else -.25
        if q.face == 'up': v += .5
        if q.face == 'down': v -= .5
        if big and m > 0 and rnd((q.i + q.j) // 2, q.j // 4, q.n, 15) > .93: v += 1.3
        return glo(v, cs) if glow else ramp(cs, v)
    return f
def glass(cs=AQ, base=1.7, spots=.1, glow=True):
    """泡・ガラスの立方体: 縁が明るく、中は暗く、左上に反射"""
    def f(q):
        e, t, b = edge(q); v = 3.7 if min(e, t, b) == 0 else base + .45 + (rnd(q.i, q.j, q.n) - .5) * .5 - .45 * (q.i + q.j) / (q.w + q.h) * 2
        if min(q.w, q.h) >= 4 and q.i in (1, 2) and q.j == 1 or min(q.w, q.h) >= 5 and q.i == 1 and q.j == 2 or rnd(q.i, q.j, q.n, 8) < spots * .4: v = 4
        return glo(v, cs) if glow else ramp(cs, v)
    return f
def coralp(cs, y0, y1):
    """サンゴ: 先ほど明るい、ざらざらの面"""
    def f(q):
        v = .5 + (len(cs) - 2) * (q.y - y0) / (y1 - y0) + (rnd(q.i, q.j, q.n, F(q)) - .5) * .9
        return ramp(cs, v + (.6 if q.face == 'up' else -.5 if q.face == 'down' else .25 if q.face == 'east' else 0))
    return f
BRANCH = dict(                                                                          # (x0, y0, x1, y1) を枝の太さ単位で並べた形
    Y=[(0, 0, 1, 4), (-2, 2, 0, 3), (-2, 3, -1, 5), (0, 4, 1, 6), (1, 3, 2, 4), (2, 3, 3, 6)],
    T=[(0, 0, 1, 5), (1, 1, 2, 2), (2, 1, 3, 4), (-1, 3, 0, 4)],
    S=[(0, 0, 1, 3), (1, 1, 2, 2), (2, 1, 3, 3)],
    W=[(0, 0, 1, 3), (-1, 1, 0, 2), (-2, 1, -1, 4), (0, 3, 1, 5), (1, 2, 2, 3), (2, 2, 3, 5)],
    A=[(0, 0, 1, 3), (-1, 2, 0, 3), (-2, 2, -1, 6), (-3, 4, -2, 5), (-4, 4, -3, 7), (0, 3, 1, 5), (1, 4, 2, 7)])
def coral(M, b, name, p, d, u, kind='Y', cs=CO, tw=0, flip=False, dens=None, th=1.0, z=None):
    """枝サンゴ。p から向き d へ、太さ u の角ばった枝を平面に組む。tw: 軸まわり"""
    x, y, zz = [float(v) for v in p]; R = aim(d, tw); B = BRANCH[kind]; H = max(k[3] for k in B) * u; t = u * th / 2; s = -1 if flip else 1
    for k, (x0, y0, x1, y1) in enumerate(B):
        a, c = sorted((s * (x0 - .5) * u, s * (x1 - .5) * u)); g = .02 * (k % 2)
        M.C(b, f'{name}_{k + 1}', (x + a, y + y0 * u - (.5 * u if k == 0 else 0), zz - t - g), (x + c, y + y1 * u, zz + t + g), coralp(cs, y, y + H), R, (x, y, zz), dens=dens)
def bush(M, b, name, p, u, cs, n=5, seed=0, h=3.0, spread=38, dens=None, d=(0, 1, 0)):
    """低く茂るサンゴ: 根元から外へ開く短い枝。先が一段ずれる"""
    x, y, z = [float(v) for v in p]
    for k in range(n):
        a = 2 * math.pi * (k + .3 * rnd(seed, k)) / max(1, n - 1); s = math.tan(math.radians(spread * (.7 + .5 * rnd(seed, k, 2)))) if k < n - 1 or n < 3 else 0; L = u * max(1, round(h * (.75 + .5 * rnd(seed, k, 3)) / u)); R = aim(np.array(d, float) + [math.cos(a) * s, 0, math.sin(a) * s], 0); P = coralp(cs, y, y + L + u)
        M.C(b, f'{name}_{k + 1}', (x - u / 2, y - u / 2, z - u / 2), (x + u / 2, y + L, z + u / 2), P, R, (x, y, z), dens=dens); M.C(b, f'{name}_{k + 1}t', (x, y + L - u, z - u / 2 + .02), (x + u, y + L + u, z + u / 2 - .02), P, R, (x, y, z), dens=dens)
def barn(M, b, name, p, s=1.5, face='n', h=.5, dens=None, rot=(0, 0, 0), origin=None):
    """フジツボ: 面 (n e w s u) に付いた小さな箱。外の面の中央が黒い穴"""
    k = dict(n=(2, -1), s=(2, 1), e=(0, 1), w=(0, -1), u=(1, 1))[face]; a, z = np.array(p, float) - s / 2, np.array(p, float) + s / 2; a[k[0]], z[k[0]] = sorted((p[k[0]] - .1 * k[1], p[k[0]] + h * k[1])); full = dict(n='north', s='south', e='east', w='west', u='up')[face]
    def f(q):
        if q.face == full and min(edge(q)) >= max(1, q.w // 3): return (30, 24, 26)
        return ramp(BT, 1.2 + (rnd(q.i, q.j, q.n, F(q)) - .5) * 1.1 + (.5 if q.face == full or q.j == 0 else -.2))
    M.C(b, name, a, z, f, rot, origin, dens=dens)
def world(M, b):
    """ボーンの (向き 3x3, 軸の位置)"""
    ch = []
    while b: ch.append(b); b = M.bones[b]['parent']
    R, t = np.eye(3), np.zeros(3)
    for n in reversed(ch): o, pa = np.array(M.bones[n]['origin'], float), M.bones[n]['parent']; t = t + R @ (o - (np.array(M.bones[pa]['origin']) if pa else 0)); R = R @ rot(M.bones[n]['rot'])
    return R, t
def at(M, b, p): R, t = world(M, b); return t + R @ (np.array(p, float) - M.bones[b]['origin'])
def child(M, name, parent, p, Rw):
    """parent の座標 p を軸に、世界での向き Rw のボーンを作る"""
    M.bone(name, parent, p, euler(world(M, parent)[0].T @ Rw))
def inside(poly, x, y):
    r = False
    for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]):
        if (y0 > y) != (y1 > y) and x < (x1 - x0) * (y - y0) / (y1 - y0) + x0: r = not r
    return r
def web(M, b, name, plane, poly, at_, paint, th=1, rot=(0, 0, 0), origin=None, alpha=255, dens=None):
    """多角形に切り抜いた薄い膜。plane 'x': 頂点は (z, y) で厚みが X / 'z': 頂点は (x, y) で厚みが Z / 'y': 頂点は (x, z)。paint(q, u, v) か paint(q)"""
    us, vs = [p[0] for p in poly], [p[1] for p in poly]; g = 1 / (dens or M.D); u0, v0 = math.floor(min(us) / g) * g, math.floor(min(vs) / g) * g; u1, v1 = math.ceil(max(us) / g) * g, math.ceil(max(vs) / g) * g
    ax = dict(x=('z', 'y'), z=('x', 'y'), y=('x', 'z'))[plane]; faces = dict(x=('east', 'west'), z=('north', 'south'), y=('up', 'down'))[plane]
    def f(q): return paint(q) if q.face in faces and inside(poly, getattr(q, ax[0]), getattr(q, ax[1])) else None
    box = dict(x=lambda t, u, v: (t, v, u), z=lambda t, u, v: (u, v, t), y=lambda t, u, v: (u, t, v))[plane]
    M.C(b, name, box(at_ - th / 2, u0, v0), box(at_ + th / 2, u1, v1), f, rot, origin, dens=dens); M.cubes[-1]['alpha'] = alpha
def tube(M, name, parent, pts, ws, paint, split=(0,), n0=(0, 0, 1), bones=None, over=.25, depth_=1.0, dens=None):
    """折れ線 pts (世界の静止座標) に沿って太さ ws の節を並べる。split の節から新しいボーン。n0: 節の南面 (+Z) を向ける向き。戻り値: ボーン名"""
    out = []; par = parent; pts = [np.array(p, float) for p in pts]
    for k, (a, c) in enumerate(zip(pts, pts[1:])):
        if k in split: b = f'{name}_{"abcdef"[len(out)]}'; M.bone(b, par, a); out.append(b); par = b
        d = c - a; L = float(np.linalg.norm(d)); w = ws[k]; e = w * over; g = 1 / (dens or M.D); L0, e0 = round((L + 2 * e) / g) * g - e, e; M.C(b, f'{name}_{k + 1}', (a[0] - w / 2, a[1] - e0, a[2] - w * depth_ / 2), (a[0] + w / 2, a[1] + L0, a[2] + w * depth_ / 2), paint(k), euler(basis(d, n0)), a, dens=dens)
    return out
def geyser(M, b, at_, K, items, dens=None):
    """床から噴き上がる水柱。at_ に 1/K の大きさで隠す。items: (x, z, 外への傾き, 太さ, 高さ) [実際の大きさ]"""
    M.bone(b, 'root', at_); at_ = np.array(at_, float); g = 1 / (dens or M.D)
    for k, (x, z, tilt, w, h) in enumerate(items):
        p = at_ + np.array([x, -1.5, z]) / K; r = math.hypot(x, z) or 1; s = math.tan(math.radians(tilt)); R = aim((x / r * s, 1, z / r * s), 25 * k); w /= K; h /= K; y0 = float(p[1])
        def paint(q, y0=y0, H=h, k=k): u = (q.y - y0) / H; return glo(1.0 + 2.6 * u + (rnd(q.i, k, 3) - .5) * 1.6 + (rnd(q.i, q.j, k, F(q)) - .5) * 1.0)
        w0 = max(g, round(w / g) * g); h0 = max(2 * g, round(h * .62 / g) * g); M.C(b, f'{b}_{k}', (p[0] - w0 / 2, y0, p[2] - w0 / 2), (p[0] + w0 / 2, y0 + h0, p[2] + w0 / 2), paint, R, p, dens=dens)
        if w0 > g: t = max(g, round(w0 * .55 / g) * g); M.C(b, f'{b}_{k}t', (p[0] - t / 2, y0 + h0 - .01, p[2] - t / 2), (p[0] + t / 2, y0 + h0 + max(g, round(h * .38 / g) * g), p[2] + t / 2), paint, R, p, dens=dens)
def finp(cs=CO, base=JE, ray=4):
    """ひれの膜: 根元は水色、先はサンゴ色。すじが走る"""
    def f(q):
        u = min(1, .25 + .9 * q.j / q.h); v = 1.2 + 1.4 * u + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .7; c = mix(ramp(base, 1.6), ramp(cs, v), u)
        return mix(c, ramp(base, 3), .5) if (q.i - .55 * q.j) % ray < 1 else c
    return f
copper, patina, staffw = tone(CU, base=1.8), tone(VG, base=1.7), tone(WO, (1, 3), 1.6)
def setting(cs=CU, inner=AQ):
    """銅枠の宝石 (正面)"""
    def f(q):
        m = min(edge(q)); k = max(1, round(min(q.w, q.h) * .22))
        if q.face != 'north' or m < k: return ramp(cs, 2.4 + (.6 if q.j == 0 or q.i == 0 else -.5 if q.j == q.h - 1 else 0) + (rnd(q.i, q.j, q.n) - .5) * .5)
        if m == k and min(q.w, q.h) >= 7: return ramp(cs, .3)
        return glo(3.9 - 2.4 * (q.i + q.j - 2 * k) / max(1, q.w + q.h - 4 * k), inner)
    return f
