"""布・鎖・金属・炎の防具に共通の道具 (霧・枯王・魂火シリーズ)。色の並び (暗い → 明るい) を渡して使う"""
from armorkit import *
NS, Z = ('north', 'south'), (0, 0, -1)
clip = lambda v, a=0., b=1.: max(a, min(b, v))
n2 = lambda q, s=0: rnd(q.i // 2, q.j // 2, q.n, s) - .5
n1 = lambda q: rnd(q.i, q.j, q.n, 9) - .5
ed = lambda q: min(q.i, q.w - 1 - q.i)                                   # 左右の縁からのドット数
up = lambda q: q.h - 1 - q.j                                             # 下の縁からのドット数
def blot(q): return rnd(q.i // 5, q.j // 6, q.n, 6) * .5 + rnd((q.i + 2) // 4, (q.j + 1) // 3, q.n, 7) * .35 + rnd(q.i, q.j, q.n, 8) * .15        # さびのまだら
def glow(cs, v): return lit(ramp(cs, v))
# ---- 塗り
def cloth(cs, k=(0, .5, 0), bow=0., base=3.1, amp=1., warp=.35, cs2=None, m=None):
    """布のひだ。k: ひだが並ぶ向きと細かさ (場所で決まり、隣とつながる), bow: 弓なり, cs2 と m(q): 混ぜる色と割合"""
    def f(q):
        s = q.x * k[0] + q.y * k[1] + q.z * k[2] - bow * q.x * q.x + warp * math.sin(q.x * .55 + q.z * .6 + q.y * .4); t = s % 1; r = rnd(math.floor(s), 3)
        v = base + amp * (.75 - (1.2 + 1.0 * r) * t ** 1.4 + (.35 if .12 < t < .3 else 0)) + side(q) * .35 + (rnd(q.i // 3, q.j // 2, q.n) - .5) * .35; c = ramp(cs, v); return c if cs2 is None else mix(c, ramp(cs2, v), clip(m(q) + (rnd(q.i // 3, q.j // 3, q.n, 4) - .5) * .25))
    return f
def under(p, hi, d=1.0, k=1.7, dark=(14, 14, 24)):
    """手前に重なる布の上の縁 hi のすぐ上を、陰で暗くする"""
    def f(q): c, e = p(q), q.y - hi(q.x); return c if c is None or not 0 <= e < d or q.face != 'north' else mix(dark, c, clip(.25 + e / d * .75) ** (1 / k))
    f.holes = getattr(p, 'holes', False); return f
def drape(W, lo, hi, p):
    """U字に垂れる布の切り抜き。lo, hi: x から下と上の縁の高さ (hi が None なら上は平ら)"""
    def f(q):
        x = q.x if q.face in NS else math.copysign(W, q.x)
        if q.face == 'down' or q.face == 'up' and hi or q.face != 'up' and (q.y < lo(x) + .25 * (q.i % 2) or hi and q.y > hi(x)): return None
        return p(q)
    f.holes = True; return f
def fray(p, d=1.2, only=None, step=2, hem=None):
    """下の縁をほつれさせる。d: 切れこみの深さ, hem: 縁の色の塗り"""
    def f(q):
        if q.face == 'down' or only and q.face not in only: return None
        e = up(q) / 4 - d * rnd(q.i // step, q.n, F_(q), 21) if q.face != 'up' else 9; return None if e < 0 else hem(q) if hem and e < .5 else p(q)
    f.holes = True; return f
def leather(cs, base=2.1, stitch=True):
    def f(q):
        e = border(q); v = base + n2(q) * .8 + n1(q) * .25 + side(q) * .7 + (rnd(q.i // 5, q.j // 3, q.n) - .5) * .5
        if min(q.w, q.h) > 3 and e == 0: v += .55 if q.j == 0 else -1.0
        elif stitch and min(q.w, q.h) > 4 and e == 1 and (q.i + q.j) % 3: v += .45
        return ramp(cs, v)
    return f
def metal(cs, base=2.5, rust=None, amount=.0, edge=True):
    """金属: 明るい上と左の縁。rust と amount: さびの色と量"""
    def f(q):
        e = edge and min(q.w, q.h) > 1 and border(q) == 0; v = base + side(q) * .8 + n2(q) * .7 + n1(q) * .25 + ((.85 if q.i == 0 or q.j == 0 else -.7) if e else 0)
        if rust and blot(q) > 1 - amount * (1.25 if border(q) < 2 else .8): return mix(ramp(cs, v), ramp(rust, 1.1 + n1(q) * 1.4), .75)
        return ramp(cs, v)
    return f
def plate(cs, cs_e=None, rust=None, amount=0., base=2.1, line=.6, streak=.8, riv=False):
    """板: 明るい縁の内側に暗い線、斜めの光の筋"""
    cs_e = cs_e or cs; g = metal(cs, 0, rust, amount, False)
    def f(q):
        e = border(q); v = base + side(q) * .7 + (streak if 4 < (q.i + q.j * .6 + rnd(q.n) * 9) % 13 < 6.5 else 0) - .7 * q.j / q.h + n2(q) * .6 + n1(q) * .2; s = 'rust' if rust and blot(q) > 1 - amount else 0
        a, b = min(q.i, q.w - 1 - q.i), min(q.j, q.h - 1 - q.j)
        if riv and q.face != 'up' and a in (3, 4) and b in (3, 4) and min(q.w, q.h) > 8: return ramp(cs_e, 4.3 if a + b == 6 else 3.0 if a != b else 1.6)
        c = ramp(cs_e, 3.6 + n2(q) * .7) if e == 0 else ramp(cs, line) if e == 1 else ramp(cs, v); return mix(c, ramp(rust, 1.1 + n1(q) * 1.4), .7) if s else c
    return f
SCALE = ('MMLLMMMD', 'MLLMMMMD', 'MLLMMMMD', 'MLMMMMMD', 'kMLMMMDk', 'dkHMMHkd', 'ddkHHkdd')
def scales(cs, x, y, q, base=2.6):
    """うろこ: 下が丸い板を、段ごとに半分ずらして重ねる"""
    r = math.floor(y / 1.75); j = 6 - min(6, int((y / 1.75 - r) * 7)); i = math.floor(x * 4 + 4 * (r % 2)); k, i = i // 8, i % 8; return ramp(cs, dict(k=.75, d=base - 1.1, D=base - .8, M=base, L=base + .7, H=base + 1.3)[SCALE[j][i]] + (rnd(k, r, 5) - .5) * .9 + n1(q) * .25)
def vfold(cs, base=3.2, cs2=None, m=None, k=.62):
    """前垂れのひだ: 下へとがる V 字"""
    def f(q):
        x, y = abs(q.x), q.y; s = (y * .3 - x * k + .12 * math.sin(y * 1.3) + .2) % 1; v = base + .7 - 1.9 * s ** 1.3 + n2(q) * .35; c = ramp(cs, v); return c if cs2 is None else mix(c, ramp(cs2, v), clip(m(q)))
    return f
def mail(cs, base=2.0):
    """鎖かたびら"""
    def f(q): a, b = q.i % 4, (q.j + 2 * (q.i // 4 % 2)) % 4; return ramp(cs, base + side(q) * .5 + (1.2 if b == 0 and a in (1, 2) else .5 if a in (0, 3) and b in (1, 2) else -1.6 if a in (1, 2) and b in (1, 2) else -.3) + n1(q) * .5)
    return f
def runes(cs, u, v, W=1.0, H=1.25, seed=0):
    """光る文字。u, v: 帯の横と縦の位置 (u は中心から)。文字のない所は None"""
    k = math.floor(v / H); a, b = int((u + W / 2) / .25), int((v - k * H) / .25); w = int(W / .25)
    if not 0 <= a < w or b >= int(H / .25) - 1 or rnd(k, seed, 41) < .12: return None
    a = min(a, w - 1 - a) if rnd(k, seed, 42) > .6 else a; return glow(cs, 1.6 + 1.6 * rnd(a, b, k, seed)) if rnd(a, b, k, seed + 7) > .46 else None
def chainp(cs, base=2.7):
    """鎖の切り抜き。長さの向き (縦) に、正面向きの輪と横向きの輪が交互"""
    def f(q):
        if q.face not in NS: return None
        c, r = min(q.i, q.w - 1 - q.i), q.j % 8; on = (c == 1) if r in (0, 4) else (c == 0) if r < 4 else c == 1; return ramp(cs, base + (.9 if q.i < q.w / 2 else -.5) - (1.0 if r in (3, 4, 7) else 0) + n1(q) * .5) if on else None
    f.holes = True; return f
def flamep(cs, c, W, H, seed=0, tongues=3, hot=1., ax=0):
    """炎の切り抜き板。c: 板の下の縁のまん中 (x, y)。舌が何本か立ち、離れた火の粉も描く"""
    T = [((k + .5) / tongues - .5 + (rnd(k, seed, 1) - .5) * .25 / tongues, (.62 + .38 * rnd(k, seed, 2)) * (1 if k == tongues // 2 else .72), .75 / tongues * (.8 + .5 * rnd(k, seed, 3)), rnd(k, seed, 4) * 6) for k in range(tongues)]
    g = np.random.default_rng(seed); SP = [(g.uniform(-.45, .45), g.uniform(.5, .97), g.choice([.25, .125])) for _ in range(int(W * H / 11))]
    def f(q):
        if q.face not in (NS if ax == 0 else ('east', 'west')): return None
        x, y = ((q.x if ax == 0 else q.z) - c[0]) / W, (q.y - c[1]) / H; b = -9
        for a, h, w, p in T: b = max(b, 1 - y / h - (abs(x - a - .09 * math.sin(y * 7 + p) * min(1, y * 2.5)) / w) ** 1.3 * (.75 + .8 * y / h))
        if y < .12: b = max(b, .55 - abs(x) * 1.15)
        b -= max(0, abs(x) - .38) * 5 * (1 - y)
        if b < 0: return next((glow(cs, 2.2 + 8 * (s - .125)) for a, c_, s in SP if abs(x - a) * W < s and abs(y - c_) * H < s), None)
        return glow(cs, 1.1 + 5.2 * hot * b ** .75 * (1 - .35 * y) + n2(q) * .7)
    f.holes = True; return f
def hexa(c, W, H, s, col):
    """上下がとがった六角の切り抜き板。s: とがった所の高さ, col(x, y, 縁までの距離, q)"""
    def f(q):
        if q.face not in NS: return None
        x, y = (q.x - c[0]) * (1 if q.face == 'north' else -1), q.y - c[1]; d = min(W / 2 - abs(x), (H / 2 - abs(y) - s * abs(x) / (W / 2)) * .8); return None if d < 0 else col(x, y, d, q)
    f.holes = True; return f
def rimp(cs, w=.3): return lambda x, y, d, q: ramp(cs, 3.0 + (.9 if d < w else -1.7 if d < w + .25 else 0) + (.4 if y > 0 else -.4) + n2(q) * .5)
def stone(cs, W, H):
    """光る切子の宝石"""
    def f(x, y, d, q):
        a, b = x / (W / 2), y / (H / 2); v = 2.0 + (.8 if b > 0 else -.5) + (.5 if a < 0 else -.4) + n2(q) * .4 + (.9 if abs(a) < .45 and abs(b) < .5 else 0); return glow(cs, min(v, 3.9) if d > .2 else 1.0 + (.8 if y > 0 else 0))
    return f
def gemside(cs): return lambda q: glow(cs, 2.0 + side(q) * .8 + (.9 if q.i < q.w / 2 and q.j < q.h / 2 else 0) + n1(q) * .4)
def feather(cs, L, W, base=2.7, shaft=1.0):
    """羽の切り抜き。まん中の軸、斜めの羽枝、ぎざぎざの縁"""
    def f(q):
        if q.face not in NS: return None
        x, t = (q.i + .5) / q.w * 2 - 1, (up(q) + .5) / q.h; w = min(1, .45 + 2.6 * t) * (1 - max(0, t - .45) ** 1.6 * 2.6); g = (up(q) + abs(x) * q.w * .6) % 4
        if abs(x) > max(w - (.22 if g < 1.2 else 0), .5 / q.w * 2): return None
        return ramp(cs, base + (shaft if 0 < x < 2.1 / q.w else (.35 if x < 0 else -.35) - (.6 if g < 1.2 else 0)) + .5 * t + n1(q) * .4)
    f.holes = True; return f
# ---- 形
def turn(M, b, n, c, s, paint, rz, **k): c, s = V(*c), V(*s) / 2; k.setdefault('dens', 4); M.put(b, n, c - s, c + s, paint, None, (0, 0, rz), c.tolist(), **k)
def gem(M, b, n, c, W, H, s, metal_, glowc, t=.5, back=.8, z=-1):
    """とがった六角の枠と光る宝石。正面 (-Z) 向き。z=1 で後ろ向き"""
    c = V(*c); M.C(b, n, c - V(W / 2, H / 2, t / 2), c + V(W / 2, H / 2, t / 2), hexa(c, W, H, s, rimp(metal_)), dens=4); g = c + V(0, 0, z * .35); w, h = max(1, math.floor((W - 1) * 2) / 2), max(1, math.floor((H - 1.4) * 2) / 2); M.C(b, n + '_g', g - V(w / 2, h / 2, .25), g + V(w / 2, h / 2, .25), hexa(g, w, h, s * .6, stone(glowc, w, h)), dens=4, inflate=0)
    if back: a = c - V(0, 0, z * (.1 + back / 2)); M.C(b, n + '_b', a - V(W * .36, H * .3, back / 2), a + V(W * .36, H * .3, back / 2), metal(metal_, 1.7))
def limb(M, b, n, pts, w0, w1, paint, key='limb', out=None):
    """枝: 点を順につなぎ、先へ細くなる"""
    N = len(pts) - 1
    for i, (p, q) in enumerate(zip(pts, pts[1:])): w = max(.5, round((w0 + (w1 - w0) * i / max(1, N - 1 if N > 1 else 1)) * 4) / 4); M.bar(b, f'{n}_{i}', p, q, w, w, paint, out, key, ext=w * .22, dens=4)
def chain(M, b, n, p, q, cs, out=Z, w=1.0, **k): M.bar(b, n, p, q, w, .5, chainp(cs), out, dens=4, **k)
def twigs(M, b, n, lo, hi, curves, cs, ax=0, rot_=(0, 0, 0), base=3.0):
    """枝の絵を切り抜いた板。curves: (点の並び [(横, 高さ)...], 根元の太さ, 先の太さ), ax: 横の向き (0 = x, 2 = z)"""
    S = [(*p, *q, w0 + (w1 - w0) * i / (len(P) - 1), w0 + (w1 - w0) * (i + 1) / (len(P) - 1)) for P, w0, w1 in curves for i, (p, q) in enumerate(zip(P, P[1:]))]; S = np.array(S, float); d = S[:, 2:4] - S[:, :2]; L = (d ** 2).sum(1)
    def f(q):
        if q.face not in (NS if ax == 0 else ('east', 'west')): return None
        p = np.array([q.x if ax == 0 else q.z, q.y]); t = np.clip(((p - S[:, :2]) * d).sum(1) / L, 0, 1); e = p - S[:, :2] - d * t[:, None]; w = (S[:, 4] + (S[:, 5] - S[:, 4]) * t) / 2; r = np.hypot(*e.T) / np.maximum(w, .19); k = int(r.argmin())
        return None if r[k] > 1 else ramp(cs, base + 1.5 * clip((e[k][1] + .35 * e[k][0]) / max(w[k], .25), -1, 1) * (.6 if w[k] > .25 else .3) + (rnd(q.i // 2, q.j // 2, q.n) - .5) * 1.0 - (.5 if r[k] > .75 and e[k][1] < 0 else 0))
    f.holes = True; M.C(b, n, lo, hi, f, rot_, dens=4)
def spike(u, y0, h, w, lean=0., s=1):
    """冠の枝の角ひとつ: 幹と小さなとげ"""
    T = lambda t: (u + lean * t ** 1.5 + .15 * math.sin(t * 5 + u), y0 + h * t); g = lambda t, a, l: ([T(t), (T(t)[0] + a, T(t)[1] + l * .35), (T(t)[0] + a * 1.25, T(t)[1] + l)], .75, .45); return [([T(k / 5) for k in range(6)], w * 1.35, .55), g(.28, .8 * s, 1.7), g(.5, -.7 * s, 1.4)]
def lantern(M, b, n, c, w, h, cs, gl):
    """小さな提灯: 光る胴に金属の枠と、ふた・底"""
    c = V(*c); P = lambda q: glow(gl, 3.6 - 3.0 * abs((q.j + .5) / q.h - .5) - 1.6 * abs((q.i + .5) / q.w - .5) + n1(q) * .5) if 0 < q.i < q.w - 1 and q.face in ('north', 'south', 'east', 'west') else metal(cs, 2.4)(q)
    M.C(b, n, c - V(w, h, w) / 2, c + V(w, h, w) / 2, P, dens=4); M.C(b, n + '_t', c + V(-w / 2 - .2, h / 2 - .1, -w / 2 - .2), c + V(w / 2 + .2, h / 2 + .4, w / 2 + .2), metal(cs, 2.8), dens=4); M.C(b, n + '_d', c + V(-w / 2 - .2, -h / 2 - .4, -w / 2 - .2), c + V(w / 2 + .2, -h / 2 + .1, w / 2 + .2), metal(cs, 2.2), dens=4); M.C(b, n + '_c', c + V(-w / 4, h / 2 + .3, -w / 4), c + V(w / 4, h / 2 + .9, w / 4), metal(cs, 2.5), dens=4)
def motes(M, b, n, P, cs, s=.5):
    """浮かぶ光の粒"""
    for k, p in enumerate(P): p = V(*p); M.C(b, f'{n}_{k}', p - s / 2, p + s / 2, lambda q: glow(cs, 2.6 + side(q)), inflate=0)
# 頭巾の口: 半分の幅。上は額の飾りの下でせまく、ほおで広く、あごで合わさる
FACE = ([21.8, 22.6, 23.6, 25.0, 26.8, 28.0, 29.0, 29.7], [1.6, 3.0, 4.0, 4.2, 3.8, 3.3, 2.2, .6])
def hood(M, cl, tr):
    """頭巾。cl(k, bow, base, amp): 布の塗りを返す関数, tr: 口の縁の塗り"""
    H = 'head'; C = M.C; s = len(M.cubes); dim = lambda p, *F: lambda q: mix((10, 10, 18), p(q), .28) if q.face in F else p(q); M.put(H, 'side', (4.2, 21.6, -5.2), (5.3, 29.4, 5.2), dim(cl((.0, .3, .13), 0, 3.0, .8), 'west'), None, (0, 0, 4), (4.8, 29.0, 0), dens=4); turn(M, H, 'slope', (3.85, 32.7, .1), (4.0, 1.5, 9.5), cl((.2, .1, .24), 0, 3.4), -46); M.mirror(s)
    D = dim(cl((.2, .2, .22), 0, 3.2), 'down')
    for n, x, y0, y1, z0, z1 in (('a', 5.3, 29.0, 31.4, -5.2, 5.4), ('b', 4.8, 31.2, 32.6, -4.9, 5.1), ('c', 3.6, 32.4, 33.6, -4.6, 4.6), ('d', 2.6, 33.4, 34.5, -3.7, 3.9)): C(H, 'dome_' + n, (-x, y0, z0), (x, y1, z1), D, dens=4)
    C(H, 'back', (-4.6, 22.6, 4.5), (4.6, 29.2, 5.7), dim(cl((.05, .3, 0), .03, 2.8), 'north'), dens=4); F = cl((.25, .25, 0), -.02, 3.1); hw = lambda y: float(np.interp(y, *FACE)) if FACE[0][0] <= y <= FACE[0][-1] else -1; I = lambda x, y: abs(x) < hw(y)
    def face(q):
        if q.face == 'down' or q.face not in NS: return None if q.face == 'down' or q.y < 23 else F(q)
        x, y = q.x, q.y
        if I(x, y) or abs(x) > 5.4 - .9 * max(0, 23.4 - y): return None
        return tr(q) if any(I(x + a, y + b) for a, b in ((.5, 0), (-.5, 0), (0, .5), (0, -.5), (.35, .35), (-.35, .35), (.35, -.35), (-.35, -.35))) else mix((10, 10, 18), F(q), .3) if q.face == 'south' else F(q)
    face.holes = True; C(H, 'face', (-5.4, 21.5, -5.75), (5.4, 30.5, -5.25), face, dens=4)
def scarf(M, cl, dark=(14, 14, 24), tail=1.4):
    """首に巻いた襟巻き (体のボーン) と、前と後ろへ垂れる端 (scarf_tail, scarf_end)"""
    B = 'body'; C = M.C; s = len(M.cubes); G1, G2 = lambda x: 21.9 + .06 * x * x, lambda x: 20.6 + .07 * x * x; N = lambda b: cl((.06, .55, 0), .045, b, 1.15)
    C(B, 'neck_s', (4.3, 20.7, -4.5), (5.7, 24.1, 4.6), cl((.0, .55, .1), 0, 3.0), dens=4); M.mirror(s); C(B, 'neck_b', (-5.5, 21.0, 3.4), (5.5, 24.5, 5.3), cl((.04, .5, .1), .02, 2.8), dens=4)
    C(B, 'neck_f', (-5.2, 20.6, -5.55), (5.2, 24.0, -4.05), drape(5.2, lambda x: 20.9 + .07 * x * x, None, under(N(2.8), G1, 1.2, 1.7, dark)), dens=4); C(B, 'neck_g', (-5.6, 19.8, -6.05), (5.6, 23.8, -4.3), drape(5.6, lambda x: 19.9 + .085 * x * x, G1, under(N(3.5), G2, .8, 1.7, dark)), dens=4); C(B, 'neck_h', (-5.2, 18.6, -5.9), (5.2, 22.4, -4.35), drape(5.2, lambda x: 18.7 + .1 * x * x, G2, N(3.3)), dens=4)
    b = 'scarf_tail'; M.bone(b, B, (4.0, 21.8, -5.4)); F = lambda v, d=1.: fray(cl((.55, .06, 0), 0, v, 1.), d, NS); C(b, 'tail_a', (2.7, 16.4, -6.4), (5.5, 22.2, -5.9), F(3.4), dens=4); C(b, 'tail_b', (1.8, 15.2, -6.0), (3.5, 21.0, -5.5), F(2.9), dens=4)
    b = 'scarf_end'; M.bone(b, B, (0, 22.4, 5.0)); F = lambda v, d: fray(cl((.3, .16, 0), 0, v, 1.), d, NS, 3); C(b, 'end_a', (-5.6, 15.4, 5.2), (2.4, 22.8, 5.7), F(2.2, 1.8), dens=4); C(b, 'end_b', (-3.0, 17.0, 5.7), (4.6, 23.0, 6.2), F(2.7, 1.5), dens=4)
def pads(M, pt, lip, L=('a', 'b', 'c')):
    """段になった肩当て。pt: 板の塗り, lip: 縁の塗り"""
    A = 'right_arm'
    for n, c, z, a, e in (('a', (7.3, 23.6, 0), (4.0, 2.6, 7.0), -18, 0), ('b', (9.4, 21.7, 0), (3.2, 2.6, 6.75), -50, 1), ('c', (9.5, 19.3, 0), (2.8, 1.75, 6.0), -68, 1)):
        if n not in L: continue
        turn(M, A, 'pad_' + n, c, z, pt, a); r = rot((0, 0, a)); e and turn(M, A, f'pad_{n}e', V(*c) + r @ V(z[0] / 2, .1, 0), (.75, z[1] + .5, z[2] + .5), lip, a)
    if 'a' in L: turn(M, A, 'pad_ae', V(7.3, 23.6, 0) + rot((0, 0, -18)) @ V(.2, -1.3, 0), (3.5, .75, 7.5), lip, -18)
def straps(M, lt, sv, bk=((.71, 1),), kp=((.30, 1), (.19, 1), (.72, -1))):
    """胸と背中で交差する革帯。bk: 留め具の (位置, 左右), kp: 金具"""
    B = 'body'; s = len(M.cubes); M.C(B, 'strap_s', (4.4, 14.5, -3.6), (5.2, 15.9, 3.6), lt(2.2), dens=4); M.mirror(s); ST = lt(2.35)
    for n, z in (('f', -1), ('b', 1)): M.bar(B, f'strap_{n}2', (5.0, 15.3, 3.5 * z), (-4.4, 21.7, 3.5 * z), 1.5, .75, ST, (0, 0, z), dens=4); M.bar(B, f'strap_{n}1', (-5.0, 15.3, 3.75 * z), (4.4, 21.7, 3.75 * z), 1.5, .75, ST, (0, 0, z), dens=4)
    at = lambda t, sg: V(sg * (-5.0 + 9.4 * t), 15.3 + 6.4 * t, -4.2 + .2 * (sg < 0)); d = lambda sg: unit((sg * 9.4, 6.4, 0))
    def frame(q): return sv(q) if q.face not in NS or border(q) < 2 or q.w // 2 <= q.i <= q.w // 2 + 1 and q.j < q.h * .6 else None
    frame.holes = True
    for k, (t, sg) in enumerate(bk): M.bar(B, f'buckle_{k}', at(t, sg) - d(sg) * 1.1, at(t, sg) + d(sg) * 1.1, 2.25, .5, frame, Z, dens=4)
    for k, (t, sg) in enumerate(kp): M.bar(B, f'keeper_{k}', at(t, sg) - d(sg) * .25, at(t, sg) + d(sg) * .25, 2.0, .5, sv, Z, dens=4)
def tasset(M, inside, edge, hem, x=1.4, y0=5.6, z=4.4, a=7, d=1.1, nm='tasset', top=11.6, x1=5.5, w=(0, 1), b='right_leg'):
    """腰から脚の外へ広がる草摺 (脚のボーン)。inside(u, y, q): 中の塗り, edge: 前の縁の塗り, hem(q): 下のほつれの塗り (y < y0 + 1.7)"""
    def f(q):
        if q.face in ('west', 'down'): return None
        if q.face == 'up': return edge(q)
        y = q.y
        if y < y0 + .3 + d * rnd(q.i // 2, q.n, F_(q)): return None
        inn = q.face in NS and q.x < x + .5; return hem(q) if y < y0 + 1.7 else edge(q) if inn or q.i == 0 or q.i == q.w - 1 or y < y0 + 2.1 else inside(q.x if q.face in NS else q.z, y, q)
    f.holes = True; M.put(b, nm, (x, y0, -z), (x1, top, z), f, None, (0, 0, a), (2.0, 11.5, 0), dens=4)
def knee(M, cs, y=5.9, w=3.0, X=2.4, line=.7):
    """八角の膝当て"""
    A = 'right_leg'; k = lambda z, w, h, t: ((X - w / 2, y - h / 2, z), (X + w / 2, y + h / 2, z + t)); P = lambda q: ramp(cs, (3.9 if q.i == 0 or q.j == 0 else 2.5 if border(q) == 0 else line) + n2(q) * .5 + side(q) * .3)
    for n, a, h, z in (('a', w, 2.0, -4.1), ('b', w - .5, w - .5, -4.17), ('c', 2.0, w, -4.03)): M.C(A, 'knee_' + n, *k(z, a, h, 1.1), P, dens=4)
    M.C(A, 'knee_d', *k(-4.45, 1.5, 2.0, .7), metal(cs, 3.1), dens=4); M.C(A, 'knee_e', *k(-4.47, 2.0, 1.5, .7), metal(cs, 2.9), dens=4)
def legwrap(cs, base=2.7):
    """すねに巻いた帯"""
    def f(q):
        if q.face in ('up', 'down'): return ramp(cs, 1.2)
        u = (q.x if q.face in NS else q.z) * (1 if q.face in ('north', 'east') else -1); y = q.y - 1.0 + .12 * u; k = math.floor(y / .75); e = y - k * .75 - .37 - (.24 * u if k % 2 else 0); return ramp(cs, .8 if abs(e + .3) < .13 else base + e + n2(q) * .5 + side(q) * .4)
    return f
def bootbase(M, sh, wr, toe, sole, strap, top=None):
    """長靴の筒・交差する帯・靴底・つま先の板。sh, sole, strap: 塗り, wr: 帯の色の並び, toe: つま先の色の並び"""
    A = 'right_leg'; C = M.C; X = 2.45; C(A, 'shaft', (.05, .9, -3.0), (4.7, 4.4, 3.0), sh, dens=4)
    if wr:
        def wrap(q):
            if q.face in ('up', 'down'): return None
            if q.face in NS: u = (q.x - X) * (1 if q.face == 'north' else -1); a, b = 3.3 - .28 * u, 3.3 + .28 * u
            else: a, b = 3.95 - .05 * q.z, 2.65 + .05 * q.z
            for c in (a, b):
                if abs(q.y - c) < .5: return ramp(wr, 2.6 + .9 * (q.y - c) - (.9 if q.y < c - .3 else 0) + n2(q) * .7)
        wrap.holes = True; C(A, 'wrap', (.03, 1.6, -3.2), (4.9, 5.0, 3.2), wrap, dens=4, inflate=.02)
    C(A, 'sole', (.05, 0, -6.6), (5.1, .9, 3.5), sole); C(A, 'sole_t', (.6, .1, -7.1), (4.6, .6, -6.1), sole)
    T = lambda q: ramp(toe, (3.6 if q.face == 'north' and q.j < 2 or q.face == 'up' and q.j > q.h - 3 else 2.5) + (.6 if .35 < (q.i + .5) / q.w < .6 else 0) + side(q) * .4 + n2(q) * .7 - (1.0 if q.face != 'up' and q.j == q.h - 1 else 0))
    C(A, 'toe', (.3, .8, -6.4), (4.8, 2.3, -3.2), T, dens=4); C(A, 'toe_f', (.9, .8, -6.9), (4.2, 1.9, -5.8), T, dens=4); C(A, 'toe_u', (.7, 2.1, -5.9), (4.4, 2.8, -3.0), strap, dens=4); M.put(A, 'instep', (.08, 1.6, -4.7), (5.2, 3.3, -2.4), T, None, (-16, 0, 0), (X, 2.4, -3.5), dens=4); C(A, 'heel', (.35, .6, 1.3), (4.85, 2.1, 3.3), strap, dens=4)
def bootcuff(M, body, trim):
    """折り返した口: 前に切れこみ、縁取り"""
    def cuff(q):
        if q.face in ('up', 'down'): return body(q) if q.face == 'up' and border(q) < 2 else (12, 10, 14)
        y = q.y - 4.1
        if q.face == 'north':
            d = abs(q.x - 2.8) - (.5 + .12 * (2.5 - y))
            if d < 0: return trim(q) if abs(q.y - 5.6) < .2 else None
            if d < .4: return trim(q)
        return trim(q) if y < .5 else body(q)
    cuff.holes = True; M.C('right_leg', 'cuff', (.05, 4.1, -3.75), (5.55, 6.5, 3.75), cuff, dens=4, inflate=0)
def heelwing(M, cs, gl, base=2.9):
    """かかとの翼 (right_wing)"""
    b = 'right_wing'; m = V(5.35, 2.2, 1.7); M.bone(b, 'right_leg', m.tolist())
    for k, a in enumerate((0, 45)): M.put(b, f'medal_{k}', m - V(.4 + .03 * k, .9, .9), m + V(.4 + .03 * k, .9, .9), metal(cs, base), None, (a, 0, 0), m.tolist(), dens=4)
    o = m + V(.3, 0, 0); M.put(b, 'medal_g', o - V(.25, .4, .4), o + V(.25, .4, .4), gemside(gl), None, (0, 0, 0), o.tolist(), dens=4); F = lambda q: ramp(cs, base + .2 + (.8 if q.i == 0 else -.9 if q.i == q.w - 1 else 0) + side(q) * .4 + n2(q) * .5 + .5 * (1 - q.j / q.h))
    for k, (d, L, w) in enumerate((((.12, 1, .42), 4.4, 1.0), ((.1, .85, .72), 3.6, 1.0), ((.08, .6, 1), 2.7, .75))): u = unit(d); M.bar(b, f'plume_{k}', m + V(.05 * k, 0, 0) + u * .5, m + V(.05 * k, 0, 0) + u * L, w, .5, F, (1, 0, 0), dens=4)
RL = 'root.getChild("right_leg").xRot, root.getChild("left_leg").xRot'
UP, BK = f' + .9F * Math.min(0, Math.min({RL}))', lambda k='.8F': f' + {k} * Math.max(0, Math.max({RL}))'
def fire(M, b, n, c, W, H, cs, seed=0, tongues=3, ax=0, hot=1., turn_=0):
    """炎の板。c: 下の縁のまん中"""
    c = V(*c); h = V(W / 2, 0, .25) if ax == 0 else V(.25, 0, W / 2); M.C(b, n, c - h, c + h + V(0, H, 0), flamep(cs, (c[ax], c[1]), W, H, seed, tongues, hot, ax), (0, turn_, 0), c.tolist(), dens=4)
