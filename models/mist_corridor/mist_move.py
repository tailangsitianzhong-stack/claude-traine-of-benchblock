"""霧幻の回廊の敵の動きの共通部品: 体を巻く霧、霧になって消える・現れる、伸びる糸。残りは王の試練回廊・時計塔の敵の共通部品を使う。"""
import os, sys
sys.path[:0] = [os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'trial_corridor')]
from trial_move import *
class Free:
    """腕や脚の逆算を使わない敵の動き。fn(t, out)"""
    def __init__(self, A, name, L, loop, fn): self.a, self.name, self.L, self.loop, self.fn = A, name, L, loop, fn
    def __call__(self, t): o = {}; self.fn(t, o); return o
def mists(M, L, loop, a=1., spin=None, size=None):
    """体を巻く霧の帯: 揺れながら回る。spin(t): 回した角度  size(t): 大きさ"""
    N = [b for b in M.bones if b.startswith('mist_')]
    def f(t, o, v):
        e = env(t, L, loop) * a; g = num(spin(t)) if spin else 0.; s = num(size(t)) if size else 1.
        for i, b in enumerate(N): d = 1 if i % 2 == 0 else -1; o[b] = (ry(d * (g + 16 * e * (sn(t, L, 1, 1.4 * i) - loop * sn(0, L, 1, 1.4 * i)))), np.array([0, (.8 + .3 * i) * e * (1 - math.cos(2 * math.pi * t / L)), 0]), ONE * s * (1 + .05 * e * (sn(t, L, 1, i) - loop * sn(0, L, 1, i))))
    return f
def streams(A, names, L, a):
    """flutter と同じ揺れ。始めと終わりで静止時の形にぴったり戻る (guard 用)"""
    z = lambda t, p: sn(t, L, 1, p) - sn(0, L, 1, p)
    def f(t, o, v):
        for i, b in enumerate(names):
            for j in (1, 2): p = 1.7 * i - 1.1 * j; o[f'{b}_{j}'] = (A.local(f'{b}_{j}') @ rx(a * (.6 + .4 * j) * z(t, p)) @ rz(.8 * a * z(t, p + 1.3)), None, None)
    return f
def mistball(M, b, at, k=5, w=1.25, warm=0., seed=0, cs=None):
    """体の中に隠した小さな霧のかたまり (使う時に大きくする)"""
    import mist as Z
    M.bone(b, 'root', at)
    for i in range(k):
        a = 2.4 * i + seed; r = .5 * (i > 0); s = w if i == 0 else w * .8; g = 1 / M.D; s = max(g, round(s / g) * g); c = [round(at[0] + r * math.cos(a), 2), round(at[1] + (.55 * (i % 3 - 1) if i else 0), 2), round(at[2] + r * math.sin(a), 2)]; M.C(b, f'{b}_{i + 1}', [v - s / 2 for v in c], [v + s / 2 for v in c], Z.puff(cs or Z.VL, warm), (31 * i % 80, 47 * i % 90, 0), c)
def vanish(M, parts, s, fall=None):
    """体の骨 parts を大きさ s(t) にする (0 = 消えている)"""
    def f(t, o, v):
        k = max(0., num(s(t)))
        for b in parts: q = o.get(b, (None,) * 3); o[b] = (q[0] if q[0] is not None else rot(M.bones[b]['rot']), q[1], ONE * k if q[2] is None else np.asarray(q[2]) * k)
    return f
def veilout(M, names, at, a, b, K_=6., up=5., spread=7.):
    """a から b のあいだ、霧のかたまりが湧いて広がり、薄れる"""
    def f(t, o, v):
        for i, n in enumerate(names):
            t0 = a + .05 * i
            if t0 < t < b: u = (t - t0) / (b - t0); th = 2.1 * i + 2.5 * u; r = spread * (1 - (1 - u) ** 2); fxset(M, o, n, ry(120 * u + 70 * i), np.array(at, float) + [r * math.cos(th), up * u + (i - 1) * 3, r * math.sin(th)], K_ * math.sin(math.pi * min(1, .12 + .88 * u) ** .8) * (1 - u ** 4))
    return f
def silk(M, b, at, n=3, L=5., w=.25, dens=8):
    """放つ糸の束: 根元から -Z へ。体の中に隠しておき、伸ばして使う"""
    import mist as Z
    M.bone(b, 'root', at)
    for i in range(n): a = 2 * math.pi * i / n; r = .22; c = np.array([at[0] + r * math.cos(a), at[1] + r * math.sin(a), at[2]]); w_ = max(1 / dens, w); M.C(b, f'{b}_{i + 1}', c - [w_ / 2, w_ / 2, L / 2], c + [w_ / 2, w_ / 2, L / 2], lambda q: Z.glowc(3.6 + 1.2 * Z.rnd(q.i // 2, q.j // 2, 3)), dens=2)
def shoot_silk(M, b, p, q, a, h, off, K_=1., L=5., n=1.):
    """p(t) から q(t) へ、a から h にかけて糸が伸び、off までに p の側から消える"""
    def f(t, o, v):
        if a < t < off:
            P, Q = np.asarray(p(t, o), float), np.asarray(q(t), float); u1, u0 = ease(a, h, t), ease(h + .1, off, t); X, Y = P + (Q - P) * u0, P + (Q - P) * u1; d = Y - X; l = float(np.linalg.norm(d))
            if l > .5: fxset(M, o, b, turn(np.array([0, 0, -1.]), d / l), (X + Y) / 2, np.array([K_, K_, l / L]))
    return f
