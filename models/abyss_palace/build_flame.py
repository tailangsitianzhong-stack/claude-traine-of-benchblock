#!/usr/bin/env python3
"""聖なる火 holy_flame: 持って歩く火の玉。白い芯のまわりを炎の衣がまわる。直径12、一番下が y=0。"""
from palace import *
import pal_props as Z; V = Z.V
M = Model('holy_flame', 128, 2, SH, uvh=64); C, bone = M.C, M.bone
bone('root', None, (0, 0, 0)); bone('fx_flame', 'root', (0, 6, 0)); bone('core', 'fx_flame', (0, 5.5, 0)); c = V(0, 5.5, 0)
def ball(v, hot=.42):
    """火の玉の面: 下ほど白く熱く、上へ向かって金色。段の角は少し濃い"""
    def f(q): e = min(q.i, q.j, q.w - 1 - q.i, q.h - 1 - q.j) == 0; return (*ramp(HF, v - hot * max(0, q.y - 3) - .35 * e * (q.face == "up") + 1.3 * (noise(q, 3, 4) - .5))[:3], 1)
    return f
for k, r in enumerate(((3, 3, 3), (5, 2, 2.1), (2.1, 5, 2), (2, 2.1, 5), (4.1, 3.6, 1.2), (1.2, 4.1, 3.6), (3.6, 1.2, 4.1), (4.3, 2.9, 2.6), (2.6, 4.3, 2.8), (2.8, 2.6, 4.3))): r = np.round(np.array(r) * .7, 2); C("core", f"core_{k + 1}", c - V(0, .4, 0) - r, c - V(0, .4, 0) + r, ball(4.5, .3))
def tongue(w, h, y0, sd):
    def f(q):
        if q.face not in ('north', 'south'): return None
        u = (q.y - y0) / h; x = (q.x - .9 * math.sin(3.4 * u + sd) * u) / (w / 2); r = math.sin(math.pi * min(.5, u * 1.3 + .1)) if u < .32 else (1 - (u - .32) / .68) ** .8; return None if abs(x) > r else (*ramp(HF, 3.9 - 2.7 * u - .9 * abs(x))[:3], 1)
    return cut(f)
for k in range(6):                                                                               # 炎の衣: 玉の横から立ち、頭の上で寄り合う
    b = f'veil_{k + 1}'; m = k % 2; y0, h, w, r, tl = ((3, 8.5, 3.5, 4.7, 16), (1.5, 7, 3, 4.6, 10))[m]; bone(b, 'fx_flame', (0, y0, 0), (0, 60 * k, 0)); C(b, f'vl_{k + 1}', (-w / 2 - .5, y0, -r - .5), (w / 2 + .5, y0 + h, -r), tongue(w, h, y0, 2 * m), (tl, 0, 0), (0, y0, -r)); share(M, ('veil', m))
bone('crest', 'fx_flame', (0, .5, 0)); fire(M, 'crest', 'cr', (0, .25, 0), 11.5, 14.5, 14, HF, a0=30, n=3)
for k in range(3): b = f'mote_{k + 1}'; bone(b, 'fx_flame', (0, 3.5 + 2 * k, 0), (0, 120 * k + 20, 0)); C(b, f'mt_{k + 1}', (-.5, 3 + 2 * k, -6), (.5, 4 + 2 * k, -5), ball(4.6), (45, 0, 45), (0, 3.5 + 2 * k, -5.5)); share(M, 'mote')
getattr(Z, 'flame_fx', lambda M: None)(M)
if __name__ == '__main__': finish(M, getattr(Z, 'flame', None))
