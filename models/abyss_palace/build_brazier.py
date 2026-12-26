#!/usr/bin/env python3
"""聖火台 holy_brazier: 白い石の丸い段から、金の茎と葉が伸びて大きな水鉢形の皿を支える。花びらの縁の奥で聖なる火が燃える。"""
from palace import *
import pal_props as Z; V = Z.V
M = Model('holy_brazier', 128, 2, SH, uvh=128); C, bone = M.C, M.bone
bone('root', None, (0, 0, 0)); bone('base', 'root', (0, 0, 0)); bone('stem', 'root', (0, 5, 0)); bone('bowl', 'root', (0, 17, 0))
def oct_(b, name, r, y0, y1, paint, n=2, a0=0.):
    """正八角形の柱: 長方形の箱を n 向きに重ねる (上下の面は少しずつずらす)"""
    w = r * math.tan(math.pi / 8)
    for k in range(4): e = .02 * k; C(b, f'{name}_{k + 1}', (-w, y0 + e, -r), (w, y1 - e, r), paint, (0, a0 + 45 * k, 0), (0, 0, 0)); share(M, name)
oct_('base', 'step_a', 11, 0, 2.5, hstone(-.4, 1, 't')); oct_('base', 'step_b', 8.5, 2.4, 4.75, hstone(.2, 2, 'b')); oct_('base', 'step_c', 6, 4.6, 6, goldm(.2, 0))
# ---- 茎: 石の芯に金の巻き葉
C('stem', 'core', (-2.75, 5.5, -2.75), (2.75, 17, 2.75), hstone(.1, 3), (0, 45, 0)); C('stem', 'core_b', (-2.25, 5.5, -2.25), (2.25, 17.1, 2.25), hstone(.3, 4)); C('stem', 'knot_1', (-3.5, 9.5, -3.5), (3.5, 11.5, 3.5), goldm(.4, 0)); C('stem', 'knot_2', (-3.4, 9.75, -3.4), (3.4, 11.25, 3.4), goldm(.1, 0), (0, 45, 0))
def leaf(q):
    if q.face not in ('north', 'south'): return None
    u = (q.y - 5.5) / 8.5; w = 2.9 * (math.sin(math.pi * (.25 + .5 * u / .4)) if u < .4 else (1 - (u - .4) / .62) ** .7) if u < 1 else 0; return None if abs(q.x) > w else ramp(AU, 3. + (1.5 if abs(q.x) > w - .6 else 0) - 1.4 * (abs(q.x) < .3) + .8 * u)
for k in range(4):
    b = f'leaf_{k + 1}'; bone(b, 'stem', (0, 5.5, 0), (0, 45 + 90 * k, 0)); C(b, f'lf_{k + 1}', (-3, 5.5, -4.5), (3, 14, -4), cut(leaf), (-34, 0, 0), (0, 5.5, -4.25)); share(M, 'leaf'); P = [V(0, 5.5, -3), V(0, 8.75, -6.25), V(0, 13, -7.75), V(0, 17.5, -6.5)]   # 皿を支える金の腕
    for i in range(3): p, d = P[i], P[i + 1] - P[i]; C(b, f'arm_{k + 1}{"abc"[i]}', p + [-.75, -.25, -.75], p + [.75, round(float(np.linalg.norm(d)) * 2) / 2 + .25, .75], goldm(.1 + .3 * i, 0), (math.degrees(math.atan2(d[2], d[1])), 0, 0), fl(p)); share(M, ('arm', i))
# ---- 皿: 下から広がる3段と、石の花びら
oct_('bowl', 'dish_a', 5.5, 16.5, 18.25, goldm(-.1, 0)); oct_('bowl', 'dish_b', 8.25, 18., 20.25, hstone(.3, 5, 't')); oct_('bowl', 'dish_c', 9.75, 20., 21.75, goldm(.3, 0), a0=0)
def petal(q):
    if q.face not in ('north', 'south', 'up'): return None
    u = (q.y - 20.75) / 5.5; w = 3.6 * (1 if u < .35 else math.sqrt(max(0, 1 - ((u - .35) / .67) ** 2)))
    if q.face == 'up': return ramp(AU, 5) if abs(q.x) < 1 else None
    if abs(q.x) > w: return None
    if abs(q.x) > w - .6 or u > .9: return (*ramp(HF, 2.6)[:3], 1) if q.face == 'north' else ramp(AU, 4.6)
    return ramp(HS, 3.7 + 1.2 * u - .9 * (abs(q.x) < .3)) if q.face == 'north' else (*ramp(HF, 3.4 - 2.4 * u)[:3], .7)
for k in range(8): b = f'pt_{k + 1}'; bone(b, 'bowl', (0, 20.75, 0), (0, 45 * k, 0)); C(b, f'petal_{k + 1}', (-3.75, 20.75, -9.35), (3.75, 26.25, -8.85), cut(petal), (-13, 0, 0), (0, 20.75, -9.1)); share(M, 'petal')
C('bowl', 'coal', (-6.5, 21.25, -6.5), (6.5, 22.5, 6.5), ember(3.2, HF)); C('bowl', 'coal_b', (-6.4, 21.3, -6.4), (6.4, 22.75, 6.4), ember(3.6, HF), (0, 45, 0))
# ---- 聖なる火
bone('fx_flame', 'root', (0, 22, 0))
for k, (x, z, w, h) in enumerate(((0, 0, 11, 17.5), (3.4, 2, 6.5, 11), (-3.4, 1.6, 6.5, 12), (.4, -3.8, 6.5, 10), (-.6, 4.2, 5.5, 8.5))): b = f'flame_{k + 1}'; bone(b, 'fx_flame', (x, 22, z)); fire(M, b, f'f{k + 1}', (x, 22.1 + .05 * k, z), w, h, 2 * k or 14, HF, a0=45 if k else 0, n=3 if k == 0 else 2)
getattr(Z, 'brazier_fx', lambda M: None)(M)
if __name__ == '__main__': finish(M, getattr(Z, 'brazier', None))
