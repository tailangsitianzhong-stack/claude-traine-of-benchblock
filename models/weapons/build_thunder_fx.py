"""雷晶の剣の演出用モデル3つ (移動の跡・放電・三日月)。原点 (0,0,0) が置く場所の中心。使い方: python3 build_thunder_fx.py 出力フォルダ"""
import json, math, os, sys
from movekit import *
from bbgen import Model, euler, rnd, mix
H = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)); DK, MN, LT = H('#122a66'), H('#4fa8ff'), H('#f2fdff')
RP = [DK, mix(DK, MN, .55), MN, mix(MN, LT, .5), LT]
def ramp(v): v = max(0, min(3.999, v)); i = int(v); return mix(RP[i], RP[i + 1], v - i)
nz = lambda q, k=0: rnd(q.i, q.j, q.n, k) - .5
white = lambda q: ramp(3.75 + nz(q) * .9)
blue = lambda q: ramp(2.5 + nz(q) * 1.3)
glow = lambda q: ramp(1.75 + (rnd(q.i // 2, q.j, q.n) - .5) * 1.1)
class Fx(Model):
    def __init__(self, name): super().__init__(name, 64, 2); self.bone('root', None, (0, 0, 0))
    def seg(self, name, p, q, w, paint, alpha=255, parent='root', ext=.3, h=None):
        """p から q への稲妻の一節。専用のボーン (z 軸が進む向き) を作るので、拡大縮小で細くできる"""
        p, q = np.array(p, float), np.array(q, float); L = np.linalg.norm(q - p) + ext * w * 2; c = (p + q) / 2; d = unit(q - p); y = unit(np.cross(d, [1, 0, 0]) if abs(d[0]) < .9 else np.cross(d, [0, 1, 0])); x = np.cross(y, d); R = np.stack([x, y, d], 1)
        self.bone(name, parent, c, euler(R)); h = h or w; self.C(name, 'c_' + name, c - [w / 2, h / 2, L / 2], c + [w / 2, h / 2, L / 2], paint); self.cubes[-1]['alpha'] = alpha
    def finish(self, folder, anim, length, fn):
        os.makedirs(folder, exist_ok=True); rig = Rig(self); a, self.curves = bake(rig, anim, length, False, fn, self.uid, tol=(1, .08, .03)); n = self.name; self.save(folder, [a]); os.replace(f'{folder}/{n}_texture.png', f'{folder}/{n}.png'); f = f'{folder}/{n}.bbmodel'; d = json.load(open(f)); d['textures'][0]['name'] = n + '.png'; json.dump(d, open(f, 'w'), ensure_ascii=False)
        P = np.array([[c['a'], c['z']] for c in self.cubes]); W = rig.world({}); X = [rig.boxes(W, [b]) for b in self.bones]; v = np.array([[x[1] - np.abs(x[2]).sum(0), x[1] + np.abs(x[2]).sum(0)] for k in X for x in k]); print(n, '部品', len(self.cubes), '範囲', v[:, 0].min(0).round(1), v[:, 1].max(0).round(1)); assert len(self.cubes) <= 40
tr = lambda *k: (lambda f: lambda t: float(f(t)[0]))(track(*[(a, b, 'lin') for a, b in k]))
thin = lambda s: (None, None, np.array([s, s, 1.]))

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
if __name__ == '__main__': trail(sys.argv[1]), burst(sys.argv[1]), arc(sys.argv[1])
