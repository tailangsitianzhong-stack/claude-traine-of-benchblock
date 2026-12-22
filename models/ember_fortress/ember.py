"""熾火の砦の敵に共通の色・塗り・炎の部品。塗りが lit() の色を返したドットは発光用画像 (_glow.png) にも入る。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(HERE), os.path.join(os.path.dirname(HERE), 'crystal_mausoleum')]
from crystal import *
HERE = os.path.dirname(os.path.abspath(__file__))

IR = [(42, 35, 36), (66, 56, 55), (92, 80, 77), (122, 110, 106), (160, 149, 143)]        # 煤けた鉄
RU = [(72, 40, 30), (106, 58, 38), (140, 80, 50)]                                      # 錆
LV = [(100, 20, 16), (186, 42, 14), (242, 84, 16), (255, 128, 22), (255, 178, 46), (255, 236, 160)]   # 溶岩・炎
GO = [(92, 62, 30), (140, 100, 46), (190, 144, 68), (228, 190, 110)]                    # 真鍮
LE = [(48, 31, 25), (74, 48, 34), (102, 68, 46), (132, 92, 62)]                         # 革
RD = [(52, 18, 21), (82, 27, 28), (114, 39, 36), (144, 56, 46)]                         # 赤い布
DK = [(25, 23, 27), (39, 36, 41), (54, 51, 56), (74, 70, 75)]                           # 黒い布
MS = [(52, 53, 48), (76, 77, 69), (100, 101, 90), (126, 127, 113)]                      # 灰緑の石
WR = [(44, 20, 18), (72, 32, 26), (102, 48, 36), (134, 70, 50)]                         # 赤黒い木
VOID = (18, 14, 16)
BIG = False                                                                             # 1ユニット = 1ドットの大型用: 粒を大きく、縁をはっきり

def noise(q, k=4.0, s=0):
    """面の上のなめらかな乱数 (0-1)"""
    x, y = q.i / k, q.j / k; i, j = int(x), int(y); u, v = x - i, y - j; u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v); g = lambda a, b: rnd(i + a, j + b, q.n, F(q), 21 + s)
    return (g(0, 0) * (1 - u) + g(1, 0) * u) * (1 - v) + (g(0, 1) * (1 - u) + g(1, 1) * u) * v
def glowc(v): return lit(ramp(LV, v))
def lava(lo=1.4, hi=4.6, k=3.0, crust=0.0):
    """煮えた溶岩。crust: 冷えて黒くなった所の割合"""
    def f(q):
        n = noise(q, k, 1); m = min(edge(q)[0], *edge(q)[1:])
        if crust and noise(q, k * 1.3, 2) < crust: return ramp(RU, .1 + 1.2 * rnd(q.i, q.j, q.n))
        v = lo + (hi - lo) * (n * 1.5 - .25) + (rnd(q.i, q.j, q.n, F(q)) - .5) * .8 + (.6 if m == 0 and min(q.w, q.h) > 4 else 0); return glowc(max(lo - .4, v))
    return f
def hot(q, seed=0, wide=.035, need=.52, k=4.5):
    """溶岩のひび割れ。(色 or None)"""
    d = abs(noise(q, k, 5 + seed) - .5); a = noise(q, k * 1.5, 9 + seed)
    if a < need: return None
    if d < wide: return glowc(3.9 - d / wide * 1.4 + (rnd(q.i, q.j, q.n) - .5))
    if d < wide * 2.1: return glowc(1 + rnd(q.i, q.j, q.n) * .7) if rnd(q.i, q.j, 3) > .45 else ramp(RU, .3)
def iron(rust=.2, rivet='', lift=0.0, crack=0.0, base=None, edgeup=True, trim=None):
    """鉄板。rivet: c=四隅 t=上端に並べる b=下端 m=中ほど。crack: 溶岩のひびの多さ (0-1)。trim: 縁の色"""
    cs = base or IR
    def big_(q):
        e, t, b = edge(q); side = q.face not in ('up', 'down'); m = min(e, t, b); wide = min(q.w, q.h) >= 5
        if trim and side and m == 0: return ramp(trim, 2)
        if rivet and side and q.w >= 7 and q.h >= 4:
            n = max(2, round(q.w / 7)); st = q.w / n; at = any(q.i == int(st * (k + .5)) for k in range(n)); rows = [r for c, r in (('t', 1), ('b', q.h - 3), ('m', q.h // 2 - 1)) if c in rivet]
            if 'c' in rivet and q.h >= 8 and e == 2: at, rows = True, [2, q.h - 4]
            if at and q.j in rows: return ramp(cs, 3.9)
            if at and q.j - 1 in rows: return ramp(cs, .7)
        r = rnd((q.i + q.n) // 4, (q.j + q.n // 3) // 3, q.n, F(q)); v = 1.75 + lift + (.38 if r > .72 else -.38 if r < .28 else 0) + (rnd(q.i // 2, q.j // 2, q.n, F(q)) - .5) * .3
        if wide: v += (1.0 if t == 0 and side else .75 if m == 0 and q.face == 'up' else .55 if e == 0 else -.75 if b == 0 and side else -.25 if m == 1 else 0)
        if q.face == 'up': v += .3
        if q.face == 'down': v = .4
        if rust and wide and m > 0 and noise(q, 4.5, 3) < .1 + rust * .5: return mix(ramp(RU, .1 + v * .5), ramp(cs, v), .3)
        return ramp(cs, v)
    def f(q):
        if BIG: return (crack and min(q.w, q.h) >= 5 and hot(q, 0, .05, 1 - crack)) or big_(q)
        e, t, b = edge(q); side = q.face not in ('up', 'down'); big = min(q.w, q.h) >= 4
        if trim and side and big and min(e, t, b) == 0: return ramp(trim, 2 + .8 * (rnd(q.i // 2, q.j // 2, q.n) - .5) + (.6 if t == 0 else -.5 if b == 0 else 0))
        if rivet and side and q.w >= 4 and q.h >= 3:
            off = 1 if not trim else 2; row = [r for c, r in (('t', off), ('b', q.h - 1 - off), ('m', q.h // 2)) if c in rivet]; st = max(3, round(q.w / max(2, round(q.w / 4.5))))
            for r in row:
                if q.i % st == st // 2 and q.j in (r, r + 1): return ramp(cs, 4 if q.j == r else .4)
            if 'c' in rivet and e == off and q.h >= 5 and q.w >= 5:
                if q.j in (off, q.h - 2 - off): return ramp(cs, 4)
                if q.j in (off + 1, q.h - 1 - off): return ramp(cs, .5)
        if crack and big and q.face != 'down':
            c = hot(q, 0, .05, 1 - crack)
            if c: return c
        r = rnd(q.i // 2, q.j // 2, q.n, F(q)); v = 2 + lift + (.6 if r > .8 else -.6 if r < .2 else 0) + (rnd(q.i, q.j, q.n, F(q)) - .5) * .5
        if side and big and edgeup: v += .9 if t == 0 else -.8 if b == 0 else .45 if e == 0 else 0
        if q.face == 'up': v += .6 + (.5 if big and min(e, t, b) == 0 else 0)
        if q.face == 'down': v = .5
        if rust and noise(q, 3.4, 3) < .12 + rust * .5 and rnd(q.i, q.j, q.n, 5) > .18: return mix(ramp(RU, .4 + v * .45), ramp(cs, v), .35)
        return ramp(cs, v)
    return f
def cloth(cs, lift=0.0, ember=0.0, fold=2):
    """縦のひだのある布。ember: 焦げて光る粒の割合"""
    def f(q):
        if q.face in ('up', 'down'): return ramp(cs, 1.8 if q.face == 'up' else .3)
        if ember and rnd(q.i, q.j, q.n, F(q), 31) < ember * (1.6 if q.j > q.h * .5 else .5): return glowc(1.2 + 1.6 * rnd(q.i, q.j, 4))
        return ramp(cs, 1.5 + lift + (rnd(q.i // fold, q.n, F(q)) - .5) * 1.4 + (rnd(q.i, q.j // 3, q.n, F(q)) - .5) * .7 + (.4 if q.j == 0 else 0))
    return f
def burnt(paint, y0, amp, step=1.0, seed=0, hem=1.0, holes=0.0):
    """下端が焼けて破れた布。破れ目に沿って橙に光る。holes: 焼けた穴の割合"""
    def f(q):
        a = q.x if q.face in ('north', 'south') else q.z
        if q.face == 'down' or q.w <= 1 and q.face != 'up': return None                    # 薄い布の横の面は塗らない (切れ込みの下に線が残るため)
        if q.face == 'up': return paint(q)
        cut = y0 + amp * rnd((a + 90) / step, seed, 41) ** 1.3; d = q.y - cut
        if d < 0: return None
        if holes:
            h = rnd((a + 90) // (step * 2), (q.y + 5) // (step * 3), seed, 43)
            if h < holes * (1.5 if d < amp * 2 else .5): return None if rnd((a + 90) // step, q.y // step, 44) > .15 else glowc(2.2)
        if d < hem: return glowc(1.7 + 1.7 * rnd(q.i, q.j, q.n))
        if d < hem * 2.6 and rnd(q.i, q.j, q.n, 6) > .45: return glowc(.9 + 1.2 * rnd(q.i, q.j, 7))
        return paint(q)
    return f
def grill(gap=2, inset=1, frame=None, faces=('north', 'south', 'east', 'west')):
    """縦の格子窓: 枠の中に、光るすじと鉄の棒が交互に並ぶ。gap: 光るすじの幅"""
    fr = frame or iron(.1, 'c')
    def f(q):
        e, t, b = edge(q)
        if q.face not in faces or min(e, t, b) < inset or q.w < 5: return fr(q)
        k = (q.i - inset) % (gap + 1); mid = abs((q.j + .5) / q.h - .5) * 2
        return ramp(IR, .6 + .5 * (q.j % 2)) if k == gap else glowc(4.3 - 2.3 * mid + (rnd(q.i, q.j, q.n) - .5) * .8)
    return f
def slits(cols, y0, y1, paint):
    """正面・側面に、cols (中心からの距離の組) の縦すじを光らせる"""
    def f(q):
        if q.face in ('up', 'down') or not y0 <= q.y < y1: return paint(q)
        c = abs(q.i + .5 - q.w / 2)
        for a, b in cols:
            if a <= c < b: return glowc(4.6 - 3 * abs((q.y - (y0 + y1) / 2) / (y1 - y0)) + (rnd(q.i, q.j, q.n) - .5) * .7)
        return ramp(IR, .6) if c < max(b for _, b in cols) + 1 else paint(q)
    return f
def fire(M, b, name, p, w, h, seed=0, t=None, dens=None, sparks=2):
    """十字に組んだ炎。b は炎専用のボーンにすると揺らせる。w, h は塗りの1ドット単位で割り切れる大きさに"""
    g = 1 / (dens or M.D); t = t or g; x, y, z = p; H = {}
    def paint(q):
        if q.face not in ('north', 'south'): return None
        k = math.floor((q.x - x) / g + .001); half = w / 2 / g; c = abs(k + .5) / half; top = h * max(.12, 1 - c ** 1.7) * (.55 + .45 * rnd(k, seed, 3)) if c > .22 else h * (.7 + .3 * rnd(k, seed, 4)); d = q.y - y
        if d > top or (d > top * .55 and rnd(k, int(d / g / 2), seed, 8) > .86): return None
        u = d / h; return glowc(max(1, 5 - 4.2 * u - 2.4 * c + (rnd(k, int(d / g), seed) - .5) * 1.2))
    for n, a in (('a', 45), ('b', -45)): M.C(b, f'{name}_{n}', (x - w / 2, y, z - t / 2), (x + w / 2, y + h, z + t / 2), paint, (0, a, 0), p, dens=dens)
    for k in range(sparks):
        a = 6.28 * rnd(seed, k, 1); r = w * (.45 + .25 * rnd(seed, k, 2)); Y = y + h * (.55 + .5 * rnd(seed, k, 5)); s = [round((v) / g) * g for v in (x + math.cos(a) * r, Y, z + math.sin(a) * r)]
        M.C(b, f'{name}_spark{k}', s, [v + g for v in s], lambda q, k=k: glowc(2 + k % 2), dens=dens)
brass, leather, wood = tone(GO, base=1.8), tone(LE, (3, 1), 1.6), tone(WR, (1, 3), 1.5)
def studs(paint, cs=GO, step=4, row=None):
    """帯に並ぶ鋲"""
    def f(q):
        r = q.h // 2 if row is None else row
        if q.face not in ('up', 'down') and q.i % step == step // 2 and q.j in (r - 1, r): return ramp(cs, 3 if q.j == r - 1 else 1.4)
        return paint(q)
    return f
EMBER_SHADE = dict(north=1.12, east=1.2, west=1.2, south=1.12, up=1.05, down=1.25)
def unitv(v): v = np.array(v, float); return v / np.linalg.norm(v)
def turnm(a, b):
    """a を b へ最短で向ける行列"""
    a, b = unitv(a), unitv(b); v = np.cross(a, b); c = float(a @ b); K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + K + K @ K / (1 + c)
def veins(paint, lines, w=.5, faces=('north',), axis='x'):
    """paint の上に、折れ線 lines [[(x, y), ...], ...] の溶岩の割れ目を描く。x は中心からの距離 (左右対称) ではなく座標そのもの"""
    def f(q):
        if q.face in faces:
            a, y = getattr(q, 'x' if q.face in ('north', 'south') else 'z'), q.y; d = 99
            for L in lines:
                for (x0, y0), (x1, y1) in zip(L, L[1:]):
                    u = max(0, min(1, ((a - x0) * (x1 - x0) + (y - y0) * (y1 - y0)) / max(1e-6, (x1 - x0) ** 2 + (y1 - y0) ** 2))); d = min(d, max(abs(a - x0 - u * (x1 - x0)), abs(y - y0 - u * (y1 - y0))))
            if d < w: return glowc(3.7 - .8 * d / w + (rnd(q.i, q.j, q.n) - .5) * .6)
            if not BIG and d < w * 2.2 and rnd(q.i, q.j, q.n, 12) > .4: return glowc(.7 + .6 * rnd(q.i, q.j))
        return paint(q)
    return f
def drip(paint, cols, faces=('north',), top=None):
    """上から流れ落ちる溶岩。cols: [(中心, 半幅, 長さ), ...] 中心は面の幅に対する 0-1"""
    def f(q):
        if q.face in faces:
            for k, (c, hw, L) in enumerate(cols):
                x = q.i + .5 - c * q.w; h = L * (1 - .5 * abs(x) / hw) * (.8 + .4 * rnd(q.i, k, 3))
                hw_ = hw * (1 - .6 * q.j / L) + (rnd(q.j // 2, k, 9) - .5)
                if abs(x) < hw_ and q.j < h: return glowc(4.2 - 2.2 * q.j / L + (rnd(q.i, q.j, 4) - .5))
                if abs(x) < hw_ + 1 and q.j < h + 1: return glowc(.5)
        return paint(q)
    return f
def spike(M, b, name, p, d, w, h, paint, steps=3, tw=0):
    """段々に細くなるとげ"""
    p = [float(v) for v in p]; r = aim(d, tw); x, y, z = p; g = 1 / M.D
    for k in range(steps):
        s = max(g, round(w * (1 - k / steps) / g / 2) * g * 2 if w * (1 - k / steps) > 2 * g else g); a = y + h * k / steps - (0 if k else 1); C = M.C(b, f'{name}_{k + 1}', (x - s / 2, a - (.01 if k else 0), z - s / 2), (x + s / 2, y + h * (k + 1) / steps, z + s / 2), paint, r, p)
def eruption(M, b, at, K, items):
    """床から噴き上がる溶岩の柱。at に 1/K の大きさで隠す。items: (x, z, 外への傾き, 太さ, 高さ) [実際の大きさ]"""
    M.bone(b, 'root', at); at = np.array(at, float); g = 1 / M.D
    for k, (x, z, tilt, w, h) in enumerate(items):
        p = at + np.array([x, -1.5, z]) / K; r = math.hypot(x, z) or 1; s = math.tan(math.radians(tilt)); R = aim((x / r * s, 1, z / r * s), 25 * k); w /= K; h /= K; q = [float(v) for v in p]
        def paint(o, y0=q[1], H=h, k=k):
            u = (o.y - y0) / H; n = rnd(o.i, o.j, k, F(o))
            return ramp(IR, .3 + n) if n > .55 + 1.3 * u else glowc(4.4 - 3.2 * u + (n - .5) * 1.1)
        w0 = max(g, round(w / g) * g); h0 = max(2 * g, round(h * .62 / g) * g); M.C(b, f'{b}_{k}', (q[0] - w0 / 2, q[1], q[2] - w0 / 2), (q[0] + w0 / 2, q[1] + h0, q[2] + w0 / 2), paint, R, q)
        if w0 > g: t = max(g, round(w0 * .55 / g) * g); M.C(b, f'{b}_{k}t', (q[0] - t / 2, q[1] + h0 - .01, q[2] - t / 2), (q[0] + t / 2, q[1] + h0 + max(g, round(h * .38 / g) * g), q[2] + t / 2), paint, R, q)
def coal(q):
    """割れ目の光る黒い塊"""
    return hot(q, 4, .11, 0, 3.2) or ramp([(46, 24, 22), (74, 34, 28), (104, 46, 32)], 1.8 * rnd(q.i // 2, q.j // 2, q.n))
def settle(M, step=.03):
    """同じ向きの面がぴったり重なる組を探し、小さい方のキューブをわずかに膨らませて、ちらつきを防ぐ"""
    def frame_(c):
        b = c['bone']; key = []
        while b: r = M.bones[b]['rot']; key += [(b, *r)] if any(r) else []; b = M.bones[b]['parent']
        return (tuple(key), tuple(np.round(c['rot'], 3)), tuple(np.round(c['origin'], 3)) if any(c['rot']) else None)
    G = {}
    for c in M.cubes: G.setdefault(frame_(c), []).append(c)
    vol = lambda c: float(np.prod(np.array(c['z']) - c['a']))
    for _ in range(12):
        hit = 0
        for g in G.values():
            for i, p in enumerate(g):
                for q in g[i + 1:]:
                    a0, z0, a1, z1 = (np.array(c[k]) + s * c['inflate'] for c in (p, q) for k, s in (('a', -1), ('z', 1))); o = np.minimum(z0, z1) - np.maximum(a0, a1)
                    if any(all(o[j] > .01 for j in range(3) if j != k) and min(abs(a0[k] - a1[k]), abs(z0[k] - z1[k])) < .008 for k in range(3)): s = min(p, q, key=vol); s['inflate'] = round(s['inflate'] + step, 3); hit += 1
        if not hit: break
    return M
