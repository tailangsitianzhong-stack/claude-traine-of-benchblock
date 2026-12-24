"""陽鉄の大剣の演出用モデル6つ (伸びた炎の刃・衝撃波・横薙ぎの軌跡・溜めの火の玉・超巨大斬撃・溶岩の亀裂)。使い方: python3 build_sun_fx.py 出力フォルダ [名前...]"""
import sys
from fxkit import *
DK, MN, LT = H('#4a1006'), H('#e0451c'), H('#ffe39a'); RP = [DK, mix(DK, MN, .55), MN, H('#fb8a26'), LT, H('#fff6d8')]
def ramp(v): v = max(0, min(4.999, v)); i = int(v); return mix(RP[i], RP[i + 1], v - i)
nz = lambda q, k=0: rnd(q.i, q.j, q.n, k) - .5
sin = lambda x: math.sin(2 * math.pi * x)
hot = lambda q: ramp(4.35 + nz(q) * .9)
mid = lambda q: ramp(3.0 + (rnd(q.i // 2, q.j // 2, q.n) - .5) * 1.0 + nz(q) * .5)
ember = lambda q: ramp(2.1 + nz(q) * 1.2)
def add(M, bone, name, a, z, paint, alpha=255, like=None, **k): M.C(bone, name, a, z, paint, mirror_of=like, **k); M.cubes[-1]['alpha'] = alpha; return len(M.cubes) - 1

def flame(out):
    """握りの中心が原点、刃は -Z、刃の平は ±X。鍔の先 z=-10 から z=-61 まで"""
    M = Fx('sun_flame', 128); N, Z0, Z1 = 7, 10., 61.; L = (Z1 - Z0) / N; zs = [Z0 + L * i for i in range(N + 1)]; U = lambda z: (z - Z0) / (Z1 - Z0)
    w = lambda z: (4.7 + 1.1 * math.sin(math.pi * min(1, U(z) * 1.5))) * max(0, 1 - max(0, U(z) - .32) / .68) ** .8
    def edge(z, s, k):                                                                            # 先へ流れる炎の舌のふち
        a, b = (z / 7.3 + .5 * (s > 0) + k * .31) % 1, (z / 4.1 + .37 * s + k * .17) % 1; return w(z) * .8 + (2.3 * (1 - a) ** 1.4 + 1.0 * (1 - b)) * min(1, (Z1 - z) / 12) * min(1, .35 + (z - Z0) / 6)
    def sheet(ax, k, r):
        def f(q):
            if q.face not in (('east', 'west') if ax == 'y' else ('up', 'down')): return None
            a, z = (q.y if ax == 'y' else q.x), -q.z; e = edge(z, 1 if a > 0 else -1, k) * r; return None if abs(a) > e else ramp(1.3 + 3.0 * (1 - (abs(a) / e) ** 1.5) - .9 * max(0, U(z) - .5) + (rnd(math.floor(a * 1.5 + 40), math.floor(z * 1.1), k) - .5) * 1.1)
        return f
    al = lambda ax, k, r: lambda q: 0 if sheet(ax, k, r)(q) is None else int(150 + 80 * (1 - min(1, abs(q.y if ax == 'y' else q.x) / (w(-q.z) * r + .1))))
    for i in range(N): M.bone(f'seg_{i}', 'root' if i == 0 else f'seg_{i - 1}', (0, 0, -zs[i]))
    for i in range(3, N):                                                                         # 切っ先から先の、白く熱い芯 (先に描く)
        a = w(zs[i] + L / 2) * .3; add(M, f'seg_{i}', f'core_{i}', (-.45, -a, -zs[i + 1] - (.3 if i < N - 1 else -1.5)), (.45, a, -zs[i]), hot)
    def coat(q):                                                                                  # 剣のある所: 平の上は薄く、刃の縁から噴き出す
        if q.face not in ('east', 'west'): return None
        a, z = abs(q.y), -q.z; e = edge(z, 1 if q.y > 0 else -1, 3) + .5; n = rnd(math.floor(q.y * 1.4 + 40), math.floor(z * .9), 9) - .5
        return None if a > e else ramp(3.9 - 2.6 * max(0, a - 3.4) / max(.5, e - 3.4) + n * .8 if a > 3.2 else 2.5 + n * 2)
    def coat_a(q):
        a, z = abs(q.y), -q.z; e = edge(z, 1 if q.y > 0 else -1, 3) + .5; n = rnd(math.floor(q.y * 1.1 + 40), math.floor(z * .45), 11)
        return 0 if a > e else 200 if a > 3.2 else int(min(210, max(0, 150 * n - 45) * (.4 + .6 * a / 3.2) + 190 * max(0, min(1, (z - 25.5) / 4))))
    side = lambda p: lambda q: None if q.face in ('north', 'south') else p(q)
    for i in range(N):
        if i < 3: add(M, f'seg_{i}', f'body_{i}', (-1.45 + .05 * (i % 2), -8, -zs[i + 1]), (1.45 - .05 * (i % 2), 8, -zs[i]), coat, coat_a); continue
        a = w(zs[i] + L / 2) * .58; x = 1.0 - .08 * (i - 3); add(M, f'seg_{i}', f'body_{i}', (-x, -a, -zs[i + 1]), (x, a, -zs[i]), side(mid), 165)
    for i in range(N): add(M, f'seg_{i}', f'sheet_{i}', (-.08, -8, -zs[i + 1]), (.08, 8, -zs[i]), sheet('y', 1, 1), al('y', 1, 1)); add(M, f'seg_{i}', f'cross_{i}', (-4, -.08, -zs[i + 1]), (4, .08, -zs[i]), sheet('x', 2, .5), al('x', 2, .5))
    T = []
    for j in range(12):                                                                           # 縁から離れて先へ飛ぶ炎のかけら
        i = j % 6; s = 1 if j % 2 else -1; z = zs[i] + 2.5; y = s * (w(z) + .7); M.bone(f'lick_{j}', f'seg_{i}', (0, y, -z)); r = .45 + .2 * (j % 3); add(M, f'lick_{j}', f'c_lick_{j}', (-r, y - r, -z - 2.2), (r, y + r, -z + 1), mid if j % 3 else hot, 235); T.append((f'lick_{j}', (j * .618) % 1, s))
    def fn(t):
        o = {}
        for i in range(N): g = .35 if i < 3 else 1.3 + 1.0 * (i - 3); k = 1 + .05 * sin(2 * t - i * .23); o[f'seg_{i}'] = (rot((g * sin(t - i * .15), .7 * g * sin(t - i * .15 + .3), 0)), None, np.array([1, k, 1.]))
        for n, p, s in T: u = (t * 2 + p) % 1; k = min(1, u * 5) * (1 - u) ** .7; o[n] = (None, np.array([0, s * 1.2 * u, -9 * u]), np.ones(3) * (0 if u < .02 else k))
        return o
    # grow: ignite と同時に流す。鍔から刃を登り (〜0.40)、解放で膨らんで切っ先の先へ伸び (〜0.66)、burn の始まりの形で終わる
    a = tr((0, 0), (.08, 0), (.16, .16), (.28, .46), (.40, 1), (.46, 1.05), (.58, 1), (.801, 1)); b = tr((0, .26), (.40, .3), (.48, .52), (.58, .84), (.66, 1.07), (.73, .97), (.8, 1), (.801, 1))
    wy = tr((0, .8), (.28, .84), (.39, .9), (.44, 1.28), (.56, 1.04), (.8, 1), (.801, 1)); wx = tr((0, .9), (.39, .96), (.44, 1.2), (.56, 1), (.801, 1)); ty = tr((0, .75), (.40, .75), (.62, 1), (.801, 1))
    def grow(t):
        o = fn(t - .8); k = 0 if a(t) <= 0 else 1
        for n, s in (('seg_0', (wx(t) * k, wy(t) * k, a(t))), ('seg_3', (1, ty(t), b(t)))): R, p, q = o[n]; o[n] = (R, p, q * np.array(s))
        return o
    M.finish(out, 'burn', 1.0, fn, loop=True, more=[('grow', .8, grow, .01)]); return M

def shock(out):
    M = Fx('sun_shockwave', 256, 128); R, N = 38., 12; W = R * math.tan(math.pi / N) + .1
    def fire(k, w, h):                                                                            # 上へ伸びる炎の形に切り抜いた板
        def f(q):
            if q.face in ('up', 'down') or q.w < 3: return None
            a = q.c; y = q.y; top = h * (.62 + .38 * math.cos(a / w * math.pi / 2)) - 2.6 * ((a / 3.1 + k * .37) % 1) - 1.5 * ((a / 1.7 + k * .61) % 1) if w < 9.5 else h - 4.2 * abs(((a / 5.1 + k * .37) % 1) * 2 - 1) - 2.2 * ((a / 2.3 + k * .3) % 1)
            side = w * (1 - .75 * (max(0, y) / h) ** 1.6) - .8 * ((y / 4 + k * .3) % 1) if w < 9.5 else 99; return None if y > top or abs(a) > side else ramp(4.5 - 3.7 * (y / h) ** .8 - (1.2 * abs(a) / w if w < 9.5 else 0) + (rnd(math.floor(a * 1.4 + 90), math.floor(y * 1.1), k) - .5))
        return f
    def cut(paint, axis, c0): return lambda q: (setattr(q, 'c', (q.x if axis == 'x' else q.z) - c0), paint(q))[1]
    al = lambda p, h: lambda q: 0 if p(q) is None else int(235 - 110 * max(0, q.y) / h)
    M.bone('ground', 'root', (0, 0, 0)); add(M, 'ground', 'c_ground', (-13, .1, -13), (13, .3, 13), lambda q: None if math.hypot(q.x, q.z) > 12.5 - 2 * rnd(math.floor(math.degrees(math.atan2(q.z, q.x)) / 9), 3) else ramp(4.6 - .28 * math.hypot(q.x, q.z) + nz(q)), 210)
    first = {}
    for i in range(8):                                                                            # 地面を走る割れ目
        k = i % 2; M.bone(f'crack_{i}', 'root', (0, 0, 0), (0, 45 * i + 14, 0)); l = 33 if k else 27
        def crack(q, l=l, k=k): c = 1.1 * math.sin(q.z * .55 + k * 2) * min(1, -q.z / 12); d = abs(q.x - c); r = 1.7 * (1 + q.z / (l + 5)) + .2; return None if d > r else ramp(4.7 - 2.6 * d / r - .05 * -q.z + nz(q) * .8)
        first.setdefault(k, None); first[k] = first[k] if first[k] is not None else None; j = add(M, f'crack_{i}', f'c_crack_{i}', (-2.6, .32 + .02 * i, -l), (2.6, .5 + .02 * i, -4), crack, 240, like=first[k]); first[k] = j if first[k] is None else first[k]
    M.bone('pillar', 'root', (0, 0, 0)); add(M, 'pillar', 'pillar_core', (-2.2, 0, -2.2), (2.2, 31, 2.2), lambda q: ramp(4.9 - 1.4 * max(0, q.y) / 31 + nz(q) * .6)); add(M, 'pillar', 'pillar_body', (-4, 0, -4), (4, 25, 4), lambda q: ramp(3.6 - 1.4 * max(0, q.y) / 25 + (rnd(q.i // 2, q.j // 3, q.n) - .5)), lambda q: int(150 - 80 * max(0, q.y) / 25), rot=(0, 45, 0))
    p = cut(fire(3, 9., 44.), 'x', 0); add(M, 'pillar', 'pillar_x', (-9, 0, -.1), (9, 44, .1), p, al(p, 44)); p = cut(fire(4, 9., 44.), 'z', 0); add(M, 'pillar', 'pillar_z', (-.1, 0, -9), (.1, 44, 9), p, al(p, 44))
    S = [(math.cos(a) * 19, math.sin(a) * 19) for a in (math.radians(72 * i + 20) for i in range(5))]
    lk = [None, None]
    for i, (x, z) in enumerate(S):                                                                # まわりの小さな火柱
        M.bone(f'jet_{i}', 'root', (x, 0, z), (0, 30 * i, 0))
        for c, ax in enumerate('xz'): p = cut(fire(5 + c, 4.5, 24.), ax, x if c == 0 else z); r = (4.5, .1) if c == 0 else (.1, 4.5); j = add(M, f'jet_{i}', f'jet_{i}{ax}', (x - r[0], 0, z - r[1]), (x + r[0], 24, z + r[1]), p, al(p, 24), like=lk[c]); lk[c] = j if lk[c] is None else lk[c]
    wl = {}
    for i in range(N):                                                                            # 広がる炎の壁
        M.bone(f'wall_{i}', 'root', (0, 0, 0), (0, 30 * i, 0)); k = i % 3; p = cut(fire(8 + k, 10.2, 12.), 'x', 0); j = add(M, f'wall_{i}', f'c_wall_{i}', (-W, 0, -R - .1), (W, 12, -R + .1), p, al(p, 12), like=wl.get(k)); wl.setdefault(k, j)
    for i in range(3): M.bone(f'spark_{i}', 'root', (0, 3, 0)); add(M, f'spark_{i}', f'c_spark_{i}', (-.8, 2.2, -.8), (.8, 3.8, .8), hot, rot=(30, 45, 0))
    r_ = tr((0, .12), (.06, .45), (.16, .74), (.3, .92), (.501, 1)); hw = tr((0, .2), (.06, 1.25), (.2, .9), (.5, 0), (.501, 0)); pw = tr((0, .5), (.05, 1.15), (.22, .9), (.42, 0), (.501, 0)); ph = tr((0, .05), (.09, 1), (.25, 1.08), (.42, .8), (.501, .8)); gr = tr((0, .2), (.05, 1), (.3, 1.05), (.48, 0), (.501, 0))
    def fn(t):
        o = dict(ground=(None, None, np.array([gr(t), 1, gr(t)])), pillar=(rot((0, 70 * t, 0)), None, np.array([pw(t), ph(t), pw(t)])))
        for i in range(8): o[f'crack_{i}'] = (None, None, np.array([tr((0, 1.2), (.15, 1), (.4 + .012 * (i % 3), 0), (.501, 0))(t), 1, tr((0, .1), (.07, 1), (.501, 1))(t)]))
        for i in range(5): d = .05 + .018 * i; s = tr((0, 0), (d, 0), (d + .05, 1.1), (d + .16, .8), (min(.5, d + .3), 0), (.501, 0))(t); o[f'jet_{i}'] = (None, None, np.array([s, tr((0, 0), (d, 0), (d + .08, 1), (.501, 1.1))(t), s]))
        for i in range(N): o[f'wall_{i}'] = (None, None, np.array([r_(t), hw(t) * (1 + .12 * sin(i * .37 + t * 3)), r_(t)]))
        for i in range(3): a = 2.1 * i + .6; u = t / .5; o[f'spark_{i}'] = (None, np.array([math.cos(a) * 24 * u, 46 * u - 40 * u * u, math.sin(a) * 24 * u]), np.ones(3) * tr((0, 1), (.3, .8), (.48, 0), (.501, 0))(t))
        return o
    M.finish(out, 'burst', .5, fn, tol=.008); return M

def arc(out):
    """原点 = 振る人の体の軸。半径 48、-Z を中心に左右 70 度"""
    M = Fx('sun_arc', 128); R, N, half = 48., 13, 70; st = 2 * half / N; an = [-half + st * (i + .5) for i in range(N)]; tp = [max(.12, math.cos(math.radians(a / half * 86)) ** .7) for a in an]; A = []
    def band(name, i, r1, r0, h, paint, alpha):
        a = math.radians(an[i]); o = (math.sin(a) * r1, 0, -math.cos(a) * r1); M.bone(name, 'root', o, (0, -an[i], 0)); w = r1 * math.tan(math.radians(st / 2)) + .05; add(M, name, 'c_' + name, (o[0] - w, -h / 2, o[2]), (o[0] + w, h / 2, o[2] + r1 - r0), paint, alpha); A.append((name, i))
    F = lambda q: (q.z - M.cubes[q.n]['a'][2]) / (M.cubes[q.n]['z'][2] - M.cubes[q.n]['a'][2])      # 0 外側 -> 1 内側
    tail = lambda q: ramp(2.7 - 1.9 * F(q) + (rnd(q.i // 2, q.n, 4) - .5) * 1.3 + nz(q) * .4)
    fade = lambda q: int(max(0, 170 * (1 - F(q) / (.55 + .45 * rnd(q.i // 2, q.n, 7)))))          # 内側は炎の舌の形に透ける
    for i, k in enumerate(tp): band(f'edge_{i}', i, R, R - 2.3 * k, 1.1 + .06 * (i % 2), hot, 255)
    for i, k in enumerate(tp): band(f'mid_{i}', i, R - 2.2 * k, R - 6.6 * k, .8 + .06 * (i % 2), mid, 215)
    for i, k in enumerate(tp): band(f'tail_{i}', i, R - 6.4 * k, R - 18 * k, .5 + .06 * (i % 2), tail, fade)
    def fn(t):
        o = {}
        for n, i in A:
            u = i / (N - 1); on = tr((0, 0 if i > 2 else 1), (max(.001, .055 * u - .002), 0 if i > 2 else 1), (.055 * u + .006, 1), (.251, 1))(t); e = {'e': .25, 'm': .23, 't': .2}[n[0]] - .07 * (1 - u); s = on * tr((0, 1.1), (.09, 1), (e, 0), (.251, 0))(t); a = math.radians(an[i]); g = tr((0, 0), (.07, 0), (.251, 1.5))(t); o[n] = (None, np.array([math.sin(a) * g, 0, -math.cos(a) * g]), np.array([on, s, s]))
        return o
    M.finish(out, 'flash', .25, fn); return M
hz = lambda a, r=1., y=0.: np.array([math.sin(math.radians(a)) * r, y, -math.cos(math.radians(a)) * r])      # 方位: 0=前, +=左 (+X)
ball = lambda c, k: lambda q: ramp(c + k * (.5 - math.hypot(q.i - q.w / 2 + .5, q.j - q.h / 2 + .5) / max(q.w, q.h)) + (rnd(q.i // 2, q.j // 2, q.n) - .5) * 1.1)
def gather(out):
    """溜め。剣の先に育つ小さな太陽。原点 = 火の玉の中心。grow 生まれて育つ → gather 繰り返し (炎を吸い込む) → full 繰り返し (溜まりきって脈打つ)"""
    M = Fx('sun_gather', 256, 128); R = []; K = []
    M.bone('sun', 'root', (0, 0, 0))
    for k, r in enumerate(((0, 0, 0), (45, 45, 0), (0, 45, 45))): add(M, 'sun', f'sun_{k}', (-4.6 + .1 * k,) * 3, (4.6 - .1 * k,) * 3, ball(4.6, 1.4), rot=r)
    M.bone('halo', 'root', (0, 0, 0)); add(M, 'halo', 'halo_0', (-6.8,) * 3, (6.8,) * 3, mid, 85, rot=(0, 45, 20)); add(M, 'halo', 'halo_1', (-6.6,) * 3, (6.6,) * 3, mid, 85, rot=(45, 0, 45))
    M.bone('rays', 'root', (0, 0, 0))
    for k in range(12):                                                                           # 絵の鍔と同じ、長短の光の棘
        a = math.radians(30 * k); d = np.array([math.cos(a), math.sin(a), 0]); l = 17 if k % 2 == 0 else 12.5; M.seg(f'ray_{k}', d * 6, d * l, 1.9 if k % 2 == 0 else 1.3, hot if k % 2 == 0 else mid, parent='rays', ext=0); R.append((f'ray_{k}', k, d))
    M.bone('rays2', 'root', (0, 0, 0), (0, 90, 0))
    for k in range(6): a = math.radians(60 * k + 15); d = np.array([0, math.sin(a), math.cos(a)]); M.seg(f'arm_{k}', d * 6, d * 14, 1.5, mid, parent='rays2', ext=0); R.append((f'arm_{k}', k, d))
    g = 2.39996
    for k in range(14):                                                                           # 吸い込まれる炎のしずく
        y = 1 - 2 * (k + .5) / 14; q = math.sqrt(1 - y * y); d = np.array([math.cos(g * k) * q, y, math.sin(g * k) * q]); M.seg(f'drop_{k}', d * 12, d * (17 + 2 * (k % 3)), (1.4, 1.0, 1.7)[k % 3], hot if k % 3 == 0 else mid, 235, ext=0); K.append((f'drop_{k}', k, d))
    def go(t, full):
        u = t / .5; b = 1.32 if full else 1.; o = dict(sun=(rot((0, 90 * u, 0)), None, np.ones(3) * b * (1 + (.09 if full else .05) * sin(u * 2))), halo=(rot((0, -90 * u, 0)), None, np.ones(3) * b * (1 + .13 * sin(u * 2 + .3))), rays=(rot((0, 0, (60 if full else 30) * 1. * u)), None, None), rays2=(rot((0, 90, 0)) @ rot((0, 0, 0)), None, None))
        for n, k, d in R: f = 1 + .25 * sin(u * 2 + k * .5); o[n] = (None, d * (2.2 if full else 0), np.array([1.15, 1.15, f * (1.35 if full else .9)]))
        for n, k, d in K:
            v = (u + k * .381966) % 1; s = max(.02, min(1, v * 5) * min(1, (1 - v) * 4)); o[n] = (None, d * (26 * (1 - v) ** 1.4 - 7), np.array([s, s, s * (1.6 - .6 * v)]))
        return o
    def grow(t):
        o = go(t - .5, False); s = tr((0, .02), (.12, .25), (.5, 1), (.501, 1))(t)
        for n in ('sun', 'halo', *(r[0] for r in R)): r, p, q = o[n]; o[n] = (r, None if p is None else p * s, (np.ones(3) if q is None else q) * s)
        for n, k, d in R: r, p, q = o[n]; o[n] = (r, -d * 11 * (1 - s), q)
        return o
    M.finish(out, 'gather', .5, lambda t: go(t, False), loop=True, tol=.03, more=[('full', .5, lambda t: go(t, True), .03, True), ('grow', .5, grow, .03)]); return M

def giant(out):
    """超巨大斬撃。端から端まで約 10 マス。膨らんだ側が -Z。原点 = 三日月の先の少し内側。fly 繰り返し → fade"""
    M = Fx('sun_giant', 512, 512); R, half, N, CZ = 84., 76, 13, 60.; st = 2 * half / N; an = [-half + st * (i + .5) for i in range(N)]; wd = [max(.07, math.cos(math.radians(a / half * 87)) ** 1.05) for a in an]; A = []
    def band(name, i, r1, r0, h, paint, alpha):
        a = math.radians(an[i]); o = (math.sin(a) * r1, 0, CZ - math.cos(a) * r1); M.bone(name, 'root', o, (0, -an[i], 0)); w = r1 * math.tan(math.radians(st / 2)) + .08; add(M, name, 'c_' + name, (o[0] - w, -h / 2, o[2]), (o[0] + w, h / 2, o[2] + r1 - r0), paint, alpha, dens=1); A.append((name, i))
    F = lambda q: (q.z - M.cubes[q.n]['a'][2]) / (M.cubes[q.n]['z'][2] - M.cubes[q.n]['a'][2])
    gx = lambda q: rnd(q.i // 2, q.n, 4)
    body = lambda q: ramp(4.1 - 1.3 * F(q) + (gx(q) - .5) * .9 + nz(q) * .5)
    tail = lambda q: ramp(3.1 - 2.2 * F(q) + (gx(q) - .5) * 1.3 + nz(q) * .4)
    flame = lambda q: int(max(0, 215 * min(1, (1 - F(q) / (.45 + .55 * rnd(q.i // 2, q.n, 7))) * 1.8)))    # 内側は炎の舌の形
    for i, k in enumerate(wd): band(f'edge_{i}', i, R, R - 1.2 - 4.4 * k, 3.0 + .1 * (i % 2), hot, 255)
    for i, k in enumerate(wd): band(f'mid_{i}', i, R - 1 - 4.2 * k, R - 2 - 17 * k, 4.4 + .1 * (i % 2), body, 235)
    for i, k in enumerate(wd):
        if 0 < i < N - 1: band(f'tail_{i}', i, R - 1.8 - 16.4 * k, R - 3 - 46 * k, 1.8 + .1 * (i % 2), tail, flame)
    S = []
    for j in range(3): i = (3, 6, 9)[j]; p = hz(an[i], R - 24 * wd[i]) + [0, 0, CZ]; M.bone(f'ember_{j}', 'root', p, (30, 45, 20)); add(M, f'ember_{j}', f'c_ember_{j}', p - 2, p + 2, hot); S.append((f'ember_{j}', j / 3, j))
    def fly(t):
        o = {}; u = t / .4
        for n, i in A: c = abs(i - (N - 1) / 2) / ((N - 1) / 2); w = sin(u - c * .8); o[n] = (None, np.zeros(3), dict(e=np.array([1, 1 + .25 * w, 1 + .14 * w]), m=np.array([1, 1 + .18 * w, 1 + .08 * w]), t=np.array([1, 1, 1 + .16 * sin(u - c * .8 + (i % 3) * .33)]))[n[0]])
        for n, p, j in S: v = (u + p) % 1; o[n] = (rot((200 * v, 0, 120 * v)), np.array([0, (7 if j % 2 else -7) * v, 34 * v]), np.ones(3) * max(.02, min(1, v * 6) * (1 - v) ** .6))
        return o
    def fade(t):
        o = fly(t); u = t / .35
        for n, i in A: c = abs(i - (N - 1) / 2) / ((N - 1) / 2); s = max(0, 1 - max(0, u - .32 * (1 - c)) / (.42 + .26 * (1 - c))) if u < .999 else 0; r, p, q = o[n]; x = 1 if s > .01 else .001; o[n] = (r, hz(an[i], {'e': 6, 'm': 2, 't': -8}[n[0]] * u), q * [x, max(.001, s), max(.001, s)])
        for n, p, j in S: r, p2, q = o[n]; o[n] = (r, p2 * (1 + u), q * max(.02, 1 - u))
        return o
    M.finish(out, 'fly', .4, fly, loop=True, tol=.015, more=[('fade', .35, fade, .015)]); return M

RK = [H('#1a1210'), H('#33241e'), H('#54392c'), H('#7a5138')]
def rock(q): v = max(0, min(2.999, 1.5 + (rnd(q.i // 2, q.j // 2, q.n) - .5) * 1.9 + (.8 if q.face == 'up' else 0))); i = int(v); return ramp(3.6 + nz(q) * 1.4) if rnd(q.i, q.j // 2, q.n, 5) > .93 or (q.face not in ('up', 'down') and q.j >= q.h - 2) else mix(RK[i], RK[i + 1], v - i)      # 下の縁が溶岩に照らされた岩
def fissure(out):
    """溶岩の亀裂の3マスぶん (48)。原点 = 手前の端の床、-Z の先 48 が次の原点。erupt 走って噴き出す → burn 繰り返し → close"""
    M = Fx('sun_fissure', 256, 256); L = 48.; W = lambda z: (4.3 + 1.5 * math.sin(z * .52) + 1.1 * math.sin(z * 1.13 + 1)) * min(1, .62 + min(z, L - z) / 14); mx = lambda z: 2.6 * math.sin(z * math.pi / 12) * min(1, min(z, L - z) / 8)   # 割れ目の幅と、うねる中心 (両端は中心を通る)
    def lava(q):
        if q.face not in ('up', 'down'): return None
        z = -q.z; d = abs(q.x - mx(z)) / (W(z) + 1.4 * (rnd(math.floor(z * .7), q.x > mx(z), 5) - .4)); return None if d > 1 else ramp(4.75 - 1.5 * d ** 2 + (rnd(math.floor(q.x * .6 + 40), math.floor(z * .5), 3) - .5) * 1.5 - (1.6 if rnd(math.floor(q.x * .8 + 40), math.floor(z * .8), 8) > .86 else 0))
    def scorch(q):                                                                                # まわりの焦げた地面
        if q.face not in ('up', 'down'): return None
        z = -q.z; d = abs(q.x - mx(z)) / (W(z) + 4.2 + 2.5 * (rnd(math.floor(z * .5), q.x > 0, 6) - .5)); return None if d > 1 or rnd(math.floor(q.x + 40), math.floor(z), 9) > 1.5 - d * .8 else mix(RK[0], (70, 22, 10), rnd(q.i, q.j, 4))
    LV, RC, JT, BL = [], [], [], []
    for i in range(3): M.bone(f'lava_{i}', 'root', (0, 0, -16 * i)); add(M, f'lava_{i}', f'c_scorch_{i}', (-13, .02, -16 * i - 16), (13, .22, -16 * i), scorch, 225); add(M, f'lava_{i}', f'c_lava_{i}', (-9, .3, -16 * i - 16), (9, .55, -16 * i), lava); LV.append(f'lava_{i}')
    for j in range(12):                                                                           # 両側へめくれ上がる岩
        s = 1 if j % 2 else -1; z = 3 + 3.9 * j; x = mx(z) + s * (W(z) + 2.0); w, h, d = (4.2, 3.2, 5.0)[j % 3], (6.5, 9.0, 5.0, 7.5)[j % 4], (5.5, 4.4, 6.6, 5.0)[(j // 2) % 4]; o = (x, 0, -z); n = f'rock_{j}'; M.bone(n, 'root', o, (0, (17 * j) % 40 - 20, -s * (24 + 9 * (j % 3)))); add(M, n, 'c_' + n, (x - w / 2, -2.5, -z - d / 2), (x + w / 2, h - 2.5, -z + d / 2), rock); RC.append((n, z, j, s))
    def jet(h, w, k):
        def f(q):
            if q.face in ('up', 'down') or q.w < 3: return None
            a, y = q.c, max(0, q.y); wd = w * ((1 - (y / h)) ** .55) * (.86 + .14 * math.sin(y * .7 + a * .9 + k * 2)) + .4 - .8 * rnd(math.floor(y * .7), a > 0, k); top = h - 3.2 * rnd(math.floor(a * 1.2 + 30), k); return None if abs(a) > wd or y > top else ramp(4.8 - 2.7 * (y / h) - 1.0 * abs(a) / wd + (rnd(math.floor(a + 90), math.floor(y * .8), k) - .5) * 1.3)
        return f
    for j in range(5):                                                                            # 噴き上がる溶岩
        z = 5 + 9.6 * j; x = mx(z); h, w = (26, 18, 30, 20, 24)[j], (4.2, 3.4, 4.8, 3.6, 4.0)[j]; n = f'jet_{j}'; M.bone(n, 'root', (x, 0, -z), (0, 37 * j % 90, 0))
        for ax, c in (('x', x), ('z', -z)): p = (lambda f, ax, c: lambda q: (setattr(q, 'c', (q.x if ax == 'x' else q.z) - c), f(q))[1])(jet(h, w, j), ax, c); r = (5.5, .12) if ax == 'x' else (.12, 5.5); add(M, n, f'c_{n}{ax}', (x - r[0], 0, -z - r[1]), (x + r[0], h, -z + r[1]), p, 240)
        JT.append((n, z, j))
    for j in range(8): z = 4 + 5.8 * j; p = np.array([mx(z), 1, -z]); n = f'blob_{j}'; M.bone(n, 'root', p, (30, 40 * j, 10)); s = (1.6, 1.1, 2.1)[j % 3]; add(M, n, 'c_' + n, p - s / 2, p + s / 2, hot if j % 2 else mid); BL.append((n, z, j))
    run = lambda z: .16 * z / L                                                                   # 1マスを約 0.05 秒で走る
    def burn(t):
        u = t / 1.0; o = {n: (None, None, np.array([1 + .05 * sin(u + i / 3), 1, 1])) for i, n in enumerate(LV)}
        for n, z, j, s in RC: o[n] = (None, np.array([0, .25 * sin(u + j * .3), 0]), np.ones(3))
        for n, z, j in JT: v = (u + j * .4) % 1; k = max(0, math.sin(math.pi * min(1, v / .55))); o[n] = (None, None, np.array([.42 + .2 * k, .10 + .22 * k, .42 + .2 * k]))
        for n, z, j in BL: v = (u * 1 + j * .381966) % 1; o[n] = (rot((180 * v, 0, 90 * v)), np.array([(3 if j % 2 else -3) * v, 30 * v - 34 * v * v, 0]), np.ones(3) * max(.02, min(1, v * 8) * (1 - v) ** .5 * .8))
        return o
    def erupt(t):
        o = burn(t - .8)
        for i, n in enumerate(LV): b = run(16 * i); g = tr((0, .001), (max(1e-4, b), .001), (b + .053, 1), (.801, 1))(t); w = tr((0, .3), (b + 1e-4, .3), (b + .09, 1.3), (.45, 1), (.801, o[n][2][0]))(t); o[n] = (None, None, np.array([w if g > .002 else .001, 1 if g > .002 else .001, g]))
        for n, z, j, s in RC: b = run(z) + .01; k = tr((0, .001), (b, .001), (b + .06, 1.18), (b + .12, 1), (.801, 1))(t); r, p, q = o[n]; e = min(1, max(0, (t - .6) / .2)); o[n] = (None, p * e + [0, 7 * math.sin(math.pi * min(1, max(0, (t - b) / .16))) - 5 * (1 - min(1, k)), 0], np.ones(3) * k)
        for n, z, j in JT: b = run(z) + .02 + .02 * (j % 2); r, p, q = o[n]; y = tr((0, .001), (b, .001), (b + .10, 1.12), (b + .2, 1), (b + .42, .16), (.801, q[1]))(t); w = tr((0, .3), (b, .3), (b + .06, 1.25), (b + .22, .95), (b + .42, .45), (.801, q[0]))(t); w = w if y > .002 else .001; o[n] = (r, p, np.array([w, y, w]))
        for n, z, j in BL:
            b = run(z) + .02; v = max(0, t - b); r, p, q = o[n]; e = min(1, max(0, (t - .62) / .16)); a = (1.5 if j % 2 else -1.5) + .3 * (j % 3); fly_ = np.array([math.sin(a) * 26 * v, max(-3, (92 - 9 * (j % 3)) * v - 190 * v * v), -12 * v * (j % 3)]); o[n] = (rot((500 * v * (1 - e), 0, 0)) @ r if e > 0 else rot((500 * v, 300 * v, 0)), fly_ * (1 - e) + p * e, (np.ones(3) * tr((0, .001), (b, .001), (b + .03, 1.7), (.5, 1.2), (.62, .02), (.801, .02))(t)) * (1 - e) + q * e)
        return o
    def close(t):
        o = burn(t); u = t / .6
        for i, n in enumerate(LV): r, p, q = o[n]; o[n] = (r, None, q * [tr((0, 1), (.45, .12), (.6, .001))(t), 1 if u < .99 else .001, 1])
        for n, z, j, s in RC: r, p, q = o[n]; d = .12 * (j % 3) / 3; k = max(.001, 1 - max(0, t - .1 - d) / (.44 - d)) if t < .59 else .001; o[n] = (r, p - [s * 1.5 * u, 9 * u * u, 0], q * k)
        for n in [x[0] for x in JT + BL]: r, p, q = o[n]; o[n] = (r, p, q * max(.001, 1 - 2.2 * u))
        return o
    M.finish(out, 'erupt', .8, erupt, tol=.02, more=[('burn', 1.0, burn, .03, True), ('close', .6, close, .02)]); return M
if __name__ == '__main__':
    for n, f in dict(flame=flame, shock=shock, arc=arc, gather=gather, giant=giant, fissure=fissure).items():
        if not sys.argv[2:] or n in sys.argv[2:]: f(sys.argv[1])
