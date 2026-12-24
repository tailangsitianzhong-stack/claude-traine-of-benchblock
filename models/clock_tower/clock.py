"""歯車の時計塔 (clock_tower) の敵と置物に共通の色・塗り・部品。石・苔・琥珀の光は忘却の遺跡界 (forgotten.py) と同じで、金具・歯車・文字盤を足す。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(HERE); sys.path[:0] = [HERE, TOP, TOP + '/forgotten_ruins']
from forgotten import *
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, TOP]
CO = [(74, 36, 24), (118, 58, 34), (176, 94, 54), (212, 128, 80), (244, 178, 126)]                                # 赤銅
GD = [(82, 50, 22), (134, 88, 34), (188, 134, 50), (228, 180, 82), (255, 222, 140)]                               # 真鍮・黄金
BK = [(34, 32, 33), (56, 53, 53), (84, 80, 79), (118, 113, 110), (158, 153, 148)]                                 # 王の黒鋼
ST = [(52, 56, 64), (82, 88, 97), (118, 126, 136), (160, 168, 178), (212, 220, 228)]                              # 鋼
LR = [(54, 28, 24), (86, 46, 36), (122, 68, 52), (154, 94, 70)]                                                   # 赤茶の革
LD = [(38, 32, 27), (58, 49, 41), (80, 69, 56), (102, 90, 74)]                                                    # 黒ずんだ革・ズボン
LB = [(52, 33, 22), (82, 54, 34), (114, 78, 48), (146, 104, 66)]                                                  # 茶の革・帯
WK_ = [(104, 74, 34), (146, 108, 52), (184, 144, 76), (212, 176, 108)]                                            # 編んだ籠
CL = [(52, 26, 24), (80, 40, 34), (108, 56, 46), (136, 78, 60)]                                                   # 赤茶の布
TG = [(20, 78, 68), (36, 134, 112), (74, 200, 160), (150, 238, 204), (224, 255, 242)]                             # 緑の結晶の光
GEM = [(92, 14, 30), (160, 26, 48), (214, 56, 78), (250, 140, 150)]                                               # 赤い宝石
PL = [(120, 98, 66), (168, 142, 100), (206, 182, 138), (232, 214, 176)]                                           # 砲手の素焼きの面・木口
SUN9 = ['....#....', '.#.....#.', '...###...', '..#...#..', '#.#...#.#', '..#...#..', '...#.#...', '.#.....#.', '.........']   # 欠けた太陽: 下が欠けた輪と短い光条
def sunart(n, r=.5, w=1.3, gap=38, rays=8, ray=(.68, 1.0), rw=.75):
    """大きな紋章。n: 一辺のドット数"""
    out = []
    for j in range(n):
        L = ''
        for i in range(n):
            x, y = i + .5 - n / 2, n / 2 - j - .5; R = n / 2; d = math.hypot(x, y); a = math.degrees(math.atan2(x, -y)); on = abs(d - r * R) < w / 2 and abs(a) > gap
            for k in range(rays):
                t = math.radians(360 / rays * k); u, v = x * math.sin(t) + y * math.cos(t), x * math.cos(t) - y * math.sin(t)
                if abs(360 / rays * k - 180) > 1 and ray[0] * R <= u <= (ray[1] if k % 2 == 0 else ray[1] * .94) * R and abs(v) < rw: on = True
            L += '#' if on else '.'
        out.append(L)
    return out
SUN13, SUN21 = sunart(13), sunart(21, w=2, rw=1.05)
SUN17 = ['........#........', '..#.....#.....#..', '...#....#....#...', '....#.......#....', '......#####......', '.....##...##.....', '....##.....##....', '....#.......#....', '###.#.......#.###', '....#.......#....', '....##.....##....', '.....#.....#.....', '.................', '....#.......#....', '...#.........#...', '..#...........#..', '.................']
def seal(M, b, name, c, d=.6, cs=CO, art=SUN9, face='north', back=None, dens=None, w=None):
    """枠つきの紋章の板。c: 表の面の中心"""
    D = dens or M.D; h = (len(art) + 2) / D / 2 if w is None else w / 2; s = 1 if face == 'north' else -1; z = sorted((c[2], c[2] + s * d)); M.C(b, name, (c[0] - h, c[1] - h, z[0]), (c[0] + h, c[1] + h, z[1]), stamp((trim if w is None else (lambda p, *_, **__: p))(back or (lambda q: ramp(cs, .35 + .5 * rnd(q.i // 2, q.j // 2, 3) + (1.2 if q.face != face else 0))), cs, lift=.4), art, c[0], c[1], (face,), halo=False, D=D), dens=dens)
def mm(s, a, z): return (min(a[0] * s, z[0] * s), a[1], a[2]), (max(a[0] * s, z[0] * s), z[1], z[2])
def side2(): return ((1, 'right'), (-1, 'left'))
def fl(v): return [round(float(x), 4) for x in v]
def stone(moss=.2, drip=.3, lift=0., **k): return rock(SG, moss, drip, lift=lift, **k)
def met(cs=CO, lift=0., wear=1.):
    """鍛えた金属: 上の縁が明るく下が暗い、大きめのむら"""
    def f(q):
        e, t, b = edge(q); v = 1.9 + lift + (noise(q, 3.2, 3) - .5) * 1.3 * wear + (rnd(q.i // 2, q.j // 2, q.n, F(q)) - .5) * .5
        if q.face == 'up': v += .7
        elif q.face == 'down': v -= .9
        elif min(q.w, q.h) > 2: v += .9 if t == 0 else -.8 if b == 0 else .3 if e == 0 else 0
        return ramp(cs, v)
    return f
def trim(inner, cs=GD, wide=1, faces=('north', 'south', 'east', 'west'), sides='tbs', lift=0.):
    """縁を金具で囲んだ板"""
    def f(q):
        if q.face in faces:
            e, t, b = edge(q); m = min(e if 's' in sides else 99, t if 't' in sides else 99, b if 'b' in sides else 99)
            if m < wide: return ramp(cs, 2.5 + lift + (.9 if t == 0 else -.9 if b == 0 else 0) + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .8)
            if m == wide: return mix(inner(q)[:3], (0, 0, 0), .32)
        return inner(q)
    return f
def rivets(paint, cs=CO, step=4, row=None, faces=('north', 'south', 'east', 'west')):
    """帯の鋲。row: 上から何ドット目"""
    def f(q):
        if q.face in faces:
            r = q.h // 2 if row is None else row
            if q.j == r and q.i % step == step // 2: return ramp(cs, 3.6)
            if q.j == r + 1 and q.i % step == step // 2: return ramp(cs, .4)
        return paint(q)
    return f
def clothp(cs=CL, lift=0.): return ember.cloth(cs, lift)
def gemp(cs=GEM, lift=0., glow=False):
    """宝石: 左上が明るい"""
    def f(q): c = ramp(cs, len(cs) - 1.2 + lift - (len(cs) - 1.4) * (q.i + q.j) / max(1, q.w + q.h - 2) + (rnd(q.i, q.j) - .5) * .3 + (.5 if q.face == 'up' else 0)); return lit(c) if glow else c
    return f
def boxgem(frame=GD, cs=GEM, wide=1, glow=False, v=None):
    """四角い枠にはめた石。cs=None: 琥珀の光"""
    def f(q):
        m = min(edge(q))
        if q.face in ('up', 'down') or m < wide: return ramp(frame, 2.6 + (.8 if q.j == 0 or q.face == 'up' else -.8 if q.j == q.h - 1 else 0) + (rnd(q.i, q.j, q.n) - .5) * .5)
        if m == wide and q.i + q.j > (q.w + q.h) / 2 and min(q.w, q.h) > 2 * wide + 3: c = 1.
        else: c = 3.4 - 1.8 * (q.i + q.j - 2 * wide) / max(1, q.w + q.h - 4 * wide - 2)
        return glowc((v or 4.8) - (3.4 - c) * .6) if cs is None else lit(ramp(cs, c * (len(cs) - 1) / 3.4)) if glow else ramp(cs, c * (len(cs) - 1) / 3.4)
    return f
def cut(f): f.cut = True; return f

# ---- 絵を写す塗り
def pic(img, cx, cy, faces=('north', 'south'), D=2, side=None, axis='x', flip=False):
    """絵 (RGBA の配列。アルファ 0 = 抜く、1 = 光る、それ以外 = ふつう) を、中心 (cx, cy) に D ドット/単位で写す。絵の左 = キャラの右 (+X)"""
    H, W = img.shape[:2]
    def f(q):
        if q.face not in faces: return side(q) if side else None
        a = (q.x if axis == 'x' else q.z) - cx; a = -a if flip and q.face == 'south' else a; i, j = math.floor(W / 2 - a * D), math.floor(H / 2 - (q.y - cy) * D)
        if not (0 <= i < W and 0 <= j < H) or img[j, i, 3] == 0: return None
        c = tuple(int(v) for v in img[j, i, :3]); return lit(c) if img[j, i, 3] == 1 else c
    return cut(f)

# ---- 歯車
def cogp(cs, c, R, axis='z', hub=0., ring=0., lift=0., hubc=None, dark=None):
    """歯車の面: 外の縁が明るく、内に暗い溝の輪、中に軸。中心からの距離で決めるので、回した板どうしの模様がつながる"""
    fs = dict(z=('north', 'south'), x=('east', 'west'), y=('up', 'down'))[axis]; ax = dict(z=(0, 1), x=(2, 1), y=(0, 2))[axis]
    def f(q):
        p = (q.x, q.y, q.z); r = math.hypot(p[ax[0]] - c[ax[0]], p[ax[1]] - c[ax[1]]) / R; n = (rnd(q.i // 2, q.j // 2, q.n) - .5) * .5
        if q.face not in fs: return ramp(cs, 1.4 + lift + n + (.8 if q.face == 'up' else -.6 if q.face == 'down' else 0))
        if hub and r < hub * .55: return hubc(q) if hubc else ramp(DS, .4)
        if hub and r < hub: return ramp(cs, 3.1 + lift + n)
        if ring and r < ring: return ramp(dark or cs, .5 + n) if dark is None else ramp(dark, 1.2 + n)
        return ramp(cs, 2.3 + lift + n + (.8 if .62 < r < .74 else 0) - (.5 if r > .93 else 0))
    return f
def cog(M, b, name, c, R, t, cs=CO, axis='z', a0=0., tw=.2, teeth_=8, dens=None, paint=None, **k):
    """8 枚歯の歯車: 歯の棒4本と、45 度ずらした四角2枚"""
    c = fl(c); g = 1 / (dens or M.D); p = paint or cogp(cs, c, R, axis, **k); h = max(g, round(R * .57 / g) * g); w = max(g, round(R * tw * 2 / g) * g) / 2; n = teeth_ // 2
    def put(nm, a, e, d, ang):
        d = t / 2 - d; q = dict(z=((a, e, d), (0, 0, ang)), x=((d, e, a), (ang, 0, 0)), y=((a, d, e), (0, ang, 0)))[axis]; v = np.array(q[0]); M.C(b, f'{name}_{nm}', np.array(c) - v, np.array(c) + v, p, q[1], c, dens=dens)
    for i in range(2): put('ab'[i], h, h, .04 * i, a0 + 45 * i)
    for i in range(n): put(f't{i + 1}', w, R, .12 + .04 * i, a0 + 180 / n * i)
def cogring(M, b, name, c, R, r, t, cs=GD, n=8, tooth=1.5, a0=0., tw=None, dens=None, paint=None, tn=None):
    """穴のあいた歯車: 板 n 枚の輪と歯。r: 穴の半径  R: 輪の外 (歯を除く)"""
    c = fl(c); p = paint or cogp(cs, c, R + tooth, 'z'); ringz(M, b, name, c, (R + r) / 2, R - r, t, n, p, a0=a0, dens=dens); tw = tw or R * .42
    teeth(M, b, name + '_t', c, R - .4, [(a0 + 360 / (tn or n) * k, tw, tooth + .4) for k in range(tn or n)], t - .16, p, dens=dens)
def cogart(R, cs=GD, n=8, hole=.42, tooth=.24, D=2, hub=None, tw=.5, dark=None):
    """歯車の絵 (小さい歯車用の切り抜き)"""
    S = int(round(R * 2 * D)); A = np.zeros((S, S, 4), np.uint8)
    for j in range(S):
        for i in range(S):
            x, y = (i + .5 - S / 2) / (S / 2), (j + .5 - S / 2) / (S / 2); r = math.hypot(x, y); a = (math.degrees(math.atan2(y, x)) / 360 * n) % 1; t = min(a, 1 - a) < tw / 2
            if r > 1.06 or r > 1 - tooth and not t: continue
            if r < hole:
                if hub is None: continue
                A[j, i] = (*ramp(hub, 3 - 2.4 * r / hole), 255); continue
            v = 2.4 + (.9 if r < hole + .16 else -.6 if r > .92 else 0) - .7 * (x + y) * .6 + (rnd(i, j, S) - .5) * .5; A[j, i] = (*ramp(dark or cs, v), 255)
    return A
def cogflat(M, b, name, c, R, t, cs=GD, dens=None, axis='z', r=(0, 0, 0), **k):
    """小さい歯車: 絵を切り抜いた板"""
    c = fl(c); D = dens or M.D; s = round(R * D) / D; img = cogart(s, cs, D=D, **k); h = np.array([s, s, t / 2] if axis == 'z' else [t / 2, s, s]); M.C(b, name, np.array(c) - h, np.array(c) + h, pic(img, c[0] if axis == 'z' else c[2], c[1], ('north', 'south') if axis == 'z' else ('east', 'west'), D, axis='x' if axis == 'z' else 'z'), r, c, dens=dens)
# ---- 丸い物
def drum(M, b, name, c, w, L, paint, axis='z', k=.28, d=.1, dens=None):
    """角を落とした筒: 十字に重ねた箱2つ。w: 太さ L: 長さ"""
    c = np.array(c, float); g = 1 / (dens or M.D); s = w - 2 * max(g, round(w * k / g) * g)
    for n, (u, v, l) in enumerate(((w, s, L), (s, w, L - d))): h = np.array(dict(z=(u, v, l), x=(l, u, v), y=(u, l, v))[axis]) / 2; M.C(b, f'{name}_{"ab"[n]}', c - h, c + h, paint, dens=dens)
def ball(M, b, name, c, w, paint, dens=None):
    """丸い玉: 3方向の箱"""
    c = np.array(c, float); g = 1 / (dens or M.D); s = w - 2 * max(g, round(w * .17 / g) * g)
    for n, v in enumerate(((w, s, s), (s, w, s), (s, s, w))): M.C(b, f'{name}_{"abc"[n]}', c - np.array(v) / 2, c + np.array(v) / 2, paint, dens=dens)
def ballp(cs, c, w, shine=1.):
    """丸い陰: 右上手前から光が当たる"""
    L = unitv((.45, .75, -.6))
    def f(q): n = unitv(np.array([q.x - c[0], q.y - c[1], q.z - c[2]]) + 1e-6); k = float(n @ L); return ramp(cs, len(cs) - 1 if k > .93 and shine else .9 + 1.5 * k + (rnd(q.i, q.j, q.n) - .5) * .4)
    return f
def chain1(M, b, name, pts, cs=DS, w=1.5, L=2.5, t=.5, lift=0., dens=None):
    """点の列に沿う鎖。輪1つを1部品 (切り抜きの板) で作り、1つおきに 90 度回す"""
    pts = [np.array(p, float) for p in pts]; ls = [np.linalg.norm(q - p) for p, q in zip(pts, pts[1:])]; T = sum(ls); n = max(1, round(T / (L - 2 * t)))
    def at(s):
        for p, q, l in zip(pts, pts[1:], ls):
            if s <= l + 1e-6: return p + (q - p) * s / l
            s -= l
        return pts[-1]
    def f(q):
        if q.face in ('up', 'down'): return ramp(cs, 2.4 + lift)
        if q.face in ('east', 'west'): return ramp(cs, 1.6 + lift)
        th = max(1, round(t * (dens or M.D))); m = min(edge(q)); return ramp(cs, 3.2 + lift - .9 * (q.i > q.w // 2) - .6 * (q.j == q.h - 1)) if m < th else None
    f = cut(f)
    for k in range(n):
        p, q = at(T * k / n), at(T * (k + 1) / n); d = unitv(q - p); c = (p + q) / 2; h = (T / n) / 2 + t; s = np.cross(d, (0, 0, 1) if abs(d[2]) < .9 else (0, 1, 0)); s = unitv(s); nrm = np.cross(s, d) if k % 2 else s
        o = fl(c); hh = np.array([w / 2, round(h * M.D) / M.D, t / 2]); M.C(b, f'{name}{k + 1}', np.array(o) - hh, np.array(o) + hh, f, euler(basis(d, nrm)), o, dens=dens); share(M, (tuple(np.round(hh, 3)), cs[0], lift))
def share(M, key):
    """同じ形・同じ塗りの部品は、最初の1つのテクスチャを使い回す (今足した部品に使う)"""
    M.pool = getattr(M, 'pool', {}); i = len(M.cubes) - 1
    if key in M.pool: M.cubes[i]['mirror_of'] = M.pool[key]; M.cubes[i]['same'] = True
    else: M.pool[key] = i
def twin(M, src, dst):
    """名前が dst で始まる部品に、src で始まる同じ部品のテクスチャを使わせる"""
    I = {c['name'][len(src):]: i for i, c in enumerate(M.cubes) if c['name'].startswith(src)}
    for c in M.cubes:
        if c['name'].startswith(dst) and c['name'][len(dst):] in I and c['mirror_of'] is None: c['mirror_of'] = I[c['name'][len(dst):]]; c['same'] = True
def hold(M, name, parent, P, d, n=(0, 0, 1)):
    """世界の点 P に、+Y を d、+Z を n に向けた武器の骨を作る。原点を返す"""
    H = at_world(M, parent, P); H = np.array([round(float(v) * 4) / 4 for v in H]); R, _ = world(M, parent); M.bone(name, parent, fl(H), euler(R.T @ basis(d, n))); return H
def upright(M, b): R, _ = world(M, b); M.bones[b]['rot'] = euler(R.T)
def feet(M, x, y, to, turn_=12, pole=(.35, 0, -1)):
    """両脚の逆算。to(s) -> 足首の行き先"""
    for s, n in side2(): Fs = limb(M, f'{n}_leg', f'{n}_shin', (x * s, y, 0), to(s), (pole[0] * s, *pole[1:])); M.bones[f'{n}_foot']['rot'] = euler(Fs.T @ rot((0, -turn_ * s, 0)))
def glowring(M, b, at, r, n, w, h, cs=TG, seed=0):
    """床や体を囲む光の輪: 外を向いた切り抜きの板"""
    M.bone(b, 'root', at); g = 1 / M.D
    def f(q):
        if q.face not in ('north', 'south'): return None
        u = abs((q.i + .5) / q.w - .5) * 2; d = abs((q.j + .5) / q.h - .5) * 2; return lit(ramp(cs, 4.2 - 3 * d + (rnd(q.i, q.j, q.n) - .5))) if d < .4 + .6 * rnd(q.i // 2, q.n, seed) else None
    f = cut(f)
    for k in range(n): a = 360 / n * k; M.C(b, f'{b}_{k + 1}', (at[0] - w / 2, at[1] - h / 2, at[2] - r - .25), (at[0] + w / 2, at[1] + h / 2, at[2] - r + .25), f, (0, a, 0), fl(at))

# ---- 文字盤
ROMAN = ['XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI']
def dial(Ro, Ri, D=2, num=None, face=(3.1, 4.7), ink=(96, 54, 26), size=None, dots=True, glow=True):
    """文字盤の絵。Ro/Ri: 外と内の半径 (単位)。数字は外を頭にして並ぶ。アルファ 1 = 光る"""
    S = int(round(Ro * 2 * D)); A = np.zeros((S, S, 4), np.uint8); c = S / 2; K = 8; big = Image.new('L', (S * K, S * K)); dr = ImageDraw.Draw(big); h = (size or (Ro - Ri) * .5) * D * K; rm = ((Ro + Ri) / 2 + (.25 if dots else 0) - (.6 if dots else 0)) * D * K; lw = int(1.15 * K)
    for n, s in enumerate(num or ROMAN):
        th = math.radians(30 * n); w = dict(I=.36, V=.74, X=.74); tot = sum(w[q] for q in s) * h; x = -tot / 2
        P = lambda u, v: (c * K + (u * math.cos(th) + (rm + v) * math.sin(th)), c * K - (-u * math.sin(th) + (rm + v) * math.cos(th)))
        for q in s:
            W = w[q] * h; a, e = x + W * .14, x + W * .86; m = (a + e) / 2; T, B = h / 2, -h / 2
            for u0, v0, u1, v1 in dict(I=[(m, B, m, T)], V=[(a, T, m, B), (e, T, m, B)], X=[(a, T, e, B), (e, T, a, B)])[q]: dr.line([P(u0, v0), P(u1, v1)], fill=255, width=lw)
            x += W
        for v in (h / 2, -h / 2): dr.line([P(-tot / 2, v), P(tot / 2, v)], fill=255, width=int(.8 * K))
    ink_ = np.array(big.resize((S, S), Image.BOX)) / 255.
    for j in range(S):
        for i in range(S):
            x, y = i + .5 - c, j + .5 - c; r = math.hypot(x, y) / D; a = math.degrees(math.atan2(x, -y)) % 360
            if not Ri <= r <= Ro: continue
            u = (r - Ri) / (Ro - Ri); v = face[0] + (face[1] - face[0]) * (1 - abs(u - .5) * 2) ** .6 + (rnd(i // 2, j // 2, 5) - .5) * .5; col, al = ramp(LV, v), 1
            if dots and Ro - 1.6 < r < Ro - .4: k = (a / 6) % 1; col, al = (ramp(GD, 3.6), 255) if .2 < k < .8 and round(a / 6 - .5) % 5 else (ramp(CO, .4), 255) if .2 < k < .8 else (col, al)
            if ink_[j, i] > .46: col, al = ink, 255
            A[j, i] = (*col, al if glow else 255)
    return A
def spear(M, b, name, c, L, w, t, cs, a=0., tail=1., z=0.):
    """時計の針: 細い軸と、槍の穂先。+Y が先"""
    c = np.array(fl(c)); p = met(cs, .3)
    for k, (y0, y1, ww) in enumerate(((-tail, L * .72, w * .4), (L * .66, L * .74, w * 1.), (L * .74, L * .84, w * .74), (L * .84, L, w * .36))): g = 1 / M.D; v = max(g, round(ww / g) * g); M.C(b, f'{name}_{k + 1}', c + [-v / 2, round(y0 * 4) / 4, z - t / 2 + .03 * k], c + [v / 2, round(y1 * 4) / 4, z + t / 2 - .03 * k], p, (0, 0, a), fl(c))
def finish(M, fn=None):
    os.makedirs(f'{HERE}/{M.name}', exist_ok=True); settle(M); M.save(f'{HERE}/{M.name}', fn(M) if fn and '--rest' not in sys.argv else ())
    g = f'{HERE}/{M.name}/{M.name}_glow.png'
    if not M.lit: Image.new('RGBA', (M.uv * M.D, M.uvh * M.D)).save(g, optimize=True)                               # 光る所が無くても透明な画像を付ける
