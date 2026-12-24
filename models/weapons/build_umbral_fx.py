"""冥晶の大鎌の演出用モデル5つ (飛ぶ三日月の斬撃・薙ぎ払いの軌跡・振り回しの渦・溜めの闇・割れる巨大斬撃)。使い方: python3 build_umbral_fx.py 出力フォルダ [名前...]"""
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
hz = lambda a, r=1., y=0.: np.array([math.sin(math.radians(a)) * r, y, -math.cos(math.radians(a)) * r])      # 方位: 0=前, +=左 (+X)
def whirl(out):
    """振り回しの渦。原点 = 回る中心、水平、上から見て左回り。半径約 40 (体ごと回る時は等倍、飛んでいる大鎌には 0.62 倍)。spin 繰り返し → fade"""
    M = Fx('umbral_whirl', 256, 256); M.bone('spin', 'root', (0, 0, 0)); X = []; K = []
    def rib(n, a0, a1, r1, r0, h, y, paint, alpha):
        a = math.radians((a0 + a1) / 2); o = (math.sin(a) * r1, y, -math.cos(a) * r1); M.bone(n, 'spin', o, (0, -(a0 + a1) / 2, 0)); w = r1 * math.tan(math.radians(abs(a1 - a0) / 2)) + .06; M.C(n, 'c_' + n, (o[0] - w, y - h / 2, o[2]), (o[0] + w, y + h / 2, o[2] + r1 - r0), paint); M.cubes[-1]['alpha'] = alpha
    pt, al = smoke(M)
    for arm, (st, R, k0) in enumerate(((0, 40., 1.), (180, 33., .72))):                           # 大鎌のうしろへ細くなる尾。2本目は反対側の影
        n = 9 if arm == 0 else 7
        for q, nm in enumerate(('edge', 'mid', 'tail')):
            for i in range(n):
                u = (i + .5) / n; k = k0 * (1 - u) ** .75 * min(1, .55 + i * .45); a = st - 20 * i; r1, r0, h = ((R, R - .5 - 1.7 * k, 1.1), (R - .4 - 1.6 * k, R - 1 - 6.5 * k, .8), (R - .9 - 6.2 * k, R - 1.5 - 19 * k, .45))[q]
                if nm == 'tail' and (u > .8 or arm): continue
                rib(f'{nm}{arm}_{i}', a, a - 20, r1, r0, h + .05 * (i % 2), 0 if arm == 0 else -1.2, (hot, mid(M), pt)[q], (255, 220, al)[q]); X.append((f'{nm}{arm}_{i}', u, nm[0]))
    def spin(t):
        u = t / .4; o = dict(spin=(rot((0, -360 * u, 0)), None, None))
        for n, w, c in X: g = 1 + .16 * sin(2 * u - w); o[n] = (None, None, np.array([1, g if c != 't' else 1, g]))
        return o
    def fade(t):
        o = spin(t); u = t / .25
        for n, w, c in X: s = max(.001, 1 - max(0, 1.6 * u - .6 * (1 - w))) if u < .99 else .001; r, p, q = o[n]; b = np.array(M.bones[n]['origin']); o[n] = (None, b * [.16, 0, .16] * u, q * [1 if s > .01 else .001, s, s])
        return o
    M.finish(out, 'spin', .4, spin, loop=True, tol=.03, more=[('fade', .25, fade, .03)]); return M

def gather(out):
    """溜め。原点 = 刃のまんなか。闇の玉が赤い結晶を吸い込む。gather 繰り返し → full 繰り返し (溜まりきった)"""
    M = Fx('umbral_gather', 128, 128); K = []; Z = []
    void = lambda q: ramp(.35 + nz(q) * .7 + (2.6 if q.i in (0, q.w - 1) or q.j in (0, q.h - 1) else 0))
    M.bone('core', 'root', (0, 0, 0))
    for k, r in enumerate(((0, 0, 0), (45, 45, 0), (0, 45, 45))): M.C('core', f'core_{k}', (-4 + .1 * k,) * 3, (4 - .1 * k,) * 3, void, rot=r)
    for b, r, tilt, w in (('ra', 13., (28, 0, 18), 2.4), ('rb', 17., (-40, 0, -24), 2.8)):       # 三日月の輪が2つ、逆向きに回る
        M.bone(b, 'root', (0, 0, 0), tilt); M.bone(b + 's', b, (0, 0, 0))
        for i in range(8):
            a = 24 * i; k = max(.18, math.sin(math.pi * (i + .5) / 8)); n = f'{b}_{i}'; p = hz(a, r); M.bone(n, b + 's', p, (0, -a, 0)); h = r * math.tan(math.radians(12)) + .05; M.C(n, 'c_' + n, p - [h, .35, w * k / 2], p + [h, .35, w * k / 2], hot if i > 4 else mid(M)); Z.append((n, i))
    g = 2.39996
    for k in range(14): y = 1 - 2 * (k + .5) / 14; q = math.sqrt(1 - y * y); d = np.array([math.cos(g * k) * q, y, math.sin(g * k) * q]); n = f'in_{k}'; M.seg(n, d * 11, d * (15.5 + 2 * (k % 3)), (1.3, .9, 1.7)[k % 3], hot if k % 3 == 0 else (lambda q: ramp(3.3 + nz(q))), ext=0); K.append((n, k, d))
    def go(t, full):
        u = t / .4; o = dict(core=(rot((0, 90 * u, 0)), None, np.ones(3) * ((1.5 if full else 1.) + (.12 if full else .06) * sin(2 * u))), ras=(rot((0, -360 * u, 0)), None, None), rbs=(rot((0, 360 * u, 0)), None, None))
        for n, i in Z: s = (1.5 if full else .8) * (1 + .18 * sin(u + i / 8)); o[n] = (None, None, np.array([1, s, s]))
        for n, k, d in K: v = (u + k * .381966) % 1; s = max(.02, min(1, v * 5) * min(1, (1 - v) * 4)) * (1.25 if full else 1); o[n] = (None, d * ((30 if full else 22) * (1 - v) ** 1.4 - 8), np.array([s, s, s * (1.7 - .7 * v)]))
        return o
    M.finish(out, 'gather', .4, lambda t: go(t, False), loop=True, tol=.03, more=[('full', .4, lambda t: go(t, True), .03, True)]); return M

def great(out):
    """巨大斬撃。幅約 112 (7マス)。膨らんだ側が -Z、原点 = 三日月の先の少し内側。fly 繰り返し → split (ひびが入って5つに割れ、外へ開きながら消える)"""
    M = Fx('umbral_great', 256, 512); R, half, N = 58., 76, 13; G = Fan(M, 40., R, half, N); wd = [max(.06, math.cos(math.radians(a / half * 88)) ** 1.1) for a in G.an]; pt, al = smoke(M)
    for i, k in enumerate(wd): G.band(f'edge_{i}', i, R, R - .8 - 2.9 * k, 1.9 + .06 * (i % 2), hot)
    for i, k in enumerate(wd): G.band(f'mid_{i}', i, R - .7 - 2.7 * k, R - 1.4 - 12 * k, 2.9 + .06 * (i % 2), mid(M), 235)
    for i, k in enumerate(wd):
        if 0 < i < N - 1: G.band(f'tail_{i}', i, R - 1.2 - 11.6 * k, R - 2 - 31 * k, 1.1 + .06 * (i % 2), pt, al)
    C = []
    for j, a in enumerate((-15, 9, 0)): p = hz(a, R - 9) + [0, 0, 40.]; M.bone(f'chip_{j}', 'root', p, (30, 45, 0)); M.C(f'chip_{j}', f'c_chip_{j}', p - 1.4, p + 1.4, hot); C.append((f'chip_{j}', j))
    grp = [0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4]; DIR = (-56, -28, 0, 28, 56)                    # どの破片に入るか、破片の飛ぶ向き
    def fly(t):
        o = {}; u = t / .4
        for n, i in G.A: c = abs(i - (N - 1) / 2) / ((N - 1) / 2); w = sin(u - c * .8); o[n] = (None, np.zeros(3), dict(e=np.array([1, 1 + .25 * w, 1 + .16 * w]), m=np.array([1, 1 + .18 * w, 1 + .1 * w]), t=np.array([1, 1, 1 + .2 * sin(u - c * .8 + (i % 3) * .33)]))[n[0]])
        for n, j in C: v = (u + j / 3) % 1; o[n] = (rot((180 * v, 0, 90 * v)), np.array([0, (4 if j % 2 else -4) * v, 20 * v]), np.ones(3) * max(.02, min(1, v * 6) * (1 - v) ** .6))
        return o
    def split(t):                                                                                 # 0.10 秒まで膨らんで光り、そこから割れて開く
        o = fly(t); u = t / .4; d = max(0, t - .10) / .30; f = tr((0, 1), (.08, 1.5), (.10, 1.7), (.2, 1.1), (.38, .001), (.401, .001))(t)
        for n, i in G.A:
            r, p, q = o[n]; g = grp[i]; b = np.array(M.bones[n]['origin']) - [0, 0, 40.]; Y = rot((0, -(DIR[g] - G.an[(0, 3, 6, 9, 12)[g]]) * .5 * d, 0)); c = hz(G.an[(0, 3, 6, 9, 12)[g]], R); mv = Y @ (b - c) + c - b + hz(DIR[g], 34 * d); z = max(.001, f if n[0] != 't' else tr((0, 1), (.1, 1.1), (.26, .001), (.401, .001))(t)); mid_ = i in (0, 3, 6, 9, 12); w = 1 if d == 0 else (1 if mid_ else max(.3, 1 - .9 * d)); o[n] = (Y @ rot(M.bones[n]['rot']), mv, np.array([w if z > .002 else .001, z, z * q[2]]))
        for n, j in C: r, p, q = o[n]; o[n] = (rot((400 * t, 0, 300 * t)), hz((-40, 40, 0)[j], 60 * d) + [0, (14, 10, -12)[j] * d, 0], np.ones(3) * tr((0, .1), (.10, 2.4), (.34, .4), (.401, .02))(t))
        return o
    M.finish(out, 'fly', .4, fly, loop=True, tol=.015, more=[('split', .4, split, .02)]); return M
if __name__ == '__main__':
    for n, f in dict(slash=slash, arc=arc, whirl=whirl, gather=gather, great=great).items():
        if not sys.argv[2:] or n in sys.argv[2:]: f(sys.argv[1])
