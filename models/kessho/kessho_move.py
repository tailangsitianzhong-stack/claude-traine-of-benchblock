"""紅い結晶の敵の動きの共通部品。腕と脚はひじ・ひざの逆算 (motion.Lord)。体ごとの回転、手を離れた武器、分かれて伸びる刃を足す。"""
from motion import *
ONE = np.ones(3)
def rx(a): return rot((num(a), 0, 0))
def ry(a): return rot((0, num(a), 0))
def rz(a): return rot((0, 0, num(a)))
def near_pose(A, out, b):
    """技の途中のボーン b の世界での向きと位置 (拡大は無視)"""
    ch = []
    while b: ch.append(b); b = A.B[b]['parent']
    R, t = np.eye(3), np.zeros(3)
    for n in reversed(ch):
        o, pa = np.array(A.B[n]['origin'], float), A.B[n]['parent']; e = out.get(n, (None,) * 3); t = t + R @ (o - (np.array(A.B[pa]['origin']) if pa else 0) + (0 if e[1] is None else np.asarray(e[1]))); R = R @ (A.local(n) if e[0] is None else e[0])
    return R, t
def put(A, out, b, Rw, Pw, s=None):
    """ボーン b を世界の向き Rw・位置 Pw に置く"""
    pa = A.B[b]['parent']; R, t = near_pose(A, out, pa); out[b] = (R.T @ Rw, R.T @ (np.asarray(Pw, float) - t) - (np.array(A.B[b]['origin'], float) - A.B[pa]['origin']), s)
def turnall(out, R, pivot, pos=(0, 0, 0)): p = np.array(pivot, float); out['root'] = (R, p - R @ p + np.array(pos, float), None)
class Baked:
    """計算済みの動き。書いた時点の長さ (L, E) などで計算を終わらせておく"""
    def __init__(self, c):
        self.a, self.name, self.L, self.loop = c.a, c.name, c.L, c.loop; N = int(round(c.L * 60)); self.f = [c(i * c.L / N) for i in range(N + 1)]
        for b in {b for f in self.f for b in f}:                                          # 途中から使う位置・拡大は、始めのコマから値を入れておく
            u = [any(f.get(b, (None,) * 3)[k] is not None for f in self.f) for k in range(3)]; d = (c.a.local(b), np.zeros(3), np.ones(3))
            for f in self.f: q = f.get(b, (None,) * 3); f[b] = tuple(d[k] if u[k] and q[k] is None else q[k] for k in range(3))
    def __call__(self, t): return self.f[int(round(t / self.L * (len(self.f) - 1)))]
class Out(list):
    def append(self, c): super().append(Baked(c))
def both(*fs): return lambda t, o, v: [f(t, o, v) for f in fs if f]
def sparks(names, L, loop, n=2, boost=None):
    """稲妻の明滅。始めと終わりは必ず 1"""
    def f(t, o, v):
        g = boost(t) if boost else 1
        for i, b in enumerate(names):
            s = 1.
            for k in range(n): c = (k + .3 + .37 * ((i * .618) % 1)) * L / n; w = min(.09, .16 * L / n); s *= 1 - bump(c - w, c - w + .03, c + w - .03, c + w, t)
            o[b] = (I3, None, ONE * max(.01, s * g))
    return f
def kin(M, weapon, axes, **k):
    K = Lord(M, weapon, axes, pulse=(), **k); K.A.hang = k.get('hang') or {}; return K
def pole(K, n, d, L):
    """ひじの向き: 静止時から d へ、始めと終わりは静止時に戻す"""
    r = K.arm[n]['pole']; k = keep(L); return lambda t: r * (1 - k(t)) + unit(d) * k(t)
def P3(*keys): return T(*[(k[0], np.array(k[1], float), *k[2:]) for k in keys])
def keep(L, a=.12, b=.18): return lambda t: ease(0, a, t) * (1 - ease(L - b, L, t))
def fly(M, b, at, s, R=None): return (I3 if R is None else R, np.array(at, float) - M.bones[b]['origin'], ONE * s)
def tipped(M, b, R): return (R @ rot(M.bones[b]['rot']), None, None)
def pads(K, out, mix=.45):
    """肩当ては腕の動きの一部だけを追う"""
    for n in ('right', 'left'):
        b = f'{n}_pauldron'
        if b in K.M.bones: D = out[f'{n}_arm'][0] @ K.A.local(f'{n}_arm').T; out[b] = (frac(D, mix) @ K.A.local(b), None, None)
def tail(L, loop, amp=10, k=1, bend=0):
    """煙の尾: 上から下へ遅れて揺れる"""
    def f(t, o, v):
        e = 1 if loop else math.sin(math.pi * t / L)
        for i in range(3): p = 2 * math.pi * k * t / L - 1.0 * i; o[f'smoke_{i + 1}'] = (rx(-v['lean'] * .35 * (i == 0) - bend * (.5 + .4 * i) + amp * .5 * e * math.sin(p + 1)) @ rz(amp * e * math.sin(p) * (.6 + .3 * i)), None, None)
    return f
