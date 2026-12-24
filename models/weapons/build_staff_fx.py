"""魂火の杖の演出用モデル8つ。使い方: python3 build_staff_fx.py 出力フォルダ [名前...]
flame 杖の炎 (staff_flame に付ける) / bolt 飛ぶ火の玉 / cast 撃つ瞬間 / pillar 火柱 / circle 回復の輪 / mend 味方が癒える光 / might 強化の印 / ring 大きな炎の輪"""
import sys
from build_mist_fx import *
FL = [H(h) for h in ('#07424f', '#0f8d9b', '#22d6da', '#6ff5ee', '#d3fffa', '#ffffff')]; VI = [H(h) for h in ('#140b26', '#2c1a4e', '#4b2f80', '#7350b4', '#a585e0', '#dccbff')]; BK = [H(h) for h in ('#010507', '#03161d', '#07323d', '#0f5f6c', '#22b9c2', '#8ff5ee')]; MN = [H(h) for h in ('#0f6b62', '#1fae93', '#55e6bd', '#a4ffdd', '#e4fff5', '#ffffff')]
lit = lambda P, v=4.0: (lambda q: rp(P, v + nz(q) * .9)); fire = lambda v, P=FL: (lambda q: rp(P, v - .7 + 1.5 * (0 if q.face == 'up' else 1 if q.face == 'down' else q.j / max(1, q.h - 1)) + (rnd(q.i, q.j // 3, q.n, 5) - .5) * 1.3 + (0 if q.w < 4 else -.8 * (min(q.i, q.w - 1 - q.i) == 0) + .5 * (abs(q.i - (q.w - 1) / 2) < q.w * .2))))          # 根元ほど明るい炎
org = lambda M, n: np.array(M.bones[n]['origin'], float); bar = lambda f, g=1.: np.array([f, 1 if f > .03 else .02, g if f > .03 else .02])
class Fz(Sx):
    def tongue(self, n, p, parts, parent='root', r=(0, 0, 0), alpha=235):
        """炎の舌: 根元 p から積み上げる [(幅, 高さ, 横のずれ, 塗り)]。1つのボーン"""
        p = np.array(p, float); self.bone(n, parent, p, r); y = 0
        for k, (w, h, dx, pt) in enumerate(parts): self.C(n, f'c_{n}{k}', p + [dx - w / 2, y, -w / 2], p + [dx + w / 2, y + h, w / 2], pt); self.cubes[-1]['alpha'] = alpha; y += h - .15
    def chain(self, n, p, parts, parent='root', alpha=235, twist=0):
        """揺れる長い炎: 節ごとに子のボーン"""
        p = np.array(p, float)
        for k, (w, h, pt) in enumerate(parts): self.bone(f'{n}{k}', parent if k == 0 else f'{n}{k - 1}', p, (0, twist if k else 0, 0)); self.C(f'{n}{k}', f'c_{n}{k}', p + [-w / 2, 0, -w / 2], p + [w / 2, h, w / 2], pt); self.cubes[-1]['alpha'] = alpha; p = p + [0, h - .2, 0]
    def ringy(self, n, r, m, w, th, paint, alpha, y=0, parent='root', c=(0, 0, 0), up=True, gap=0):
        """輪。up: 床に寝る輪 / False: 正面 (-Z) を向く輪"""
        f = (lambda a: hz(a, r, y)) if up else (lambda a: ang(a, r)); c = np.array(c, float); s = 360 / m
        for k in range(m): self.rib(f'{n}_{k}', c + f(s * k - s / 2 + gap), c + f(s * k + s / 2 - gap), w, th, paint(k) if paint.__code__.co_argcount == 1 and paint.__name__ == 'by' else paint, alpha, (0, 1, 0) if up else ang(s * k), parent)
        return [(f'{n}_{k}', s * k) for k in range(m)]

def flame(out):
    """原点 = 火の玉のまんなか (staff_flame ボーンの軸)、+Y が炎の昇る向き。burn: いつも / shoot: 火の玉を撃つ (0.22 秒で飛び出し、灯り直す) / flare: 力をためて燃え上がる"""
    M = Fz('soul_flame', 128, 128); M.bone('all', 'root', (0, 0, 0)); L = []; B = []; O = []; V = []
    M.chain('fl', (0, 1.3, 0), ((3.2, 1.7, fire(3.7)), (2.7, 1.8, fire(3.1)), (2.0, 1.9, fire(2.6)), (1.4, 1.9, fire(2.2)), (.8, 1.7, fire(1.8))), 'all', twist=36)
    for k, (a, h) in enumerate(((20, 1.2), (110, .8), (200, 1.0), (290, .9))): p = hz(a, 2.25, -.2); M.tongue(f'lick{k}', p, ((.95, 1.6 * h, 0, fire(3)), (.55, 1.2 * h, 0, fire(2.1))), 'all', hz(a)[[2, 1, 0]] * [8, 0, 8]); L.append((f'lick{k}', k, a))
    for k in range(7): a = 137.5 * k; M.cube(f'spark{k}', hz(a, 1.8 + .5 * (k % 3), .5), (.6, .4, .5)[k % 3], lit(FL, 3.3 + .8 * (k % 2)), 'all', 245); B.append((f'spark{k}', k, a))
    for j, (x, z) in enumerate(((2.4, .8), (-2.0, -1.2))):                                             # 泡の輪
        M.bone(f'bub{j}', 'all', (x, 2, z)); O.append((f'bub{j}', j))
        for k, (dx, dy, w, h) in enumerate(((0, .7, 1.0, .35), (0, -.7, 1.0, .35), (.7, 0, .35, 1.0), (-.7, 0, .35, 1.0))): c = np.array([x + dx, 2 + dy, z]); M.C(f'bub{j}', f'c_bub{j}{k}', c - [w / 2, h / 2, .17], c + [w / 2, h / 2, .17], lit(FL, 2.6)); M.cubes[-1]['alpha'] = 190
    for j, (x, y, z) in enumerate(((3.4, 5.2, -1.2), (-3.2, 3.6, 1.2))):                                # 紫の渦
        c = np.array([x, y, z]); M.bone(f'curl{j}', 'all', c); V.append((f'curl{j}', j)); P = [c + ang(80 * k, .3 + .24 * k) for k in range(6)]
        for k in range(5): M.rib(f'curl{j}_{k}', P[k], P[k + 1], .34, .34, lit(VI, 2.6 + .2 * k), 215, ang(80 * k), f'curl{j}', .05)
    def burn(t, g=1., out_=0.):
        u = t / 1.6; o = dict(fl0=(rot((5 * sin(u), 0, 6 * sin(u + .2))), None, np.array([1 + .08 * sin(4 * u), g * (1 + .10 * sin(3 * u)), 1 + .08 * sin(4 * u)]) * max(.02, min(1, g * 1.5))))
        for k in range(1, 5): o[f'fl{k}'] = (rot((0, 36, 0)) @ rot(((5 + 3 * k) * sin(2 * u - .16 * k), 0, (6 + 4 * k) * sin(u * 2 - .16 * k + .3))), None, np.array([1, 1 + .1 * sin(3 * u - .2 * k), 1]))
        for n, k, a in L: s = (.85 + .35 * sin(3 * u + k * .27)) * g; o[n] = (rot((10 * sin(2 * u + k / 4), 0, 10 * sin(2 * u + k / 4 + .3))) @ rot(M.bones[n]['rot']), None, np.array([min(1, g + .2), max(.02, s), min(1, g + .2)]) if g > .03 else cl(.02))
        for n, k, a in B: v = (u + k * .381966) % 1; o[n] = (rot((0, 360 * v, 0)), hz(a, .9 * sin(v)) + [0, 9.5 * v * (.6 + .4 * g), 0], cl(min(1, v * 7) * (1 - v ** 2)))
        for n, j in O: v = (u + j * .5) % 1; o[n] = (rot((0, 40 * sin(v), 0)), np.array([.6 * sin(v), 6 * v, 0]), cl(min(1, v * 5) * min(1, (1 - v) * 6)))
        for n, j in V: v = (u + .3 + j * .5) % 1; o[n] = (rot((0, 0, (1 if j else -1) * 360 * u)), np.array([0, 1.6 * v, 0]), cl(min(1, v * 4) * min(1, (1 - v) * 4)))
        return o
    def shoot(t): return burn(1.6 * t / .65, tr((0, 1), (.12, 1.35), (.20, 1.5), (.24, .05), (.32, .05), (.52, 1.15), (.65, 1))(t))
    def flare(t): o = burn(1.6 * t, tr((0, 1), (.18, .7), (.34, .6), (.46, 2.1), (.62, 1.9), (.85, 1.1), (1.0, 1))(t)); o['all'] = (None, None, np.ones(3) * tr((0, 1), (.34, .85), (.46, 1.35), (.62, 1.25), (1.0, 1))(t)); return o
    M.finish(out, 'burn', 1.6, burn, loop=True, tol=.05, more=[('shoot', .65, shoot, .05), ('flare', 1.0, flare, .05)]); return M

def bolt(out):
    """飛ぶ火の玉。原点 = 玉のまんなか、-Z が飛ぶ向き。fly (繰り返し) / hit (弾ける)。曲がる時はモデルごと向きを変える"""
    M = Fz('soul_bolt', 128, 128); M.bone('ball', 'root', (0, 0, 0)); T = []; X = []; S_ = []; R = []
    for k, (d, pt, al) in enumerate(((np.array([3.6, 3.6, 5.0]), lit(FL, 3.3), 240), (np.array([5.2, 3.4, 3.4]), lit(FL, 3.6), 235), (np.array([3.4, 5.2, 3.4]), lit(FL, 3.6), 235), (np.array([2.2, 2.2, 5.5]), lit(BK, .8), 255), (np.array([5.6, 1.9, 1.9]), lit(BK, .9), 255), (np.array([1.9, 5.6, 1.9]), lit(BK, .9), 255))): M.C('ball', f'c_ball{k}', -d / 2, d / 2, pt); M.cubes[-1]['alpha'] = al      # どこから見ても、明るい輪の中に黒い芯
    p = np.array([0, 0, 1.6])
    for k, (w, h) in enumerate(((4.0, 3.2), (3.1, 3.2), (2.2, 3.2), (1.3, 3.4))): M.bone(f'tail{k}', 'root' if k == 0 else f'tail{k - 1}', p); M.C(f'tail{k}', f'c_tail{k}', p - [w / 2, w / 2, 0], p + [w / 2, w / 2, h], lit(FL, 3.1 - .5 * k)); M.cubes[-1]['alpha'] = 225 - 15 * k; p = p + [0, 0, h - .2]
    M.bone('coil', 'root', (0, 0, 0))
    for j in range(3): X += [(n, u, j) for n, u in M.helix(f'coil{j}', 4, -1.5, 13, 3.5, .8, 120 * j, 230, lambda u: 1.3 - .7 * u, lambda u, j=j: lit(VI if j == 1 else FL, 3.2 - u), lambda u: 225 - 90 * u, 'coil', .5)]
    for k in range(8): a = 45 * k; M.rib(f'burst{k}', ang(a, 2.0), ang(a, 6.4), 1.8, 1.4, lit(FL, 3.6 - .8 * (k % 2)), 235, (0, 0, 1)); R.append((f'burst{k}', a, k))
    for k in range(8): a = 137.5 * k; M.cube(f'bit{k}', ang(a, 2.2 + .6 * (k % 3)) + [0, 0, 1], (.9, .6, .75)[k % 3], lit(FL if k % 3 else VI, 3.4)); S_.append((f'bit{k}', a, k))
    def fly(t):
        u = t / .6; o = dict(ball=(rot((0, 0, 360 * u)), None, np.ones(3) * (1 + .05 * sin(3 * u))), coil=(rot((0, 0, 360 * u)), None, None))
        for k in range(4): o[f'tail{k}'] = (rot((9 * sin(2 * u - .2 * k), 9 * sin(2 * u - .2 * k + .25), 0)), None, np.array([1, 1, 1 + .15 * sin(3 * u - .2 * k)]))
        for n, a, k in R: o[n] = (None, None, cl(.02))
        for n, a, k in S_: v = (u + k * .381966) % 1; o[n] = (rot((360 * u, 0, 360 * u)), ang(a, 1.5 * v) + [0, 0, 15 * v], cl(min(1, v * 8) * (1 - v ** 2)))
        return o
    def hit(t):
        u = t / .5; o = {}; e = 1 - (1 - u) ** 2.4; f = tr((0, 1), (.05, 1.75), (.13, 1.2), (.26, .02), (.5, .02))(t); o['ball'] = (rot((0, 0, 300 * t)), None, cl(f)); g = tr((0, 1), (.08, .02), (.5, .02))(t); o['tail0'] = (None, None, np.array([1, 1, 1]) * max(.02, g)); o['coil'] = (None, None, np.ones(3) * max(.02, g))
        for n, a, k in R: q = tr((0, .02), (.02, .5), (.07, 1.25), (.2, .9), (.4, .02), (.5, .02))(t); o[n] = (None, ang(a, (13 if k % 2 else 9) * e) + [0, 0, 2 * e], bar(q, .7 + .9 * e))
        for n, a, k in S_: o[n] = (rot((400 * u, 0, 300 * u)), ang(a, (14 + 5 * (k % 3)) * e) + [0, 6 * u - 12 * u * u, (6 - 5 * (k % 3)) * e], cl(tr((0, 1), (.08, 1.8), (.3, 1), (.48, .02), (.5, .02))(t)))
        return o
    M.finish(out, 'fly', .6, fly, loop=True, tol=.05, more=[('hit', .5, hit, .04)]); return M

def cast(out):
    """撃つ瞬間。原点 = 飛び出した所、-Z が撃つ向き"""
    M = Fz('soul_cast', 128, 128); X = M.ringy('ring', 4.4, 10, 1.7, 1.0, lit(FL, 3.8), 235, up=False); Y = M.ringy('void', 7.0, 8, 1.1, .8, lit(VI, 2.9), 205, up=False, gap=6); R = []; B = []
    for k in range(7): a = 360 * k / 7 + 12; M.rib(f'ray{k}', ang(a, 1.6) + [0, 0, -1], ang(a, 5) + [0, 0, -8], 1.1, 1.0, lit(FL, 4.1 - .7 * (k % 2)), 235, ang(a)); R.append((f'ray{k}', a, k))
    M.bone('core', 'root', (0, 0, 0)); [M.C('core', f'c_core{k}', -np.array(d) / 2, np.array(d) / 2, lit(FL, 4.6)) for k, d in enumerate(((7, 2, 2), (2, 7, 2), (3.4, 3.4, 3)))]
    for k in range(8): a = 45 * k + 20; M.cube(f'bit{k}', ang(a, 3), (.9, 1.3, .7)[k % 3], lit(FL if k % 3 else VI, 3.4)); B.append((f'bit{k}', a, k))
    def fn(t):
        u = t / .35; e = 1 - (1 - u) ** 2; o = dict(core=(rot((0, 0, 200 * t)), np.array([0, 0, -2 * e]), cl(tr((0, .6), (.04, 1.4), (.12, .8), (.2, .02), (.35, .02))(t))))
        for L, r0, w, z in ((X, 4.4, 1.6, -5), (Y, 7.0, 1.0, 3)):
            for n, a in L: g = .5 + w * e; o[n] = (None, ang(a, r0 * (g - 1)) + [0, 0, z * e], bar(tr((0, .3), (.05, 1.1), (.16, .8), (.33, .02), (.35, .02))(t), g))
        for n, a, k in R: o[n] = (None, ang(a, 5 * e) + [0, 0, -12 * e], bar(tr((0, .02), (.03, 1.2), (.14, .9), (.3, .02), (.35, .02))(t), .6 + .9 * e))
        for n, a, k in B: o[n] = (rot((300 * u, 200 * u, 0)), ang(a, (7 + 3 * (k % 3)) * e) + [0, 0, -(5 + 6 * (k % 2)) * e], cl(tr((0, .3), (.04, 1.2), (.2, .9), (.34, .02), (.35, .02))(t)))
        return o
    M.finish(out, 'flash', .35, fn, tol=.03); return M

def pillar(out):
    """火柱。原点 = 狙った所の床。warn (印が開く) -> erupt (噴き出す) -> burn (繰り返し) -> fade。太さ約1.5マス、高さ約3.5マス"""
    M = Fz('soul_pillar', 256, 256); X = M.ringy('ring', 15, 8, 2.0, .8, lit(FL, 3.4), 235, .4, gap=3); E_ = M.ringy('eye', 6.5, 6, 1.8, .7, lit(VI, 3.4), 235, .5); T = []; K = []; C = []; B = []
    for k, (w, h, v) in enumerate(((10.5, 15, 4.0), (9.2, 16, 3.4), (7.0, 15, 2.8), (4.2, 13, 2.2))): M.bone(f'col{k}', 'root' if k == 0 else f'col{k - 1}', (0, (0, 14.4, 29.8, 44.2)[k], 0), (0, 38 if k else 0, 0)); y = (0, 14.4, 29.8, 44.2)[k]; M.C(f'col{k}', f'c_col{k}', (-w / 2, y, -w / 2), (w / 2, y + h, w / 2), fire(v)); M.cubes[-1]['alpha'] = (235, 225, 215, 205)[k]; C.append(f'col{k}')
    for k in range(6): a = 60 * k + 10; h = (30, 17, 38, 22, 34, 15)[k]; M.tongue(f'tongue{k}', hz(a, 6.6), ((5.6, h * .55, .8 * (-1) ** k, fire(3.4)), (3.2, h * .47, -.8 * (-1) ** k, fire(2.2))), r=euler(rot((0, -a, 0)) @ rot((-5, 0, 0)))); T.append((f'tongue{k}', a, k))
    for k in range(6): a = 100 * k; M.rib(f'coil{k}', hz(a, 9.4 - .6 * k, 4 + 6 * k), hz(a + 78, 8.8 - .6 * k, 10 + 6 * k), 2.0 - .12 * k, .9, lit(VI, 3.2), 225, hz(a + 39)); K.append((f'coil{k}', k))
    for k in range(4): a = 90 * k; M.cube(f'bit{k}', hz(a, 9.5, 4), (1.6, 1.1, 1.9)[k % 3], lit(FL, 3.6)); B.append((f'bit{k}', a, k))
    def state(u, g, ring=1., eye=1.):
        """u: 周期の位置, g: 火の高さ 0〜, ring/eye: 床の印の大きさ"""
        o = {}; w = max(.02, min(1, g * 2.4)); o['col0'] = (rot((2 * sin(u), 0, 2 * sin(u + .25))), None, np.array([w * (1 + .07 * sin(4 * u)), max(.02, g) * (1 + .05 * sin(3 * u)), w * (1 + .07 * sin(4 * u))]))
        for k in range(1, 4): o[f'col{k}'] = (rot((0, 38, 0)) @ rot((6 * sin(2 * u - .17 * k), 0, 6 * sin(2 * u - .17 * k + .25))), None, np.array([1 + .1 * sin(3 * u - .3 * k), 1 + .09 * sin(4 * u - .2 * k), 1 + .1 * sin(3 * u - .3 * k)]))
        for n, a, k in T: s = g * (1 + .32 * sin(3 * u + k * .37)); o[n] = (rot((7 * sin(2 * u + k * .3), 0, 7 * sin(2 * u + k * .2))) @ rot(M.bones[n]['rot']), None, np.array([min(1, g * 2), s, min(1, g * 2)]) if g > .03 else cl(.02))
        for n, k in K: v = (u + k / 6) % 1; f = min(1, g * 1.5) * min(1, v * 5, (1 - v) * 5); o[n] = (rot((0, -360 * u, 0)) @ rot(M.bones[n]['rot']), rot((0, -360 * u, 0)) @ org(M, n) - org(M, n) + [0, 36 * v - 6 * k, 0], bar(max(.02, f)))
        for n, a, k in B: v = (u + k * .381966) % 1; o[n] = (rot((360 * u, 360 * u, 0)), hz(a, 3 * sin(v)) + [0, 46 * v * min(1, g), 0], cl(min(1, v * 8) * (1 - v ** 2) * min(1, g * 1.5)))
        for n, a in X: o[n] = (rot((0, -36 * u, 0)) @ rot(M.bones[n]['rot']), hz(a + 36 * u, 15 * ring) - hz(a, 15), bar(max(.02, min(1, ring * 1.4)) * (1 + .2 * sin(2 * u)), max(.02, ring)) if ring > .03 else cl(.02))
        for n, a in E_: o[n] = (None, hz(a, 6.5 * (eye - 1)), bar(max(.02, min(1, eye * 1.4)), max(.02, eye)) if eye > .03 else cl(.02))
        return o
    warn = lambda t: (lambda u: state(-.2 * (1 - u), 0, tr((0, .02), (.3, .75), (.6, 1.12), (.8, 1.0), (1, 1))(u), tr((0, .02), (.35, .02), (.75, 1.25), (1, .7))(u)))(t / .32)
    erupt = lambda t: (lambda u: state(.0 + (u - 1) * .3, tr((0, .02), (.25, .6), (.6, 1.22), (.8, .95), (1, 1))(u), 1 + .25 * math.sin(math.pi * u), .7 + .3 * u))(t / .30)
    fade = lambda t: (lambda u: state(.6 * u, tr((0, 1), (.25, .8), (.6, .3), (.85, .02), (1, .02))(u), tr((0, 1), (.5, 1.1), (1, .02))(u), tr((0, 1), (.6, .9), (.95, .02), (1, .02))(u)))(t / .5)
    M.finish(out, 'burn', .8, lambda t: state(t / .8, 1), loop=True, tol=.06, more=[('warn', .32, warn, .04), ('erupt', .30, erupt, .05), ('fade', .5, fade, .05)]); return M

def circle(out):
    """回復の輪。原点 = 石突を突いた所の床。半径約4マスまで広がる"""
    M = Fz('heal_circle', 256, 256); R0 = 16; X = M.ringy('ring', R0, 14, 2.2, .9, lit(MN, 3.6), 235, .5); Y = M.ringy('soft', R0, 10, 3.4, .6, lit(FL, 2.6), 170, .3); P_ = []; W_ = []
    for k in range(6): a = 60 * k; M.rib(f'petal{k}', hz(a, 3, .45), hz(a, 11.5, .45), 2.4 if k % 2 == 0 else 1.3, .7, lit(MN if k % 2 == 0 else FL, 3.4), 225, (0, 1, 0)); P_.append((f'petal{k}', a, k))
    for k in range(5): a = 72 * k + 20; M.tongue(f'wisp{k}', hz(a, 14 + 5 * (k % 2), 1), ((1.8, 2.2, 0, fire(3.8, MN)), (.9, 1.8, 0, fire(2.6, MN)))); W_.append((f'wisp{k}', a, k))
    def fn(t):
        o = {}
        for L, d, top, w in ((X, 0, 4.0, 1), (Y, .16, 3.4, 1)):
            for n, a in L: q = max(0, t - d); e = 1 - (1 - min(1, q / .95)) ** 2.2; g = .12 + (top - .12) * e; f = tr((0, .02), (.001, .02), (.05, 1.2), (.6, 1), (1.05, .02), (2, .02))(q); o[n] = (None, hz(a, R0 * (g - 1)) + [0, 1.2 * math.sin(math.pi * min(1, q / .95)), 0], bar(max(.02, f * (.8 + .9 * e)), g))
        for n, a, k in P_: f = tr((0, .02), (.05, 1.3), (.9, 1), (1.3, .02), (1.4, .02))(t); b = 40 * t; o[n] = (rot((0, -b, 0)) @ rot(M.bones[n]['rot']), hz(a + b, 7.25) - hz(a, 7.25), bar(f, tr((0, .1), (.14, 1.2), (.25, 1), (1.4, 1))(t)))
        for n, a, k in W_: b = .12 + .1 * k; q = max(0, t - b) / .85; f = min(1, q * 6) * max(0, 1 - max(0, q - .55) / .4); o[n] = (rot((0, 200 * q, 12 * sin(q * 2))), hz(a, 5 * q) + [2 * sin(q * 1.5), 26 * min(1.2, q), 0], cl(f))
        return o
    M.finish(out, 'heal', 1.4, fn, tol=.04); return M

def mend(out):
    """味方が癒える光。原点 = 味方の足元。人の大きさ (高さ 32)"""
    M = Fz('soul_mend', 128, 128); X = M.ringy('ring', 9.5, 8, 1.5, .7, lit(MN, 3.6), 230, .4); C = []; S_ = []; K = []
    for j in range(2):
        for k in range(6): a = 180 * j + 62 * k; M.rib(f'band{j}_{k}', hz(a, 9.2, 2 + 5 * k), hz(a + 62, 9.2, 7 + 5 * k), 1.5 - .1 * k, .6, lit(MN if j == 0 else FL, 3.7 - .2 * k), 225, hz(a + 31)); C.append((f'band{j}_{k}', j, k))
    for k in range(6): a = 60 * k; M.tongue(f'soul{k}', hz(a, 8.5, 3), ((1.5, 1.7, 0, fire(3.8, MN)), (.75, 1.3, 0, fire(2.6, MN)))); S_.append((f'soul{k}', a, k))
    for k, (a, y) in enumerate(((35, 17), (155, 23), (275, 13))):
        p = hz(a, 10.5, y); M.bone(f'plus{k}', 'root', p); K.append((f'plus{k}', a, k))
        for i, d in enumerate(((3.3, 1.1, 1.1), (1.1, 3.3, 1.1))): M.C(f'plus{k}', f'c_plus{k}{i}', p - np.array(d) / 2, p + np.array(d) / 2, lit(MN, 4.4))
    def fn(t):
        u = t / 1.3; o = {}
        for n, a in X: g = tr((0, .3), (.15, 1.15), (.8, 1), (1, .8))(u); o[n] = (None, hz(a, 9.5 * (g - 1)), bar(tr((0, .02), (.08, 1.3), (.7, .9), (1, .02))(u), g))
        for n, j, k in C: b = .05 * k; f = tr((0, .02), (b + .001, .02), (b + .12, 1.2), (b + .4, .9), (b + .62, .02), (1, .02))(u); w = 260 * u; R = rot((0, -w, 0)); o[n] = (R @ rot(M.bones[n]['rot']), R @ org(M, n) - org(M, n) + [0, 5 * u, 0], bar(max(.02, f)))
        for n, a, k in S_: b = .08 * k; q = max(0, u - b) / .55; f = min(1, q * 6) * max(0, min(1, (1 - q) * 3)); o[n] = (rot((0, 200 * q, 0)), hz(a + 80 * q, 8.5) - hz(a, 8.5) + [0, 26 * min(1, q), 0], cl(f))
        for n, a, k in K: b = .2 + .12 * k; q = max(0, u - b) / .5; o[n] = (rot((0, 0, 0)), np.array([0, 7 * min(1, q), 0]), cl(tr((0, .02), (.15, 1.35), (.3, 1), (.75, 1), (1, .02), (3, .02))(q)))
        return o
    M.finish(out, 'mend', 1.3, fn, tol=.04); return M

def might(out):
    """強化の印。原点 = 味方の足元。apply -> hold (繰り返し) -> end。頭の上に目の印、胸のまわりを3つの魂火が回る"""
    M = Fz('soul_might', 256, 256); HY = 40.5; M.bone('eye', 'root', (0, HY, 0)); D = [np.array([6.2, 0, 0]), np.array([0, 3.9, 0]), np.array([-6.2, 0, 0]), np.array([0, -3.9, 0])]; c = np.array([0, HY, 0]); X = []; T = []; S_ = []; B = []
    for k in range(4): M.rib(f'lid{k}', c + D[k], c + D[(k + 1) % 4], 1.5, 1.5, lit(FL, 3.8), 245, (0, 0, 1), 'eye', .25)
    [M.C('eye', f'c_eye{k}', c - np.array(d) / 2, c + np.array(d) / 2, pt) for k, (d, pt) in enumerate((((3.4, 3.4, 1.4), lit(FL, 2.6)), ((1.5, 3.0, 2.0), lit(BK, .8))))]
    for k, x in enumerate((-4.2, 0, 4.2)): p = c + [x, 3.4 + (1.6 if k == 1 else 0), 0]; M.tongue(f'lash{k}', p, ((1.5, 2.2 + (k == 1), 0, fire(3.4)), (.8, 1.8, 0, fire(2.3))), 'eye', (0, 0, -x * 6)); S_.append((f'lash{k}', k))
    for j in range(3):                                                                               # 回る魂火
        a = 120 * j; p = hz(a, 12.5, 18); M.bone(f'orb{j}', 'root', p, (0, -a, 0)); T.append((f'orb{j}', a, j))
        for k, (y, w, h, pt) in enumerate(((0, 2.8, 2.6, lit(FL, 4.0)), (2.2, 1.9, 2.2, fire(3.0)), (4.2, 1.0, 2.0, fire(2.1)), (0, 1.3, 3.2 if 0 else 1.3, lit(BK, .8)))): w2 = w if k < 3 else 1.4; q = p + [0, y, 0]; M.C(f'orb{j}', f'c_orb{j}{k}', q - [w2 / 2, h / 2, w2 / 2 if k < 3 else 1.6], q + [w2 / 2, h / 2, w2 / 2 if k < 3 else 1.6], pt); M.cubes[-1]['alpha'] = 240
    X = M.ringy('ring', 11, 9, 1.5, .7, lit(VI, 3.3), 225, .4, gap=4)
    for k in range(4): a = 90 * k + 45; M.cube(f'bit{k}', hz(a, 8, 6), (1.1, .8)[k % 2], lit(FL if k % 2 else VI, 3.5)); B.append((f'bit{k}', a, k))
    def hold(t, on=1., eye=1., r=1.):
        u = t / 2.0; o = dict(eye=(rot((0, 8 * sin(u), 0)), np.array([0, .7 * sin(u), 0]), np.array([1, 1, 1]) * max(.02, eye)))
        for n, k in S_: o[n] = (rot((0, 0, 9 * sin(2 * u + k / 3))) @ rot(M.bones[n]['rot']), None, np.array([1, 1 + .25 * sin(3 * u + k / 3), 1]))
        for n, a, j in T: b = a + 360 * u; o[n] = (rot((0, -b, 0)), hz(b, 12.5 * r, 1.6 * sin(2 * u + j / 3)) - hz(a, 12.5), np.array([1, 1 + .12 * sin(5 * u + j / 3), 1]) * max(.02, on))
        for n, a in X: b = -60 * u * (40 / 60); o[n] = (rot((0, -b, 0)) @ rot(M.bones[n]['rot']), hz(a + b, 11 * r) - hz(a, 11), bar(max(.02, on * (1 + .25 * sin(2 * u + a / 180))), r))
        for n, a, k in B: v = (u + k / 4) % 1; o[n] = (rot((360 * u, 360 * u, 0)), hz(a, 2 * sin(v)) + [0, 24 * v, 0], cl(on * min(1, v * 6) * (1 - v)))
        return o
    apply = lambda t: (lambda u: hold(-.6 * (1 - u) * 2.0 * .5 * (1 + (1 - u)), ez(u * 2.2), tr((0, .02), (.45, .02), (.72, 1.45), (.86, .95), (1, 1))(u), tr((0, 2.4), (.6, .85), (.8, 1.04), (1, 1))(u)))(t / .6)
    end = lambda t: (lambda u: hold(.4 * t, 1 - ez(u), tr((0, 1), (.3, 1.2), (.9, .02), (1, .02))(u), 1 + .7 * u))(t / .4)
    M.finish(out, 'hold', 2.0, hold, loop=True, tol=.05, more=[('apply', .6, apply, .04), ('end', .4, end, .04)]); return M

RN, RR = 13, 27.
def ring(out):
    """大きな炎の輪。原点 = 体の中心軸の床。draw: 杖の先を追って輪が描かれる (体が1周する間) / burst: 石突を突いた瞬間、外へ広がる (半径約5.5マス)"""
    M = Fz('flame_ring', 256, 256); s = 360 / RN; X = []
    for k in range(RN):
        a = -90 + s * (k + .5); M.rib(f'base{k}', hz(a - s / 2, RR, 2.6), hz(a + s / 2, RR, 2.6), 5.2, 2.4, fire(3.9), 240, hz(a)); h = (19, 13, 23, 15)[k % 4]
        M.tongue(f'fire{k}', hz(a, RR, 3.6), ((8.2, h * .5, 0, fire(3.3)), (4.2, h * .54, 1.4 * (-1) ** k, fire(2.3))), r=(0, -a, 0)); X.append((k, a, (k + .5) / RN))
    def seg(o, k, a, u, R, f, h, w=1.):
        """R: 半径の倍率, f: 太さ, h: 高さ, w: 舌の幅"""
        if f < .03: o[f'base{k}'], o[f'fire{k}'] = [(rot(M.bones[n + str(k)]['rot']), hz(a, RR * (R - 1)), cl(.02)) for n in ('base', 'fire')]; return
        o[f'base{k}'] = (rot(M.bones[f'base{k}']['rot']), hz(a, RR * (R - 1)) + [0, 2.6 * (f - 1), 0], np.array([f, 1.0, R])); o[f'fire{k}'] = (rot((6 * sin(2 * u + k * .37), 0, 9 * sin(2 * u + k * .29))) @ rot(M.bones[f'fire{k}']['rot']), hz(a, RR * (R - 1)) + [0, 3.6 * (min(1, f) - 1), 0], np.array([w, max(.02, h * (1 + .28 * sin(3 * u + k * .41))), min(w, 1.3)]))
    def draw(t):
        o = {}
        for k, a, v in X: b = .02 + .46 * v; f = tr((0, .02), (b, .02), (b + .07, 1.35), (b + .16, .85), (.74, .85))(t); g = tr((0, 1), (.52, 1), (.66, .80), (.74, .72))(t); seg(o, k, a, t / .74, g, f, f * tr((0, 1), (.6, 1), (.74, .6))(t), g)
        return o
    def burst(t):
        o = {}; u = t / .95; e = 1 - (1 - u) ** 2.1; f = tr((0, .85), (.05, 1.6), (.4, 1.25), (.75, .6), (.93, .02), (.95, .02))(t); h = tr((0, .6), (.08, 1.9), (.35, 1.75), (.7, 1.3), (.92, .02), (.95, .02))(t)
        for k, a, v in X: R = .72 + 2.6 * e; seg(o, k, a, 1 + u, R, f, h, .72 + .75 * e)
        return o
    M.finish(out, 'burst', .95, burst, tol=.04, more=[('draw', .74, draw, .04)]); return M
if __name__ == '__main__':
    for n, f in dict(flame=flame, bolt=bolt, cast=cast, pillar=pillar, circle=circle, mend=mend, might=might, ring=ring).items():
        if not sys.argv[2:] or n in sys.argv[2:]: f(sys.argv[1])
