#!/usr/bin/env python3
"""時打ちの砲手 clock_gunner: 真鍮の大きなゴーグルと赤銅の革帽子。右腕が銅の小砲で、横の歯車を巻いて撃つ。背の編み籠に導火線のついた弾。"""
from clock import *
M = Model('clock_gunner', 128, 2, SH, uvh=80); C, S, bone = M.C, M.S, M.bone
le = lambda cs=LR, l=0.: tone(cs, (2, 2), 1.5 + l); cop = lambda l=0., cs=CO: met(cs, l); br = met(GD, .1); pants = tone(LD, (2, 3), 1.2)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 12, 0)); bone('chest', 'body', (0, 13.75, 0)); bone('head', 'chest', (0, 20, 0)); bone('basket', 'chest', (0, 18, 3)); bone('cloth_front', 'body', (0, 12.25, -2.75), (-7, 0, 0))
for s, n in side2():
    bone(f'{n}_arm', 'chest', (5.75 * s, 18.5, 0)); bone(f'{n}_pauldron', 'chest', (4.75 * s, 19, 0)); bone(f'{n}_forearm', f'{n}_arm', (6 * s, 14, 0)); bone(f'{n}_leg', 'root', (2.4 * s, 12, 0)); bone(f'{n}_shin', f'{n}_leg', (2.4 * s, 6.75, -.25)); bone(f'{n}_foot', f'{n}_shin', (2.4 * s, 2.25, 0))
RH, LH = np.array([6.75, 14.25, -4.25]), np.array([-7.6, 9.6, -2.5]); limb(M, 'right_arm', 'right_forearm', (6, 9.25, 0), RH, (1, -.6, .5)); limb(M, 'left_arm', 'left_forearm', (-6, 8.5, 0), LH, (-1, -.2, .8)); feet(M, 2.4, 2.25, lambda s: (3.5 * s, 2.25, .8 * s), 14)
# ---- 頭
C('head', 'skull', (-3, 20, -3), (3, 24, 3), le(LD, .2)); C('head', 'cap', (-3.5, 23.25, -3.5), (3.5, 27, 3.5), trim(le(LR, .5), LR, lift=-1.2, sides='b')); C('head', 'cap_band', (-1, 23.5, -3.8), (1, 27.35, 3.8), br)
def mask(q):
    if q.face not in ('north', 'south'): return ramp(PL, 1.2)
    return None if q.j >= q.h - 1 and (q.i > q.w - 3) or (q.j >= q.h - 2 and q.i < 1) else ramp(PL, 2.1 + (rnd(q.i // 2, q.j // 2, 4) - .5) * 1.5)
C('head', 'mask', (-2, 20, -3.6), (2, 22.5, -2.9), cut(mask))
def lens(q):
    m = min(edge(q))
    if q.face != 'north' or m < 1: return ramp(GD, 3.2 + (.6 if q.j == 0 or q.face == 'up' else -1 if q.j == q.h - 1 or q.face == 'down' else 0))
    return ramp(LV, .2) if q.j == 1 or q.j == q.h - 2 or edge(q)[0] == 1 else glowc(5 - .8 * (q.i + q.j - 4) / 2)
S('head', 'goggle', (.25, 22, -4.6), (3.75, 25.5, -3.2), lens); C('head', 'bridge', (-.5, 23.25, -4.3), (.5, 24.25, -3.25), met(LB)); C('head', 'strap', (-3.7, 23, -3.3), (3.7, 24.5, 3.7), le(LB)); S('head', 'strap_k', (3.4, 22.6, -1.25), (4.25, 25, 1), trim(cop(), GD))
# ---- 胴
C('chest', 'neck', (-2, 19.25, -2), (2, 20.5, 2), le(LD, -.6)); C('chest', 'torso', (-4, 13.25, -2.5), (4, 20, 2.5), le(LR)); C('chest', 'breast', (-3.25, 14.75, -3.1), (3.25, 19.6, -2.3), stamp(trim(cop(-.5), CO, lift=.4), SUN9, 0, 17.1, halo=False)); S('chest', 'strap', (2.9, 13.75, -3.3), (3.9, 20.25, 3.2), le(LB, -.3))
C('body', 'belt', (-4.3, 11.75, -2.9), (4.3, 13.75, 2.9), le(LB, .1)); C('body', 'buckle', (-1.25, 11.5, -3.4), (1.25, 14, -2.75), lambda q: ramp(LB, .3) if q.face == 'north' and min(edge(q)) >= 1 and not (q.j == q.h // 2 and q.i < 3) else br(q)); C('body', 'pelvis', (-3.75, 10.25, -2.3), (3.75, 12, 2.3), pants)
C('body', 'pouch', (-6, 9.5, -1.75), (-4.1, 13, 1.5), lambda q: ramp(GD, 3) if q.face == 'west' and q.j == 3 and q.i in (3,) else le(LB, .5 if q.j < 3 else 0)(q)); C('body', 'pouch_f', (-6.25, 11.75, -2), (-4, 13.25, 1.75), le(LB, .5))
S('cloth_front', 'skirt', (.9, 8.5, -3.1), (4.4, 12.4, -2.5), trim(cop(-.5, LR), CO), (0, 0, 8), (1.5, 12.25, -2.75)); S('body', 'skirt_s', (4, 8.75, -2.25), (4.6, 12.25, 2.25), trim(cop(-.5, LR), CO), (0, 0, 12), (4, 12.25, 0)); S('body', 'skirt_b', (.25, 8.5, 2.5), (4.2, 12.25, 3), trim(cop(-.5, LR), CO), (8, 0, 0), (2, 12.25, 2.5))
# ---- 籠と弾
def weave(q):
    if q.face == 'down': return ramp(WK_, .5)
    if q.face == 'up': return ramp(WK_, .2)
    r = q.j // 2; a = q.i + (2 if r % 2 else 0); return ramp(WK_, .7 if a % 4 == 0 or q.j % 2 == 1 and rnd(a // 4, r, q.n) > .75 else 2.1 + (rnd(a // 4, r, q.n) - .5) * 1.2 - .4 * (q.j % 2))
C('basket', 'bk', (-3.5, 9.75, 3.25), (3.5, 19, 9), weave); C('basket', 'bk_rim', (-3.9, 18.25, 2.9), (3.9, 19.75, 9.4), trim(tone(WK_, (2, 1), 2.), WK_, lift=.3)); seal(M, 'basket', 'bk_seal', (0, 14.4, 9.6), .8, face='south')
for k, (x, y, z) in enumerate([(-1.7, 20.5, 4.9), (1.75, 20.75, 5.4), (-.2, 20.4, 7.6)]):
    ball(M, 'basket', f'ball_{k + 1}', (x, y, z), 3.75, ballp(DS, (x, y, z), 3.75))
    if k < 2: C('basket', f'fuse_{k + 1}', (x - .25, y + 1.6, z - .25), (x + .25, y + 3.25, z + .25), tone(PL, (1, 1), 2), (0, 0, -14 + 26 * k), fl((x, y + 1.5, z))); C('basket', f'ember_{k + 1}', (x - .5, y + 3, z - .5), (x + .5, y + 4, z + .5), amber(5, 4), (0, 0, -14 + 26 * k), fl((x, y + 1.5, z)))
# ---- 腕
pad = trim(cop(-.45, LR), CO, lift=.1)
S('right_pauldron', 'pad', (4, 16.75, -2.75), (8, 20.5, 2.75), pad, (0, 0, -14), (4.75, 19, 0)); S('right_pauldron', 'pad_t', (4, 19.75, -2), (7, 21, 2), cop(.1), (0, 0, -14), (4.75, 19, 0)); S('right_arm', 'arm', (4.5, 13.25, -1.6), (7.5, 18.5, 1.6), le(LD, .2)); C('right_forearm', 'fore_r', (4.75, 9, -1.4), (7.25, 14.5, 1.4), le(LD, .2)); C('right_forearm', 'elbow_r', (4.4, 12.75, -1.9), (7.6, 14.75, 1.9), cop(0))
C('left_forearm', 'fore_l', (-7.5, 9.75, -1.7), (-4.5, 14.25, 1.7), le(LD, .2)); C('left_forearm', 'guard_l', (-7.8, 10, -2), (-4.2, 13.75, 2), pad); C('left_forearm', 'hand_l', (-7.25, 7, -1.5), (-4.75, 9.9, 1.5), le(LB))
# ---- 脚
S('right_leg', 'thigh', (.7, 6.25, -1.75), (4.2, 11.75, 1.75), pants); S('right_shin', 'boot', (.75, 2, -1.7), (4.1, 6.75, 1.7), le(LB)); S('right_shin', 'boot_c', (.45, 4.5, -2), (4.4, 6.25, 2), le(LB, .6)); S('right_shin', 'knee', (.75, 5.5, -3), (4.1, 8.75, -1.6), key(cop(.2), CO)); S('right_foot', 'foot', (.6, 0, -3.75), (4.3, 2.4, 2), le(LB, .3))
# ---- 右腕の小砲: +Y が砲口、+Z が上
H = hold(M, 'cannon', 'right_forearm', RH, (-.1, -.03, -1), (0, 1, 0)); A = lambda n, a, z, p, b='cannon', **k: C(b, n, H + a, H + z, p, **k); up = lambda y0, y1, w, nm, p, k=.24: drum(M, 'cannon', nm, H + [0, (y0 + y1) / 2, 0], w, y1 - y0, p, 'y', k)
bore = lambda p: (lambda q: ramp(DS, 0) if q.face == 'up' and min(edge(q)) >= 1 else p(q))
up(-3, 2.5, 5.5, 'breech', cop(-.3)); up(2.25, 10, 4.5, 'barrel', cop(-.1)); up(1.75, 3.25, 6, 'band_a', cop(.35)); up(9.25, 11.75, 6, 'muzzle', bore(cop(.3))); A('bore', (-1.75, 11.5, -1.75), (1.75, 11.9, 1.75), lambda q: ramp(DS, 0)); A('sight', (-.5, 9.75, 2.75), (.5, 10.75, 4), cop(.5))
A('pipe', (-.5, -1.25, 2.5), (.5, -.25, 4.5), met(ST)); A('pipe_t', (-.5, -1.25, 4), (.5, 1.5, 5), met(ST, .3)); bone('gear', 'cannon', H + [-3.1, .25, 0]); cog(M, 'gear', 'wind', H + [-3.1, .25, 0], 2.25, .8, GD, 'x', hub=.32); C('gear', 'crank', H + [-4, .9, -.4], H + [-3.3, 1.7, .4], met(ST))
import clock_small as Z; Z.gunner_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'gunner', None))
