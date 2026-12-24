"""忘却の遺跡界の敵 (forgotten_ruins) に共通の色・塗り・部品。塗りの仕組みは ember / shiden / kessho と同じで、色を石と琥珀に差し替える。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(HERE); sys.path[:0] = [HERE, TOP, TOP + '/kessho']
from kessho import *
import ember, crystal
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, TOP]
ember.LV = LV = [(96, 44, 14), (138, 74, 22), (217, 138, 43), (244, 170, 66), (255, 207, 107), (255, 241, 200)]          # 琥珀の光 (目・紋章・火)
ember.RU = RU = [(72, 46, 34), (108, 66, 44), (146, 92, 60)]                                                       # 錆・焦げ
SG = [(54, 52, 57), (86, 83, 90), (121, 118, 125), (157, 154, 161), (196, 193, 200)]                              # 都の石
MS_ = [(42, 56, 28), (62, 84, 38), (92, 118, 50), (128, 152, 66), (160, 176, 88)]                                  # 苔
CU = [(36, 74, 68), (58, 108, 98), (92, 146, 134), (140, 190, 176), (190, 226, 212)]                              # 緑青の銅
SD = [(112, 86, 54), (152, 122, 80), (198, 170, 116), (226, 204, 152), (244, 230, 188)]                           # 砂岩と布
RC = [(88, 44, 24), (134, 72, 38), (188, 112, 58), (226, 156, 92), (252, 198, 134)]                               # 赤銅・真鍮
DS = [(34, 34, 40), (54, 54, 61), (78, 77, 86), (108, 105, 115), (143, 138, 150)]                                 # 深層岩・黒い鉄
RI = [(52, 36, 32), (84, 58, 48), (122, 86, 68), (160, 118, 92)]                                                  # 錆びた鉄
WD_ = [(54, 36, 26), (84, 57, 38), (116, 80, 52), (148, 106, 70)]                                                  # 木
BC = [(50, 41, 34), (80, 66, 52), (110, 92, 70), (142, 122, 94)]                                                  # 朽ちた茶の布
NV = [(29, 27, 34), (45, 42, 51), (65, 60, 69), (90, 83, 91)]                                                    # 術師の黒い衣
SM = [(120, 112, 108), (156, 150, 146), (190, 186, 184), (222, 220, 220)]                                         # 霧
VOID = ember.VOID = crystal.VOID = (18, 14, 14)
ember.IR = IR = DS
SH = dict(north=1.1, east=1.16, west=1.16, south=1.1, up=1.08, down=1.2)

def mossy(q, amt, drip=0):
    """苔の付く所か。上の面と上の縁に多く、縁からしずく状に垂れる"""
    if not amt: return False
    n = noise(q, 5.0, 11)
    if q.face == 'up': return n < .28 + amt * .75
    if q.face == 'down': return False
    d = (1.2 + 6 * drip) * rnd(q.i // 2, q.n, F(q), 77) ** 1.2 * (amt * 2.2) * (1 if min(q.w, q.h) >= 4 else .6)
    if amt < .3: d -= 1.6 * (1 - amt / .3)
    return q.j < d or n < amt * .78 - .02
def moss_c(q, lift=0.): return ramp(MS_, 1.6 + lift + (rnd(q.i // 2, q.j // 2, q.n, 81) - .5) * 1.9 + (rnd(q.i, q.j, q.n, 82) - .5) * 1.1 + (.7 if q.face == 'up' else 0))
def rock(cs=SG, moss=0., drip=0., glow=0., lift=0., crack=.5, seams=None, rust=0., k=5.5, trim=0):
    """石の板: 塊ごとの明暗、明るい上の縁と暗い下の縁、細いひび。seams=(高さ, 幅): 石積みの目地  glow: ひびが琥珀に光る割合  trim: 縁取りの溝"""
    def f(q):
        e, t, b = edge(q); side = q.face not in ('up', 'down'); big = min(q.w, q.h) >= 5
        if mossy(q, moss, drip): return moss_c(q)
        if glow and big and side:
            c = hot(q, 3, .045, 1 - glow, k * .8)
            if c: return c
        r = rnd((q.i + q.n) // 3, (q.j + q.n) // 3, q.n, F(q)); v = 1.95 + lift + (noise(q, k, 2) - .5) * 1.0 + (.42 if r > .74 else -.42 if r < .26 else 0) + (rnd(q.i, q.j, q.n, F(q)) - .5) * .28
        if side: v += (.85 if t == 0 else -.75 if b == 0 else .35 if e == 0 else 0) * (1 if q.h >= 4 else .5)
        else: v = v + .55 + (.35 if min(e, t, b) == 0 else 0) if q.face == 'up' else .5
        if seams and side:
            sh, sw = seams; a = q.i + (sw // 2 if (q.j // sh) % 2 else 0) + q.n * 3; jj, ii = q.j % sh, a % sw
            if (jj == sh - 1 and b > 0) or (ii == sw - 1 and e > 0): return ramp(cs, .55)
            v += (rnd(a // sw, q.j // sh, q.n, 52) - .5) * .7 + (.45 if jj == 0 else 0)
        if trim and side and big and min(e, t, b) == trim: return ramp(cs, .7)
        if crack and big and side and noise(q, k * 1.4, 7) > .72 - .3 * crack and abs(noise(q, k * .9, 6) - .5) < .035: return ramp(cs, .35)
        if rust and noise(q, 4.2, 13) < rust * .6 + .08 and rnd(q.i, q.j, q.n, 5) > .2: return mix(ramp(RU, .6 + v * .4), ramp(cs, v), .25)
        return ramp(cs, v)
    return f
def moss_(lift=0.): return lambda q: moss_c(q, lift)
def metal(cs=CU, wear=.35, lift=0.):
    """古い刃・金具: 縁が明るく欠け、塊のむら"""
    def f(q):
        e, t, b = edge(q); v = 1.7 + lift + (noise(q, 4, 3) - .5) * 1.9 + (rnd(q.i, q.j, q.n) - .5) * .4 + (.7 if min(e, t, b) == 0 else 0)
        return ramp(cs, v + (.8 if q.face == 'up' else -.8 if q.face == 'down' else 0))
    return f
def band(cs, lift=0.): return tone(cs, (2, 2), 1.7 + lift)
wood_, leather, rusty, copper = tone(WD_, (1, 3), 1.6), tone(WD_, (3, 1), 1.0), tone(RI, (2, 2), 1.6), tone(RC, (2, 2), 2.0)
def grain(cs=WD_, lift=0.):
    """木目: 長い方の辺に沿うすじ"""
    def f(q):
        a, b = (q.i, q.j) if q.h >= q.w else (q.j, q.i); return ramp(cs, 1.55 + lift + (rnd(a, b // 4, q.n, F(q)) - .5) * 1.3 + (rnd(a, b, q.n) - .5) * .3 + (.5 if q.face == 'up' else -.6 if q.face == 'down' else 0))
    return f

# ---- 紋章「欠けた太陽」: 下の一部が欠けた円と短い光条
SUN7 = ['...#...', '#.....#', '..###..', '..#.#..', '#.#...#', '.......', '.#...#.']
SUN9 = ['....#....', '.#..#..#.', '...###...', '..#...#..', '#.#...#.#', '..#......', '...#..#..', '.#.....#.', '....#....']
SUN11 = ['.....#.....', '.#...#...#.', '..#.....#..', '....###....', '...#...#...', '##.#...#.##', '...#...#...', '....#......', '..#.....#..', '.#.......#.', '.....#.....']
SUN15 = ['.......#.......', '..#....#....#..', '...#.......#...', '.....#####.....', '....##...##....', '...##.....##...', '...#.......#...', '##.#.......#.##', '...#.......#...', '...##..........', '....##.........', '.....###...#...', '...#........#..', '..#....#.......', '.......#.......']
def stamp(paint, art, cx, cy, faces=('north',), v=4.2, halo=True, axis=None, D=2):
    """面に紋章を光らせる。cx, cy: 中心 (モデルの座標)"""
    n = len(art); W = len(art[0])
    def on(i, j): return 0 <= j < n and 0 <= i < W and art[j][i] == '#'
    def f(q):
        if q.face in faces:
            a = q.x if (axis or ('x' if q.face in ('north', 'south') else 'z')) == 'x' else q.z
            i, j = math.floor((a - cx) * D + W / 2 + 1e-6), math.floor((cy - q.y) * D + n / 2 + 1e-6)
            if on(i, j): return glowc(v + (rnd(q.i, q.j, 9) - .5) * .8)
            if halo and any(on(i + a_, j + b_) for a_, b_ in ((1, 0), (-1, 0), (0, 1), (0, -1))): return ramp(RU, .3)
        return paint(q)
    return f
def eyes(paint, x0, x1, y0, y1, slant=0., v=4.6, frame_=None, face='north'):
    """左右の光る目"""
    def f(q):
        if q.face != face: return paint(q)
        ax = abs(q.x); lo = (ax - x0) * slant
        if x0 <= ax < x1 and y0 + lo <= q.y < y1 + lo: return glowc(v - .9 * (ax - x0) / (x1 - x0) * (rnd(q.i, q.j) > .3))
        if frame_ and x0 - .5 <= ax < x1 + .5 and y0 + lo - .5 <= q.y < y1 + lo + .5: return ramp(frame_, .2)
        return paint(q)
    return f
def key(paint, cs, x0=None):
    """四角い渦の彫り (古い文明の文様)。面の真ん中に大きさを合わせて彫る"""
    def f(q):
        if q.face in ('up', 'down') or min(q.w, q.h) < 6: return paint(q)
        n = min(q.w, q.h) - 2; i, j = q.i - (q.w - n) // 2, q.j - (q.h - n) // 2
        if not (0 <= i < n and 0 <= j < n): return paint(q)
        m = min(i, j, n - 1 - i, n - 1 - j); return ramp(cs, .6) if m % 2 == 0 and not (m == 0 and j == n - 1 and i > n - 3) else paint(q)
    return f
def runes(paint, v=3.6, step=6, faces=('north', 'south'), w=3):
    """縦に並ぶ光る文字"""
    G = ['##.', '.##', '#.#', '###', '#..', '..#', '.#.']
    def f(q):
        if q.face in faces:
            c = (q.w - w) // 2; i, k, j = q.i - c, q.j // step, q.j % step
            if 0 <= i < w and 1 <= j < step - 1 and G[int(rnd(k, j, q.n, 3) * 6.99)][i % 3] == '#': return glowc(v + (rnd(q.i, q.j) - .5) * .8)
        return paint(q)
    return f
def framey(inner, edge_, wide=1, faces=('north', 'south')):
    """布や板の縁を別の色に"""
    def f(q): return edge_(q) if q.face in faces and edge(q)[0] < wide else inner(q)
    return f
def rag(cs, y0, amp, seed=0, step=.5, lift=0., hem=None): return torn(ember.cloth(cs, lift), y0, amp, step, seed, hem)
def vine(y0, amp, seed=0, dense=.72):
    """垂れる苔・蔦: 列ごとに長さが違う切り抜き"""
    def f(q):
        if q.face == 'down' or q.w <= 1 and q.face != 'up': return None
        if q.face == 'up': return moss_c(q)
        a = q.x if q.face in ('north', 'south') else q.z; d = q.y - y0 - amp * rnd((a + 90) / .5, seed, 41) ** 1.1
        return None if d < 0 or (d < amp * .8 and rnd(q.i, q.j // 2, seed, 42) > dense) else moss_c(q, .3 * (d < 1) - .25)
    f.cut = True; return f

# ---- 形
def ringz(M, b, name, c, r, w, t, n, paint, skip=(), a0=0., z=0., inflate_odd=.03, dens=None):
    """正面を向いた輪: n 個の板を中心 c のまわりに並べる。r: 内と外の中間の半径  skip: 抜く番号 (0 = 真上, 右回り)"""
    c = [float(v) for v in c]; L = 2 * (r + w / 2) * math.tan(math.pi / n)
    for k in range(n):
        if k in skip: continue
        a = a0 + 360 / n * k; d = inflate_odd * (k % 2); M.C(b, f'{name}_{k + 1}', (c[0] - L / 2, c[1] + r - w / 2, c[2] - t / 2 - d), (c[0] + L / 2, c[1] + r + w / 2, c[2] + t / 2 + d), paint, (0, 0, a), c, dens=dens)
def teeth(M, b, name, c, r, items, t, paint, dens=None):
    """輪から外へ出る歯・光条。items: (角度, 幅, 長さ)"""
    c = [float(v) for v in c]
    for k, (a, w, L) in enumerate(items): M.C(b, f'{name}_{k + 1}', (c[0] - w / 2, c[1] + r, c[2] - t / 2), (c[0] + w / 2, c[1] + r + L, c[2] + t / 2), paint, (0, 0, a), c, dens=dens)
def profile(M, b, name, o, rows, t, paint, dens=None, axis='z', r=(0, 0, 0)):
    """刃の形: 高さごとの板 (y0, y1, a0, a1) を積む。a は axis の向き、厚みは反対の軸"""
    o = np.array(o, float)
    for k, (y0, y1, a0, a1) in enumerate(rows):
        a, z = (np.array([-t / 2, y0, a0]), np.array([t / 2, y1, a1])) if axis == 'z' else (np.array([a0, y0, -t / 2]), np.array([a1, y1, t / 2])); M.C(b, f'{name}_{k + 1}', o + a, o + z, paint, r, [float(v) for v in o], dens=dens)
def gear(M, b, name, c, R, t, cs=SG, axis='z', hub=.35, lift=0., dens=None):
    """歯車: 四角い板2枚を 45 度ずらして重ねた 8 枚歯の円板。axis: 円板が向く軸。hub: 真ん中の軸穴の半径の割合"""
    c = [float(v) for v in c]; h = round(R * .74 * 4) / 4
    def f(q):
        a = q.x - c[0] if axis == 'z' else q.z - c[2]; r = max(abs(a), abs(q.y - c[1])); flat = q.face in (('north', 'south') if axis == 'z' else ('east', 'west'))
        if not flat: return ramp(cs, 1.5 + lift + (.8 if q.face == 'up' else -.6 if q.face == 'down' else 0) + (rnd(q.i, q.j, q.n) - .5) * .6)
        return ramp(DS, .3) if hub and r < R * hub else ramp(cs, 3 + lift) if hub and r < R * hub + .5 else ramp(cs, 1.9 + lift + (noise(q, 3, 2) - .5) * 1.2 - (.7 if min(edge(q)) == 0 else 0))
    for k in range(2):
        d = t / 2 - .06 * k; a, z = ((c[0] - h, c[1] - h, c[2] - d), (c[0] + h, c[1] + h, c[2] + d)) if axis == 'z' else ((c[0] - d, c[1] - h, c[2] - h), (c[0] + d, c[1] + h, c[2] + h))
        M.C(b, f'{name}_{"ab"[k]}', a, z, f, ((0, 0, 45 * k) if axis == 'z' else (45 * k, 0, 0)), c, dens=dens)
def flat(M, b, name, a, z, f):
    """塗った所だけが見える薄い板"""
    g = lambda q: f(q) if q.face in ('north', 'south') else None
    M.C(b, name, a, z, g)
def chain(M, b, name, pts, w=1.5, t=.5, paint=None, L=1.75, dens=None):
    """点の列に沿う鎖。輪は1つおきに 90 度回る"""
    paint = paint or tone(DS, (1, 1), 2.4); pts = [np.array(p, float) for p in pts]; seg_ = [np.linalg.norm(q - p) for p, q in zip(pts, pts[1:])]; T = sum(seg_); n = max(1, round(T / (L - t)))
    def at(s):
        for p, q, l in zip(pts, pts[1:], seg_):
            if s <= l + 1e-6: return p + (q - p) * s / l
            s -= l
        return pts[-1]
    for k in range(n):
        p, q = at(T * k / n), at(T * (k + 1) / n); d = q - p; s = np.cross(d, (0, 0, 1) if abs(unitv(d)[2]) < .9 else (0, 1, 0)); s = unitv(s); s = s if k % 2 else unitv(np.cross(d, s)); link(M, b, f'{name}{k + 1}', p - unitv(d) * t / 2, d, s, w, float(np.linalg.norm(d)) + t, t, paint, dens)
def flatchain(M, b, name, p, q, w, t, n, dens=None, cs=DS):
    """体に巻いた鎖: 平たい板に輪の並びを描く"""
    def f(o):
        if o.face in ('up', 'down') or o.w < 2: return ramp(cs, 1.2)
        k = o.j % 4; e = min(o.i, o.w - 1 - o.i); return ramp(cs, 3.4 - .5 * (k == 0)) if (k < 3 and e == 0) or k in (0, 2) else ramp(cs, .2)
    seg(M, b, name, p, q, w, t, f, n, .25, dens)
def lantern(M, b, name, c, s=1., cs=DS):
    """吊り灯籠。c: 上の吊り元"""
    x, y, z = c; m = tone(cs, (1, 1), 2.1); w = 1.5 * s
    M.C(b, name + '_top', (x - w * .5, y - .5, z - w * .5), (x + w * .5, y, z + w * .5), m); M.C(b, name + '_roof', (x - w, y - 1, z - w), (x + w, y - .5, z + w), m)
    M.C(b, name + '_fire', (x - w * .84, y - 1 - 2.5 * s, z - w * .84), (x + w * .84, y - 1, z + w * .84), lambda q: ramp(cs, 1.6) if edge(q)[0] == 0 and q.w > 3 or q.w > 4 and q.i == q.w // 2 else glowc(4.6 - 1.4 * abs(q.j / max(1, q.h - 1) - .55) - .4 * rnd(q.i, q.j))); M.C(b, name + '_base', (x - w, y - 1.5 - 2.5 * s, z - w), (x + w, y - 1 - 2.5 * s, z + w), m)
def amber(q0=4.4, lo=2.2):
    def f(q): e = min(edge(q)); return glowc(q0 - (.9 if e and q.w > 2 else 0) - (q0 - lo) * q.j / max(1, q.h) * .6 + (rnd(q.i, q.j, q.n) - .5) * .9)
    return f
def ambers(M, b, name, p, d, w, L, tw=20, dens=None): cryst(M, b, name, p, d, w, L, None, tw, .5, LV[1:], dens)
def fire_c(c, k=.6, top=4.9, blob=2.6):
    """中心ほど白く、外へ暗くなる火"""
    def f(q): r = math.dist((q.x, q.y, q.z), c); return glowc(max(.5, top - k * r + (noise(q, blob, 4) - .5) * 2.6))
    return f
def puff(cs=SM, warm=.25, thin=.6):
    """霧のかたまり: 半端に抜けた雲"""
    def f(q):
        n = noise(q, 3, 5)
        if min(edge(q)) == 0 and n < .42: return None
        return ramp(LV, 3 + n) if n > 1 - warm * .5 else ramp(cs, 1 + 2.6 * n + (.5 if q.face == 'up' else -.4 if q.face == 'down' else 0))
    f.cut = True; return f
def cloud(M, b, name, c, w, h, r=(0, 0, 0), warm=.2):
    """霧のかたまり1つ (大きさはドットの倍数にそろえる)"""
    g = 1 / M.D; w, h = (max(g, round(v / g) * g) for v in (w, h)); c = [round(float(v), 2) for v in c]; d = np.array([w, h, w]) / 2; M.C(b, name, np.array(c) - d, np.array(c) + d, puff(warm=warm), r, c)
def crescent(M, b='fx_slash', at=(0, 24, 0), K=6., R=30., w=7., span=105, n=9, cs=LV):
    """斬撃の光の弧。ローカルの XY 面、先端が +X、尾は時計回りに後ろへ。at に 1/K の大きさで隠す"""
    M.bone(b, 'root', at); at = np.array(at, float); g = 1 / M.D
    for k in range(n):
        u = (k + .5) / n; W = max(g, round(w / K * (math.sin(math.pi * min(1, .06 + .8 * u)) ** 1.6) / g) * g); a = math.radians(-span * (1 - u)); r = R / K - W / 2; L = max(g, round(2 * math.pi * R / K * span / 360 / n * 1.15 / g) * g); c = [round(float(v), 3) for v in at + [math.cos(a) * r, math.sin(a) * r, 0]]
        M.C(b, f'{b}_{k + 1}', (c[0] - W / 2, c[1] - L / 2, c[2] - g / 2), (c[0] + W / 2, c[1] + L / 2, c[2] + g / 2), lambda q, u=u: lit(ramp(cs, 1.6 + 3.2 * u - .8 * (q.face in ('north', 'south') and q.i == q.w - 1) + (rnd(q.i, q.j, q.n) - .5) * .8)), (0, 0, math.degrees(a)), c)
def burst_(M, b, at, K, items, paint=None):
    """床や武器から飛び散るかけら。at に 1/K の大きさで隠す。items: (x, y, z, 大きさ, 高さ, 光るか) [実際の大きさ]"""
    M.bone(b, 'root', at); at = np.array(at, float); g = 1 / M.D
    for k, (x, y, z, w, h, gl) in enumerate(items):
        c = [round(float(v), 3) for v in at + np.array([x, y, z]) / K]; w, h = (max(g, round(v / K / g) * g) for v in (w, h)); out = np.array([x, 0, z], float); r = aim((x * .06, 1, z * .06), 31 * k) if h > w else [float(37 * k % 70), float(53 * k % 90), 0.]
        M.C(b, f'{b}_{k + 1}', (c[0] - w / 2, c[1], c[2] - w / 2), (c[0] + w / 2, c[1] + h, c[2] + w / 2), (lambda q: glowc(3 + 1.8 * rnd(q.i, q.j, q.n))) if gl else (paint or rock(SG)), r, c)
def finish(M, fn=None):
    os.makedirs(f'{HERE}/{M.name}', exist_ok=True); settle(M).save(f'{HERE}/{M.name}', fn(M) if fn and '--rest' not in sys.argv else ())
