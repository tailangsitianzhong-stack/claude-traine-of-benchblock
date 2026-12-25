"""防具モデルの共通の道具。プレイヤーの体 (幅4の腕) に合わせた modded_entity を作る。
座標: 正面 -Z、+X がキャラの右、足元 y=0、頭のてっぺん y=32。ボーンは HumanoidModel と同じ名前と軸。"""
import json, math, os, sys
import numpy as np
from types import SimpleNamespace as NS
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/..')
from bbgen import Model, rot, euler, rnd, mix
from bbanim import Rig, bake
BONES = dict(head=(0, 24, 0), body=(0, 24, 0), right_arm=(5, 22, 0), left_arm=(-5, 22, 0), right_leg=(1.9, 12, 0), left_leg=(-1.9, 12, 0))
EM = [(5, 42, 42), (8, 80, 64), (16, 126, 88), (36, 176, 110), (84, 226, 142), (178, 255, 196)]       # 翠の結晶
GL = [(16, 116, 78), (34, 178, 96), (84, 232, 120), (166, 255, 160), (236, 255, 220)]                  # 光
GO = [(84, 50, 22), (138, 90, 32), (190, 136, 50), (228, 182, 84), (252, 226, 148)]                    # 金
WO = [(42, 27, 20), (72, 48, 34), (106, 74, 50), (142, 104, 70)]                                       # つる
LE = [(24, 52, 28), (44, 90, 40), (76, 134, 54), (128, 180, 82)]                                       # 葉
MO = [(50, 78, 28), (86, 120, 40), (130, 160, 60)]                                                     # 苔
DK = [(5, 22, 27), (8, 36, 40), (14, 56, 54), (22, 80, 68)]                                            # 中の暗がり
def ramp(cs, v): v = max(0, min(len(cs) - 1.001, v)); i = int(v); return mix(cs[i], cs[i + 1], v - i)
def lit(c): return (*c[:3], 1)
unit = lambda v: np.asarray(v, float) / np.linalg.norm(v)
def side(q): return dict(up=.7, north=.25, south=.05, east=0, west=-.1, down=-.9)[q.face]
def border(q): return min(q.i, q.j, q.w - 1 - q.i, q.h - 1 - q.j)
def basis(d, out=None):
    """y 軸が d、z 軸がなるべく out を向く回転"""
    y = unit(d); o = np.array(out if out is not None else ((0, 0, 1) if abs(y[2]) < .9 else (1, 0, 0)), float); z = o - (o @ y) * y
    if np.linalg.norm(z) < 1e-3: o = np.array((1., 0, 0)); z = o - (o @ y) * y
    z = unit(z); return np.stack([np.cross(y, z), y, z], 1)
# ---- 塗り
def crys(base=2.2, glow=.0, top=1.2, span=10):
    """結晶: 縦の稜線で明るい面と暗い面に分かれ、縁が白く光る。先 (上) ほど明るい。glow: 光るドットを増やす"""
    def f(q):
        g = 1 - q.j / max(1, min(q.h - 1, span * 2)) if q.face not in ('up', 'down') else .8; m = q.w * (.38 + .24 * rnd(q.n, q.h, 5)) + (q.j * .12 if q.n % 2 else -q.j * .1)
        left = q.i < m; v = base + (.75 if left else -.6) + top * max(-.3, g - .35) + side(q) * .8 + (rnd((q.i + q.j) // 3, (q.i - q.j) // 3, q.n) - .5) * .7 + (rnd(q.i, q.j, q.n) - .5) * .2
        if min(q.w, q.h) > 3 and (border(q) == 0 and (q.face in ('up',) or q.j == 0 or q.i in (0, q.w - 1)) and rnd(q.i // 2, q.j // 2, q.n, 7) > .22): v = max(v + 1.1, 3.4)
        elif min(q.w, q.h) > 4 and abs(q.i - m) < .6: v += .9
        c = ramp(EM, v); return lit(c) if v > 4.05 - glow else c
    return f
def block(base=1.9, inner=None, moss=0, crack=0):
    """鎧の板: 大きな切子の面。inner: 体の側の面 (暗く塗る), moss: 上の縁に垂れる苔, crack: 光るひび"""
    def f(q):
        if q.face == inner or q.face == 'down': return ramp(DK, 1.1 + (rnd(q.i // 2, q.j // 2, q.n) - .5) * 1.2)
        if moss and q.j < 1 + 3.4 * moss * rnd(q.i // 2, q.n, 3) and rnd(q.i // 3, q.n, 4) < moss: return ramp(MO, .8 + 1.2 * rnd(q.i, q.j, q.n) - .1 * q.j)
        a, b = math.floor((q.i * .8 + q.j * .55) / 4.2 + rnd(q.n)), math.floor((q.i * .5 - q.j * .85) / 4.8 + rnd(q.n, 2)); v = base + (rnd(a + 50, b + 50, q.n) - .5) * 1.7 + side(q) * .8 + (.3 - .6 * q.j / max(1, q.h)) + (rnd(q.i, q.j, q.n) - .5) * .2
        if crack and min(q.w, q.h) > 4:
            s = abs(q.i - q.w * (.3 + .4 * rnd(q.n, 9)) - 1.7 * math.sin(q.j * .8 + q.n) - (q.j % 5 > 2)); 
            if s < .55 and rnd(q.j // 3, q.n, 6) < crack: return lit(ramp(GL, 2.6 + rnd(q.i, q.j)))
        if min(q.w, q.h) > 2 and border(q) == 0 and (q.j == 0 or q.i == 0): v = max(3.5, v + 1.2)
        elif min(q.w, q.h) > 2 and border(q) == 0: v -= .7
        return ramp(EM, v)
    return f
def under(veins=1.):
    """体に沿う暗い下地と、光る脈"""
    def f(q):
        if veins and q.face not in ('up', 'down'):
            s = abs(q.i - q.w * .5 - 1.6 * math.sin(q.j * .55 + F_(q)) - (1 if q.j % 7 > 4 else 0)); t = abs(q.i - q.w * .5 - (q.j % 9 - 4) * .9 * (1 if (q.j // 9 + F_(q)) % 2 else -1))
            if s < .6: return lit(ramp(GL, 2.4 + rnd(q.i, q.j, 4)))
            if t < .6 and rnd(q.j // 9, F_(q), q.n) < .6 * veins: return lit(ramp(GL, 1.2 + rnd(q.i, q.j, 5)))
            if s < 1.7: return ramp(EM, 1.5 + rnd(q.i, q.j) * .5)
        return ramp(EM, .75 + (rnd(q.i // 2, q.j // 2, q.n, F_(q)) - .5) * .9)
    return f
F_ = lambda q: ('north', 'south', 'east', 'west', 'up', 'down').index(q.face)
def gold(q):
    e = min(q.w, q.h) > 2 and border(q) == 0; return ramp(GO, 2.35 + side(q) * 1.0 + (rnd((q.i + q.j) // 3, q.n) - .5) * .8 + (rnd(q.i, q.j, q.n) - .5) * .3 + ((.9 if q.i == 0 or q.j == 0 else -.8) if e else 0))
def spike(q): return ramp(GO, 3.4 - 1.5 * (q.j / max(1, q.h - 1)) + side(q) * .5 + (rnd(q.i, q.j, q.n) - .5) * .4)
def pin(q): u = min(q.j, q.h - 1 - q.j) / 2; return ramp(GO, 3.4 - .5 * min(u, 3) + side(q) * .5 + (rnd(q.i, q.j, q.n) - .5) * .4)
def wood(q): return ramp(WO, 1.7 + side(q) * .9 + (rnd(q.i, q.j // 3, q.n) - .5) * 1.3)
def root(q): return ramp(GO, 1.9 + side(q) * .8 + (rnd(q.i, q.j // 3, q.n) - .5) * 1.0)
def shine(q): return lit(ramp(GL, 2.1 + side(q) * .6 + (rnd(q.i, q.j // 2, q.n) - .5) * 1.4))
def leaf(q):
    """平たい葉。角を抜いて葉の形にする"""
    if q.face not in ('north', 'south'): return None
    x, y = abs(q.i - (q.w - 1) / 2) / (q.w / 2), q.j / max(1, q.h - 1)                                # y: 0 が葉先
    if x > (.34 + 1.5 * y if y < .45 else 1.0 if y < .8 else .5): return None
    return ramp(LE, 1.9 + (.9 if x < .2 else -.25 if q.i > q.w / 2 else .25) - .5 * y + (rnd(q.i, q.j, q.n) - .5) * .4)
def moss(q): return ramp(MO, 1.0 + side(q) * .4 + (rnd(q.i, q.j, q.n) - .5) * 1.4)
def mossy(q):
    """垂れる苔。下の縁はぎざぎざ"""
    if q.face in ('up', 'down'): return moss(q)
    x = q.i if q.face in ('north', 'south') else 0
    return None if q.j > q.h * (.45 + .6 * rnd(x, q.n, q.face in ('north', 'south'), 5)) else ramp(MO, 1.5 - 1.1 * q.j / q.h + (rnd(q.i, q.j, q.n) - .5) * 1.1)
def fac(q):
    """4つの切子のどれか (0 左上, 1 右上, 2 右下, 3 左下。45度回した宝石では上から時計回り)"""
    a, b = (q.i + .5) / q.w - .5, (q.j + .5) / q.h - .5; return (0 if a < 0 else 1) if b < 0 else (3 if a < 0 else 2)
def tri(q):
    a, b = (q.i + .5) / q.w - .5, (q.j + .5) / q.h - .5; return (0 if a < 0 else 2) if abs(a) > abs(b) + 1e-6 else (1 if b < 0 else 3)
def core(q): f = tri(q); return lit(ramp(GL, (3.0, 3.7, 1.7, 2.3)[f] + (rnd(q.i, q.j, q.n) - .5) * .4))
def gemp(q):
    """枠の中・浮く宝石: 4つの切子に、光る稜線"""
    f = tri(q); a, b = abs(q.i - (q.w - 1) / 2), abs(q.j - (q.h - 1) / 2); v = (3.3, 4.2, 1.7, 2.5)[f] + side(q) * .4
    if min(q.w, q.h) > 3 and abs(a - b) < .6 and a < q.w * .5: v = 4.6 if f in (0, 1) else 3.6
    if min(q.w, q.h) > 4 and border(q) == 0 and f in (2, 3): v -= .5
    c = ramp(EM, v); return lit(c) if v > 3.2 else c
def hgold(h):
    """輪の金: 上の縁が明るく、下の縁が暗い"""
    def f(a, y, kind, q):
        v = (2.75 + (.6 if q.d < .3 else -.9 if q.d > q.t - .3 else 0) if kind == 'cap' else 2.4 + (.8 if y > h / 2 - .5 else -.7 if y < .5 - h / 2 else 0)) + (rnd(q.seg, 3) - .5) * .7 + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .35
        return ramp(GO, v)
    return f
leaf.holes = mossy.holes = True
def simplify(P, tol):
    """折れ線から、外しても曲がりが tol 以上ずれない点を除く (Douglas-Peucker)"""
    P = [np.asarray(p, float) for p in P]; a, b = P[0], P[-1]; d = b - a; L = d @ d; D = [np.linalg.norm(p - a - d * np.clip((p - a) @ d / L, 0, 1)) if L > 1e-9 else np.linalg.norm(p - a) for p in P]; i = int(np.argmax(D))
    return [a, b] if D[i] <= tol else simplify(P[:i + 1], tol)[:-1] + simplify(P[i:], tol)
def prune(M, start, names):
    """見えない部品を外す (names)。テクスチャの元になっている部品なら、同じ絵を使う次の部品を元にする"""
    names = set(names); gone = {i for i in range(start, len(M.cubes)) if M.cubes[i]['name'] in names}
    for i in sorted(gone):
        K = [j for j, c in enumerate(M.cubes) if c['mirror_of'] == i and j not in gone]
        if not K: continue
        S_ = [j for j in K if M.cubes[j].get('same')]; k = max(S_ or K, key=lambda j: M.size(M.cubes[j])[1])
        for j in K: M.cubes[j]['mirror_of'] = k
        M.cubes[k]['mirror_of'] = None
    keep = [i for i in range(len(M.cubes)) if i not in gone]; new = {o: n for n, o in enumerate(keep)}; M.cubes[:] = [M.cubes[i] for i in keep]
    for c in M.cubes: c['mirror_of'] = None if c['mirror_of'] is None else new[c['mirror_of']]
    M.T = {}
class Armor(Model):
    def __init__(self, name, uv=128, uvh=None, D=2):
        super().__init__(name, uv, 2 * D, uvh=uvh); self.fine = 2 * D; self.base = D; self.bone('root', None, (0, 0, 0)); self.T = {}; self.names = set()
        for b, o in BONES.items(): self.bone(b, 'root', o)
        self.bone('hat', 'head', BONES['head'])
    extra = 0                                                          # あとから足した飾りの数。元の部品の大きさの変え方を、飾りがない時と同じにする (sunkit.py)
    snap = False                                                      # True: 箱の大きさをドットの目 (0.5) にそろえる。端数があると、隣の面の色がドット1列ぶんはみ出す
    def C(self, b, name, *a, **k):
        if self.snap:
            p, q = np.array(a[0], float), np.array(a[1], float); m, d = (p + q) / 2, q - p; d = np.where(d < .4, d, np.maximum(.5, np.round(d * 2 + 1e-6) / 2)); a = ((m - d / 2).tolist(), (m + d / 2).tolist(), *a[2:])
        while name in self.names: name += '_'
        self.names.add(name)
        if 'inflate' not in k: k['inflate'] = round(((len(self.cubes) - self.extra) % 4) * .02, 3)              # 隣どうしの面が同じ平面に来てちらつかないように、大きさをわずかに変える
        k.setdefault('dens', self.base); super().C(b, name, *a, **k)
    def free(self, n):
        while n in self.names: n += '_'
        self.names.add(n); return n
    def put(self, b, name, a, z, paint, key=None, rot=(0, 0, 0), origin=None, **k):
        """key があれば、同じ key・同じ幅と奥行きの部品とテクスチャを共用する (長さは短くてもよい)"""
        self.C(b, name, a, z, paint, rot, origin, **k); c = self.cubes[-1]
        if key is not None:
            w, h, d = self.size(c); L = self.T.setdefault((key, w, d), [])
            for i, H in L:
                if h <= H + 1e-6: c['mirror_of'] = i; c['same'] = True; return c
            L.append((len(self.cubes) - 1, h))
        return c
    def bar(self, b, name, p, q, w, t, paint, out=None, key=None, ext=0., **k):
        """p から q への棒。w: 横幅, t: out の向きの厚み"""
        p, q = np.array(p, float), np.array(q, float); L = round((np.linalg.norm(q - p) + 2 * ext) * 4) / 4 or .25; c = (p + q) / 2
        return self.put(b, name, c - [w / 2, L / 2, t / 2], c + [w / 2, L / 2, t / 2], paint, key, euler(basis(q - p, out)), c.tolist(), **k)
    def tip(self, b, name, p, d, a, paint, key=None, out=None):
        """角を d に向けた立方体 (どこから見てもとがって見える先)。p: 立方体の中心"""
        p = np.array(p, float); s = basis((1, 1, 1), (0, 0, 1)); R = basis(d, out) @ s.T; return self.put(b, name, p - a / 2, p + a / 2, paint, key, euler(R), p.tolist())
    def crystal(self, b, name, p, d, L, w, paint=None, key='cr', roll=0, sink=0.):
        """根元 p から d へ伸びる結晶 (胴・細い節・とがった先)"""
        p, d = np.array(p, float), unit(d); R = basis(d); out = R @ [math.sin(math.radians(roll)), 0, math.cos(math.radians(roll))]; at = lambda s: p + d * s; h = lambda v: round(v * 4) / 4; w = h(w); m = max(.5, h(w * .68)); a = h(w * .56) or .25; pt = paint or crys()
        tp = crys(3.0, .3) if paint is None else pt
        if w < 2.1: e = m if w < 1.6 else 1.0 if w < 1.9 else 1.25; self.bar(b, name, at(-sink), at(L - w * .95), w, w, pt, out, key); self.bar(b, name + '_m', at(max(-sink, L - w * .95 - .5)), at(L), e, e, tp, out, key + 'm'); return
        self.bar(b, name, at(-sink), at(L - w * 1.45), w, w, pt, out, key); self.bar(b, name + '_m', at(max(-sink, L - w * 1.45 - .5)), at(L - w * .62), h(w * .74), h(w * .74), pt, out, key + 'm'); self.bar(b, name + '_t', at(L - w * .62 - .5), at(L if w < 2.6 else L - w * .22), h(w * .48), h(w * .48), tp, out, key + 't')
        if w >= 2.6: self.bar(b, name + '_p', at(L - w * .22 - .4), at(L + w * .16), h(w * .24), h(w * .24), tp, out, key + 'p')
    def shard(self, b, name, c, w, L, d=(0, 1, 0), paint=gemp, roll=0, key='sh'):
        """浮く両とがりの宝石"""
        c, d = np.array(c, float), unit(d); R = basis(d); out = R @ [math.sin(math.radians(roll)), 0, math.cos(math.radians(roll))]; h = lambda v: max(.5, round(v * 4) / 4)
        for s, k, l in (('', 1, .42), ('_m', .66, .74), ('_t', .33, 1)) if w > 1.3 else (('', 1, .55), ('_m', .6, 1)): self.bar(b, name + s, c - d * L * l / 2, c + d * L * l / 2, h(w * k), h(w * k), paint, out, key)
    def thorn(self, b, name, p, d, L, w=.75):
        p, d = np.array(p, float), unit(d); u = round(w * .5 * 4) / 4
        if w < .9: self.bar(b, name, p - d * .3, p + d * L, .5, .5, spike, None, 'th1'); return
        self.bar(b, name, p - d * .3, p + d * L * .5, w, w, spike, None, 'th'); self.bar(b, name + '_t', p + d * L * .3, p + d * L, u, u, spike, None, 'tht')
    def hoop(self, b, name, c, rx, rz, h, paint, n=12, t=.75, arcs=((0, 360),), R=None):
        """八角・十二角・六角の輪を、角度を変えて重ねた 2〜3 個の箱で作る。箱の横の面のうち輪になる所だけを塗り、残りは透明 (切り抜き)。上下のふたは1つ目の箱に塗る。
        rx, rz: 外側の面までの距離, t: 見かけの厚み, arcs: 描く角度の範囲 (0 = 前、90 = 右), paint(角度, 中心からの高さ, 'side'|'cap', q)"""
        c = np.array(c, float); R = np.eye(3) if R is None else R; sn, cs = lambda a: math.sin(math.radians(a)), lambda a: math.cos(math.radians(a)); H = lambda a: round(math.hypot(rx * sn(a), rz * cs(a)) * 4) / 4; h = round(h * 2) / 2 or .5; t = max(t, .5)        # 大きさをドットの目にそろえる (面の境目がにじまない)
        N = [(sn(360 * j / n), -cs(360 * j / n), H(360 * j / n)) for j in range(n)]
        def make(k):
            th = 360 * k / n
            def f(q):
                x, z = q.x - c[0], q.z - c[2]
                X = x * cs(th) - z * sn(th); Z = x * sn(th) + z * cs(th)
                if q.face in ('up', 'down'):
                    if k or any(X * u + Z * v > g + .02 for u, v, g in N) or all(X * u + Z * v < g - t for u, v, g in N): return None
                elif (n == 6 and q.face in ('east', 'west')) or any(X * u + Z * v > g + .15 for u, v, g in N): return None
                a = math.degrees(math.atan2(X, -Z)) % 360; G = [g - X * u - Z * v for u, v, g in N]; q = NS(**{k: getattr(q, k) for k in ('face', 'i', 'j', 'w', 'h', 'n', 'x', 'y', 'z')}); q.d = min(G) if q.face in ('up', 'down') else 0; q.seg = G.index(min(G)); q.t = t
                if not any((a - p) % 360 <= e - p for p, e in arcs): return None
                return paint(a, q.y - c[1], 'cap' if q.face in ('up', 'down') else 'side', q)
            f.holes = True; return f
        for k in range(3 if n == 6 else n // 4):
            th = 360 * k / n; hx, hz = (math.ceil(max(rx, rz) / cs(30) * 4) / 4 if n == 6 else H(th + 90)), H(th); self.C(b, f'{name}_{k}', c - [hx, h / 2, hz], c + [hx, h / 2, hz], make(k), euler(R @ rot((0, -th, 0))), c.tolist(), dens=self.fine)
    def ring(self, b, name, c, rx, rz, h, t, n, paint=None, arc=(0, 360), thorns=(), tl=1.4, tilt=(0, 0, 0), arcs=None, through=False):
        """金の輪 (n 角) と、まわりのとげ。rx, rz: 輪の太さのまん中までの距離"""
        c = np.array(c, float); R = rot(tilt); self.hoop(b, name, c, rx + t / 2, rz + t / 2, h, paint or hgold(h), n, t, arcs or (arc,), R)
        done = set()
        for i, a in enumerate(thorns):                            # 180度向かいにもとげがある組は、体の中を通る1本の棒にまとめる (through)
            if through and (a + 180) % 360 in [x % 360 for x in thorns] and a not in done:
                done |= {x for x in thorns if (x - a) % 180 == 0}; k = (.08, -.09, .03)[i % 3]; d = R @ [math.sin(math.radians(a)) * rx, 0, -math.cos(math.radians(a)) * rz]; e = d * (1 + tl / np.linalg.norm(d)) + [0, k * np.linalg.norm(d), 0]
                self.bar(b, f'{name}_th{i}', c - e, c + e, .5, .5, pin, None, None)
        for i, a in enumerate(thorns):
            if a in done: continue
            d = R @ [math.sin(math.radians(a)) * rx, 0, -math.cos(math.radians(a)) * rz]; self.thorn(b, f'{name}_th{i}', c + d * 1.02, d + [0, (.35, -.45, .1)[i % 3] * np.linalg.norm(d), 0], tl * (1, .8, 1.15)[i % 3])
    def wrap(self, b, name, c, rx, rz, pts, w=.6, n=8, paint=wood, R=None):
        """まわりに巻きつくつるを、輪の面に描く。pts: [(角度, 中心からの高さ)] (角度の小さい順)"""
        A = [p[0] for p in pts]; Y = [p[1] for p in pts]; k = math.radians(1) * (rx + rz) / 2; g = lambda a: float(np.interp(a, A, [y for y in Y]))
        def f(a, y, kind, q):
            if a > A[-1] + .01 and a - 360 >= A[0] - .01: a -= 360
            if kind == 'cap' or not A[0] <= a <= A[-1]: return None
            m = (g(min(a + 2, A[-1])) - g(max(a - 2, A[0]))) / (min(a + 2, A[-1]) - max(a - 2, A[0])) / k; o = (y - g(a)) / math.hypot(1, m)
            return None if abs(o) > w / 2 + .08 else ramp(WO if paint is wood else GO, 1.9 + (.8 if o > .1 else -.4 if o < -.1 else .2) + (rnd(int(a) // 9, q.n) - .5) * .8)
        lo, hi = min(Y) - w * .75, max(Y) + w * .75; c = np.array(c, float); arc = (A[0], A[-1]); m = (lo + hi) / 2; h = math.ceil((hi - lo) * 2) / 2; Y[:] = [y - m for y in Y]; self.hoop(b, name, c + [0, m, 0], rx, rz, h, f, n, .5, (arc,), R)
    def plate(self, b, name, p, up, out, prof, t=.6):
        """金の穂先: 輪郭を切り抜いた板と、中の芯の2個。prof: [(高さ, 幅)] を下から"""
        p, up, out = np.array(p, float), unit(up), unit(out); y0, y1 = prof[0][0], prof[-1][0]; W = math.ceil(max(w for _, w in prof) * 2) / 2; ys, ws = zip(*prof); n0 = len(self.cubes)
        def f(q):
            if q.face not in ('north', 'south'): return None
            c = self.cubes[n0]; x = abs(q.x - (c['a'][0] + c['z'][0]) / 2); w = float(np.interp(q.y - c['a'][1] + y0, ys, ws)) / 2
            return None if x > max(.3, w) else ramp(GO, 2.7 + (.9 if x < .3 else 0) - (.8 if x > w - .5 and w > .6 else 0) + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .5)
        f.holes = True; self.bar(b, name, p + up * y0, p + up * y1, W, round(t * 2) / 2, f, out, dens=self.fine); self.bar(b, name + '_c', p + up * y0, p + up * (y1 - .1), .75, round(t * 2) / 2 - .1, gold, out, 'plc')
    def path(self, pts, n):
        """通る点をなめらかに結ぶ (Catmull-Rom)。n: 節の数"""
        X = np.array(pts, float); X = np.vstack([2 * X[0] - X[1], X, 2 * X[-1] - X[-2]]); m = len(X) - 3; out = []
        for u in np.linspace(0, m, n + 1): i = min(int(u), m - 1); t = u - i; a, b, c, d = X[i:i + 4]; out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
        return out
    def vine(self, b, name, pts, w, n=None, paint=wood, end=.6, leaves=(), key='vn', out=None):
        """つる・根。leaves: [(節の番号, 葉の向き)]"""
        N = n or 2 * (len(pts) - 1); F = self.path(pts, N * 6); P = simplify(F, .1 + .2 * w); n = len(P) - 1
        for i, (p, q) in enumerate(zip(P, P[1:])): s = max(.5, round(w * (1 + (end - 1) * i / max(1, n - 1)) * 4) / 4); self.bar(b, f'{name}_{i}', p, q, s, s, paint, out, key, ext=s * .22)
        for k, (i, d) in enumerate(leaves): self.leaf(b, f'{name}_lf{k}', F[min(i, N) * 6], d, (2.0, 1.6, 2.4)[k % 3])
        return P
    def leaf(self, b, name, p, d, L=2.0, up=None):
        p, d = np.array(p, float), unit(d); L = round(L * 1.05 * 2) / 2; z = 1 if p[2] > .5 else -1; self.bar(b, name, p - d * .1, p + d * L, 1.0 if L < 2 else 1.5, .05, leaf, up or (.15, .45, .85 * z), f'lf{L}')
    def mossy(self, b, name, p, w=1.5, L=2.5, t=.75):
        """苔。p: 上の縁のまん中"""
        x, y, z = p; self.put(b, name, (x - w / 2, y - L, z - t / 2), (x + w / 2, y, z + t / 2), mossy)
    def helix(self, c0, c1, r0, r1, a0, turns, n):
        """軸 c0→c1 のまわりのらせんの点"""
        c0, c1 = np.array(c0, float), np.array(c1, float); R = basis(c1 - c0); return [c0 + (c1 - c0) * u + R @ [math.cos(math.radians(a0 + 360 * turns * u)) * (r0 + (r1 - r0) * u), 0, math.sin(math.radians(a0 + 360 * turns * u)) * (r0 + (r1 - r0) * u)] for u in np.linspace(0, 1, n + 1)]
    def diamond(self, b, name, c, s, out, frame=.55, d=1.0, paint=gemp, stretch=1.):
        """金の枠に入ったひし形の宝石。c: 中心, s: 枠の一辺, out: 正面の向き"""
        c, o = np.array(c, float), unit(out); R = basis((0, 1, 0), o) if abs(o[1]) < .9 else basis((0, 0, 1), o); r = euler(R @ rot((0, 0, 45)))
        self.put(b, name + '_f', c - [s / 2, s / 2, d / 2], c + [s / 2, s / 2, d / 2], gold, 'dm', r, c.tolist()); g = s - 2 * frame; e = c + o * (d / 2 + .1); self.put(b, name + '_g', e - [g / 2, g / 2, .3], e + [g / 2, g / 2, .3], paint, 'dmg', r, e.tolist())
    def twin(self, b):
        """左側のボーンの名前。なければ右のボーンから作る"""
        n = b.replace('right', 'left')
        if n not in self.bones: o = self.bones[b]; self.bone(n, self.twin(o['parent']), [-o['origin'][0], *o['origin'][1:]], [o['rot'][0], -o['rot'][1], -o['rot'][2]])
        return n
    def mirror(self, start, only=None):
        """start 番目以降の部品を左右に写す。right_ のボーンは left_ へ、ほかは同じボーンの反対側へ"""
        for i in range(start, len(self.cubes)):
            c = self.cubes[i]
            if only and not only(c): continue
            b = self.twin(c['bone']); m = dict(c, bone=b, name=self.free(c['name'] + '_l'), a=[-c['z'][0], *c['a'][1:]], z=[-c['a'][0], *c['z'][1:]], rot=[c['rot'][0], -c['rot'][1], -c['rot'][2]], origin=[-c['origin'][0], *c['origin'][1:]], inflate=round(c['inflate'] + .01, 3))
            src = c['mirror_of'] if c['mirror_of'] is not None else i; m['mirror_of'] = src; m['same'] = False; self.cubes.append(m)
    def finish(self, folder, anims=(), glowname=True):
        """保存。root を外して、頭・体・腕・脚を一番上に置く"""
        lost = {c['bone'] for c in self.cubes} - set(self.bones); assert not lost, ('ボーンがない', lost)
        os.makedirs(folder, exist_ok=True); self.save(folder, anims); f = f'{folder}/{self.name}.bbmodel'; d = json.load(open(f)); d['outliner'] = d['outliner'][0]['children']; json.dump(d, open(f, 'w'), ensure_ascii=False)
        P = np.concatenate([[x[1] - np.abs(x[2]).sum(0), x[1] + np.abs(x[2]).sum(0)] for x in Rig(self).boxes(Rig(self).world({}))]); print(self.name, '部品', len(self.cubes), '範囲', P.min(0).round(1), P.max(0).round(1))
# ---- 防具シリーズ (4点) に共通の仕組み
sin = lambda d: math.sin(math.radians(d)); cos = lambda d: math.cos(math.radians(d)); V = lambda *a: np.array(a, float)
polar = lambda a, r, y=0., rz=None: V(sin(a) * r, y, -cos(a) * (r if rz is None else rz))
def player(M):
    """着せて見せるための簡単な体"""
    sk = [(150, 110, 88), (196, 150, 122), (226, 184, 154)]; cl = [(52, 56, 66), (74, 80, 92), (98, 104, 118)]; p = lambda cs: lambda q: ramp(cs, 1 + side(q) * .5 + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .35)
    def face(q):
        if q.face == 'up' or q.face == 'south' or q.j < q.h * .25: return ramp([(44, 32, 28), (66, 48, 40), (88, 66, 52)], 1 + (rnd(q.i // 2, q.j, q.n) - .5))
        x, y = int(q.i * 8 / q.w), int(q.j * 8 / q.h); return (245, 245, 240) if q.face == 'north' and y == 4 and x in (1, 6) else (46, 110, 84) if q.face == 'north' and y == 4 and x in (2, 5) else p(sk)(q)
    M.C('head', 'pl_head', (-4, 24, -4), (4, 32, 4), face); M.C('body', 'pl_body', (-4, 12, -2), (4, 24, 2), p(cl))
    for n, x in (('right', 4), ('left', -8)): M.C(n + '_arm', f'pl_{n}_arm', (x, 12, -2), (x + 4, 24, 2), p(sk))
    for n, x in (('right', -.1), ('left', -3.9)): M.C(n + '_leg', f'pl_{n}_leg', (x, 0, -2), (x + 4, 12, 2), p(cl))
class Series:
    """name: ファイル名の頭, fns: 部位を作る関数 (helmet, chestplate, leggings, boots), floating(t): 浮く部分の動き, L: その一巡の秒数, java: 同じ動きの Java の式 (export_java.py)。
    PIECES は、visible.py が見つけた見えない部品 (hidden.json) を外して作る関数"""
    def __init__(self, name, title, fns, floating, L=6., java=None, uv=128, setuv=256, keep=(), follow=None):
        self.name, self.title, self.floating, self.L, self.java, self.uv, self.setuv, self.keep, self.player = name, title, floating, L, java or {}, uv, setuv, keep, player; self.follow = follow      # follow(右脚, 左脚の角度): 脚の振りに合わせて傾く布など {ボーン: x の角度}
        f = f'{HERE}/hidden.json'; self.HIDDEN = json.load(open(f)).get(name, {}) if os.path.exists(f) else {}; self.PIECES = {f.__name__: self.piece(f.__name__, f) for f in fns}; self.O = f'{HERE}/{name}'
    def piece(self, name, fn):
        def g(M):
            s, old, M.names = len(M.cubes), M.names, set(); fn(M); prune(M, s, self.HIDDEN.get(name, ()))
            for c in M.cubes[s:]:
                while c['name'] in old: c['name'] += '_'
                old.add(c['name'])
            M.names = old
        return g
    def all(self, M): player(M); [f(M) for f in self.PIECES.values()]
    def anims(self, M): return [bake(Rig(M), 'float', self.L, True, lambda t: {k: v for k, v in self.floating(t).items() if k in M.bones}, M.uid, tol=(1, .04, .01))[0]]
    def walk(self, M, T=.8):
        """着せた見本だけに入れる、歩く動き"""
        def f(t):
            s = math.sin(2 * math.pi * t / T); R = lambda x: (rot((x, 0, 0)), None, None); return {**{k: v for k, v in self.floating(t).items() if k in M.bones and k in self.keep}, **dict(right_arm=R(-38 * s), left_arm=R(38 * s), right_leg=R(42 * s), left_leg=R(-42 * s), head=R(0)), **({k: R(a) for k, a in self.follow(42 * s, -42 * s).items()} if self.follow else {})}
        return [bake(Rig(M), 'walk', T, True, f, M.uid, tol=(1.5, .1, .02))[0]]
    def main(self):
        for n in sys.argv[1:] or [*self.PIECES, 'set']:
            if n == 'set': M = Armor(self.name + '_set', self.setuv, self.setuv, 2); self.all(M); M.finish(f'{self.O}/preview', self.anims(M) + self.walk(M))
            else: M = Armor(f'{self.name}_{n}', self.uv, self.uv, 2); self.PIECES[n](M); M.finish(f'{self.O}/{n}', self.anims(M))
def pick():
    """コマンドの最初の引数のシリーズ (build_<名前>.py) を読み、残りの引数を返す"""
    import importlib; a = sys.argv[1:]; assert a and os.path.exists(f'{HERE}/build_{a[0]}.py'), 'シリーズの名前を最初に書く (例: verdant_king)'; return importlib.import_module('build_' + a[0]).K, a[1:]
