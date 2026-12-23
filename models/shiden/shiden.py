"""紫電の敵に共通の色・塗り・稲妻の部品。塗りの仕組みは熾火の砦 (ember.py) と同じで、色を紫電用に差し替える。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(HERE); sys.path[:0] = [HERE, TOP, TOP + '/ember_fortress', TOP + '/crystal_mausoleum']
import ember, crystal
ember.IR = [(37, 33, 52), (57, 51, 78), (81, 74, 106), (112, 105, 138), (162, 155, 186)]                  # 紫がかった黒鉄
ember.RU = [(56, 34, 86), (84, 50, 124), (118, 74, 164)]                                               # 鉄の上の紫の照り
ember.LV = [(70, 26, 122), (116, 48, 184), (160, 80, 230), (194, 118, 252), (222, 158, 255), (247, 216, 255)]   # 稲妻・紫電の光
ember.GO = crystal.GO = [(88, 62, 34), (138, 104, 54), (188, 150, 80), (232, 202, 134)]                       # 金の縁
ember.LE = crystal.LE = [(50, 33, 29), (76, 51, 39), (104, 73, 51), (136, 99, 69)]                          # 茶の革・巻き布
ember.RD = [(44, 25, 62), (68, 37, 92), (96, 53, 126), (130, 78, 162)]                                  # 紫の布
ember.DK = crystal.DK = [(22, 22, 34), (35, 34, 51), (50, 48, 70), (72, 69, 94)]                        # 黒い布
ember.VOID = crystal.VOID = (14, 12, 22)
from ember import *
HERE = os.path.dirname(os.path.abspath(__file__))
SI = [(76, 74, 96), (114, 111, 136), (156, 153, 178), (206, 202, 222)]                                  # 銀
PK = [(100, 50, 120), (146, 78, 164), (186, 110, 200), (220, 156, 228)]                                 # 桃紫の縁取り
BK = [(33, 31, 41), (55, 52, 64), (79, 75, 88), (106, 101, 114), (146, 140, 154)]                          # 黒い石
CR = [(70, 42, 156), (108, 62, 200), (150, 94, 234), (198, 150, 252), (240, 218, 255)]                  # 紫の結晶: 根元 -> 先
brass, leather, silver, pink = tone(ember.GO, base=1.9), tone(ember.LE, (3, 1), 1.6), tone(SI, base=1.8), tone(PK, (2, 1), 1.7)
SHADE_ = dict(north=1.12, east=1.2, west=1.2, south=1.12, up=1.05, down=1.25)

def bolt(M, b, name, pts, w=None, v=4.7, jit=.6):
    """折れ線の稲妻。pts: 点の列 (モデルの座標)。細い光る棒をつなぐ"""
    w = w or .8 / M.D; pts = [np.array(p, float) for p in pts]
    for k, (p, q) in enumerate(zip(pts, pts[1:])):
        L = float(np.linalg.norm(q - p)); o = [round(float(c), 3) for c in p]
        M.C(b, f'{name}_{k + 1}', (o[0] - w / 2, o[1] - w * .3, o[2] - w / 2), (o[0] + w / 2, o[1] + L + w * .3, o[2] + w / 2), lambda c: glowc(v - jit * rnd(c.j, k, 7) * 2), aim(q - p, 0), o)
def zig(p, q, n, amp, seed=0, bow=(0, 0, 0)):
    """p から q へのぎざぎざの点列。bow: 途中を外へふくらませる向き"""
    p, q, bow = (np.array(v, float) for v in (p, q, bow)); d = unitv(q - p); a = np.cross(d, (0, 1, 0) if abs(d[1]) < .9 else (1, 0, 0)); a = unitv(a); c = np.cross(d, a); out = []
    for k in range(n + 1):
        u = k / n; s = 0 if k in (0, n) else amp * (1 if k % 2 else -1) * (.6 + .8 * rnd(k, seed, 2)); r = 0 if k in (0, n) else amp * (rnd(k, seed, 3) - .5) * 1.6; out.append(p + (q - p) * u + a * s + c * r + bow * 4 * u * (1 - u))
    return out
def cryst(M, b, name, p, d, w, L, tip=None, tw=20, sink=.5, cs=CR, dens=None):
    """紫の結晶: 根元から先へ3-4段で細る。L + tip が全長"""
    g = 1 / (dens or M.D); H = L + (L * .45 if tip is None else tip); x, y, z = (float(v) for v in p); r = aim(d, tw); W = []
    for k in (1, .8, .55, .3):
        v = max(g, round(w * k / g) * g)
        if not W or v < W[-1] - 1e-6: W.append(v)
    c = {1: (1,), 2: (.62, 1), 3: (.45, .76, 1), 4: (.4, .64, .84, 1)}[len(W)]; a = -sink
    for k, (v, e) in enumerate(zip(W, c)): e = round(H * e / g) * g; e = max(e, a + g); M.C(b, f'{name}_{k + 1}', (x - v / 2, y + a - (.01 if k else 0), z - v / 2), (x + v / 2, y + e, z + v / 2), crystal_paint(cs, y - sink, y + H, k == len(W) - 1), r, (x, y, z), dens=dens); a = e
def rows(cs, h, lace=None, lift=0.0, step=4, rim=None):
    """段重ねの小札 (こざね): h ドットごとの段。上が明るく下が影、lace 色の糸"""
    def f(q):
        if q.face in ('up', 'down'): return ramp(cs, 2.6 if q.face == 'up' else .4)
        if rim and min(edge(q)[0], edge(q)[2]) == 0: return ramp(rim, 1.8 + (rnd(q.i, q.j) - .5))
        k = q.j % h; r = rnd(q.i // 2, q.j // h, q.n, F(q)); v = 1.9 + lift + (r - .5) * .9 + (.9 if k == 0 else -1.5 if k == h - 1 and q.j < q.h - 1 else 0)
        if lace and k and q.i % step == step // 2: return ramp(lace, 1.6 + (rnd(q.i, q.j) - .5))
        return ramp(cs, v)
    return f
def framed(inner, cs=None, wide=1, faces=('north', 'south', 'east', 'west')):
    """縁取りのある板"""
    cs = cs or ember.GO
    def f(q):
        e, t, b = edge(q)
        if q.face not in faces: return ramp(cs, 2.4 if q.face == 'up' else .8)
        if min(e, t, b) < wide: return ramp(cs, 2 + (.7 if t == 0 else -.8 if b == 0 else 0) + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .7)
        return inner(q)
    return f
def gemp(cs=None, wide=1):
    """枠付きの光る宝石"""
    cs = cs or ember.GO
    def f(q):
        if q.face != 'north' or min(edge(q)) < wide: return ramp(cs, 2 + (.6 if q.j == 0 else -.6 if q.j == q.h - 1 else 0) + (rnd(q.i, q.j, q.n) - .5) * .6)
        return glowc(4.7 - 2.6 * (q.i + q.j - 2 * wide) / max(1, q.w + q.h - 4 * wide - 2))
    return f
def torn(paint, y0, amp, step=1.0, seed=0, hem=None):
    """破れた裾。hem: 切れ目に沿う色"""
    def f(q):
        a = q.x if q.face in ('north', 'south') else q.z
        if q.face == 'down' or q.w <= 1 and q.face != 'up': return None
        if q.face == 'up': return paint(q)
        d = q.y - y0 - amp * rnd((a + 90) / step, seed, 41) ** 1.3
        return None if d < 0 else ramp(hem, 1.4 + 1.2 * rnd(q.i, q.j)) if hem and d < step else paint(q)
    f.cut = True; return f
def settle(M, step=.03):
    for c in M.cubes:                                                                     # 切り抜きのある布は、大きさがドットの倍数でないと下の面に線が残る
        if getattr(c['paint'], 'cut', 0) and any(abs(v * M.D - round(v * M.D)) > .01 for v in M.size(c)): print('   切り抜きの端数', c['name'], M.size(c))
    return ember.settle(M, step)
def link(M, b, name, p, d, side, w, L, t, paint, dens=None):
    """鎖の輪1つ: p から向き d へ長さ L、幅 w、太さ t の角ばった輪。side: 輪の幅の向き"""
    R = basis(d, np.cross(side, d)); r = euler(R); p = np.array(p, float); o = [round(float(v), 3) for v in p]
    for n, a, z in (('a', (-w / 2, 0, -t / 2), (-w / 2 + t, L, t / 2)), ('b', (w / 2 - t, 0, -t / 2), (w / 2, L, t / 2)), ('c', (-w / 2 + t, 0, -t / 2), (w / 2 - t, t, t / 2)), ('d', (-w / 2 + t, L - t, -t / 2), (w / 2 - t, L, t / 2))):
        M.C(b, f'{name}{n}', np.array(o) + a, np.array(o) + z, paint, r, o, dens=dens)
def chainp(q):
    """体に巻いた鎖の帯: 輪の並びを切り抜きで描く"""
    if q.face in ('up', 'down'): return ramp(ember.IR, 1)
    k = (q.i + q.n) % 5; m = q.j; h = q.h
    if h < 3: return ramp(ember.IR, 3.2 if k in (0, 1, 2) else 1.4)
    if k == 1 and 0 < m < h - 1: return ramp(ember.IR, 0) if h > 3 else ramp(ember.IR, .2)
    if k in (0, 1, 2): return ramp(ember.IR, 3.6 if m == 0 else 1.6 if m == h - 1 else 2.7)
    return ramp(ember.IR, 2.2) if m == h // 2 else ramp(ember.IR, .2)

def near(L, x, y):
    """点 (x, y) から折れ線 L までの距離 (縦横の大きい方)"""
    d = 99
    for (x0, y0), (x1, y1) in zip(L, L[1:]):
        u = max(0, min(1, ((x - x0) * (x1 - x0) + (y - y0) * (y1 - y0)) / max(1e-6, (x1 - x0) ** 2 + (y1 - y0) ** 2))); d = min(d, max(abs(x - x0 - u * (x1 - x0)), abs(y - y0 - u * (y1 - y0))))
    return d

def thunder(M, b, at, K, items, dens=None, out=1.5):
    """演出の落雷: 床から空へ立つ稲妻と、床を走る火花。at に 1/K の大きさで隠す。items: (x, z, 高さ, 太さ, 種) [実際の大きさ]"""
    dens = dens or M.D; M.bone(b, 'root', at); at = np.array(at, float)
    for k, (x, z, h, w, s) in enumerate(items):
        p, q = at + np.array([x, 0, z]) / K, at + np.array([x * out, h, z * out]) / K; bolt(M, b, f'{b}_{k + 1}', zig(p, q, max(3, round(h / 9)), h * .075 / K, s + k), max(1 / dens, w / K))
