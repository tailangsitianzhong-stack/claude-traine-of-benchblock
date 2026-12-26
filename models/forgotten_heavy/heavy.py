"""忘却の迷宮の重装の敵 (forgotten_heavy) に共通の部品。色・塗り・金具・紋章は時計塔・王の試練回廊・霧幻の回廊の敵と同じ物を使う。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(HERE); sys.path[:0] = [HERE, TOP, TOP + '/mist_corridor']
from mist import *
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE]
ember_rot = rot; BIG = 1.15                                                                                                         # ゲームで掛かる大きさ
RS[:] = [(98, 38, 14), (150, 64, 20), (216, 112, 38), (242, 158, 62), (255, 210, 122)]                                 # 依頼の色に合わせた、赤みの強い樹脂
SUNB = [''.join('#' if (lambda x, y, r: abs(r - 5) < .8 and not (y > 0 and abs(x) < 3.6) or x == 0 and y < -7 or y == 0 and abs(x) > 7 or abs(abs(x) - abs(y)) < .5 and 5 < abs(x) < 9)(i - 10, j - 10, math.hypot(i - 10, j - 10)) else '.' for i in range(21)) for j in range(21)]   # 石棺の蓋の大きな紋章
copper = lambda l=0., w=1.: met(CU, l, w)                                                                          # 緑青の銅
red = lambda l=0., w=1.: met(CO, l + .1, w)                                                                        # 赤銅
def base(M, hip, chest, head, arm, elbow, leg, knee, ankle, pad):
    """重装の骨組み (右の座標を渡し、左右対称に置く)"""
    M.pack = lambda: tight(M)
    b = M.bone; b('root', None, (0, 0, 0)); b('body', 'root', hip); b('chest', 'body', chest); b('head', 'chest', head); m = lambda p, s: (p[0] * s, *p[1:])
    for s, n in side2(): b(f'{n}_arm', 'chest', m(arm, s)); b(f'{n}_pauldron', 'chest', m(pad, s)); b(f'{n}_forearm', f'{n}_arm', m(elbow, s)); b(f'{n}_leg', 'root', m(leg, s)); b(f'{n}_shin', f'{n}_leg', m(knee, s)); b(f'{n}_foot', f'{n}_shin', m(ankle, s))
def pipe(M, b, name, c, w, L, paint, axis='y', k=.25, **kw):
    """角を落とした筒: 同じ箱を2つ、90 度回して重ねる (テクスチャは共有)"""
    g = 1 / M.D; s = w - 2 * max(g, round(w * k / g) * g); c = fl(c); h = np.array(dict(y=(w, L, s), x=(L, w, s), z=(w, s, L))[axis]) / 2; r = np.zeros(3); r['xyz'.index(axis)] = 90
    M.C(b, name + '_a', c - h, c + h, paint, **kw); M.C(b, name + '_b', c - h, c + h, paint, tuple(r), c, inflate=-.04); M.cubes[-1].update(mirror_of=len(M.cubes) - 2, same=True)
def band(M, b, name, a, z, t, paint, only='nswe', rot=(0, 0, 0), o=None):
    """四角く巻いた帯: 前後と左右の薄い板。前後どうし・左右どうしでテクスチャを共有する"""
    (x0, y0, z0), (x1, y1, z1) = a, z; d = z1 - z0 - 2 * t; cx, cz = (x0 + x1) / 2, (z0 + z1) / 2; R = np.array(ember_rot(rot)); O_ = np.array(o if o is not None else M.bones[b]['origin'], float); first = {}
    for n in only:
        ns = n in 'ns'; w = x1 - x0 if ns else d; c = np.array(dict(n=(cx, 0, z0 + t / 2), s=(cx, 0, z1 - t / 2), e=(x1 - t / 2, 0, cz), w=(x0 + t / 2, 0, cz))[n]) + [0, (y0 + y1) / 2, 0]; c = O_ + R @ (c - O_); h = np.array([w, y1 - y0, t]) / 2; Rn = R @ ember_rot((0, dict(n=0, s=180, e=-90, w=90)[n], 0)); c = fl(c)
        M.C(b, f'{name}_{n}', c - h, c + h, paint, euler(Rn), c); key = round(w, 3)
        if key in first: M.cubes[-1].update(mirror_of=first[key], same=True)
        else: first[key] = len(M.cubes) - 1
def tight(M):
    """展開図の角の空き (上下の面の左右) にも小さい部品を詰める配置"""
    cs, U, V, p = M.cubes, M.uv, M.uvh, M.pad; ids = [i for i, c in enumerate(cs) if c['mirror_of'] is None]; up = lambda v: math.ceil(v - 1e-6); sz = {}
    for i in ids: w, h, d = M.size(cs[i]); sz[i] = (up(2 * (w + d)), up(h + d), math.floor(d + 1e-6), up(d + 2 * w), up(d))
    def put(order):
        G = np.zeros((V, U), np.int32); out = {}; top = 0
        for i in order:
            W, H, a, b, d = sz[i]; Sm = np.zeros((V + 1, U + 1), np.int32); Sm[1:, 1:] = G.cumsum(0).cumsum(1); n, m = V - H + 1, U - W + 1
            R = lambda x0, x1, y0, y1: Sm[y1:y1 + n, x1:x1 + m] - Sm[y0:y0 + n, x1:x1 + m] - Sm[y1:y1 + n, x0:x0 + m] + Sm[y0:y0 + n, x0:x0 + m]
            ok = np.argwhere(R(0, W, a, H) + R(a, b, 0, d) == 0) if n > 0 else []
            if not len(ok): return None, cs[i]['name']
            y, x = (int(v) for v in ok[0]); G[y + a:y + H, x:x + W] = 1; G[y:y + d, x + a:x + b] = 1; out[i] = (x, y); top = max(top, y + H)
        return top, out
    best = None; keys = [lambda i: -sz[i][0] * sz[i][1], lambda i: (-sz[i][1], -sz[i][0]), lambda i: (-sz[i][0], -sz[i][1]), lambda i: -(sz[i][0] + 2 * sz[i][1]), lambda i: -max(sz[i][0] / 2, sz[i][1])]
    for k in keys:
        t, o = put(sorted(ids, key=k))
        if t is not None and (best is None or t < best[0]): best = (t, o)
        elif t is None: bad = o
    assert best, 'テクスチャに入りきらない: ' + bad
    for i, xy in best[1].items(): cs[i]['uv'] = xy
    for c in cs:
        if c['mirror_of'] is not None: c['uv'] = cs[c['mirror_of']]['uv']
    print('UV 使用高さ', best[0], '/', V)
def patina(l=0., k=.42, seed=0):
    """赤銅の地に緑青が吹いた古い銅"""
    a, c = met(CU, l + .1), met(CO, l)
    return lambda q: c(q) if noise(q, 4.5, 31 + seed) < k * .9 or min(edge(q)) == 0 and rnd(q.i // 2, q.j // 2, q.n, 8) < .45 else a(q)
def finish(M, fn=None):
    snap(M); os.makedirs(f'{HERE}/{M.name}', exist_ok=True); settle(M); M.save(f'{HERE}/{M.name}', fn(M) if fn and '--rest' not in sys.argv else ())
