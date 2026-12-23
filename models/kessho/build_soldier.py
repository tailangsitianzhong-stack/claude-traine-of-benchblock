#!/usr/bin/env python3
"""前衛 kessho_soldier: 結晶に侵された鎧の骸骨兵。右腕そのものが結晶の大剣で、刃は3節に分かれて伸びる。"""
from kessho import *
M = Model('kessho_soldier', 128, 2, SHADE_, uvh=128); C, S, bone = M.C, M.S, M.bone; M.pad = 1
def X(b, n, p, d, w, L, tip=None, tw=20): rcr(M, b, n, p, d, w, L, tip, tw)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 9.5, 0)); bone('chest', 'body', (0, 12, 0)); bone('head', 'chest', (0, 17.5, -1.5)); bone('jaw', 'head', (0, 17.5, -2.5), (-4, 0, 0)); bone('core', 'chest', (-2.4, 15, -3))
for s, n, a, f in ((1, 'right', (6, 0, 27), (12, 0, 5)), (-1, 'left', (-4, 0, -15), (18, 0, 5))):
    bone(f'{n}_arm', 'chest', (6 * s, 17, 0), a); bone(f'{n}_pauldron', 'chest', (6 * s, 17, 0), a); bone(f'{n}_forearm', f'{n}_arm', (6.25 * s, 12, 0), f)
    bone(f'{n}_leg', 'root', (2.25 * s, 11.5, 0), (0, 0, 15 * s)); bone(f'{n}_shin', f'{n}_leg', (2.75 * s, 6.5, 0), (0, 0, -9 * s)); bone(f'{n}_foot', f'{n}_shin', (2.75 * s, 1.5, .25), (0, 0, -6 * s)); bone(f'cloth_{n}', 'body', (3.5 * s, 9.75, 0), (0, 0, 12 * s))
bone('cloth_front', 'body', (0, 9.5, -2.75), (4, 0, 0)); bone('cloth_back', 'body', (0, 9.5, 2.5), (-6, 0, 0))
bone('blade', 'right_forearm', (6.25, 7.75, 0)); bone('blade_2', 'blade', (6.25, 3.75, 0)); bone('blade_3', 'blade_2', (6.25, -.75, 0))
steel, hi, low = iron(.32, '', .1), iron(.1, '', .7), iron(.2, '', -.8); fr = framed(iron(.35, '', .15), IR); mail = lambda q: ramp(IR, .3 + 1.7 * ((q.i + q.j // 2) % 2) * (.6 + .4 * rnd(q.i, q.j)) if q.j % 2 else .4 + .8 * rnd(q.i, q.j, 2))
def ragmail(y0, amp): f = torn(mail, y0, amp, .5, 7); return f
# ---- 頭: 鋼の髑髏
def skull(q):
    if q.face == 'north':
        ax = abs(q.x)
        if .75 <= ax < 2.75 and 18.75 + (ax - .75) * .3 <= q.y < 20.5 + (ax - .75) * .25: return glowc(4.3) if 1.25 <= ax < 2.25 and 19 <= q.y < 20.25 else glowc(.8)
        if ax < .75 and 17.75 <= q.y < 18.75: return VOID
        if ax < .75 and q.y > 21: return glowc(2.6)
        if q.y < 17.5: return ramp(BN, 2.8) if q.i % 2 else ramp(BN, .6)
    return iron(.18, '', .35)(q)
C('head', 'skull', (-3.25, 17.25, -5.75), (3.25, 23, .75), skull); C('head', 'cranium', (-2.5, 23, -5), (2.5, 24, .25), iron(.2, '', .3)); C('head', 'crest', (-.75, 21, -6.25), (.75, 24.5, .25), hi); C('head', 'crest_gem', (-.5, 20.75, -6.6), (.5, 22.25, -6), lambda q: glowc(3.6))
S('head', 'brow', (.5, 20.5, -6.5), (3.25, 21.25, -5.5), hi, (0, 0, 14), (.75, 20.5, -6)); S('head', 'cheek', (2.5, 17, -6), (3.75, 19, -2), steel); S('head', 'temple', (3, 18.75, -4), (3.75, 22.25, 0), iron(.2, '', -.2))
for k, x in enumerate((-2.25, -1.25, .75, 1.75)): C('head', f'fang_{k + 1}', (x, 16.25 if k in (0, 3) else 16.75, -5.9), (x + .5, 17.5, -5.4), fang())
C('head', 'throat', (-2, 15.5, -4.5), (2, 17.5, -.5), lambda q: glowc(3.6 - .5 * abs(q.x)) if q.face == 'north' else ramp(FL, .5))
C('jaw', 'jaw', (-2.75, 14.25, -5.75), (2.75, 15.5, -1.25), iron(.15, '', .2)); S('jaw', 'jaw_side', (2, 15.25, -4), (3, 17.5, -1), steel)
for k, x in enumerate((-2.25, -.75, .25, 1.75)): C('jaw', f'fang_low_{k + 1}', (x, 15.25, -5.85), (x + .5, 16.75 if k in (0, 3) else 16.25, -5.35), fang())
path(M, 'head', 'horn', (2.5, 22, -2.5), [((1, .35, 0), 2.5, 2), ((.7, 1, 0), 2, 2.5), ((-.1, 1, -.05), 1.5, 2), ((-.4, 1, -.05), 1, 1.75), ((-.1, 1, 0), .5, 1.25)], horned(), mirror=True)
path(M, 'head', 'horn_b', (3, 20.5, 0), [((1, .5, .3), 1.5, 1.75), ((.5, 1, .2), 1, 1.75), ((-.1, 1, 0), .5, 1.25)], horned(), mirror=True)
# ---- 胴: 右胸だけ鋼の胸当て、左胸は裂けて結晶が出ている
C('chest', 'rib', (-4.25, 12.25, -2.5), (4.25, 18, 2.75), raw(.3)); C('body', 'waist', (-3.5, 9.5, -2.25), (3.5, 13, 2.25), raw(.15)); C('chest', 'neck', (-2, 17, -3.25), (2, 19, 1), raw(.2)); C('chest', 'back', (-3.5, 13, 2.5), (4.5, 18.5, 3.75), steel); C('chest', 'back_ridge', (-1, 13.5, 3.5), (1, 18, 4.5), hi)
C('chest', 'breast', (-.25, 13.25, -3.75), (4.75, 17.75, -2), iron(.3, '', .25)); C('chest', 'breast_top', (1, 17.25, -3.25), (4.75, 18.5, 2), hi); C('chest', 'breast_low', (0, 11.75, -3.25), (4.25, 13.5, -1.5), iron(.25, '', 0)); C('chest', 'breast_side', (4, 12.5, -2.25), (4.9, 17.5, 2.5), steel); X('chest', 'br_shard', (2.6, 16.6, -3.7), (.2, .5, -1), 1, 1, .5)
C('chest', 'wound', (-4.75, 12.75, -3.25), (-.25, 17, -2), lambda q: glowc(.6 + 1.4 * rnd(q.i, q.j, q.n)) if rnd(q.i, q.j, 7) > .5 else ramp(FL, 1.6 * rnd(q.i, q.j, 2)))
for k, (x, y, dx, dy) in enumerate([(-.6, 13.2, .7, -.6), (-2, 12.6, .1, -1), (-3.6, 12.8, -.4, -1), (-4.7, 14, -1, -.3), (-4.6, 16, -1, .4), (-1, 17, .5, 1), (-3, 17.2, -.1, 1)]): X('chest', f'w_sp{k + 1}', (x, y, -3), (dx, dy, -.7), 1, 1.25, .75)
def gem(q): e = min(edge(q)); return glowc(3 + (1.4 if e == 0 else 0) + (.9 if q.i + q.j < (q.w + q.h) * .32 else -.7 if q.i + q.j > (q.w + q.h) * .62 else 0) + (rnd(q.i, q.j) - .5) * .5)
C('core', 'gem', (-4, 13.5, -4.75), (-.75, 16.5, -2.75), gem, (0, 0, 20), (-2.4, 15, -3)); C('core', 'gem_b', (-3.25, 13, -5.25), (-1.5, 17, -3), gem, (0, 0, 20), (-2.4, 15, -3))
C('body', 'belt', (-4, 9.75, -2.9), (4, 11.25, 2.9), leather); C('body', 'buckle', (-1.5, 9.25, -3.4), (1.5, 11.75, -2.75), lambda q: ramp(LE, 1) if q.face == 'north' and 1 <= q.i < 5 and 1 <= q.j < 4 and not (q.j == 2 and q.i > 2) else iron(0, '', .8)(q))
C('cloth_front', 'mail_front', (-2, 3.5, -3.25), (2, 9.5, -2.75), ragmail(3.5, 2.5)); C('cloth_back', 'mail_back', (-3, 4, 2.5), (3, 9.5, 3), ragmail(4, 2.5))
S('cloth_right', 'tasset_a', (2.25, 7.25, -3.1), (5, 10, -2.1), fr); S('cloth_right', 'tasset_b', (2.75, 5.25, -2.9), (5.25, 7.75, -1.9), fr); S('cloth_right', 'tasset_side', (4.25, 5.5, -2.25), (5, 9.9, 2.25), fr)
# ---- 右肩と結晶の腕
C('right_pauldron', 'lump', (3.75, 14.75, -2.75), (8.25, 18.75, 2.75), facet(FL, 3, .3, .5)); C('right_pauldron', 'lump_flap', (3.75, 13.5, -3.25), (8.75, 16.5, 3.25), torn(tone(RK, (2, 2), 1.7), 13.5, 1.75, .5, 3)); X('right_pauldron', 'sh_a', (6, 18.5, -.5), (.35, 1, -.1), 2, 2.75, 1.75, 30); X('right_pauldron', 'sh_b', (8, 17, -1), (1, .55, -.2), 1.75, 2.25, 1.5, 10); X('right_pauldron', 'sh_c', (7.5, 16, -2.5), (.6, .2, -1), 1.25, 1.5, 1, 45); X('right_pauldron', 'sh_d', (8.2, 15, .8), (1, 0, .3), 1, 1.25, .75); X('right_pauldron', 'sh_e', (4.75, 18.5, 1.2), (-.05, 1, .3), 1.25, 1.75, 1)
C('right_arm', 'arm_up', (4.5, 11.25, -1.75), (8, 16, 1.75), raw(.45)); C('right_forearm', 'arm_low', (4.25, 7.25, -2.25), (8.25, 12.25, 2.25), raw(.6)); C('right_forearm', 'arm_edge', (3.75, 8, -1), (8.75, 11.5, 1), facet(CR, 2.6, .3, -.3))
for k, (x, y, z, dx, dy, dz, w, L) in enumerate([(8.4, 11.5, 0, .8, 1, .1, 1.5, 2.25), (8.5, 9.6, .2, 1, .7, 0, 1.25, 1.75), (8.4, 8, 0, 1, .3, .1, 1, 1.25), (4.2, 10.5, 0, -1, .55, 0, 1.25, 1.5), (4, 9, 0, -1, .3, .1, 1, 1.25), (4.2, 7.8, 0, -1, 0, 0, 1, 1), (6.4, 11, 2, .2, .8, 1, 1.25, 1.75), (6, 9, 2, -.1, .5, 1, 1, 1.25)]): X('right_forearm', f'barb_{k + 1}', (x, y, z), (dx, dy, dz), w, L)
def bl(q):
    e = edge(q)[0]; v = 1.5 + (1.9 if e == 0 else .7 if e == 1 else 0) + (.6 if q.x > 6.25 else -.2) + (rnd((q.i + q.j // 2) // 3, q.j // 4, q.n) - .5) * .8
    return glowc(4.4) if q.face in ('north', 'south') and near([(5.2, 9), (6.9, 6.5), (5.5, 4), (6.8, 1), (6.1, -1.5)], q.x, q.y) < .25 else lit(ramp(CR, v))
C('blade', 'blade_a', (3.75, 3.75, -1.25), (8.75, 8.5, 1.25), bl); C('blade', 'blade_a_in', (5.25, 2.25, -.5), (7.25, 4, .5), lambda q: glowc(4)); X('blade', 'bl_sp1', (8.5, 7, 0), (1, .6, 0), 1.25, 1.5); X('blade', 'bl_sp2', (4, 6, 0), (-1, .5, 0), 1.25, 1.25)
C('blade_2', 'blade_b', (4, -.75, -1), (8.5, 3.85, 1), bl); C('blade_2', 'blade_b_in', (5.5, -2, -.5), (7, -.5, .5), lambda q: glowc(4)); X('blade_2', 'bl_sp3', (8.3, 2, 0), (1, .6, 0), 1, 1.25)
for n, w, y0, y1, d in (('c', 2, -2.5, -.65, .9), ('d', 1.5, -3.75, -2.4, .8), ('e', 1, -5, -3.65, .7), ('f', .5, -6.25, -4.9, .5)): C('blade_3', 'blade_' + n, (6.25 - w, y0, -d), (6.25 + w, y1, d), bl if n != 'f' else lambda q: glowc(4))
for b, o in (('spark_a', 3.75), ('spark_b', -.75)): bone(b, 'blade' if b == 'spark_a' else 'blade_2', (6.25, o, 0)); [bolt(M, b, f'{b}_{k}', zig((6.25 + dx, o + .5, dz), (6.25 + dx, o - 3, dz), 4, .5, 3 * k), .5) for k, (dx, dz) in enumerate([(-1, 0), (1, .3), (0, -.6)])]
bone('spark_c', 'blade', (6.25, 7, 0)); bolt(M, 'spark_c', 'arc_a', [(8.2, 6.5, -.6), (9.5, 5.8, -.9), (9.1, 4.6, -1), (10.2, 3.6, -1.1)]); bolt(M, 'spark_c', 'arc_b', [(4.4, 5, -.6), (3.2, 4.2, -1), (3.6, 3, -1), (2.7, 1.8, -.8)])
# ---- 左肩と鋼の籠手
C('left_pauldron', 'pl', (-9, 14.75, -3), (-3.75, 18.75, 3), iron(.25, '', .3)); C('left_pauldron', 'pl_rim', (-4.75, 15.25, -3.5), (-3.5, 20, 3.5), hi); C('left_pauldron', 'pl_low', (-9.5, 13.25, -2.75), (-5.25, 15.25, 2.75), fr); C('left_pauldron', 'pl_low2', (-9.25, 11.75, -2.5), (-5.75, 13.5, 2.5), fr)
X('left_pauldron', 'pl_a', (-7.5, 18.5, 0), (-.35, 1, 0), 2.25, 2.75, 2, 30); X('left_pauldron', 'pl_b', (-8.9, 17, 1), (-1, .55, .1), 1.25, 1.75, 1); X('left_pauldron', 'pl_c', (-5.75, 18.5, 1.8), (.15, 1, .35), 1.25, 1.75, 1); X('left_pauldron', 'pl_d', (-7, 16.5, -3), (.1, .5, -1), 1, .75, .5)
C('left_arm', 'l_up', (-7.75, 11.25, -1.5), (-4.75, 15.5, 1.5), raw(.25)); C('left_forearm', 'l_low', (-7.5, 7, -1.5), (-4.75, 12, 1.5), raw(.2)); C('left_forearm', 'l_strap', (-7.75, 10, -1.75), (-4.5, 11, 1.75), leather); C('left_forearm', 'guard', (-9, 7.75, -2.25), (-6.5, 12.25, 2.25), fr); C('left_forearm', 'guard_low', (-9.25, 6.25, -2), (-6.75, 8.25, 2), fr); X('left_forearm', 'gd_a', (-8.8, 11, 0), (-1, .8, 0), 1.25, 2, 1.25); X('left_forearm', 'gd_b', (-9, 9.3, .6), (-1, .5, .1), 1, 1.25)
bone('left_hand', 'left_forearm', (-6.5, 6.75, 0)); C('left_hand', 'palm', (-8, 4.75, -1.5), (-5.25, 7, 1.5), iron(.05, '', -.1))
def claw(b, n, p, r, s=1): C(b, n + '_a', (p[0] - .5, p[1] - 1.75, p[2] - .5), (p[0] + .5, p[1] + .25, p[2] + .5), iron(0, '', .1), r, p); q = np.array(p) + rot(r) @ np.array([0, -1.6, 0]); r2 = (r[0] + 38, r[1], r[2]); C(b, n + '_b', (q[0] - .35, q[1] - 1.75, q[2] - .35), (q[0] + .4, q[1] + .25, q[2] + .4), iron(0, '', .7), r2, [float(v) for v in q])
for k, z in enumerate((-1, 0, 1)): claw('left_hand', f'finger_{k + 1}', (-7.3 + .1 * k, 5, z * 1.05), (4 - 4 * k, 0, -14))
claw('left_hand', 'thumb', (-5.4, 6, -1), (30, 0, 22))
# ---- 脚
S('right_leg', 'thigh', (1, 6, -1.75), (4.5, 11.75, 1.75), raw(.08)); S('right_shin', 'calf', (1.25, 1.25, -1.5), (4.25, 7, 1.75), tone(FL, (2, 2), 1.4)); S('right_shin', 'greave', (.75, 1.25, -2.5), (4.75, 5.75, -.5), iron(.3, '', .1)); S('right_shin', 'knee', (.5, 5, -3), (5, 8.75, -.75), fr); [S('right_shin', f'strap{k}', (1, y, -.75), (4.5, y + .75, 2), leather) for k, y in enumerate((2, 4.75))]; S('right_shin', 'greave_side', (4.25, 1.5, -1.25), (5, 8.25, 1.25), steel)
S('right_foot', 'boot', (.5, 0, -3), (5, 1.75, 2.25), iron(.35, '', .1)); S('right_foot', 'toe', (.75, 0, -4.25), (4.75, 1.25, -2.75), iron(.25, '', .4))
raise_(M, 2.25, [b for b in M.bones if b != 'root' and not b.endswith(('_leg', '_shin', '_foot'))]); raise_(M, 1, under(M, 'head')); M.bones['head']['origin'][2] = -1.5
if __name__ == '__main__':
    import kessho_small; finish(M, getattr(kessho_small, 'soldier', None))
