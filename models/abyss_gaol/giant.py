"""巨大化した看守の巨王 (頭と手) に共通の塗り: 光るひび、空洞の内側、節の火"""
from gaol import *
def pl_(l=0., **k): return plate(NV_, l, **k)
def seg_(x, y, P):
    m = 99
    for (a, b), (c, d) in zip(P, P[1:]): t = min(1, max(0, ((x - a) * (c - a) + (y - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2))); m = min(m, math.hypot(x - a - t * (c - a), y - b - t * (d - b)))
    return m
def burn(paint, paths, w=.75, face='north', v=4.8):
    """面を走る、火の漏れるひび。paths: 折れ線 (世界の x, y。上下の面では x, z)。両端が細い"""
    def f(q):
        if q.face == face:
            x, y = q.x, (q.z if face in ('up', 'down') else q.y)
            for k, P in enumerate(paths):
                d = seg_(x, y, P) + .22 * math.sin(x * 2.1 + y * 1.7 + k); T = min(math.hypot(x - P[0][0], y - P[0][1]), math.hypot(x - P[-1][0], y - P[-1][1])); r = w * min(1, .35 + T * .16)
                if d < r: return glowc(v - 2.6 * d / r + (rnd(q.i, q.j, 5) - .5) * .5)
                if d < r + .6: return mix(paint(q)[:3], (6, 6, 12), .7)
        return paint(q)
    return f
def hollow(paint, faces): return lambda q: mix(VOID, NV_[0], rnd(q.i // 2, q.j // 2, q.n)) if q.face in faces else paint(q)
def seam(v=3.6, k=2.2): return lambda q: glowc(v - .8 * abs((q.j + .5) / q.h - .5) + (noise(q, k, 5) - .5) * 2.2)
_irn, _au = irn, au
def irn(l=0., rv=False, pit=.0, **k):
    """巨大な鉄: 大きな打ち出しのむらと、まばらな深い傷"""
    p = plate(IRN, l, rv, .7, .5, **k)
    def f(q):
        c = p(q)
        if min(q.w, q.h) < 10 or min(edge(q)) < 2: return c
        d = cracks(q, 13, 2); n = noise(q, 9, 8); b = ramp(IRN, .7 + l) if d < .22 and n > .5 else c
        r = rnd(q.i // 3, q.j // 3, q.n, 71)
        return ramp(IRN, .9 + l) if r < .012 and (q.i % 3, q.j % 3) != (0, 0) else b
    return f
def au(l=0., crack=.12):
    """巨大な古い金: ひびは大きく少なく"""
    p = _au(l, 0)
    def f(q):
        if crack and min(q.w, q.h) >= 8:
            d = cracks(q, 9.5, 5)
            if d < .34 and noise(q, 8, 3) > .42: return ramp(AU, .15)
            if d < .75 and noise(q, 8, 3) > .42: return ramp(AU, 5.1 + l)
        return p(q)
    return f
