"""晶石の霊廟の敵に共通の色・塗り・結晶の部品。塗りが4つ目の値を返したドットは発光用画像 (_glow.png) にも入る。"""
import math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from bbgen import Model, rnd, mix, mul, rot, euler

ST = [(40, 37, 47), (62, 57, 69), (87, 80, 94), (110, 102, 115), (138, 130, 141)]       # 紫がかった石: 暗 -> 明
BR = [(66, 52, 44), (94, 76, 58), (122, 105, 80), (152, 143, 114)]                    # くすんだ青銅
TE = [(20, 32, 38), (30, 47, 53), (42, 65, 68), (56, 84, 85)]                         # 布
LE = [(50, 28, 26), (74, 42, 36), (98, 58, 47), (124, 80, 62)]                        # 革
WD = [(52, 36, 20), (78, 55, 28), (104, 76, 38), (130, 98, 54)]                       # 弓の木
MO = [(58, 68, 34), (78, 92, 40), (102, 116, 54)]                                     # 苔
PU = [(72, 62, 196), (118, 70, 214), (172, 108, 232), (208, 156, 242), (238, 214, 248)]   # 結晶 紫: 根元 -> 先
CY = [(66, 86, 200), (62, 128, 206), (76, 180, 204), (120, 220, 212), (204, 246, 236)]    # 結晶 水色
VOID = (17, 18, 25)
SHADE = dict(north=1.1, east=1.2, west=1.2, south=1.1, down=1.25)

def ramp(cs, v):
    v = max(0, min(len(cs) - 1, v)); k = int(v); return cs[k] if k == len(cs) - 1 else mix(cs[k], cs[k + 1], v - k)
def F(q): return ord(q.face[0])
def edge(q): return min(q.i, q.w - 1 - q.i), q.j, q.h - 1 - q.j
def lit(c): return (*c, 1)

def patch(q, k=3.6):
    """なめらかな乱数 (0-1)。小さい値の所が、つながった苔の塊になる。"""
    x, y = q.i / k, q.j / k; i, j = int(x), int(y); u, v = x - i, y - j; g = lambda a, b: rnd(i + a, j + b, q.n, F(q), 7)
    return (g(0, 0) * (1 - u) + g(1, 0) * u) * (1 - v) + (g(0, 1) * (1 - u) + g(1, 1) * u) * v + .1 * (rnd(q.i, q.j, q.n, F(q), 8) - .5)
def stone(moss=0.0, carve=False, lift=0.0, trim=''):
    """石。carve: 四角い渦の彫り。trim: b=下端 t=上端 s=左右 を青銅の縁にする (太さ1ドット)。"""
    def f(q):
        e, t, b = edge(q); side = q.face not in ('up', 'down')
        if side and (('b' in trim and b == 0) or ('t' in trim and t == 0) or ('s' in trim and e == 0)): return bronze(q)
        r = rnd(q.i // 2, q.j // 2, q.n, F(q)); r2 = rnd((q.i + 1) // 3, q.j, q.n, F(q), 5)
        v = 2 + lift + (.7 if r > .78 else -.75 if r < .2 else 0) + (.35 if r2 > .8 else -.35 if r2 < .15 else 0)
        if side and min(q.w, q.h) >= 4:
            v += .8 if t == 0 else -.6 if b == 0 else 0
        if carve and side and q.w >= 6 and q.h >= 6:
            m = min(e, t, b)
            if m == 1 and not (b == 1 and q.i > q.w * .6) and rnd(q.i // 3, q.j // 3, q.n, F(q), 9) > .22: v = .75   # 外の溝 (所々が欠ける)
            elif m == 0: v += .5
            elif m == 3 and q.w >= 8 and t == 3: v = 1.1                                 # 内側の短い溝
        if q.face == 'up': v += .5
        if q.face == 'down': v = .6
        c = ramp(ST, v)
        if moss:
            if patch(q) < moss: c = MO[int(rnd(q.i // 2, q.j, q.n, 3) * 2.99)]
        return c
    return f
def tone(cs, cell=(2, 2), base=None):
    m = (len(cs) - 1) / 2 if base is None else base
    def f(q):
        r = rnd(q.i // cell[0], q.j // cell[1], q.n, F(q)); v = m + (.7 if r > .75 else -.7 if r < .25 else 0)
        if q.h >= 3 and q.face not in ('up', 'down'): v += .6 if q.j == 0 else -.6 if q.j == q.h - 1 else 0
        if q.face == 'up': v += .5
        if q.face == 'down': v = .3
        return ramp(cs, v)
    return f
bronze, teal, leather, wood = tone(BR, base=1.8), tone(TE, (2, 3)), tone(LE, (3, 1)), tone(WD, (1, 2))

def crystal_paint(cs, y0, y1, tipped=False):
    """根元が青く、先ほど明るい。縦のすじと、所々の光る1ドット。"""
    def f(q):
        t = (q.y - y0) / max(.01, y1 - y0)
        v = .5 + 3.0 * t + (rnd(q.i, q.n, F(q)) - .5) * 1.3 + (rnd(q.i, q.j, q.n, F(q)) - .5) * .9
        if q.face == 'up': v = 3.7 - .7 * (q.i / max(1, q.w - 1)) * (q.w > 1) - 1.7 * (q.j / max(1, q.h - 1)) * (q.h > 1) + .6 * (rnd(q.i, q.j, q.n) - .5)
        if tipped: v += .6
        return lit(ramp(cs, v))
    return f
def aim(d, twist=0):
    """ローカルの +Y を向き d に合わせる ZYX 角。"""
    y = np.array(d, float); y /= np.linalg.norm(y); h = np.array([0, 0, 1.]) if abs(y[2]) < .9 else np.array([1., 0, 0])
    x = np.cross(y, h); x /= np.linalg.norm(x); m = np.stack([x, y, np.cross(x, y)], 1); a = math.radians(twist)
    return euler(m @ np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]))
def crystal(M, b, name, p, d, w, L, cs, tip=0, twist=20, sink=.5):
    """p から向き d に生える結晶。w: 太さ L: 長さ tip: 先端の細い段の長さ。sink だけ根元を埋める。"""
    x, y, z = p; r = aim(d, twist); y0, y1 = y - sink, y + L
    M.C(b, name, (x - w / 2, y0, z - w / 2), (x + w / 2, y1, z + w / 2), crystal_paint(cs, y0, y1 + tip), r, p)
    for n, k in enumerate((.7, .35) if tip and w >= 2 else (.6,) if tip else ()):          # 細くなる先端
        k = max(.5, round(w * k * 2) / 2); a = y1 + tip * n; M.C(b, name + '_tip' + 'ab'[n], (x - k / 2, a - .01, z - k / 2), (x + k / 2, a + tip, z + k / 2), crystal_paint(cs, y0, y1 + tip, True), r, p)
