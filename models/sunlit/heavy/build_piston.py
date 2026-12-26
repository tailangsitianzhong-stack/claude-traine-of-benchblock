#!/usr/bin/env python3
"""陽光の発条の撞き手 sunlit_piston_brute: 光条の並ぶ黄金の大ぜんまい、白く灼けた杭と四枚の光の刃、両肩の日輪。"""
from base import *
T, G, M = base('piston_brute', 'build_piston'); C, S = M.C, M.S; n0 = len(M.cubes); sc = G['sc']
for n in ('coil_*',): repaint(M, n, goldp(.1))
for n in ('coil_1', 'coil_5', 'coil_10', 'coil_15', 'gear_hub', 'arbor_cap'): repaint(M, n, glowbox())
for n in ('rpad_low*', 'brl_end*', 'brl_top*', 'belt*', 'lcuff*', 'hook'): repaint(M, n, goldp(.1))
for n in ('brow', 'brl_mid*', 'pipe*', 'bolt*'): repaint(M, n, platp(.2))
for n in ('lpad', 'chest_top', 'knee*', 'loin', 'pec*'): repaint(M, n, gilt)
repaint(M, 'ram_tip', white(4, 5)); repaint(M, 'ram_mid*', white(2.6, 4.4)); repaint(M, 'ram_head*', U.PAINT['trim'](platp(-.2), GOLD, 1, lift=.5)); repaint(M, 'rod_*', lambda q: glowc(3.4 + 1.2 * rnd(q.i, q.j // 2)) if q.j % 8 in (0, 1) else platp(.1)(q))
# ---- 1. ぜんまいの外に並ぶ光条 (巻くと一緒に回る)
PC = G['P_']                                                                                                      # 渦のいちばん外の一巻き
for k in range(8):
    m = (PC[k + 9] + PC[k + 10]) / 2 - sc; r = math.hypot(m[0], m[1]); ray(M, 'spring', f'sun_sp{k + 1}', sc, -math.degrees(math.atan2(m[0], m[1])), r + .5, 4.25 if k % 2 else 3.25, 2 if k % 2 else 1.5, 1.25 + .06 * (k % 2))
sun(M, 'spring', 'sun_sc', sc + [0, 0, 3.6], 2.5, .5, r=.99, n=8)
# ---- 2. 右肩: 歯車の日輪と光条、左肩: 日輪
sun(M, 'gear', 'sun_ge', (12, 27.5, -8.35), 2.75, .5, r=.55, n=8)
Q = np.array([8, 25.5, 0]); at = lambda s, *p: (Q + rot((0, 0, -8)) @ (np.array(p, float) - Q)) * [s, 1, 1]
rays(M, 'right_pauldron', 'sun_pr', at(1, 13, 30.5, 0), 1.5, [(-2, 5.5, 2), (-30, 6.5, 2.25), (-58, 5.5, 2)], 1.25); rays(M, 'left_pauldron', 'sun_pl', at(-1, 12.5, 29.5, 0), 1.5, [(2, 5, 2), (30, 5.5, 2.25), (58, 5, 2)], 1.25)
sun(M, 'left_pauldron', 'sun_pf', at(-1, 11.5, 27, -5.75), 2.75, .5, 'z', (0, 0, 8), r=.62, n=8)
# ---- 3. 杭: 四方に張り出す光の刃
for k in range(4): C('pile', f'sun_bl{k + 1}', (11.25, -3.5, -5.75), (12.25, 2.75, -4), white(1.6, 5), (0, 90 * k + 45, 0), (11.75, 0, 0)); M.cubes[-1].update(**({} if k == 0 else dict(mirror_of=len(M.cubes) - 1 - k, same=True)))
# ---- 4. 額と拳
rays(M, 'head', 'sun_hd', (0, 31, -10.5), 1, [(0, 3.5, 1.5), (-42, 3, 1.25), (42, 3, 1.25)], .75); repaint(M, 'knuckle', glowbox())
pool(M, n0)
if __name__ == '__main__': import heavy_foes as Z; done(M, Z.piston)
