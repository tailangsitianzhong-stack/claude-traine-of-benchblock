"""霧の長弓の演出用モデル7つ。使い方: python3 build_mist_fx.py 出力フォルダ [名前...]
aura 弓のまわりを回る霧の輪 (引くと矢に集まる) / sweep 払いの筋 / release 放つ瞬間 / arrow 飛ぶ矢 / rain 矢の雨 / slow 鈍足の霧 / puff 足元の霧"""
import sys
from build_sand_fx import *
MS = [H(h) for h in ('#9c5238', '#cf8159', '#eda57c', '#fbcba0', '#ffe9c8', '#fffaf0')]; FR = [H(h) for h in ('#a83c0e', '#e0701c', '#ffa733', '#ffd15e', '#fff0b0', '#ffffff')]; DK = [H(h) for h in ('#7a4a3c', '#a86e58', '#cf9478', '#e6b697', '#f6d7ba', '#fff0de')]
glow = lambda q: rp(FR, 4.2 + nz(q) * .9); ember = lambda q: rp(FR, 1.7 + nz(q) * 1.4 + dict(up=.7, down=-.7).get(q.face, 0))
fog = lambda P, v: (lambda q: rp(P, v + (rnd(q.i // 5, q.j // 5, q.n, 2) - .5) * .7 + dict(up=.35, down=-.2).get(q.face, 0)))      # 模様の弱い、やわらかい霧
ay = lambda a, r=1., y=0.: np.array([math.cos(math.radians(a)) * r, y, math.sin(math.radians(a)) * r]); lerp = lambda a, b, u: np.array(a, float) * (1 - u) + np.array(b, float) * u
ez = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1, max(0, u)))

def aura(out):
    """原点 = 握り (weapon ボーンの軸)、-Z が弓の上、-Y が矢の飛ぶ向き。弓と一緒に動かす"""
    M = Sx('mist_aura', 256, 256); C0 = np.array([0, 1.6, -2.2]); AX = np.array([0, 0, -2.58]); R = []; M.bone('ring', 'root', C0); M.bone('wisp', 'root', C0); M.bone('coil', 'root', AX); N = 12
    for k in range(N):
        if k in (2, 8): continue
        a = 360 * k / N; M.rib(f'ring_{k}', C0 + ang(a, 7.4), C0 + ang(a + 27, 7.4), 1.25 * (.75 + .35 * (k % 3) / 2), .75, puff(MS, 2.6), 215, (0, 0, 1), 'ring', .1); R.append((f'ring_{k}', k))
    for k in range(6): a = 60 * k + (k // 3) * 20; M.rib(f'wisp_{k}', C0 + ang(a, 5.6) + [0, 0, .9], C0 + ang(a + 26, 5.6) + [0, 0, .9], .6, .45, puff(MS, 3.4), 170, (0, 0, 1), 'wisp', .1)
    H1 = []
    for j in range(2):                                                                            # 矢に巻きつく霧
        P = [AX + ay(180 * j + 50 * k, .9 + 1.5 * k / 7, -4.6 + 1.9 * k) for k in range(8)]
        for k, (a, b) in enumerate(zip(P, P[1:])): c = (a + b) / 2 - AX; M.rib(f'coil{j}_{k}', a, b, 1.0 - .06 * k, .4, puff(MS, 3.9 - .25 * k), 225 - 12 * k, (c[0], 0, c[2]), 'coil', .12); H1.append((f'coil{j}_{k}', k))
    D = []
    for k in range(7): a = 51.4 * k; p = C0 + ang(a, 6.2 + (k % 3) * 1.3) + [0, 0, (3.2, -3.4, 1.2, -1.6)[k % 4]]; M.cube(f'bit_{k}', p, (.95, .5, .75)[k % 3], ember if k % 2 == 0 else puff(MS, 3.2)); D.append((f'bit_{k}', k))
    def state(ring, turn, coil, cturn, ph, push=0.):
        """ring: 輪の広がり 1〜0, turn: 輪の向き, coil: 矢の渦の濃さ, push: 渦が矢の向きへ飛ぶ量"""
        r = max(.12, ring); o = dict(ring=(rot((0, 0, turn)), AX * [0, 0, 0], np.array([r, r, max(.3, ring)])), wisp=(rot((0, 0, -turn)), None, np.array([r, r, max(.3, ring)])), coil=(rot((0, cturn, 0)), np.array([0, -push, 0]), None))
        for n, k in R: o[n] = (None, None, np.array([1 + .14 * sin(ph + k / 5), 1, 1]))
        for n, k in H1: v = max(.02, min(1, coil * 2.2 - k * .16)); o[n] = (None, None, np.array([v, v, 1 if v > .03 else .02]))
        for n, k in D: b = np.array(M.bones[n]['origin']); q = (1 - ring) * (.94 if k % 2 else .86); o[n] = (rot((360 * ph, 0, 360 * ph)), (AX + [0, -2.5 + k, 0] - b) * q + rot((0, 0, turn)) @ (b - C0) * (1 - q) - (b - C0) * (1 - q) + [0, 0, .5 * sin(ph + k * .37) * ring], cl(.25 + .75 * ring))
        return o
    spin = lambda t: state(1, 360 * t / 2.4, 0, 0, t / 2.4)
    gather = lambda t: (lambda u: state(1 - ez(u * 1.05), 360 * (u + 1.5 * u * u) * (2 / 2.5), ez((u - .25) / .7), 720 * u * u, u))(t / 1.0)
    hold = lambda t: (lambda u: state(0, 360 * u, 1, 360 * u, u))(t / .4)
    def release(t): u = t / .5; o = state(ez((u - .15) / .85), 360 * u, max(0, 1 - 3.2 * u), 360 * u, u, 46 * min(u, .35)); return o
    M.finish(out, 'spin', 2.4, spin, loop=True, tol=.03, more=[('gather', 1.0, gather, .03), ('hold', .4, hold, .03, True), ('release', .5, release, .03)]); return M

def sweep(out):
    """払いの筋。原点 = 体の中心軸、足元から弓の高さ。右 (-X) から左へ (返しは左右反転)"""
    M = Sx('mist_sweep', 256, 256); N = 9; A = lambda u: -86 + 170 * u; R = []
    for n, r, w, pt, al in (('edge', 30, 1.7, glow, 245), ('band', 26.4, 5.2, puff(FR, 2.3), 190), ('tail', 21.6, 6.0, puff(MS, 2.6), 120)):
        for k in range(N): s = .35 + .65 * math.sin(math.pi * (.08 + .84 * (k + .5) / N)); M.rib(f'{n}_{k}', hz(A(k / N), r), hz(A((k + 1) / N), r), w * s, 1.2 if n == 'edge' else .8 + .7 * (n == 'tail'), pt, al, (0, 1, 0)); R.append((f'{n}_{k}', (k + .5) / N, dict(edge=0, band=.012, tail=.03)[n]))
    C = []
    for k in range(9): u = (k + .7) / 9.4; a = A(u); n = f'bit_{k}'; M.cube(n, hz(a, 27 - 4 * (k % 2), (1.5, -1.5, .5)[k % 3]), (2.2, 1.4, 2.8)[k % 3], ember if k % 3 == 0 else puff(MS, 3.2), alpha=(255, 190, 170)[k % 3]); C.append((n, a, u, k))
    def fn(t):
        o = {}
        for n, u, d in R: b = .07 * u + d; e = .13 if n[0] != 't' else .2; f = tr((0, .02), (b + 1e-4, .02), (b + .018, 1.15), (b + .06, .9), (b + e, .02), (.34, .02))(t); o[n] = (None, np.array([0, 9 * max(0, t - b) if n[0] == 't' else 0, 0]), np.array([f, 1 if f > .03 else .02, 1 if f > .03 else .02]))
        for n, a, u, k in C: b = .07 * u; q = max(0, t - b); o[n] = (rot((200 * q, 340 * q, 0)), hz(a + 60, 40 * q) + hz(a, 26 * q) + [0, 26 * q, 0], cl(tr((0, .02), (b + 1e-4, .02), (b + .03, 1.1), (.2, .9), (.335, .02), (.34, .02))(t)))
        return o
    M.finish(out, 'flash', .34, fn, tol=.03); return M

def release(out):
    """放つ瞬間。原点 = 弓の渦の玉、-Z が矢の飛ぶ向き"""
    M = Sx('mist_release', 256, 256); X = []; M.star('core', (0, 0, -3), 6.5)
    for a, r, z, w, P, v, al in (('in', 4.4, -9, 1.4, FR, 3.4, 235), ('out', 7.6, -2, 2.3, MS, 2.9, 185)):
        for k in range(9): M.rib(f'{a}_{k}', ang(40 * k - 20, r) + [0, 0, z], ang(40 * k + 20, r) + [0, 0, z], w, .9, puff(P, v), al, ang(40 * k)); X.append((f'{a}_{k}', 40 * k, a, r))
    S0 = []
    for k in range(6): a = 60 * k + 15; M.rib(f'ray_{k}', ang(a, 2.2) + [0, 0, -4], ang(a, 3.6) + [0, 0, -15], .8, .5, puff(FR, 3.2), 225, ang(a)); S0.append((f'ray_{k}', a))
    C = []
    for k in range(8): a = 45 * k + 8; M.cube(f'bit_{k}', ang(a, 3) + [0, 0, -4], (1.5, 1.0, 1.9)[k % 3], ember if k % 2 else puff(MS, 3.4)); C.append((f'bit_{k}', a, k))
    def fn(t):
        u = t / .34; o = dict(core=(rot((0, 0, 200 * t)), None, cl(tr((0, .6), (.03, 1.5), (.09, .7), (.16, .02), (.34, .02))(t))))
        for n, a, g, r in X: b = 0 if g == 'in' else .025; f = tr((0, .3 if b == 0 else .02), (b + .02, 1.2), (b + .1, .85), (.27 + b, .02), (.34, .02))(t); s = tr((0, .35), (b + .04, .9), (.34, 1.75))(t); o[n] = (None, ang(a, r * (s - 1)) + [0, 0, (-22 if g == 'in' else 7) * u], np.array([f, f, s if f > .03 else .02]))
        for n, a in S0: f = tr((0, .5), (.03, 1.2), (.15, .6), (.24, .02), (.34, .02))(t); o[n] = (None, ang(a, 9 * u) + [0, 0, -26 * u], np.array([f, f, tr((0, .5), (.08, 1.5), (.24, .3), (.34, .02))(t)]))
        for n, a, k in C: q = t; o[n] = (rot((400 * q, 300 * q, 0)), ang(a, (50 + 14 * (k % 3)) * q * (1 - 1.2 * q)) + [0, 16 * q, -(14 + 12 * (k % 4)) * q], cl(tr((0, .02), (.03, 1.1), (.2, .8), (.33, .02), (.34, .02))(t)))
        return o
    M.finish(out, 'flash', .34, fn, tol=.03); return M

def dart(M, n, p, par, k=.6, parts=(1, 1, 1)):
    """光る霧の矢 (弓の段階モデルの矢と同じ大きさ)。p = 矢のまんなか、-Z が飛ぶ向き。1つのボーンにまとめる"""
    p = np.array(p, float); M.bone(n, par, p); B = lambda s, z, w, h, l, pt, al=255: (M.C(n, f'c_{n}{s}', p + np.array([-w / 2, -h / 2, z - l / 2]) * k, p + np.array([w / 2, h / 2, z + l / 2]) * k, pt), M.cubes[-1].update(alpha=al))
    B('s', .6, .75, .75, 20.5, ember)
    for j, (z, a, l) in enumerate(((-11.2, .9, 1.1), (-9.9, 2.4, 1.5), (-8.8, 1.2, 1.0))[:2 if parts[0] < 2 else 3]): B(f'h{j}', z, a, .8, l, glow); B(f'i{j}', z, .8, a, l, glow)
    for j, (z, a, l) in enumerate(((7.0, 2.6, 3.4), (9.6, 1.6, 1.4))[:parts[2]]): B(f'v{j}', z, a, .45, l, puff(MS, 3.4), 235); B(f'w{j}', z, .45, a, l, puff(MS, 3.0), 235)
def arrow(out):
    """飛んでいる霧の矢。原点 = 矢のまんなか、-Z が飛ぶ向き。fly: 繰り返し / hit: 当たって霧にほどける"""
    M = Sx('mist_arrow', 256, 256); dart(M, 'arrow', (0, 0, 0), 'root', parts=(2, 1, 2)); M.bone('spin', 'root', (0, 0, 0)); X = []
    for j in range(2): X += M.helix(f'coil{j}', 9, -5.5, 19, .9, 3.4, 180 * j, 480, lambda u: 1.0 + 1.1 * math.sin(math.pi * min(1, .15 + u)), lambda u: puff(MS, 3.9 - 1.6 * u), lambda u: 225 - 160 * u, 'spin', .45)
    D = []
    for k in range(8): n = f'bit_{k}'; M.cube(n, ang(45 * k, 1.6) + [0, 0, 4], (.9, .6, 1.2)[k % 3], ember if k % 2 == 0 else puff(MS, 3.6), alpha=230); D.append((n, k))
    def fly(t):
        u = t / .3; o = dict(spin=(rot((0, 0, -360 * u)), None, None))
        for n, v in X: o[n] = (None, None, np.array([1 + .18 * sin(u - v * 2), 1, 1]))
        for n, k in D: v = (u + k * .381966) % 1; o[n] = (rot((0, 0, 180 * v)), ang(45 * k, 3.2 * v) + [0, 0, 24 * v], cl(min(1, v * 8) * (1 - v) * 1.2))
        return o
    def hit(t):
        u = t / .4; o = fly(0); o['spin'] = (rot((0, 0, -300 * u)), np.array([0, 0, -6 * u]), None); o['arrow'] = (None, np.array([0, 0, -2.5 * min(1, u * 6)]), cl(1 - ez((u - .25) / .45)))
        for n, v in X: r, p, q = o[n]; b = np.array(M.bones[n]['origin']) * [1, 1, 0]; f = max(.02, 1 - max(0, u * 1.35 - .3 * v)); o[n] = (None, b * 3.6 * ez(u * 1.2) + [0, 0, -(b @ b) * .2 * u - 12 * v * u], q * [f, 1 if f > .03 else .02, min(1.9, 1 + u) if f > .03 else .02])
        for n, k in D: r, p, q = o[n]; o[n] = (rot((300 * u, 0, 260 * u)), p * (1 - ez(u * 3)) + ang(45 * k, (15 + 5 * (k % 3)) * (1 - (1 - u) ** 2)) + [0, 0, -4 + 5 * (k % 3) * u - 4 * ez(u * 3)], np.maximum(.02, q * (1 - ez(u * 8)) + 1.5 * ez(u * 8) * (1 - u ** 2)))
        return o
    M.finish(out, 'fly', .3, fly, loop=True, tol=.03, more=[('hit', .4, hit, .03)]); return M

def rain(out):
    """矢の雨。原点 = 落とす所の地面のまんなか。start -> fall (繰り返し) -> end。半径は約 2.5 マス"""
    M = Sx('mist_rain', 256, 256); N = 10; L = .8; FALL = .3; TOP = 74; A = []; TILT = rot((-90 + 12, 0, 0)); go = TILT @ [0, 0, -1.]
    for k in range(N):
        r = (6, 30, 20, 34, 13, 27, 37, 22, 31, 10)[k]; p = hz(137.5 * k + 20, r, 5.5); n = f'fall_{k}'; q = euler(TILT); M.bone(n, 'root', p, q); B = lambda s, z, w, h, l, pt, al=255: (M.C(n, f'c_{n}{s}', p + [-w / 2, -h / 2, z - l / 2], p + [w / 2, h / 2, z + l / 2], pt), M.cubes[-1].update(alpha=al))
        B('s', -.6, .95, .95, 14, lambda q, z0=p[2]: glow(q) if q.z < z0 - 5 else ember(q)); B('t', 9, 1.9, 1.9, 10, puff(MS, 3.2), 140); A.append((n, p, k))
    G = []
    for k in range(10): a = 36 * k; M.rib(f'mark_{k}', hz(a - 19, 40, .7), hz(a + 13, 40, .7), 2.2, .8, puff(FR if k % 2 else MS, 2.8), 190, (0, 1, 0)); G.append((f'mark_{k}', a))
    P = []
    for n, p, k in A: m = f'splash_{k}'; M.cube(m, p * [1, 0, 1] + [0, 1.6, 0], (9.5, 1.5, 8), fog(MS, 3.3), alpha=140, r=(0, 31 * k, 0)); P.append((m, k))
    def state(t, alive, g):
        """t: 繰り返しの中の秒 (負もよい), alive(落ち始めた秒) -> 出すか, g: 地面の印の濃さ"""
        o = {}
        for (n, p, k), (m, _) in zip(A, P):
            b = L * k / N; s0 = b + L * math.floor((t - b) / L + 1e-9); w = t - s0; ok = alive(s0); back = -go * (TOP * (1 - w / FALL)) if w < FALL else 0 * go; f = 0 if not ok else min(1, w * 14) if w < FALL else max(0, 1 - (w - FALL - .12) / .12)
            o[n] = (None, back + [0, 0, 0], np.array([max(.02, f)] * 3)); z = w - FALL; c = 0 if not ok or z < 0 else tr((0, .2), (.05, 1.0), (.22, 1.5), (.42, .02), (9, .02))(z); o[m] = (rot((0, 90 * max(0, z), 0)), np.array([0, 3.5 * min(.42, max(0, z)), 0]), np.array([max(.02, c), max(.02, c * (1 if z < .2 else .8)), max(.02, c)]))
        for n, a in G: v = g * (1 + .18 * sin(2 * t / L + a / 180)); o[n] = (None, hz(a, 40 * (min(1, g) - 1) * .7), np.array([max(.02, v), 1 if g > .02 else .02, max(.02, g)]))
        return o
    M.finish(out, 'fall', L, lambda t: state(t, lambda s0: True, 1), loop=True, tol=.04, more=[('start', .3, lambda t: state(t - .3, lambda s0: s0 >= -.3 - 1e-6, ez(t / .2)), .03), ('end', .75, lambda t: state(t, lambda s0: s0 < -1e-6, 1 - ez((t - .2) / .5)), .03)]); return M

def slow(out):
    """鈍足の霧。原点 = 着弾した地面。burst -> drift (繰り返し) -> fade。低く広がる霧、半径は約 3.5 マス"""
    M = Sx('slow_mist', 256, 256); U = []; X = []; C = []; TN = dict(low=1, mid=-1, high=1, band=2); L0 = 3.0
    for b in TN: M.bone(b, 'root', (0, 0, 0))
    for h, (b, n, r, y, s0, P, v, al) in enumerate((('low', 10, 40, 1.9, 27, MS, 2.8, 95), ('mid', 7, 24, 3.6, 25, MS, 3.3, 100), ('high', 4, 11, 5.6, 21, MS, 3.8, 95))):
        for k in range(n): a = 360 / n * (k + .5 * (h % 2)) + 11 * math.sin(5 * k); d = (0, 6, -5, 3)[k % 4]; s = s0 * (1, .8, 1.15, .9, .72)[k % 5]; M.cube(f'{b}_{k}', hz(a, r + d, y + (0, 1.0, -.5, 1.5)[(k * 3) % 4]), (s, s * .11, s * .82), fog(P, v - .4 * (k % 2) + .3 * (k % 3 == 0)), b, al + (0, 20, -12, 8)[k % 4], (3 * math.sin(3 * k), 53 * k % 90, 3 * math.cos(2 * k))); U.append((f'{b}_{k}', a, k))
    for h, (a0, y, r, P, v) in enumerate(((0, 2.2, 53, MS, 3.4), (180, 5.5, 34, FR, 2.9))):
        for k in range(6): q = lambda j: hz(a0 + 25 * j, r - 1.6 * j, y + .8 * j); M.rib(f'band{h}_{k}', q(k), q(k + 1), 5.6 * (1 - .12 * k), .8, puff(P, v), 185 - 16 * k, (0, 1, 0), 'band'); X.append((f'band{h}_{k}', k, h))
    for k in range(7): a = 51.4 * k + 20; M.cube(f'bit_{k}', hz(a, 44 - 9 * (k % 4), 6 + 4 * (k % 3)), (2.2, 1.4, 2.8)[k % 3], ember, 'band'); C.append((f'bit_{k}', a, k))
    org = lambda n: np.array(M.bones[n]['origin'], float)
    def drift(t):
        u = t / L0; o = {b: (rot((0, 360 * n * u, 0)), None, None) for b, n in TN.items()}
        for n, a, k in U: w = 2 * math.pi * (u + k * .381966); g = 1 + .10 * math.sin(2 * w); o[n] = (None, hz(a, 2.6 * math.sin(w)) + [0, .9 * math.cos(w + k), 0], np.array([g, 1 + .2 * math.sin(w + 1), g]))
        for n, k, h in X: o[n] = (None, None, np.array([1 + .18 * math.sin(2 * math.pi * (u * 2 - k / 5 + h / 2)), 1, 1]))
        for n, a, k in C: o[n] = (rot((360 * u, 0, 360 * u)), np.array([0, 2.6 * math.sin(2 * math.pi * (u + k * .37)), 0]), None)
        return o
    def burst(t):
        u = t / .6; e = 1 - (1 - u) ** 3; o = drift(0)
        for b, n in TN.items(): o[b] = (rot((0, -110 * n * (1 - e), 0)), None, None)
        for n, a, k in U: R, p, s = o[n]; f = min(1, max(.02, (u - .02 * (k % 6)) * 3.2)); hgt = 1 + 1.6 * (1 - e); o[n] = (R, p - org(n) * [.9 * (1 - e), 0, .9 * (1 - e)] + [0, 11 * math.sin(math.pi * min(1, u * 1.15)) * (k % 3 == 0) * (1 - u), 0], s * [f, f * hgt, f])
        for n, k, h in X: R, p, s = o[n]; f = max(.02, min(1, (u - .05 * h) * 4 - .1 * k)); o[n] = (None, org(n) * [1, .6, 1] * -(1 - e) * .84, s * [f, 1 if f > .03 else .02, .2 + .8 * e])
        for n, a, k in C: R, p, s = o[n]; o[n] = (rot((-400 * (1 - e), 0, -260 * (1 - e))), p - org(n) * [1, 0, 1] * (1 - e) * .88 + [0, 20 * math.sin(math.pi * e), 0], cl(min(1, u * 6)))
        return o
    def fade(t):
        u = t / .8; o = drift(0)
        for b, n in TN.items(): o[b] = (rot((0, 90 * n * u * (1 - .35 * u), 0)), None, None)
        for n, a, k in U: R, p, s = o[n]; f = max(.02, 1 - max(0, u * 1.4 - .4 * ((k * 7) % 11) / 11)); o[n] = (R, p + hz(a, 9 * u) + [0, 3 * u, 0], s * [min(1.1, .35 + f) if f > .02 else .02, f, min(1.1, .35 + f) if f > .02 else .02] if f > .35 else s * f)
        for n, k, h in X: R, p, s = o[n]; f = max(.02, 1 - max(0, u * 1.7 - .1 * (5 - k))); o[n] = (None, org(n) * [.12, 0, .12] * u, s * [f, 1 if f > .03 else .02, 1])
        for n, a, k in C: R, p, s = o[n]; o[n] = (rot((200 * u, 0, 260 * u)), p + [0, 9 * u, 0], cl(1 - u ** 2))
        return o
    M.finish(out, 'burst', .6, burst, tol=.03, more=[('drift', L0, drift, .04, True), ('fade', .8, fade, .03)]); return M

def puffs(out):
    """跳ぶ時・着地の足元の霧。原点 = 足元、-Z が前 (霧は前へ吹き出す)"""
    M = Sx('mist_puff', 256, 256); X = []; G = []
    for k in range(9): a = -100 + 25 * k; s = (9, 7, 10.5)[k % 3]; M.cube(f'puff_{k}', hz(a, 6, 1.4 + .7 * (k % 3)), (s, s * .2, s * .85), fog(MS, 3.4 - .4 * (k % 2)), alpha=(150, 130, 140)[k % 3], r=(0, 37 * k, 0)); X.append((f'puff_{k}', a, k))
    for k in range(8): a = 45 * k; M.rib(f'ring_{k}', hz(a - 23, 9, .8), hz(a + 23, 9, .8), 2.4, .8, puff(FR, 2.9), 200, (0, 1, 0)); G.append((f'ring_{k}', a))
    for k in range(5): M.cube(f'bit_{k}', hz(-80 + 40 * k, 5, 2), (1.5, 1.0, 1.9)[k % 3], ember)
    def fn(t):
        u = t / .42; e = 1 - (1 - u) ** 2; o = {}
        for n, a, k in X: o[n] = (rot((0, 70 * u, 0)), hz(a, (17 + 5 * (k % 3)) * e) + [0, (3 + 2 * (k % 2)) * u, 0], cl(tr((0, .3), (.06, 1.05), (.2, .9), (.41, .02), (.42, .02))(t)))
        for n, a in G: g = .6 + 1.7 * e; f = tr((0, .5), (.05, 1.1), (.18, .6), (.3, .02), (.42, .02))(t); o[n] = (None, hz(a, 9 * (g - 1)), np.array([f, 1 if f > .03 else .02, g if f > .03 else .02]))
        for k in range(5): a = -80 + 40 * k; o[f'bit_{k}'] = (rot((360 * u, 0, 200 * u)), hz(a, (24 + 6 * (k % 3)) * e) + [0, 34 * u - 34 * u * u, 0], cl(tr((0, .3), (.05, 1), (.3, .8), (.41, .02), (.42, .02))(t)))
        return o
    M.finish(out, 'step', .42, fn, tol=.03); return M
if __name__ == '__main__':
    for n, f in dict(aura=aura, sweep=sweep, release=release, arrow=arrow, rain=rain, slow=slow, puff=puffs).items():
        if not sys.argv[2:] or n in sys.argv[2:]: f(sys.argv[1])
