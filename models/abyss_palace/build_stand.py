#!/usr/bin/env python3
"""灯火台 light_stand: 黒い鉄の細いつる3本がねじれながら伸び、金の受け皿を持ち上げる。火が無い時は皿の縁だけが光る。"""
from palace import *
import pal_props as Z; V, unit = Z.V, Z.unit
M = Model('light_stand', 128, 2, SH, uvh=64); C, bone = M.C, M.bone; IRN_ = [(9, 9, 13), (18, 18, 25), (32, 32, 42), (52, 52, 66), (78, 78, 96), (112, 112, 132)]; ir = lambda l=0.: lambda q: ramp(IRN_, 2.1 + l + {'up': 1.2, 'down': -1.}.get(q.face, {'east': -.4, 'west': -.4}.get(q.face, 0)) + .9 * (min(q.i, q.w - 1 - q.i) == 0) + (rnd(q.i, q.j // 2) - .5) * .4)
bone('root', None, (0, 0, 0)); bone('base', 'root', (0, 0, 0)); bone('stem', 'root', (0, 3, 0)); bone('dish', 'root', (0, 24, 0))
C('base', 'hub_1', (-2.75, .75, -2.75), (2.75, 2.75, 2.75), ir(.2)); C('base', 'hub_2', (-2.5, .9, -2.5), (2.5, 3.25, 2.5), goldm(-.2, .15), (0, 45, 0))
for k in range(3):
    b = f'foot_{k + 1}'; bone(b, 'base', (0, 0, 0), (0, 120 * k, 0)); C(b, f'ft_a{k + 1}', (-.9, .9, -5.5), (.9, 2.5, -1.5), ir(.1), (-12, 0, 0), (0, 1.75, -2)); share(M, 'fa'); C(b, f'ft_b{k + 1}', (-1.25, 0, -7), (1.25, 1.5, -4.75), goldm(.2, .15)); share(M, 'fb')
# ---- ねじれるつる: 節ごとに回りながら上がる
N = 5
for k in range(3):
    P = [V(1.7 * math.sin(math.radians(120 * k + 55 * i)) * (1.25 if i == 0 else .75 if i in (2, 3) else 1), 2.5 + 4.35 * i, 1.7 * math.cos(math.radians(120 * k + 55 * i)) * (1.25 if i == 0 else .75 if i in (2, 3) else 1)) for i in range(N + 1)]
    for i in range(N): p, q_ = P[i], P[i + 1]; d = q_ - p; L = float(np.linalg.norm(d)); L = round(L * 2) / 2 + .5; C('stem', f'vine_{"abc"[k]}{i + 1}', p + [-.6, 0, -.6], p + [.65, L, .65], ir(.15 * (i % 2)), euler(basis(unit(d), (0, 0, 1))), fl(p)); share(M, ('v', L, i % 2))
C('stem', 'ring_1', (-2.25, 11.25, -2.25), (2.25, 12.5, 2.25), goldm(.4, .1), (0, 20, 0)); C('stem', 'ring_2', (-2.1, 11.4, -2.1), (2.1, 12.35, 2.1), goldm(0, .1), (0, 65, 0)); C('stem', 'heart', (-.6, 5, -.6), (.6, 23, .6), ir(-.8))
# ---- 受け皿
def oct_(b, name, r, y0, y1, paint):
    w = r * math.tan(math.pi / 8)
    for k in range(4): e = .02 * k; C(b, f'{name}_{k + 1}', (-w, y0 + e, -r), (w, y1 - e, r), paint, (0, 45 * k, 0), (0, 0, 0)); share(M, name)
def rim(q): return (*ramp(HF, 4.2 if q.face != 'up' else 3.4)[:3], 1) if (q.face == 'up' and (q.j in (0, q.h - 1))) or (q.face in ('north', 'south') and q.j == 0) else goldm(.2, .1)(q)
oct_('dish', 'cup', 3.5, 23.5, 25.25, ir(.3)); oct_('dish', 'plate', 6, 25, 27, rim)
def thorn(q):
    if q.face not in ('north', 'south'): return None
    u = (q.y - 26) / 4; w = 1.1 * (1 - u) + .28; return None if abs(q.x) > w else ramp(AU, 3. + 1.8 * u + (abs(q.x) > w - .5))
for k in range(4): b = f'th_{k + 1}'; bone(b, 'dish', (0, 26, 0), (0, 22.5 + 90 * k, 0)); C(b, f'thorn_{k + 1}', (-1.25, 26, -6.1), (1.25, 30, -5.6), cut(thorn), (-6, 0, 0), (0, 26, -5.85)); share(M, 'thorn')
C('dish', 'ash', (-3.75, 26.5, -3.75), (3.75, 27.25, 3.75), ir(-.9), (0, 22.5, 0))
bone('fx_flame', 'root', (0, 27, 0))
for k, (x, z, w, h) in enumerate(((0, 0, 7.5, 12), (1.9, 1.2, 4.5, 7.5), (-1.9, 1, 4.5, 8), (.2, -2.2, 4.5, 6.5))): b = f'flame_{k + 1}'; bone(b, 'fx_flame', (x, 27, z)); fire(M, b, f'f{k + 1}', (x, 27.35 + .05 * k, z), w, h, 2 * k + 1, HF)
getattr(Z, 'stand_fx', lambda M: None)(M)
if __name__ == '__main__': finish(M, getattr(Z, 'stand', None))
