"""冥晶の大鎌の演出用モデル2つ (飛ぶ三日月の斬撃・薙ぎ払いの軌跡)。使い方: python3 build_umbral_fx.py 出力フォルダ"""
import sys
from fxkit import *
DK, MN, LT = H('#2a040e'), H('#d81f45'), H('#ff9cac'); RP = [H('#160208'), DK, mix(DK, MN, .5), MN, LT, H('#ffe3e8')]
def ramp(v): v = max(0, min(4.999, v)); i = int(v); return mix(RP[i], RP[i + 1], v - i)
nz = lambda q, k=0: rnd(q.i, q.j, q.n, k) - .5
sin = lambda x: math.sin(2 * math.pi * x)
hot = lambda q: ramp(4.0 + nz(q) * .8)
class Fan:
    """中心 (0, 0, cz) から -Z へ開く扇を、帯 × 節の板で作る。板は外側の縁が軸で、内側へ伸びる"""
    def __init__(self, M, cz, R, half, n): self.M, self.cz, self.R, self.st = M, cz, R, 2 * half / n; self.an = [-half + self.st * (i + .5) for i in range(n)]; self.A = []
    def band(self, name, i, r1, r0, h, paint, alpha=255):
        M = self.M; a = math.radians(self.an[i]); o = (math.sin(a) * r1, 0, self.cz - math.cos(a) * r1); M.bone(name, 'root', o, (0, -self.an[i], 0)); w = r1 * math.tan(math.radians(self.st / 2)) + .05
        M.C(name, 'c_' + name, (o[0] - w, -h / 2, o[2]), (o[0] + w, h / 2, o[2] + r1 - r0), paint); M.cubes[-1]['alpha'] = alpha; self.A.append((name, i))
    def out(self, i, d): a = math.radians(self.an[i]); return np.array([math.sin(a) * d, 0, -math.cos(a) * d])
def F(M, q): c = M.cubes[q.n]; return (q.z - c['a'][2]) / (c['z'][2] - c['a'][2])                    # 0 外側 -> 1 内側
def cols(q): return rnd(q.i // 2, q.n, 4) - .5
def smoke(M): return (lambda q: ramp(2.75 - 2.1 * F(M, q) + cols(q) * 1.1 + nz(q) * .4)), (lambda q: int(max(0, 215 * min(1, (1 - F(M, q) / (.5 + .5 * rnd(q.i // 2, q.n, 7))) * 1.7))))      # 黒い煙のような尾。内側はぎざぎざに消える
def mid(M): return lambda q: ramp(3.3 - .85 * F(M, q) + cols(q) * .7 + nz(q) * .5)

def slash(out):
    """幅 48 の三日月。膨らんだ側が -Z、原点は全体の中心。静止時の形 = fly の始まり"""
    M = Fx('umbral_slash', 128); R, half, N = 25., 74, 11; G = Fan(M, 16., R, half, N); wd = [max(.05, math.cos(math.radians(a / half * 88)) ** 1.2) for a in G.an]
    for i, k in enumerate(wd): G.band(f'edge_{i}', i, R, R - .45 - 1.25 * k, .8 + .05 * (i % 2), hot)
    for i, k in enumerate(wd): G.band(f'mid_{i}', i, R - .35 - 1.15 * k, R - .8 - 5.2 * k, 1.3 + .05 * (i % 2), mid(M), 235)
    pt, al = smoke(M)
    for i, k in enumerate(wd):
        if 0 < i < N - 1: G.band(f'tail_{i}', i, R - .7 - 5.0 * k, R - 1.0 - 13.5 * k, .5 + .05 * (i % 2), pt, al)
    S = []
    for j in range(8):                                                                            # うしろへ流れて消える結晶のかけら
        i = (1, 2, 3, 4, 6, 7, 8, 9)[j]; d = R - 5 - 6 * wd[i]; p = G.out(i, d) + [0, 0, 16.]; r = .5 + .22 * (j % 3); M.bone(f'shard_{j}', 'root', p, (0, -G.an[i], 0)); M.C(f'shard_{j}', f'c_shard_{j}', p - [r, .3, r * 1.9], p + [r, .3, r * 1.9], hot if j % 3 == 0 else mid(M) if 0 else (lambda q: ramp(3.4 + nz(q)))); S.append((f'shard_{j}', (j * .375) % 1, j))
    def fly(t):                                                                                   # 中央から両端へ光が走り、尾がはためく
        o = {}; u = t / .4
        for n, i in G.A:
            c = abs(i - (N - 1) / 2) / ((N - 1) / 2); w = sin(u - c * .8); o[n] = (None, np.array([0, 0, 0.]), dict(e=np.array([1, 1 + .25 * w, 1 + .16 * w]), m=np.array([1, 1 + .18 * w, 1 + .1 * w]), t=np.array([1, 1, 1 + .22 * sin(u - c * .8 + (i % 3) * .33)]))[n[0]])
        for n, p, j in S: v = (u + p) % 1; k = min(1, v * 6) * (1 - v) ** .6; o[n] = (rot((0, 0, 0)), np.array([0, (.9 if j % 2 else -.9) * v, 9 * v]), np.ones(3) * (0 if v < .03 else k))
        return o
    def fade(t):                                                                                  # 両端から細くなって消え、かけらが散る
        o = fly(t); u = t / .2
        for n, i in G.A:
            c = abs(i - (N - 1) / 2) / ((N - 1) / 2); s = max(0, 1 - max(0, u - .32 * (1 - c)) / (.42 + .26 * (1 - c))) if u < .999 else 0; r, p, q = o[n]; x = 1 if s > 0 else 0; o[n] = (r, G.out(i, {'e': 1.6, 'm': .6, 't': -1.5}[n[0]] * u), q * [x, s, s])
        for n, p, j in S: r, p2, q = o[n]; o[n] = (r, p2 * (1 + u) + [0, 0, 3 * u], q * (1 - u))
        return o
    M.finish(out, 'fly', .4, fly, loop=True, tol=.015, more=[('fade', .2, fade, .015)]); return M

def arc(out):
    """原点 = 振る人の体の軸。半径 40、-Z を中心に左右 75 度。右 (-X) から左へ現れる"""
    M = Fx('umbral_arc', 128); R, half, N = 40., 75, 13; G = Fan(M, 0., R, half, N); tp = [max(.12, math.cos(math.radians(a / half * 86)) ** .7) for a in G.an]
    for i, k in enumerate(tp): G.band(f'edge_{i}', i, R, R - 1.2 * k, .9 + .06 * (i % 2), hot)
    for i, k in enumerate(tp): G.band(f'mid_{i}', i, R - 1.1 * k, R - 4.8 * k, .7 + .06 * (i % 2), mid(M), 215)
    pt, al = smoke(M)
    for i, k in enumerate(tp): G.band(f'tail_{i}', i, R - 4.6 * k, R - 14.5 * k, .4 + .06 * (i % 2), pt, al)
    def fn(t):
        o = {}
        for n, i in G.A:
            u = i / (N - 1); on = tr((0, 0 if i > 2 else 1), (max(.001, .05 * u - .002), 0 if i > 2 else 1), (.05 * u + .006, 1), (.201, 1))(t); e = {'e': .2, 'm': .185, 't': .16}[n[0]] - .055 * (1 - u); s = on * tr((0, 1.1), (.075, 1), (e, 0), (.201, 0))(t); o[n] = (None, G.out(i, tr((0, 0), (.06, 0), (.201, 1.4))(t)), np.array([on, s, s]))
        return o
    M.finish(out, 'flash', .2, fn); return M
if __name__ == '__main__': slash(sys.argv[1]), arc(sys.argv[1])
