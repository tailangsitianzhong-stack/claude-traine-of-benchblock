#!/usr/bin/env python3
"""看守の巨王 gaoler_king: 黄金の王冠の下に表情のない鉄仮面、口は落とし格子。背に魂を閉じこめた鉄の檻を負い、檻と肩から枷の付いた鎖が垂れる。右手に大きな鍵の形の戦鎚。"""
from gaol import *
import king as KG
M = Model('gaoler_king', 512, 2, SH, uvh=160); C, S, bone = M.C, M.S, M.bone; pl = lambda l=0., **k: plate(NV_, l, **k); ct = lambda l=0., k=6.: fold(CO_, l, k)
base(M, (0, 27, 0), (0, 34, 0), (0, 52.5, -3), (14, 48.5, 0), (16, 37, 0), (6.5, 27, 0), (6.5, 15, -.5), (6.5, 4.5, 0), (13, 49.5, 0))
for n, z, r in (('front', -7.75, -3), ('back', 7.25, 4)): bone(f'cloth_{n}', 'body', (0, 28, z), (r, 0, 0))
for s, n in side2(): bone(f'cloth_{n}', 'body', (10.5 * s, 28, 0), (0, 0, 7 * s))
RH, LH = np.array([22.5, 31, -11]), np.array([-20.5, 26, -10]); limb(M, 'right_arm', 'right_forearm', (17, 23, 0), RH, (1, -.4, .7)); limb(M, 'left_arm', 'left_forearm', (-17, 23, 0), LH, (-1, -.35, .7)); feet(M, 6.5, 4.5, lambda s: (8.75 * s, 4.5, -1.5 * s), 16)
KG.face(M, 'head', np.array([0, 52.5, -3]), 1.)
# ---- 胴: 牢の壁のような胸甲。段になった板、中央に大錠、肩から胸へ鎖の首飾り
C('chest', 'trunk', (-12.5, 33, -7), (12.5, 50, 7), ct(-.2)); C('chest', 'breast', (-11.5, 39.5, -9.25), (11.5, 49, -6.5), gild(pl(.2), 2)); S('chest', 'pec', (1.25, 40.5, -10.5), (10.25, 47.75, -9), gild(pl(.45), 1)); C('chest', 'breast_t', (-9.5, 48.5, -8), (9.5, 51.25, 7), gild(pl(.3), 1, 'b')); C('chest', 'neck', (-5.5, 50.5, -5), (5.5, 53.5, 4.5), fold(VT, -.8))
for k in range(3): C('chest', f'ab_{k + 1}', (-9.25 + .6 * k, 36.75 - 2.75 * k, -8.9 + .15 * k), (9.25 - .6 * k, 39.75 - 2.75 * k, -6.25), gild(pl(.1 - .15 * k, rv=False), 1, 'b'))
C('chest', 'lock', (-4, 38.5, -13), (4, 46.5, -9.5), hole(gild(irn(.5, True), 1), 0, 42.6, 7, v=4.9)); S('chest', 'lock_s', (1.75, 46.25, -12), (3.25, 49.25, -10.75), irn(1.1)); C('chest', 'lock_t', (-3.25, 48.75, -12), (3.25, 50.25, -10.75), irn(1.3))
for s, n in side2(): links(M, 'chest', f'neckl{n[0]}_', [(10.5 * s, 50.5, -7.5), (8.5 * s, 46.75, -11.5), (4.25 * s, 43.5, -12)], 3, 5, .75); links(M, 'chest', f'neckm{n[0]}_', [(12.4 * s, 47.5, -7.4), (9.5 * s, 41.5, -10.5), (4.25 * s, 39.5, -11.75)], 3, 5, .75)
C('chest', 'back', (-11, 36, 6.5), (11, 49, 9.25), gild(pl(0), 2)); S('chest', 'flank', (12, 36, -5.5), (13.75, 46, 5.5), gild(pl(-.1), 1))
C('body', 'waist', (-10, 26, -6.25), (10, 34.5, 6.25), ct(-.3)); C('body', 'belt', (-11.5, 28.25, -7.9), (11.5, 31.75, 7.75), strap(.3, stud=6)); C('body', 'belt_t', (-11.75, 31.4, -8.1), (11.75, 32.6, 8), au(0)); C('body', 'buckle', (-4, 26.5, -9.75), (4, 33.75, -7.75), KG.sigil(29.9)); S('body', 'bk_s', (3.75, 27.75, -9.25), (6.25, 32.25, -7.75), jewel_())
q = hang(M, 'keys', 'body', (-10, 28.75, -7.5))
trinket(M, 'keys', 'key_ring', q, circ(13, 2.2), IRN, l=.8, t=.75); [trinket(M, 'keys', f'key_{k + 1}', q - [-(k - 1) * 1.6, 5.5, .8 * (k - 1)], KEYBIG if k == 1 else KEYA, (AU, IRN, AU)[k], (0, 12 * (k - 1), 20 * (k - 1)), .2, t=.75, s=1 if k == 1 else 1) for k in range(3)]
for n, y, w, l in (('a', 21, 0, .2), ('b', 16.5, .7, 0), ('c', 12.5, 1.2, -.2)): S('body', f'tasset_{n}', (4.75 + w * .3, y, -9.4 + w * .4), (12.4 + w, y + 7.25, -7.6 + w * .4), gild(pl(l), 1, 'bs'), (5, 0, 7), (8, 27.5, -8))
S('cloth_right', 'hip_a', (10.5, 17.5, -6), (12.25, 28.5, 6), gild(pl(.1), 1, 'bs')); S('cloth_right', 'side', (10.25, 6, -6.5), (10.75, 27, 7), rags(ct(.3), 6, 4, 7, .5, VT))
C('cloth_front', 'tab', (-4.5, 6, -8.25), (4.5, 28, -7.75), mark(rags(fold(VT, .3, 5), 6, 4, 3, .5, AU), [''.join(c * 2 for c in r) for r in KEYBIG for _ in (0, 1)], 0, 17.5, AU, 4.4)); M.cubes[-1]['paint'].cut = True; S('cloth_front', 'tab_s', (3.75, 9, -7.75), (8.75, 28, -7.25), rags(ct(.4), 9, 4, 5, .5, VT))
C('cloth_back', 'back_a', (-10.5, 5, 7.25), (10.5, 28, 7.75), rags(ct(.4), 5, 5, 9, .5, VT)); C('cloth_back', 'back_b', (-6.5, 3, 8), (6.5, 28, 8.5), rags(fold(VT, .2, 6), 3, 5, 12, .5, AU))
# ---- 肩: 半割りの大枷をかぶせた形
R_, O_ = (0, 0, -9), (13, 49.5, 0); P_ = lambda n, a, z, p, *r: S('right_pauldron', n, a, z, p, *(r or (R_, O_)))
P_('pd', (10.5, 43.5, -8), (23, 52.5, 8), gild(irn(.25, True), 2, gap=.1)); P_('pd_t', (11.5, 52.25, -6.5), (21.5, 55, 6.5), gild(pl(.4), 1)); P_('pd_low', (13.5, 39.75, -7), (24, 44, 7), gild(pl(0), 1, 'b')); P_('pd_rim', (10, 47.25, -8.75), (23.75, 49.5, 8.75), au(.1)); P_('pd_hinge', (22.75, 44.5, -2), (25.25, 51, 2), irn(1.1)); P_('pd_gem', (14.5, 45, -9.5), (19, 51.75, -8.4), jewel_())
for k, (x, z) in enumerate(((13.5, 0), (16.5, 0), (19.5, 0))): P_(f'pd_sp{k + 1}', (x - .9, 54.5, z - .9), (x + .9, 58.5 - .8 * abs(k - 1), z + .9), irn(1.4)); P_(f'pd_st{k + 1}', (x - .4, 58 - .8 * abs(k - 1), z - .4), (x + .4, 60 - .8 * abs(k - 1), z + .4), au(.5, 0))
# ---- 腕: 右は篭手、左は鎖を巻いた腕と千切れた枷
S('right_arm', 'arm', (11.5, 35.5, -4.25), (19.5, 48, 4.25), ct(.3, 5)); S('right_arm', 'elbow', (11.6, 34.25, -5.1), (20.4, 39.5, 4.75), gild(pl(.4), 1, 'tb')); S('right_arm', 'espk', (15, 35.75, 4.25), (17, 38, 7.5), irn(1.4)); S('right_forearm', 'fore', (12.4, 25.5, -4), (20.6, 37, 4), ct(-.1, 5)); S('right_forearm', 'vamb', (11.75, 26.5, -4.9), (21.25, 34.25, 4.9), gild(pl(.2), 1, 'tb')); S('right_forearm', 'cuff_', (11.25, 24.75, -5.5), (21.75, 27.5, 5.5), gild(irn(.8, True), 1, 'tb')); S('right_forearm', 'cuff_l', (14.75, 24.5, -6.75), (18.25, 27.75, -5.25), hole(irn(1.), 16.5, 26.1, 3)); S('right_forearm', 'hand', (12.75, 19.75, -3.6), (20.25, 25, 3.6), irn(-.1)); S('right_forearm', 'thumb', (11.75, 20.5, -4.75), (14.25, 24.25, -2), irn(.3)); [S('right_forearm', f'fing_{k + 1}', (19 + .02 * k, 19.25, -3.6 + 1.85 * k), (21.25 + .02 * k, 23.25, -2 + 1.85 * k), irn(.5 - .3 * (k % 2))) for k in range(4)]
for k in range(3): y = 28.25 + 2.5 * k; links(M, 'left_forearm', f'wrap{k + 1}_', [(-21.9, y, 0), (-21.4, y + .4, -5.4), (-11.6, y + 1., -5.4), (-11.2, y + 1.2, 0)], 2.5, 4.5, .5)
q = hang(M, 'hang_7', 'left_forearm', np.array([-20.5, 29, -8.5])); links(M, 'hang_7', 'h7_', [q, q - [0, 13, 0]], 3, 5, .75); trinket(M, 'hang_7', 'h7_o', q - [0, 12.25, 0], circ(13, 2.8, (100, 150)), IRN, (0, 30, 0), 1.2, t=1.25)
# ---- 脚
S('right_leg', 'thigh', (2, 14.5, -4.75), (11, 27.5, 4.75), ct(-.4, 5)); S('right_leg', 'cuisse', (2.75, 16.5, -6), (11.5, 24.5, -3), gild(pl(.1), 1)); S('right_shin', 'shin', (2.25, 4, -4.5), (10.75, 15.5, 4.25), strap(-.5)); S('right_shin', 'greave', (1.75, 4.5, -5.75), (11.25, 14.75, -2.5), gild(pl(.3), 1)); S('right_shin', 'calf', (1.9, 5, -2.75), (11.1, 13.5, 5), pl(-.1)); S('right_shin', 'knee', (2.75, 13, -7.25), (10.25, 18.75, -4), gild(irn(.6, True), 1)); S('right_shin', 'kgem', (5, 14.5, -8.1), (8, 17.25, -6.9), jewel_()); S('right_shin', 'ankle', (1.5, 3.75, -5.25), (11.5, 6.25, 5.25), irn(.9, True)); S('right_foot', 'boot', (1.75, 0, -5.5), (11.25, 5, 5.25), irn(-.2)); S('right_foot', 'sab_a', (2, 0, -8.5), (11, 4, -5), gild(pl(.3), 1, 'b')); S('right_foot', 'sab_b', (2.75, 0, -11), (10.25, 2.75, -8), gild(pl(.1), 1, 'b')); S('right_foot', 'claw', (5.25, 0, -12.75), (7.75, 1.75, -10.75), au(.1))
KG.cage(M); KG.hammer(M, RH)
import gaol_boss as Z; Z.king_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'king', None))
