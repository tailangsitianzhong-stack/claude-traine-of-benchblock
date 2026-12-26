"""大聖堂の敵の動きの共通部品"""
import os, sys
sys.path[:0] = [os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'abyss_gaol')]
from gaol_move import *
HERE = os.path.dirname(os.path.abspath(__file__))
def H_(M, b): return np.array(M.bones[b]['origin'], float)
def drape(K, names, L, loop, a=1., back=lambda t: 0., lean_=.75):
    """2節の布 (頭巾の垂れ・外套の後ろ): 体が傾いても下へ垂れ、先ほど遅れて揺れる。back(t): 後ろへなびく量"""
    A = K.A; G = [1., .7, .55, .45]
    def f(t, o, v):
        e = env(t, L, loop) * a
        for i, b in enumerate(names): o[b] = (A.local(b) @ rx(-num(back(t)) * G[i] + (v['lean'] + v['hd'] * (A.B[b]['parent'] == 'head')) * lean_ * (i == 0) + 3.5 * e * sn(t, L, 1, -1.1 * i)) @ rz(1.8 * e * sn(t, L, 1, 1 - 1.1 * i)), None, None)
    return f
def nofeet(kw): return {k: v for k, v in kw.items() if k not in ('fr', 'fl', 'lr', 'll', 'tr', 'tl', 'sr', 'sl')}
def ring_out(M, b, at, h, L, s0, s1, thick=1.):
    """h から L 秒かけて広がって消える輪"""
    def f(t, o, v):
        if h < t < h + L: u = (t - h) / L; s = s0 + (s1 - s0) * (1 - (1 - u) ** 2.2); fxset(M, o, b, ry(50 * u), at(t) if callable(at) else at, V(s, thick, s) * (1 if u < .7 else 1 - ease(.7, 1, u) * .98))
    return f
def flash(M, b, at, h, L, s, R=lambda u: rz(60 * u)):
    """h に弾ける光"""
    def f(t, o, v):
        if h < t < h + L: u = (t - h) / L; fxset(M, o, b, R(u), at(t, o) if callable(at) else at, s * (.55 + .6 * math.sin(math.pi * min(1, .25 + .6 * u))) * (1 - u ** 2.5))
    return f
