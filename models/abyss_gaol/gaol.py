"""深淵の地下牢 (abyss_gaol) の敵・巨大化の部品・謎解きの置物に共通の色・塗り・部品。
色は依頼書の表のとおり。鎧は「面取りした鍛鉄の板」の塗りで、金の縁はひびで途切れる。牢の道具 (南京錠・鍵・枷・格子・落とし格子) の形をここに集める。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(HERE); sys.path[:0] = [HERE, TOP, TOP + '/forgotten_heavy']
from heavy import *
import heavy as _H
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE]
NV_ = [(14, 13, 23), (23, 22, 36), (36, 35, 58), (53, 52, 83), (72, 71, 108), (98, 97, 142), (138, 138, 182)]      # 藍の鎧と石 (#171624 #353453 #5a5984)
IRN = [(22, 21, 27), (36, 35, 42), (54, 54, 64), (74, 74, 86), (104, 104, 119), (138, 138, 154), (182, 184, 200)]   # 枷と鎖の鉄 (#24232a #4a4a56 #8a8a9a)
LV[:] = [(24, 42, 78), (53, 92, 150), (82, 136, 188), (111, 176, 220), (174, 219, 240), (234, 251, 255)]             # 魂の火 (#355c96 #6fb0dc #eafbff)
VT = [(28, 11, 52), (42, 16, 80), (64, 25, 118), (90, 36, 160), (122, 57, 198), (154, 79, 230), (208, 158, 255)]     # 紫の布と宝石 (#2a1050 #5a24a0 #9a4fe6)
AU = [(56, 32, 12), (90, 52, 16), (128, 78, 22), (168, 105, 28), (208, 154, 62), (248, 216, 115), (255, 242, 184)]   # 金 (#5a3410 #a8691c #f8d873)
HID = [(30, 28, 44), (46, 43, 64), (66, 62, 88), (90, 85, 114), (118, 113, 142), (150, 146, 172)]                    # 囚われた者の藍灰の肌
CO_ = [(22, 19, 32), (34, 30, 48), (50, 44, 70), (68, 60, 94), (92, 82, 122)]                                        # 藍の外套・厚布
LTH = [(26, 20, 28), (42, 32, 42), (62, 48, 58), (86, 68, 78), (114, 94, 102)]                                       # 紫がかった黒革
VOID = (8, 8, 14)
SH = dict(north=1.08, east=1.02, west=1.02, south=1.05, up=1.12, down=1.1)
void = lambda q: VOID
def flat_(q): return q.face in ('up', 'down')
def bev(q, w=1):
    """面取り: 上と左の縁が明るく、下と右の縁が暗い"""
    e, t, b = edge(q); l, r = q.i, q.w - 1 - q.i; m = min(l, r, t, b)
    if m >= w or min(q.w, q.h) < 3: return 0
    return 1.15 if m == t else .55 if m == l else -1.1 if m == b else -.6
def plate(cs=NV_, l=0., rv=True, sheen=1., scr=.5, k=1):
    """鍛えた板: 上から下へのなめらかな陰、斜めの照り、面取りの縁、角の鋲、細い擦り傷"""
    def f(q):
        u, w = (q.j + .5) / q.h, (q.i + .5) / q.w; big = min(q.w, q.h) >= 7; n = (noise(q, 5.5, 3) - .5) * .7
        if q.face == 'up': v = 3.9 + n + bev(q) * .5
        elif q.face == 'down': v = 1.1 + n * .5
        else: v = 3.15 - 1.25 * u + n + bev(q, k)
        if sheen and big and not flat_(q):
            d = (q.i + q.j * .8 + q.n * 7) % 26; v += sheen * (.55 if d < 3 else .3 if 4.5 < d < 6 else 0)
        if scr and big and rnd(q.i + q.j, (q.i - q.j) // 5, q.n, F(q), 61) < .035 * scr: v += 1.
        if rv and big and not q.face == 'down':
            for a in (2, q.w - 3):
                for b in (2, q.h - 3):
                    if (q.i, q.j) == (a, b): return ramp(cs, 5.2)
                    if (q.i, q.j) in ((a + 1, b), (a, b + 1)): return ramp(cs, .8)
        return ramp(cs, v + l + (rnd(q.i, q.j, q.n) - .5) * .25)
    return f
def irn(l=0., rv=False, pit=.05, **k):
    """枷の鉄: 小さな穴と、打ち出しのむら"""
    p = plate(IRN, l, rv, .7, .8, **k)
    def f(q): return ramp(IRN, .8 + l) if rnd(q.i, q.j, q.n, F(q), 71) < pit and min(q.w, q.h) > 4 and min(edge(q)) > 0 else p(q)
    return f
def au(l=0., crack=.12):
    """古い金: 面取りが明るく、黒いひびが走る"""
    def f(q):
        c = cracks(q, 3.4, 5) if min(q.w, q.h) >= 3 else 9
        if crack and c < crack * 1.6: return ramp(AU, .2)
        u = (q.j + .5) / q.h; return ramp(AU, (4.3 if q.face == 'up' else 1.3 if q.face == 'down' else 3.9 - 1.1 * u + bev(q)) + l + (noise(q, 3, 4) - .5) * .9)
    return f
def gild(inner, w=1, sides='tbs', faces=('north', 'south', 'east', 'west'), gap=.16, l=0., line=True):
    """ひび割れて所々が欠けた金の縁取り"""
    def f(q):
        if q.face in faces:
            e, t, b = edge(q); m = min(e if 's' in sides else 99, t if 't' in sides else 99, b if 'b' in sides else 99)
            if m < w:
                a = q.i if m in (t, b) and m != e else q.j + 40; r = rnd((a + q.n) // 3, q.n, F(q), 13)
                if r < gap: return ramp(NV_, 1.) if r > gap * .45 else inner(q)
                return ramp(AU, 3.9 + l + (.9 if m == t else -1. if m == b else .2) + (rnd(a // 2, q.n, 14) - .5) * .9)
            if line and m == w and min(q.w, q.h) > 2 * w + 2: return mix(inner(q)[:3], (4, 4, 10), .45)
        return inner(q)
    return f
def fold(cs=CO_, l=0., k=4.5, hem=None, hw=1, seed=0):
    """厚い布: 山と谷のあるひだ。hem: 裾の縁の色"""
    def f(q):
        if q.face == 'up': return ramp(cs, 2.6 + l)
        if q.face == 'down': return ramp(cs, .4)
        if hem and q.h - 1 - q.j < hw: return ramp(hem, 3.4 + (rnd(q.i // 2, q.n) - .5) * 1.4)
        a = (q.x if q.face in ('north', 'south') else q.z) * 2 + 60; p = a / k + .35 * math.sin(q.y * .35 + seed) + rnd(seed, q.n) * 6; s = math.sin(2 * math.pi * p)
        return ramp(cs, 2. + l + .95 * s - .5 * (q.j / q.h) + (.6 if q.j == 0 else 0) + (rnd(q.i, q.j // 3, q.n) - .5) * .35)
    return f
def rags(paint, y0, amp, seed=0, step=1., hem=None, notch=.0):
    """裾の破れ: 山形の大きな裂け目に細かなほつれ"""
    def f(q):
        if q.face == 'down' or q.w <= 1 and q.face != 'up': return None
        if q.face == 'up': return paint(q)
        a = (q.x if q.face in ('north', 'south') else q.z) + 90; b = a / (step * 3.4) + rnd(seed, 3); t = abs((b % 1) - .5) * 2; lo = y0 + amp * (.62 * t * (.5 + .7 * rnd(int(b), seed, 9)) + .3 * rnd(a // step, seed, 41)); d = q.y - lo
        return None if d < 0 else ramp(hem, 3.2) if hem and d < .5 else paint(q)
    return cut(f)
def hide_(l=0., k=4.2, scar=0.):
    """縫い目と傷のある肌"""
    def f(q):
        u = (q.j + .5) / q.h; v = (3.4 if q.face == 'up' else .9 if q.face == 'down' else 2.9 - 1.1 * u) + l + (noise(q, k, 6) - .5) * 1.1
        if scar and not flat_(q):
            c = q.w * (.3 + .4 * rnd(q.n, F(q), 5)); d = q.i - c - (q.j - q.h / 2) * (.5 if rnd(q.n, 6) > .5 else -.5)
            if abs(d) < .6 and q.h * .15 < q.j < q.h * .85: return ramp(HID, 4.6 if q.j % 3 else .6)
            if abs(d) < 2 and q.j % 3 == 0 and q.h * .2 < q.j < q.h * .8 and rnd(q.n, F(q), 7) < scar: return ramp(HID, .4)
        return ramp(HID, v)
    return f
def quilt(cs=CO_, l=0., s=6):
    """菱形に縫った厚い胴着"""
    def f(q):
        if flat_(q): return ramp(cs, 2.6 if q.face == 'up' else .6)
        a, b = (q.i + q.j) % s, (q.i - q.j) % s
        if a == 0 and b == 0: return ramp(cs, 3.6 + l)
        return ramp(cs, .5 + l) if a == 0 or b == 0 else ramp(cs, 1.9 + l + (.9 if a == 1 or b == s - 1 else 0) - .6 * q.j / q.h + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .4)
    return f
def strap(l=0., cs=LTH, stud=5):
    """革帯: 両側の縫い目と鋲"""
    def f(q):
        a, n, i = (q.j, q.h, q.i) if q.w >= q.h else (q.i, q.w, q.j)
        if n >= 3 and a == n // 2 and i % stud == 2: return ramp(IRN, 5.4)
        return ramp(cs, 2.1 + l + (.8 if a == 0 else -.9 if a == n - 1 else 0) + (rnd(i // 2, a, q.n) - .5) * .7)
    return f
def gemv(l=0., glow=False):
    """紫の宝石: 斜めの切り子"""
    def f(q):
        a, b = (q.i + .5) / q.w, (q.j + .5) / q.h; v = 5.6 - 4.2 * (a + b) / 2 + (1.1 if a + b < .45 else 0) + (.7 if abs(a - b) < .12 else 0); c = ramp(VT, v + l); return lit(c) if glow else c
    return f
def jewel_(fr=AU, w=1, glow=False):
    g = gemv(0, glow)
    def f(q):
        if q.face in ('up', 'down') or min(edge(q)) < w: return au(.3, 0)(q)
        return g(q)
    return f
def mark(paint, rows, cx, cy, cs=HID, v=5., faces=('north',), D=2, axis='x'):
    '''面に描く印 (光らない)'''
    H, W = len(rows), len(rows[0])
    def f(q):
        if q.face in faces:
            i, j = math.floor(((q.x if axis == 'x' else q.z) - cx) * D + W / 2 + 1e-6), math.floor((cy - q.y) * D + H / 2 + 1e-6)
            if 0 <= j < H and 0 <= i < W and rows[j][i] == '#': return ramp(cs, v)
        return paint(q)
    return f
# ---- 光: 鍵穴・火・格子
HOLE = {3: ['###', '###', '.#.', '###'], 5: ['.###.', '#####', '#####', '.###.', '..#..', '..#..', '.###.', '.###.'], 7: ['..###..', '.#####.', '#######', '#######', '#######', '.#####.', '..###..', '..###..', '..###..', '..###..', '.#####.', '.#####.'], 11: ['...#####...', '..#######..', '.#########.', '###########', '###########', '###########', '.#########.', '..#######..', '...#####...', '....###....', '....###....', '....###....', '...#####...', '...#####...', '...#####...', '..#######..', '..#######..']}
def hole(paint, cx, cy, n=5, D=2, v=4.6, faces=('north',), rim=IRN, axis='x', s=1):
    """光る鍵穴。まわりに暗い縁"""
    A = HOLE[n]; H, W = len(A) * s, len(A[0]) * s; on = lambda i, j: 0 <= j < H and 0 <= i < W and A[j // s][i // s] == '#'
    def f(q):
        if q.face in faces:
            a = q.x if axis == 'x' else q.z; i, j = math.floor((a - cx) * D + W / 2 + 1e-6), math.floor((cy - q.y) * D + H / 2 + 1e-6)
            if on(i, j):
                r = math.hypot(i - (W - 1) / 2, j - W * .42) / W; return glowc(v + .6 - (4.6 * max(0, r - .16) if j < W else 1.7 + 1.5 * (j - W) / max(1, H - W)) + (rnd(q.i, q.j, 9) - .5) * .5)
            if any(on(i + a_, j + b_) for a_ in (-1, 0, 1) for b_ in (-1, 0, 1)): return ramp(rim, .1 if not on(i, j - 1) else 1.2)
        return paint(q)
    return f
def ghost(y0, y1, lo=.6, hi=4.9, k=3.2, x0=None, w=1.):
    """魂の火: 下が白く、上へ揺らめいて暗くなる"""
    def f(q):
        u = (q.y - y0) / max(.1, y1 - y0); s = math.sin(q.y * 1.1 + (q.x + q.z) * 1.7) * .5; e = 0 if x0 is None else 1.6 * max(0, abs(q.x - x0) / w - .5)
        return glowc(max(.2, hi - (hi - lo) * u + (noise(q, k, 4) - .5) * 1.6 + s - e))
    return f
def barsp(paint, n=2, step=4, cs=IRN, cross=0, frame_=1):
    """面に抜いた格子 (切り抜き)。n: 棒の太さ step: 間隔 cross: 横棒の間隔"""
    def f(q):
        if flat_(q): return paint(q)
        m = min(edge(q)); c = (q.i - (q.w - n) // 2) % step
        if m < frame_: return paint(q)
        if c < n: return ramp(cs, 4.4 - 1.6 * c / max(1, n - 1) - .8 * q.j / q.h) if n > 1 else ramp(cs, 3.6)
        if cross and q.j % cross < n: return ramp(cs, 2.6 if q.j % cross else 3.8)
        return None
    return cut(f)
# ---- 絵で切り抜く小物
KEYA = ['.###.', '#...#', '#...#', '.###.', '..#..', '..#..', '..#..', '..##.', '..#..', '..###']
KEYB = ['##.##', '#.#.#', '##.##', '.###.', '..#..', '..#..', '..#..', '.##..', '###..']
KEYC = ['.##.', '#..#', '.##.', '.#..', '.#..', '.##.', '.#..', '.##.']
RINGA = ['..###..', '.#...#.', '#.....#', '#.....#', '#.....#', '.#...#.', '..###..']
def circ(n, w, gap=None):
    """n ドットの輪の絵。w: 線の太さ gap: (始め, 終わり) 度を抜く (右回り、0 = 上)"""
    out = []
    for j in range(n):
        L = ''
        for i in range(n):
            x, y = i + .5 - n / 2, n / 2 - j - .5; r = math.hypot(x, y); a = math.degrees(math.atan2(x, y)) % 360; L += '#' if n / 2 - w <= r <= n / 2 + .15 and not (gap and gap[0] < a < gap[1]) else '.'
        out.append(L)
    return out
MAN = circ(9, 2.2, (110, 165)); RINGB = circ(23, 2.2)
TALLY = ['#.#.#.#.#', '#.#.#.###', '#.#.###.#', '#.###.#.#', '###.#.#.#', '#.#.#.#.#']
KEYBIG = ['...###...', '..#...#..', '..#...#..', '.##...##.', '#..###..#', '#..#.#..#', '.##.#.##.', '...###...', '....#....', '...###...', '....#....', '....#....', '....#....', '....#....', '....#....', '....#....', '....####.', '....#..#.', '....####.', '....#....', '....####.']
def pix(rows, cs, l=0., glow=False, pal=None):
    """文字の絵の切り抜き。面の大きさは絵の大きさに合わせる"""
    H, W = len(rows), len(rows[0])
    def f(q):
        if q.face not in ('north', 'south'): return None
        i = min(W - 1, int((q.i + .5) / q.w * W)); i = i if q.face == 'north' else W - 1 - i; j = min(H - 1, int((q.j + .5) / q.h * H)); c = rows[j][i]
        if c == '.': return None
        if pal and c in pal: return pal[c](q)
        up = j == 0 or rows[j - 1][i] == '.'; dn = j == H - 1 or rows[j + 1][i] == '.'; v = 3.4 + l + (1.1 if up else 0) - (1. if dn else 0) - .5 * i / W; return glowc(v) if glow else ramp(cs, v)
    return cut(f)
def trinket(M, b, name, c, rows, cs=IRN, r=(0, 0, 0), l=0., t=None, dens=None, top=True, glow=False, s=1, o=None):
    """絵1枚の小物。c: 上の中心 (top) か、まんなか"""
    D = dens or M.D; W, H = len(rows[0]) * s / D, len(rows) * s / D; t = t or 1 / D; c = np.array(c, float); y1 = c[1] if top else c[1] + H / 2; M.C(b, name, (c[0] - W / 2, y1 - H, c[2] - t / 2), (c[0] + W / 2, y1, c[2] + t / 2), pix(rows, cs, l, glow), r, fl(c if o is None else o), dens=dens)
def keyring(M, b, name, c, keys=(KEYA, KEYB, KEYC), cs=(IRN, AU, IRN), fan=24, ring=RINGA, l=.2):
    """輪と、扇に開いた鍵束"""
    c = np.array(c, float); trinket(M, b, name + '_ring', c, ring, IRN, l=.8); h = len(ring) / M.D; p = c - [0, h - .5, 0]
    for k, (a, m) in enumerate(zip(keys, cs)): g = (k - (len(keys) - 1) / 2); trinket(M, b, f'{name}_{k + 1}', p + [g * .8, 0, .3 * (k % 2 * 2 - 1)], a, m, (0, 14 * g, fan * g), l)
def linkf(cs=IRN, l=0.):
    """輪1つの絵: 角の丸い長い輪"""
    def f(q):
        if q.face in ('up', 'down'): return ramp(cs, 4.2 + l)
        if q.face in ('east', 'west'): return ramp(cs, 2.6 + l)
        e, t, b = edge(q); m = min(e, t, b); c = q.w > 4 and e + min(t, b) == 0; return None if m > 0 or c else ramp(cs, 4.7 + l - 2.2 * (q.i + q.j) / (q.w + q.h))
    return cut(f)
def links(M, b, name, pts, w=2., L=3.5, t=.5, l=.2, dens=None, cs=IRN):
    """鎖: 輪1つを1部品で作り、1つおきに 90 度回す"""
    pts = [np.array(p, float) for p in pts]; ls = [np.linalg.norm(q - p) for p, q in zip(pts, pts[1:])]; T = sum(ls); n = max(1, round(T / (L - 2 * t))); D = dens or M.D
    def at(s):
        for p, q, k in zip(pts, pts[1:], ls):
            if s <= k + 1e-6: return p + (q - p) * s / k
            s -= k
        return pts[-1]
    for k in range(n):
        p, q = at(T * k / n), at(T * (k + 1) / n); d = unitv(q - p); c = (p + q) / 2; s = unitv(np.cross(d, (0, 0, 1) if abs(d[2]) < .9 else (0, 1, 0))); a = math.radians(45 if k % 2 else -45); s2 = np.cross(d, s); nr = s * math.cos(a) + s2 * math.sin(a); o = fl(c); hh = np.array([w / 2, round((T / n / 2 + t) * D) / D, t / 2]); M.C(b, f'{name}{k + 1}', np.array(o) - hh, np.array(o) + hh, linkf(cs, l), euler(basis(d, nr)), o, dens=dens); share(M, ('lk', *np.round(hh, 3), cs[0], l, dens))
def cuff(M, b, name, c, w, h, d=None, p=None, lug=(0, 0, -1), mirror=False, gold_=True):
    """枷: 胴回りの箱、上下のふち、錠前の突起。c: 中心"""
    d = d or w; c = np.array(c, float); p = p or irn(.2, True); f = M.S if mirror else M.C; H = np.array([w, h, d]) / 2; e = np.array([.4, 0, .4]); f(b, name, c - H, c + H, p)
    for n, y in (('t', h / 2 - .5), ('b', -h / 2 - .25)): f(b, f'{name}_{n}', c + [-w / 2 - .4, y, -d / 2 - .4], c + [w / 2 + .4, y + .75, d / 2 + .4], au(.1, 0) if gold_ and n == 't' else irn(1.))
    q = c + np.array(lug, float) * [w / 2, 0, d / 2]; f(b, name + '_lug', q - [.75, h * .3, .75], q + [.75, h * .3, .75], irn(1.))
def stud4(paint, cs=IRN, v=5.4): return rivets(paint, cs)
def boltp(cs=IRN): return lambda q: ramp(cs, 4.6 - 2.4 * (q.i + q.j) / max(1, q.w + q.h - 2) + (.8 if q.face == 'up' else 0))
def wisp(M, b, name, c, w, h, seed=0, dens=None, lo=.4):
    """魂の火の玉: 雫形の炎の板を十字に"""
    c = np.array(c, float); g = 1 / (dens or M.D); w, h = max(2 * g, round(w / 2 / g) * 2 * g), max(3 * g, round(h / g) * g)
    def f(q):
        if q.face not in ('north', 'south'): return None
        u = (q.y - c[1]) / h; s = .22 * math.sin(u * 5 + seed) * u; x = (q.x - c[0]) / (w / 2) - s; r = (math.sin(math.pi * min(1, u * 1.35 + .16)) if u < .26 else (1 - (u - .26) / .74) ** .75 * 1.) if 0 <= u <= 1 else 0
        if abs(x) > r * (1.04 - .3 * rnd(int(q.y * 2), seed, 3)): return None
        return glowc(max(lo, 5.3 - 3.2 * u - 1.6 * abs(x) / max(.15, r)))
    f = cut(f)
    for k in range(2): M.C(b, f'{name}_{"ab"[k]}', c + [-w / 2, .03 * k, -g / 2], c + [w / 2, h + .03 * k, g / 2], f, (0, 45 + 90 * k, 0), fl(c), dens=dens); share(M, (name[:3], w, h, seed, dens))
def twist_(M, b): R, _ = world(M, b); M.bones[b]['rot'] = euler(R.T)
def hang(M, b, parent, p):
    """世界で真下を向く骨。p は世界の点。中に置く部品の座標の原点を返す"""
    q = at_world(M, parent, p); M.bone(b, parent, fl(q)); twist_(M, b); return np.array(fl(q))
def slashfx(M, at, R, w=7., K=6., b='fx_slash', n=9, span=105): crescent(M, b, at, K, R, w, span, n, cs=LV)
def finish(M, fn=None):
    snap(M); os.makedirs(f'{HERE}/{M.name}', exist_ok=True); settle(M); M.save(f'{HERE}/{M.name}', fn(M) if fn and '--rest' not in sys.argv else ()); print('部品', len(M.cubes))
# ---- 動きの光 (普段は大きさ 0、体の中に隠す)
def keycut(M, at, R, w=6., K=6., b='fx_slash', n=9, span=100):
    """斬撃の光: なめらかな弧の外側に、鍵の歯の形の欠けを付ける。先端が +X"""
    M.bone(b, 'root', at); at = np.array(at, float); g = 1 / M.D; q_ = lambda v: max(g, round(v / g) * g)
    for k in range(n):
        u = (k + .5) / n; f = math.sin(math.pi * min(1, .08 + .76 * u)) ** 1.2; a = math.radians(-span * (1 - u)); W = q_(w * f / K); r = (R - .28 * w) / K - W / 2; L = max(2 * g, math.ceil(2 * math.pi * (R - .3 * w) / K * span / 360 / n * 1.04 / g) * g)
        P = [('', r, W, L, 0)] + ([('t', r + W / 2 + q_(.26 * w * f / K) / 2 - .02, q_(.26 * w * f / K), max(g, q_(L * .6)), 1)] if k % 2 and f > .35 else [])
        for m, r_, W_, L_, e in P: c = np.round(at + [math.cos(a) * r_, math.sin(a) * r_, 0], 3); M.C(b, f'{b}_{k + 1}{m}', c - [W_ / 2, L_ / 2, g / 2 + .02 * e], c + [W_ / 2, L_ / 2, g / 2 + .02 * e], lambda q, u=u, e=e: glowc(.8 + 3.6 * u + 1.3 * e + (1.2 * ((q.x - at[0]) ** 2 + (q.y - at[1]) ** 2) ** .5 * K / R - .9 if not e else 0) + (rnd(q.i, q.j, q.n) - .5) * .5), (0, 0, math.degrees(a)), fl(c))
def fxkey(M, b, at, s=1, rows=None, glow=True): M.bone(b, 'root', at); r = rows or KEYBIG; W, H = len(r[0]) / M.D * s, len(r) / M.D * s; at = np.array(at, float); M.C(b, b + '_p', at - [W / 2, H / 2, .25], at + [W / 2, H / 2, .25], pix(r, AU, .6, glow))
def fxflame(M, b, at, n=3, w=1.5, h=3, r=1., parent='root'):
    """小さな魂の火の束"""
    M.bone(b, parent, at)
    for k in range(n): a = 2.4 * k; p = np.array(at, float) + [r * math.cos(a) * (n > 1), .07 * k, r * math.sin(a) * (n > 1)]; wisp(M, b, f'{b}_{k + 1}', p, w, h, 2 * k)
def fxring(M, b, at, r, n=10, w=None, h=1.):
    """床の光の輪: 鎖の輪を並べた形"""
    M.bone(b, 'root', at); at = np.array(at, float); g = 1 / M.D; w = max(3 * g, round((w or 2 * math.pi * r / n * 1.1) / g) * g); h = max(3 * g, round(h / g) * g)
    def f(q):
        if not flat_(q): return None
        m = min(edge2(q)); return None if m >= 1 else glowc(4.8 - rnd(q.i, 3))
    f = cut(f)
    for k in range(n): d = .02 * (k % 2); M.C(b, f'{b}_{k + 1}', at + [-w / 2, -g / 2 + d, -r - h / 2], at + [w / 2, g / 2 + d, -r + h / 2], f, (0, 360 / n * k, 0), fl(at)); share(M, (b, 'rg'))
def edge2(q): return min(q.i, q.w - 1 - q.i), min(q.j, q.h - 1 - q.j)
def finish(M, fn=None):
    snap(M); os.makedirs(f'{HERE}/{M.name}', exist_ok=True); settle(M); M.save(f'{HERE}/{M.name}', fn(M) if fn and '--rest' not in sys.argv else ()); print('部品', len(M.cubes))
# ---- 動きの光 (普段は大きさ 0、体の中に隠す)
def keycut(M, at, R, w=6., K=6., b='fx_slash', n=9, span=100):
    """斬撃の光: なめらかな弧の外側に、鍵の歯の形の欠けを付ける。先端が +X"""
    M.bone(b, 'root', at); at = np.array(at, float); g = 1 / M.D; q_ = lambda v: max(g, round(v / g) * g)
    for k in range(n):
        u = (k + .5) / n; f = math.sin(math.pi * min(1, .08 + .76 * u)) ** 1.2; a = math.radians(-span * (1 - u)); W = q_(w * f / K); r = (R - .28 * w) / K - W / 2; L = max(2 * g, math.ceil(2 * math.pi * (R - .3 * w) / K * span / 360 / n * 1.04 / g) * g)
        P = [('', r, W, L, 0)] + ([('t', r + W / 2 + q_(.26 * w * f / K) / 2 - .02, q_(.26 * w * f / K), max(g, q_(L * .6)), 1)] if k % 2 and f > .35 else [])
        for m, r_, W_, L_, e in P: c = np.round(at + [math.cos(a) * r_, math.sin(a) * r_, 0], 3); M.C(b, f'{b}_{k + 1}{m}', c - [W_ / 2, L_ / 2, g / 2 + .02 * e], c + [W_ / 2, L_ / 2, g / 2 + .02 * e], lambda q, u=u, e=e: glowc(.8 + 3.6 * u + 1.3 * e + (1.2 * ((q.x - at[0]) ** 2 + (q.y - at[1]) ** 2) ** .5 * K / R - .9 if not e else 0) + (rnd(q.i, q.j, q.n) - .5) * .5), (0, 0, math.degrees(a)), fl(c))
def fxkey(M, b, at, s=1, rows=None, glow=True): M.bone(b, 'root', at); r = rows or KEYBIG; W, H = len(r[0]) / M.D * s, len(r) / M.D * s; at = np.array(at, float); M.C(b, b + '_p', at - [W / 2, H / 2, .25], at + [W / 2, H / 2, .25], pix(r, AU, .6, glow))
def fxflame(M, b, at, n=3, w=1.5, h=3, r=1., parent='root'):
    """小さな魂の火の束"""
    M.bone(b, parent, at)
    for k in range(n): a = 2.4 * k; p = np.array(at, float) + [r * math.cos(a) * (n > 1), .07 * k, r * math.sin(a) * (n > 1)]; wisp(M, b, f'{b}_{k + 1}', p, w, h, 2 * k)
def fxring(M, b, at, r, n=10, w=None, h=1.):
    """床の光の輪: 鎖の輪を並べた形"""
    M.bone(b, 'root', at); at = np.array(at, float); w = w or 2 * math.pi * r / n * 1.02; g = 1 / M.D; w = max(3 * g, round(w / g) * g)
    for k in range(n): M.C(b, f'{b}_{k + 1}', at + [-w / 2, -g / 2, -r - h / 2], at + [w / 2, g / 2, -r + h / 2], cut(lambda q: None if q.face in ('north', 'south', 'east', 'west') else (glowc(4.4 - rnd(q.i, 3)) if min(q.i, q.w - 1 - q.i, q.j, q.h - 1 - q.j) < 1 else None)), (0, 360 / n * k, 0), fl(at)); share(M, (b, 'rg'))
