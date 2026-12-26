#!/usr/bin/env python3
"""地下牢の獄吏 gaol_warder: 頭がまるごと大きな南京錠で、鍵穴の奥に魂の火が一つ目のように燃える。革の胴着、腰に大きな鍵束、右手に棘の棍棒、左手に開いた手枷。"""
from gaol import *
M = Model('gaol_warder', 128, 2, SH, uvh=64); C, S, bone = M.C, M.S, M.bone
base(M, (0, 8.5, 0), (0, 11, 0), (0, 17, -1), (4.75, 15.75, 0), (5.25, 12, 0), (2.4, 8.5, 0), (2.4, 5, -.2), (2.4, 1.75, 0), (5, 16.5, 0))
for n, z, r in (('front', -2.75, -3), ('back', 2.75, 5)): bone(f'cloth_{n}', 'body', (0, 9, z), (r, 0, 0))
for s, n in side2(): bone(f'cloth_{n}', 'body', (3.75 * s, 9, 0), (0, 0, 6 * s))
RH, LH = np.array([7.5, 9.5, -5]), np.array([-7, 8.5, -3.5]); limb(M, 'right_arm', 'right_forearm', (5.5, 7.5, 0), RH, (1, -.3, .7)); limb(M, 'left_arm', 'left_forearm', (-5.5, 7.5, 0), LH, (-1, -.3, .7)); feet(M, 2.4, 1.75, lambda s: (3 * s, 1.75, -.6 * s), 14)
# ---- 頭: 南京錠。胴の板は前後2枚を重ね、縁は割れた金。上にU字の掛け金
face = hole(gild(irn(.35, True), 1, gap=.2), 0, 20.4, 7, v=4.9)
C('head', 'lock', (-4.25, 17, -5.25), (4.25, 25, .75), face); C('head', 'lock_b', (-3.75, 16.5, .5), (3.75, 24.5, 1.75), plate(NV_, .2)); C('head', 'lock_low', (-3.5, 16.25, -4.75), (3.5, 17.25, .25), irn(-.6)); S('head', 'hinge', (4, 18.25, -3.75), (5, 22.75, -.75), au(.1)); C('head', 'eyelid', (-3.5, 23.4, -5.9), (3.5, 24.4, -5), irn(1.1))
S('head', 'shk', (2, 24.5, -3), (3.75, 27, -1.25), irn(.9)); C('head', 'shk_t', (-2.75, 26.75, -3), (2.75, 28.25, -1.25), irn(1.2)); S('head', 'shk_c', (2.2, 25.75, -2.9), (3.6, 27.9, -1.35), irn(1.), (0, 0, 40), (2.9, 26.75, -2))
C('head', 'collar', (-3.5, 15.25, -3.25), (3.5, 17, 3), fold(VT, -.4)); C('head', 'scarf', (-4, 14.5, -3.9), (4, 16.25, 3.4), fold(VT, -.9, 3.5))
# ---- 胴: 革の胴着。右肩から左の腰へ太い帯、背に折れた鎖
C('chest', 'torso', (-4.25, 10.5, -2.5), (4.25, 16.75, 2.5), lambda q: ramp(NV_, .6) if q.face == 'north' and abs(q.x) < .3 else strap(.2)(q) if q.face == 'north' and abs(q.x) < 1 and q.j % 5 == 2 else quilt(CO_, .3)(q)); C('chest', 'belly', (-3.5, 10.25, -3.4), (3.5, 13, -2.25), quilt(CO_, .5)); C('chest', 'hump', (-3.5, 12.5, 2.25), (3.5, 17.25, 3.75), quilt(CO_, .1))
C('chest', 'baldric', (-1, 9.5, -3.7), (1, 18, 3.9), strap(.3), (0, 0, 38), (0, 13.5, 0)); C('chest', 'bald_seal', (-1.5, 12.75, -4.4), (1.5, 15.75, -3.4), jewel_())
C('body', 'hips', (-3.75, 8, -2.4), (3.75, 11, 2.4), strap(-.8)); C('body', 'belt', (-4.4, 9.25, -3.1), (4.4, 10.75, 3.1), strap(.5)); C('body', 'buckle', (-1.5, 8.75, -3.7), (1.5, 11.25, -2.9), hole(au(.2, 0), 0, 10, 3, rim=AU))
C('cloth_front', 'flap_f', (-2.5, 3.5, -3), (2.5, 9, -2.5), rags(fold(VT, .2, 3.6), 3.5, 2, 3, .5, AU)); C('cloth_back', 'flap_b', (-3.75, 2.5, 2.5), (3.75, 9, 3), rags(fold(CO_, .3), 2.5, 2.5, 5, .5)); S('cloth_right', 'flap_s', (3.5, 3.5, -2.5), (4, 9, 2.5), rags(fold(CO_, .1), 3.5, 2, 7, .5))
# ---- 肩: 右は丸めた袖、左は半分に割れた枷の肩当て
S('right_arm', 'arm', (3.9, 11.25, -1.6), (6.9, 16.75, 1.6), fold(CO_, .5, 3)); C('right_pauldron', 'roll', (3.6, 14.5, -2), (7.4, 17, 2), fold(VT, 0, 3)); C('left_pauldron', 'cap', (-8.4, 14.25, -2.75), (-3.75, 17.75, 2.75), gild(irn(.3, True), 1, 'bs'), (0, 0, -10), (-5, 16.5, 0)); C('left_pauldron', 'cap_t', (-7.5, 17.25, -1.75), (-4.5, 18.5, 1.75), irn(.9), (0, 0, -10), (-5, 16.5, 0)); C('left_pauldron', 'cap_sp', (-8.9, 17, -.5), (-7.9, 19.5, .5), irn(1.6), (0, 0, 12), (-8.4, 17, 0))
S('right_forearm', 'fore', (4, 8.75, -1.6), (7, 12.75, 1.6), strap(.1, stud=4)); S('right_forearm', 'glove', (3.8, 6.25, -1.9), (7.2, 9.25, 1.9), strap(-.3)); cuff(M, 'right_forearm', 'cf', (5.5, 10.4, 0), 3.5, 2, 3.5, irn(.5), (1, 0, 0), True)
# ---- 脚: 膝当てと鋲の長靴
S('right_leg', 'thigh', (.75, 4.75, -1.75), (4.1, 9, 1.75), fold(CO_, -.3, 3)); S('right_shin', 'shin', (.9, 1.5, -1.75), (3.9, 5.5, 1.6), strap(-.1)); S('right_shin', 'knee', (1.1, 4, -2.5), (3.7, 6.25, -1.25), irn(.4)); S('right_foot', 'boot', (.7, 0, -2), (4.1, 2.25, 2), strap(-.4)); S('right_foot', 'toe', (.9, 0, -3.75), (3.9, 1.6, -1.75), irn(.2))
# ---- 棍棒: 短い柄、樽形の頭に棘
H = hold(M, 'club', 'right_forearm', RH, (.35, .75, -.55)); A = lambda n, a, z, p, *r: C('club', n, H + a, H + z, p, *r)
A('cl_grip', (-.6, -3, -.6), (.6, 3.25, .6), strap(.6, stud=9)); A('cl_pom', (-1, -4, -1), (1, -2.75, 1), au(0)); A('cl_neck', (-1.1, 2.75, -1.1), (1.1, 3.75, 1.1), au(.2)); A('cl_head', (-1.6, 3.5, -1.6), (1.6, 9.5, 1.6), irn(.2)); A('cl_bulge', (-2.1, 4.75, -2.1), (2.1, 8.5, 2.1), irn(.5, True)); A('cl_tip', (-.6, 9.25, -.6), (.6, 11.5, .6), irn(1.6))
for k, y in enumerate((5.25, 7.5)): A(f'cl_spk_{k * 2 + 1}', (-3.5, y - .4, -.4), (3.5, y + .4, .4), irn(1.8), (0, 45 * k + 20, 0), fl(H + [0, y, 0])); A(f'cl_spk_{k * 2 + 2}', (-.4, y - .4, -3.5), (.4, y + .4, 3.5), irn(1.8), (0, 45 * k + 20, 0), fl(H + [0, y, 0]))
# ---- 腰の鍵束と、左手から下がる開いた手枷
q = hang(M, 'keys', 'body', (4.6, 9.4, -2.2)); keyring(M, 'keys', 'key', q)
q = hang(M, 'manacle', 'left_forearm', LH - [0, .5, 0]); links(M, 'manacle', 'mn_c', [q, q - [0, 2.75, 0]], 1.5, 3); trinket(M, 'manacle', 'mn_o', q - [0, 2.1, 0], MAN, IRN, (0, 25, 0), 1.4, t=1)
import gaol_small as Z; Z.warder_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'warder', None))
