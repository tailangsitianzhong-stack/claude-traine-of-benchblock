"""「陽光」の飾り (金の光条・太陽の紋・光る核)。元の防具の部品はそのままにして、上に足す。色と形は 1ブロックの台「陽光の集台」にそろえてある"""
import copy
from clothkit import *
SG = [(122, 66, 14), (180, 110, 24), (226, 158, 40), (250, 200, 72), (255, 230, 130), (255, 249, 204)]        # 陽の金
SL_ = [(236, 140, 24), (250, 178, 44), (255, 208, 84), (255, 230, 134), (255, 246, 196), (255, 254, 238)]     # 光
sg = lambda b=2.9: metal(SG, b)
def raypaint(q):
    """光条: 先ほど明るく、先の方は光る"""
    t = up(q) / max(1, q.h - 1); v = 2.2 + 2.0 * t + side(q) * .5 + (.5 if q.i == 0 else 0) + n1(q) * .3; return glow(SL_, 1.6 + 2.6 * t) if t > .55 else ramp(SG, v)
def corep(q): return glow(SL_, 3.6 + side(q) * .5 - .35 * (border(q) == 0) + n1(q) * .5)
def sunp(R, n=12, r1=.62, core=.36, duty=.5, arc=None, arc0=0):
    """太陽の紋の切り抜き。R: 光条の先までの長さ, n: 光条の数, r1: 輪の外側, core: 光る芯 (どちらも R に対する割合), arc0, arc: 描く範囲 (上から左右へ何度から何度まで)"""
    def f(q, cx, cy):
        if q.face not in NS: return None
        x, y = q.x - cx, q.y - cy; r = math.hypot(x, y) / R; a = math.degrees(math.atan2(x, y)); s = 360 / n
        if r > 1 or arc and abs(a) > arc or abs(a) < arc0: return None
        if r < core: return glow(SL_, 4.6 - 3.0 * r / core + n1(q) * .5)
        if r < r1 - .13 and core: return ramp(SG, 1.0 + n1(q) * .4) if r < core + .1 else ramp(SG, 2.6 + (.5 if y > 0 else -.3) + n2(q) * .5)
        if r1 - .13 <= r < r1: return ramp(SG, 4.0 + (.5 if y > 0 else -.6) + n1(q) * .4)
        if r < r1: return None
        k = round(a / s); L = 1. if k % 2 == 0 else .84; t = (r - r1) / (L - r1); d = abs(a - k * s) / s * 2
        return None if t > 1 or d > max(duty * 1.5 * (1 - t), .16 / R / r / math.radians(s) * 2 * (t < .95)) else glow(SL_, 1.2 + 2.6 * t) if t > .45 else ramp(SG, 3.2 + 1.4 * t)
    return f
def sun(M, b, n, c, R, out=Z, upv=(0, 1, 0), rays=12, core=.36, lift=.35, t=.5, back=False, **k):
    """太陽の紋: 切り抜きの板と、光る芯 (45度回した2つの立方体のうち1つ)。out: 正面の向き"""
    c = V(*c); o = unit(out); Q = basis(upv, -o); r = euler(Q); F = sunp(R, rays, core=core, **k)
    p = lambda q: F(q, c[0], c[1]); p.holes = True; M.put(b, n, c - V(R, R, t / 2), c + V(R, R, t / 2), p, None, r, c.tolist(), dens=4)
    if core and lift: g = max(.5, round(R * core * 1.3 * 2) / 2); e = c + o * lift; M.put(b, n + '_g', e - V(g, g, .5) / 2, e + V(g, g, .5) / 2, corep, None, euler(Q @ rot((0, 0, 45))), e.tolist(), dens=4)
def ray(M, b, n, p, d, L, w=.75, t=.5, out=Z):
    """立体の光条: 太い根元と細い先"""
    p, d = V(*p), unit(d); M.bar(b, n, p, p + d * L * .6, w, t, sg(3.2), out, dens=4); M.bar(b, n + '_t', p + d * L * .5, p + d * L, .5, max(.5, t - .25), raypaint, out, dens=4)
def extend(base, name, title, add, floating, java, L=6.):
    """元のシリーズに飾りを足した新しいシリーズ。add: {部位: 飾りを足す関数}"""
    def mk(p, f):
        def g(M): f(M); M.snap = True; s = len(M.cubes); add[p](M); M.extra += len(M.cubes) - s
        g.__name__ = p; return g
    K0 = base.K; fns = [mk(p, getattr(base, p)) for p in ('helmet', 'chestplate', 'leggings', 'boots')]; J = copy.deepcopy(base.JAVA); [J.setdefault(p, []).extend(v) for p, v in java.items()]
    f = f'{HERE}/hidden.json'; D = json.load(open(f))
    if D.get(K0.name) and D.get(name) != D[K0.name]: D[name] = D[K0.name]; json.dump(D, open(f, 'w'), ensure_ascii=False, indent=0)      # 見えない部品の一覧は元と同じ
    fl = lambda t: {**base.floating(t), **floating(t)}; return Series(name, title, fns, fl, L, J, keep=(*K0.keep, 'sun_motes', 'halo'), follow=K0.follow)
wv = lambda t, k, ph=0, L=6.: math.sin(2 * math.pi * (k * t / L + ph))
