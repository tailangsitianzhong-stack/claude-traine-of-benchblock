"""深淵の王国の敵の動きの共通部品: 真下へ垂れる鎖と灯籠、上へ燃える炎、浮く物、左手の武器、追加の腕。"""
import os, sys
sys.path[:0] = [os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'forgotten_ruins')]
from forgotten_move import *
def sn(t, L, n=1, ph=0.): return math.sin(2 * math.pi * n * t / L + ph)
def env(t, L, loop): return 1 if loop else math.sin(math.pi * min(1, max(0, t / L)))
def hung(K, names, L, loop, a=1.):
    """鎖・灯籠: 体が傾いても真下へ垂れ、少し遅れて揺れる"""
    A = K.A; names = [n for n in names if n in K.M.bones]
    def f(t, o, v):
        e = env(t, L, loop)
        for i, b in enumerate(names): D = rx(6 * a * e * sn(t, L, 1, -.9 + 1.3 * i)) @ rz(4 * a * e * sn(t, L, 1, .8 * i)); R, _ = near_pose(A, o, A.B[b]['parent']); o[b] = (R.T @ D @ A.W0[b][0], None, None)
    return f
def fire(K, names, L, loop=True, n=4, a=.12, boost=None, up=True):
    """炎: いつも上へ燃え、伸び縮みする。boost(t): 大きさ"""
    A = K.A; names = [b for b in names if b in K.M.bones]
    def f(t, o, v):
        g = num(boost(t)) if boost else 1.; e = env(t, L, loop)
        for i, b in enumerate(names):
            R = near_pose(A, o, A.B[b]['parent'])[0].T @ A.W0[b][0] if up else A.local(b); o[b] = (R @ ry(6 * e * sn(t, L, 2, i)), None, np.array([1 + .05 * e * sn(t, L, n, 2 * i), 1 + a * e * sn(t, L, n, 1 + 1.7 * i), 1 + .05 * e * sn(t, L, n, 2 * i)]) * g)
    return f
def drift(K, names, L, loop=True, a=.6, turn_=8, n=1):
    """宙に浮く物: ゆっくり上下して向きが揺れる"""
    names = [b for b in names if b in K.M.bones]
    def f(t, o, v):
        e = env(t, L, loop)
        for i, b in enumerate(names): o[b] = (K.A.local(b) @ ry(turn_ * e * sn(t, L, n, 2.1 * i)), e * np.array([.25 * a * sn(t, L, n, 2 * i + 1), a * sn(t, L, n, 1.3 * i), 0]), None)
    return f
def held(K, b, f, wf=False):
    """武器の手でない手の武器: 胸 (wf なら世界) を基準にした向きを保つ"""
    def g(t, o, v): R = near_pose(K.A, o, K.A.B[b]['parent'])[0]; C = np.eye(3) if wf else near_pose(K.A, o, 'chest')[0]; o[b] = (R.T @ C @ f(t), None, None)
    return g
def loose(K, b, w, P, R):
    """手を離れて浮く武器: w(t) が 1 のとき世界の位置 P(t)・向き R(t) に置く"""
    def g(t, o, v):
        k = num(w(t)); R0, p0 = near_pose(K.A, o, b); X = frac(np.asarray(R(t)) @ R0.T, k) @ R0; put(K.A, o, b, X, p0 * (1 - k) + np.asarray(P(t)) * k)
    return g
class Arm:
    """胸に付いた追加の腕 (ひじの逆算)。手の位置は胸が起きているときのモデルの座標"""
    def __init__(self, K, up, lo, tip):
        self.K, self.up, self.lo = K, up, lo; W = K.A.W0; self.sh, self.el = W[up][1], W[lo][1]; self.hand = np.array(tip, float); self.A0, self.F0 = W[up][0], W[lo][0]; self.L1, self.L2 = np.linalg.norm(self.el - self.sh), np.linalg.norm(self.hand - self.el); self.a0, self.f0 = unit(self.el - self.sh), unit(self.hand - self.el); u = unit(self.hand - self.sh); self.pole = unit((self.el - self.sh) - u * ((self.el - self.sh) @ u))
    def __call__(self, H, P=None):
        def f(t, o, v):
            h = np.asarray(H(t), float); el, short = ik(self.sh, h, self.L1, self.L2, self.pole if P is None else P(t)); self.K.short = max(self.K.short, short); Aa = turn(self.a0, unit(el - self.sh)) @ self.A0; Fa = turn(self.f0, unit(h - el)) @ self.F0; o[self.up] = (Aa, None, None); o[self.lo] = (Aa.T @ Fa, None, None)
        return f
def bend(L, loop, names, a=8, n=1, base=0., axis=rx, lag=.9):
    """尾や炎の体: 根元から先へ遅れて揺れる"""
    def f(t, o, v):
        for i, b in enumerate(names): o[b] = (axis(base * env(t, L, False) * (0 if loop else 1) + a * env(t, L, loop) * sn(t, L, n, -lag * i)) @ rz(.6 * a * env(t, L, loop) * sn(t, L, n, 1.2 - lag * i)), None, None)
    return f
def hurts(K, out, E, more, k=1., rh=(1, 2, 1), lh=(-1, 2.5, -1.5), **kw):
    R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; q = dict(bl=lambda t: .4, py=T((0, 0), (.1, -.9 * k), (E, 0)), pz=T((0, 0), (.09, 1.6 * k), (E, 0)), lean=T((0, 0), (.08, -11), (.24, 4), (E, 0)), yaw=T((0, 0), (.09, 9), (E, 0)), roll=T((0, 0), (.09, -5), (E, 0)), hd=T((0, 0), (.08, -9), (.22, 6), (E, 0)), hr=T((0, 0), (.08, -9), (E, 0)), rh=rh if callable(rh) else P3((0, R0), (.1, R0 + np.array(rh, float)), (E, R0)), lh=lh if callable(lh) else P3((0, L0), (.1, L0 + np.array(lh, float)), (E, L0)))
    q.update(kw); out.append(K.clip('hurt', E, more=more, **q))
