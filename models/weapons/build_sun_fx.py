"""陽鉄の大剣の演出用モデル3つ (伸びた炎の刃・衝撃波・横薙ぎの軌跡)。使い方: python3 build_sun_fx.py 出力フォルダ"""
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
if __name__ == '__main__': flame(sys.argv[1]), shock(sys.argv[1]), arc(sys.argv[1])
