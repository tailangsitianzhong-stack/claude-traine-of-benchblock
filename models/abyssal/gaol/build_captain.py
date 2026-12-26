#!/usr/bin/env python3
"""冥魂の牢番長 abyssal_gaol_captain: 杭の飾りが二重の扇になり、外の杭の先が燃える。左肩に曲がった白銀の角3本、斧槍は刃の縁が炎の色に焼け、背に大きな鉤。灯り籠のまわりを人魂が回る。"""
from common import *
M = gaol('build_captain'); G = mob.G
split(M, ['breast'], (0, 30.6), 7, 6.5, 3); split(M, ['breast_l'], (1.5, 26), 5, 4, 4); split(M, ['helm'], (-.4, 40), 6, 5, 6, faces=('east', 'west')); split(M, ['helm'], (0, 41), 7, 5, 6, faces=('south',)); split(M, ['lame_1', 'lame_2', 'lame_3'], (-.5, 32), 7, 7, 7, faces=('west',)); split(M, ['greave_r'], (3.4, 7), 5, 4, 8); split(M, ['tasset_a_r', 'tasset_b_r'], (5, 16), 6, 4.5, 9); gleam(M, ['buckle'])
# 兜: 杭の扇を二重に
for k in range(6):
    a = math.radians(-65 + 26 * k); d = np.array([-math.sin(a), math.cos(a), 0]); o = np.array([0, 42.5, 1.6]); L = 11.2 - .5 * abs(k - 2.5) ** 1.5; horn(M, 'head', f'ab_st{k}', [o + d * 3.2, o + d * (L - 2.4), o + d * L], 1.5, 1, .5)
soulw(M, 'head', 'crest', (0, 51.2, .25), 4)
# 左肩: 曲がった角。右肩: 鎖の上に人魂
R_, O_ = (0, 0, 10), (-8, 34.5, 0); t = lambda *p: turned(p, R_, O_)
for k, (z, L) in enumerate(((-2.8, 0), (0, 1.8), (2.8, .6))): horn(M, 'left_pauldron', f'ab_hn{k}', [t(-11.5, 35.8, z), t(-15.2, 38.2 + L * .4, z * 1.2), t(-16.6, 41.6 + L, z * 1.35), t(-15.8, 44.6 + L, z * 1.4)], 2, 1)
soulw(M, 'right_pauldron', 'coil', (9.6, 37.6, 0), 4)
# 斧槍: 刃の縁が焼ける。背に三日月の鉤、刃の付け根に人魂
H = np.array(M.bones['halberd']['origin']); A = lambda *p: H + np.array(p, float)
def hot(p):
    def f(q):
        c = p(q); return c if c is None else G.lit(G.ramp(FL, 5.2 - .55 * max(0, H[0] + 10.7 - q.x) - .4 * rnd(q.i, q.j // 2, 5))) if q.x > H[0] + 8.9 else c
    return f
wrap(M, ['hb_edge', 'hb_edge2', 'hb_edge3'], hot); split(M, ['hb_bl*'], (H[0] + 5, H[1] + 21.5), 7, 5.5, 11, faces=('north', 'south')); gleam(M, ['hb_gem', 'hb_jewel'] if any(c['name'] in ('hb_gem', 'hb_jewel') for c in M.cubes) else ['buckle'])
horn(M, 'halberd', 'ab_hk', [A(-3.5, 24.5, 0), A(-7.6, 26.2, 0), A(-9.6, 23, 0), A(-9.2, 19, 0), A(-7.4, 16.6, 0)], 2, 1, .4); horn(M, 'halberd', 'ab_up', [A(-1.2, 28, 0), A(-4.4, 30.6, 0), A(-5, 34.6, 0)], 1.5, 1, .5); horn(M, 'halberd', 'ab_ur', [A(1.2, 28, 0), A(4.4, 30.2, 0), A(5.2, 33.6, 0)], 1.5, 1, .5)
soulw(M, 'halberd', 'blade', A(-5.6, 27, 0), 3)
# 灯り籠: 屋根の角の飾りと、籠のまわりの人魂。背中に2つ
q = np.array(M.bones['lantern']['origin']); [soulw(M, 'lantern', f'ln{k}', q + [5.6 * math.cos(2.1 * k + .4), -9.5 + 2.2 * k, 5.6 * math.sin(2.1 * k + .4)], 2) for k in range(3)]
soulw(M, 'chest', 'back_r', (5.4, 31, 7.4), 4); soulw(M, 'chest', 'back_l', (0, 36.2, 7.2), 3)
import gaol_big as Z
if __name__ == '__main__': save(M, 'gaol', lambda: moves(M, Z, 'captain'))
