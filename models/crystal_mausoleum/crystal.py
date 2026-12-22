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
MO = [(56, 64, 40), (72, 83, 45), (92, 103, 56)]                                     # 苔
PU = [(72, 62, 196), (118, 70, 214), (172, 108, 232), (208, 156, 242), (238, 214, 248)]   # 結晶 紫: 根元 -> 先
CY = [(66, 86, 200), (62, 128, 206), (76, 180, 204), (120, 220, 212), (204, 246, 236)]    # 結晶 水色
MX = [(116, 226, 228), (84, 150, 226), (126, 98, 228), (186, 134, 240), (238, 216, 250)]   # 結晶 水色 -> 青 -> 紫
GO = [(98, 66, 42), (142, 100, 60), (186, 140, 86), (226, 190, 130)]                  # 明るい金
PL = [(42, 26, 50), (68, 40, 76), (98, 58, 104), (128, 82, 132)]                      # 紫の布
DK = [(25, 25, 33), (39, 39, 49), (55, 53, 66), (73, 70, 83)]                         # 黒い布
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
        v = .3 + 3.2 * t + (rnd(q.i, q.n, F(q)) - .5) * 1.3 + (rnd(q.i, q.j, q.n, F(q)) - .5) * .9
        if q.face == 'up': v = 3.7 - .7 * (q.i / max(1, q.w - 1)) * (q.w > 1) - 1.7 * (q.j / max(1, q.h - 1)) * (q.h > 1) + .6 * (rnd(q.i, q.j, q.n) - .5)
        if tipped: v += .6
        return lit(ramp(cs, v))
    return f
def aim(d, twist=0):
    """ローカルの +Y を向き d に合わせる ZYX 角。"""
    y = np.array(d, float); y /= np.linalg.norm(y); h = np.array([0, 0, 1.]) if abs(y[2]) < .9 else np.array([1., 0, 0])
    x = np.cross(y, h); x /= np.linalg.norm(x); m = np.stack([x, y, np.cross(x, y)], 1); a = math.radians(twist)
    return euler(m @ np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]))
def crystal(M, b, name, p, d, w, L, cs, tip=0, twist=20, sink=.5, u=.5, dens=None):
    """p から向き d に生える結晶。w: 太さ L: 長さ tip: 先端の細い段の長さ。sink だけ根元を埋める。u: 太さの刻み。"""
    x, y, z = p; r = aim(d, twist); y0, y1 = y - sink, y + L
    M.C(b, name, (x - w / 2, y0, z - w / 2), (x + w / 2, y1, z + w / 2), crystal_paint(cs, y0, y1 + tip), r, p, dens=dens)
    for n, k in enumerate((.75, .45) if tip and w >= 2 * u * 2 else (.6,) if tip else ()):   # 細くなる先端
        k = max(u, round(w * k / u) * u); a, tl = y1 + tip * n * .6, tip * (.6 if w >= 4 * u else 1); M.C(b, name + '_tip' + 'ab'[n], (x - k / 2, a - .01, z - k / 2), (x + k / 2, a + tl, z + k / 2), crystal_paint(cs, y0, y1 + tip, True), r, p, dens=dens)

def burst(M, b, at, K, items, dens=None):
    """床から突き出す結晶の束。at に 1/K の大きさで隠す。items: (x, z, 外への傾き, 色 0/1, 太さ, 高さ) [実際の大きさ]"""
    M.bone(b, 'root', at); at = np.array(at, float)
    for k, (x, z, tilt, c, w, h) in enumerate(items):
        p = at + np.array([x, -1.5, z]) / K; r = math.hypot(x, z) or 1; s = math.tan(math.radians(tilt)); d = (x / r * s, 1, z / r * s); w /= K; h /= K; cs = (MX, PU)[c]
        g = 1 / (dens or M.D); w = max(g, round(w / g) * g); h = max(2 * g, round(h / g) * g); q = [float(v) for v in p]; R = aim(d, 25 * k); paint = crystal_paint(cs, q[1], q[1] + h * 1.2)
        M.C(b, f'{b}_{k}', (q[0] - w / 2, q[1], q[2] - w / 2), (q[0] + w / 2, q[1] + h, q[2] + w / 2), paint, R, q, dens=dens)
        if w > g: t = max(g, w / 2); M.C(b, f'{b}_{k}t', (q[0] - t / 2, q[1] + h - .01, q[2] - t / 2), (q[0] + t / 2, q[1] + h + max(g, w / 2), q[2] + t / 2), paint, R, q, dens=dens)
gold, purple, dark = tone(GO, base=1.9), tone(PL, (2, 4), 1.6), tone(DK, (3, 3), 1.6)
def basis(y, z):
    """ローカル +Y を y に、+Z をなるべく z に向ける行列。"""
    y = np.array(y, float); y /= np.linalg.norm(y); z = np.array(z, float); z -= y * (z @ y); z /= np.linalg.norm(z); return np.stack([np.cross(y, z), y, z], 1)
def tatter(paint, y0, amp, step=1.0, seed=0):
    """下端が破れた布。y0 から上へ、列ごとに 0-amp だけ切り取る。"""
    def f(q):
        a = q.x if q.face in ('north', 'south') else q.z
        if q.face == 'down' or (q.face != 'up' and q.y < y0 + amp * rnd((a + 90) / step, seed, 41) ** 1.4): return None
        return paint(q)
    return f
SP7 = ['#######', '#.....#', '#.###.#', '#.#...#', '#.#####', '#......', '#######']
SP5 = ['#####', '#...#', '#.#.#', '#.###', '#....']
def spiral(q, i0, j0, big=False, flip=False):
    """(i0, j0) を左上とする四角い渦の線上か。"""
    P = SP7 if big else SP5; i, j = q.i - i0, q.j - j0
    return 0 <= i < len(P) and 0 <= j < len(P) and P[j][len(P) - 1 - i if flip else i] == '#'
def brick(moss=0.0, h=5, w=9, lift=0.0):
    """石積み。目地は暗く、石ごとに明るさを変える。"""
    def f(q):
        if q.face in ('up', 'down'): return stone(moss, lift=lift - (.3 if q.face == 'up' else 0))(q)
        a = q.i + (w // 2 if (q.j // h) % 2 else 0) + q.n * 3; jj, ii = q.j % h, a % w; r = rnd(a // w, q.j // h, q.n, F(q), 51)
        v = 2.05 + lift + (r - .5) * .9 + (rnd(q.i // 2, q.j // 2, q.n, F(q)) - .5) * .7
        if (jj == h - 1 and q.j < q.h - 1) or (ii == w - 1 and 0 < q.i < q.w - 1): v = .75
        elif jj == 0: v += .55
        elif q.j == q.h - 1: v -= .6
        return MO[int(rnd(q.i // 2, q.j, q.n, 3) * 2.99)] if moss and patch(q, 4.5) < moss else ramp(ST, v)
    return f
def shine(cs, axis='y', a=0.0, b=1.0, seed=0, lo=.3, hi=3.6, blob=2):
    """a から b へ明るくなる結晶。大きな面用に、塊のむらと明るい縁を付ける。"""
    def f(q):
        t = (getattr(q, axis) - a) / (b - a); e = min(q.i, q.w - 1 - q.i, q.j, q.h - 1 - q.j)
        v = lo + (hi - lo) * t + (rnd(q.i // blob, q.j // blob, q.n, F(q), seed) - .5) * 1.5 + (rnd(q.i, q.j, q.n, seed) - .5) * .5
        if min(q.w, q.h) >= 4: v += .8 if e == 0 else -.3 - (.35 if e == 1 else 0)
        return lit(ramp(cs, v))
    return f
def jewel(cs):
    """金枠の宝石: 縁1ドットが金。"""
    def f(q):
        if q.face != 'north' or min(edge(q)) == 0: return gold(q)
        return lit(ramp(cs, 3.6 - 2.6 * (q.i + q.j - 2) / max(1, q.w + q.h - 6) + .7 * (rnd(q.i, q.j, q.n) - .5)))
    return f
def opening(halfw, trim, cloth, step=1.0):
    """頭巾の正面。halfw(y): 開口部の半幅。開口部に接するドットだけ trim で塗る。"""
    def f(q):
        ax = abs(q.x)
        if q.face != 'north': return VOID if q.face != 'south' and (q.face not in ('east', 'west') or (q.x > 0) != (q.face == 'east')) and q.face not in ('up',) else cloth(q)
        near = ax < halfw(q.y) + step or halfw(q.y - step) > ax or halfw(q.y + step) > ax
        return trim(q) if near else cloth(q)
    return f
