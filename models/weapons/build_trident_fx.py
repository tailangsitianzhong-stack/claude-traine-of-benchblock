"""ポセイドンの三叉槍の演出用モデル4つ (突きの水槍・投げた槍を包む渦・突進の水の渦・着弾のしぶき)。使い方: python3 build_trident_fx.py 出力フォルダ [名前...]"""
import sys
from fxkit import *
RP = [H(h) for h in ('#082a55', '#1563a8', '#2fa8dc', '#6fe3f2', '#c6fbff', '#ffffff')]
def ramp(v): v = max(0, min(4.999, v)); i = int(v); return mix(RP[i], RP[i + 1], v - i)
nz = lambda q, k=0: rnd(q.i, q.j, q.n, k) - .5
hot = lambda q: ramp(4.4 + nz(q) * .9)
def wat(v): return lambda q: ramp(v + (rnd(q.i, q.j // 3, q.n, 2) - .5) * 1.3 + nz(q) * .4 - .35)          # 流れの筋が入った水
sin = lambda x: math.sin(2 * math.pi * x); Z0 = np.zeros(3)
ang = lambda a, r=1.: np.array([math.cos(math.radians(a)) * r, math.sin(math.radians(a)) * r, 0])
class Wx(Fx):
    def rib(self, name, p, q, w, h, paint, alpha=255, out=(0, 0, 1), parent='root', ext=.3):
        """p から q への平たい帯。out: 薄い面が向く方向"""
        p, q = np.array(p, float), np.array(q, float); L = np.linalg.norm(q - p) + 2 * ext; c = (p + q) / 2; d = unit(q - p); o = np.array(out, float); y = unit(o - (o @ d) * d); R = np.stack([np.cross(y, d), y, d], 1)
        self.bone(name, parent, c, euler(R)); self.C(name, 'c_' + name, c - [w / 2, h / 2, L / 2], c + [w / 2, h / 2, L / 2], paint); self.cubes[-1]['alpha'] = alpha
    def helix(self, name, n, z0, z1, r0, r1, a0, turn, w, paint, alpha, parent, h=.5):
        """z 軸のまわりの円錐らせん (n 節)。戻り値: [(ボーン, 0..1 の位置)]"""
        P = [ang(a0 + turn * k / n, r0 + (r1 - r0) * (k / n)) + [0, 0, z0 + (z1 - z0) * k / n] for k in range(n + 1)]; out = []
        for k, (a, b) in enumerate(zip(P, P[1:])): u = (k + .5) / n; m = (a + b) / 2; self.rib(f'{name}_{k}', a, b, w(u), h, paint(u), int(alpha(u)), (m[0], m[1], 0), parent); out.append((f'{name}_{k}', u))
        return out
    def bolt(self, name, P, w, parent='root'):
        for k, (a, b) in enumerate(zip(P, P[1:])): self.seg(f'{name}_{k}', a, b, w, hot, parent=parent)
        return [(f'{name}_{k}', (k + .5) / (len(P) - 1)) for k in range(len(P) - 1)]
S1 = lambda s: (None, None, np.ones(3) * s)
flick = lambda t, L, k: 1. if int(t / L * 8 + k * 3) % 4 < 2 else .02                                # 稲妻の明滅 (1周期で8こま)

def pierce(out):
    """突き。原点 = 当たる瞬間の槍の先、-Z が突く向き"""
    M = Wx('trident_pierce', 256, 256)
    for k, (w, h) in enumerate(((1.5, 1.5),)): M.seg('core', (0, 0, 10), (0, 0, -18), w, hot, ext=0)
    M.seg('point', (0, 0, -17), (0, 0, -27), .7, hot, ext=0)
    B = [M.bolt(f'bolt{j}', [ang(120 * j + 90 + (25 if k % 2 else -20), r) + [0, 0, z] for k, (z, r) in enumerate(((2, 1.5), (-5, 4.2), (-11, 2.6), (-18, 4.6), (-24, 1.6)))], .55) for j in range(3)]
    for j in range(3): M.rib(f'side_{j}', ang(120 * j + 30, 3.4) + [0, 0, 12], ang(120 * j + 30, 1.6) + [0, 0, -20], 1.6, .5, wat(3.6), 220, ang(120 * j + 30))
    for a, r, z, w in (('in', 5., -10, 1.5), ('out', 8.5, 1, 2.2)):
        for k in range(8): M.rib(f'{a}_{k}', ang(45 * k - 22, r) + [0, 0, z], ang(45 * k + 22, r) + [0, 0, z + 1.4], w, .6, wat(3.2 if a == 'in' else 2.6), 210 if a == 'in' else 175, ang(45 * k))
    G = [f'glow_{k}' for k in range(3)]
    for n, a, b, w in zip(G, (14, 3, -9), (4, -8, -20), (4.6, 3.6, 2.4)): M.rib(n, (0, 0, a), (0, 0, b), w, w, wat(2.6), 95, (1, 1, 0))
    def fn(t):
        s = tr((0, .7), (.03, 1.15), (.10, .8), (.25, .02))(t); l = tr((0, .35), (.045, 1), (.25, 1.05))(t); o = dict(core=(None, np.array([0, 0, 8 * (1 - l) - 16 * t]), np.array([s, s, l])), point=(None, np.array([0, 0, 25 * (1 - l) - 16 * t]), np.array([s, s, l])), **{n: (None, np.array([0, 0, (1 - l) * (3 + 11 * k)]), np.array([s, s, l])) for k, n in enumerate(G)})
        for j in range(3):
            o[f'side_{j}'] = (None, ang(120 * j + 30, 14 * t), np.array([s, s, l]))
            for n, u in B[j]: f = tr((0, .02), (.02 + .03 * u, .02), (.03 + .03 * u, 1.3), (.13 + .03 * u, 1), (.2, .02), (.251, .02))(t); o[n] = (None, None, np.array([f, f, 1 if f > .05 else .02]))
        for a, r, b, e in (('in', 5., .0, 3.5), ('out', 8.5, .02, 7.5)):                              # 輪が広がりながら後ろへ流れる
            u = max(0, t - b) / (.25 - b); g = tr((0, .3), (b + .03, .8), (.25, 1.6))(t); f = 0 if t < b else max(0, 1 - u ** 1.6)
            for k in range(8): o[f'{a}_{k}'] = (None, ang(45 * k, r * (g - 1)) + [0, 0, e * u], np.array([max(.02, f), max(.02, f), g if f > .02 else .02]))
        return o
    M.finish(out, 'flash', .25, fn, tol=.02); return M

def flight(out):
    """投げた槍を包む渦。原点 = 槍の握り、-Z が飛ぶ向き。槍の先は z = -28.4"""
    M = Wx('trident_flight', 256, 256); M.bone('spin', 'root', (0, 0, 0)); M.bone('spark', 'root', (0, 0, 0))
    B = M.bolt('bolt_a', [ang(a, r) + [0, 0, z] for a, r, z in ((80, 2, -30), (120, 7.5, -21), (60, 6, -12), (110, 5, -3), (70, 3, 8))], .5, 'spark') + M.bolt('bolt_b', [ang(a, r) + [0, 0, z] for a, r, z in ((260, 2, -30), (300, 7.5, -20), (240, 6, -11), (290, 5, -2), (250, 3, 9))], .5, 'spark')
    H2 = []
    for j in range(2): H2 += M.helix(f'coil{j}', 11, -33, 40, 1.2, 8.6, 180 * j, 560, lambda u: .9 + 1.7 * math.sin(math.pi * min(1, u * 1.15)) , lambda u: wat(4.3 - 2.0 * u), lambda u: 240 - 150 * u, 'spin')
    for j in range(4): M.rib(f'bow_{j}', ang(90 * j + 45, .4) + [0, 0, -36], ang(90 * j + 45, 6.4) + [0, 0, -23], 3.0, .5, wat(3.7), 170, ang(90 * j + 45), 'spin')
    D = [f'drop_{k}' for k in range(4)]
    for k, n in enumerate(D): p = ang(90 * k + 20, 6) + [0, 0, 14]; M.bone(n, 'root', p); M.C(n, 'c_' + n, p - .7, p + .7, hot)
    def fly(t):
        L = .4; u = t / L; o = dict(spin=(rot((0, 0, -180 * u)), None, None))
        for k, (n, v) in enumerate(B): f = flick(min(t, L - 1e-6) if t < L - 1e-6 else 0, L, k // 4 * 2 + k % 4); o[n] = (None, None, np.array([f, f, 1 if f > .5 else .02]))
        for n, v in H2: w = 1 + .16 * sin(u * 1 - v * 2); o[n] = (None, None, np.array([w, 1, 1]))
        for k, n in enumerate(D): v = (u + k / 4) % 1; o[n] = (None, ang(90 * k + 20, 4 * v) + [0, 0, 26 * v], np.ones(3) * max(.02, min(1, v * 8) * (1 - v)))
        return o
    def fade(t):
        o = fly(t); u = t / .2
        for n, v in H2: r, p, q = o[n]; s = max(.02, 1 - max(0, u * 1.7 - .7 * (1 - v))); o[n] = (r, p, q * s)
        for n, v in B: r, p, q = o[n]; o[n] = (r, p, q * max(.02, 1 - 2 * u))
        for j in range(4): o[f'bow_{j}'] = (None, None, np.ones(3) * max(.02, 1 - 1.5 * u))
        for n in D: r, p, q = o[n]; o[n] = (r, p, q * max(.02, 1 - u))
        return o
    M.finish(out, 'fly', .4, fly, loop=True, tol=.03, more=[('fade', .2, fade, .03)]); return M

def rush(out):
    """突進を包む水の渦。原点 = 体の中心 (足元から 1 マス上)、-Z が進む向き。先は z = -52"""
    M = Wx('trident_rush', 256, 256); M.bone('spin', 'root', (0, 0, 0)); X = []; B = []
    for j in range(2): B += M.bolt(f'bolt{j}', [ang(180 * j + a, r) + [0, 0, z] for a, r, z in ((90, 3, -48), (120, 9, -36), (75, 11, -24), (115, 16, -10))], .7)
    for j in range(3): X += M.helix(f'coil{j}', 9, -54, 26, .8, 24, 120 * j, 270, lambda u: .9 + 3.4 * math.sin(math.pi * min(1, .1 + u * 1.5)), lambda u: wat(4.4 - 2.2 * u), lambda u: 240 - 190 * min(1, u * 1.15), 'spin', .5)
    T = [f'wake_{k}' for k in range(6)]
    for k, n in enumerate(T): M.rib(n, ang(60 * k + 30, 16) + [0, 0, 4], ang(60 * k + 30, 17) + [0, 0, 24], 1.3, .6, wat(3.5), 150, ang(60 * k + 30))
    def go(t):
        L = .3; u = t / L; o = dict(spin=(rot((0, 0, -120 * u)), None, None))
        for k, (n, v) in enumerate(B): f = flick(t if t < L - 1e-6 else 0, L, k // 3 * 2 + k % 3); o[n] = (None, None, np.array([f, f, 1 if f > .5 else .02]))
        for n, v in X: w = 1 + .14 * sin(u - v * 2); o[n] = (None, None, np.array([w, 1, 1]))
        for k, n in enumerate(T): v = (u + (k * .5) % 1 + k // 2 / 6) % 1; f = max(.02, math.sin(math.pi * v)); o[n] = (None, np.array([0, 0, 30 * v - 18]), np.array([f, f, f if v in (0, 1) else max(.05, f)]))
        return o
    def fade(t):                                                                                  # 渦がほどけて外へ広がる
        o = go(t); u = t / .2
        for n, v in X: r, p, q = o[n]; b = M.bones[n]['origin']; o[n] = (r, np.array([b[0], b[1], 0]) * .5 * u + [0, 0, 6 * u], q * max(.02, 1 - u ** 1.3))
        for n in [x[0] for x in B] + T: r, p, q = o[n]; o[n] = (r, p, q * max(.02, 1 - 1.6 * u))
        return o
    M.finish(out, 'rush', .3, go, loop=True, tol=.03, more=[('fade', .2, fade, .03)]); return M

def burst(out):
    """着弾のしぶきと雷。原点 = 当たった所 (地面ならその面)、+Y が上"""
    M = Wx('trident_burst', 256, 256); M.bone('star', 'root', (0, 0, 0)); M.C('star', 'c_star', (-3, -3, -3), (3, 3, 3), hot); B = []
    for j in range(4): a = 90 * j + 20; B += M.bolt(f'bolt{j}', [(math.cos(math.radians(a + d)) * r, y, math.sin(math.radians(a + d)) * r) for d, r, y in ((0, 2, 2), (16, 11, 8), (-10, 19, 5), (6, 28, 12))], .8)
    P = []
    for k in range(8):                                                                            # 外へ開く水柱
        a = math.radians(45 * k + 8); d = np.array([math.cos(a), 0, math.sin(a)]); h = (20, 13, 16)[k % 3]; p = d * 5; q = d * (5 + h * .5) + [0, h, 0]; n = f'jet_{k}'; M.bone(n, 'root', p); m = p + (q - p) * .62; M.rib(n + '_b', p, m, 5.6, 1.3, wat(3.1 - .3 * (k % 3)), 215, d, n); M.rib(n + '_t', m, q + (q - m) * .25, 3.0, 1.0, wat(4.0 - .3 * (k % 3)), 215, d, n); P.append((n, k, d))
    M.bone('col', 'root', (0, 0, 0))
    for k, (a, b, w) in enumerate(((0, 10, 5.4), (9, 19, 3.8), (18, 29, 2.0))): M.rib(f'col_{k}', (0, a, 0), (0, b, 0), w, w, wat(3.4 + .5 * k), 205, (1, 0, 1), 'col')
    for k in range(8): a = math.radians(45 * k); M.rib(f'ring_{k}', (math.cos(a - .4) * 13, 1, math.sin(a - .4) * 13), (math.cos(a + .4) * 13, 1, math.sin(a + .4) * 13), 2.6, 1.2, wat(2.8), 175, (math.cos(a) * .4, 1, math.sin(a) * .4))
    def fn(t):
        o = dict(star=(rot((0, 260 * t, 45)), None, np.ones(3) * tr((0, .8), (.04, 1.7), (.12, .7), (.2, .02), (.5, .02))(t)))
        for i, (n, u) in enumerate(B): b = .01 + .04 * u; f = tr((0, .02), (b, .02), (b + .015, 1.4), (b + .07, .9), (b + .085, .05), (b + .10, 1.1), (.26, .02), (.5, .02))(t); o[n] = (None, None, np.array([f, f, 1 if f > .06 else .02]))
        for n, k, d in P: b = .012 * (k % 3); y = tr((0, .05), (b + .001, .05), (b + .07, .85), (b + .15, 1.08), (.32, .75), (.48, .03), (.5, .03))(t); w = tr((0, .6), (.12, 1), (.35, .8), (.5, .05))(t); g = tr((0, 0), (.15, 5), (.5, 10))(t); o[n] = (None, d * g, np.array([w, y, w])); 
        y = tr((0, .1), (.06, 1), (.13, 1.25), (.30, .4), (.38, .02), (.5, .02))(t); w = tr((0, .8), (.06, 1.1), (.2, .7), (.36, .05), (.5, .02))(t); o['col'] = (None, None, np.array([w, y, w]))
        g = tr((0, .3), (.1, 1.15), (.3, 1.75), (.5, 1.95))(t); f = tr((0, .6), (.08, 1.2), (.25, .7), (.45, .03), (.5, .03))(t)
        for k in range(8): a = math.radians(45 * k); o[f'ring_{k}'] = (None, np.array([math.cos(a), 0, math.sin(a)]) * 13 * (g - 1), np.array([f, f, g if f > .04 else .02]))
        return o
    M.finish(out, 'burst', .5, fn, tol=.03); return M
if __name__ == '__main__':
    for n, f in dict(pierce=pierce, flight=flight, rush=rush, burst=burst).items():
        if not sys.argv[2:] or n in sys.argv[2:]: f(sys.argv[1])
