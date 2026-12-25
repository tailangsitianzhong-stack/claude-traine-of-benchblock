#!/usr/bin/env python3
"""王墓の刃兵 tomb_blade: 隼の仮面と羽飾りの身軽な兵。くすんだ青銅の鎧に金の縁、両手に金の鎌形の曲刀。胸の首飾りに欠けた太陽。"""
from trial import *
M = Model('tomb_blade', 128, 2, SH, uvh=64); C, S, bone = M.C, M.S, M.bone; sk = skin(GS); bz, tb = bronze, lambda l=0., sides='tbs': trim(bronze(l), GD, 1, sides=sides, lift=-.2)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 11.5, 0)); bone('chest', 'body', (0, 13.25, 0)); bone('head', 'chest', (0, 20, 0)); bone('cloth_front', 'body', (0, 11.75, -2.4)); bone('cloth_back', 'body', (0, 11.75, 2.25), (6, 0, 0))
for s, n in side2():
    bone(f'{n}_arm', 'chest', (5 * s, 18.75, 0)); bone(f'{n}_pauldron', 'chest', (4 * s, 19.25, 0)); bone(f'{n}_forearm', f'{n}_arm', (5.1 * s, 14.5, 0)); bone(f'{n}_leg', 'root', (2.25 * s, 11.5, 0)); bone(f'{n}_shin', f'{n}_leg', (2.25 * s, 6.5, -.25)); bone(f'{n}_foot', f'{n}_shin', (2.25 * s, 2, 0)); bone(f'cloth_{n}', 'body', (3 * s, 11.75, 0), (0, 0, 9 * s))
RH, LH = np.array([9, 11.75, -4]), np.array([-8.5, 11, -5]); limb(M, 'right_arm', 'right_forearm', (5.1, 9.25, 0), RH, (1, -.4, .8)); limb(M, 'left_arm', 'left_forearm', (-5.1, 9.25, 0), LH, (-1, -.4, .8)); feet(M, 2.25, 2, lambda s: (3.6 * s, 2, -.8 * s), 16)
# ---- 隼の仮面
def face(q):
    if q.face == 'north' and q.y < 24.5:
        u = abs(q.x)
        if 1. <= u < 2.75 and 22.5 <= q.y < 23.5 + (u > 1.75) * .5: return glowc(4.1 - .7 * (u > 2.2) - .5 * (q.y < 23)) if u > 1.25 or q.y > 22.9 else VOID
        if .9 <= u and 22.25 <= q.y < 24.5: return VOID
        if u < .9 or q.y >= 22: return bz(.2)(q)
        return skin(GS, -.9)(q)
    return bz(0)(q)
C('head', 'helm', (-3.25, 20, -3.25), (3.25, 26, 3.25), face); C('head', 'crown', (-2, 25.75, -3), (2, 27, 2.5), bz(.4)); S('head', 'brow', (.4, 24.25, -4), (3.5, 25.25, -2.75), gold(.2), (0, 0, 14), (.4, 24.5, -3)); S('head', 'cheek', (2.9, 19.5, -3.6), (3.75, 24.5, -.75), tb(.1)); C('head', 'nape', (-3, 19.25, 2), (3, 23, 3.75), bz(-.4))
C('head', 'beak_a', (-1, 21.75, -4.5), (1, 23.75, -3), gold(.3)); C('head', 'beak_b', (-.75, 20.75, -5.75), (.75, 23, -4.25), met(OB, .8)); C('head', 'beak_c', (-.5, 19.5, -6), (.5, 21.25, -4.75), met(OB, .3)); C('head', 'jaw', (-1.5, 20.25, -4), (1.5, 21.5, -3), skin(GS, -.6))
def fea(q): return torn(lambda q: ramp(WR, (1. if q.w > 2 and q.i == q.w // 2 else 2.4) + (rnd(q.i, q.j // 2, q.n) - .5)), -99, 0)(q) if q.face != 'up' else ramp(WR, 2)
for k, (x, y, z, d, L, w) in enumerate([(2.5, 25.25, 0, (.35, 1, .55), 6, 2), (3, 24.25, 1.25, (.75, 1, .8), 5, 1.75), (3, 23, 2, (1, .5, .9), 3.75, 1.5)]):
    for m, (kw, a, b) in enumerate(((1, -.5, L * .7), (.5, L * .68, L))): v = max(.5, round(w * kw * 2) / 2); S('head', f'fea_{k + 1}{"ab"[m]}', (x - v / 2, round((y + a) * 2) / 2, z - .25 + .02 * m), (x + v / 2, round((y + b) * 2) / 2, z + .25 - .02 * m), fea, euler(basis(d, (.4, .2, -.9))), (x, y, z))
# ---- 胴
C('chest', 'chest_box', (-3.75, 15.5, -2.25), (3.75, 20, 2.25), bz(.1)); C('chest', 'ribs', (-3, 13, -1.9), (3, 15.75, 1.9), lambda q: ramp(BZ, .5 if q.j % 3 == 2 and q.face not in ('up', 'down') else 1.4)); C('chest', 'neck', (-1.75, 19.5, -1.75), (1.75, 21, 1.75), skin(GS, -.8))
def neckl(q):
    if q.face != 'north': return gold()(q)
    e = 4 - max(0, math.floor((16.25 - q.y) / .5) + 1) * .75
    return None if abs(q.x) > e else ramp(GD, 2.8 + (rnd(q.i, q.j) - .5) * .5) if abs(q.x) > e - .5 or q.j in (0, q.h - 1) else ramp(BZ, .1 + .4 * rnd(q.i // 2, q.j // 2))
C('chest', 'collar', (-4, 14.75, -2.9), (4, 20.25, -2.4), cut(sun(neckl, 0, 17.5, v=3.9))); C('chest', 'back', (-3, 15.5, 2), (3, 19.75, 3), tb(.1)); C('chest', 'gorget', (-3.25, 19.5, -2.75), (3.25, 20.25, 2.5), gold(0))
C('body', 'sash', (-3.5, 10.75, -2.25), (3.5, 13, 2.25), wrapp(l=.2, h=3, sl=.35)); C('cloth_front', 'loin', (-1.75, 4.5, -2.9), (1.75, 12, -2.4), torn(clothp(WR, .7), 4.5, 2, .5, 3)); C('cloth_back', 'loin_b', (-2.75, 5.5, 2.25), (2.75, 12, 2.75), torn(clothp(WR, .4), 5.5, 2, .5, 5)); S('cloth_right', 'skirt', (1.5, 7, -2.6), (4, 12, -2.1), torn(clothp(WR, .3), 7, 1.5, .5, 6)); S('cloth_right', 'skirt_s', (3.5, 7, -2.1), (4, 12, 2.4), torn(clothp(WR, .2), 7, 1.5, .5, 7))
# ---- 腕
S('right_pauldron', 'pad', (3.5, 17.5, -2.4), (7, 20.25, 2.4), tb(.2, 'tb'), (0, 0, -14), (4, 19.25, 0)); S('right_pauldron', 'pad_l', (4.5, 16, -2.1), (7.4, 17.75, 2.1), tb(0, 'bs'), (0, 0, -14), (4, 19.25, 0)); S('right_arm', 'arm', (3.85, 14, -1.4), (6.35, 18.5, 1.4), sk); S('right_forearm', 'fore', (3.75, 10.25, -1.5), (6.45, 14.75, 1.5), skin(GS, .1)); S('right_forearm', 'brace', (5.9, 10.5, -1.75), (7, 15, 1.75), tb(.1)); S('right_forearm', 'strap', (3.5, 11.5, -1.75), (6.1, 13.75, 1.75), bz(-.7)); S('right_forearm', 'hand', (3.95, 8, -1.3), (6.35, 10.5, 1.3), skin(GS, .3))
# ---- 脚
S('right_leg', 'thigh', (.75, 6, -1.6), (3.75, 11.25, 1.6), sk); S('right_shin', 'shin', (.9, 1.75, -1.6), (3.6, 6.75, 1.5), skin(GS, -.1)); S('right_shin', 'knee', (.9, 5, -2.6), (3.6, 7.75, -1.4), tb(.2)); S('right_shin', 'greave', (1, 2, -2.3), (3.5, 5.25, -1.4), tb(0)); S('right_shin', 'gstrap', (.7, 3.25, -1.8), (3.8, 4.25, 1.75), tone(LB, (2, 2), 1.4)); S('right_foot', 'foot', (.65, 0, -3.5), (3.85, 2.25, 1.75), skin(GS, .1))
# ---- 曲刀
H = hold(M, 'sword_right', 'right_forearm', RH, (.5, .75, -.45), (-.3, .35, .9)); khopesh(M, 'sword_right', 'r', H); G = hold(M, 'sword_left', 'left_forearm', LH, (.75, -.2, -.6), (.5, .2, .8)); khopesh(M, 'sword_left', 'l', G); twin(M, 'r_', 'l_')
import trial_small as Z; Z.blade_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'blade', None))
