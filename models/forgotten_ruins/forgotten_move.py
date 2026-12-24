"""忘却の遺跡界の敵の動きの共通部品: 斬撃の光を武器の軌道に合わせる、演出の骨を普段は隠す、歩き・被弾の型。"""
from kessho_move import *
def hide(M):
    """fx_ の骨は、使わない間は大きさ 0"""
    F = [b for b in M.bones if b.startswith('fx_')]
    def f(t, o, v):
        for b in F: o.setdefault(b, (I3, None, ONE * 0.))
    return f
def fxset(M, o, b, R, at, s): o[b] = (R, np.array(at, float) - M.bones[b]['origin'], np.asarray(s, float) * ONE)
def tip_at(K, out, b, p):
    """武器の骨 b の中の点 p (静止時の座標) の、技の途中での世界の位置"""
    R, t = near_pose(K.A, out, b); return t + R @ (np.array(p, float) - K.M.bones[b]['origin'])
def trail(K, mk, b, p, h, K_, R0, fx='fx_slash', back=.08, fwd=.025, on=.05, off=.17, scale=1.):
    """mk(more) で作った動きを一度なぞり、刃先 p の軌道 (h の前後) に円を当てて、弧の光の置き方を決める"""
    c = mk(None); P = [tip_at(K, c(t), b, p) for t in (h - back, h - back * .35, h + fwd)]; a, m, z = P; n = np.cross(m - a, z - m); n = n / (np.linalg.norm(n) + 1e-9)
    u, w = m - a, z - a; uu, ww, uw = u @ u, w @ w, u @ w; d = 2 * (uu * ww - uw * uw) + 1e-9; ce = a + (ww * (uu - uw) * u + uu * (ww - uw) * w) / d; r = float(np.linalg.norm(z - ce))
    if r > 1.2 * R0: ce = z + unit(ce - z) * 1.2 * R0; r = 1.2 * R0
    x = unit(z - ce); R = np.stack([x, np.cross(n, x), n], 1); s = r / R0 * K_ * scale
    def f(t, o, v):
        k = ease(h - on, h - .005, t) * (1 - ease(h + off * .55, h + off, t))
        if k > .02: fxset(K.M, o, fx, R @ rz(-55 * (1 - ease(h - on, h + .02, t)) + 14 * ease(h, h + off, t)), ce, np.array([s, s, 1.2 * max(.1, k)]) * (1 if k > .1 else 0))
    return f
def spray(M, b, at, K_, h, up=.09, off=.3, over=.25): return lambda t, o, v: o.__setitem__(b, rise(M, b, K_, at, h - .015, h + off, t, over))
def poof(M, b, at, K_, h, L=.22):
    """放つ瞬間に弾ける光"""
    def f(t, o, v):
        if h < t < h + L: u = (t - h) / L; fxset(M, o, b, rz(90 * u), at, K_ * (.4 + .9 * math.sin(math.pi * min(1, u * .7 + .2))) * (1 - u ** 3))
    return f
def reach(K, name, b, t):
    """焼き込んだ動きの t の時点で、武器がどこまで前に届いているか (マス)"""
    A = K.A; W = A.rig.world(pose_at(ANIMS[name][1], t)); p, h = A.rig.fast(W, [b]); return round(float(-(p[:, 2] - np.abs(h[:, :, 2]).sum(1)).min() / 16), 2)
def step(ph, a, L, st=.58): return swing(ph, a, L, st)
def legs(L, a, up, ph=0., st=.58, toe=14):
    """歩きの足一式 (右が先)"""
    return dict(fr=swing(ph, a, L, st), fl=swing(ph + .5, a, L, st), lr=lift(ph, up, L, st), ll=lift(ph + .5, up, L, st), tr=lambda t: toe * bump(st - .14, st, st + .06, st + .26, (t / L + ph) % 1), tl=lambda t: toe * bump(st - .14, st, st + .06, st + .26, (t / L + ph + .5) % 1))
def pulse(L, b='core', a=.05, n=1): return lambda t, o, v: o.__setitem__(b, (I3, None, ONE * (1 + a + a * math.sin(2 * math.pi * n * t / L))))
def glow1(b, f): return lambda t, o, v: o.__setitem__(b, (I3, None, ONE * num(f(t))))
def done(K, M, out, hits, wb, tol=(1.5, .1, .03)):
    print('腕の足りない分', round(float(K.short), 2), getattr(K, 'at', '')); a = make(M, out, tol, (.5, .7))
    for n, h in hits.items(): print('  ', n, '当たり', h, '武器の届く所 (マス)', [(round(h + d, 3), reach(K, n, wb, h + d)) for d in (-.05, 0, .05)])
    return a
