"""砂王の双剣の演出用モデル7つ (左右の斬撃・X字の斬撃・砂に消える渦・砂煙・飛ぶ刃を包む輪2種)。使い方: python3 build_sand_fx.py 出力フォルダ [名前...]"""
import sys
from build_trident_fx import *
GD = [H(h) for h in ('#7a3c06', '#c27512', '#f2ab2c', '#ffd65e', '#fff2ae', '#ffffff')]; SD = [H(h) for h in ('#5a3d1e', '#8f6838', '#bd9355', '#dcb87a', '#f2dba8', '#fffaf0')]; SO = [H(h) for h in ('#4c3a22', '#7a6140', '#a1845a', '#bfa273', '#d8c092', '#efdfb8')]
def rp(P, v): v = max(0, min(4.999, v)); i = int(v); return mix(P[i], P[i + 1], v - i)
def grain(P, v): return lambda q: rp(P, v + (rnd(q.i // 2, q.j // 3, q.n, 2) - .5) * 1.5 + nz(q) * .9 + (.7 if q.i in (0, q.w - 1) else 0))      # 砂の粒と明るい縁
def puff(P, v): return lambda q: rp(P, v + (rnd(q.i // 3, q.j // 3, q.n, 2) - .5) * 1.6 + nz(q) * .5 + dict(up=.7, down=-.8).get(q.face, 0))
def block(q): return rp(SO, 2.8 + nz(q) * .9 + dict(up=.8, down=-1).get(q.face, 0) + (-.9 if q.i in (0, q.w - 1) or q.j in (0, q.h - 1) else 0))                # 砂岩の小さな立方体
white = lambda q: rp(GD, 4.6 + nz(q) * .6)
hz = lambda a, r=1., y=0.: np.array([math.sin(math.radians(a)) * r, y, -math.cos(math.radians(a)) * r])      # 方位: 0=前, +=左 (+X)
cl = lambda s: np.ones(3) * max(.02, s)
class Sx(Wx):
    def cube(self, n, p, s, paint, parent='root', alpha=255, r=(0, 0, 0)): p, s = np.array(p, float), np.array(s, float) * np.ones(3); self.bone(n, parent, p, r); self.C(n, 'c_' + n, p - s / 2, p + s / 2, paint); self.cubes[-1]['alpha'] = alpha
    def star(self, n, p, s, parent='root'):
        """太陽の星 (十字の2部品)"""
        p = np.array(p, float); self.bone(n, parent, p)
        for k, (a, b) in enumerate(((s, s * .3), (s * .3, s))): d = np.array([a, b, s * .3]); self.C(n, f'c_{n}{k}', p - d / 2, p + d / 2, white)

def slash(out, wind=False):
    """横の斬撃。原点 = 体の中心軸、足元から刃の高さ。sun: 右 (-X) から左へ / wind: 左から右へ。縁がのこぎり状"""
    M = Sx('sand_slash_wind' if wind else 'sand_slash_sun', 256, 256); m = -1 if wind else 1; N = 10; A = lambda u: m * (-84 + 172 * u); R = []; P = SD if wind else GD
    for n, r, w, pt, al in (('edge', 33, 1.8, white if not wind else grain(SD, 4.3), 255), ('band', 29, 6.5, grain(P, 3.0), 200), ('tail', 23.4, 5.5, grain(SD if not wind else SO, 2.2), 125)):
        for k in range(N):
            s = .3 + .7 * math.sin(math.pi * (.10 + .82 * (k + .5) / N)); j = (1.6 if k % 2 else -1.4) if wind and n == 'edge' else 0; w2 = (3.4 if wind and n == 'edge' else w) * s
            M.rib(f'{n}_{k}', hz(A(k / N), r + j), hz(A((k + 1) / N), r + j), w2, 1.3 if n == 'edge' else .7, pt, al, (0, 1, 0)); R.append((f'{n}_{k}', (k + .5) / N, dict(edge=0, band=.010, tail=.026)[n]))
    C = []
    for k in range(6 if wind else 4):
        u = (k + .8) / (6.6 if wind else 4.6); a = A(u); n = f'bit_{k}'; p = hz(a, 31, (1, -1.5, .5)[k % 3]); C.append((n, u, a, k)); M.cube(n, p, (1.7, 1.2, 2.1)[k % 3], block) if wind else M.star(n, p, (4.2, 3.2, 5)[k % 3])
    def fn(t):
        o = {}
        for n, u, d in R: b = .065 * u + d; f = tr((0, .02), (b + 1e-4, .02), (b + .015, 1.15), (b + .05, .85), (b + .115, .02), (.24, .02))(t); o[n] = (None, None, np.array([f, 1 if f > .03 else .02, 1 if f > .03 else .02]))
        for n, u, a, k in C: b = .065 * u; q = max(0, t - b); o[n] = (rot((300 * q, 500 * q, 0)) if wind else rot((0, 0, 400 * q)), hz(a + m * 60, 50 * q) + hz(a, 34 * q) + [0, (20 - 8 * (k % 3)) * q - 60 * q * q, 0], cl(tr((0, .02), (b + 1e-4, .02), (b + .02, 1.2), (.16, .9), (.235, .02), (.24, .02))(t)))
        return o
    M.finish(out, 'flash', .24, fn, tol=.03); return M

def cross(out):
    """X 字の斬撃。原点 = 当たる所、面は -Z を向く。金の筋が右上から、砂の筋が左上から、同時に斬り下ろす"""
    M = Sx('sand_cross', 256, 256); X = []; N = 7
    for s, nm, P in ((1, 'sun', GD), (-1, 'wind', SD)):
        d = unit(np.array([s * 1., -1., 0])); e = np.array([s * 1., 1., 0]) / math.sqrt(2); pt = lambda u: d * (u * 29) + e * (5.5 * (1 - u * u) - 2.5) + [0, 0, -7 * (1 - u * u)]
        for n, off, w, pn, al in (('edge', 0, 2.3, white, 255), ('band', -3.0, 5.2, grain(P, 3.0), 190)):
            for k in range(N): a, b = -1 + 2 * k / N, -1 + 2 * (k + 1) / N; c = (a + b) / 2; M.rib(f'{nm}_{n}_{k}', pt(a) + e * off * (1 - c * c), pt(b) + e * off * (1 - c * c), w * (1 - .8 * c * c), 1.2 if n == 'edge' else .8, pn, al, (0, 0, 1)); X.append((f'{nm}_{n}_{k}', (k + .5) / N, .012 if n == 'band' else 0))
    M.star('core', (0, 0, -9), 11); C = []
    for k in range(10): a = 36 * k + 14; M.cube(f'bit_{k}', ang(a, 7) + [0, 0, -6], (1.9, 1.3, 2.4)[k % 3], block if k % 2 else white); C.append((f'bit_{k}', a, k))
    def fn(t):
        o = {}
        for n, u, d in X: b = .05 * u + d; f = tr((0, .02), (b + 1e-4, .02), (b + .015, 1.25), (b + .07, .9), (b + .20, .02), (.36, .02))(t); o[n] = (None, None, np.array([f, 1 if f > .03 else .02, 1 if f > .03 else .02]))
        o['core'] = (rot((0, 0, 260 * t)), None, cl(tr((0, .02), (.025, .02), (.05, 1.35), (.12, .7), (.22, .02), (.36, .02))(t)))
        for n, a, k in C: q = max(0, t - .03); o[n] = (rot((400 * q, 500 * q, 0)), ang(a, (95 + 25 * (k % 3)) * q * (1 - 1.1 * q)) + [0, -45 * q * q, -30 * q], cl(tr((0, .02), (.03, .02), (.05, 1.2), (.2, .9), (.35, .02), (.36, .02))(t)))
        return o
    M.finish(out, 'flash', .36, fn, tol=.03); return M

def veil(out):
    """砂になって消える / 砂から現れる渦。原点 = 足元。vanish: 体を巻いて崩れ落ちる / appear: 床から巻き上がってほどける"""
    M = Sx('sand_veil', 256, 256); M.bone('spin', 'root', (0, 0, 0)); M.bone('spin2', 'root', (0, 0, 0)); X = []
    for h, (n, a0, P, v, al, par) in enumerate((('gold', 0, GD, 3.0, 215, 'spin'), ('sand', 120, SD, 3.0, 215, 'spin'), ('dusk', 240, SO, 2.6, 170, 'spin2'))):
        for k in range(8): q = lambda j: hz(a0 + 44 * j, 9.5 + 3.2 * math.sin(math.pi * j / 8) + (2 if h == 2 else 0), 1.5 + 4.1 * j); a, b = q(k), q(k + 1); c = (a + b) / 2; M.rib(f'{n}_{k}', a, b, 5.6 - .32 * k, .8, grain(P, v), al, (c[0], 0, c[2]), par); X.append((f'{n}_{k}', (k + .5) / 8, h))
    F = []; C = []
    for k in range(6): a = 60 * k; M.rib(f'foot_{k}', hz(a - 31, 13, .8), hz(a + 31, 13, .8), 4.6, 1, grain(SD, 3.2), 190, (0, 1, 0)); F.append((f'foot_{k}', a))
    for k in range(10): a = 36 * k * 3; M.cube(f'bit_{k}', hz(a, 9, 4 + 2.8 * k), (1.8, 1.2, 2.3)[k % 3], block if k % 3 else white); C.append((f'bit_{k}', a, k))
    def go(t, L, ap):
        u = t / L; o = dict(spin=(rot((0, -420 * u, 0)), None, None), spin2=(rot((0, -300 * u, 0)), None, None))
        for n, w, h in X:
            b0 = np.array(M.bones[n]['origin'])
            if ap: b = .30 * w; f = tr((0, .02), (b * L + 1e-4, .02), ((b + .12) * L, 1.1), ((b + .30) * L, .9), ((b + .62) * L, .02), (L * 1.01, .02))(t); g = 1 + .9 * max(0, u - b)
            else: b = .34 * (1 - w); f = tr((0, .55), (.10 * L, 1.15), ((b + .28) * L, 1), ((b + .60) * L, .02), (L * 1.01, .02))(t); g = 1 + .5 * max(0, u - b)
            o[n] = (None, b0 * [g - 1, 0, g - 1] + [0, -b0[1] * .55 * max(0, u - b) if not ap else 0, 0], np.array([f, 1 if f > .03 else .02, min(1.6, g) if f > .03 else .02]))
        for n, a in F: f = tr((0, .3), (.15 * L, 1.1), (.5 * L, .8), (.95 * L, .02), (L, .02))(t); g = .7 + 1.1 * (1 - (1 - u) ** 2); o[n] = (None, hz(a, 13 * (g - 1)), np.array([f, 1 if f > .03 else .02, g if f > .03 else .02]))
        for n, a, k in C: v = u; y = 4 + 2.8 * k; o[n] = (rot((300 * v, 420 * v, 0)), hz(a - 170 * v, 9 + 16 * v) - hz(a, 9) + [0, (-(y - 1) * v * v if not ap else 10 * v - 6 * v * v), 0], cl(tr((0, .02), (.12 * L, 1.1), (.6 * L, .9), (.96 * L, .02), (L, .02))(t)))
        return o
    M.finish(out, 'vanish', .45, lambda t: go(t, .45, False), tol=.03, more=[('appear', .35, lambda t: go(t, .35, True), .03)]); return M

def storm(out):
    """砂煙。原点 = 足元。burst: 巻き上がって広がる -> drift: 渦を巻いて漂う (繰り返し) -> fade: 散って消える"""
    M = Sx('sand_storm', 256, 256); U = []; X = []; C = []; LAY = (('low', 11, 37, 8, 13.5, SD, 2.9), ('mid', 8, 25, 21, 12.5, SD, 3.3), ('top', 5, 12, 32, 11, SO, 3.4)); TN = dict(low=1, mid=1, top=2, wind=2)
    for b in TN: M.bone(b, 'root', (0, 0, 0))
    for h, (b, n, r, y, s0, P, v) in enumerate(LAY):
        for k in range(n): a = 360 / n * (k + .5 * (h % 2)) + 9 * math.sin(5 * k); d = (0, 5, -4, 2)[k % 4]; s = s0 * (1, .78, 1.12, .88, .7)[k % 5]; M.cube(f'{b}_{k}', hz(a, r + d, y + (0, 3, -2.5, 4)[(k * 3) % 4] * (.7 if h == 0 else 1)), (s, s * .85, s), puff(P, v - .5 * (k % 2) + .3 * (k % 3 == 0)), b, (170, 135, 190, 150)[k % 4], (25 * math.sin(3 * k), 47 * k % 90, 25 * math.cos(2 * k))); U.append((f'{b}_{k}', a, k))
    for h, (a0, y, r, P, v) in enumerate(((0, 5, 49, SD, 3.4), (180, 17, 43, GD, 2.9))):
        for k in range(5): q = lambda j: hz(a0 - 27 * j, r - 1.8 * j, y + 2 * j); M.rib(f'wind{h}_{k}', q(k), q(k + 1), 6.4 * (1 - .13 * k), .9, grain(P, v), 215 - 16 * k, (0, 1, 0), 'wind'); X.append((f'wind{h}_{k}', k, h))
    for k in range(6): a = 60 * k + 20; M.cube(f'bit_{k}', hz(a, 45 - 4 * (k % 3), 8 + 6 * (k % 4)), (2.8, 1.9, 3.6)[k % 3], block, 'wind'); C.append((f'bit_{k}', a, k))
    org = lambda n: np.array(M.bones[n]['origin'], float); L0 = 2.4
    def drift(t):
        u = t / L0; o = {b: (rot((0, -360 * n * u, 0)), None, None) for b, n in TN.items()}
        for n, a, k in U: w = 2 * math.pi * (u + k * .381966); o[n] = (None, hz(a, 2.4 * math.sin(w)) + [0, 1.8 * math.cos(w + k), 0], np.ones(3) * (1 + .12 * math.sin(2 * w)))
        for n, k, h in X: o[n] = (None, None, np.array([1 + .16 * math.sin(2 * math.pi * (u * 2 - k / 5 + h / 2)), 1, 1]))
        for n, a, k in C: o[n] = (rot((360 * u, 0, 360 * u)), np.array([0, 3 * math.sin(2 * math.pi * (u + k * .37)), 0]), None)
        return o
    def burst(t):
        u = t / .5; e = 1 - (1 - u) ** 3; o = drift(0)
        for b, n in TN.items(): o[b] = (rot((0, (170 + 60 * n) * (1 - e), 0)), None, None)
        for n, a, k in U: R, p, s = o[n]; f = min(1, max(.02, (u - .02 * (k % 6)) * 3.4)); f += .25 * math.sin(math.pi * min(1, u * 1.1)) * (f > .5) * (1 - u); b0 = org(n); o[n] = (R, p - b0 * [.88 * (1 - e), .85 * (1 - e), .88 * (1 - e)], s * f)
        for n, k, h in X: R, p, s = o[n]; f = max(.02, min(1, (u - .05 * h) * 4 - .12 * k)); o[n] = (None, org(n) * [1, .8, 1] * -(1 - e) * .82, s * [f, 1 if f > .03 else .02, .2 + .8 * e])
        for n, a, k in C: R, p, s = o[n]; o[n] = (rot((-500 * (1 - e), 0, -300 * (1 - e))), p - org(n) * [1, 0, 1] * (1 - e) * .85 + [0, 26 * math.sin(math.pi * e), 0], cl(min(1, u * 6)))
        return o
    def fade(t):
        u = t / .6; o = drift(0)
        for b, n in TN.items(): o[b] = (rot((0, -80 * n * u * (1 - .35 * u), 0)), None, None)
        for n, a, k in U: R, p, s = o[n]; f = max(.02, 1 - max(0, u * 1.4 - .4 * ((k * 7) % 11) / 11)); o[n] = (R, p + hz(a, 14 * u) + [0, 7 * u, 0], s * f)
        for n, k, h in X: R, p, s = o[n]; f = max(.02, 1 - max(0, u * 1.7 - .1 * (4 - k))); o[n] = (None, org(n) * [.25, 0, .25] * u, s * [f, 1 if f > .03 else .02, 1])
        for n, a, k in C: R, p, s = o[n]; y0 = org(n)[1]; o[n] = (rot((200 * u, 0, 260 * u)), p + [0, -min(y0 - 1.5, y0 * 1.6 * u * u), 0], cl(1 if u < .7 else (1 - u) / .3))
        return o
    M.finish(out, 'burst', .5, burst, tol=.03, more=[('drift', L0, drift, .04, True), ('fade', .6, fade, .03)]); return M

def whirl(out, wind=False):
    """飛んでいる刃を包む輪。原点 = 刃の回転の中心。水平に寝かせる。sun: 上から見て左回り / wind: 右回り"""
    M = Sx('sand_whirl_wind' if wind else 'sand_whirl_sun', 256, 256); m = -1 if wind else 1; M.bone('spin', 'root', (0, 0, 0)); X = []; P = SD if wind else GD
    for n, r, y, p, v, al, a0, N, st in (('blade0', 15.5, 0, P, 4.0, 235, 0, 8, 18), ('blade1', 15.5, 0, P, 4.0, 235, 180, 8, 18), ('dust0', 11.5, 1.8, SO if wind else SD, 2.8, 165, 90, 5, 22), ('dust1', 11.5, -1.8, SO if wind else SD, 2.8, 165, 270, 5, 22)):
        for k in range(N): u = (k + .5) / N; a = m * (a0 - st * k); M.rib(f'{n}_{k}', hz(a, r, y), hz(a - m * st, r, y), (3.2 if n[0] == 'b' else 3.8) * (1 - .8 * u), .8, white if n[0] == 'b' and k < 2 else grain(p, v - 1.5 * u), int(al * (1 - .45 * u)), (0, 1, 0), 'spin'); X.append((f'{n}_{k}', u))
    D = []
    for k in range(7): n = f'bit_{k}'; p = hz(51.4 * k, 13, (1.5, -2, 0)[k % 3]); s = (1.5, 1.0, 1.9)[k % 3]; M.cube(n, p, s, block if wind or k % 2 else white); D.append((n, k))
    def fly(t):
        u = t / .2; o = dict(spin=(rot((0, -m * 360 * u, 0)), None, None))
        for n, w in X: o[n] = (None, None, np.array([1 + .15 * sin(2 * u - w), 1, 1]))
        for n, k in D: v = (u + k * .37) % 1; o[n] = (rot((0, 180 * v, 90 * v)), hz(51.4 * k + m * 70, 13 * v) + [0, -5 * v, 0], cl(min(1, v * 6) * (1 - v) * 1.3))
        return o
    def fade(t):
        o = fly(t); u = t / .2
        for n, w in X: r, p, q = o[n]; s = max(.02, 1 - max(0, u * 1.6 - .6 * (1 - w))); o[n] = (r, np.array(M.bones[n]['origin']) * [.5, 0, .5] * u, q * s)
        for n, k in D: r, p, q = o[n]; o[n] = (r, p, np.maximum(.02, q * (1 - u)))
        return o
    M.finish(out, 'fly', .2, fly, loop=True, tol=.03, more=[('fade', .2, fade, .03)]); return M
if __name__ == '__main__':
    for n, f in dict(slash_sun=slash, slash_wind=lambda o: slash(o, True), cross=cross, veil=veil, storm=storm, whirl_sun=whirl, whirl_wind=lambda o: whirl(o, True)).items():
        if not sys.argv[2:] or n in sys.argv[2:]: f(sys.argv[1])
