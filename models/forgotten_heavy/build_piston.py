#!/usr/bin/env python3
"""発条の撞き手 piston_brute: 苔むした石と緑青の銅の大男。右腕が太い撞き出しの杭、背に巻き上がった大ぜんまい、左手は大きな素手の拳。"""
from heavy import *
M = Model('piston_brute', 128, 2, SH, uvh=128); C, S, bone = M.C, M.S, M.bone; st = stone; M.pad = 0; joint = tone(DS, (2, 2), .9); pa = patina
base(M, (0, 10.5, 0), (0, 13.5, 0), (0, 26, -4.5), (11, 24, 0), (11.75, 17, 0), (4.75, 10.5, 0), (4.75, 6.25, -.25), (4.75, 2.5, 0), (8, 25.5, 0))
RH, LH = np.array([14.75, 10.5, -10]), np.array([-14, 8.25, -7.5]); limb(M, 'right_arm', 'right_forearm', (11.75, 4, 0), RH, (1, -.3, .9)); limb(M, 'left_arm', 'left_forearm', (-11.75, 4, 0), LH, (-1, -.3, .8)); feet(M, 4.75, 2.5, lambda s: (5.4 * s, 2.55, -.4 * s), 16)
# ---- 頭: 小さく、銅の襟に埋まる
def face(q):
    if q.face == 'north' and 27.5 <= q.y < 29.5 and abs(q.x) < 3.25: return glowc(4.2 - .7 * (abs(q.x) > 2.25)) if 1 <= abs(q.x) < 2.75 and 28 <= q.y < 29 else VOID
    return st(.3, .4)(q)
C('head', 'skull', (-3.5, 25.5, -10), (3.5, 32.5, -3), face); C('head', 'brow', (-4, 29.25, -11.25), (4, 31.75, -8), st(.15, .2, .35)); C('head', 'nose', (-.75, 27, -11), (.75, 29.75, -9.75), st(0, 0, .5)); C('head', 'jaw', (-3.75, 24.25, -10.75), (3.75, 27.25, -7), lambda q: ramp(DS, .3) if q.face == 'north' and q.j in (1, 2, 3) and q.i % 3 == 1 else pa(.2)(q)); C('head', 'cap', (-2.75, 32.25, -9.25), (2.75, 34, -3.75), st(.6, .5, .1)); S('head', 'bolt', (3.25, 27.75, -7.5), (4.5, 30.25, -5), red(.4))
# ---- 胴
C('chest', 'chest_box', (-8.5, 16, -5.5), (8.5, 27, 4.5), st(.32, .5, .02)); band(M, 'chest', 'collar', (-5.5, 25.5, -8.75), (5.5, 28, 1.25), 1, trim(pa(-.1), CO, 1, sides='t', lift=.6)); C('chest', 'chest_top', (-6.5, 26.75, -1.5), (6.5, 29.5, 5.5), st(.65, .7, .05)); C('chest', 'back', (-7.25, 17.5, 4.25), (7.25, 27.5, 7), st(.4, .5, .05))
C('chest', 'emblem', (-4.75, 15.75, -7), (4.75, 25.25, -5.25), stamp(trim(lambda q: ramp(DS, .5 + .6 * rnd(q.i // 2, q.j // 2, 3)), CO, 1, lift=.6), SUN17, 0, 20.5, halo=False)); S('chest', 'pec', (5, 19, -6.75), (9, 25.5, -4.75), st(.35, .5, .25)); S('chest', 'rib', (5.25, 15.75, -6.4), (9, 18.75, -1.5), rivets(pa(0), CO, 6))
C('body', 'waist', (-6.5, 12.25, -3.75), (6.5, 16.25, 3.75), st(.1, .1, -.4)); band(M, 'body', 'belt', (-7.75, 10.75, -5.25), (7.75, 13.25, 5.25), 1, rivets(red(-.1), GD, 6)); C('body', 'pelvis', (-6.75, 8, -4.25), (6.75, 12.25, 4.25), st(.25, .3, 0)); C('body', 'loin', (-3, 4.75, -5.9), (3, 11.75, -4.6), trim(st(.35, .5, .15), CO, 1, sides='b', lift=.4)); C('body', 'loin_b', (-3, 4.75, 4.6), (3, 11.75, 5.9), st(0), (0, 0, 0)); M.cubes[-1].update(mirror_of=len(M.cubes) - 2, same=True); S('body', 'hip', (6.5, 6, -3.75), (8.75, 11.75, 3.75), trim(pa(.1), CO, 1, sides='b', lift=.4), (0, 0, 10), (7.5, 11.5, 0))
# 圧力計: 左の腰の光る窓
C('body', 'gauge', (-7.75, 11, -6.75), (-4.25, 14.5, -5.25), boxgem(CO, None, 1, v=4.4))
# ---- 背の大ぜんまい: 渦に巻いた銅の帯 (+Z から見て巻く)
sc = np.array([0, 28, 11.]); bone('spring', 'chest', sc); n = 17
P_ = [sc + [r * math.sin(a), r * math.cos(a), 0] for k in range(n + 1) for a, r in [(math.radians(200 + 43 * k), 2.75 + 6.75 * (k / n) ** 1.05)]]
for k, (p, q) in enumerate(zip(P_, P_[1:])): seg(M, 'spring', f'coil_{k + 1}', p, q, 1.75, 3.5 - .1 * (k % 2), met(CO if k % 5 == 4 else CU, .35 - .02 * k), (0, 0, 1), .45)
drum(M, 'spring', 'arbor', sc, 4, 5, red(.3), 'z', .25); C('spring', 'arbor_cap', sc + [-1.25, -1.25, 2], sc + [1.25, 1.25, 3.25], met(GD, .4)); C('chest', 'mount', (-2.5, 25.5, 5.5), (2.5, 30.5, 9.25), met(DS, .5)); C('spring', 'hook', P_[-1] - [1.25, 1.25, 1.75], P_[-1] + [1.25, 1.25, 1.75], met(GD, .3))
# ---- 右肩: 銅の大肩当てと歯車、左肩: 苔むした石
R_, O_ = (0, 0, -8), (8, 25.5, 0); r_ = lambda n, a, z, p: C('right_pauldron', n, a, z, p, R_, O_); l_ = lambda n, a, z, p: C('left_pauldron', n, *mm(-1, a, z), p, (0, 0, 8), (-8, 25.5, 0))
r_('rpad', (7, 23.5, -5.75), (16.5, 31.5, 5.75), trim(pa(.05), CO, 1, lift=.5)); r_('rpad_t', (8.5, 31.25, -4.25), (15, 32.75, 4.25), pa(.3, .3, 2)); band(M, 'right_pauldron', 'rpad_low', (8.25, 21, -5.25), (17.25, 24, 5.25), 1, rivets(red(-.15), GD, 6), 'nse', R_, O_); l_('lpad', (7, 22.5, -5.25), (15.75, 30.5, 5.25), st(.55, .8, .1)); l_('lpad_t', (8.25, 30, -3.25), (13.75, 31.75, 3.25), moss_(.1))
bone('gear', 'right_pauldron', (12, 27.5, -6.25), (0, 0, -8)); cog(M, 'gear', 'gear', (12, 27.5, -6.9), 3.5, 1.25, GD, ring=.5, dark=[(60, 34, 20), (104, 60, 34), (140, 84, 44)]); C('gear', 'gear_hub', (11.25, 26.75, -8.1), (12.75, 28.25, -7), red(.6), (0, 0, 0))
# ---- 右腕: 二の腕と、撞き出しの筒 (下が筒先)
C('right_arm', 'rarm', (8.75, 16.5, -3), (14, 24, 3), joint); O = np.array([11.75, 0, 0]); f_ = lambda n, y, w, L, p, k=.25: pipe(M, 'right_forearm', n, O + [0, y, 0], w, L, p, 'y', k)
pipe(M, 'right_forearm', 'elbow', O + [0, 16.75, 0], 6.5, 8, red(.1), 'x', .25); f_('barrel', 10, 9, 9.5, pa(.05, .38, 1)); f_('brl_top', 14.6, 10, 1.75, rivets(red(.2), GD, 5), .2); f_('brl_mid', 9.75, 9.75, 1.25, red(.1)); f_('brl_end', 5.25, 10.5, 2.75, (lambda p: lambda q: VOID if q.face == 'down' and min(edge(q)) > 1 else p(q))(rivets(red(.3), GD, 5)))
C('right_forearm', 'window', (10.25, 11, -5.4), (13.25, 13.5, -4.2), boxgem(GD, None, 1, v=4.2)); C('right_forearm', 'pipe_a', (15.75, 6.5, -2.9), (17.25, 15, -1.4), red(.4)); C('right_forearm', 'pipe_b', (15.75, 6.5, 1.4), (17.25, 15, 2.9), red(.4)); M.cubes[-1].update(mirror_of=len(M.cubes) - 2, same=True)
P0 = (11.75, 4, 0); bone('pile', 'right_forearm', P0); p_ = lambda n, y, w, L, p, k=.25: pipe(M, 'pile', n, O + [0, y, 0], w, L, p, 'y', k)
p_('ram_neck', 3.75, 6, 2.5, met(ST, -.4)); p_('ram_head', .75, 8.5, 4, trim(met(ST, -.7), CO, 1, lift=.3)); p_('ram_mid', -2, 6.5, 2, met(ST, -.1)); C('pile', 'ram_tip', (9.75, -4.75, -2), (13.75, -2.5, 2), met(ST, .5))
for k, w in ((1, 5.5), (2, 5.5)): bone(f'fx_rod_{k}', 'right_forearm', P0); C(f'fx_rod_{k}', f'rod_{k}', (11.75 - w / 2, 4, -w / 2), (11.75 + w / 2, 16.5, w / 2), lambda q: ramp(ST, (3.4 if q.i in (1, 2) else 2.2 if q.i < q.w - 2 else 1.2) + (rnd(q.i, q.j // 3, q.n) - .5) * .4 - .9 * (q.j % 8 == 0)))
M.cubes[-1].update(mirror_of=len(M.cubes) - 2, same=True)
# ---- 左腕: 大きな石の拳
C('left_arm', 'larm', (-14, 16.5, -3), (-8.75, 24, 3), joint); twin(M, 'rarm', 'larm'); C('left_forearm', 'lfore', (-16.25, 8, -4.5), (-7.25, 17.5, 4.5), st(.32, .5, .05)); band(M, 'left_forearm', 'lcuff', (-16.75, 8, -5.5), (-6.75, 10.5, 5.5), .5, rivets(pa(.1), CO, 6))
up_ = lambda p: sidep(p); C('left_forearm', 'fist', (-15.75, 2.75, -4), (-7.75, 8.5, 4), st(.05, 0, .1)); [C('left_forearm', f'lfing_{k + 1}', (-15 + 1.9 * k, -.25 + .25 * (k in (0, 3)), -4.25), (-13.1 + 1.9 * k, 3.25, 3.25), up_(st(.05, 0, .5 - .35 * (k % 2), crack=0))) for k in range(4)]; C('left_forearm', 'thumb', (-8, 2, -5), (-5.75, 6, -1.5), up_(st(0, 0, .4, crack=0))); C('left_forearm', 'knuckle', (-19.4, 1, -1.25), (-10.6, 5.25, 1.25), trim(pa(.2), CO, 1, lift=.6), (0, 90, 0), (-15, 3, 0))
# ---- 脚
S('right_leg', 'thigh', (1.25, 6, -3.5), (8.5, 10.75, 3.5), st(.2, .3, -.15)); S('right_shin', 'shin', (1, 2.75, -3.5), (8.5, 7, 3.25), st(.25, .35, -.05)); S('right_shin', 'knee', (1.75, 4.75, -5.5), (7.75, 9, -3.5), trim(pa(.1), CO, 1, lift=.5)); S('right_foot', 'foot', (.6, 0, -4.5), (8.9, 3.25, 4.5), st(.2, .25, 0)); [S('right_foot', f'toe_{k + 1}', (.75 + 4.05 * k, 0, -7), (4.55 + 4.05 * k, 2.75, -4), st(.12, .2, .35)) for k in range(2)]
import heavy_foes as Z; Z.piston_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'piston', None))
