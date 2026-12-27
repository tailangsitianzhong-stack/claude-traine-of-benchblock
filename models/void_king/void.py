"""千眼の虚王 (void_king) の体・門・大砲・瓦礫に共通の色・塗り・部品。
塗りは面ごとの配列でまとめて計算する。むら・ひびは世界の座標で決めるので、隣り合う部品のあいだで模様がつながる。
影 (部品の重なる所の暗さ) は、静止時の形から計算して焼き込む。色は依頼書の表のとおり。"""
import math, os, sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(HERE); sys.path[:0] = [HERE, TOP]
from bbgen import Model, rot, euler
from bbanim import ik, turn
hx = lambda s: np.array([[int(c[k:k + 2], 16) for k in (1, 3, 5)] for c in s.split()], float)
BN = hx('#171126 #2c2244 #544678 #74689a #968cbc #b8afd9 #d4ccf0 #ece6ff #fdfbff')          # 骨の外殻
VD = hx('#040207 #0a0712 #120d20 #1b1430 #271d40 #33264f #4a3a70')                          # 虚ろの体
EY = hx('#1c0640 #3a1280 #5a1fb0 #8b4ada #c07bff #deb6ff #fbeeff #ffffff')                  # 目
IR = hx('#0c0b10 #1c1b22 #2c2a34 #3e3c48 #585562 #75727f #a09dac')                          # 鎖と杭、大砲の鉄
SN = hx('#0b0a12 #171522 #242032 #322e42 #464156 #5b5570 #7d7694')                          # 門と瓦礫の石
TALL = 1.                                                                                          # 高い所ほど明るくする強さ (巨体用)
LDIR = np.array([.22, .82, -.53]); LDIR /= np.linalg.norm(LDIR)
def unit(v): v = np.asarray(v, float); return v / (np.linalg.norm(v) + 1e-12)
def fl(v): return [round(float(x), 4) for x in v]
def basis(y, z):
    """ローカル +Y を y に、+Z をなるべく z に向ける行列"""
    y = unit(y); z = np.asarray(z, float); z = unit(z - y * (z @ y)); return np.stack([np.cross(y, z), y, z], 1)
# ---- 乱数・むら・ひび
def hsh(*a):
    """整数の配列から 0-1 の乱数"""
    h = np.uint32(2166136261)
    with np.errstate(over='ignore'):
        for v in a: h = (h ^ (np.floor(np.asarray(v, float)).astype(np.int64) & 0xffffffff).astype(np.uint32)) * np.uint32(16777619); h = h ^ (h >> np.uint32(13)); h = h * np.uint32(2654435761); h = h ^ (h >> np.uint32(16))
    return (h & np.uint32(0xffff)).astype(float) / 65536
def noise(W, k, s=0):
    """なめらかな乱数 (0-1)。k: 粒の大きさ (数か、xyz ごとの3つ)"""
    q = W / np.asarray(k, float) + 1000.; i = np.floor(q); f = q - i; f = f * f * (3 - 2 * f); out = 0
    for a in range(8): b = np.array([a & 1, a >> 1 & 1, a >> 2 & 1]); g = i + b; out = out + hsh(g[..., 0], g[..., 1], g[..., 2], s) * np.prod(np.where(b, f, 1 - f), axis=-1)
    return out
def fbm(W, k, s=0): return .55 * noise(W, k, s) + .29 * noise(W, np.asarray(k, float) * .47, s + 1) + .16 * noise(W, np.asarray(k, float) * .23, s + 2)
def voro(W, k, s=0):
    """点のなわばりの境目までの近さ (0 が境目)"""
    q = W / k + 500.; i = np.floor(q); D = []
    for a in range(27):
        g = i + np.array([a % 3 - 1, a // 3 % 3 - 1, a // 9 - 1]); c = g + .15 + .7 * np.stack([hsh(g[..., 0], g[..., 1], g[..., 2], s, m) for m in (1, 2, 3)], -1); D.append(((q - c) ** 2).sum(-1))
    D = np.sort(np.sqrt(np.stack(D)), axis=0); return (D[1] - D[0]) * k
def ramp(cs, v, q=3.):
    """色の並びから v 番目の色。q: 1段を何階調に区切るか (ドット絵らしく段を残す)"""
    v = np.asarray(v, float); v = np.round(v * q) / q if q else v; v = np.clip(v, 0, len(cs) - 1); k = np.minimum(v.astype(int), len(cs) - 2); f = (v - k)[..., None]; return cs[k] * (1 - f) + cs[k + 1] * f
def ss(a, b, x): u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def shift(m, di, dj, fill=0.):
    o = np.full_like(m, fill); H, W = m.shape
    o[max(0, dj):H + min(0, dj), max(0, di):W + min(0, di)] = m[max(0, -dj):H + min(0, -dj), max(0, -di):W + min(0, -di)]; return o
class Patch:
    """塗り関数に渡す1面分の情報。x y z: 部品の座標 (左の部品は x を裏返して右と同じにする) / W: 世界の座標 / N: 面の向き / i j: 左上からのドット / w h: 面の大きさ / e: 縁からの近さ / ao: 影 / n: 部品の番号。
    塗り関数は色 (高さ, 幅, 3) を返し、光る所は glow、抜く所は hole に書く"""
def lightk(p): return p.N @ LDIR
def bevel(p, k=1.):
    """縁: 上を向く縁は明るく、下を向く縁は暗い"""
    if min(p.w, p.h) < 3: return np.zeros((p.h, p.w))
    v = np.zeros((p.h, p.w))
    for d, dr in ((p.j, -p.dv), (p.h - 1 - p.j, p.dv), (p.i, -p.du), (p.w - 1 - p.i, p.du)): g = float(dr @ LDIR); v = v + ((d == 0) * 1.7 + (d == 1) * .55) * g * k
    return v
def flatk(p): return .75 * (lightk(p) - .35) - .55 * p.v * (abs(p.dv[1]) > .5)
# ---- 塗り
def bone(l=0., crack=.55, cell=13., wide=.42, chip=.5, grain=.6, glow=0., seed=0, mods=(), under=VD, ax=None):
    """骨の外殻: 大きなむら、伸びた方向の細い筋、小さな穴、縁の欠け、奥の黒いひび。glow: ひびの底に光がのぞく割合"""
    def f(p):
        W = p.W; n1, n2 = fbm(W, 15, seed), noise(W, 3.4, seed + 5); L = p.L if ax is None else ax; Q = p.Q / np.where(np.arange(3) == L, 9., 1.15); g = noise(Q, 1., 17 + p.n)
        v = 4.5 + l + np.clip((W[..., 1] - 85) / 90, -.75, .45) * TALL + (n1 - .5) * 3.6 + (n2 - .5) * 1.1 + (g - .5) * 1.7 * grain + 1.5 * flatk(p) + bevel(p) - 3.3 * p.ao
        line = np.abs(((p.Q[..., L] + 2.6 * n1 + 1.2 * n2) / 4.6) % 1 - .5) < .07; v = v - .85 * line * grain * (noise(W, 7, seed + 8) > .42)      # 成長線
        v = v - 1.5 * (hsh(p.i, p.j, p.n, p.fi, 71) < .018) * (p.e > 1); D = np.zeros((p.h, p.w))
        for m in mods: v = v + m(p, D)
        c = np.full(v.shape, 9.); big = min(p.w, p.h) >= 7
        if crack and big:
            Wj = W + 2.6 * np.stack([noise(W, 4.2, s) for s in (31, 32, 33)], -1); r = voro(Wj, cell, seed + 3); mk = noise(W, 15, seed + 9) - 9. * p.quiet; w = 1.5 * wide * ss(1.02 - crack * .56, 1.32 - crack * .56, mk); c = np.where(w > .05, r / np.maximum(w, .05), 9.); k = c < 1; v = np.where(k, 0, v); v = v + 1.2 * (shift(k * 1., 1, 1) > 0) * ~k - .5 * (c < 2.4) * ~k
        col = ramp(BN, v); vd = ramp(under, .4 + 1.2 * n2)
        if chip and big:                                                                            # 縁の欠け: 下の黒い体がのぞく
            q = noise(W, 3.1, seed + 13) + .35 * (noise(W, 9, seed + 14) - .5); h = ~p.quiet & (p.e < 2.7 * ss(1.02 - chip * .55, 1.2 - chip * .35, q) * 1.6 - .25); lip = (shift(h * 1., 0, 1) + shift(h * 1., 1, 0) + shift(h * 1., -1, 0) + shift(h * 1., 0, -1) > 0) & ~h; col = np.where(h[..., None], vd, col); col = np.where(lip[..., None], ramp(BN, v + .9), col); c = np.where(h, 9., c)
        col = np.where((c < 1)[..., None], ramp(under, .3 + 1.5 * np.clip(c, 0, 1)), col)
        if glow:
            m = (c < .62) & (noise(W, 13, 77 + seed) > 1 - glow); col = np.where(m[..., None], ramp(EY, 3.9 - 2.6 * np.clip(c, 0, 1) + .6 * n2), col); p.glow = np.where(m, .85, p.glow)
        col = np.where((D > 0)[..., None], ramp(under, .5 * (2 - D)), col); return col
    return f
def flesh(l=0., strand=1., cell=1.5, seed=0, mods=(), ax=None, vein=0., rimk=1.):
    """虚ろの体: 光を吸う黒紫。伸びた方向へ筋の束が走り、束の山だけがわずかに見える。vein: 筋のあいだの細い光"""
    def f(p):
        W = p.W; L = p.L if ax is None else ax; n = fbm(W, 13, seed + 40); Q = p.Q + 1.4 * np.stack([noise(W, 8, s) for s in (41, 42, 43)], -1); b = noise(Q / np.where(np.arange(3) == L, 13., cell), 1., 50 + seed); b2 = noise(Q / np.where(np.arange(3) == L, 20., cell * 2.6), 1., 53 + seed)
        v = 2.35 + l + (n - .5) * 1.8 + ((b - .5) * 2. + (b2 - .5) * 2.3) * strand + .95 * flatk(p) + bevel(p, .55 * rimk) - 2.6 * p.ao; D = np.zeros((p.h, p.w))
        for m in mods: v = v + m(p, D)
        col = ramp(VD, np.where(D > 0, 0, v))
        if vein: m = (np.abs(b2 - .33) < .02 + .02 * noise(W, 5, 3)) & (noise(W, 10, 61 + seed) > 1 - vein) & (p.e > 0); col = np.where(m[..., None], ramp(EY, 2.2 + 2. * b), col); p.glow = np.where(m, .7, p.glow)
        return col
    return f
def iron(l=0., rust=.35, seed=0, mods=(), pit=.05):
    """古い鉄: 打ち出しのむら、縁の擦れ、錆びて黒ずんだ穴"""
    def f(p):
        W = p.W; n, n2 = fbm(W, 7, 80 + seed), noise(W, 2.2, 83 + seed); v = 3.05 + l + (n - .5) * 2.4 + (n2 - .5) * .9 + 1.5 * flatk(p) + bevel(p, 1.15) - 2.4 * p.ao + (hsh(p.i, p.j, p.n, 5) - .5) * .5; v = v - 1.8 * (hsh(p.i // 2, p.j // 2, p.n, p.fi, 7) < pit) - 1.4 * (noise(W, 4.5, 88 + seed) < rust * .75); D = np.zeros((p.h, p.w))
        for m in mods: v = v + m(p, D)
        return ramp(IR, np.where(D > 0, 0, v))
    return f
def rock(l=0., crack=.6, cell=9., seed=0, mods=(), brick=None, glow=0., wide=.36):
    """黒い石。brick: (高さ, 幅) で石積みの目地"""
    def f(p):
        W = p.W; n, n2 = fbm(W, 9, 90 + seed), noise(W, 1.7, 93 + seed); v = 3.3 + l + (n - .5) * 2.4 + (n2 - .5) * 1.2 + 1.6 * flatk(p) + bevel(p) - 2.6 * p.ao; D = np.zeros((p.h, p.w))
        if brick and p.face not in ('up', 'down'):
            H, B = brick; a = p.x if p.face in ('north', 'south') else p.z; r = np.floor(p.y / H); b = a / B + .5 * (r % 2) + 50; t = np.floor(b); fy, fx = (p.y / H % 1) * H, (b % 1) * B; v = v + (hsh(t, r, 3) - .5) * 1.5 + .8 * (fy > H - .8) - .5 * (fy < 1.) * (fy >= .5); g = (fy < .5) | (fx < .5); v = np.where(g, .5, v)
        for m in mods: v = v + m(p, D)
        c = 9.
        if crack and min(p.w, p.h) >= 6: Wj = W + 1.8 * np.stack([noise(W, 3, s) for s in (31, 32, 33)], -1); w = wide * ss(1 - crack, 1.1 - crack * .8, noise(W, 8, 95 + seed)); c = np.where(w > .05, voro(Wj, cell, 96 + seed) / np.maximum(w, .05), 9.); k = c < 1; v = np.where(k, .1, v) + .9 * (shift(k * 1., 1, 1) > 0) * ~k
        col = ramp(SN, np.where(D > 0, 0, v))
        if glow and min(p.w, p.h) >= 6: m = (c < .6) & (noise(W, 9, 97 + seed) > 1 - glow); col = np.where(m[..., None], ramp(EY, 3.6 - 2.4 * np.clip(c, 0, 1)), col); p.glow = np.where(m, .8, p.glow)
        return col
    return f
def void(p): return ramp(VD, np.clip(.25 + .5 * noise(p.W, 3, 2) - p.ao, 0, 1))
def moss(paint, k=.4, cs=VD, seed=0, l=1.2):
    """塗りの一部を別の色 (虚ろの染み) が覆う"""
    def f(p): c = paint(p); n = fbm(p.W, 8, 110 + seed); m = n + .3 * (noise(p.W, 1.6, 4) - .5) < k; p.glow = np.where(m, 0, p.glow); return np.where(m[..., None], ramp(cs, l + 3 * (n - .2) + bevel(p, .5)), c)
    return f
def shadeup(paint, y0, y1, k=2.2):
    """y0 (暗い) から y1 (そのまま) へ、下ほど闇に沈む"""
    def f(p): c = paint(p); return c * (1 - (1 - ss(y0, y1, p.y)) * min(1, k / 3))[..., None]
    return f
def cutout(paint, keep, edge_=None):
    """keep(p) が真の所だけ残す"""
    def f(p):
        m = keep(p); c = paint(p); p.hole = p.hole | ~m
        if edge_: r = m & (shift(m * 1., 1, 0) + shift(m * 1., -1, 0) + shift(m * 1., 0, 1) + shift(m * 1., 0, -1) < 4); c = np.where(r[..., None], edge_(p), c)
        return c
    f.cut = True; return f
def tatter(paint, y0, amp, step=2.6, seed=0, side=0., holes=.0, flatonly=True):
    """垂れた虚ろの膜: 下端が長さの違う裂け目になる"""
    def keep(p):
        a = (p.x if p.face in ('north', 'south') else p.z) + 70; b = a / step + .5 * np.sin(p.y * .21 + seed); i = np.floor(b); t = np.abs(b - i - .5) * 2; lo = y0 + amp * (.75 * hsh(i, seed, 5) + .25 * hsh(np.floor(a * 1.3), seed, 6)) * (.55 + .45 * t) + amp * .3 * t ** 2; m = p.y > lo
        if holes: m &= ~((noise(p.Q / np.array([1.6, 5., 1.6]), 1., 9 + seed) > 1 - holes) & (p.y < y0 + amp * 2.2))
        return m if p.face in ('north', 'south') or not flatonly else m & (p.w > 1)
    return cutout(paint, keep)
# ---- 目
def carve(*E, faces=('north',), axis='x', k=1.):
    """彫りこんだ閉じた目。E: (x, y, 横の半径, 縦の半径, 傾き)。まぶたのふくらみ、とじ目、まわりの溝としわ"""
    def f(p, D):
        if p.face not in faces: return 0.
        v = np.zeros((p.h, p.w)); a = p.x if axis == 'x' else p.z
        for x, y, w, h, t in E:
            c, s = math.cos(math.radians(t)), math.sin(math.radians(t)); dx, dy = a - x, p.y - y; u, q = (dx * c + dy * s) / w, (-dx * s + dy * c) / h; r = np.clip(1 - u * u, 0, None); up = q - r; dn = -q - r * .8; px = .5 / h; on = np.abs(u) < 1; sl = -.18 * r - .02
            ins = on & (up < 0) & (dn < 0); top = ins & (q > sl); v += k * np.where(top, 1.5 * (q - sl) / (r - sl + .05) + .2 - .9 * (q > r - px * 1.1), 0); v += k * np.where(ins & ~top, .35 + 1. * (sl - q), 0)
            slit = (np.abs(u) < 1.12) & (np.abs(q - sl) < px * .95); D[slit] = 2; p.quiet |= (u * u + q * q < 2.1); gr = (np.abs(u) < 1.15) & ~ins & (((up >= 0) & (up < px * 2.2)) | ((dn >= 0) & (dn < px * 1.8))) & (np.abs(q) < 1.6); v -= 2. * k * gr
            for m in (1, 2): v -= .8 * k * (on & (np.abs(up - (.16 + .3 * m)) < px * .7)) * (np.abs(u) < .85 - .2 * m)                                  # 上のしわ
            la = on & (q < sl - px) & (q > sl - .55) & (np.abs((u * 3.4 + .25 * (sl - q) * np.sign(u)) % 1 - .5) < .17); v -= 1.6 * k * la           # まつげの筋
        return v
    f.E = E; return f
def carvev(*E, faces=('north',), k=1.):
    """縦に閉じた目の彫り"""
    return carve(*[(x, y, h, w, 90 + t) for x, y, w, h, t in E], faces=faces, k=k)
def grooves(at, w=.5, axis='y', faces=None, d=-2.2, wob=0.):
    """面を横切る溝"""
    def f(p, D):
        if faces and p.face not in faces: return 0.
        q = dict(x=p.x, y=p.y, z=p.z)[axis] + wob * (noise(p.W, 4, 6) - .5); v = np.zeros((p.h, p.w))
        for a in at: v += d * (np.abs(q - a) < w / 2) + .9 * ((q - a > w / 2) & (q - a < w / 2 + .5)) * (axis == 'y') * -1. + .8 * ((a - q > w / 2) & (a - q < w / 2 + .5))
        return v
    return f
def lines(P, w=.4, faces=('north',), d=0):
    """折れ線の割れ目 (奥の黒)。P: [(x, y)…] の列"""
    def f(p, D):
        if p.face not in faces: return 0.
        x, y = (p.x if p.face in ('north', 'south') else p.z), (p.y if p.face not in ('up', 'down') else p.z); v = np.zeros((p.h, p.w))
        for q in P:
            m = np.full((p.h, p.w), 99.); T = m.copy()
            for (a, b), (c, e) in zip(q, q[1:]): t = np.clip(((x - a) * (c - a) + (y - b) * (e - b)) / ((c - a) ** 2 + (e - b) ** 2 + 1e-9), 0, 1); m = np.minimum(m, np.hypot(x - a - t * (c - a), y - b - t * (e - b)))
            r = w * np.minimum(1, .35 + .12 * np.minimum(np.hypot(x - q[-1][0], y - q[-1][1]), 99)); k = m < r; D[k] = np.maximum(D[k], 1.6); v += 1. * ((shift(k * 1., 1, 1) > 0) & ~k)
        return v
    return f
def iris(c, R, slit=0., ry=1., big=False, pupil=.26, seed=0, off=(0., 0.)):
    """目玉: 外から 黒い縁 → 濃い紫 → 明るい紫 → 白い瞳。slit: 縦長の瞳の割合"""
    c = np.array(c, float)
    def f(p):
        d = p.Q - c; x, y = d[..., 0] - off[0], (d[..., 1] - off[1]) / ry; r = np.hypot(x, y) / R; a = np.arctan2(y, x); fr = np.full((p.h, p.w), p.face == 'north') if not big else (d[..., 2] < -.12 * R) & (p.face != 'south')
        pu = np.hypot(x / (1 - slit * .72), y / (1 + slit * 1.2)) / R / pupil; st = noise(np.stack([a * (9 if big else 5), r * 1.3, a * 0 + seed], -1), 1., 5) - .5; m = 9 if not big else 14
        v = np.select([pu < 1, pu < 1.28, r < .62, r < .8, r < .93], [6.6 + 0 * r, 1.2 + 0 * r, 5. - 2.6 * (r / .62) ** 1.5 + 2. * st, 2.5 - 1.2 * (r - .62) / .18 + 1.4 * st, .7 + 0 * r], -1.)
        if big: v = v + 1.3 * ((np.abs(r - .47) < .022) | (np.abs(r - .7) < .018)) * (pu > 1.28)
        v = v + .7 * ((np.hypot(x + R * .2, y - R * .24) / R) < .09) * (pu > 1); on = fr & (v > -.5); ve = np.abs(noise(p.Q, 2.6, 7 + seed) - .5) < .035; col = np.where(on[..., None], ramp(EY, v), np.where((ve & fr)[..., None], ramp(EY, 1.3), ramp(VD, 1. + 1.6 * noise(p.Q, 3, 4)))); p.glow = np.where(on & (v > 1.5), 1., np.where(on, .5, 0)); return col
    return f
def glowp(v=4., k=2.5, seed=0, cs=EY):
    """光のかたまり"""
    def f(p): p.glow = np.ones((p.h, p.w)); return ramp(cs, v + (noise(p.W, k, 9 + seed) - .5) * 2.2 + .5 * bevel(p, .6))
    return f
def linkp(l=0., t=1.5, cs=None):
    """鎖の輪1つ: 角を落とした長い輪"""
    pt = iron(.5 + l)
    def keep(p):
        if p.face not in ('north', 'south'): return np.ones((p.h, p.w), bool)
        th = max(1, round(t * p.D)); m = np.minimum.reduce([p.i, p.j, p.w - 1 - p.i, p.h - 1 - p.j]); a = np.minimum(p.i, p.w - 1 - p.i) + np.minimum(p.j, p.h - 1 - p.j); return (m < th) & (a > 0)
    return cutout(pt, keep)
# ---- 形
class VModel(Model):
    def __init__(self, *a, **k): super().__init__(*a, **k); self.pool = {}; self.noao = ()
    def C(self, b, name, a, z, paint, rot=(0, 0, 0), origin=None, sd=1, key=None, **k):
        """key: 同じ値の部品はテクスチャを共有する"""
        fg = {q: k.pop(q) for q in ('noao', 'noocc') if q in k}; super().C(b, name, a, z, paint, rot, origin, **k); c = self.cubes[-1]; c.update(fg); c['sd'] = sd; i = len(self.cubes) - 1
        if key is not None:
            key = (key, tuple(np.round(np.array(c['z']) - c['a'], 3)))
            if key in self.pool: c['mirror_of'] = self.pool[key]; c['same'] = True
            else: self.pool[key] = i
        return c
    def S2(self, b, name, a, z, paint, rot=(0, 0, 0), origin=None, only=None, **k):
        """左右対称に2つ。引数は +X (右) 側。塗りは左右で別々に描く (ひびとむらは左右で違う)"""
        o = origin if origin is not None else self.bones[b]['origin']
        if only != 'l': self.C(b, name + '_r', a, z, paint, rot, o, **k)
        if only != 'r': self.C(b.replace('right', 'left'), name + '_l', (-z[0], a[1], a[2]), (-a[0], z[1], z[2]), paint, (rot[0], -rot[1], -rot[2]), (-o[0], o[1], o[2]), sd=-1, **k)
    def seg(self, b, name, p, q, w, t, paint, n=(0, 0, 1), over=0., both=False, **k):
        """p から q へ渡す棒。w: 幅 (n に直角) t: 厚み (n の向き)。n は棒の +Z の向き"""
        for s in ((1, -1) if both else (k.pop('sd', 1),)):
            m = np.array([s, 1, 1]); P, Q_, n_ = np.array(p, float) * m, np.array(q, float) * m, np.array(n, float) * m; d = Q_ - P; L = float(np.linalg.norm(d)); L = round((L + 2 * over) * 2) / 2; c = (P + Q_) / 2; bn = b.replace('right', 'left') if s < 0 else b; self.C(bn, name + ({1: '_r', -1: '_l'}[s] if both else ''), c - [w / 2, L / 2, t / 2], c + [w / 2, L / 2, t / 2], paint, euler(basis(d, n_)), fl(c), sd=s, **k)
    def spike(self, b, name, p, d, w, L, paint, k=3, n=(0, 0, 1), both=False, curve=(0, 0, 0), sink=1., tipw=.75, t=1.):
        """先細りの棘。curve: 先へ行くほど曲がる向き"""
        d = unit(d); P = np.array(p, float) - d * sink; W = [w * (1 - i / k) ** .8 for i in range(k)]
        for i in range(k):
            l = (L + sink) / k * (1.15 if i == 0 else .93); q = P + d * l; v = max(tipw, round(W[i] * 2) / 2); self.seg(b, f'{name}{"abcdef"[i]}', P, q + d * .3, v, max(.5, round(v * t * 2) / 2), paint, n, both=both); P = q; d = unit(d + np.array(curve, float) / k)
    def world(self, b):
        ch = []
        while b: ch.append(b); b = self.bones[b]['parent']
        R, t = np.eye(3), np.zeros(3)
        for n in reversed(ch): o, pa = np.array(self.bones[n]['origin'], float), self.bones[n]['parent']; t = t + R @ (o - (np.array(self.bones[pa]['origin']) if pa else 0)); R = R @ rot(self.bones[n]['rot'])
        return R, t
    def into(self, b, p): R, t = self.world(b); return R.T @ (np.array(p, float) - t) + np.array(self.bones[b]['origin'])
    def limb(self, up, lo, end, target, pole):
        """2関節の静止時の角度を、先端 end が target に来るように決める"""
        S, E = (np.array(self.bones[b]['origin'], float) for b in (up, lo)); end = np.array(end, float); L1, L2 = np.linalg.norm(E - S), np.linalg.norm(end - E); T = np.array(target, float); el, short = ik(S, T, L1, L2, np.array(pole, float)); T = el + unit(T - el) * L2
        A = turn(unit(E - S), unit(el - S)); F = turn(unit(end - E), unit(T - el)); self.bones[up]['rot'] = euler(A); self.bones[lo]['rot'] = euler(A.T @ F)
        if short > .05: print('   届かない', up, round(short, 2))
        return F
    def pack(self):
        try: super().pack()
        except AssertionError as e: print('詰め直す:', e); sys.path[:0] = [TOP + '/forgotten_heavy']; from heavy import tight; tight(self)
    # ---- 影と塗り
    def frames(self):
        W = {b: self.world(b) for b in self.bones}; out = []
        for c in self.cubes: R, t = W[c['bone']]; ob, oc = np.array(self.bones[c['bone']]['origin'], float), np.array(c['origin'], float); Rc = rot(c['rot']); A = R @ Rc; out.append((A, t + R @ (oc - ob) - A @ oc))
        return out
    def shadow(self, k, pts, N, du, dv, H, Wd):
        """pts から外へ点を打ち、ほかの部品の中に入る割合 (0-1)"""
        s = 2 if max(H, Wd) > 10 else 1; q = pts[s // 2::s, s // 2::s].reshape(-1, 3); m = pts[s // 2::s, s // 2::s].shape[:2]
        if not len(q): return np.zeros((H, Wd))
        X = []; w = []
        for d, a in ((N, 1.), (unit(N + .9 * du), .7), (unit(N - .9 * du), .7), (unit(N + .9 * dv), .55), (unit(N - .9 * dv), .85)):
            for r, b in ((1.2, 1.1), (3.2, .9), (6.5, .6), (11, .35)): X.append(q + d * r); w.append(a * b)
        X = np.stack(X); w = np.array(w); hit = np.zeros(X.shape[:2], bool); lo, hi = X.reshape(-1, 3).min(0), X.reshape(-1, 3).max(0)
        for j in self.occ:
            if j == k or (self.box[j][1] < lo).any() or (self.box[j][0] > hi).any(): continue
            if self.zone[j] != self.zone[k] and 0 not in (self.zone[j], self.zone[k]): continue
            A, t = self.fr[j]; c = self.cubes[j]; Y = (X - t) @ A; hit |= ((Y > np.array(c['a']) + .02) & (Y < np.array(c['z']) - .02)).all(-1)
        a = (hit * w[:, None]).sum(0) / w.sum(); a = a.reshape(m); a = np.repeat(np.repeat(a, s, 0), s, 1); a = np.pad(a, ((0, max(0, H - a.shape[0])), (0, max(0, Wd - a.shape[1]))), 'edge')[:H, :Wd]
        for _ in range(2 if s > 1 else 0): b = np.pad(a, 1, 'edge'); a = (b[1:-1, 1:-1] * 2 + b[:-2, 1:-1] + b[2:, 1:-1] + b[1:-1, :-2] + b[1:-1, 2:]) / 6
        return np.clip(a * 1.5, 0, 1)
    def patches(self, k):
        c = self.cubes[k]; D = self.D; w, h, d = self.size(c); u, v = c['uv']; a0, z0 = np.array(c['a'], float), np.array(c['z'], float); A, t = self.fr[k]; E = np.eye(3)
        F = dict(up=(u + d, v, w, d, (z0[0], z0[1], z0[2]), -E[0], -E[2], E[1]), down=(u + d + w, v, w, d, (z0[0], a0[1], a0[2]), -E[0], E[2], -E[1]), south=(u + 2 * d + w, v + d, w, h, (a0[0], z0[1], z0[2]), E[0], -E[1], E[2]), west=(u + d + w, v + d, d, h, (a0[0], z0[1], a0[2]), E[2], -E[1], -E[0]), east=(u, v + d, d, h, (z0[0], z0[1], z0[2]), -E[2], -E[1], E[0]), north=(u + d, v + d, w, h, (z0[0], z0[1], a0[2]), -E[0], -E[1], -E[2]))
        for fi, (f, (fu, fv, fw, fh, o, du, dv, n)) in enumerate(F.items()):
            px, py = int(math.floor(fu * D + 1e-6)), int(math.floor(fv * D + 1e-6)); W, H = int(math.ceil((fu + fw) * D - 1e-6)) - px, int(math.ceil((fv + fh) * D - 1e-6)) - py
            j, i = np.mgrid[0:H, 0:W]; s, r = np.clip((px + i + .5) / D - fu, 0, fw), np.clip((py + j + .5) / D - fv, 0, fh); q = np.array(o) + s[..., None] * du + r[..., None] * dv; p = Patch(); p.face, p.fi, p.i, p.j, p.w, p.h, p.n, p.name, p.D = f, fi, i, j, W, H, k, c['name'], D
            p.Q = q - np.array(c.get('off', (0, 0, 0))); p.x, p.y, p.z = p.Q[..., 0] * c.get('sd', 1), p.Q[..., 1], p.Q[..., 2]; p.W = q @ A.T + t; p.N, p.du, p.dv = A @ n, A @ du, A @ dv; p.v, p.u = (j + .5) / H, (i + .5) / W; p.e = np.minimum.reduce([i, j, W - 1 - i, H - 1 - j]); p.L = int(np.argmax([w, h, d])); p.glow = np.zeros((H, W)); p.hole = np.zeros((H, W), bool); p.quiet = p.hole.copy()
            p.ao = self.shadow(k, p.W, p.N, p.du, p.dv, H, W) if not c.get('noao') else np.zeros((H, W)); yield px, py, p
    def paint1(self, k):
        c = self.cubes[k]; out = []
        for px, py, p in self.patches(k): col = np.clip(np.round(c['paint'](p)), 0, 255); g = np.clip(p.glow, 0, 1)[..., None]; a = ~p.hole; out.append((px, py, np.dstack([col, a * 255]).astype(np.uint8), np.dstack([np.round(col * g), (a & (g[..., 0] > 0)) * 255]).astype(np.uint8)))
        return out
    def paint(self):
        q = f'{HERE}/{self.name}/{self.name}_'
        if '--keep' in sys.argv: self.lit = Image.open(q + 'glow.png'); return Image.open(q + 'texture.png')      # 塗りは前のまま、動きだけ作り直す
        self.fr = self.frames(); self.box = []
        for c, (A, t) in zip(self.cubes, self.fr): q = np.array([[(c['a'], c['z'])[m >> i & 1][i] for i in range(3)] for m in range(8)]) @ A.T + t; self.box.append((q.min(0), q.max(0)))
        z = getattr(self, 'zones', lambda b: 0); self.zone = [z(c['bone']) for c in self.cubes]; self.occ = [i for i, c in enumerate(self.cubes) if not getattr(c['paint'], 'cut', 0) and not c.get('noao') and not c.get('noocc')]
        img = np.zeros((self.uvh * self.D, self.uv * self.D, 4), np.uint8); lit = np.zeros_like(img); todo = [i for i, c in enumerate(self.cubes) if c['mirror_of'] is None]; global _M; _M = self
        import multiprocessing as mp
        with mp.get_context('fork').Pool(4) as pool:
            for r in pool.imap_unordered(_job, todo, chunksize=6):
                for px, py, c, g in r: H, W = c.shape[:2]; m = c[..., 3] > 0; img[py:py + H, px:px + W][m] = c[m]; m = g[..., 3] > 0; lit[py:py + H, px:px + W][m] = g[m]
        self.lit = Image.fromarray(lit); return Image.fromarray(img)
def _job(k): return _M.paint1(k)
def snap(M):
    """抜きのある部品の大きさを、ドットの倍数にそろえる"""
    for c in M.cubes:
        if not getattr(c['paint'], 'cut', 0): continue
        for i in range(3):
            v = c['z'][i] - c['a'][i]; w = max(1, round(v * M.D + 1e-6)) / M.D
            if abs(v - w) > 1e-3: m = (c['a'][i] + c['z'][i]) / 2; c['a'][i], c['z'][i] = round(m - w / 2, 4), round(m + w / 2, 4)
def settle(M, step=None):
    """同じ向きの面が同じ平面で重なる組を探し、小さい方をわずかに膨らませる (世界の座標で調べる)"""
    step = step or getattr(M, 'gap', .03); fr = M.frames(); K = {}                                  # gap: 遠くから大きく見る物は広めに離す
    for c, (A, t) in zip(M.cubes, fr): K.setdefault(tuple((np.round(A, 2) + 0.).ravel()), []).append((c, A.T @ t))
    vol = lambda c: float(np.prod(np.array(c['z']) - c['a']))
    for _ in range(30):
        hit = 0
        for g in K.values():
            for i, (p, s) in enumerate(g):
                for q, r in g[i + 1:]:
                    a0, z0, a1, z1 = np.array(p['a']) + s - p['inflate'], np.array(p['z']) + s + p['inflate'], np.array(q['a']) + r - q['inflate'], np.array(q['z']) + r + q['inflate']; o = np.minimum(z0, z1) - np.maximum(a0, a1)
                    if any(all(o[j] > .01 for j in range(3) if j != k) and min(abs(a0[k] - a1[k]), abs(z0[k] - z1[k])) < step * .8 for k in range(3)): m = min(p, q, key=vol); m['inflate'] = round(m['inflate'] + step, 3); hit += 1
        if not hit: break
    return M
def near(M, gap=.06, least=3.):
    """ほとんど同じ平面で重なる面 (ちらついて見える組)。面の中で回っている組や、わずかに傾いた組も見る。[(広さ, 部品, 部品, 傾き)]"""
    F = []
    for k, (c, (A, t)) in enumerate(zip(M.cubes, M.frames())):
        if c['bone'].startswith(('fx_', 'scar_')): continue
        a, z = np.array(c['a']) - c['inflate'], np.array(c['z']) + c['inflate']; m, h = (a + z) / 2, (z - a) / 2
        for ax in range(3):
            for s in (1, -1): F.append((k, A[:, ax] * s, A @ (m + np.eye(3)[ax] * h[ax] * s) + t, A[:, (ax + 1) % 3], h[(ax + 1) % 3], A[:, (ax + 2) % 3], h[(ax + 2) % 3]))
    N = np.array([f[1] for f in F]); P = np.array([f[2] for f in F]); R = np.array([math.hypot(f[4], f[6]) for f in F]); I, J = np.where(np.triu(N @ N.T > math.cos(math.radians(3)), 1)); out = []
    for i, j in zip(I, J):
        f, q = F[i], F[j]
        if f[0] == q[0] or np.linalg.norm(P[i] - P[j]) > R[i] + R[j]: continue
        u, v = np.meshgrid(np.linspace(-1, 1, 41), np.linspace(-1, 1, 41)); X = f[2] + u[..., None] * f[4] * f[3] + v[..., None] * f[6] * f[5]; d = (X - q[2]); w = d @ q[1]; ins = (np.abs(d @ q[3]) < q[4]) & (np.abs(d @ q[5]) < q[6]) & (np.abs(w) < gap); ar = ins.mean() * 4 * f[4] * f[6]
        if ar > least: out.append((round(ar, 1), f[0], q[0], round(math.degrees(math.acos(min(1, N[i] @ N[j]))), 2)))
    return sorted(out, reverse=True)
def chain(M, bones, name, pts, w=5., L=8., t=1.5, l=0., parts=None):
    """鎖: 輪1つを1部品で作り、1つおきに 90 度回す。bones: 根元から順の骨 (輪を等分に割りふる)"""
    pts = [np.array(p, float) for p in pts]; ls = [np.linalg.norm(q - p) for p, q in zip(pts, pts[1:])]; T = sum(ls); n = max(1, round(T / (L - 2 * t)))
    def at(s):
        for p, q, k in zip(pts, pts[1:], ls):
            if s <= k + 1e-6: return p + (q - p) * s / k
            s -= k
        return pts[-1]
    for k in range(n):
        p, q = at(T * k / n), at(T * (k + 1) / n); d = unit(q - p); c = (p + q) / 2; s = unit(np.cross(d, (0, 0, 1) if abs(d[2]) < .9 else (0, 1, 0))); a = math.radians(48 if k % 2 else -42); nr = s * math.cos(a) + np.cross(d, s) * math.sin(a); h = np.array([w / 2, round((T / n / 2 + t) * 2) / 2, t / 2]); b = bones[min(len(bones) - 1, k * len(bones) // n)]; R, tb = M.world(b); o = M.into(b, c); M.C(b, f'{name}{k + 1}', o - h, o + h, linkp(l, t), euler(R.T @ basis(d, nr)), fl(o), key=('lk', w, t, l, k % 3))
def under(M, top):
    out = [top]
    for n in M.bones:
        if M.bones[n]['parent'] in out: out.append(n)
    return out
def shiftb(M, top, d):
    """骨 top と、その下の骨・部品をまとめて d だけずらす (塗りの座標は元のまま)"""
    d = np.array(d, float); U = under(M, top)
    for n in U: M.bones[n]['origin'] = fl(np.array(M.bones[n]['origin']) + d)
    for c in M.cubes:
        if c['bone'] in U:
            for k in ('a', 'z', 'origin'): c[k] = fl(np.array(c[k]) + d)
            c['off'] = np.array(c.get('off', (0, 0, 0))) + d
def finish(M, fn=None):
    snap(M); D = os.environ.get('OUT', f'{HERE}/{M.name}'); os.makedirs(D, exist_ok=True); settle(M)
    for _ in range(6):
        p = near(M, M.gap * .6 if hasattr(M, 'gap') else .02, 1.5)
        for i in {min(a, b, key=lambda i: float(np.prod(np.array(M.cubes[i]['z']) - M.cubes[i]['a']))) for _, a, b, _ in p}: M.cubes[i]['inflate'] = round(M.cubes[i]['inflate'] + getattr(M, 'gap', .03), 3)
        if not p: break
    print('近すぎる面', len(p)); M.save(D, fn(M) if fn and '--rest' not in sys.argv else ()); print(M.name, '部品', len(M.cubes))
