"""翠冠の茨鞭の演出。使い方: python3 build_whip_fx.py 出力フォルダ
whip_snap: 穂先が当たった所で、葉と翠玉のかけらが弾ける (0.25秒)。whip_thorns: 叩きつけた線に沿って、地面から茨が生えて引っ込む (0.7秒)"""
import sys
from fxkit import *
DK, EM, LT, LF, LG, WH = map(H, ('#0a4a2c', '#17a862', '#7dffc0', '#3f7a1a', '#9adf46', '#e6fff2')); OUT = sys.argv[1]
def gem(q): return (*mix(EM, LT if q.j % 3 else WH, .25 + .6 * rnd(q.n, q.i, q.j)), 1)
def hot(q): e = min(q.i, q.w - 1 - q.i, q.j, q.h - 1 - q.j); return (*(LT if e == 0 else WH), 1)
def leaf(q): return (*(LG if q.i == q.w // 2 else mix(LF, LG, .15 + .5 * rnd(q.n, q.i, q.j))), 1)
def stem(q): return (*mix(DK, LF, .3 + .7 * rnd(q.n, q.i, q.j)), 1)
def thorn(q): return (*mix(EM, LT, .1 + .8 * rnd(q.n, q.j, 3) * (1 if q.face in ('north', 'up', 'east') else .5)), 1)
grow = lambda s: (None, None, np.array([1., s, 1.])); at = lambda d, s, r=None: (r, d, np.array([s, s, s]))
def snap():
    f = Fx('whip_snap', 128); D = {}; rs = np.random.RandomState(5)
    for k in range(8): a = k * 45 + 11; d = vec(a, (28, -22)[k % 2]) if k % 4 < 2 else rot((0, 0, a)) @ [1., 0, .15]; d = unit(d); f.seg(f'ray{k}', d * 3, d * (15 if k % 2 else 11), 1.6, hot, 235, ext=0); D[f'ray{k}'] = d
    f.seg('core', [0, 0, -2.4], [0, 0, 2.4], 4.8, hot, 200, ext=0)
    for k in range(10): d = unit(rs.normal(size=3) * [1, .9, .8] + [0, .25, .3]); D[f'gem{k}'] = d; s = 1.6 + .5 * (k % 3); f.seg(f'gem{k}', d * 3 - d * s * .7, d * 3 + d * s * .7, s, gem, ext=0)
    for k in range(10): d = unit(rs.normal(size=3) + [0, .35, .2]); D[f'leaf{k}'] = d; f.seg(f'leaf{k}', d * 3 - d * 2.3, d * 3 + d * 2.3, 2.7, leaf, ext=0, h=.5)
    ray, core, fly, sz = tr((0, .5), (.04, 1), (.13, .35), (.17, 0)), tr((0, .7), (.03, 1.5), (.12, 0)), track((0, 0), (.08, .62), (.25, 1)), tr((0, 1), (.15, .9), (.25, 0))
    def fn(t):
        o = dict(core=at(np.zeros(3), max(1e-3, core(t))))
        for n, d in D.items():
            u = float(fly(t)[0])
            if n[0] == 'r': s = max(1e-3, ray(t)); o[n] = (None, d * u * 9, np.array([s, s, max(1e-3, min(1, s * 1.3))]))
            else: k = int(n[-1]); o[n] = at(d * u * (13 + 3 * (k % 4)) + [0, -30 * t * t * 2, 0], max(1e-3, sz(t)))
        return o
    f.finish(OUT, 'burst', .25, fn)
def thorns():
    f = Fx('whip_thorns', 128); rs = np.random.RandomState(3); T0 = {}; D = {}; n = 11                       # 原点は足元 (地面)。前へ 26 〜 102 の線
    for k in range(3): z = -26 - 25.6 * k; f.bone(f'glow{k}', 'root', (0, .3, z)); f.C(f'glow{k}', f'c_glow{k}', (-1.3, 0, z - 25.6), (1.3, .5, z), hot); f.cubes[-1]['alpha'] = 210; T0[f'glow{k}'] = .02 * k
    for k in range(n):
        s = 1 if k % 2 else -1; z = -28 - 7.2 * k; h = (11, 14, 9)[k % 3] * (1.25 if k == n - 1 else 1); x = s * (2.2 + 1.2 * rs.rand()); w = 3.4; b = f'thorn{k}'; f.bone(b, 'root', (x, -1, z), (rs.uniform(-14, 14), 0, -s * (14 + 12 * rs.rand())))
        f.C(b, f'c_{b}a', (x - w / 2, -1, z - w / 2), (x + w / 2, -1 + h * .42, z + w / 2), stem); f.C(b, f'c_{b}b', (x - 1.1, -1 + h * .4, z - 1.1), (x + 1.1, -1 + h * .75, z + 1.1), thorn); f.C(b, f'c_{b}c', (x - .5, -1 + h * .7, z - .5), (x + .5, -1 + h * 1.1, z + .5), thorn); T0[b] = .02 + .008 * k
    for k in range(4): z = -34 - 20 * k; d = np.array([rs.uniform(-9, 9), rs.uniform(9, 17), rs.uniform(-5, 5)]); f.seg(f'leaf{k}', [d[0] * .2, 2, z - 1.6], [d[0] * .2, 2, z + 1.6], 2.4, leaf, ext=0, h=.5); D[f'leaf{k}'] = d
    def fn(t):
        o = {}
        for b, a in T0.items():
            if b[0] == 'g': s = max(1e-3, tr((a, 0), (a + .03, 1), (.25, .7), (.45, 0))(t)); o[b] = (None, None, np.array([s, 1, 1.]))
            else: o[b] = grow(max(1e-3, tr((a, 0), (a + .06, 1.15), (a + .11, 1), (.45, 1), (.70, 0))(t)))
        for b, d in D.items(): u = t / .7; o[b] = at(np.array([d[0] * u * 1.6, d[1] * 4 * u * (1 - u) * 1.1, d[2] * u]), max(1e-3, tr((0, 0), (.04, 1), (.45, 1), (.66, 0))(t)), rot((0, 0, d[0] * 40 * u)) @ rot((d[2] * 50 * u, 0, 0)))
        return o
    f.finish(OUT, 'erupt', .7, fn)
snap(); thorns()
