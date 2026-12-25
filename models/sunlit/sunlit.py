"""「陽光の迷宮」の敵 (忘却の迷宮の敵の強化版) の共通部品。
元の build_*.py はそのまま使い、読みこむ前に色・塗り・紋章だけを陽光のものに差し替える。形・骨・動きは元と同じになり、飾りはその後に足す。"""
import os, sys, runpy, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(HERE); sys.path[:0] = [TOP + '/forgotten_ruins', TOP + '/abyss_kingdom', TOP]
import forgotten, ember, crystal, kessho, bbgen
from forgotten import *
HERE = os.path.dirname(os.path.abspath(__file__))
SUNLV = [(150, 84, 24), (217, 138, 43), (246, 186, 78), (255, 224, 138), (255, 240, 190), (255, 248, 220)]        # 陽光: 暗い / 主 / 明るい
GOLD = [(110, 68, 22), (150, 100, 34), (224, 166, 58), (246, 200, 100), (255, 227, 154)]                          # 黄金の金具
PLAT = [(118, 111, 98), (160, 152, 136), (200, 193, 175), (226, 220, 204), (251, 247, 234)]                       # 白金の縁
STONE = [(72, 68, 72), (106, 101, 104), (143, 137, 140), (178, 172, 173), (216, 210, 208)]                        # 磨かれた都の石
RED = [(88, 24, 28), (124, 34, 36), (160, 48, 44), (194, 76, 62)]                                                # あざやかな布
IVORY = [(150, 134, 108), (196, 182, 154), (228, 218, 194), (250, 244, 228)]                                      # 白い布
LVs = forgotten.LV
def disc(n, r, ray0=.0, hole=True):
    """完全な太陽の絵。'#' = 光る輪と光条、'o' = 輪の中 (黄金色に光る)"""
    out = []; R = n / 2
    for j in range(n):
        L = ''
        for i in range(n):
            x, y = i + .5 - R, R - j - .5; d = math.hypot(x, y); on = '.'
            if d <= r: on = '#' if d > r - 1.15 or not hole else 'o'
            for k in range(8):
                t = math.radians(45 * k); u, v = x * math.sin(t) + y * math.cos(t), abs(x * math.cos(t) - y * math.sin(t)); e = R if k % 2 == 0 else R * .98
                if r + 1.1 < u <= e and v < (.55 if n < 15 else 1.05 if u < r + 1.1 + (e - r - 1.1) * .55 else .55): on = '#'
            L += on
        out.append(L)
    return out
FULL = {7: ['...#...', '.#...#.', '..###..', '#.###.#', '..###..', '.#...#.', '...#...'],
        9: ['....#....', '.#.....#.', '...###...', '..#ooo#..', '#.#ooo#.#', '..#ooo#..', '...###...', '.#.....#.', '....#....'],
        11: ['.....#.....', '.#...#...#.', '..#.....#..', '....###....', '...#ooo#...', '##.#ooo#.##', '...#ooo#...', '....###....', '..#.....#..', '.#...#...#.', '.....#.....'], 13: disc(13, 3.6), 15: disc(15, 4.4), 17: disc(17, 4.7), 21: disc(21, 6)}
def stamp(paint, art, cx, cy, faces=('north',), v=4.6, halo=True, axis=None, D=2):
    """面に完全な太陽の紋章を光らせる"""
    n = len(art); W = len(art[0]); at = lambda i, j: art[j][i] if 0 <= j < n and 0 <= i < W else '.'
    def f(q):
        if q.face in faces:
            a = q.x if (axis or ('x' if q.face in ('north', 'south') else 'z')) == 'x' else q.z; i, j = math.floor((a - cx) * D + W / 2 + 1e-6), math.floor((cy - q.y) * D + n / 2 + 1e-6); k = at(i, j)
            if k == '#': return glowc(v + (rnd(q.i, q.j, 9) - .5) * .4)
            if k == 'o': return glowc(3. + (rnd(q.i, q.j, 9) - .5) * .5)
            if halo and any(at(i + a_, j + b_) != '.' for a_, b_ in ((1, 0), (-1, 0), (0, 1), (0, -1))): return ramp(GOLD, .1)
        return paint(q)
    return f
def rock(cs=SG, moss=0., drip=0., glow=0., lift=0., crack=.5, seams=None, rust=0., k=5.5, trim=0):
    """石の板。苔は上の縁に少しだけ、ひびは中から光がもれる割れ目に"""
    p = _rock(cs, max(0, moss - .24) * .45, drip * .3, glow, lift, 0, seams, 0, k, trim)
    def f(q):
        if crack and q.face not in ('up', 'down') and min(q.w, q.h) >= 6 and noise(q, k * 1.4, 7) > .76 - .3 * crack:
            d = abs(noise(q, k * .9, 6) - .5)
            if d < .03: return glowc(3.4 + (rnd(q.i, q.j, q.n) - .5) * 1.2)
            if d < .07: return mix(p(q)[:3], (214, 150, 70), .35)
        return p(q)
    return f
_rock = forgotten.rock
MODS = [crystal, kessho, ember, forgotten]
def patch(name, v):
    for m in MODS:
        if hasattr(m, name): setattr(m, name, v)
def repal(cs, new):
    """色の並びの中身を入れ替える (他のファイルが持っている同じ並びにも効く)"""
    cs[:] = new
def prepare(theme, pal={}, UVH={}, prefix='sunlit_', also=()):
    """迷宮の共通部品 (clock など) を読み、陽光の色にする。pal: {名前: 新しい色の並び}"""
    sys.path.insert(0, f'{TOP}/{theme[0]}'); T = importlib.import_module(theme[1]); MODS.extend([*(importlib.import_module(m) for m in also), T])
    repal(forgotten.LV, SUNLV); repal(forgotten.SG, STONE); repal(forgotten.RU, [(112, 66, 28), (150, 94, 40), (190, 128, 62)])
    for k in dir(T):
        if k.startswith('SUN') and isinstance(getattr(T, k), list): a = getattr(T, k); n = len(a); a[:] = FULL.get(n) or disc(n, n * .29)
    patch('stamp', stamp); patch('rock', rock)
    for k, v in pal.items(): repal(getattr(T, k), v)
    real = bbgen.Model
    def mk(name, uv, D, sh, uvh=None): return real(prefix + name, uv, D, {k: v ** .8 if v < 1 else v for k, v in sh.items()}, uvh=UVH.get(name) or uvh)
    T.Model = mk; return T
def body(theme, build):
    """元の build_*.py を走らせて、組み上がった Model を受け取る"""
    return runpy.run_path(f'{TOP}/{theme}/{build}.py', run_name='sunlit_base')
def repaint(M, name, f):
    """元の部品の塗りだけを替える。name: 名前か、名前の始まり + '*'"""
    n = 0
    for c in M.cubes:
        if c['name'] == name or name.endswith('*') and c['name'].startswith(name[:-1]): c['paint'] = f(c['paint']) if getattr(f, 'wrap', 0) else f; n += 1
    assert n, name
def wrap(f): f.wrap = 1; return f

# ---- 飾り
def shine(c, R, top=5., k=2.2, ax=(0, 1)):
    """中心ほど白く光る"""
    return lambda q: glowc(top - k * math.hypot((q.x, q.y, q.z)[ax[0]] - c[ax[0]], (q.x, q.y, q.z)[ax[1]] - c[ax[1]]) / R + (rnd(q.i, q.j, q.n) - .5) * .4)
def rayp(gold=0.):
    """光条: 根元は黄金、先は白く光る。gold: 光らない根元の割合"""
    def f(q):
        u = 1 - (q.j + .5) / q.h if q.face not in ('up', 'down') else 1. if q.face == 'up' else 0.; e = edge(q)[0]
        if u < gold: return ramp(GOLD, 2.6 + (.8 if e == 0 else 0) + (rnd(q.i, q.j, q.n) - .5) * .6)
        return glowc(1.7 + 3.3 * u - (.9 if e == 0 and q.w > 2 else 0) + (rnd(q.i, q.j, q.n) - .5) * .4)
    return f
def ray(M, b, name, c, a, r, L, w=1., t=.5, tip=True, gold=0., axis='z', tilt=0., put=None):
    """中心 c から角度 a (真上から右回り) へ、半径 r から長さ L の光条。先は細くなる。put=M.S で左右対称に"""
    c = [float(v) for v in c]; g = 1 / M.D; r_ = dict(z=(tilt, 0, a), x=(a, 0, tilt), y=(90, 0, a))[axis]; put = put or M.C; m = round(L * (.55 if tip else 1) / g) * g; W = max(g, round(w / g) * g)
    h = lambda ww, tt: (ww / 2, tt / 2) if axis != 'x' else (tt / 2, ww / 2); u, v = h(W, t); put(b, name, (c[0] - u, c[1] + r, c[2] - v), (c[0] + u, c[1] + r + m, c[2] + v), rayp(gold), r_, c)
    if tip: w2 = max(g, round(W * .5 / g) * g); u, v = h(w2, max(g, t - .24) if t > g else t - .1 if t > .3 else t); put(b, name + 't', (c[0] - u, c[1] + r + m - .02, c[2] - v), (c[0] + u, c[1] + r + L, c[2] + v), rayp(), r_, c)
def rays(M, b, name, c, r, items, t=.5, **k):
    """光条の束。items: (角度, 長さ, 幅)"""
    for i, (a, L, w) in enumerate(items): ray(M, b, f'{name}_{i + 1}', c, a, r, L, w, t + .06 * (i % 2), **k)
def sunart(R, D=2, r=.55, n=12, core=.62, thick=1., cs=GOLD, open_=False):
    """切り抜きの太陽の絵 (RGBA)。r: 円盤の半径の割合 (円盤の中は白く光り、縁は黄金)。アルファ 1 = 光る"""
    S = int(round(R * 2 * D)); A = np.zeros((S, S, 4), np.uint8); H = S / 2; q = r * H
    for j in range(S):
        for i in range(S):
            x, y = i + .5 - H, H - j - .5; d = math.hypot(x, y); a = math.degrees(math.atan2(x, y)); s = 360 / n; k = round(a / s); da = abs(a - k * s); e = H if k % 2 == 0 else H * .82; nz = (rnd(i, j, S) - .5) * .4
            if d <= q:
                if d > q - thick: A[j, i] = (*ramp(cs, 3.4 + .7 * y / H + nz), 255)
                elif open_: continue
                else: A[j, i] = (*ramp(SUNLV, 5 - 3. * (d / q) ** 1.6 + nz), 1)
            elif q + .7 < d <= e and math.radians(da) * d < max(.55, (1 - (d - q) / (e - q)) * math.radians(s) * q * .52): A[j, i] = (*ramp(SUNLV, 2. + 2.6 * (d - q) / (e - q) + nz), 1)
    return A
def picz(img, c, D, axis='z'):
    H, W = img.shape[:2]; i0 = 0 if axis == 'z' else 2; fs = ('north', 'south') if axis == 'z' else ('east', 'west')
    def f(q):
        if q.face not in fs: return None
        i, j = math.floor(W / 2 - ((q.x, 0, q.z)[i0] - c[i0]) * D), math.floor(H / 2 - (q.y - c[1]) * D)
        if not (0 <= i < W and 0 <= j < H) or img[j, i, 3] == 0: return None
        p = tuple(int(v) for v in img[j, i, :3]); return lit(p) if img[j, i, 3] == 1 else p
    f.cut = True; return f
def sun(M, b, name, c, R, t=.5, axis='z', rot_=(0, 0, 0), put=None, dens=None, **k):
    """切り抜きの太陽の板 1枚。put=M.S で左右対称に"""
    D = dens or M.D; c = [float(v) for v in c]; R = round(R * D) / D; h = np.array([R, R, t / 2] if axis == 'z' else [t / 2, R, R]); (put or M.C)(b, name, np.array(c) - h, np.array(c) + h, picz(sunart(R, D, **k), c, D, axis), rot_, c, dens=dens)
def orb(M, b, name, c, w, put=None, r=(0, 0, 45)):
    """小さな太陽: 斜めの立方体を2つ重ねる"""
    c = [float(v) for v in c]; g = 1 / M.D; s = max(g, round(w * .72 / g) * g); f = lambda q: glowc(5 - .8 * (min(edge(q)) == 0) + (rnd(q.i, q.j, q.n) - .5) * .4)
    for n, (v, a) in enumerate(((w, 0), (s, 45)) if False else ((s, 0), (s, 45))): (put or M.C)(b, f'{name}_{"ab"[n]}', np.array(c) - s / 2 - .02 * n, np.array(c) + s / 2 + .02 * n, f, (0, 0, a) if n else (0, 0, 0), c)
def hotedge(q):
    """曲刀の刃: +X の縁が白く灼け、背は黄金"""
    if q.face == 'east': return glowc(4.8)
    if q.face not in ('north', 'south'): return glowc(3.6)
    r = q.i if q.face == 'north' else q.w - 1 - q.i; u = r / max(1, q.w - 1); n = (rnd(q.i, q.j // 2, q.n) - .5) * .4
    return glowc(5 + n) if r == 0 else glowc(3.5 + n) if u < .45 else ramp(GOLD, 2.6 - 1. * (r == q.w - 1) + n)
def goldp(l=0.): return PAINT['met'](GOLD, l + .1)
def platp(l=0.): return PAINT['met'](PLAT, l + .1)
PAINT = {}
def fl(v): return [round(float(x), 4) for x in v]

# ---- 動き・保存
def animate(M, anims, clip, bone, L, rot_=None, pos=None, scale=None):
    """できあがった動きに、足した骨のキーを加える。rot_/pos/scale: [(時刻, (x, y, z)), ...]"""
    an = next(a for a in anims if a['name'] == clip); a = an['animators'].setdefault(M.uid('bone/' + bone), dict(name=bone, type='bone', keyframes=[]))
    for cn, ks, sg in (('rotation', rot_, (-1, -1, 1)), ('position', pos, (-1, 1, 1)), ('scale', scale, (1, 1, 1))):
        for t, v in ks or (): a['keyframes'].append(dict(channel=cn, data_points=[{q: round(float(x * s), 4) + 0. for q, x, s in zip('xyz', v, sg)}], uuid=M.uid(f'{clip}/{bone}/{cn}/{t}'), time=round(t, 4), color=-1, interpolation='linear'))
def finish(M, out, fn=None, after=None):
    os.makedirs(f'{out}/{M.name}', exist_ok=True); ember.settle(M); an = fn(M) if fn and '--rest' not in sys.argv else []
    if after and an: after(M, an)
    M.save(f'{out}/{M.name}', an)
def glowbox(cs=GOLD, wide=1):
    """金の枠にはめた白く光る石"""
    return lambda q: ramp(cs, 2.8 + (.8 if q.j == 0 or q.face == 'up' else -.8 if q.j == q.h - 1 or q.face == 'down' else 0)) if q.face in ('up', 'down') or min(edge(q)) < wide else glowc(5 - .5 * (q.i + q.j) / max(1, q.w + q.h - 2) * 2)
