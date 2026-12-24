"""雷晶の剣の演出用モデル6つ (移動の跡・放電・三日月・まとう雷・5マスの突進・前方の乱れ斬り)。原点 (0,0,0) が置く場所の中心。使い方: python3 build_thunder_fx.py 出力フォルダ [名前...]"""
import sys
from fxkit import *
DK, MN, LT = H('#122a66'), H('#4fa8ff'), H('#f2fdff')
RP = [DK, mix(DK, MN, .55), MN, mix(MN, LT, .5), LT]
def ramp(v): v = max(0, min(3.999, v)); i = int(v); return mix(RP[i], RP[i + 1], v - i)
nz = lambda q, k=0: rnd(q.i, q.j, q.n, k) - .5
white = lambda q: ramp(3.75 + nz(q) * .9)
blue = lambda q: ramp(2.5 + nz(q) * 1.3)
glow = lambda q: ramp(1.75 + (rnd(q.i // 2, q.j, q.n) - .5) * 1.1)
def trail(out):
    M = Fx('thunder_trail'); A = {}
    P = [(0, 0, 0), (1.7, 1.2, -2.7), (-1.6, -.5, -5.4), (1.3, -1.5, -8.1), (-1.0, 1.7, -10.8), (1.5, .3, -13.4), (0, 0, -16)]
    Z = [(0, 0, 0), (-2.0, .9, -3.4), (.6, 2.1, -6.3), (-2.2, -1.2, -9.4), (1.9, -1.7, -12.4), (0, 0, -16)]
    F = [((1.7, 1.2, -2.7), (3.9, 2.6, -4.2), (3.4, 4.2, -5.8)), ((-1.6, -.5, -5.4), (-3.9, -1.9, -6.6), (-3.6, -3.4, -8.3)), ((-1.0, 1.7, -10.8), (-2.7, 3.7, -11.7), (-2.3, 4.4, -13.4)), ((1.3, -1.5, -8.1), (3.5, -2.7, -9.0), (3.9, -3.9, -10.6))]
    for i, (p, q) in enumerate(zip(P, P[1:])): M.seg(f'core_{i}', p, q, .75, white); e = .3 - .045 * rnd(i, 5); A[f'core_{i}'] = tr((0, 1), (.04, 1.3), (.12, .8), (e, 0), (.301, 0))          # 芯を先に描く (半透明の光で隠れないように)
    for i, (p, q) in enumerate(zip(Z, Z[1:])): M.seg(f'wire_{i}', p, q, .4, blue); A[f'wire_{i}'] = tr((0, 1), (.06, 1), (.17 + .05 * rnd(i, 6), 0), (.301, 0))
    for i, (p, q, r) in enumerate(F): M.seg(f'fork_{i}a', p, q, .5, white); M.seg(f'fork_{i}b', q, r, .32, blue); A[f'fork_{i}a'] = tr((0, 1), (.05, 1.2), (.19, 0), (.301, 0)); A[f'fork_{i}b'] = tr((0, 1), (.04, 1), (.13, 0), (.301, 0))
    for i, (p, q) in enumerate(zip(P, P[1:])): M.seg(f'glow_{i}', p, q, 1.7, glow, 100, ext=.12); A[f'glow_{i}'] = tr((0, 1.15), (.05, 1.25), (.13, .55), (.25, 0), (.301, 0))
    M.finish(out, 'fade', .3, lambda t: {b: thin(f(t)) for b, f in A.items()}); return M

def burst(out):
    M = Fx('thunder_burst'); N = 10; D = [];
    for i in range(N): y = 1 - 2 * (i + .5) / N; r = math.sqrt(1 - y * y); a = i * 2.39996 + .4; D.append(np.array([math.cos(a) * r, y, math.sin(a) * r]))
    M.bone('ball', 'root', (0, 0, 0))
    for k, r in enumerate(((0, 0, 0), (45, 45, 0), (0, 45, 45))): M.C('ball', f'ball_{k}', (-1.3,) * 3, (1.3,) * 3, white, rot=r)
    for i, d in enumerate(D):                                                                     # 放射する稲妻: 根元 → 折れ目 → 先
        x = unit(np.cross(d, [.3, 1, .2])); y = np.cross(d, x); s = 1.5 if i % 2 else -1.5; L = 11.6 if i % 3 else 10.2; p = [d * 1.2, d * 4.6 + x * s, d * 7.2 - x * s * .8 + y * .7, d * L]
        M.bone(f'ray_{i}', 'root', (0, 0, 0))
        for k, w in enumerate((.95, .7, .42)): M.seg(f'ray_{i}_{k}', p[k], p[k + 1], w, white if k < 2 else blue, parent=f'ray_{i}')
    M.bone('halo', 'root', (0, 0, 0)); M.C('halo', 'halo_0', (-2.0,) * 3, (2.0,) * 3, glow, rot=(0, 45, 0)); M.cubes[-1]['alpha'] = 80; M.C('halo', 'halo_1', (-1.9,) * 3, (1.9,) * 3, glow, rot=(45, 0, 45)); M.cubes[-1]['alpha'] = 80
    ball = tr((0, .5), (.035, 1.35), (.09, .9), (.17, 0), (.251, 0)); halo = tr((0, .4), (.04, 1.5), (.1, 1.5), (.19, 0), (.251, 0))
    def fn(t):
        o = dict(ball=(None, None, np.ones(3) * ball(t)), halo=(None, None, np.ones(3) * halo(t)))
        for i, d in enumerate(D):
            z = .012 * (i % 3); o[f'ray_{i}'] = (None, d * tr((0, 0), (.06, 0), (.251, 2.2))(t), np.ones(3) * tr((0, .25), (.045 + z, 1), (.251, 1))(t))
            for k in range(3): e = (.17, .21, .25)[k] - z * (k < 2); o[f'ray_{i}_{k}'] = thin(tr((0, 1.4), (.05, 1.25), (.09, .9), (e, 0), (.251, 0))(t))     # 根元から先へ向かって消える
        return o
    M.finish(out, 'burst', .25, fn); return M

def arc(out):
    M = Fx('thunder_arc'); R, N, ZC, half = 17.8, 11, 12.8, 62; st = 2 * half / N; A = []
    f = lambda name, a, r1, r0, h, paint, alpha: (M.bone(name, 'root', (math.sin(math.radians(a)) * r1, 0, ZC - math.cos(math.radians(a)) * r1), (0, -a, 0)),
        M.C(name, 'c_' + name, *(lambda o, w: ((o[0] - w, -h / 2, o[2]), (o[0] + w, h / 2, o[2] + r1 - r0)))(M.bones[name]['origin'], r1 * math.tan(math.radians(st / 2)) + .02), paint), M.cubes[-1].update(alpha=alpha))
    an = [-half + st * (i + .5) for i in range(N)]; tp = [max(.16, math.cos(math.radians(a / half * 84)) ** .8) for a in an]
    inner = lambda q: int(150 - 125 * (q.z - M.cubes[q.n]['a'][2]) / (M.cubes[q.n]['z'][2] - M.cubes[q.n]['a'][2]))       # 内側へ向かって消えていく
    for i, (a, k) in enumerate(zip(an, tp)): f(f'edge_{i}', a, R, R - 1.15 * k, .62 + .04 * (i % 2), white, 255); A.append((f'edge_{i}', i))
    for i, (a, k) in enumerate(zip(an, tp)): f(f'mid_{i}', a, R - 1.1 * k, R - 2.9 * k, .46 + .04 * (i % 2), blue, 215); A.append((f'mid_{i}', i))
    for i, (a, k) in enumerate(zip(an, tp)): f(f'tail_{i}', a, R - 2.8 * k, R - 6.2 * k, .3 + .04 * (i % 2), glow, inner); A.append((f'tail_{i}', i))
    pt = lambda a, r, y=0: (math.sin(math.radians(a)) * r, y, ZC - math.cos(math.radians(a)) * r)
    for j, (a, s) in enumerate(((-34, 1), (4, -1), (36, 1))): M.seg(f'bolt_{j}a', pt(a, R - 1), pt(a + 5, R - 3.2, .9 * s), .42, white); M.seg(f'bolt_{j}b', pt(a + 5, R - 3.2, .9 * s), pt(a + 13, R - 2.2, -.5 * s), .3, white)
    def fn(t):
        o = {}
        for n, i in A:
            u = i / (N - 1); on = tr((0, 0) if i > 2 else (0, 1), (max(.001, .045 * u - .01), 0 if i > 2 else 1), (.045 * u + .012, 1), (.201, 1))(t); z = {'e': .2, 'm': .185, 't': .165}[n[0]] - .06 * (1 - u); s = on * tr((0, 1.1), (.07, 1), (z, 0), (.201, 0))(t); a = math.radians(an[i]); g = tr((0, 0), (.06, 0), (.201, 1.4))(t); o[n] = (None, np.array([math.sin(a) * g, 0, -math.cos(a) * g]), np.array([on if on < 1 else 1, s, s]))
        for j in range(3):
            for q in 'ab': o[f'bolt_{j}{q}'] = thin(tr((0, 0), (.02 + .015 * j, 0), (.035 + .015 * j, 1.3), (.09, 1), (.15 + .01 * j, 0), (.201, 0))(t))
        return o
    M.finish(out, 'flash', .2, fn); return M
hz = lambda a, r=1., y=0.: np.array([math.sin(math.radians(a)) * r, y, -math.cos(math.radians(a)) * r])      # 方位: 0=前, +=左 (+X)
swave = lambda x: math.sin(2 * math.pi * x)
def wire(s): return None, None, np.array([s, s, 1.]) if s > .02 else np.ones(3) * .001          # 消えている間は長さも縮める (細い線を残さない)
def aura(out):
    """15秒間、体のまわりで続く放電。原点 = 足元。start 発動 → aura 繰り返し → end 終わり"""
    M = Fx('thunder_aura', 128); B = []; G = []
    for j in range(3):                                                                            # 体のまわりを上る稲妻
        M.bone(f'orb_{j}', 'root', (0, 0, 0)); a0 = 120 * j; P = [hz(a0 + 34 * k * (1 if j % 2 else .8), 10.5 + (2.6 if k % 2 else -1.2), y) for k, y in enumerate((.6, 7, 12.5, 19, 24.5))]
        for k, (p, q) in enumerate(zip(P, P[1:])): M.seg(f'orb_{j}_{k}', p, q, (.95, .8, .62, .42)[k], white if k < 3 else blue, parent=f'orb_{j}'); B.append((f'orb_{j}_{k}', j, k))
    N = 12
    for k in range(N): a = 30 * k; r = lambda x: 14.5 + (1.5 if x % 2 else -1.2); M.seg(f'ring_{k}', hz(a, r(k), .45), hz(a + 30, r(k + 1), .45), .8, white if k % 3 else blue, h=.5); G.append((f'ring_{k}', k))
    for k in range(4): M.bone(f'glow_{k}', 'root', (0, .3, 0), (0, 90 * k, 0)); M.C(f'glow_{k}', f'c_glow_{k}', (-9, .1 + .02 * k, -16), (9, .3 + .02 * k, -9), glow); M.cubes[-1]['alpha'] = 90
    K = []
    for k in range(8): p = hz(45 * k + 12, 12, 1); M.bone(f'chip_{k}', 'root', p, (20 * k, 35, 0)); s = (1.0, .7, 1.3)[k % 3]; M.C(f'chip_{k}', f'c_chip_{k}', p - s / 2, p + s / 2, white if k % 2 else blue); K.append((f'chip_{k}', k))
    def loop(t, e=1.):
        u = t / .6; o = {f'orb_{j}': (rot((0, -120 * u, 0)), None, None) for j in range(3)}
        for n, j, k in B: f = .35 + .85 * abs(swave(u + j / 3 + k * .12)) ** .7; o[n] = wire(f * e)
        for n, k in G: f = .7 + .45 * swave(2 * u + k * 5 / 12); o[n] = wire(f * e)
        for k in range(4): f = (.9 + .12 * swave(u + k / 4)) * e; o[f'glow_{k}'] = (None, None, np.array([1, 1, max(.02, f)]))
        for n, k in K: v = (u + k * .381966) % 1; o[n] = (None, hz(45 * k + 90, 5 * v) + [0, 21 * v, 0], np.ones(3) * max(.02, min(1, v * 6) * (1 - v) * 1.3 * e))
        return o
    def start(t):                                                                                 # 足元から輪が広がり、稲妻が上へ伸びる。終わり = aura の始まり
        o = loop(0); u = t / .4; g = tr((0, .1), (.10, 1.9), (.24, .92), (.4, 1))(t)
        for n, j, k in B: r, p, q = o[n]; b = .05 + .045 * k; o[n] = (r, p, wire(q[0] * tr((0, .001), (b, .001), (b + .04, 1.7), (.4, 1))(t))[2])
        for n, k in G: r, p, q = o[n]; o[n] = (r, np.array(M.bones[n]['origin']) * [g - 1, 0, g - 1], np.array([q[0] * tr((0, 2), (.12, 2.2), (.4, 1))(t), q[1], g]))
        for k in range(4): o[f'glow_{k}'] = (None, None, np.array([g, 1, g * o[f'glow_{k}'][2][2]]))
        for n, k in K: r, p, q = o[n]; w = max(0, 1 - u) ** 2; o[n] = (r, p + hz(45 * k, 16 * w) * u + [0, 10 * w * u, 0], q * tr((0, .02), (.1, 1.6), (.4, 1))(t))
        return o
    def end(t):
        o = loop(t); u = t / .3; e = max(.02, 1 - 1.15 * u)
        return {n: (r, (np.zeros(3) if p is None else p) + (np.array([0, 9 * u, 0]) if n.startswith('orb_') and n.count('_') == 1 else 0), q if q is None else q * (e if 'orb' not in n or n.count('_') == 2 else 1) * [1, 1, 1]) for n, (r, p, q) in o.items()}
    M.finish(out, 'aura', .6, loop, loop=True, tol=.04, more=[('start', .4, start, .03), ('end', .3, end, .03)]); return M

def rush(out):
    """5マス (80) の瞬間移動の跡。原点 = 出発点 (足元から1マス上)、-Z の先 80 が到着点"""
    M = Fx('thunder_rush', 256, 128); A = {}; L = 80.
    P = [np.array([(0, 2.6, -2.2, 3.0, -2.8, 2.4, -3.1, 2.7, -2.0, 1.6, 0)[k], (0, 1.2, -1.6, 2.2, 1.0, -2.4, 1.4, 2.4, -1.8, .8, 0)[k], -L * k / 10]) for k in range(11)]
    Z = [np.array([(0, -3.4, 3.0, -3.8, 3.6, -3.2, 2.6, 0)[k], (0, 2.4, 3.2, -2.2, -3.0, 2.8, -1.2, 0)[k], -L * k / 7]) for k in range(8)]
    front = lambda z: .07 * (z / L)                                                               # 光の先が 0.07 秒で着く
    def life(z, w, e): b = front(z); return tr((0, .001), (max(1e-4, b - .001), .001), (b + .012, 1.5), (b + .06, w), (min(.39, e + .07 * z / L), .001), (.401, .001))     # 出発点の側から消える
    for i, (p, q) in enumerate(zip(P, P[1:])): z = -(p[2] + q[2]) / 2; M.seg(f'core_{i}', p, q, 1.5, white); A[f'core_{i}'] = life(z, .9, .28)
    for i, (p, q) in enumerate(zip(Z, Z[1:])): z = -(p[2] + q[2]) / 2; M.seg(f'wire_{i}', p, q, .8, blue); A[f'wire_{i}'] = life(z, .9, .22)
    for i in range(6):
        k = i + 2 if i < 5 else 9; p = P[k]; s = np.sign(p[0]); q = p + [s * 4.4, (3.4, -2.6, 4.0, -3.0, 2.2, 3.6)[i], -3.2]; r = q + [s * 1.6, (3.0, -2.4, 2.6, -2.8, 3.2, 2.0)[i], -4.6]; z = -p[2]
        for n, a, b, w in (('a', p, q, .9), ('b', q, r, .55)): M.seg(f'fork_{i}{n}', a, b, w, white if n == 'a' else blue); A[f'fork_{i}{n}'] = life(z, .8, .17 if n == 'a' else .13)
    for i in range(5): z = L * (i + .5) / 5; M.seg(f'glow_{i}', (0, 0, -L * i / 5), (0, 0, -L * (i + 1) / 5), 3.4, glow, 95, ext=.05); A[f'glow_{i}'] = life(z, .8, .19)
    for i in range(5): a = 72 * i + 10; z = L * (i + .5) / 5; p = np.array([math.cos(math.radians(a)) * 5.4, math.sin(math.radians(a)) * 5.4, -z]); M.seg(f'line_{i}', p + [0, 0, 7], p - [0, 0, 7], .5, blue, 200, ext=0); A[f'line_{i}'] = life(z, 1, .24)
    def fn(t):
        o = {b: wire(f(t)) for b, f in A.items()}
        for i in range(5): r, p, q = o[f'line_{i}']; o[f'line_{i}'] = (r, np.array([0, 0, -26. * t]), q)
        return o
    M.finish(out, 'rush', .4, fn, tol=.04); return M

FL = [(65, 30, 22), (-115, 38, 25), (150, -16, 20), (-35, 24, 24), (-100, -8, 18)]                 # 斬撃の向き (体の進む向きと同じ), 進む先の上がり具合, 高さ
def flurry(out):
    """前方の空間に残る斬撃。原点 = 斬る中心の床 (足元から前へ 48)。動き flurry の 0.20 秒から流す"""
    M = Fx('thunder_flurry', 256, 256); X = []; C = []
    for j, (az, up, y) in enumerate(FL):
        R = rot((0, -az, 0)) @ rot((up, 0, 0)) @ rot((0, 0, 35 if j % 2 else -35)); M.bone(f'cut_{j}', 'root', (0, y, 0), euler(R)); wd = (.35, .75, 1, .8, .4)
        for k in range(5):                                                                        # 進む向き (-Z) に細長い、わずかに反った光の筋
            z0, z1 = 36 - 14.4 * k, 36 - 14.4 * (k + 1); bow = lambda z: 5.5 * (1 - (z / 36) ** 2) - 3; m = (bow(z0) + bow(z1)) / 2; o = np.array([m, y, (z0 + z1) / 2]); r = (0, math.degrees(math.atan2(bow(z0) - bow(z1), z0 - z1)), 0); w = wd[k]
            M.bone(f'cut_{j}_{k}', f'cut_{j}', o, r); M.C(f'cut_{j}_{k}', f'c_cut_{j}_{k}', o - [1.5 * w, .45, 7.6], o + [1.5 * w, .45, 7.6], lambda q: white(q) if abs(q.x - (M.cubes[q.n]['a'][0] + M.cubes[q.n]['z'][0]) / 2) < .8 else blue(q)); X.append((f'cut_{j}_{k}', j, k))
        M.bone(f'haze_{j}', f'cut_{j}', (0, y, 0)); M.C(f'haze_{j}', f'c_haze_{j}', (-4.6, y - .15, -30), (4.6, y + .15, 30), lambda q: None if abs(q.x) > 4.6 * (1 - (q.z / 31) ** 2) else glow(q), mirror_of=next((i for i, c in enumerate(M.cubes) if c['name'] == 'c_haze_0'), None)); M.cubes[-1]['alpha'] = 110; X.append((f'haze_{j}', j, 9))
    M.bone('pole', 'root', (0, 0, 0)); PP = [(1.5, 58, -1), (-2.6, 44, 1.6), (2.4, 30, -1.8), (-1.8, 15, 1), (0, 0, 0)]
    for k, (p, q) in enumerate(zip(PP, PP[1:])): M.seg(f'pole_{k}', p, q, 2.2, white, parent='pole')         # とどめの落雷
    for k in range(6): p, q = hz(60 * k + 10, 3, .5), hz(60 * k + 10 + (16 if k % 2 else -16), 20 + 5 * (k % 2), .5); M.seg(f'floor_{k}', p, q, 1.3, white if k % 2 else blue, h=.6); C.append(k)
    HIT, BOOM = .78, .98                                                                          # とどめ (動きの 0.98 秒) と、残った斬撃がはじける時 (1.18 秒)
    def fn(t):
        o = {}
        for n, j, k in X:
            b = .12 * j; g = b + .012 * (k if k < 9 else 3); f = tr((0, .001), (g + .001, .001), (g + .018, 1.7 if k < 9 else 1.2), (g + .09, .55), (max(g + .1, BOOM - .05), .4), (BOOM, 2.4), (BOOM + .07, 1.2), (BOOM + .17, .001), (1.2, .001))(t); on = 1 if f > .002 else .001
            o[n] = (None, None, np.array([f, on * (1 + max(0, f - 1) * .8), on]))
        for j in range(len(FL)): d = max(0, t - BOOM); o[f'cut_{j}'] = (None, np.array([0, 1, 0]) * 14 * d * (1 if j % 2 else -.4), np.ones(3) * (1 + .9 * d))
        for k in range(4): b = HIT - .03 + .007 * k; o[f'pole_{k}'] = wire(tr((0, .001), (b, .001), (b + .012, 1.9), (HIT + .08, .9), (HIT + .19, .001), (1.2, .001))(t))
        for k in C: f = tr((0, .001), (HIT, .001), (HIT + .03, 1.5), (HIT + .16, .8), (HIT + .3, .001), (1.2, .001))(t); o[f'floor_{k}'] = (None, hz(60 * k + 10, 22 * max(0, t - HIT)), np.array([f, f, 1 if f > .002 else .001]))
        return o
    M.finish(out, 'flurry', 1.2, fn, tol=.03); return M
if __name__ == '__main__':
    for n, f in dict(trail=trail, burst=burst, arc=arc, aura=aura, rush=rush, flurry=flurry).items():
        if not sys.argv[2:] or n in sys.argv[2:]: f(sys.argv[1])
