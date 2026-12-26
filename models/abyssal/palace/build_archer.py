#!/usr/bin/env python3
"""冥魂の射手 abyssal_silhouette_archer: 頭のうしろに切り絵の大きな三日月と、吊られた星。縁の火は冥魂の炎。弓の両端と帽子に人魂。"""
from common import *
M = pal('build_archer'); G = mob.G; C = M.C
c = (0, 23.4); R = 7.
moon = lambda x, y: math.hypot(x - c[0], y - c[1]) < R and math.hypot(x - c[0] - 1.2, y - c[1] - 2.6) > R * .86
C('head', 'ab_moon', (-7.5, 16, 1.9), (7.5, 31, 2.4), G.paper(moon, 5., G.AU, 4.6, back=3.6, dirs='lrud'))
star = lambda cx, cy, r: (lambda x, y: abs(x - cx) ** .6 + abs(y - cy) ** .6 < r ** .6)
for k, (x, y, r) in enumerate(((5.6, 28.6, 1.9), (-4.6, 29.4, 1.5))): M.bone(f'ab_star{k}', 'head', (x, y + 1.6, 2.1)); C(f'ab_star{k}', f'ab_st{k}', (x - 2, y - 2, 1.95 + .1 * k), (x + 2, y + 2, 2.35 + .1 * k), G.paper(star(x, y, r), 5.6, G.AU, 5.4, back=4))
s = len(M.cubes); horn(M, 'right_arm', 'ab_pd', [(4.8, 16.8, -.3), (6.6, 17.8, -.3), (7.2, 20.4, -.3)], 1, 1, .5); mirrored(M, s, )
B = np.array(M.bones['bow']['origin']); soulw(M, 'bow', 'bow_u', B + [0, 12.2, 4.6], 3); soulw(M, 'bow', 'bow_m', B + [0, .4, -2.4], 4)
soulw(M, 'head', 'hat', (4.6, 27.4, -1), 4); soulw(M, 'cape_2', 'cape_l', (-4.6, 7, 2.4), 3); soulw(M, 'cape_2', 'cape_r', (3.4, 5.6, 2.4), 3)
import palace_small as Z
def more(K, name, L, loop, t, o, v):
    e = Z.env(t, L, loop)
    for k in range(2): o[f'ab_star{k}'] = (Z.rz(9 * e * Z.sn(t, L, 1, 1.4 + 2 * k)), None, None)
if __name__ == '__main__': save(M, 'palace', lambda: moves(M, Z, 'archer', more))
