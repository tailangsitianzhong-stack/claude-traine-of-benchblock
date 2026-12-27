"""門と大砲の動き。値の表は使わず、時刻から骨の値を直に作る。"""
import rig
from rig import *
from king_move import dust as _d
class P:
    def __init__(self, name, L, loop, fn, B): self.name, self.L, self.loop, self.fn, self.B = name, L, loop, fn, B
    def __call__(self, t):
        o = {b: (I3 @ rot(self.B[b]['rot']), np.zeros(3), ONE * (0. if b.startswith('fx_') else 1.)) for b in self.use}; self.fn(t, o); return o
    @property
    def use(self):
        if not hasattr(self, 'u'):
            keys = set()
            class D(dict):
                def __setitem__(s, k, v): keys.add(k)
            for i in range(61): self.fn(self.L * i / 60, D())
            self.u = [b for b in self.B if b in keys or b.startswith('fx_')]
        return self.u
class A_:
    def __init__(self, M): self.M, self.B, self.rig, self.short = M, M.bones, Rig(M), {}
def tr(*k): f = track(*[(t, (float(v),), *r) for t, v, *r in k]); return lambda t: float(np.ravel(f(t))[0])
def wv(t, L, n=1, p=0.): return math.sin(2 * math.pi * n * t / L + p) - math.sin(p)
def gate(M):
    A = A_(M); B = M.bones; Z = np.zeros(3)
    def lids(o, u, l=None, q=0.):
        """u: 開き 0-1。q: 閉じたままのかすかな動き (度)"""
        l = u if l is None else l; o['great_lid_up'] = (rx(30 * u + q), V(0, 4.5 * u, 0), ONE); o['great_lid_low'] = (rx(-30 * l - .6 * q), V(0, -4.5 * l, 0), ONE)
    def eye(o, x=0., y=0., ex=0., s=1., sq=1.): o['great_eye'] = (rx(ex), Z, V(s, sq, 1)); o['great_pupil'] = (I3, V(x, y, 0), ONE)
    def chains(o, f, sw=lambda i: 0.):
        """f(i): 0 張っている / 1 ちぎれて垂れた。上の鎖は柱に垂れ、下の鎖は床に落ちて先が前へ寝る"""
        for i in range(4):
            s = 1 if i % 2 == 0 else -1; u = f(i); w = sw(i)
            if i < 2: o[f'chain_{i + 1}'] = (rz(s * (76 * u)) @ rx(w), Z, ONE); o[f'chain_{i + 1}b'] = (rz(s * 32 * u) @ rx(1.6 * w), Z, ONE)
            else: o[f'chain_{i + 1}'] = (rz(s * 100 * u) @ rx(w * (1 - u)), Z, ONE); o[f'chain_{i + 1}b'] = (frac(turn(V(-s, .12, 0), V(-s * .05, .04, -1)) if False else rz(-s * 14 * 0) @ ry(-s * 86) , u) @ rx(1.4 * w * (1 - u)), Z, ONE)
    CLOSE = lambda i: 0.
    def shake(t, a, b, c, d, k): w = bump(a, b, c, d, t) * k; return V(w * math.sin(71 * t), 0, .6 * w * math.sin(83 * t + 1))
    ry_ = tr((0, -113), (.25, -110), (1.2, -62), (2.1, -14), (2.35, 1.6, 'lin'), (2.5, -.5), (2.65, .25), (2.8, 0), (3., 0))
    def dst(o, y, w, k): o['fx_dust'] = (I3, V(0, -y + 1 + 4 * k, 0), V(1, .6 + .7 * k, 1 + .9 * k) * w)
    def rise(t, o):
        y = ry_(t); o['root'] = (I3, V(0, y, 0) + shake(t, 0, .2, 2.1, 2.4, .45), ONE); chains(o, CLOSE, lambda i: 9 * bump(.1, .6, 2.2, 3., t) * math.sin(13 * t + 1.3 * i) + 0.); lids(o, 0., q=-1.5 * bump(2.3, 2.38, 2.5, 2.8, t)); eye(o); dst(o, y, bump(.02, .3, 2.1, 2.7, t) * (1 + .15 * math.sin(23 * t)), .5 + .5 * math.sin(9 * t) ** 2)
        for n, s in (('right', 1), ('left', -1)): o[f'door_{n}'] = (ry(0.), Z, ONE)
    def idle(t, o):
        q = 2.2 * (.5 - .5 * math.cos(2 * math.pi * t / 3)) + 2.6 * bump(1.5, 1.62, 1.72, 1.95, t); lids(o, 0., q=q); eye(o, .0, .0); chains(o, CLOSE, lambda i: 1.3 * wv(t, 3, 1, i))
    U = tr((0, 0), (.3, 0), (.42, .1), (.55, .04), (.72, .12), (.8, 1.06, 'hit'), (.95, 1.), (2.6, 1.)); X = tr((0, 0), (.95, 0), (1.05, 2.4), (1.2, 2.4), (1.28, -2.4), (1.42, -2.4), (1.5, 0), (2.6, 0)); Yp = tr((0, 0), (1.72, 0), (1.92, -3.6), (2.6, -3.6)); FT = [1.6, 1.63, 1.66, 1.62]
    def snap(i, t):
        u = t - FT[i]
        if u <= 0: return 0.
        return 1 + -math.exp(-6.5 * u) * math.cos(13 * u) * (1 - ease(.75, .92, u))
    def unlock(t, o):
        k = U(t); lids(o, k - .02 * 0, k * .96); eye(o, X(t), Yp(t), -4 * ease(1.72, 1.92, t), 1 + .06 * bump(.78, .84, .9, 1.1, t), 1 + .06 * bump(.78, .84, .9, 1.1, t)); chains(o, lambda i: snap(i, t), lambda i: 7 * bump(1.1, 1.5, 1.58, 1.62, t) * math.sin(60 * t + i)); o['root'] = (I3, shake(t, .74, .8, .84, 1.1, .5) + shake(t, 1.2, 1.55, 1.62, 1.8, .4), ONE)
        u = (t - 1.58) / .6
        if 0 < u < 1: o['fx_shard'] = (rz(80 * u), V(0, 14 * u - 46 * u * u, -10 * u), V(1 + 3.2 * u, 1 + 3.2 * u, 1) * (1 - u ** 4))
        u = (t - 1.8) / .5
        if 0 < u < 1: o['fx_dust'] = (I3, V(0, 1, 0), V(1, .7 * (1 - u), 1 + .8 * u) * (.55 + .4 * u) * (1 - u ** 5))
    G = tr((0, 0), (.5, 0), (.62, 5), (.78, 3.5), (1.5, 84), (1.6, 88.6), (1.7, 87.4), (1.8, 88)); W_ = tr((0, 1), (.12, 1.12), (.3, .2), (.42, .06), (.56, 0), (1.8, 0))
    def open_(t, o):
        w = max(0., W_(t)); l = tr((0, 1), (.12, 1.05), (.34, .8), (.5, .8), (1.8, .8))(t); q = 1 - ease(.36, .54, t)
        for s, n in ((1, 'up'), (-1, 'low')): m = l if s > 0 else l * .96; o[f'great_lid_{n}'] = (rx(s * 30 * m), V(0, s * 4.5 * m, 0), V(q, q, q))
        o['great_eye'] = (rx(-4), Z, V(w, 1 + .5 * bump(.2, .4, .45, .56, t), 1) * (1. if t < .56 else 0.)); o['great_pupil'] = (I3, V(0, -3.6 * (1 - ease(.1, .3, t)), 0), ONE); chains(o, lambda i: 1.)
        for n, s in (('right', 1), ('left', -1)): o[f'door_{n}'] = (ry(s * G(t)), V(0, 0, 0), ONE)
        o['root'] = (I3, shake(t, .5, .6, 1.4, 1.65, .28), ONE); u = (t - .55) / 1.15
        if 0 < u < 1: o['fx_dust'] = (I3, V(0, .5, 9), V(.8, .75, .8 + .5 * u) * math.sin(math.pi * u) ** .6)
    C = [P('rise', 3., False, rise, B), P('idle', 3., True, idle, B), P('unlock', 2.6, False, unlock, B), P('open', 1.8, False, open_, B)]
    return rig.make(A, C, tol=(.6, .05, .02), same=(('rise', 1, 'idle', 0), ('idle', 0, 'idle', 1), ('unlock', 0, 'idle', 0), ('unlock', 1, 'open', 0)))
def cannon(M):
    A = A_(M); B = M.bones; K = tr((0, 0), (.045, 1, 'hit'), (.09, .95), (.22, .32), (.34, -.1), (.46, .03), (.54, 0), (.6, 0)); Lc = tr((0, 0), (.04, 1), (.16, 1), (.3, -.25), (.45, 0), (.6, 0))
    def fire(t, o):
        b = K(t); s = 1 - .1 * bump(0, .04, .06, .16, t); o['barrel_slide'] = (rz(2.5 * bump(0, .05, .1, .35, t) * math.sin(50 * t)), V(0, 0, 2.8 * b), V(1 + .07 * bump(0, .04, .06, .16, t), 1 + .07 * bump(0, .04, .06, .16, t), s))
        for i in range(7): n = f'jaw_{i + 1}'; q = np.array(B[n]['origin'][:2]) - [0, 22]; d = unit(q); g = 26 * bump(0, .04, .1 + .012 * i, .4 + .02 * i, t) - 9 * bump(.3, .4, .42, .56, t); o[n] = (around(V(d[1], -d[0], 0), -math.radians(g)), V(0, 0, 0), ONE)
        l = Lc(t); o['lid_up'] = (rx(0), V(0, -1.75 * l, -.1 * abs(l)), ONE); o['lid_low'] = (rx(0), V(0, 1.6 * l, -.05 * abs(l)), ONE); o['eye'] = (I3, np.zeros(3), V(1, 1, 1) * (1 + .05 * bump(.2, .3, .35, .5, t))); w = math.exp(-5 * t) * math.sin(34 * t) * (1 - ease(.45, .6, t)); o['chain_1'] = (rx(20 * w), np.zeros(3), ONE); o['chain_1b'] = (rx(-14 * w), np.zeros(3), ONE)
        if t < .15: u = t / .15; o['fx_flash'] = (rz(80 * u), V(0, 0, -1 - 4 * u), ONE * (.7 + .7 * u) * (1 - u ** 3))
        if .03 < t < .57: u = (t - .03) / .54; o['fx_smoke'] = (rz(50 * u), V(0, 3 * u * u, -2 - 10 * (1 - (1 - u) ** 2)), ONE * (.5 + 1.1 * u) * (1 - u ** 3))
    return rig.make(A, [P('fire', .6, False, fire, B)], tol=(.8, .06, .02), same=(('fire', 0, 'fire', 1),))
