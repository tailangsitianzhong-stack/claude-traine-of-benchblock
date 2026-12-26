"""宮殿の敵の動きの共通部品"""
import os, sys
_T = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [os.path.join(_T, 'abyss_cathedral')]
from cath_move import *
import palace as Z
from palace import rnd
HERE = os.path.dirname(os.path.abspath(__file__))
def scaled(o, b, s, A=None):
    """今の姿勢はそのままに、骨 b の大きさだけ変える"""
    r = o.get(b); r = r if r is not None else (A.local(b), None, None); o[b] = (r[0], r[1], np.asarray(s, float) * ONE)
def fan(K, chains, *a, **k):
    """何本もの布の垂れを、少しずつずらして揺らす"""
    fs = [drape(K, c, *a, **k) for c in chains]; return both(*fs)
def swayer(K, names, L, loop, a=5., n=1, ax='z', pit=.5, kick=lambda t: 0.):
    """羽根・髪・煙の房: それぞれ少しずつ遅れて揺れる"""
    R = dict(x=rx, y=ry, z=rz)
    def f(t, o, v):
        e = env(t, L, loop)
        for i, b in enumerate(names): o[b] = (K.A.local(b) @ R[ax](a * e * sn(t, L, n, 1.3 * i) + num(kick(t)) * (.7 + .15 * (i % 3))) @ rx(pit * a * e * sn(t, L, n, 1 + 1.7 * i)), None, None)
    return f
