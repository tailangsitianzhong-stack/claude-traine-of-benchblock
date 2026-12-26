"""「冥魂」の飾り (紫白の炎・白銀の刺しゅう・光る割れ目・人魂)。元の防具の部品と骨はそのままにして、色を置き換え、上に足す。色は ../abyssal/palette.py"""
import copy
from sunkit import *
sys.path[:0] = [HERE + '/../abyssal']
from palette import FL, SV as SVR, OB, fit, hx
SOUL = [*FL[:-1], (243, 220, 255), FL[-1]]
sl = lambda b=3.0: metal(SVR, b)
def paintof(M, names, wrap):
    """名前が names のどれか (または 〜* で始まる) の部品の塗りを wrap で包む。左右で絵を共有する部品は元の側だけ効く"""
    n = 0
    for c in M.cubes:
        if any(c['name'] == k or k[-1] == '*' and c['name'].startswith(k[:-1]) for k in names): p = c['paint']; f = wrap(p); f.holes = getattr(p, 'holes', False); c['paint'] = f; n += 1
    assert n, names
class Q2:
    def __init__(self, q, dj): [setattr(self, k, getattr(q, k)) for k in ('face', 'x', 'y', 'z', 'i', 'j', 'w', 'h', 'n', 'name')]; self.j += dj; self.y -= dj * .25
def stitch(p, lo=2, faces=('north', 'south', 'east', 'west')):
    """裾の縁に白銀の刺しゅう: 切り抜きの下の縁からの距離を測り、その上にひし形の列を縫う"""
    def f(q):
        c = p(q)
        if c is None or q.face not in faces or len(c) > 3: return c
        d = next((k for k in range(1, lo + 6) if q.j + k >= q.h or p(Q2(q, k)) is None), 99)
        if d > lo + 5 or d < lo: return c
        u = int(math.floor((q.x if q.face in NS else q.z) * 4 + 400)) % 8; e = d - lo; a = abs(u - 3.5); return ramp(SVR, 4.0 - .3 * e) if e in (0, 5) and u % 2 == 0 or abs(a + abs(e - 2.5) - 2.5) < .6 else glow(SOUL, 3.4) if a < 1 and abs(e - 2.5) < 1 else c
    return f
def cracked(p, k=2.6, w=.17, seed=0, share=.45, faces=NS + ('east', 'west'), v=3.6):
    """割れ目から紫白の光が漏れる。k: かけらの大きさ (px), w: 割れ目の幅, share: 光る割れ目の割合"""
    def f(q):
        c = p(q)
        if c is None or q.face not in faces: return c
        x, y = (q.x if q.face in NS else q.z + 50) + 100, q.y + 100; a, b = math.floor(x / k), math.floor(y / k); P = []
        for i in range(a - 1, a + 2):
            for j in range(b - 1, b + 2): P.append((math.hypot(x - (i + rnd(i, j, seed)) * k, y - (j + rnd(i, j, seed + 9)) * k), i, j))
        P.sort(); A, B = P[0], P[1]; d = (B[0] - A[0]) / 2; e = sorted((A[1:], B[1:]))
        return glow(SOUL, v + .8 - 3 * d) if d < w and rnd(*e[0], *e[1], seed) < share else mix(c, (8, 5, 14), .5) if d < w * 2.2 and rnd(*e[0], *e[1], seed) < share else c
    return f
def aflame(p, v=1.4, k=.9):
    """元の塗りの明るさのまま、光る炎の色にする"""
    def f(q):
        c = p(q); return c if c is None else glow(SOUL, v + k * (max(c[:3]) / 255) * 4.4)
    return f
def wispp(c, W, H, seed=0, ax=0):
    """人魂: 下が丸く、上へ尖るしずく"""
    def f(q):
        if q.face not in (NS if ax == 0 else ('east', 'west')): return None
        x, u = ((q.x if ax == 0 else q.z) - c[0]) / (W / 2), (q.y - c[1]) / H; x -= .28 * math.sin(u * 4.6 + seed) * u; r = math.sin(math.pi * min(1, u * 1.35 + .15)) if u < .26 else (max(0, 1 - (u - .26) / .74)) ** .72; return None if not 0 <= u <= 1 or abs(x) > r * 1.02 else glow(SOUL, 6.2 - 3.6 * u - 1.9 * abs(x) / max(.2, r))
    f.holes = True; return f
def wisp(M, b, n, c, W=2., H=3.5, seed=0, turn_=45):
    """人魂 (十字に組んだ板)。c: 下のまん中"""
    c = V(*c); W, H = round(W * 2) / 2, round(H * 2) / 2
    for k in range(2): h = V(W / 2, 0, .1); M.put(b, f'{n}_{"ab"[k]}', c - h, c + h + V(0, H, 0), wispp((c[0], c[1]), W, H, seed), None, (0, turn_ + 90 * k, 0), c.tolist(), dens=4, inflate=.01 * k)
def torch(M, b, n, c, W, H, seed=0, tongues=2, turn_=0):
    """枝の先の火 (十字に組んだ炎の板)"""
    for k in range(2): fire(M, b, f'{n}_{"ab"[k]}', c, W, H, SOUL, seed + k, tongues, turn_=turn_ + 90 * k)
