"""王の試練回廊の敵の動きの共通部品: 漂う包帯。残りは時計塔の敵の共通部品を使う。"""
import os, sys
sys.path[:0] = [os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'clock_tower')]
from clock_move import *
def flutter(A, names, L, loop, a=9, n=1, back=0., over=None):
    """漂う布 (2節の骨): 根元から先へ遅れて揺れる。back(t): 後ろへなびく角度  over: 自分で決める布の名前"""
    def f(t, o, v):
        e = env(t, L, loop); w = num(back(t)) if callable(back) else back
        for i, b in enumerate(names):
            if over and b in over: continue
            for j in (1, 2): p = 1.7 * i - 1.1 * j; o[f'{b}_{j}'] = (rx(w * (1 if j == 1 else .4) + a * (.6 + .6 * j) * e * sn(t, L, n, p)) @ rz(.7 * a * e * sn(t, L, n, p + 1.3)) @ A.local(f'{b}_{j}') if j == 1 else A.local(f'{b}_{j}') @ rx(w * .3 + a * 1.4 * e * sn(t, L, n, p)) @ rz(.8 * a * e * sn(t, L, n, p + 1.3)), None, None)
    return f
def grow(b, s):
    """武器の大きさ (投げたあと消して、また出す)"""
    return lambda t, o, v: o.__setitem__(b, (*o[b][:2], ONE * max(0., num(s(t)))))
def ropes(M): return sorted({b[:-2] for b in M.bones if b.startswith('rib_') and b.endswith('_1')})
