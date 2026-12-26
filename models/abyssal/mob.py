"""「冥魂の姿」の敵に共通の道具。元の build_*.py を読みこみ、骨・動き・大きさはそのままで、色を置き換え、割れ目を走らせ、人魂と飾りを足す。
元の動きは同じ関数で焼き直すので、名前・長さ・当たる瞬間は変わらない。足した骨 (wisp_…) は、元の動きすべてに重ねて揺らす"""
import importlib, math, os, sys, uuid
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(HERE); sys.path[:0] = [HERE, TOP]
from palette import FL, SV, OB, fit, hx, soul, hue
from bbgen import Model, rnd, mix, rot, euler
G = None                                                                          # 元の敵の部品の並ぶモジュール (gaol / cathedral / palace)
def load(folder, script, lib):
    """元の敵を組み立てる"""
    global G; sys.path[:0] = [f'{TOP}/{folder}']; m = importlib.import_module(script); G = importlib.import_module(lib); M = m.M; M.n0 = len(M.cubes); M.b0 = {b: (v['parent'], tuple(v['origin'])) for b, v in M.bones.items()}; M.src = M.name
    M.name = 'abyssal_' + M.name; M.ns = uuid.uuid5(uuid.UUID('6f1d3c1e-0000-4000-8000-000000000001'), M.name); M.wisps = []; return M
# ---- 塗り
def keepcut(f, p):
    for k in ('cut', 'holes'):
        if hasattr(p, k): setattr(f, k, getattr(p, k))
    return f
def named(M, names):
    out = [c for c in M.cubes[:M.n0] if any(c['name'] == k or k[-1] == '*' and c['name'].startswith(k[:-1]) for k in names)]; assert out, names; return out
def wrap(M, names, f):
    """名前の合う部品 (〜* は頭が同じもの) の塗りを包む"""
    P = {}
    for c in named(M, names): p = c['paint']; P.setdefault(id(p), keepcut(f(p), p)); c['paint'] = P[id(p)]
def soulfilter(M):
    """塗りの中に直に書かれた青・青緑・橙の光を、明るさはそのまま炎の色へ"""
    P = {}
    def mk(p):
        def f(q):
            c = p(q)
            if c is None or len(c) < 4: return c
            h, d = hue(c); return c if 252 < h < 305 or d < .1 else soul(c)
        return keepcut(f, p)
    for c in M.cubes:
        if c['bone'].startswith(getattr(M, 'keep', ('\0',))): continue                       # 元の色のまま残す所 (大司教の4色の翼)
        p = c['paint']; P.setdefault(id(p), mk(p)); c['paint'] = P[id(p)]
def rift(p, k=3., w=.2, share=.45, seed=0, v=4.2, faces=('north', 'south', 'east', 'west', 'up')):
    """割れ目: なわばりの境目のうち share の割合の線だけが、紫白に光る。まわりは暗く焦げる"""
    def f(q):
        c = p(q)
        if c is None or len(c) > 3 or q.face not in faces or min(q.w, q.h) < 3: return c
        x, y = {'n': (q.x, q.y), 's': (q.x + 40, q.y), 'u': (q.x + 9, q.z)}.get(q.face[0], (q.z + 80, q.y)); x, y = (x + 200) / k, (y + 200) / k; a, b = math.floor(x), math.floor(y)
        P = sorted((math.hypot(x - i - .1 - .8 * rnd(i, j, seed), y - j - .1 - .8 * rnd(i, j, seed + 9)), i, j) for i in range(a - 1, a + 2) for j in range(b - 1, b + 2)); A, B = P[0], P[1]; e = sorted((A[1:], B[1:]))
        if rnd(*e[0], *e[1], seed) >= share: return c
        d = (B[0] - A[0]) * k / 2; return G.lit(G.ramp(FL, v + .8 - 4 * d)) if d < w else mix(c[:3], (6, 4, 12), .6) if d < w + .55 else c
    return f
def crack(M, names, k=3., w=.2, share=.45, seed=0, **o): wrap(M, names, lambda p: rift(p, k, w, share, seed, **o))
class Moved:
    """となりのドットを塗り関数に聞くための写し"""
    def __init__(self, q, di, dj, D=2):
        for k in ('face', 'x', 'y', 'z', 'w', 'h', 'n', 'name'): setattr(self, k, getattr(q, k))
        self.i, self.j = q.i + di, q.j + dj; f = q.face
        if f in ('up', 'down'): self.x -= di / D; self.z += (-dj if f == 'up' else dj) / D
        else:
            self.y -= dj / D
            if f == 'north': self.x -= di / D
            elif f == 'south': self.x += di / D
            elif f == 'east': self.z -= di / D
            else: self.z += di / D
def lit_near(p, q):
    """元から光っている所 (目・鍵穴) や、その暗い縁に近いか"""
    for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1), (2, 0), (-2, 0), (0, 2), (0, -2)):
        r = Moved(q, di, dj)
        if 0 <= r.i < q.w and 0 <= r.j < q.h and (c := p(r)) is not None and len(c) > 3: return True
    return False
def fissure(p, c, n=5, L=6., seed=0, w=.34, faces=('north',), v=5., a0=None, keep=True, lim=330):
    """1点から枝を伸ばす割れ目。中心ほど太く白く、先は紫に細る。白銀の縁と、光っている所のまわりは避ける。c: 中心 (面の横, 高さ。上の面では横, 奥行き)"""
    S = []
    for i in range(n):
        a = (rnd(seed, 1) if a0 is None else a0) * 6.28 + 6.28 * (i + .5 * rnd(seed, i, 2)) / n; x, y = c[0] + .5 * math.cos(a), c[1] + .5 * math.sin(a); l = L * (.6 + .6 * rnd(seed, i, 3)); m = max(2, round(l / 1.6)); t = 0
        for j in range(m):
            b = a + (1.1 if j % 2 else -1.1) * (.35 + .6 * rnd(seed, i, j, 4)); d = l / m; X, Y = x + d * math.cos(b), y + d * math.sin(b); S.append((x, y, X, Y, t, t + d / l)); 
            if j == m // 2 and m > 2: g = b + (1.3 if rnd(seed, i, 5) > .5 else -1.3); S.append((X, Y, X + .32 * l * math.cos(g), Y + .32 * l * math.sin(g), .6, 1.))
            x, y, t = X, Y, t + d / l
    S = np.array(S)
    def near(q):
        x, y = {'n': (q.x, q.y), 's': (q.x, q.y), 'u': (q.x, q.z), 'd': (q.x, q.z)}.get(q.face[0], (q.z, q.y)); P = np.array([x, y]); A, D = S[:, :2], S[:, 2:4] - S[:, :2]; t = np.clip(((P - A) * D).sum(1) / (D ** 2).sum(1), 0, 1); r = np.hypot(*(P - A - D * t[:, None]).T); T = S[:, 4] + (S[:, 5] - S[:, 4]) * t; W = np.maximum(.25, w * (1.15 - T)); k = int((r / W).argmin()); return r[k] / W[k], T[k], r[k]
    def f(q):
        c_ = p(q)
        if c_ is None or len(c_) > 3 or q.face not in faces or sum(c_) > lim: return c_
        u, t, r = near(q)
        if u >= 2.1 or keep and lit_near(p, q): return c_
        return G.lit(G.ramp(FL, v - 2.7 * t - .5 * u)) if u < 1 else mix(c_, (5, 3, 10), .62)
    return f
def seam_(p, paths, w=.6, face='north', v=5.2, hole=0., keep=False):
    """折れ線に沿う大きな割れ目。hole: まん中が抜けて奥が見える幅"""
    S = [(np.array(P[:-1], float), np.array(P[1:], float) - np.array(P[:-1], float), np.array(P[0], float), np.array(P[-1], float)) for P in paths]; back = {'north': 'south', 'south': 'north'}.get(face)
    def f(q):
        c = p(q)
        if c is None or q.face not in (face, back): return c
        if keep and len(c) > 3: return c
        a = np.array([q.z if face in ('east', 'west') else q.x, q.z if face in ('up', 'down') else q.y]); B = (1e9, 1.)
        for A, D, e0, e1 in S: t = np.clip(((a - A) * D).sum(1) / (D ** 2).sum(1), 0, 1); d = np.hypot(*(a - A - D * t[:, None]).T).min(); W = w * min(1, .3 + .14 * min(np.hypot(*(a - e0)), np.hypot(*(a - e1)))) * (1 + .22 * math.sin(1.7 * a[1] + a[0])); B = min(B, (d / W, W))
        u, W = B
        if q.face == back: return None if hole and u < hole else c
        if hole and u < hole: return None
        return G.lit(G.ramp(FL, v - 2.4 * max(0, u - hole) / (1 - hole))) if u < 1 else mix(c[:3], (5, 3, 10), .7) if (u - 1) * W < .55 else c
    if hole: f.cut = True
    return f
def rend(M, names, a, b, seed=0, w=.7, face='north', br=2, amp=1.):
    """a から b へ走る1本のぎざぎざの裂け目と、br 本の枝。a, b: (面の横, 高さ)"""
    a, b = np.array(a, float), np.array(b, float); d = b - a; L = float(np.hypot(*d)); n = max(3, round(L / 2.2)); u = d / L; v = np.array([-u[1], u[0]]); P = [a + d * i / n + v * amp * (0 if i in (0, n) else (1 if i % 2 else -1) * (.35 + .75 * rnd(seed, i, 3))) for i in range(n + 1)]; Q = [[tuple(p) for p in P]]
    for k in range(br): i = 1 + int((n - 1) * (k + .3 + .4 * rnd(seed, k, 5)) / max(1, br)); g = (1 if i % 2 else -1); e = P[i] + v * g * (1.3 + 1.2 * rnd(seed, k, 7)) + u * (.6 + .8 * rnd(seed, k, 9)); Q.append([tuple(P[i]), tuple(e), tuple(e + v * g * .6 + u * 1.3)])
    wrap(M, names, lambda p: seam_(p, Q, w, face, keep=True))
def split(M, names, c, n=5, L=6., seed=0, **o): wrap(M, names, lambda p: fissure(p, c, n, L, seed, **o))
def gleam(M, names, v=0., faces=None):
    """宝石などを、元の明暗のまま光らせる"""
    def g(p):
        def f(q):
            c = p(q); r = c if c is None or faces and q.face not in faces else None
            if c is None or r is not None: return c
            u = max(c[:3]) / 255; return c if max(c[:3]) - min(c[:3]) < 40 else G.lit(G.ramp(FL, .6 + v + 4.8 * u))
        return f
    wrap(M, names, g)
def silver(l=0.): return lambda q: G.ramp(SV, (4.6 if q.face == 'up' else 1.2 if q.face == 'down' else 3.7 - 1.3 * (q.j + .5) / q.h) + l + (.9 if q.i == 0 else -.8 if q.i == q.w - 1 and q.w > 1 else 0) + (rnd(q.i, q.j, q.n) - .5) * .5)
def obs(l=0.): return lambda q: G.ramp(OB, (4.2 if q.face == 'up' else .8 if q.face == 'down' else 3.0 - 1.2 * (q.j + .5) / q.h) + l + (1.0 if q.i == 0 or q.j == 0 else 0) + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .6)
def ember(v=3.6, up=1.6): return lambda q: G.lit(G.ramp(FL, v - up * (1 - (q.j + .5) / q.h) + (rnd(q.i, q.j, q.n) - .5) * .7))
# ---- 部品
def world_at(M, b, p):
    """骨 b の部品の座標 p の、静止時の世界の位置"""
    R, o = G.world(M, b); return o + R @ (np.array(p, float) - M.bones[b]['origin'])
DROP = {2: ['.1.', '12.', '231', '354', '.4.'], 3: ['..1..', '..1..', '.12..', '.231.', '.1342', '13552', '14553', '.244.'], 4: ['...1...', '...1...', '..12...', '..22...', '..131..', '.12421.', '.134531', '1245532', '1355542', '.355553', '..3453.'], 6: ['.....1....', '....1.....', '....11....', '...121....', '...122.1..', '..12321...', '..1234211.', '.12345321.', '.1345543211', '12455554321', '13555555421', '13555555532', '.2455555531', '..34555542.', '...344443..']}
def drop(n):
    """大きな人魂の絵 (幅 n ドット)。根元が丸く、先は揺らいで細る"""
    H = round(n * 1.55); A = [[0.] * n for _ in range(H)]
    for j in range(H):
        u = (H - 1 - j + .5) / H; c = n / 2 + .10 * n * math.sin(3.2 * u + 5.5 * u * u) * u; w = n * .47 * (math.sin(math.pi * min(1, (u + .06) / .5) * .5) if u < .44 else (1 - ((u - .44) / .56) ** 1.25))
        for i in range(n):
            d = abs(i + .5 - c) / max(.3, w * (1 + .16 * (rnd(i // 2, j // 3, n) - .5)))
            if d < 1: A[j][i] = max(1., min(5.4, 5.8 - 3.3 * d ** 1.5 - 3.4 * max(0, u - .18)))
    for k in range(max(2, n // 6)): x, y = int(rnd(k, 1, n) * n * .8 + n * .1), int(rnd(k, 2, n) * H * .3); A[y][x] = A[min(H - 1, y + 1)][x] = max(1.2, A[y][x])
    return A
def soulw(M, parent, name, at, size=3, amp=1., seed=None, flip=False):
    """人魂: 親が傾いても、いつも上へ燃える骨。at: 下のまん中 (親の部品の座標)。size: 幅の目安 (2, 3, 4, 6 = 高さ 2.5, 4, 5.5, 7.5 px。8 以上は幅の px で、高さは約 1.5 倍)"""
    A = DROP[size] if size in DROP else drop(round(size * M.D)); W, H = max(map(len, A)), len(A); D = M.D; at = np.array(at, float); b = 'wisp_' + name; M.bone(b, parent, [float(round(v, 3)) for v in at]); G.twist_(M, b); s = len(M.wisps) * 2.3 if seed is None else seed
    def f(q):
        if q.face not in ('north', 'south'): return None
        i, j = (q.i if (q.face == 'north') != flip else q.w - 1 - q.i), q.j; r = A[j] if j < H else (); c = r[i] if 0 <= i < len(r) else '.'; return None if c in ('.', 0) else G.lit(G.ramp(FL, int(c) - .1 + (rnd(q.i, q.j, 7) - .5) * .5))
    f.cut = True; w, h = W / D, H / D
    for k in range(2): M.C(b, f'w{name}_{"ab"[k]}', at + [-w / 2, .03 * k, -.5 / D], at + [w / 2, h + .03 * k, .5 / D], f, (0, 45 + 90 * k, 0), G.fl(at)); G.share(M, ('drop', size, flip))
    M.wisps.append((b, amp, s)); return b
def spine(M, b, name, p, q, w, tip=None, l=.3, n=(0, 0, 1), glow=False):
    """根元が太く先の細い白銀の角。glow: 先を光らせる"""
    p, q = np.array(p, float), np.array(q, float); m = p + (q - p) * .6; G.seg(M, b, name + '_a', p, m, w, w, silver(l), n, .15); G.seg(M, b, name + '_b', p + (q - p) * .5, q, w * .55, w * .55, ember(4.6) if glow else silver(l + .9), n, 0)
def turned(p, r, o):
    """o を支点に r だけ回した点"""
    return np.array(o, float) + rot(r) @ (np.array(p, float) - np.array(o, float))
def horn(M, b, name, pts, w0, w1, l=.3, tip=True, n=(0, 0, 1)):
    """折れ線に沿って曲がる白銀の角。tip: 先の節が光る"""
    N = len(pts) - 1
    for i, (p, q) in enumerate(zip(pts, pts[1:])): w = w0 + (w1 - w0) * i / max(1, N - 1); w = max(1 / M.D, round(w * M.D) / M.D); G.seg(M, b, f'{name}_{i + 1}', p, q, w, w, ember(4.8, 1.2) if tip and i == N - 1 else silver(l + .25 * i), n, w * .22 if i < N - 1 else 0)
def mirrored(M, start, swap=('right', 'left')):
    """start 番目より後の部品と人魂の骨を、左右に写す"""
    def tw(n):
        m = n.replace(*swap) if swap[0] in n else n
        if m != n and m not in M.bones or n.startswith('wisp_') and (m := n + '_l') not in M.bones: v = M.bones[n]; M.bone(m, tw(v['parent']), [-v['origin'][0], *v['origin'][1:]], [v['rot'][0], -v['rot'][1], -v['rot'][2]]); [M.wisps.append((m, a, s + 1.7)) for b, a, s in list(M.wisps) if b == n]
        return m
    for i in range(start, len(M.cubes)):
        c = M.cubes[i]; M.cubes.append(dict(c, bone=tw(c['bone']), name=c['name'] + '_l', a=[-c['z'][0], *c['a'][1:]], z=[-c['a'][0], *c['z'][1:]], rot=[c['rot'][0], -c['rot'][1], -c['rot'][2]], origin=[-c['origin'][0], *c['origin'][1:]], mirror_of=c['mirror_of'] if c['mirror_of'] is not None else i))
# ---- 動き: 元の動きの関数に、足した骨の揺れと新しい動きを差しこむ
def flicker(M, Z, A, L, loop, t, o, name=''):
    """人魂の揺れ。親の傾きを打ち消して、いつも上へ燃える"""
    e = Z.env(t, L, loop); off = 1 - Z.ease(.5 * L, .82 * L, t) if name == 'death' else 1.
    for i, (b, a, s) in enumerate(M.wisps):
        p = A.B[b]['parent']; R, _ = Z.near_pose(A, o, p); k = 1 + i % 2; g = e * a
        o[b] = (R.T @ Z.rx(7 * g * Z.sn(t, L, k, s)) @ Z.rz(8 * g * Z.sn(t, L, 1, s + 1.3)), R.T @ np.array([0, .35 * g * Z.sn(t, L, 1, s), 0]), np.array([1 - .06 * g * Z.sn(t, L, 2, s), 1 + .14 * g * Z.sn(t, L, 2, s), 1 - .06 * g * Z.sn(t, L, 2, s)]) * off)
def caller(name):
    """いま動きを組み立てている元の関数 (名前 name) の中の変数を見る"""
    f = sys._getframe(1)
    while f and f.f_code.co_name != name: f = f.f_back
    return f.f_locals
def moves(M, Z, fn, more=None, clips=None):
    """Z.fn(M) を、人魂の揺れ (と more(K, name, L, loop, t, o, v)) を重ねて焼く。clips(K, out): 新しい動きを足す"""
    kin0, done0, prop0 = getattr(Z, 'kin', None), getattr(Z, 'done', None), getattr(Z, 'Prop', None)
    def kin(*a, **k):
        K = kin0(*a, **k); c0 = K.clip
        def clip(name, L, loop=False, more_=None, **kw):
            m0 = kw.pop('more', more_)
            def m(t, o, v):
                if m0: m0(t, o, v)
                if more: more(K, name, L, loop, t, o, v)
                flicker(M, Z, K.A, L, loop, t, o, name)
            return c0(name, L, loop, more=m, **kw)
        K.clip = clip; return K
    def done(K, M_, out, *a, **k):
        if clips: clips(K, out)
        return done0(K, M_, out, *a, **k)
    if prop0:
        class Prop(prop0):
            def clip(self, name, L, f, loop=False):
                if not hasattr(self, 'fs'): self.fs = {}
                self.fs[name] = f
                def g(t, st, o):
                    f(t, st, o)
                    if more: more(self, name, L, loop, t, o, st)
                    flicker(M, Z, self.A, L, loop, t, o, name)
                super().clip(name, L, g, loop)
            def done(self, *a, **k):
                if clips: clips(self, self.out)
                return super().done(*a, **k)
        Z.Prop = Prop
    if kin0: Z.kin = kin
    if done0: Z.done = done
    try: return getattr(Z, fn)(M) if isinstance(fn, str) else fn(M)
    finally:
        for n, f in (('kin', kin0), ('done', done0), ('Prop', prop0)):
            if f: setattr(Z, n, f)
def save(M, folder, anims):
    """anims(): 動きを焼く関数。--rest なら静止だけ"""
    soulfilter(M); G.snap(M); O = f'{HERE}/{folder}/{M.name}'; os.makedirs(O, exist_ok=True); G.settle(M); bad = [b for b, v in M.b0.items() if (M.bones[b]['parent'], tuple(M.bones[b]['origin'])) != v]; assert not bad, bad
    M.save(O, anims() if '--rest' not in sys.argv else ()); print(M.name, '部品', len(M.cubes), '元', M.n0, '足した骨', len(M.bones) - len(M.b0))
