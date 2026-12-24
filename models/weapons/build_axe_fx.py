"""枯王の大斧の演出用モデル7つ。使い方: python3 build_axe_fx.py 出力フォルダ [名前...]
aura 渦と魂の火 (斧に付ける) / cleave 大振りの軌跡 / spin 回転斬りの輪 / run 地面を走る根 / roots 足を縛る根 / shatter 砕ける守り / whirl 飛ぶ斧を包む輪"""
import sys
from build_mist_fx import *
AB = [H(h) for h in ('#250f58', '#5327a0', '#8a48e0', '#c084ff', '#ead0ff', '#ffffff')]; SL = [H(h) for h in ('#0b4f5e', '#138f9a', '#35d3cf', '#86f5e8', '#d2fff7', '#ffffff')]; VD = [H(h) for h in ('#0a0716', '#1a1034', '#2f1c5a', '#4a2f86', '#6d4bb0', '#9a78d8')]
RT = [H(h) for h in ('#211a17', '#3a2e27', '#584839', '#766350', '#96826a', '#b8a58a')]; ST = [H(h) for h in ('#2c2830', '#4a464e', '#6a666d', '#8b878e', '#b4b0b8', '#dcd9e0')]
lit = lambda P, v=4.0: (lambda q: rp(P, v + nz(q) * .9)); root_ = lambda q: rp(RT, 2.5 + nz(q) * .8 + (rnd(q.i if q.h > q.w else q.j, 7, q.n) - .5) * 1.4 + dict(up=.6, down=-.8).get(q.face, 0)); rock = lambda q: rp(ST, 2.4 + nz(q) * 1.1 + (rnd(q.i // 2, q.j // 2, q.n, 3) - .5) * 1.3 + dict(up=.8, down=-.9).get(q.face, 0))
XZ = np.array([0, 0, 0.]); yz = lambda a, r=1., x=0.: np.array([x, math.sin(math.radians(a)) * r, -math.cos(math.radians(a)) * r])      # x 軸のまわり: 0=斧の先 (-Z)、+ で上 (+Y) へ
bar = lambda f, g=None: np.array([f, 1 if f > .03 else .02, (1 if g is None else g) if f > .03 else .02])
org = lambda M, n: np.array(M.bones[n]['origin'], float)

def aura(out):
    """原点 = 握り (weapon ボーンの軸)、-Z が斧の先、-Y が大きい刃。斧と一緒に動かす。swirl: いつも / surge: 渦が力を吸い込んで弾ける"""
    M = Sx('king_aura', 256, 256); C0 = np.array([0, 0, -15.4]); M.bone('swirl', 'root', C0); M.bone('halo', 'root', C0); A = []; X = []; F = []; B = []
    for j in range(3):                                                                               # 渦の腕。表と裏の両方へ出る厚み
        for k in range(4): a = 120 * j - 34 * k; M.rib(f'arm{j}_{k}', C0 + yz(a, 1.1 + .5 * k), C0 + yz(a - 34, 1.6 + .5 * k), .62 - .08 * k, 1.75, lit(AB if k < 2 else SL, 3.0 + .4 * k), 235 - 25 * k, (1, 0, 0), 'swirl', .1); A.append((f'arm{j}_{k}', j, k))
    for k in range(9): a = 40 * k; M.rib(f'halo_{k}', C0 + yz(a - 20, 4.6), C0 + yz(a + 20, 4.6), .7, .6, lit(SL if k % 3 else AB, 3.2), 190, (1, 0, 0), 'halo', .1); X.append((f'halo_{k}', k))
    for j, p in enumerate(((1.6, 9.4, -10.5), (-1.6, -11.0, -8.0), (1.8, -12.0, -20))):                # 魂の火 (構えた時に上が +Y)
        n = f'soul{j}'; M.bone(n, 'root', p)
        for k, (dy, w, h) in enumerate(((-.7, .9, .6), (0, 1.4, 1.0), (.95, .8, 1.0), (1.8, .4, .8))): q = np.array(p) + [0, dy, 0]; M.C(n, f'c_{n}{k}', q - [w / 2, h / 2, w / 2], q + [w / 2, h / 2, w / 2], lit(SL, (2.6, 3.6, 2.6, 1.8)[k])); M.cubes[-1]['alpha'] = 235
        F.append((n, j))
    for k in range(7): p = C0 + yz(51.4 * k + 10, 6.4 + 1.6 * (k % 3), (1.8, -2.2, .4)[k % 3]); M.cube(f'bit_{k}', p, (.55, .8, .4)[k % 3], lit(AB if k % 2 else SL, 2.8), alpha=230); B.append((f'bit_{k}', k))
    def swirl(t):
        u = t / 2.4; o = dict(swirl=(rot((-720 * u, 0, 0)), None, None), halo=(None, None, None))
        for n, j, k in A: o[n] = (None, None, np.array([1 + .25 * sin(2 * u + k / 4 + j / 3), 1, 1]))
        for n, k in X: o[n] = (None, None, cl(.02))
        for n, j in F: v = u + j * .37; o[n] = (rot((0, 360 * u, 0)), np.array([.3 * sin(v), .8 * sin(v * 2), 0]), np.array([1, 1 + .22 * sin(v * 5), 1]))
        for n, k in B: v = (u + k * .381966) % 1; p = org(M, n); o[n] = (rot((360 * v, 360 * v, 0)), (C0 - p) * ez(v * 1.02) * [.4, 1, 1], cl(min(1, v * 6) * (1 - v ** 3)))
        return o
    def surge(t):
        u = t; o = swirl(0); o['swirl'] = (rot((-720 * (u + .5 * u * u * (2 - 1.0 * u)) * (1 / 1.5) * 1.0, 0, 0)), None, None); a = -720 * 2 * ez(u); o['swirl'] = (rot((a, 0, 0)), None, np.array([1.15 if 0 else 1, 1, 1]) * tr((0, 1), (.35, 1.35), (.44, .55), (.52, 1.9), (.8, 1.2), (1.0, 1))(t)); o['halo'] = (rot((200 * u, 0, 0)), None, None)
        for n, k in X: g = tr((0, 2.0), (.42, .5), (.46, .5), (.95, 3.0), (1, 3.0))(t); f = tr((0, .02), (.08, .8), (.4, 1.2), (.46, 1.5), (.7, .7), (.92, .02), (1, .02))(t); o[n] = (None, yz(40 * k, 4.6 * (g - 1)), bar(f, g))
        for n, k in B: p = org(M, n); w = tr((0, 0), (.42, .92), (.46, .92), (.8, -1.6), (1, -1.6))(t); o[n] = (rot((500 * u, 400 * u, 0)), (C0 - p) * w, cl(tr((0, .02), (.06, 1), (.42, .7), (.6, 1.6), (.96, .02), (1, .02))(t)))
        return o
    M.finish(out, 'swirl', 2.4, swirl, loop=True, tol=.04, more=[('surge', 1.0, surge, .04)]); return M

def cleave(out):
    """大振りの軌跡。原点 = 体の中心軸、足元から刃の高さ。右 (-X) から左へ (2本目は左右反転)"""
    M = Sx('king_cleave', 256, 256); N = 9; A = lambda u: -96 + 180 * u; R = []; C = []
    for n, r, w, pt, al, th in (('edge', 41, 2.6, lit(SL, 4.2), 250, 1.6), ('band', 35.5, 8.4, puff(AB, 2.4), 205, 1.0), ('void', 27.5, 8.4, puff(VD, 1.6), 165, 1.8)):
        for k in range(N): s = .3 + .7 * math.sin(math.pi * (.1 + .82 * (k + .5) / N)); M.rib(f'{n}_{k}', hz(A(k / N), r), hz(A((k + 1) / N), r), w * s, th, pt, al, (0, 1, 0)); R.append((f'{n}_{k}', (k + .5) / N, dict(edge=0, band=.014, void=.035)[n]))
    for k in range(11): u = (k + .6) / 11.2; a = A(u); n = f'chip_{k}'; M.cube(n, hz(a, 37 - 5 * (k % 3), (2, -2, .6)[k % 3]), ((3.4, 2, 2.6), (2, 2, 2), (2.6, 2.6, 1.8))[k % 3], rock if k % 3 != 1 else lit(AB, 3.2)); C.append((n, a, u, k))
    def fn(t):
        o = {}
        for n, u, d in R: b = .10 * u + d; e = .17 if n[0] != 'v' else .27; f = tr((0, .02), (b + 1e-4, .02), (b + .025, 1.15), (b + .08, .95), (b + e, .02), (.44, .02))(t); o[n] = (None, None, bar(f))
        for n, a, u, k in C: b = .10 * u; q = max(0, t - b); o[n] = (rot((260 * q, 380 * q, 0)), hz(a + 60, 46 * q) + hz(a, 34 * q) + [0, 34 * q - 110 * q * q, 0], cl(tr((0, .02), (b + 1e-4, .02), (b + .03, 1.1), (.26, .95), (.43, .02), (.44, .02))(t)))
        return o
    M.finish(out, 'flash', .44, fn, tol=.03); return M

def spin(out):
    """回転斬りの輪。原点 = 体の中心軸、足元から斧の高さ。whirl の 0 秒で斧が az -24 (少し右前) にあり、斧と同じ速さで左へ回る"""
    M = Sx('king_spin', 256, 256); M.bone('turn', 'root', (0, 0, 0)); M.bone('dust', 'root', (0, 0, 0)); R = []; D = []; H0 = -24
    for n, r, w, pt, al, m, st in (('edge', 41, 2.6, lit(SL, 4.1), 245, 12, 24), ('band', 35, 8.2, puff(AB, 2.4), 200, 9, 26), ('void', 27, 7.6, puff(VD, 1.6), 150, 8, 30)):
        for k in range(m): a = H0 - 4 - st * k; s = 1 - .8 * k / m; M.rib(f'{n}_{k}', hz(a, r), hz(a - st, r), w * s, 1.4 if n != 'void' else 1.8, pt, al - int(60 * k / m), (0, 1, 0), 'turn'); R.append((f'{n}_{k}', k / m))
    for k in range(11): n = f'dust_{k}'; a = 360 * k / 11; M.cube(n, hz(a, 30 + 5 * (k % 3), (-10, -7, -12)[k % 3]), ((5, 2.4, 4), (2.2, 2.2, 2.2), (3.6, 1.8, 5))[k % 3], (fog(VD, 2.6), lit(SL, 2.6), rock)[k % 3], 'dust', (165, 235, 255)[k % 3]); D.append((n, k, a))
    def state(t, f):
        u = t / .64; o = dict(turn=(rot((0, -360 * u, 0)), None, None), dust=(rot((0, -360 * u, 0)), None, None))
        for n, v in R: g = f(v); o[n] = (None, None, bar(g * (1 + .12 * sin(2 * u - 2 * v)) if g > .03 else .02))
        for n, k, a in D: v = u + k * .37; g = f(k / 11); o[n] = (rot((0, 360 * u, 360 * u)), hz(a, 3 * sin(v)) + [0, 2.4 * sin(v + .25), 0], cl(g))
        return o
    M.finish(out, 'whirl', .64, lambda t: state(t, lambda v: 1.), loop=True, tol=.04, more=[('start', .26, lambda t: state(t - .26, lambda v: ez((t / .26 - v * .7) / .3)), .03), ('fade', .36, lambda t: state(t * .8, lambda v: 1 - ez((t / .36 - (1 - v) * .5) / .5)), .03)]); return M

def run(out):
    """石突から前へ、地面を割って走る根。原点 = 突いた所の床、-Z が前。長さ約 5 マス"""
    M = Sx('root_run', 256, 256); N = 9; C = []; T_ = []; K = []; xs = lambda k: (0, 2.6, -2.4, 3.0, -1.6, 2.2, -2.8, 1.6, -.8, 0)[k]; z = lambda k: -4 - 80 * k / N
    for k in range(N): M.rib(f'crack_{k}', (xs(k), .35, z(k)), (xs(k + 1), .35, z(k + 1)), 2.8 - .1 * k, .7, lit(SL if k % 2 else AB, 3.4), 235, (0, 1, 0)); C.append((f'crack_{k}', (k + .5) / N))
    for k in range(10):                                                                              # 床から突き出る根 (先へ倒れたとげ、2段)
        u = (k + .8) / 10.4; s = 1 if k % 2 else -1; p = np.array([s * (2.6 + 1.2 * (k % 3)), 0, -4 - 80 * u]); n = f'thorn_{k}'; h = 7.5 + 3.5 * (k % 3) + 3 * u; M.bone(n, 'root', p, (-26, 0, s * -17)); M.C(n, f'c_{n}a', p + [-1.3, -1, -1.3], p + [1.3, h * .62, 1.3], root_); M.C(n, f'c_{n}b', p + [-.7, h * .55, -.75], p + [.65, h, .65], root_); T_.append((n, u))
    for k in range(9): u = (k + .5) / 9; s = -1 if k % 2 else 1; n = f'clod_{k}'; M.cube(n, (s * (3 + k % 3), 1, -4 - 80 * u), (2.6, 1.8, 2.2) if k % 2 else (1.8, 1.8, 1.8), rock if k % 3 else lit(AB, 3)); K.append((n, u, s, k))
    def fn(t):
        o = {}
        for n, u in C: b = .26 * u; f = tr((0, .02), (b + 1e-4, .02), (b + .03, 1.3), (b + .16, 1), (b + .42, .02), (.8, .02))(t); o[n] = (None, None, np.array([f, 1 if f > .03 else .02, 1 if f > .03 else .02]))
        for n, u in T_: b = .02 + .26 * u; f = tr((0, .02), (b + 1e-4, .02), (b + .06, 1.18), (b + .11, 1), (b + .32, .96), (b + .48, .02), (.8, .02))(t); o[n] = (None, None, np.array([min(1, f * 2.2) if f > .03 else .02, f, min(1, f * 2.2) if f > .03 else .02]))
        for n, u, s, k in K: b = .01 + .26 * u; q = max(0, t - b); f = tr((0, .02), (b + 1e-4, .02), (b + .03, 1.1), (b + .3, .8), (b + .42, .02), (.8, .02))(t); o[n] = (rot((420 * q, 0, -s * 500 * q)), np.array([s * 26 * q, max(-1, (70 + 10 * (k % 3)) * q - 210 * q * q), -14 * q]), cl(f))
        return o
    M.finish(out, 'run', .8, fn, tol=.03); return M

def roots(out):
    """足を縛る根。原点 = 相手の足元。grow -> hold (繰り返し) -> crumble。太さは人の大きさ (幅 10〜14) に合う"""
    M = Sx('king_roots', 256, 256); K = []; G = []; B = []; J = []; NR = 6
    for j in range(NR):                                                                              # 1本 = つながった4節。外から立ち上がり、足に巻きつく
        a = 60 * j + 10 * (j % 2); hgt = (1, .78, 1.12, .85, 1.05, .74)[j]; pt = [hz(a, 15, -1.5), hz(a + 12, 13.6, 6 * hgt), hz(a + 42, 9.8, 11.5 * hgt), hz(a + 84, 7.4, 15.5 * hgt), hz(a + 122, 6.6, 20 * hgt)]; par = 'root'
        for k, (p, q) in enumerate(zip(pt, pt[1:])):
            n = f'root{j}_{k}'; L = np.linalg.norm(q - p); d = (q - p) / L; x = unit(np.cross(d, [0, 1, 0.]) + 1e-6); R = np.stack([x, d, np.cross(x, d)], 1); w = (3.4, 2.8, 2.1, 1.3)[k]; M.bone(n, 'root', p, euler(R)); M.C(n, 'c_' + n, p + [-w / 2, -.5, -w / 2], p + [w / 2, L + .5, w / 2], root_); K.append((n, j, k)); J.append((p, q))
    for k in range(9): a = 40 * k; M.rib(f'ring_{k}', hz(a - 20, 17, .4), hz(a + 20, 17, .4), 1.9, .7, lit(AB if k % 2 else SL, 3.1), 205, (0, 1, 0)); G.append((f'ring_{k}', a))
    for k in range(7): a = 51.4 * k; M.cube(f'bit_{k}', hz(a, 12, 5 + 3 * (k % 4)), (1.2, .8, 1.5)[k % 3], lit(SL if k % 2 else AB, 3)); B.append((f'bit_{k}', a, k))
    end = [q for _, q in J]
    def chain(o, len_):
        """len_(j, k): 節の伸び 0〜1。前の節が縮んでいる間は、次の節をその先に付けて運ぶ"""
        for j in range(NR):
            off = np.zeros(3)
            for k in range(4):
                p, q = J[4 * j + k]; f = max(.02, len_(j, k)); w = min(1, .25 + f) if f > .03 else .02; o[f'root{j}_{k}'] = (None, off.copy(), np.array([w, f, w])); off = off + (q - p) * (f - 1)
        return o
    def hold(t):
        u = t / 2.4; o = chain({}, lambda j, k: 1 + (.035 * sin(2 * u + j / 3 - k * .15) - .035 * 0) * (k > 0))
        for n, a in G: o[n] = (None, None, np.array([1 + .25 * sin(2 * u + a / 180), 1, 1]))
        for n, a, k in B: v = (u + k * .381966) % 1; o[n] = (rot((360 * u, 360 * u, 0)), np.array([0, 13 * v - 4, 0]) - hz(a, 4 * v), cl(min(1, v * 6) * (1 - v)))
        return o
    def grow(t):
        u = t / .45; h = hold(0); o = chain(dict(h), lambda j, k: (lambda v: v + .12 * math.sin(math.pi * v))(ez((u - .05 * (j % 3) - .17 * k) / .32)) * (1 + .035 * sin(j / 3 - k * .15) * (k > 0)))
        for n, a in G: R, p, s = h[n]; g = .35 + .65 * ez(u * 1.6); f = ez(u * 4); o[n] = (None, hz(a, 17 * (g - 1)), np.array([max(.02, s[0] * f), 1 if f > .03 else .02, g if f > .03 else .02]))
        for n, a, k in B: R, p, s = h[n]; o[n] = (rot((-300 * (1 - u), 0, 0)), p + hz(a, 10 * math.sin(math.pi * min(1, u))) + [0, 8 * math.sin(math.pi * min(1, u)), 0], cl(max(1.3 * math.sin(math.pi * min(1, u)) if u < 1 else 0, s[0] * ez(u))))
        return o
    def crumble(t):
        u = t / .7; h = hold(0); o = {}
        for n, j, k in K: R, p, s = h[n]; b = .05 * (j % 3) + .11 * (3 - k); v = max(0, u - b); f = max(.02, 1 - ez(v / .5)); d = org(M, n); o[n] = (rot((90 * v * (1 if j % 2 else -1), 0, 70 * v)) @ rot(M.bones[n]['rot']), p + d * [.5, 0, .5] * v + [0, 6 * v - 30 * v * v, 0], s * f)
        for n, a in G: R, p, s = h[n]; f = max(.02, 1 - ez(u * 1.5)); o[n] = (None, hz(a, 6 * u), np.array([s[0] * f, 1 if f > .03 else .02, 1 + .35 * u if f > .03 else .02]))
        for n, a, k in B: R, p, s = h[n]; o[n] = (rot((300 * u, 200 * u, 0)), p + hz(a, 9 * u) + [0, 10 * u, 0], cl(max(s[0] * (1 - u), .9 * math.sin(math.pi * min(1, u)))))
        return o
    M.finish(out, 'grow', .45, grow, tol=.03, more=[('hold', 2.4, hold, .03, True), ('crumble', .7, crumble, .03)]); return M

def shatter(out):
    """守りを崩す一撃。原点 = 刃が当たる所、-Z が打つ向き。0秒で守りの面にひびが入り、0.16秒で砕ける (斧が押し切る瞬間)"""
    M = Sx('guard_shatter', 256, 256); T0 = .16; S_ = []; Q = []; X = []; C = []
    for i, (x, y, w, h, r) in enumerate(((-5.2, 7.2, 6, 6.4, 5), (1.6, 7.8, 6.2, 5.6, -7), (6.8, 5, 4.4, 7, 12), (-7.8, 0, 4.6, 7, -8), (-2.2, 1, 5.6, 6, 9), (4, -.6, 5.4, 5.4, -12), (8, -3, 3.6, 5, 6), (-5.2, -6.2, 5.4, 5.2, 14), (.8, -6.6, 5.6, 5.8, -6), (5, -7.4, 4, 4.6, 18), (0, -11.6, 4.6, 4, 45))): n = f'shard_{i}'; M.cube(n, (x, y, 0), (w, h, .9), lambda q, c=(x, y): rp(SL, 4.4 if min(q.i, q.j, q.w - 1 - q.i, q.h - 1 - q.j) == 0 else 1.7 + nz(q) * .8), alpha=205, r=(0, 0, r)); S_.append((n, x, y, i))
    for k in range(6): a = 60 * k + 20; M.rib(f'crack_{k}', ang(a, .5) + [0, 0, .9], ang(a + 14, 8 + 2.5 * (k % 2)) + [0, 0, .9], .9, .6, lit(AB, 4.2), 255); Q.append((f'crack_{k}', a))
    for k in range(9): a = 40 * k; M.rib(f'ring_{k}', ang(a - 20, 9), ang(a + 20, 9), 2.4, 1.0, puff(AB, 2.8), 215, ang(a)); X.append((f'ring_{k}', a))
    M.bone('core', 'root', (0, 0, 1)); [M.C('core', f'c_core{k}', np.array([0, 0, 1]) - np.array(d) / 2, np.array([0, 0, 1]) + np.array(d) / 2, lit(SL, 4.3)) for k, d in enumerate(((9, 2.6, 2.4), (2.6, 9, 2.6)))]
    for k in range(9): a = 40 * k + 12; M.cube(f'chip_{k}', ang(a, 5), (1.8, 1.2, 2.3)[k % 3], lit(AB if k % 2 else SL, 3.3)); C.append((f'chip_{k}', a, k))
    def fn(t):
        o = {}; q = max(0, t - T0); e = 1 - (1 - min(1, q / .42)) ** 2; sh = .35 * math.sin(t * 190) if t < T0 else 0; o['core'] = (rot((0, 0, 260 * t)), None, cl(tr((0, .5), (.03, 1.1), (.08, .3), (T0 - .01, .35), (T0 + .03, 1.8), (T0 + .1, 1), (T0 + .2, .02), (.62, .02))(t)))
        for n, x, y, i in S_: r = math.hypot(x, y) + .1; f = tr((0, .02), (.02, 1), (T0 + .2, 1), (.6, .02), (.62, .02))(t); o[n] = (rot((q * 500 * (1 if i % 2 else -1), q * 420 * (1 if i % 3 else -1), q * 160)), np.array([x / r * 24 * e + sh, y / r * 20 * e + 5 * e - 70 * q * q, -(14 + 7 * (i % 4)) * e - .8 * min(1, t / .1)]), cl(f))
        for n, a in Q: f = tr((0, .02), (.015, .4), (.05, 1.1), (T0, 1.4), (T0 + .06, .02), (.62, .02))(t); g = tr((0, .1), (.06, 1), (T0, 1.15), (.62, 1.15))(t); o[n] = (None, None, bar(f, g))
        for n, a in X: f = tr((0, .02), (T0, .02), (T0 + .02, 1.1), (T0 + .14, .8), (T0 + .36, .02), (.62, .02))(t); g = .5 + 2.0 * e; o[n] = (None, ang(a, 9 * (g - 1)) + [0, 0, -6 * e], bar(f, g))
        for n, a, k in C: w = max(0, t - (0 if k % 3 == 0 else T0)); o[n] = (rot((500 * w, 0, 400 * w)), ang(a, (56 + 12 * (k % 3)) * w * (1 - .8 * w)) + [0, 24 * w - 60 * w * w, -30 * w], cl(tr((0, .02), (.02 if k % 3 == 0 else T0, .02), (T0 + .03, 1.1), (.5, .8), (.61, .02), (.62, .02))(t)))
        return o
    M.finish(out, 'burst', .62, fn, tol=.03); return M

def whirl(out):
    """飛んでいる斧を包む輪。原点 = 斧の回転の中心、-Z が飛ぶ向き。x 軸のまわりに、上から前へ回る (輪は自分で回るので斧の回転は掛けない)"""
    M = Sx('king_whirl', 256, 256); M.bone('turn', 'root', (0, 0, 0)); R = []; B = []
    for j in range(2):
        for n, r, w, pt, al, m, st in (('edge', 19.5, 1.9, lit(SL, 4.1), 240, 7, 22), ('band', 15.6, 5.2, puff(AB, 2.5), 190, 6, 24)):
            for k in range(m): a = 180 * j + st * k; s = 1 - .82 * k / m; M.rib(f'{n}{j}_{k}', yz(a, r), yz(a + st, r), w * s, 1.2, pt, al - int(70 * k / m), (1, 0, 0), 'turn'); R.append((f'{n}{j}_{k}', k / m))
    for k in range(12): a = 30 * k; M.cube(f'bit_{k}', yz(a, 21, (3, -3, 0)[k % 3]), (1.3, .9, 1.7)[k % 3], (lit(AB, 3), lit(SL, 3), rock)[k % 3]); B.append((f'bit_{k}', a, k))
    def state(t, f):
        u = t / .3; o = dict(turn=(rot((-360 * u, 0, 0)), None, None))
        for n, v in R: g = f(v); o[n] = (None, None, bar(g * (1 + .14 * sin(u - 2 * v)) if g > .03 else .02))
        for n, a, k in B: v = (u + k * .381966) % 1; o[n] = (rot((360 * u, 0, 360 * u)), -yz(a, 16 * v) + [0, 0, 5 * v], cl(min(1, v * 6) * (1 - v * .9) * f(.5)))
        return o
    M.finish(out, 'fly', .3, lambda t: state(t, lambda v: 1.), loop=True, tol=.04, more=[('fade', .2, lambda t: state(t, lambda v: 1 - ez((t / .2 - (1 - v) * .35) / .6)), .03)]); return M
if __name__ == '__main__':
    for n, f in dict(aura=aura, cleave=cleave, spin=spin, run=run, roots=roots, shatter=shatter, whirl=whirl).items():
        if not sys.argv[2:] or n in sys.argv[2:]: f(sys.argv[1])
