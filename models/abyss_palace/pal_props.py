"""置物の動き: 聖火台、灯火台、聖なる火"""
from pal_move import *
import palace as Z
n_ = lambda f: (lambda t: num(f(t)))
def Tn(*k): return n_(T(*k))
def sparks(M, at, n, r, w): Z.fxsparks(M, 'fx_spark', at, n, r, 3.5, w, cs=Z.HF)
def brazier_fx(M): sparks(M, (0, 24, 0), 10, 3, 1)
def stand_fx(M):
    sparks(M, (0, 28, 0), 8, 2, 1); M.bone('fx_smoke', 'root', (0, 28, 0))
    for k, (x, z, w, y) in enumerate(((0, 0, 3.5, 0), (1.6, -.8, 2.5, 2.8), (-1.5, .6, 2.5, 3.6), (.6, 1, 2, 6.2), (-.5, -.8, 1.5, 8.4))):
        b = f'smoke_{k + 1}'; c = V(x, 29.5 + y, z); M.bone(b, 'fx_smoke', fl_(c)); M.C(b, f'fx_sm{k + 1}', c - w / 2, c + w / 2, Z.shade(1.3 + .4 * k), (25, 30 * k, 45), fl_(c))
def fl_(p): return [round(float(x), 3) for x in p]
def burn(st, t, L, n, k=1., a=1.):
    """炎: 1枚ずつ別の速さで伸び縮みし、先が揺れる"""
    for i in range(n): p = 1.7 * i; m = 2 + i % 3; st(f'flame_{i + 1}', ry(7 * a * sn(t, L, 1, p)) @ rz(4 * a * sn(t, L, m, p + 1)), (0, 0, 0), V(1 + .07 * a * sn(t, L, m, p + 2), k * (1 + .13 * a * sn(t, L, m, p)), 1 + .07 * a * sn(t, L, m, p + 2)))
def spk(st, u, s): st('fx_spark', ry(50 * u), (0, 0, 0), V(1 + 2.2 * u, .8 + 2.2 * u, 1 + 2.2 * u) * s * (1 - u ** 2)) if 0 < u < 1 else None
def brazier(M):
    P = Prop(M); L = 2.
    def idle(t, st, o): st('fx_flame', None, (0, 0, 0), ONE); burn(st, t, L, 5)
    P.clip('idle', L, idle, True); E = .6; g = Tn((0, 1), (.08, 1.12), (.2, .42), (.28, .4), (.44, 1.14), (E, 1)); w = Tn((0, 1), (.08, 1.05), (.2, .62), (.28, .6), (.44, 1.06), (E, 1))
    def take(t, st, o): q = g(t); st('fx_flame', None, (0, 0, 0), V(w(t), q, w(t))); burn(st, t, 2., 5, 1, 1); spk(st, (t - .1) / .38, 1.2)
    # つなぎ目: 炎のゆれは idle の始めと同じ形で始まり、同じ形で終わる
    def take_(t, st, o): q = g(t); st('fx_flame', None, (0, 0, 0), V(w(t), q, w(t))); burn(st, t, E, 5, 1, 1.); spk(st, (t - .1) / .38, 1.2)
    P.clip('take', E, take_); return P.done((.8, .05, .02))
def stand(M):
    P = Prop(M); E = .5; g = Tn((0, 0), (.05, .12), (.18, 1.34, 'hit'), (.3, .9), (.4, 1.05), (E, 1)); w = Tn((0, 0), (.05, .3), (.18, 1.22, 'hit'), (.3, .95), (E, 1))
    def light(t, st, o): st('fx_flame', None, (0, 0, 0), V(w(t), g(t), w(t))); burn(st, t, E, 4); spk(st, (t - .06) / .34, 1.1); st('dish', None, (0, -.3 * bump(.05, .12, .16, .3, t), 0))
    P.clip('light', E, light); L = 2.
    def lit(t, st, o): st('fx_flame', None, (0, 0, 0), ONE); burn(st, t, L, 4)
    P.clip('lit', L, lit, True); E = .6; dy = Tn((0, 1), (.12, 1.15), (.2, .16, 'hit'), (.27, 0), (E, 0)); dw = Tn((0, 1), (.12, .9), (.2, 1.6, 'hit'), (.27, 0), (E, 0))
    def douse(t, st, o):
        st('fx_flame', None, (0, 0, 0), V(dw(t), dy(t), dw(t))); burn(st, t, E, 4); st('dish', None, (0, -.6 * bump(.14, .2, .24, .42, t), 0)); spk(st, (t - .18) / .24, .9)
        if t > .19:
            u = (t - .19) / (E - .19); st('fx_smoke', ry(60 * u), (0, 5 * u, 0), ONE)
            for k in range(5): v = min(1, max(0, u * 1.25 - .06 * k)); st(f'smoke_{k + 1}', ry(80 * v), (0, 3 * v, 0), ONE * max(0, math.sin(math.pi * v ** .55)) * (1 if v < 1 else 0))
    P.clip('douse', E, douse); return P.done((.8, .05, .02))
def flame(M):
    P = Prop(M); L = 1.
    def body(t, L, st, a=1.):
        st('core', ry(90 * t / L) @ I3, (0, .3 * sn(t, L), 0), 1 + .06 * sn(t, L, 2)); st('crest', ry(12 * sn(t, L)) @ rz(5 * sn(t, L, 2)), (0, 0, 0), V(1, 1 + .12 * sn(t, L, 3), 1))
        for k in range(6): st(f'veil_{k + 1}', ry(120 * t / L) @ rx(3 * sn(t, L, 1, 2.1 * (k % 2))), (0, 0, 0), V(1, 1 + .14 * sn(t, L, 2, 2.1 * (k % 2)), 1))
        for k in range(3): st(f'mote_{k + 1}', ry(360 * t / L), (0, .8 * sn(t, L, 1, 2.1 * k), 0))
    def idle(t, st, o): st('fx_flame', None, (0, 0, 0), ONE); body(t, L, st)
    P.clip('idle', L, idle, True); E = .4; g = Tn((0, 1), (.1, 1.14), (.34, .12), (E, 0))
    def fade(t, st, o): body(t, 1., st); st('fx_flame', None, (0, 1.5 * ease(.1, E, t), 0), V(g(t), g(t) ** .8 if g(t) > 0 else 0, g(t)))
    P.clip('fade', E, fade); return P.done((.8, .05, .02))
