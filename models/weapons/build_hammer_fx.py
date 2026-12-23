"""虹晶の大槌の演出用モデル5つ (横殴りの軌跡・床から突き出す結晶・飛ぶ槌を包む輪・溜め・衝撃波)。使い方: python3 build_hammer_fx.py 出力フォルダ [名前...]"""
import sys
from build_trident_fx import *
IC = [H(h) for h in ('#1c2f86', '#2b5fc6', '#3a97e2', '#66cbf3', '#a9effc', '#ffffff')]; VI = [H(h) for h in ('#2e1566', '#5427a4', '#8040d0', '#ac66ea', '#d79bfa', '#fdf0ff')]
def rp(P, v): v = max(0, min(4.999, v)); i = int(v); return mix(P[i], P[i + 1], v - i)
def cut(P, v): return lambda q: rp(P, v + (rnd((q.i + q.j) // 3, (q.i - q.j) // 3, q.n, 2) - .5) * 1.5 + nz(q) * .4 + (.9 if q.i in (0, q.w - 1) else 0))      # 斜めの切子と明るい縁
white = lambda q: rp(IC, 4.7 + nz(q) * .5)
S3 = lambda s: (None, None, np.ones(3) * max(.02, s)); hz = lambda a, r=1., y=0.: np.array([math.sin(math.radians(a)) * r, y, -math.cos(math.radians(a)) * r])      # 方位: 0=前, +=左 (+X)
class Hx(Wx):
    def crystal(self, n, p, d, L, w, P, v, parent='root', alpha=255):
        """p から d の向きへ伸びる結晶 (胴と先の2部品)。ボーン n の z を拡大すると伸びる"""
        p, d = np.array(p, float), unit(np.array(d, float)); y = unit(np.cross(d, [1, 0, 0]) if abs(d[0]) < .9 else np.cross(d, [0, 1, 0])); R = np.stack([np.cross(y, d), y, d], 1); self.bone(n, parent, p, euler(R @ rot((0, 0, 45 * (len(self.bones) % 2)))))
        for s, a, b, k, e in (('b', 0, .72, w, 0), ('t', .72, 1, w * .56, 1.3)): self.C(n, f'c_{n}_{s}', p + [-k / 2, -k / 2, a * L], p + [k / 2, k / 2, b * L], cut(P, v + e)); self.cubes[-1]['alpha'] = alpha

def sweep(out):
    """横殴りの軌跡。原点 = 体の中心の足元から槌の高さ。右 (-X) から前 (-Z) を通って左 (+X) へ"""
    M = Hx('hammer_sweep', 256, 256); N = 11; A = lambda u: -78 + 176 * u; R = []
    for n, r, w, P, v, al in (('edge', 34, 2.0, IC, 4.4, 255), ('ice', 29.5, 7.5, IC, 2.8, 190), ('dusk', 22.5, 7, VI, 2.3, 130)):
        for k in range(N): a, b = A(k / N), A((k + 1) / N); s = .35 + .65 * math.sin(math.pi * (.12 + .8 * (k + .5) / N)); M.rib(f'{n}_{k}', hz(a, r), hz(b, r), w * s, 1.4 if n == 'edge' else .8, white if n == 'edge' else cut(P, v), al, (0, 1, 0)); R.append((f'{n}_{k}', (k + .5) / N, dict(edge=0, ice=.012, dusk=.03)[n]))
    C = []
    for k in range(7): u = (k + .7) / 7.2; a = A(u); n = f'chip_{k}'; M.bone(n, 'root', hz(a, 32), (0, 0, 0)); p = hz(a, 32); s = (1.6, 1.1, 2.0)[k % 3]; M.C(n, 'c_' + n, p - s / 2, p + s / 2, cut(VI if k % 2 else IC, 3.8)); C.append((n, u, a, k))
    def fn(t):
        o = {}
        for n, u, d in R: b = .10 * u + d; f = tr((0, .02), (b + 1e-4, .02), (b + .02, 1.15), (b + .07, .9), (b + .16, .02), (.36, .02))(t); o[n] = (None, None, np.array([f, 1 if f > .03 else .02, 1 if f > .03 else .02]))
        for n, u, a, k in C: b = .10 * u; q = max(0, t - b); o[n] = (rot((300 * q, 500 * q, 0)), hz(a + 60, 55 * q) + hz(a, 30 * q) + [0, (26 - 9 * (k % 3)) * q - 60 * q * q, 0], np.ones(3) * tr((0, .02), (b + 1e-4, .02), (b + .02, 1.2), (.24, .9), (.35, .02), (.36, .02))(t))
        return o
    M.finish(out, 'flash', .36, fn, tol=.03); return M

def quake(out):
    """叩きつけ。原点 = 打った所の床。結晶が真ん中から外へ順に突き出し、割れて沈む"""
    M = Hx('hammer_quake', 256, 256); C = []
    M.bone('star', 'root', (0, 1.5, 0)); M.C('star', 'c_star', (-3.5, -2, -3.5), (3.5, 5, 3.5), white)
    for k in range(5): a = 72 * k + 12; M.crystal(f'in_{k}', hz(a, 9, -2), hz(a, .55, 1), (19, 14, 17, 21, 13)[k], 4.6, IC, 2.9 + .3 * (k % 2)); C.append((f'in_{k}', .02 + .006 * k, k))
    for k in range(8): a = 45 * k + 30; M.crystal(f'out_{k}', hz(a, 21 + 2 * (k % 2), -2), hz(a, .95, 1), (13, 9, 15, 10)[k % 4], 3.6, VI, 2.6 + .4 * (k % 2)); C.append((f'out_{k}', .07 + .008 * (k * 3 % 8), k))
    for k in range(8): a = 45 * k; M.rib(f'ring_{k}', hz(a - 23, 14, .7), hz(a + 23, 14, .7), 3.4, 1.0, cut(IC, 3.6), 185, (0, 1, 0))
    D = []
    for k in range(5): n = f'bit_{k}'; p = hz(72 * k + 40, 6, 3); M.bone(n, 'root', p); s = (2.0, 1.3, 1.7)[k % 3]; M.C(n, 'c_' + n, p - s / 2, p + s / 2, cut(VI if k % 2 else IC, 3.7)); D.append((n, k))
    def fn(t):
        o = dict(star=(rot((0, 200 * t, 0)), None, np.ones(3) * tr((0, 1.0), (.035, 1.9), (.10, .7), (.16, .02), (.8, .02))(t)))
        for n, b, k in C: L = tr((0, .02), (b, .02), (b + .05, 1.16), (b + .09, 1), (.48 + .012 * k, .97), (.66 + .012 * k, .02), (.8, .02))(t); w = tr((0, .6), (b, .6), (b + .05, 1), (.48, 1), (.78, .5), (.8, .5))(t); o[n] = (None, None, np.array([w, w, L]) if L > .03 else np.ones(3) * .02)
        g, f = tr((0, .3), (.09, 1.2), (.28, 2.0), (.8, 2.3))(t), tr((0, .8), (.06, 1.2), (.22, .6), (.36, .02), (.8, .02))(t)
        for k in range(8): o[f'ring_{k}'] = (None, hz(45 * k, 14 * (g - 1)), np.array([f, 1 if f > .03 else .02, g if f > .03 else .02]))
        for n, k in D: o[n] = (rot((400 * t, 300 * t, 0)), hz(72 * k + 40, 46 * t) + [0, max(-3, (62 - 8 * (k % 3)) * t - 115 * t * t), 0], np.ones(3) * tr((0, .3), (.04, 1.2), (.40, 1), (.6, .02), (.8, .02))(t))
        return o
    M.finish(out, 'burst', .8, fn, tol=.03); return M

def whirl(out):
    """飛んでいる槌を包む輪。原点 = 槌の回転の中心。水平に寝かせて、上から見て左へ回す"""
    M = Hx('hammer_whirl', 256, 256); M.bone('spin', 'root', (0, 0, 0)); X = []
    for n, r, y, P, v, al, a0, N, st in (('blade0', 23, 0, IC, 4.2, 235, 0, 9, 17), ('blade1', 23, 0, IC, 4.2, 235, 180, 9, 17), ('dusk0', 17.5, 2.4, VI, 3.0, 170, 90, 6, 20), ('dusk1', 17.5, -2.4, VI, 3.0, 170, 270, 6, 20)):
        for k in range(N): u = (k + .5) / N; a = a0 - st * k; M.rib(f'{n}_{k}', hz(a, r, y), hz(a - st, r, y), (4.2 if n[0] == 'b' else 5) * (1 - .85 * u), .8, white if n[0] == 'b' and k < 2 else cut(P, v - 1.6 * u), int(al * (1 - .45 * u)), (0, 1, 0), 'spin'); X.append((f'{n}_{k}', u))
    D = []
    for k in range(6): n = f'chip_{k}'; p = hz(60 * k, 19, (2, -3, 0)[k % 3]); M.bone(n, 'root', p); s = (1.5, 1.0, 1.9)[k % 3]; M.C(n, 'c_' + n, p - s / 2, p + s / 2, cut(VI if k % 2 else IC, 3.9)); D.append((n, k))
    def fly(t):
        u = t / .3; o = dict(spin=(rot((0, -360 * u, 0)), None, None))
        for n, w in X: g = 1 + .15 * sin(2 * u - w); o[n] = (None, None, np.array([g, 1, 1]))
        for n, k in D: v = (u + k * .37) % 1; o[n] = (rot((0, 180 * v, 90 * v)), hz(60 * k + 70, 16 * v) + [0, -5 * v, 0], np.ones(3) * max(.02, min(1, v * 6) * (1 - v) * 1.3))
        return o
    def fade(t):
        o = fly(t); u = t / .2
        for n, w in X: r, p, q = o[n]; b = np.array(M.bones[n]['origin']); s = max(.02, 1 - max(0, u * 1.6 - .6 * (1 - w))); o[n] = (r, b * [.45, 0, .45] * u, q * s)
        for n, k in D: r, p, q = o[n]; o[n] = (r, p, q * max(.02, 1 - u))
        return o
    M.finish(out, 'fly', .3, fly, loop=True, tol=.03, more=[('fade', .2, fade, .03)]); return M

def charge(out):
    """溜め。原点 = 槌の頭の芯。gather: かけらが吸い込まれる / full: 溜まりきって輪が速く回り、結晶が脈打つ"""
    M = Hx('hammer_charge', 256, 256); M.bone('ra', 'root', (0, 0, 0), (24, 0, 14)); M.bone('rb', 'root', (0, 0, 0), (-32, 0, -20)); K = []; Z = []
    for n, r, P, v, N, w, bo in (('ringa', 20, IC, 4.0, 8, 1.7, 'ra'), ('ringb', 24, VI, 3.3, 8, 2.0, 'rb')):
        M.bone(bo + 's', bo, (0, 0, 0))
        for k in range(N): a = 360 / N * k; M.rib(f'{n}_{k}', hz(a, r), hz(a + 360 / N * .74, r), w * (.5 + .5 * (k % 2)), .8, cut(P, v), 225, (0, 1, 0), bo + 's'); Z.append((f'{n}_{k}', k))
    g = 2.39996
    for k in range(12): y = 1 - 2 * (k + .5) / 12; q = math.sqrt(1 - y * y); d = np.array([math.cos(g * k) * q, y, math.sin(g * k) * q]); n = f'in_{k}'; M.crystal(n, d * 13, d, (6, 4.5, 7.5)[k % 3], (1.5, 1.2, 1.9)[k % 3], IC if k % 2 else VI, 3.4 + .4 * (k % 2)); K.append((n, k, d))
    def go(t, full):
        L = .4; u = t / L; o = dict(ras=(rot((0, (-90 if not full else -180) * u, 0)), None, None), rbs=(rot((0, (90 if not full else 180) * u, 0)), None, None))
        for n, k in Z: s = 1 + .2 * sin(u + k / 4) if full else .75 + .15 * sin(u + k / 4); o[n] = (None, None, np.array([s * (1.5 if full else 1), 1, 1]))
        for n, k, d in K:
            v = (u + k * .381966) % 1
            if full: o[n] = (None, d * (1.5 + 1.5 * sin(u + k * .38)), np.array([1.1, 1.1, 1.25 + .35 * sin(u + k * .38)]))
            else: s = max(.02, min(1, v * 5) * min(1, (1 - v) * 4)); o[n] = (None, d * (24 * (1 - v) ** 1.4), np.array([s, s, s * (1.5 - .5 * v)]))
        return o
    M.finish(out, 'gather', .4, lambda t: go(t, False), loop=True, tol=.03, more=[('full', .4, lambda t: go(t, True), .03, True)]); return M

def shock(out):
    """前へ進む衝撃波。原点 = 波の先の真ん中 (足元から 14 上)、-Z が進む向き。弓なりの壁に結晶が生える"""
    M = Hx('hammer_shock', 256, 256); X = []; N = 9; az = lambda k, n=N: -66 + 132 * k / n; Q = lambda a, r: hz(a, r) * [1.22, 1, 1] + [0, 0, r]      # 前へふくらむ弓
    for k in range(N): a, b = az(k), az(k + 1); e = math.cos(math.radians((a + b) / 2 * 1.12)); M.rib(f'edge_{k}', Q(a, 30), Q(b, 30), 1.4 + 1.6 * e, 2.2, white, 255, hz((a + b) / 2)); X.append((f'edge_{k}', (k + .5) / N, 0))
    for s, y in (('up', 1), ('dn', -1)):
        for k in range(N): a, b = az(k), az(k + 1); e = math.cos(math.radians((a + b) / 2 * 1.15)); h = (4 + 15 * e) if y > 0 else 3 + 9 * e; f = hz((a + b) / 2); M.rib(f'{s}_{k}', Q(a, 30) + [0, y * h * .46, 2 + .3 * h], Q(b, 30) + [0, y * h * .46, 2 + .3 * h], h, .9, cut(IC, 2.9 if y > 0 else 2.4), 190, f + [0, y * .62, 0]); X.append((f'{s}_{k}', (k + .5) / N, 1))
    C = []
    for k in range(5): a = (-46, -24, 0, 24, 46)[k]; n = f'cry_{k}'; e = math.cos(math.radians(a)); M.crystal(n, Q(a, 29) + [0, (3, -3, 4, -3, 3)[k], 1], hz(a * .8) * 1.3 + [0, (.75, -.55, .9, -.55, .75)[k], 0], 11 + 9 * e * (k % 2 == 0), 4.2, VI, 3.0); C.append((n, k))
    for k in range(3): x = (-19, 0, 19)[k]; M.rib(f'line_{k}', (x, (4, -5, 4)[k], 14), (x * 1.12, (4, -5, 4)[k], 42), 1.7, .7, cut(VI, 3.2), 160, (0, 1, 0))
    def wave(t):
        u = t / .3; o = {}
        for n, w, k in X: s = 1 + (.10 if k == 0 else .13) * sin(2 * u - 2 * abs(w - .5)); o[n] = (None, None, np.array([s, s, 1]))
        for n, k in C: s = 1 + .18 * sin(u + k * .4); o[n] = (None, None, np.array([1, 1, s]))
        for k in range(3): v = (u + k * .33) % 1; f = max(.02, math.sin(math.pi * v)); o[f'line_{k}'] = (None, np.array([0, 0, 22 * v - 8]), np.array([f, f, max(.05, f)]))
        return o
    def fade(t):
        o = wave(t); u = t / .25
        for n, w, k in X: r, p, q = o[n]; b = np.array(M.bones[n]['origin']); s = max(.02, 1 - max(0, 1.5 * u - .5 * (1 - 2 * abs(w - .5)))); o[n] = (r, np.array([b[0] * .3, b[1] * .8, 5]) * u, q * [s, s, 1 if s > .03 else .02])
        for n in [c[0] for c in C] + [f'line_{k}' for k in range(3)]: r, p, q = o[n]; o[n] = (r, p, q * max(.02, 1 - 1.3 * u))
        return o
    M.finish(out, 'wave', .3, wave, loop=True, tol=.03, more=[('fade', .25, fade, .03)]); return M
if __name__ == '__main__':
    for n, f in dict(sweep=sweep, quake=quake, whirl=whirl, charge=charge, shock=shock).items():
        if not sys.argv[2:] or n in sys.argv[2:]: f(sys.argv[1])
