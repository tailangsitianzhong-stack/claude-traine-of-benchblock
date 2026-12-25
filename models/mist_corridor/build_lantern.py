#!/usr/bin/env python3
"""霧の灯籠 spirit_lantern: 順に灯していく石と樹脂の灯籠 (高さ 24px)。炎は fx_flame の骨 (普段は大きさ 0)。胴に欠けた太陽の彫り。"""
from mist import *
M = Model('spirit_lantern', 128, 2, SH, uvh=64); C, S, bone = M.C, M.S, M.bone; ds = lambda m=.2, l=0.: rock(DS, m, .4, lift=l + .4, crack=.35); cu = lambda l=0.: met(CU, l)
bone('root', None, (0, 0, 0)); bone('post', 'root', (0, 3, 0)); bone('house', 'post', (0, 11, 0)); bone('fx_flame', 'house', (0, 11.75, 0))
C('root', 'base_a', (-6, 0, -6), (6, 1.75, 6), ds(.45, -.2)); C('root', 'base_b', (-4.75, 1.75, -4.75), (4.75, 3.25, 4.75), trim(ds(.15, .2), CU, 1, sides='t')); S('root', 'moss_r', (3, 0, -7), (6.5, 1.25, -4.75), moss_(.2), (0, 12, 0), (5, 0, -6))
def pst(q):
    """彫った紋章 (消えているあいだは暗い溝)"""
    return ds(.1, .1)(q)
sun_ = stamp(pst, SUN13, 0, 6.25, ('north', 'south'), halo=False); C('post', 'pillar', (-3.25, 3, -3.25), (3.25, 9.5, 3.25), lambda q: (lambda c: ramp(DS, .1) if len(c) > 3 else c)(sun_(q)) if q.face in ('north', 'south') else pst(q)); S('post', 'rib', (2.75, 3.25, -3.6), (3.9, 9, -2.5), cu(.1)); S('post', 'rib_b', (2.75, 3.25, 2.5), (3.9, 9, 3.6), cu(-.1))
C('post', 'cap', (-4.25, 9.25, -4.25), (4.25, 10.5, 4.25), ds(.25, .3)); C('house', 'floor', (-5, 10.5, -5), (5, 11.5, 5), trim(ds(.1, .1), CU, 1)); 
for k, (x, z) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1))): C('house', f'col_{k + 1}', (min(x * 3.25, x * 4.5), 11.5, min(z * 3.25, z * 4.5)), (max(x * 3.25, x * 4.5), 17.5, max(z * 3.25, z * 4.5)), cu(.2))
C('house', 'bowl', (-2.25, 11.25, -2.25), (2.25, 12.25, 2.25), res(-.6, 0)); C('house', 'lint_a', (-3.25, 16.5, -4.1), (3.25, 17.5, 4.1), ds(0, 0)); C('house', 'lint_b', (-4.1, 16.45, -3.25), (4.1, 17.45, 3.25), ds(0, 0))
C('house', 'roof_a', (-6.5, 17.5, -6.5), (6.5, 18.75, 6.5), ds(.5, .1)); C('house', 'roof_b', (-4.75, 18.75, -4.75), (4.75, 20, 4.75), ds(.35, .25)); C('house', 'roof_c', (-3, 20, -3), (3, 21.25, 3), ds(.2, .4))
S('house', 'horn', (5.5, 17.5, -7), (6.75, 20.25, -5.5), ds(0, .5), (0, 0, -20), (6, 18, -6)); S('house', 'horn_b', (5.5, 17.5, 5.5), (6.75, 20.25, 7), ds(0, .5), (0, 0, -20), (6, 18, 6)); C('house', 'gem', (-1.5, 21, -1.5), (1.5, 23, 1.5), res(.3, 0), (0, 45, 0), (0, 21, 0)); C('house', 'gem_t', (-.75, 22.75, -.75), (.75, 24, .75), res(.8, 0), (0, 45, 0), (0, 21, 0))
for k, (x, y, z, w, h) in enumerate(((3, 17.25, -6.6, 2, 2), (-4, 17.5, -6.6, 1.5, 1.5), (-6.6, 17.25, 2, 1.5, 2.5))): C('house', f'drip_{k + 1}', (x - w / 2, y - h, z - .5), (x + w / 2, y + 1.5, z + .5), taper(res(.2, 0), y - h, y, x if w != 1.5 or x > -6 else None or x, w / 2) if k < 2 else torn(res(.2, 0), y - h, h * .7, .5, k))
FO = np.array([0, 3.25, 0.]); M.bones['fx_flame']['origin'] = fl(FO)                                           # 炎は普段、柱の中に隠してある (light / lit で受け皿の上へ 8.75 上がる)
ember.fire(M, 'fx_flame', 'flame', fl(FO), 4, 5, 3, None, None, 2); C('fx_flame', 'flame_core', FO + [-.75, 0, -.75], FO + [.75, 2.5, .75], lambda q: glowc(4.9 - .8 * rnd(q.i, q.j) - .5 * (1 - q.j / q.h)))
s_ = stamp(lambda q: None, SUN13, 0, 6.25, ('north', 'south'), v=4.6, halo=False); bone('fx_sun', 'post', (0, 6.25, 0)); C('fx_sun', 'glow', (-3.25, 3, -2.75), (3.25, 9.5, 2.75), cut(lambda q: s_(q) if q.face in ('north', 'south') else None))      # 紋章の光。柱の中に隠れていて、z の拡大で表へ出る
import mist_props as Z; Z.lantern_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'lantern', None))
