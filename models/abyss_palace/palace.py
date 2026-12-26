"""灯の無い宮殿 (abyss_palace) の敵と置物に共通の色・塗り・部品。
影の体に夜会の黒い礼服と金の仮面。裾と髪の先は溶けた黒い蝋のようにほどける。光るのは食べ残された橙の火だけで、置物の聖なる火は白に近い金。色は依頼書の表のとおり。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(HERE); sys.path[:0] = [HERE, TOP, TOP + '/abyss_cathedral']
from cathedral import *
import cathedral as _C
import gaol as _G
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE]
SB = [(4, 3, 7), (7, 6, 11), (13, 11, 19), (21, 18, 29), (32, 27, 41), (43, 37, 54), (64, 55, 80)]                 # 影の体 (#07060b #15121d #2b2536)
DR = [(16, 9, 18), (26, 15, 28), (41, 23, 43), (58, 31, 60), (80, 45, 78), (106, 60, 98), (142, 88, 130)]          # 礼服とドレス (#1a0f1c #3a1f3c #6a3c62)
EM = [(84, 28, 6), (138, 52, 8), (188, 94, 20), (240, 138, 36), (250, 176, 84), (255, 216, 144), (255, 241, 208)]  # 食べ残された火 (#8a3408 #f08a24 #ffd890)
MR = [(10, 12, 17), (16, 20, 28), (36, 43, 55), (60, 70, 86), (112, 126, 142), (184, 196, 208), (226, 234, 240)]   # 黒い鏡 (#10141c #3c4656 #b8c4d0)
HF = [(150, 100, 36), (200, 144, 56), (232, 194, 112), (255, 233, 168), (255, 246, 212), (255, 255, 255)]          # 聖なる火 (#c89038 #ffe9a8 #ffffff)
VOID = (3, 2, 6); _G.VOID = _C.VOID = VOID; void = lambda q: VOID; _G.NV_ = SB
SH = dict(north=1.04, east=.94, west=.94, south=1.0, up=1.06, down=1.0)
# 依頼書の色の明るさをそのまま使うと闇で沈むので、面ごとの差を大きく取る
def em(v, k=1): c = ramp(EM, v); return (*c[:3], k)
def hf(v, k=1): c = ramp(HF, v); return (*c[:3], k)
def clad(cs, l=0., b=3.): return lambda q: ramp(cs, b + l)
def shade(l=0., k=1., seed=0, rim=1):
    """影の体: 上の面ほど明るく、縁に細い照り。煙のような縦のむらが下へ流れる"""
    def f(q):
        u = (q.j + .5) / q.h; n = noise(q, 5, 21 + seed) - .5
        if q.face == 'up': v = 5. + n * 1.2
        elif q.face == 'down': v = .6 + n * .5
        else:
            a = ax_(q) * 2 + 80; w = math.sin(a * .55 + 2.2 * noise(q, 6, 5) + q.y * .25 + q.n); v = dict(north=4.1, south=3., east=3.4, west=3.4)[q.face] - 1.5 * u * k + n * 1.3 + .45 * w
        return ramp(SB, v + bev(q, rim) * .75 + l + (rnd(q.i, q.j, q.n) - .5) * .25)
    return f
def satin(l=0., k=4.5, hem=None, hw=1, seed=0, cs=DR, line=0):
    """繻子の布: ひだの山に細い照り、谷は深い。hem: 裾の帯 (G=ひび割れた金 / E=橙の光の細い線)"""
    b = 3.1 if cs is DR else 3.3
    def f(q):
        if q.face == 'up': return ramp(cs, b + 1.2 + l)
        if q.face == 'down': return ramp(cs, .5)
        d = q.h - 1 - q.j
        if hem == 'G' and d < hw: return ramp(AU, (4.2 if d == hw - 1 else 2.8) + (rnd(q.i // 2, q.n) - .5) * 1.4) if rnd(q.i // 3, q.n, F(q), 5) > .14 else ramp(SB, 1.)
        if hem == 'E' and d < hw: return em(3.4)
        a = ax_(q) * 2 + 60; p = a / k + .3 * math.sin(q.y * .3 + seed) + rnd(seed, q.n) * 6; s = math.sin(2 * math.pi * p); v = b + l + (1.7 * s ** 3 if s > 0 else 1.1 * s) - 1. * q.j / q.h
        return ramp(cs, v + (.7 if q.j == 0 else 0) + (rnd(q.i, q.j // 3, q.n) - .5) * .35)
    return f
def damask(paint, cs=DR, s=7, v=1.1, rows=('...#...', '..###..', '.#.#.#.', '##.#.##', '.#.#.#.', '..###..', '...#...'), seed=0):
    """織り柄: 花の形の浮き織りが布の上にうっすら出る"""
    n = len(rows)
    def f(q):
        c = paint(q)
        if flat_(q) or c is None: return c
        a, b = int(math.floor(ax_(q) * 2 + 1e-6)) + 400, int(math.floor(q.y * 2 + 1e-6)) + 400; g = b // (s + 2); a += (g % 2) * (s + 2) // 2; i, j = a % (s + 2), b % (s + 2)
        return mix(c[:3], cs[5], .34 * v) if i < n and j < n and rows[j][i] == '#' else c
    return f
def melt(paint, y0, amp, seed=0, step=1.5, hem=None, k=2.2, drop=.35):
    """溶けた黒い蝋の裾: 細い雫が長さを変えて垂れ、ところどころ切れて粒になる。y0: 一番長い雫の先"""
    def f(q):
        if q.face == 'down': return None
        if q.face == 'up': return paint(q)
        if q.w < 2: return paint(q) if q.y > y0 + amp else None
        a = ax_(q) + 90; b = a / step; i = int(b); t = (b % 1 - .5) * 2; r = rnd(i, seed, 5) ** k; top = y0 + amp; d = q.y - top; L = amp * r
        if d > .25 * math.cos(t * 1.4): return ramp(hem, 3.8 + (rnd(q.i // 2, seed) - .5)) if hem and d < .8 else paint(q)
        w = 1.05 * (1 - .55 * min(1, -d / max(.3, L)))
        if -d <= L and abs(t) < w: 
            if drop and r > .45 and L * .62 < -d < L * .62 + .55: return None                                       # 雫が切れて離れる
            return ramp(SB, 3.6 - 1.6 * (-d / amp) + (1. if t < -.3 else 0))
        return None
    return cut(f)
def trap(paint, w0, k, y0, c=0., lo=None):
    """裾広がり: 高さ y0 で幅 w0、下へ行くほど k ずつ広い"""
    def f(q):
        if q.face in ('up', 'down'): return None
        if q.w < 2: return None
        a = ax_(q) - c; w = w0 + k * (y0 - q.y); return None if (abs(a) if lo is None else a if c >= 0 else -a) > w else paint(q)
    return cut(f)
def flip(M, src, dst):
    """左右で鏡写しの部品に、右のテクスチャを裏返して使わせる"""
    I = {c['name'][len(src):]: i for i, c in enumerate(M.cubes) if c['name'].startswith(src)}
    for c in M.cubes:
        if c['name'].startswith(dst) and c['name'][len(dst):] in I and c['mirror_of'] is None: c['mirror_of'] = I[c['name'][len(dst):]]
def goldm(l=0., crack=.1):
    """仮面の金: なめらかな丸みの照りと、細いひび"""
    def f(q):
        c = cracks(q, 4.2, 15) if min(q.w, q.h) >= 5 else 9
        if crack and c < crack * 1.8: return ramp(AU, .3)
        a, b = (q.i + .5) / q.w, (q.j + .5) / q.h; return ramp(AU, (4.6 if q.face == 'up' else 1.4 if q.face == 'down' else 4.7 - 1.7 * b - .8 * abs(a - .4)) + l + bev(q) * .5 + (noise(q, 3, 6) - .5) * .7)
    return f
def mirr(l=0., seed=0, edge_=None):
    """黒い鏡: 斜めの映り込みの帯と、細いひび"""
    def f(q):
        if flat_(q) and min(q.w, q.h) < 3: return ramp(MR, 3 + l)
        if edge_ and min(edge(q)) < 1: return edge_(q)
        d = (q.x if q.face in ('north', 'south') else q.z) * .8 + q.y; t = (d + 40 + 3 * rnd(seed, q.n)) % 9.; v = 1.7 + l + (2.4 if t < 1.1 else 1.2 if 1.9 < t < 2.5 else 0) + 1.2 * (1 - q.j / q.h) + (noise(q, 7, 3 + seed) - .5) * .8; c = cracks(q, 8, 30 + seed)
        return ramp(MR, 5.4) if min(q.w, q.h) > 9 and c < .3 and noise(q, 8, seed) > .55 else ramp(MR, v)
    return f
def gline(paint, sides='s', v=3.4, k=1, faces=('north', 'south', 'east', 'west'), gap=.0, w=1):
    """縁に細い光の線を引く。sides: s 左右 / l 左 / r 右 / t 上 / b 下"""
    def f(q):
        c = paint(q)
        if c is None or q.face not in faces: return c
        d = min(q.i if 's' in sides or 'l' in sides else 99, q.w - 1 - q.i if 's' in sides or 'r' in sides else 99, q.j if 't' in sides else 99, q.h - 1 - q.j if 'b' in sides else 99)
        return em(v + (rnd(q.i, q.j, q.n) - .5) * .8, k) if d < w and rnd((q.i + q.j) // 3, q.n, F(q), 77) >= gap else c
    if getattr(paint, 'cut', 0): f.cut = True
    return f
def paper(sil, v=3.2, cs=SB, line=None, holes=None, faces=('north', 'south'), axis='x', lit_=1., lw=.5, back=None, dirs='lrud'):
    """切り絵: sil(x, y) が真の所だけ残す。縁の 1 ドットは橙に光る線 (line=強さ)。holes(x, y): 抜く所"""
    def on(x, y): return sil(x, y) and not (holes and holes(x, y))
    def f(q):
        if q.face not in faces: return None
        x, y = (q.x if axis == 'x' else q.z), q.y
        if not on(x, y): return None
        E_ = [d for d, (a, b) in dict(l=(-lw, 0), r=(lw, 0), u=(0, lw), d=(0, -lw), o=(lw if x > 0 else -lw, 0)).items() if not sil(x + a, y + b)]
        if line is not None and any(d in dirs for d in E_): return em(line + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .9, lit_)
        if line is not None and E_ and E_ != ['o']: return ramp(cs, v + 1.5)
        if holes and (holes(x - lw, y) or holes(x + lw, y) or holes(x, y - lw) or holes(x, y + lw)): return ramp(AU, 3.2)
        if q.face == 'south' and back is not None: return ramp(cs, back + (rnd(q.i, q.j) - .5) * .4)
        return ramp(cs, v + (noise(q, 6, 9) - .5) * 1.2 + (rnd(q.i, q.j, q.n) - .5) * .3)
    return cut(f)
def poly(P):
    """多角形の内側か"""
    P = [(float(a), float(b)) for a, b in P]
    def f(x, y):
        c = False
        for (x0, y0), (x1, y1) in zip(P, P[1:] + P[:1]):
            if (y0 > y) != (y1 > y) and x < (x1 - x0) * (y - y0) / (y1 - y0) + x0: c = not c
        return c
    return f
def eyeh(cx, cy, a, b, tilt=0.):
    """仮面の目の穴 (アーモンド形) の内側の深さ。外は負"""
    def f(x, y): x, y = x - cx, y - cy; c, s = math.cos(math.radians(tilt)), math.sin(math.radians(tilt)); u, v = x * c + y * s, -x * s + y * c; return 1 - (abs(u) / a) ** 1.6 - (abs(v) / b) ** 1.6
    return f
def eyec(e, dark=1.4, v=4.3):
    """目の穴の色: まわりは真っ黒な穴、奥に橙の火。穴の外は None"""
    return em(v) if e > .62 else em(v - 1.3) if e > .3 else VOID if e > -dark * .35 else ramp(AU, .3) if e > -dark else None
def sil_rows(rows, x0, y1, s=.5): return lambda x, y: 0 <= int((y1 - y) / s) < len(rows) and 0 <= int((x - x0) / s) < len(rows[0]) and x >= x0 and y <= y1 and rows[int((y1 - y) / s)][int((x - x0) / s)] != '.'
def fire(M, b, name, c, w, h, seed=0, cs=None, lo=.6, n=2, a0=45, hi=6.4):
    """火: 雫形の炎の板を十字に。根元は白く、先は色が濃い。cs: EM=食べ残された火 / HF=聖なる火"""
    cs = cs or EM; c = np.array(c, float); g = 1 / M.D; w, h = max(2 * g, round(w / 2 / g) * 2 * g), max(3 * g, round(h / g) * g); hi = min(hi, len(cs) - 1)
    def f(q):
        if q.face not in ('north', 'south'): return None
        u = (q.y - c[1]) / h; s = .24 * math.sin(u * 5 + seed) * u; x = (q.x - c[0]) / (w / 2) - s; r = (math.sin(math.pi * min(1, u * 1.35 + .16)) if u < .26 else (1 - (u - .26) / .74) ** .75) if 0 <= u <= 1 else 0
        if abs(x) > r * (1.05 - .25 * rnd(int(q.y * 2), seed, 3)): return None
        return (*ramp(cs, max(lo, hi - (hi - lo) * .72 * u - 1.7 * abs(x) / max(.15, r)))[:3], 1)
    f = cut(f)
    for k in range(n): M.C(b, f'{name}_{"abc"[k]}', c + [-w / 2, .03 * k, -g / 2], c + [w / 2, h + .03 * k, g / 2], f, (0, a0 + 180 / n * k, 0), fl(c)); share(M, ('fire', w, h, seed, len(cs)))
def ember(v=4.2, cs=None):
    """燃える火のかたまり"""
    cs = cs or EM
    return lambda q: (*ramp(cs, v + (.8 if q.face == 'up' else -.8 if q.face == 'down' else .9 - 1.6 * (q.j + .5) / q.h) + (noise(q, 2.5, 8) - .5) * 2 + (rnd(q.i, q.j, q.n) - .5) * .5)[:3], 1)
def burnt(paint, thr=.55, cell=6., seed=0, v=4., wide=.5):
    """ひび割れて奥の火がにじむ体"""
    def f(q):
        c = cracks(q, cell, 50 + seed); g = noise(q, 9, 60 + seed); p = paint(q)
        if p is None or q.face == 'down': return p
        w = wide * (.35 + g)
        if g > thr - .28 and c < w: return em(v + 1.6 * (g - .5) - 1.6 * c / max(.1, w))
        if g > thr - .28 and c < w + .55: return (*mix(p[:3], EM[1], .55), .5)
        return p
    return f
def emcut(M, at, R, w=6., K=6., b='fx_slash', n=9, span=105, th=.0):
    """斬撃の光: 燃えかすの弧。前の縁は白く、後ろは千切れて火の粉になる。先端が +X"""
    M.bone(b, 'root', at); at = np.array(at, float); g = 1 / M.D; q_ = lambda v: max(g, round(v / g) * g)
    for k in range(n):
        u = (k + .5) / n; f = math.sin(math.pi * min(1, .1 + .74 * u)) ** 1.15; a = math.radians(-span * (1 - u)); W = q_(w * f / K); r = R / K - W / 2; L = max(2 * g, math.ceil(2 * math.pi * R / K * span / 360 / n * 1.08 / g) * g); c = np.round(at + [math.cos(a) * r, math.sin(a) * r, 0], 3)
        def mk(c_, L_, W_, u):
            def p(q):
                if q.face not in ('north', 'south'): return em(3)
                t = ((q.x - c_[0]) / W_ + .5); e = rnd(q.i, q.j, k, 3)
                return None if t < (1 - u) * .75 and e > .15 + t + u * .6 else em(1.6 + 2.6 * u + 2.2 * t * t + (e - .5) * .7)
            return cut(p)
        M.C(b, f'{b}_{k + 1}', c - [W / 2, L / 2, g / 2 + .004 * (k % 2)], c + [W / 2, L / 2, g / 2 + .004 * (k % 2)], mk(c.copy(), L, W, u), (0, 0, math.degrees(a)), fl(c))
def fxsparks(M, b, at, n=8, r=2., L=2.5, w=1., parent='root', cs=None):
    """外へ飛び散る火の粉の束"""
    cs = cs or EM; M.bone(b, parent, at); at = np.array(at, float)
    for k in range(n):
        a = 360 / n * k; t = math.radians(a); h = max(1, round(L * (1 if k % 2 else .65) * 2) / 2); p = fl(at + [math.sin(t) * r, .02 * k, -math.cos(t) * r])
        def f(q, p=p, h=h): u = (q.y - p[1]) / h; return None if q.face not in ('north', 'south') or abs(q.x - p[0]) > w / 2 * (1.05 - u) + .1 else (*ramp(cs, len(cs) - 1.2 - 3.2 * u)[:3], 1)
        M.C(b, f'{b}_{k + 1}', np.array(p) - [w / 2, 0, .25], np.array(p) + [w / 2, h, .25], cut(f), (-40, -a, 0), p)
def fxglow(M, b, at, n=17, r0=0., r1=2.6, k=8, parent='root', cs=None):
    """ふくらむ光の玉と光条の絵"""
    cs = cs or EM; M.bone(b, parent, at); at = np.array(at, float); s = n / M.D / 2; M.C(b, b + '_1', at - [s, s, .25], at + [s, s, .25], pix(star(n, r0, r1, k), IRN, pal={'#': lambda q: (*cs[-1][:3], 1), 'o': lambda q: (*cs[len(cs) // 2 + 1][:3], 1)}))
def claw(M, b, name, p, d, w, L, paint, n=(0, 0, 1), k=2):
    """先細りの爪: k 段"""
    p = np.array(p, float); d = unitv(np.array(d, float)); r = euler(basis(d, n)); o = fl(p)
    for i in range(k):
        a, z = L * i / k, L * (i + 1) / k; v = max(.5, round(w * (1 - i / k * .7) * 2) / 2); M.C(b, f'{name}_{i + 1}', p + [-v / 2, a - .1 * i, -v / 2], p + [v / 2, z, v / 2], paint, r, o)
HS = [(112, 106, 122), (141, 135, 148), (176, 168, 178), (207, 198, 204), (226, 218, 224), (244, 238, 240), (252, 249, 249)]  # 聖火台の石 (#8d8794 #cfc6cc #f4eef0)
def hstone(l=0., seed=0, gold=None):
    """聖火台の石: 面ごとの明るさ + 角の光 + まばらな筋。gold: 縁に金の線を入れる辺"""
    def f(q):
        if gold and ((('t' in gold) and q.j == 0) or (('b' in gold) and q.j == q.h - 1) or (('s' in gold) and q.i in (0, q.w - 1))): return ramp(AU, 4.4 - .9 * (q.j / max(1, q.h - 1)))
        v = 3.1 + l + {"up": 1.1, "down": -1.6, "north": .15, "south": -.35}.get(q.face, -.3) - .8 * (q.j / max(1, q.h - 1)) * (q.face not in ('up', 'down')) + (rnd(q.i // 2, q.j // 2, seed) - .5) * .5
        if min(q.i, q.w - 1 - q.i) == 0 or q.j == 0: v += .7
        if abs(((q.x * .8 + q.y * .55 + q.z * .6 + seed * 1.7) % 7) - 3.5) < .16: v -= 1.1
        return ramp(HS, v)
    return f
def finish(M, fn=None):
    snap(M); os.makedirs(f'{HERE}/{M.name}', exist_ok=True); settle(M); M.save(f'{HERE}/{M.name}', fn(M) if fn and '--rest' not in sys.argv else ()); print('部品', len(M.cubes))
