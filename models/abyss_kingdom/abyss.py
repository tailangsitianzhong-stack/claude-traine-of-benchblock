"""深淵の王国の敵 (abyss_kingdom) に共通の色・塗り・部品。仕組みは forgotten と同じで、光を青白い魂の火に差し替える。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(HERE); sys.path[:0] = [HERE, TOP, TOP + '/forgotten_ruins']
import forgotten
from forgotten import *
import ember, crystal
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, TOP]
ember.LV = forgotten.LV = LV = [(18, 48, 92), (24, 92, 152), (34, 150, 212), (64, 206, 246), (142, 238, 255), (232, 255, 255)]     # 魂の火
ember.RU = forgotten.RU = RU = [(16, 26, 44), (22, 42, 64), (32, 62, 88)]                                              # 光のまわりの暗い縁
AR = [(22, 19, 31), (39, 34, 51), (58, 51, 74), (83, 75, 102), (116, 107, 138)]                                       # 藍がかった黒い鎧
SV = [(40, 54, 64), (70, 92, 102), (106, 135, 144), (150, 180, 187), (202, 224, 228)]                                   # 青みの鋼の縁
IS = [(40, 40, 50), (66, 67, 80), (98, 100, 114), (136, 139, 152), (182, 186, 196)]                                    # 灰色の鋼・鎖
GL = [(84, 52, 24), (134, 90, 38), (190, 140, 62), (230, 186, 98), (252, 224, 152)]                                    # 金の縁 (王だけ)
BO = [(92, 86, 82), (140, 132, 122), (190, 182, 168), (224, 218, 204), (246, 243, 234)]                                 # 骨
TL = [(14, 21, 29), (23, 36, 46), (35, 53, 63), (54, 76, 85)]                                                       # 暗い青緑の布
PC = [(32, 22, 42), (52, 38, 64), (74, 56, 88), (100, 80, 114)]                                                     # 紫の布
BS = [(32, 31, 40), (52, 51, 62), (76, 75, 88), (104, 103, 117), (138, 137, 150)]                                      # 王城の石
WK = [(34, 27, 26), (56, 45, 40), (82, 67, 57), (111, 92, 77), (142, 121, 103)]                                        # 石になった木
HO = [(58, 54, 54), (98, 92, 86), (142, 134, 122), (186, 178, 162)]                                                  # 角・とげ
HG = [(34, 50, 54), (58, 80, 82), (90, 114, 114), (128, 152, 148)]                                                   # 緑がかった角・爪
LB = [(48, 32, 26), (76, 51, 39), (106, 74, 54), (138, 101, 74)]                                                   # 革・柄
VOID = ember.VOID = forgotten.VOID = crystal.VOID = (9, 10, 17)
SH = dict(north=1.12, east=1.16, west=1.16, south=1.1, up=1.1, down=1.2)
ar = lambda lift=0., cs=AR, **k: rock(cs, 0, 0, lift=lift, **{'crack': .15, **k})
sv, isl, gold, lb = metal(SV), metal(IS), metal(GL, lift=.2), tone(LB, (2, 1), 1.6)
void = lambda q: VOID
maily = lambda cs=AR: (lambda q: ramp(cs, 2.5 if (q.i + q.j // 2 * 2) % 4 < 1 and q.j % 2 == 0 else .25 + .9 * (rnd(q.i // 2, q.j // 2, q.n) > .55)))        # 鎖かたびら
soft = lambda cs, lift=0., **k: rock(cs, 0, 0, lift=lift, crack=0, **k)

def art(paint, rows, x0, y1, step=.5, pal=None, faces=('north',), flip=1):
    """面に絵を描く。rows の左上が (x0, y1) (正面から見て左 = +X)。pal: 文字 -> 色を返す関数 か 値 (光の強さ)"""
    def f(q):
        if q.face in faces:
            a = q.x if q.face in ('north', 'south') else q.z; i, j = math.floor((x0 - a) * flip / step + 1e-6), math.floor((y1 - q.y) / step + 1e-6)
            if 0 <= j < len(rows) and 0 <= i < len(rows[j]) and rows[j][i] in pal: c = pal[rows[j][i]]; return c(q) if callable(c) else glowc(c + (rnd(i, j, 9) - .5) * .5)
        return paint(q)
    return f
def gemsq(frame=SV, wide=1, v=4.6):
    """四角い枠の光る石"""
    def f(q):
        m = min(edge(q))
        if q.face != 'north' or m < wide: return ramp(frame, 2.6 + (.8 if q.j == 0 or q.face == 'up' else -.8 if q.j == q.h - 1 else 0) + (rnd(q.i, q.j, q.n) - .5) * .5)
        if m == wide and min(q.w, q.h) >= wide * 2 + 4 and q.i + q.j > (q.w + q.h) / 2: return glowc(v - 2)
        return glowc(v - 1.6 * (q.i + q.j - 2 * wide) / max(1, q.w + q.h - 4 * wide - 2) + (rnd(q.i, q.j) - .5) * .4)
    return f
def rim(inner, cs=SV, wide=1, faces=('north', 'south', 'east', 'west'), sides='tbs', lift=0.):
    """縁取りのある板。sides: t=上 b=下 s=左右"""
    def f(q):
        if q.face in faces:
            e, t, b = edge(q); m = min(e if 's' in sides else 99, t if 't' in sides else 99, b if 'b' in sides else 99)
            if m < wide: return ramp(cs, 2.2 + lift + (.8 if t == 0 else -.8 if b == 0 else 0) + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .9)
            if m == wide and wide: return mix(inner(q)[:3], (0, 0, 0), .35)
        return inner(q)
    return f
# ---- 骸骨の顔 (16 x 16 の絵を、頭蓋の大きさに合わせて伸ばす)
SKULL = ['................', '................', '-..............-', '--............--', '-.#####..#####.-', '..#####..#####..', '..#co##..##oc#..', '..#oo##..##oo#..', '..#####..#####..', '-..###.##.###..-', '-.....####.....-', '--....#..#....--', '.--..........--.', '-t.t.t.tt.t.t.t-', '-t.t.t.tt.t.t.t-', '-#t.t.t..t.t.t#-']
def skull(M, b, c, s=1., jaw=True, art_=SKULL, open_=0, cs=BO):
    """c: 頭蓋の下 (上あごの歯の下) の中心。幅 8s, 高さ 8s, 奥行 8s。jaw: 下あごの骨 'jaw' を作る"""
    x, y, z = c; w = 4 * s; g = s / 2; bn = lambda l=0.: (lambda q: ramp(cs, 2.5 + l + (noise(q, 4 * s, 2) - .5) * 1.3 + (rnd(q.i, q.j, q.n, F(q)) - .5) * .35 + (.5 if q.face == 'up' else -.9 if q.face == 'down' else 0) - (.6 if q.face not in ('up', 'down', 'north') and q.j > q.h * .7 else 0)))
    pal = {'#': void, 'o': 5., 'c': 3.8, 't': lambda q: ramp(cs, .5), '-': lambda q: ramp(cs, 1.6 + rnd(q.i, q.j) * .4)}
    M.C(b, 'cranium', (x - w, y, z - w), (x + w, y + 2 * w, z + w), art(bn(), art_, x + w, y + 2 * w, g, pal)); M.S(b, 'cheekbone', (w - 1.5 * s, y + 1.25 * s, z - w - .25 * s), (w + .25 * s, y + 2.5 * s, z - w + 2 * s), bn(.3)); M.C(b, 'browbone', (x - w + .5 * s, y + 6 * s, z - w - .35 * s), (x + w - .5 * s, y + 6.75 * s, z - w + s), bn(.35))
    M.C(b, 'mouth', (x - w + s, y - 1.75 * s, z - w + s), (x + w - s, y + .25 * s, z + w - 2 * s), void)
    if jaw:
        M.bone('jaw', b, (x, y + .5 * s, z + s)); teeth_ = lambda q: ramp(cs, .5) if q.face == 'north' and q.y > y - 1.6 * s - d and math.floor((q.x + 50) / g + 1e-6) % 2 else bn(-.1)(q); d = open_ * s
        M.C('jaw', 'jaw_f', (x - w + s, y - 3 * s - d, z - w + .25 * s), (x + w - s, y - s - d, z - w + 2.25 * s), teeth_); M.S('jaw', 'jaw_s', (w - 1.25 * s, y - 2.75 * s - d, z - w + 1.5 * s), (w - .25 * s, y + s - d * .3, z + s), bn(-.4))

# ---- 炎と火の粉
def flame(M, b, name, p, w, h, seed=0, n=2, sparks=3, cell=None):
    """板を交差させた炎。根元は白く、先は青く欠ける。b は炎専用のボーンにすると揺らせる。cell: 炎の粒の大きさ (ドット)"""
    g = 1 / M.D; x, y, z = (float(v) for v in p); w, h = (max(g * 2, round(v / 2 / g) * 2 * g) for v in (w, h)); half = w / 2 / g; cell = cell or (2 if w >= 5 else 1)
    def paint(k0):
        def f(q):
            if q.face not in ('north', 'south'): return None
            k = math.floor((q.x - x) / g / cell + 1e-3); c = abs(k + .5) * cell / half; r = rnd(k + 40, seed, k0, 3); top = h * (1 - .85 * c ** 1.6) * (.45 + .55 * r); d = q.y - y; m = int(d / g / cell)
            if d > max(g * 2, top) or (d > top * .55 and rnd(k + 40, m, seed, 8) > .8): return None
            return glowc(max(.8, 5.2 - 3.6 * d / h - 1.7 * c + (rnd(k + 40, m, seed) - .5) * 1.5))
        f.cut = True; return f
    for k in range(n): M.C(b, f'{name}_{k + 1}', (x - w / 2, y, z - g / 2), (x + w / 2, y + h, z + g / 2), paint(k), (0, 45 + 180 / n * k, 0), (x, y, z))
    for k in range(sparks):
        a = 6.28 * rnd(seed, k, 1); r = w * (.25 + .3 * rnd(seed, k, 2)); s = g * (2 if w > 5 else 1); c = [round(v / g) * g for v in (x + math.cos(a) * r, y + h * (.7 + .45 * rnd(seed, k, 5)), z + math.sin(a) * r)]
        M.C(b, f'{name}_sp{k + 1}', c, [v + s for v in c], lambda q, k=k: glowc(1.6 + k % 3 * .8))
def firering(M, b, name, c, r, n, w, h, seed=0, tilt=8):
    """床を囲む炎の輪: 外を向いた板を並べる"""
    g = 1 / M.D; cell = 2; w, h = (round(v / 2 / g) * 2 * g for v in (w, h))
    def paint(k0, x, y):
        def f(q):
            if q.face not in ('north', 'south'): return None
            k = math.floor((q.x - x) / g / cell + 1e-3); u = abs(k + .5) * cell * g / (w / 2); top = h * (1 - .6 * u ** 1.5) * (.35 + .65 * rnd(k + 40, seed, k0, 3)); d = q.y - y; m = int(d / g / cell)
            if d > max(g * 2, top): return None
            return glowc(max(.8, 5. - 3.4 * d / h - 1.2 * u + (rnd(k + 40, m, seed + k0) - .5) * 1.6))
        f.cut = True; return f
    for k in range(n):
        a = 360 / n * k; panel(M, b, f'{name}_{k + 1}', c, r, a, -tilt, w, h, None, up=paint(k, *[round(v, 3) for v in panel_at(c, r, a)[:2]]))
def panel_at(c, r, a): t = math.radians(a); return np.array(c, float) + [-math.sin(t) * r, 0, -math.cos(t) * r]
def panel(M, b, name, c, r, a, tilt, w, L, paint, t=None, up=None):
    """まわりに並べる裾の布。c: 中心 (上端の高さ) r: 半径 a: 向き (0 = 正面, -90 = 右) tilt: 外への開き。up: 下から立てる板の塗り"""
    t = t or 1 / M.D; p = [round(float(v), 3) for v in panel_at(c, r, a)]; y0, y1 = (p[1], p[1] + L) if up else (p[1] - L, p[1]); M.C(b, name, (p[0] - w / 2, y0, p[2] - t / 2), (p[0] + w / 2, y1, p[2] + t / 2), up or paint, (tilt, a, 0), p)
def hold(M, name, parent, P, d, n=(0, 0, 1)):
    """世界の点 P に、+Y を d、+Z を n に向けた武器の骨を作る。原点を返す"""
    H = at_world(M, parent, P); H = np.array([round(float(v) * 4) / 4 for v in H]); R, _ = world(M, parent); M.bone(name, parent, [float(v) for v in H], euler(R.T @ basis(d, n))); return H
def upright(M, b): R, _ = world(M, b); M.bones[b]['rot'] = euler(R.T)
def fires(c, hi=5.2, k=.6, blob=2.6): return fire_c(c, k, hi, blob)
def soul(y0, y1, lo=1.2, hi=5., k=3.):
    """下ほど白い魂の火の面"""
    def f(q): u = (q.y - y0) / (y1 - y0); return glowc(max(.4, hi - (hi - lo) * u + (noise(q, k, 4) - .5) * 2.4 + (rnd(q.i, q.j, q.n) - .5) * .5))
    return f
def soulrag(cs, y0, amp, y1, seed=0, step=1, lift=0., hem=None):
    """裾が魂の火に変わって崩れる布: y1 より下で青い四角がまじる"""
    base = ember.cloth(cs, lift)
    def g(q):
        u = 1 - (q.y - y0) / (y1 - y0); r = rnd(q.i // 2, q.j // 3, q.n, 55)
        return base(q) if u < 0 or r > u * 1.05 else glowc(1. + 3.6 * u * rnd(q.i // 2, q.j // 3, q.n, 56) + .8 * u)
    return torn(g, y0, amp, step, seed, hem)
# ---- 鎖 (輪1つ = 切り抜きの板1枚)、灯籠
def linkp(cs, lift=0., bw=1):
    def f(q):
        if q.face in ('up', 'down'): return ramp(cs, 2.4 + lift)
        if q.face in ('east', 'west'): return ramp(cs, 1.8 + lift)
        e, t, b = edge(q); return ramp(cs, 2.6 + lift - (.8 if b == 0 else 0) + (.6 if t == 0 else 0)) if min(e, t, b) < bw else None
    return f
def chain1(M, b, name, pts, cs=IS, w=1.5, L=2.5, t=.5, lift=0.):
    """点の列に沿う鎖。輪は1つおきに 90 度回る。輪1つを1部品で作る"""
    pts = [np.array(p, float) for p in pts]; ls = [np.linalg.norm(q - p) for p, q in zip(pts, pts[1:])]; T = sum(ls); n = max(1, round(T / (L - 2 * t)))
    def at(s):
        for p, q, l in zip(pts, pts[1:], ls):
            if s <= l + 1e-6: return p + (q - p) * s / l
            s -= l
        return pts[-1]
    for k in range(n):
        m, d = (at(T * k / n) + at(T * (k + 1) / n)) / 2, unitv(at(T * (k + 1) / n) - at(T * k / n)); s = unitv(np.cross(d, (0, 0, 1) if abs(d[2]) < .9 else (0, 1, 0))); s = s if k % 2 else unitv(np.cross(d, s)); o = [round(float(v), 3) for v in m]
        M.C(b, f'{name}{k + 1}', (o[0] - w / 2, o[1] - L / 2, o[2] - t / 2), (o[0] + w / 2, o[1] + L / 2, o[2] + t / 2), linkp(cs, lift, max(1, round(t * M.D / 1.01))), euler(basis(d, np.cross(s, d))), o)
def hangchain(M, parent, name, p, L, cs=IS, w=1.5, l=2.5, t=.5):
    """世界で真下へ垂れる鎖。骨 name を作る。p: 親の骨の中の座標"""
    M.bone(name, parent, [float(v) for v in p]); R, _ = world(M, name); M.bones[name]['rot'] = euler(R.T); p = np.array(p, float); chain1(M, name, name + '_', [p, p - [0, L, 0]], cs, w, l, t)
def lamp(M, b, name, c, w=2.5, h=3., cs=IS, r=(0, 0, 0), o=None, post=1):
    """灯籠。c: 天井の上の中心。中の火が枠の間から見える"""
    x, y, z = c; o = o or [float(v) for v in c]; m = metal(cs); a = w / 2; g = 1 / M.D
    cage = lambda q: (ramp(cs, 2.2 - .8 * (q.i == q.w - 1)) if edge(q)[0] < post else None) if q.face not in ('up', 'down') else None
    M.C(b, name + '_cap', (x - a * .6, y - g, z - a * .6), (x + a * .6, y + g, z + a * .6), m, r, o); M.C(b, name + '_roof', (x - a - g, y - 2.5 * g, z - a - g), (x + a + g, y - g, z + a + g), m, r, o)
    M.C(b, name + '_cage', (x - a, y - 2.5 * g - h, z - a), (x + a, y - 2.5 * g, z + a), cage, r, o); i = a - max(.25, g * .6); M.C(b, name + '_fire', (x - i, y - 2.5 * g - h, z - i), (x + i, y - 2.5 * g, z + i), lambda q: glowc(4.9 - 2.4 * abs((q.j + .5) / q.h - .6) - .9 * (min(edge(q)[0], 1) == 0) + (rnd(q.i, q.j, q.n) - .5) * .8), r, o)
    M.C(b, name + '_base', (x - a - g, y - 3.5 * g - h, z - a - g), (x + a + g, y - 2.5 * g - h, z + a + g), m, r, o)
# ---- 魂の火をまとう刃: 光る縁の板 + 厚みのある黒い芯。ローカル +Y が切っ先、幅は X
def soulblade(M, b, name, o, L, W, t=1.25, core=.56, seed=0, tipk=.24, cs=AR, taper=.12):
    """o: 刃の根元の中心。縁の板は切っ先へ向けて三角に細り、縁はぎざぎざに欠ける"""
    g = 1 / M.D; o = np.array(o, float); W = round(W / 2 / g) * 2 * g; L = round(L / g) * g
    def half(u, k, side): w = W / 2 * (1 - taper * u) * (1 if u < 1 - tipk else max(0, (1 - u) / tipk) ** .85); return w - g * 1.6 * rnd(k // 3, side, seed, 5) * (u < .97)
    def fl(q):
        if q.face not in ('north', 'south'): return None
        d, x = q.y - o[1], q.x - o[0]; k = int(d / g); u = d / L; h = half(u, k, x > 0)
        if abs(x) > h: return None
        return glowc(4.9 - 3.4 * (h - abs(x)) / (W / 2) * (1.1 - .5 * u) + (rnd(k // 2, int((x + 50) / g) // 2, seed) - .5) * 1.7)
    fl.cut = True; M.C(b, name + '_edge', o + [-W / 2, 0, -g / 2], o + [W / 2, L, g / 2], fl)
    def cp(q):
        if q.face in ('north', 'south'):
            x = abs(q.x - o[0]); z = .5 * math.sin((q.y - o[1]) / 2.1 + seed) + .5 * (rnd(int(q.y / 1.5), seed) - .5)
            if abs(q.x - o[0] - z) < g * (1.05 if (q.y - o[1]) < L * .55 else .6): return glowc(4.4 - 1.5 * (q.y - o[1]) / L + (rnd(q.i, q.j) - .5))
            if edge(q)[0] == 0 and rnd(q.j // 2, seed, q.i > 1, 6) > .55: return glowc(1.6 + 2 * rnd(q.i, q.j))
        return metal(cs, lift=-.1)(q)
    for k, (kw, a, z) in enumerate([(core, -.02, .5), (core * .78, .5, .72), (core * .45, .72, .87)]):
        w = max(g * 2, round(W * kw / 2 / g) * 2 * g); M.C(b, f'{name}_core{k + 1}', o + [-w / 2, round(L * a / g) * g, -t / 2 + .04 * k], o + [w / 2, round(L * z / g) * g, t / 2 - .04 * k], cp)
def arc(M, b='fx_slash', at=(0, 24, 0), K=6., R=30., w=7., **k): crescent(M, b, at, K, R, w, cs=LV, **k)
def lamps_hang(M, b): R, _ = world(M, b); M.bones[b]['rot'] = euler(R.T @ rot(M.bones[b]['rot']))
def feet(M, x, y, to, turn_=12, pole=(.35, 0, -1)):
    """両脚の逆算。to(s) -> 足首の行き先"""
    for s, n in ((1, 'right'), (-1, 'left')): Fs = limb(M, f'{n}_leg', f'{n}_shin', (x * s, y, 0), to(s), (pole[0] * s, *pole[1:])); M.bones[f'{n}_foot']['rot'] = euler(Fs.T @ rot((0, -turn_ * s, 0)))
def finish(M, fn=None):
    os.makedirs(f'{HERE}/{M.name}', exist_ok=True); settle(M).save(f'{HERE}/{M.name}', fn(M) if fn and '--rest' not in sys.argv else ())
def mm(s, a, z): return (min(a[0] * s, z[0] * s), a[1], a[2]), (max(a[0] * s, z[0] * s), z[1], z[2])
def side2(): return ((1, 'right'), (-1, 'left'))
def bark(lift=0., glow=0., cs=WK, moss=0., seed=0):
    """縦に裂けた樹皮。glow: 光る割れ目の割合"""
    MS = [(38, 50, 36), (56, 72, 48), (76, 94, 60)]
    def f(q):
        a, b = (q.i, q.j) if q.h >= q.w * .36 or q.face in ('up', 'down') else (q.j, q.i); fc = F(q)
        if glow and q.face != 'down':
            c = hot(q, 3 + seed, .05, 1 - glow, 5)
            if c: return c
        if moss and noise(q, 5, 31) < moss: return ramp(MS, .3 + 2 * rnd(q.i, q.j, q.n))
        o = int(rnd(a // 2, q.n, fc, 1) * 9); v = 1.75 + lift + (rnd(a, (b + o) // 7, q.n, fc) - .5) * 1.5 + (rnd(a // 2, q.n, 7) - .5) * .8
        if rnd(a // 2, (b + o) // 9, q.n, fc, 2) < .2 and a % 2 == 0: v = .15
        return ramp(cs, v + (.6 if q.face == 'up' else -.7 if q.face == 'down' else 0))
    return f
def rag_edge(paint, y0, amp, up=False, step=1., seed=0):
    """木や石のぎざぎざの端 (下端。up=True なら y0 から上へのぎざぎざの上端)"""
    def f(q):
        k = math.floor(((q.x if q.face in ('north', 'south') else q.z) + 90) / step + 1e-6); d = amp * rnd(k, seed, 41)
        if (q.y > y0 - d) if up else (q.y < y0 + d): return None
        return paint(q)
    f.cut = True; return f
WAIL = ['.####.', '######', '#oo#o#', '######', '##oo##', '##oo##', '######']                                    # 亡者の小さな顔 (光の地に黒い目と口)
def wail(paint, x, y, face='north', v=4.2): return art(paint, WAIL, x + 1.5, y + 1.75, .5, {'#': v, 'o': void}, (face,))
