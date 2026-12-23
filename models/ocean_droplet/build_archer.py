#!/usr/bin/env python3
"""射手 ocean_archer: 宙に浮くくらげ。触手の1本が水の砲口になっている。"""
from ocean import *
M = Model('ocean_archer', 128, 2, OCEAN_SHADE, uvh=128); C, S, bone = M.C, M.S, M.bone; M.pad = 1
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 19, 0)); bone('bubbles', 'root', (0, 2.5, 0))
def A(c, a): M.cubes[-1]['alpha'] = a
# ---- 傘: 中の濃い体 -> 外の透ける膜 の順
def corep(q):
    v = 1.0 + 1.9 * (q.y - 20) / 7 + (noise(q, 5, 2) - .5) * 1.7; return glo(v, [(28, 74, 118), (40, 114, 146), (70, 164, 176), (120, 206, 200), (180, 236, 226)])
C('body', 'core', (-5, 20, -5), (5, 25.5, 5), corep); C('body', 'core_top', (-3.75, 25.5, -3.75), (3.75, 27, 3.75), corep)
def bell(q):
    e, t, b = edge(q); m = min(e, t, b)
    if m == 0: return ramp(JE, 3.7)
    x, y = q.i / q.w, q.j / q.h
    if q.face not in ('up', 'down') and q.h > 8:
        if m == 1: return ramp(JE, 2.7)
        if x < .16 and .15 < y < .4 and rnd(q.i // 2, q.j, q.n) > .25 or .74 < x - .12 * (1 - y) < .8 and .5 < y < .82: return ramp(JE, 4)
        inn = (abs(x - .5) / .42) ** 3 + (abs(y - .55) / .42) ** 3 + (rnd(q.i // 2, q.j // 2, q.n, F(q)) - .5) * .35
        if inn < 1: return ramp([(44, 96, 140), (58, 134, 160), (84, 176, 184), (124, 210, 204)], 2.9 - 2.6 * y + (noise(q, 3, 4) - .5) * 1.4)
    return ramp(JE, 2.6 + (noise(q, 3, 6) - .5) * 1.3 + (.4 if q.face == 'up' else 0))
al = lambda q: 235 if min(edge(q)) == 0 else 172
for n, w, y0, y1 in [('bell', 7, 19, 25.75), ('bell_b', 6, 25.75, 27.5), ('bell_c', 4.75, 27.5, 29)]: C('body', n, (-w, y0, -w), (w, y1, w), bell); A(0, al)
C('body', 'skirt', (-5.5, 18, -5.5), (5.5, 19, 5.5), lambda q: ramp(JE, 1.2 + rnd(q.i // 3, q.n, F(q)) * 1.2)); C('body', 'skirt_low', (-2.75, 17, -6), (3, 18.5, 6), lambda q: ramp(JE, 1 + rnd(q.i // 3, q.n, F(q)) * 1.2)); C('body', 'skirt_side', (-6, 17.25, -2.5), (6, 18.75, 3), lambda q: ramp(JE, 1 + rnd(q.i // 3, q.n, F(q)) * 1.2))
for k, (x, z, d, u, kd, fl, tw) in enumerate([(-1.2, -.5, (-.12, 1, 0), 1, 'T', True, 0), (1.3, .3, (.15, 1, 0), 1, 'T', False, 10), (3, -.3, (.55, 1, .1), .75, 'W', False, 0), (-3, .2, (-.55, 1, -.1), .75, 'W', True, 0), (.2, 2.4, (0, 1, .4), .75, 'Y', False, 60), (-.4, -2.6, (.1, 1, -.45), .75, 'S', False, 70)]): coral(M, 'body', f'coral_{k + 1}', (x, 28.9, z), d, u, kd, CO, tw, fl)
# ---- 触手: 節のあるくさり。根元 a と先 b の2ボーン。外へふくらんで先が内へ巻く
def link(seed, v0=1.7):
    def f(q):
        if q.face in ('up', 'down'): return ramp(JE, 1.2)
        return ramp(JE, v0 + (.9 if q.i == 0 else -.6 if q.i == q.w - 1 else 0) + (rnd(q.i, q.j // 2, seed, F(q)) - .5) * .9 - (.7 if q.j == q.h - 1 else 0))
    return f
def chain(name, p, az, tilts, ln, w=1.5, alpha=None, seed=0, split=2, v0=1.7):
    """az: 外へ開く向き (度, 0=前, +=右), tilts: 節ごとの外への傾き"""
    p = np.array(p, float); a = math.radians(az); o = np.array([math.sin(a), 0, -math.cos(a)]); par = 'body'
    for k, t in enumerate(tilts):
        if k in (0, split): b = f'{name}_{"ab"[k > 0]}'; bone(b, par, p); par = b
        t = math.radians(t); d = np.array([0, -math.cos(t), 0]) + o * math.sin(t); g = w - (.25 if k > 2 else 0); R = euler(basis(-d, o)); q = [float(v) for v in p]
        C(b, f'{name}_{k + 1}', (q[0] - g / 2, q[1] - ln + .25, q[2] - g / 2), (q[0] + g / 2, q[1] + .1, q[2] + g / 2), link(seed + k, v0), R, q)
        if alpha: M.cubes[-1]['alpha'] = alpha
        p = p + d * ln
T8 = [('t1', (3.4, 17.5, -3.6), 40, (4, 14, 22, 8, -14, -24), 2.75), ('t2', (-.6, 17.25, -4.6), -10, (2, 8, 14, 4, -10, -18, -22), 2.75), ('t3', (-3.9, 17.5, -3.2), -55, (6, 20, 28, 16, -10, -30), 2.75), ('t4', (-4.9, 17.75, .8), -95, (10, 26, 36, 24, 4), 2.75), ('t5', (4.9, 17.75, 1), 95, (8, 24, 30, 14, -8), 2.75), ('t6', (-2.2, 17.5, 4.2), -160, (4, 12, 18, 6, -10, -20), 2.75), ('t7', (2.4, 17.5, 4), 160, (4, 14, 20, 8, -8, -20), 2.75), ('t8', (0, 17, 1), 0, (0, 3, 5, 0, -4), 2.6)]
for k, (n, p, az, ti, ln) in enumerate(T8): chain(n, p, az, ti, ln, 1.5, 175 if k >= 5 else None, k * 7, 2 if len(ti) < 6 else 3, 1.7 if k < 5 else 2.1)
# ---- 砲の触手: 前から出て、右下へたわんで持ち上がり、前を狙う
PT = [np.array(v, float) for v in [(1.6, 17.5, -4.8), (1.8, 14.2, -5.4), (3, 11.6, -6.6), (5.2, 10.4, -7.4), (7, 11.6, -8.4)]]; par = 'body'
for k, (a, b) in enumerate(zip(PT, PT[1:])):
    if k in (0, 2): bn = 'arm' if k == 0 else 'arm_b'; bone(bn, par, a); par = bn
    d = b - a; L = float(np.linalg.norm(d)); q = [float(v) for v in a]; C(bn, f'arm_{k + 1}', (q[0] - 1, q[1] - .3, q[2] - 1), (q[0] + 1, q[1] + L + .1, q[2] + 1), link(50 + k, 1.6), aim(d, 15 * k), q)
N = PT[-1]; dn = unitv((.12, .1, -1)); child(M, 'nozzle', 'arm_b', N, basis(dn, (0, -1, 0))); K = lambda n, w, y0, y1, p: C('nozzle', n, N + (-w, y0, -w), N + (w, y1, w), p)
K('nozzle_base', 1.25, -.75, 1, link(60)); K('nozzle_ring', 2, .75, 2, coralp(CO, N[1] - 1, N[1] + 2.4)); K('nozzle_tube', 1.5, 2, 4.75, link(61, 2)); K('nozzle_lip', 2, 4.75, 5.75, lambda q: (glo(1.2 + rnd(q.i, q.j)) if min(edge(q)) > 1 else VOID if min(edge(q)) == 1 else ramp(JE, 3.4)) if q.face == 'up' else ramp(JE, 2.6 + (rnd(q.i, q.j, q.n) - .5)))
for x in (1, -1): C('nozzle', f'nozzle_side_{"rl"[x < 0]}', N + (min(x * 1.4, x * 1.9), 2, -1), N + (max(x * 1.4, x * 1.9), 4.75, 1), link(62, 1.5)); C('nozzle', f'nozzle_face_{"rl"[x < 0]}', N + (-1, 2, min(x * 1.4, x * 1.9)), N + (1, 4.75, max(x * 1.4, x * 1.9)), link(63, 2.4))
bone('fx_splash', 'nozzle', N + (0, 4, 0))                                               # 撃つ瞬間だけ大きくなる水しぶき
for k, (x, y, z, w, h) in enumerate([(0, 0, 0, .75, 1.5), (.45, .4, .2, .5, 1), (-.4, .5, -.2, .5, 1), (.1, .4, -.45, .5, 1.25), (-.1, .3, .45, .5, .75)]): C('fx_splash', f'fx_splash_{k + 1}', N + (x - w / 2, 3.4 + y, z - w / 2), N + (x + w / 2, 3.4 + y + h, z + w / 2), lambda q: glo(2.4 + 1.6 * rnd(q.i, q.j, q.n)), aim((x * .8, 1, z * .8)), N + (0, 3.4, 0))
for k, (x, y, z, s) in enumerate([(.5, 2, -1.5, 2), (3.4, 3.25, -.5, 1.25), (-2.4, 3.75, -1, .75), (1.4, 1, .5, .75), (-2.6, 1.4, .5, .5)]): C('bubbles', f'bubble_{k + 1}', (x - s / 2, y - s / 2 + .3, z - s / 2), (x + s / 2, y + s / 2 + .3, z + s / 2), glass(AQ, 1.6))
for b in M.bones.values():                                                               # 触手の先が床から離れるよう、全体を持ち上げる
    if b['name'] not in ('root', 'bubbles'): b['origin'][1] += 3
for c in M.cubes:
    if c['bone'] != 'bubbles':
        for k in ('a', 'z', 'origin'): c[k][1] += 3
        c['paint'] = (lambda p: lambda q: (setattr(q, 'y', q.y - 3), p(q))[1])(c['paint'])
if __name__ == '__main__':
    AN = []
    try: import ocean_small; AN = ocean_small.archer(M)
    except ImportError: pass
    settle(M).save(HERE + '/ocean_archer', AN)
