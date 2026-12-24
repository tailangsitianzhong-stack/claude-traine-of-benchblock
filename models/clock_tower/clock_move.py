"""歯車の時計塔の敵の動きの共通部品: 回る歯車、弾ける光、煙。残りは忘却の敵・深淵の敵の共通部品を使う。"""
import os, sys
sys.path[:0] = [os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), d) for d in ('forgotten_ruins', 'abyss_kingdom')]
from abyss_move import *
def spin(b, f, axis=rz):
    """歯車: f(t) 度だけ回す"""
    return lambda t, o, v: o.__setitem__(b, (axis(num(f(t))), None, None))
def even(L, turns=1): return lambda t: 360 * turns * t / L
def off(K, b, f): return lambda t, o, v: o.__setitem__(b, (K.A.local(b) @ f(t), None, None))
def smoke(M, b, at, K_, h, L=.45, up=6., go=(0, 0, 0)):
    """放ったあとに昇って薄れる煙"""
    def f(t, o, v):
        if h < t < h + L: u = (t - h) / L; fxset(M, o, b, ry(50 * u), np.array(at, float) + np.array(go, float) * (1 - (1 - u) ** 2) + [0, up * u * u, 0], K_ * (.35 + .9 * u) * (1 - u ** 4))
    return f
def at_pose(K, mk, t, b, p): return tip_at(K, mk(None)(t), b, p)
