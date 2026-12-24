"""歯車の時計塔の置物の動き: 大砲、刻の核、中継の碑。"""
from clock_small import *
import clock as Z
act = lambda M: Actor(M, base='root')
def cannon_fx(M):
    c = (0, 22, -20); Z.burst_(M, 'fx_flash', c, 5, [(5 * math.cos(math.radians(60 * k)), 5 * math.sin(math.radians(60 * k)), -4 * (k % 2), 3.5, 3.5, 1) for k in range(6)] + [(0, 0, -4, 6, 6, 1)]); M.bones['fx_flash']['parent'] = 'barrel'
    M.bone('fx_smoke', 'barrel', c)
    for k, (x, y, z) in enumerate(((0, 0, 0), (1.2, .5, .4), (-1.1, .6, -.3), (.2, 1.3, .7))): Z.cloud(M, 'fx_smoke', f'smoke_{k + 1}', (c[0] + x, c[1] + y, c[2] + z), 1.5, 1.5, (0, 30 * k, 0))
def cannon(M):
    """反動は barrel の中の barrel_slide に付ける (barrel の向きはゲームが決める)。砲口の光と煙も barrel の子"""
    E = .60; A = act(M); fx = hide(M); back = lambda t: num(T((0, 0), (.04, 1), (.09, .92), (.2, .35), (.33, -.08), (.45, 0), (E, 0))(t))
    def f(t, o):
        b = back(t); o['fx_flash'] = o['fx_smoke'] = (I3, np.zeros(3), ONE * 0.); o['root'] = (I3, None, None); o['barrel_slide'] = (rx(4 * b), np.array([0, .3 * b, 7. * b]), None); o['turret'] = (rx(1.6 * b), np.array([0, -.35 * b, .8 * b]), None); o['base'] = (I3, None, np.array([1 + .015 * b, 1 - .06 * b, 1 + .015 * b]))
        g = 90 * ease(.04, .5, t) - 40 * bump(0, .04, .06, .3, t)
        for n, s in (('right', 1), ('left', 1)): o[f'{n}_gear'] = (rx(g * s), None, None); o[f'{n}_pinion'] = (rx(-2 * g * s), None, None)
        o['hand_long'] = (rz(360 * ease(0, .55, t)), None, None); o['hand_short'] = (rz(30 * bump(0, .06, .1, .5, t)), None, None)
        if t < .15: u = t / .15; o['fx_flash'] = (rz(70 * u), np.array([0, 0, -13 - 3 * u]), ONE * 5 * (.75 + .5 * u) * (1 - u ** 3))
        if .02 < t < .56: u = (t - .02) / .54; o['fx_smoke'] = (rz(40 * u), np.array([0, 4 * u * u, -14 - 9 * (1 - (1 - u) ** 2)]), ONE * 5 * (.4 + .9 * u) * (1 - u ** 3))
        fx(t, o, None)
    return make(M, [Free(A, 'fire', E, False, f)])
def core_fx(M): Z.burst_(M, 'fx_burst', (0, 10, 0), 4, [(6 * math.sin(a) * math.cos(b), 6 * math.sin(b), 6 * math.cos(a) * math.cos(b), 1.5, 3.5, 1) for a, b in ((0, .5), (1.05, -.4), (2.1, .5), (3.14, -.4), (4.2, .5), (5.2, -.4))])
def core(M):
    A = act(M); fx = hide(M); L = 2.0; RO, RI_ = A.local('ring_outer'), A.local('ring_inner'); SH = ['n', 's', 'e', 'w', 'u', 'd']; D = dict(n=(0, 0, -1), s=(0, 0, 1), e=(1, 0, 0), w=(-1, 0, 0), u=(0, 1, 0), d=(0, -1, 0))
    def idle(t, o):
        o['root'] = (I3, None, None); o['all'] = (I3, np.array([0, .6 * sn(t, L), 0]), None); o['core'] = (ry(360 * t / L), None, ONE * (1 + .05 * sn(t, L, 2))); o['ring_outer'] = (rz(10 * sn(t, L)) @ ry(12 * sn(t, L, 1, 1)) @ RO @ rz(360 * t / L), None, None); o['ring_inner'] = (ry(-360 * t / L) @ rz(14 * sn(t, L, 1, 2)) @ RI_, None, None)
        for k, n in enumerate(SH): o[f'shell_{n}'] = (I3, np.array(D[n]) * (.25 + .25 * sn(t, L, 2)), None)
        fx(t, o, None)
    E = .60; R = np.random.default_rng(3); J = R.uniform(-1, 1, (6, 3))
    def hit(t, o):
        a = bump(0, .05, .12, E, t); j = a * (1 - ease(.35, E, t)); q = lambda p: math.sin(95 * t + p)
        o['root'] = (I3, None, None); o['all'] = (rz(5 * j * q(0)) @ rx(5 * j * q(2)), np.array([.9 * j * q(1), .7 * j * q(3), .9 * j * q(4)]), None); o['core'] = (ry(40 * j * q(1) * .3), None, ONE * (1 - .22 * bump(0, .04, .06, .3, t) + .16 * bump(.08, .18, .22, .5, t))); o['ring_outer'] = (rx(26 * a) @ rz(-14 * a) @ RO @ rz(-60 * a), None, ONE * (1 + .1 * a)); o['ring_inner'] = (rz(32 * a) @ rx(20 * a) @ RI_, None, ONE * (1 + .06 * a))
        for k, n in enumerate(SH): o[f'shell_{n}'] = (rx(45 * a * J[k, 0]) @ ry(45 * a * J[k, 1]) @ rz(45 * a * J[k, 2]), np.array(D[n]) * 3.4 * a + J[k] * .8 * a, None)
        if .01 < t < .34: u = (t - .01) / .33; fxset(M, o, 'fx_burst', ry(50 * u), (0, 10, 0), 4 * (.5 + 1. * (1 - (1 - u) ** 2)) * (1 - u ** 3))
        fx(t, o, None)
    return make(M, [Free(A, 'idle', L, True, idle), Free(A, 'hit', E, False, hit)])
def stele_fx(M): Z.glowring(M, 'fx_ring', (0, 3.5, 0), 2.5, 8, 2.25, 1, Z.LV[1:], 2)
def stele(M):
    """灯: 石の中の板を z に拡大して表へ出す。1.0 = 隠れている、1.38 = 点いている"""
    A = act(M); fx = lambda t, o: o.setdefault('fx_ring', (I3, None, ONE * 0.)); g = lambda z: np.array([1., 1., z]); ON = 1.38
    def light(t, o):
        k = num(T((0, 0), (.12, .0), (.3, 1.25), (.45, 1), (.8, 1))(t)); o['root'] = (I3, None, None); o['stele'] = (I3, np.array([0, .35 * bump(.1, .22, .28, .5, t), 0]), None); o['fx_glow'] = (I3, None, g(1 + (ON - 1) * k))
        if .12 < t < .78: u = (t - .12) / .66; q = 1 - (1 - u) ** 2; o['fx_ring'] = (ry(80 * u), np.array([0, 18 * q, 0]), np.array([3.6 - .5 * q, 2.4 * (1 - u ** 3), 3. - .4 * q]) * min(1, u * 8))
        fx(t, o)
    def lit_(t, o): o['root'] = (I3, None, None); o['stele'] = (I3, None, None); s = 1 + .022 * (1 - math.cos(2 * math.pi * t / 2.)); o['fx_glow'] = (I3, None, np.array([s, s, ON * (1 + .04 * (1 - math.cos(2 * math.pi * t / 2.)))])); fx(t, o)
    return make(M, [Free(A, 'light', .80, False, light), Free(A, 'lit', 2.0, True, lit_)])
