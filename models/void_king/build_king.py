#!/usr/bin/env python3
"""千眼の虚王 (凝縮体) void_king: 巨体の殻が全部剥がれた中身。細く引き締まった虚ろの体に、外殻が鎧のように貼り付いた剣士。顔は縦に裂けた1つの目。
右手に自分の骨から削り出した細く長い黒い剣、左の手のひらに目。背の後ろに小さくなった欠けた輪の冠、左の肩口に封印の杭が1本だけ残る。"""
import void as _v; VOIDP = _v.void
from void import *
_v.TALL = 0.
M = VModel('void_king', 512, 2, uvh=64); M.gap = .04; C, S2, bn, seg, spike = M.C, M.S2, M.bone, M.seg, M.spike; vo = flesh
SIDE = ((1, 'right'), (-1, 'left'))
def deep(p, D):
    """下と後ろほど沈む色、板の下端の濃い影、上端の明るい筋"""
    y = (p.y - p.y.min()) / max(.5, float(np.ptp(p.y))) if p.face not in ('up', 'down') else np.full((p.h, p.w), .7); return -1.1 * np.clip((21 - p.W[..., 1]) / 21, 0, 1) - .9 * np.clip((p.W[..., 2] - 1) / 5, 0, 1) - 1.7 * np.clip(.45 - y, 0, 1) + 1.1 * np.clip(y - .72, 0, 1) - .8 * (p.face in ('east', 'west'))
def bo(l=.5, crack=.55, *m, cell=6., chip=.42, glow=0., seed=0, **k): return bone(l - .55, crack, cell, .34, chip, .95, glow, seed, mods=(*m, deep), **k)
# ================ 骨組み (腕と脚はまっすぐ下げて作る)
bn('root', None, (0, 0, 0)); bn('body', 'root', (0, 23, 0)); bn('chest', 'body', (0, 28, .25), (4, 0, 0)); bn('head', 'chest', (0, 37.25, -.25), (3, 0, 0)); bn('crown', 'chest', (0, 41.5, 6.75), (-6, 0, 0))
AX, SY, EY_, WY = 6.5, 35.25, 27., 18.75; LX, HY, KY, AY = 2.9, 22.25, 12.5, 2.75
for s, n in SIDE:
    bn(f'{n}_arm', 'chest', (AX * s, SY, 0)); bn(f'{n}_pauldron', f'{n}_arm', (AX * s, SY, 0)); bn(f'{n}_forearm', f'{n}_arm', (AX * s, EY_, 0)); bn(f'{n}_leg', 'body', (LX * s, HY, 0)); bn(f'{n}_shin', f'{n}_leg', (LX * s, KY, 0))
M.limb('right_arm', 'right_forearm', (AX, WY, 0), (9.75, 20.75, -4.5), (.9, -.2, 1)); M.limb('left_arm', 'left_forearm', (-AX, WY, 0), (-9.5, 20.25, -2.), (-.9, 0, 1))
M.limb('right_leg', 'right_shin', (LX, AY, 0), (4.6, 2.75, -2.5), (.35, 0, -1)); M.limb('left_leg', 'left_shin', (-LX, AY, 0), (-4.4, 2.75, 2.75), (-.45, 0, -1))
BD, BE = unit((-.16, -.4, -.9)), np.array([.25, -1, .4])                                              # 静止時の剣の向きと刃の向き
R, _ = M.world('right_forearm'); bn('right_hand', 'right_forearm', (AX, WY, 0), euler(R.T @ (lambda z, y: np.stack([np.cross(y, z), y, z], 1))(-BD, unit(-BE + BD * (BE @ BD)))))
R, _ = M.world('left_forearm'); bn('left_hand', 'left_forearm', (-AX, WY, 0), euler(R.T @ rot((-10, -12, -6))))
for s, n in SIDE: R, _ = M.world(f'{n}_shin'); bn(f'{n}_foot', f'{n}_shin', (LX * s, AY, 0), euler(R.T @ rot((0, (-14 if s > 0 else 26), 0))))
def mini(*E, faces=('north',), axis='x'):
    """小さな閉じた目: 1ドットのとじ目と、上のまぶたの弧、下の影。E: (x, y, 横の半径, 縦の半径, 傾き)"""
    def f(p, D):
        if p.face not in faces: return 0.
        v = np.zeros((p.h, p.w)); a = p.x if axis == 'x' else p.z
        for x, y, w, h, t in E:
            t = math.radians(t); dx, dy = a - x, p.y - y; u, q = (dx * math.cos(t) + dy * math.sin(t)) / w, -dx * math.sin(t) + dy * math.cos(t); r = h * np.clip(1 - u * u, 0, None); on = np.abs(u) < 1.05; sl = -.22 * r; k = on & (np.abs(q - sl) < .27); v -= 3.6 * k; v += 1.3 * (on & (q > sl) & (q < r) & ~k); v -= 1.5 * (on & (np.abs(q - r - .15) < .27)); v -= .7 * (on & (q < sl) & (q > -r - .3) & ~k); p.quiet |= on & (np.abs(q) < h + .6)
        return v
    return f
def miniv(*E, faces=('north',)): return mini(*[(x, y, h, w, 90 + t) for x, y, w, h, t in E], faces=faces)
def shell(n, parent, o=None): bn('shell_' + n, parent, M.bones[parent]['origin'] if o is None else o)
# ================ 腰
C('body', 'pv_core', (-3.75, 20.5, -2.25), (3.75, 25, 2.5), vo(.1, 1.2)); C('body', 'pv_low', (-1.75, 18.5, -1.75), (1.75, 21, 2), vo(-.1, 1.2)); C('body', 'wa', (-2.75, 24, -1.75), (2.75, 29.5, 2), vo(.3, 1.4))
shell('hip', 'body')
C('shell_hip', 'bk_a', (-1.5, 20.75, -3.5), (1.5, 25, -2), bo(1.1, .3, miniv((0, 22.9, .75, 1.5, 0)))); C('shell_hip', 'bk_b', (-1, 18.25, -3.25), (1, 21.25, -2), bo(.5, .3), (-5, 0, 0), (0, 21, -2.5)); S2('shell_hip', 'il_a', (1.25, 22.25, -3.25), (4.75, 25.5, -1.5), bo(.7, .5, mini((2.9, 24, 1.15, .65, 12)), seed=3), (0, -20, 14), (2.5, 24, -2.5)); S2('shell_hip', 'il_b', (3.5, 21.5, -2.25), (5, 25.25, 2.25), bo(.4, .5, seed=5), (0, 0, 9), (4, 24, 0)); S2('shell_hip', 'il_c', (.5, 21.75, 2), (4.25, 25, 3.25), bo(.2, .5, seed=7), (0, 14, 8), (2, 24, 2.5))
for k, (x, z, w, L, a, b) in enumerate(((3.1, -2.9, 2.5, 6, -9, 9), (4.9, -.2, 3.25, 7.5, -2, 15))):   # 腰から垂れる、欠片のような草摺
    yw = (-28, -82, -140)[k]; o = (x, 23.25, z); bn(f'right_tasset_{k + 1}', 'body', o, euler(rot((a, 0, b)) @ rot((0, yw, 0)))); bn(f'left_tasset_{k + 1}', 'body', (-x, 23.25, z), euler(rot((a, 0, -b)) @ rot((0, -yw, 0)))); T = f'right_tasset_{k + 1}'
    S2(T, f'ta{k + 1}a', (x - w / 2, 23.5 - L * .55, z - .5), (x + w / 2, 24, z + .25), bo(.6 - .2 * k, .5, grooves((22.6,), .5), seed=11 + k)); S2(T, f'ta{k + 1}b', (x - w / 2 + .5, 23.5 - L * .85, z - .3), (x + w / 2 - .25, 24 - L * .5, z + .2), bo(.9 - .2 * k, .3, seed=14 + k)); S2(T, f'ta{k + 1}c', (x - .5, 23.5 - L * 1.1, z - .2), (x + .25, 24 - L * .82, z + .3), bo(1.4 - .2 * k, 0))
# ================ 胴
C('chest', 'ch_core', (-4, 29.5, -2.5), (4, 36.5, 3), vo(.0, 1.2, vein=.15)); C('chest', 'ch_gap', (-.5, 29.5, -3.2), (.5, 35, -2.25), glowp(2.6, 1.2)); C('chest', 'ch_up', (-5.25, 33.5, -1.75), (5.25, 36.75, 2.5), vo(.2, 1.2)); C('chest', 'nk', (-1.5, 35.5, -1.75), (1.5, 39, 1.5), vo(.4, 1.6), (6, 0, 0), (0, 36, 0)); S2('chest', 'nk_t', (1, 35.75, -2.25), (2.25, 38.75, -.75), vo(.8, 1.6), (0, 0, 16), (1.6, 36, -1.5))
for s, n in SIDE: shell(f'pec_{n}', 'chest', (2.5 * s, 34, -2.5)); shell(f'back_{n}', 'chest', (2.5 * s, 33, 2.5))
P = 'shell_pec_right'
S2(P, 'pc_a', (.55, 32.25, -4), (4.9, 36.25, -2.25), bo(.9, .5, mini((2.9, 34.3, 1.5, .85, 10)), glow=.2, seed=21), (0, -14, 6), (2, 34, -3)); S2(P, 'pc_b', (3.75, 32.5, -3.1), (5.25, 36, .25), bo(.5, .5, seed=23), (0, 0, -8), (4.5, 34, -1)); S2(P, 'pc_c', (.45, 35.5, -3.4), (4.75, 37.25, -1.25), bo(1.3, .3, seed=25), (10, -8, -8), (2, 36, -2)); S2(P, 'pc_l', (.5, 31, -3.9), (2, 33, -2.4), bo(1.2, .2), (0, -8, 22), (1, 32, -3))
for k, (y, x, d) in enumerate(((31.25, 4.1, 0), (29.75, 3.75, .25), (28.35, 3.3, .6))):                    # あばら: 前で尖り、中央の割れ目に光が見える
    seg('chest', f'rb{k + 1}a', (.75 + .15 * k, y - .6, -3.4 + d), (x - .4, y + .35, -2.9 + d), 1.25, 1, bo(1. - .2 * k, .2), (.2, 0, -1), .3, both=True); seg('chest', f'rb{k + 1}b', (x - .3, y + .3, -2.9 + d), (x + .3, y + .9, 1.75), 1.25, 1, bo(.5 - .2 * k, .2), (1, 0, 0), .3, both=True)
B_ = 'shell_back_right'
S2(B_, 'bk_s', (.9, 31, 2.75), (4.75, 36.5, 4), bo(.6, .5, mini((2.8, 34.2, 1.4, .8, -10), faces=('south',)), seed=31), (-4, 14, -4), (2.5, 34, 3)); S2(B_, 'bk_l', (1.1, 28, 2.4), (3.9, 31.75, 3.4), bo(.3, .5, seed=33), (6, 14, 8), (2.5, 30, 3))
for k, (y, a) in enumerate(((36, 26), (33.25, 10), (30.25, -8))): C('chest', f'vt{k + 1}', (-.9, y - 1, 2.6), (.9, y + 1, 4.25), bo(.9, 0), (-a, 0, 0), (0, y, 3)); spike('chest', f'vs{k + 1}', (0, y, 4), (0, math.sin(math.radians(a + 12)), 1), 1, (2.75, 2.5, 2.25, 1.75)[k], bo(1.5, 0), 1, (0, 1, 0), tipw=.5, sink=.4)
C('chest', 'st_t', (-1.5, 34.5, -4.4), (1.5, 37, -3.1), bo(1.6, 0, lines([[(0, 37), (.2, 35.6), (-.1, 34.4)]], .35)), (8, 0, 0), (0, 36, -3.5)); C('chest', 'st_b', (-.75, 28.25, -3.6), (.75, 30, -2.5), bo(1.3, 0), (-10, 0, 0), (0, 29, -3))
# ================ 頭: 縦に裂けた目だけの面
GE = np.array([0, 41.75, -2.5]); shell('head', 'head')
for b in ('great_eye', 'great_lid_right', 'great_lid_left'): bn(b, 'head', fl(GE))
C('head', 'sk_core', (-3, 38, -3), (3, 45, 3.5), vo(-.3)); C('head', 'sk_in', (-3.25, 38.75, -3.75), (3.25, 45, -2.75), VOIDP)
G_ = iris(GE, 2.5, slit=.75, ry=1.5, big=True, pupil=.24)
for k, (x, y, z) in enumerate(((1.75, 2.75, -2.25), (2.25, 1.75, -2), (1.25, 3.5, -1.9), (1., 2, -2.55))): C('great_eye', f'ge{k + 1}', GE + [-x, -y, z], GE + [x, y, .5], G_, noao=True)
for s, n in SIDE:
    for k, (az, y, h, w, rz, l) in enumerate(((31, 0, 3, 2.25, 0, 1.3), (26, 2.6, 3.25, 2.25, 13, 1.1), (26, -2.6, 3.25, 2.25, -13, .8), (68, 0, 7.5, 2.25, 0, .4))): Rl = rot((0, -az * s, 0)); c = GE + Rl @ np.array([0, y, -3.1]); C(f'great_lid_{n}', f'gl{k + 1}_{n[0]}', c - [w / 2, h / 2, .25], c + [w / 2, h / 2, .25], bo(l, 0), euler(Rl @ rot((0, 0, rz * s))), fl(c), sd=s, noao=True)
H_ = 'shell_head'
S2(H_, 'br_a', (.1, 44.75, -5.9), (3.1, 46.25, -2.25), bo(1.2, .3, seed=41), (0, -10, -20), (0, 45.9, -4)); S2(H_, 'br_b', (2.35, 42.75, -5.3), (4.1, 45.25, -2), bo(.8, .3, seed=42), (0, -18, -24), (3.25, 44, -4)); S2(H_, 'ck_a', (2.9, 38.75, -5.4), (4.1, 43.75, -2.25), bo(.7, .4, miniv((3.5, 41.4, .5, 1.35, 0)), seed=43), (0, -10, -4), (3.5, 41, -4)); S2(H_, 'ck_b', (3.1, 37.75, -4.6), (4.2, 41.5, .5), bo(.3, .4, seed=44), (0, 0, -12), (3.5, 40, -2)); S2(H_, 'jw', (.6, 36.75, -5.6), (3.3, 38.75, -2.25), bo(.6, .3, seed=45), (0, -16, 27), (1.6, 38, -4)); C(H_, 'chn', (-1.1, 36, -5.9), (1.1, 38.5, -3), bo(1.2, 0), (-8, 0, 0), (0, 37.5, -4.5)); C(H_, 'cr_a', (-.6, 44.5, -6.1), (.6, 46.25, -2.5), bo(1.8, 0), (-10, 0, 0), (0, 45.5, -4)); C(H_, 'cr_b', (-.75, 45.4, -3.25), (.75, 46.6, 4), bo(1.3, 0, grooves((-1.5, .5, 2.5), .5, 'z')), (7, 0, 0), (0, 46, -3))
S2(H_, 'tm', (3, 40.5, -2.5), (4, 45.25, 3.5), bo(.4, .5, mini((.6, 43.2, 1.6, .9, 8), faces=('east', 'west'), axis='z'), seed=46), (0, 3, 9), (3.4, 42, 0)); S2(H_, 'tp', (.6, 45, -2.75), (3.3, 46, 3.5), bo(.9, .4, seed=47), (5, 0, -14), (1, 45.6, 0)); C(H_, 'bk', (-2.75, 38.5, 3), (2.75, 45.5, 4.25), bo(.3, .5, mini((0, 42.6, 1.9, 1., 0), faces=('south',)), seed=48))
spike(H_, 'h1', (3.4, 44.6, 1), (.42, .3, 1), 1.75, 5.5, bo(1.2, 0), 3, (0, 1, 0), True, curve=(-.3, .35, .1), tipw=.5, sink=.5); spike(H_, 'h2', (3.6, 41.75, 1.75), (.5, .05, 1), 1.5, 4, bo(.9, 0), 3, (0, 1, 0), True, curve=(-.3, .3, .1), tipw=.5, sink=.5)
# ================ 冠: 小さくなった欠けた輪
RC, CC, ST = 9.4, np.array([0, 41.5, 6.75]), 22.; at = lambda a, r, dz=0.: CC + [r * math.sin(math.radians(a)), r * math.cos(math.radians(a)), dz]
def cr(b, n, a, r=RC, l=.7, w=3.75, h=2.25, dz=0., ro=0., eye=True): c = at(a, r, dz); C(b, n, c - [w / 2, h / 2, .5], c + [w / 2, h / 2, .5], bo(l, 0, *((mini((c[0], c[1] - .05, 1.35, .75, 0), faces=('north', 'south')),) if eye else ()), seed=int(a) % 40), (0, 0, -a + ro), fl(c))
i = 0
for q in range(-7, 9):
    a = ST * q + 4
    if q in (-3, -2) or a > 180 or a < -176: continue
    i += 1; cr('crown', f'cr{i}', a, dz=.06 * (i % 2))
for k, (a, L, w) in enumerate(((15, 5, 1.5), (37, 3, 1.25), (59, 5, 1.5), (81, 3, 1.25), (103, 4.25, 1.5), (-7, 3.5, 1.25), (-84, 4.5, 1.5), (-106, 3, 1.25))): spike('crown', f'cs{k + 1}', at(a, RC + .8), at(a, 1) - CC, w, L, bo(1.4, 0), 2 if k % 2 == 0 else 1, (0, 0, 1), t=.6, tipw=.5, sink=.5)
for k, (a, r, ro, w, h, dz) in enumerate(((-26, 10.2, 18, 2.75, 2, -.6), (-43, 11, -26, 2, 1.75, .6), (-60, 10, 12, 2, 2, -.2))): b = f'crown_{k + 1}'; bn(b, 'crown', fl(at(a, r, dz))); cr(b, f'cf{k + 1}', a, r, .8, w, h, dz, ro, k == 0); spike(b, f'cx{k + 1}', at(a + ro * .3, r + .6, dz), at(a - ro, 1) - CC, 1, 1.75, bo(1.5, 0), 1, (0, 0, 1), tipw=.5, sink=.4)
# ================ 腕
for s, n in SIDE: shell(f'sho_{n}', f'{n}_pauldron'); shell(f'arm_{n}', f'{n}_arm'); shell(f'fore_{n}', f'{n}_forearm')
U, F = 'right_arm', 'right_forearm'; X = AX
S2(U, 'ua', (X - 1.5, 26.75, -1.5), (X + 1.25, 36, 1.5), vo(.2, 1.4)); S2(U, 'ua_m', (X - 1, 29.5, -2), (X + 1.5, 33.5, 2), vo(.5, 1.4)); Z = 'shell_arm_right'; S2(Z, 'ua_p', (X + .9, 28.25, -1.4), (X + 2, 32.5, 1.6), bo(.7, .3, seed=51), (0, 0, 4), (X + 1.4, 30, 0)); S2(Z, 'ua_f', (X - 1.1, 28.5, -2.5), (X + 1.4, 32, -1.4), bo(.9, .3, mini((X + .15, 30.4, .9, .55, -8)), seed=52), (3, 0, 3), (X, 30, -2))
Z = 'shell_sho_right'                                                                                 # 肩当て: 3枚重ねの、刃のような殻
S2(Z, 'sh_a', (X - 1.75, 35.25, -2.75), (X + 2.5, 37, 2.75), bo(1., .5, seed=53), (0, 0, -20), (X, 36, 0)); S2(Z, 'sh_b', (X + .25, 33.5, -2.5), (X + 2.75, 36, 2.5), bo(.7, .5, mini((0, 34.8, 1.5, .8, 0), faces=('east', 'west'), axis='z'), seed=54), (0, 0, -8), (X + 1, 35, 0)); S2(Z, 'sh_c', (X + 1.1, 31.75, -2), (X + 2.6, 34.25, 2), bo(.4, .4, seed=55), (0, 0, 6), (X + 1.6, 33, 0)); S2(Z, 'sh_f', (X - 1.5, 33, -3.1), (X + 1.75, 36.25, -1.75), bo(.8, .4, mini((X + .1, 34.7, 1.1, .65, -10)), seed=56), (0, -8, -10), (X, 34.5, -2.5)); spike(Z, 'sh_s', (X + 2, 36.4, 0), (.75, .8, .25), 1.5, 4, bo(1.5, 0), 3, (0, 0, 1), True, curve=(-.4, .4, 0), tipw=.5, sink=.6)
S2(F, 'fa', (X - 1.35, 18.75, -1.35), (X + 1.35, 27.75, 1.4), vo(.2, 1.4)); S2(F, 'fa_m', (X - 1.6, 22.75, -1.65), (X + 1.6, 26.5, 1.65), vo(.5, 1.4)); S2(F, 'el', (X - 1.25, 25.75, .9), (X + 1.25, 28.5, 2.5), bo(1.1, 0), (-10, 0, 0), (X, 27, 1.5)); spike(F, 'el_s', (X, 27, 2.2), (0, .5, 1), 1.25, 3.5, bo(1.5, 0), 3, (0, 1, 0), True, curve=(0, .4, 0), tipw=.5, sink=.4)
Z = 'shell_fore_right'; S2(Z, 'fa_a', (X + .9, 20.25, -1.25), (X + 2, 26.25, 1.35), bo(.8, .4, seed=57), (0, 0, -4), (X + 1.5, 23, 0)); S2(Z, 'fa_b', (X - 1.1, 20.25, -2.3), (X + 1.15, 25.75, -1.2), bo(1., .4, mini((X, 23.6, 1.05, .6, 6)), glow=.25, seed=58), (-3, 0, -3), (X, 23, -2)); S2(Z, 'fa_w', (X - 1.6, 18.9, -1.75), (X + 1.7, 20.1, 1.75), bo(1.3, 0))
for k, y in enumerate((24.6,)): spike(Z, f'fa_s{k + 1}', (X + 2, y, .2), (1, .9, .2), 1, 2.25 - .5 * k, bo(1.5, 0), 2, (0, 0, 1), True, tipw=.5, sink=.4)
# ================ 右手: 剣を握る
R_ = 'right_hand'; C(R_, 'rp', (X - 1.1, 15.75, -1.5), (X + 1.1, 19, 1.5), vo(.3, 1.2)); C(R_, 'rb', (X + .5, 15.9, -1.75), (X + 1.6, 18.75, 1.75), bo(1., .2, grooves((-.6, .6), .5, 'z')))
bn('right_fingers', R_, (X + .9, 15.75, 0)); bn('right_thumb', R_, (X - .6, 17.5, -1.4))
for k in range(4): z = -1.65 + .87 * k; C('right_fingers', f'rf{k + 1}a', (X - .1, 14.35, z), (X + 1.5, 16.1, z + .8), bo(1.3 + .1 * (k % 2), 0)); C('right_fingers', f'rf{k + 1}b', (X - 1.6, 14.2, z + .03), (X + .2, 15.2, z + .77), bo(1.7, 0))
C('right_thumb', 'rt', (X - 1.7, 15.2, -2.2), (X - .5, 17.8, -1.2), bo(1.1, 0), (0, 0, 8), (X - 1, 17, -1.7))
# ================ 剣: 細く長い黒い剣。刃の縁だけが紫に光る
GY = 15.75; O = np.array([X - .35, GY, 0]); bn('blade', R_, fl(O)); GZ = 0.
def edgep(half, dull=False):
    """剣身: 芯は黒い骨、上下の縁だけが光る"""
    base = bone(-3.1, .3, 5., .3, .0, .8, 0., 60)
    def f(p):
        c = base(p); y = p.y - O[1]
        if p.face in ('east', 'west'): m = np.minimum(p.j, p.h - 1 - p.j) == 0
        elif p.face in ('up', 'down'): m = np.ones((p.h, p.w), bool) if not dull else np.zeros((p.h, p.w), bool)
        else: return c
        p.glow = np.where(m, .9, 0); return np.where(m[..., None], ramp(EY, 3.3 + 1.5 * (noise(p.W, 3, 4) - .5)), c)
    return f
C('blade', 'gr', O + [-.5, -.6, -2.25], O + [.5, .6, 4], bone(-1.6, 0, chip=0, mods=(grooves(np.arange(-3, 5, 1.), .5, 'z', None, -1.8),))); C('blade', 'pm', O + [-.75, -1, 3.75], O + [.75, 1, 5.25], bo(1.2, 0)); spike('blade', 'ps', O + [0, 0, 5.1], (0, .15, 1), 1, 2, bo(1.6, 0), 2, (0, 1, 0), tipw=.5, sink=.3)
C('blade', 'gd', O + [-1, -1.6, -3.75], O + [1, 1.6, -2.25], bo(.9, 0, mini((-3, O[1], .55, .35, 0), faces=('east', 'west'), axis='z')))
for s in (1, -1): spike('blade', f'gs{"ab"[s < 0]}', O + [0, 1.4 * s, -3], (0, 1 * s, -.35), 1.5, 3.25, bo(1.3, 0), 3, (0, 0, 1), curve=(0, 0, -.9), tipw=.5, t=.7, sink=.3)
zs = [-3.5, -9, -15, -21, -27, -32.5, -37.5]; hw = [1.6, 1.4, 1.25, 1.15, 1., .85]; off = [0, .1, .15, .12, 0, -.2]
for k in range(6): C('blade', f'bl{k + 1}', O + [-.25, -hw[k] + off[k], zs[k + 1] - .25 * (k < 5)], O + [.25, hw[k] + off[k], zs[k]], edgep(hw[k])); None if k % 2 else C('blade', f'bc{k + 1}', O + [-.5, -hw[k + 1] * .5 + .08, zs[k + 2]], O + [.5, hw[k + 1] * .5 + .08, zs[k]], bone(-2.2, 0, chip=0, seed=62 + k))
C('blade', 'bl7', O + [-.2, -.95, -41.25], O + [.2, .35, -37], edgep(.6)); C('blade', 'bl8', O + [-.15, -.95, -43.5], O + [.15, -.3, -40.75], edgep(.4))
for k, (z, s) in enumerate(((-7, 1), (-13.5, -1), (-19.5, 1))): seg('blade', f'bn{k + 1}', O + [0, (1.1) * s, z], O + [0, 2.35 * s, z - 1.6], .75, .5, bone(-1.8, 0, chip=0), (1, 0, 0))                            # 骨を削った名残のとげ
# ================ 左手: 手のひらに目
L = 'left_hand'; Y = lambda v: -X + v                                                                # 手のひらは内側 (+X)
C(L, 'lp', (Y(-1), 15, -1.75), (Y(.6), 19, 1.75), vo(.3, 1.2), sd=-1); C(L, 'lb', (Y(-1.6), 15.25, -1.75), (Y(-.6), 18.75, 1.75), bo(1., .2, grooves((-.9, 0, .9), .5, 'z')), sd=-1)
for k, (z, l1, l2, a) in enumerate(((-1.4, 2.25, 2., -7), (-.47, 2.6, 2.25, -2), (.47, 2.5, 2.1, 3), (1.4, 2., 1.75, 9))):
    b, c = f'left_f{k + 1}', f'left_f{k + 1}b'; bn(b, L, (Y(-.4), 15.25, z), (a, 0, 0)); bn(c, b, (Y(-.4), 15.25 - l1, z)); C(b, f'lf{k + 1}a', (Y(-1.05), 15.25 - l1, z - .42), (Y(.1), 15.75, z + .42), bo(1.1, 0), sd=-1); C(c, f'lf{k + 1}b', (Y(-.95), 15.25 - l1 - l2 * .6, z - .38), (Y(0), 15.6 - l1, z + .38), vo(1.1, .8), sd=-1); C(c, f'lf{k + 1}c', (Y(-.75), 15.25 - l1 - l2 - .5, z - .27), (Y(-.15), 15.5 - l1 - l2 * .5, z + .27), bo(1.9, 0), sd=-1)
bn('left_thumb', L, (Y(.2), 17.75, -1.5), (-38, 0, 12)); C('left_thumb', 'lt1', (Y(-.35), 15.5, -2), (Y(.75), 18, -1), bo(1.1, 0), sd=-1); C('left_thumb', 'lt2', (Y(-.1), 14, -1.8), (Y(.5), 15.75, -1.2), bo(1.8, 0), sd=-1)
PE = np.array([Y(.45), 17, 0]); bn('palm_eye', L, fl(PE), (0, -90, 0)); bn('palm_lid_up', L, fl(PE), (0, -90, 0)); bn('palm_lid_low', L, fl(PE), (0, -90, 0)); I_ = iris(PE, 1.6, slit=.5, pupil=.3, seed=3)
C('palm_eye', 'pe_a', PE + [-1.25, -1.25, -.9], PE + [1.25, 1.25, .25], I_, noao=True); C('palm_eye', 'pe_b', PE + [-1.6, -.75, -.7], PE + [1.6, .75, .2], I_, noao=True); C('palm_eye', 'pe_c', PE + [-.75, -1.6, -.7], PE + [.75, 1.6, .2], I_, noao=True)
C('palm_lid_up', 'pl_u', PE + [-1.6, -.05, -1.45], PE + [1.6, 1.75, -.95], bo(1.2, 0), (14, 0, 0), noao=True); C('palm_lid_low', 'pl_l', PE + [-1.6, -1.75, -1.4], PE + [1.6, 0, -.9], bo(.8, 0), (-14, 0, 0), noao=True)
# ================ 脚
for s, n in SIDE: shell(f'thigh_{n}', f'{n}_leg'); shell(f'shin_{n}', f'{n}_shin')
G, H, X = 'right_leg', 'right_shin', LX
S2(G, 'th', (X - 1.9, 12.25, -1.9), (X + 1.75, 23, 2), vo(.1, 1.4)); S2(G, 'th_m', (X - 1.4, 15.5, -2.4), (X + 2, 21, 2.4), vo(.4, 1.5)); Z = 'shell_thigh_right'; S2(Z, 'th_a', (X - 1.25, 14.75, -2.9), (X + 1.6, 20.5, -1.75), bo(.9, .5, mini((X + .2, 18.3, 1.2, .7, -8)), glow=.2, seed=71), (2, -10, 2), (X, 18, -2.5)); S2(Z, 'th_b', (X + 1.4, 15.5, -1.4), (X + 2.4, 21, 1.5), bo(.6, .5, seed=72), (0, 0, 3), (X + 2, 18, 0)); S2(Z, 'th_c', (X - 1.25, 14.5, 1.8), (X + 1.75, 19.5, 2.9), bo(.3, .4, seed=73), (3, 8, 0), (X, 17, 2.2))
S2(H, 'sn', (X - 1.5, 2.5, -1.5), (X + 1.5, 13.25, 1.6), vo(.1, 1.4)); S2(H, 'sn_c', (X - 1.6, 7, .5), (X + 1.6, 12, 2.75), vo(.4, 1.5), (5, 0, 0), (X, 10, 1.5)); Z = 'shell_shin_right'
S2(Z, 'kn_a', (X - 1.6, 11.25, -3), (X + 1.6, 14, -1.25), bo(1.3, 0, mini((X, 12.7, 1.05, .65, 0))), (-6, 0, 0), (X, 12.5, -2)); spike(Z, 'kn_s', (X, 13.6, -2.4), (0, 1, -.35), 1.5, 3.5, bo(1.6, 0), 3, (0, 0, 1), True, curve=(0, 0, .35), tipw=.5, sink=.5, t=.6)
S2(Z, 'sn_a', (X - 1.35, 5.5, -2.5), (X + 1.35, 11.6, -1.3), bo(1., .4, glow=.2, seed=74), (3, 0, 0), (X, 9, -2)); S2(Z, 'sn_r', (X - .5, 4.25, -3.25), (X + .5, 11.25, -2.2), bo(1.6, 0), (3, 0, 0), (X, 9, -2)); S2(Z, 'sn_b', (X + 1.2, 6.25, -1.1), (X + 2.1, 11.5, 1.4), bo(.6, .4, seed=75), (0, 0, -3), (X + 1.7, 8, 0)); S2(Z, 'sn_d', (X - 1, 6, 1.9), (X + 1, 11.5, 2.9), bo(.3, .4, seed=76), (8, 0, 0), (X, 9, 2.4)); S2(Z, 'sn_e', (X - 1.75, 3.25, -2), (X + 1.75, 5, 1.9), bo(1.2, 0)); spike(Z, 'sn_s', (X, 10.4, 2.8), (0, .7, 1), 1.25, 2.75, bo(1.4, 0), 2, (0, 1, 0), True, tipw=.5, sink=.4)
Q = 'right_foot'; S2(Q, 'ft', (X - 1.4, .25, -2.5), (X + 1.4, 3, 2), vo(0, 1.2)); S2(Q, 'ft_a', (X - 1.6, 1.25, -3.1), (X + 1.6, 2.9, .25), bo(1., .2, grooves((-1.4,), .5, 'z', ('up',))), (17, 0, 0), (X, 2, -1)); S2(Q, 'ft_h', (X - 1.4, 0, 1.25), (X + 1.4, 2.6, 2.75), bo(.6, 0)); S2(Q, 'ft_s', (X - 1.7, 0, -2.75), (X + 1.7, .75, 1.5), bo(-.4, 0))
for k, (dx, L_, a) in enumerate(((-1.1, 2.75, 8), (0, 3.25, 0), (1.1, 2.5, -9))): S2(Q, f'to{k + 1}a', (X + dx - .5, .1, -2.6 - L_ * .55), (X + dx + .5, 1.6, -2), bo(1.2, 0), (0, a, 0), (X + dx, 1, -2)); S2(Q, f'to{k + 1}b', (X + dx - .3, .05, -2.75 - L_), (X + dx + .3, .95, -2.4 - L_ * .5), bo(1.9, 0), (0, a, 0), (X + dx, 1, -2))
# ================ 左の肩口に残った杭と、短くちぎれた鎖
p, d = np.array([-4.6, 35.8, 1.6]), unit((-.42, .75, .62)); C_ = 'chest'
seg(C_, 'sk_a', p - d * 1.5, p + d * 4.5, 1.75, 1.25, iron(.3)); seg(C_, 'sk_b', p - d * 1.5, p + d * 4.4, 1.25, 1.75, iron(.3)); seg(C_, 'sk_h', p + d * 4.2, p + d * 5.2, 2.75, 2.75, iron(1.1, .2)); seg(C_, 'sk_g', p + d * 2.4, p + d * 3.2, 2.25, 2.25, iron(.7))
w0 = (lambda R, t: t + R @ (p + d * 2.8 + [-.4, -.3, 1.2] - M.bones['chest']['origin']))(*M.world('chest')); R, _ = M.world('chest'); pts = [w0, w0 + [-.4, -3, .9], w0 + [-.4, -8.5, 1.1]]; bn('chain_1', 'chest', fl(M.into('chest', w0)), euler(R.T)); bn('chain_1b', 'chain_1', fl(M.into('chain_1', pts[1]))); chain(M, ['chain_1', 'chain_1b'], 'ch1_', pts, w=2., L=3.5, t=.75)
# ================ 腰の後ろに垂れる、虚ろの裂けた膜
def veil(k, o, w, y0, r, seed, amp=8.):
    ym = (o[1] + y0) / 2 + 1.5; bn(f'veil_{k}', 'body', o, r); bn(f'veil_{k}b', f'veil_{k}', (o[0], ym, o[2])); p = flesh(.6, 1.7, .8, seed=seed); z = o[2]; C(f'veil_{k}', f'vl{k}a', (o[0] - w / 2, ym, z - .12), (o[0] + w / 2, o[1] + .5, z + .13), cutout(p, lambda p, s=seed: ~((noise(p.Q / np.array([.9, 3.4, 1.]), 1., s) > .82) & (p.y < o[1] - 3)) & (p.face in ('north', 'south')))); C(f'veil_{k}b', f'vl{k}b', (o[0] - w / 2 - .5, y0, z - .1), (o[0] + w / 2 + .5, ym + .5, z + .15), tatter(p, y0, amp, 1.6, seed, holes=.22))
veil(1, (0, 20.5, -2.6), 3, 9.5, (3, 0, 0), 1, 5); veil(2, (0, 23.5, 3.3), 6, 3.5, (-7, 0, 0), 2); veil(3, (3.9, 23.25, 2.7), 4.5, 5.5, (-7, 40, 0), 3); veil(4, (-3.9, 23.25, 2.7), 4.5, 7, (-7, -40, 0), 4)
# ================ 動きの中だけで見える物 (普段は大きさ 0)
RS = 44.                                                                                             # 斬撃の弧: 半径 44 の円弧を3つに分ける。前縁が +X、後ろへ -Y 側に尾を引く
for m in range(3):
    b = f'fx_slash_{m + 1}'; bn(b, 'root', (0, 28, 0))
    for k in range(4):
        i = m * 4 + k; a = math.radians(-(4 + 9.2 * i)); w = max(1., 7.5 * (1 - i / 12.5) * min(1, .55 + .25 * i)); r = RS - w / 2 - .2 * i; c = np.array([r * math.cos(a), 28 + r * math.sin(a), 0]); w = round(w * 2) / 2
        def sp(p, c=c, a=a, w=w):
            v = 1. - ((p.x - c[0]) / w + .5) if p.face in ('north', 'south') else np.zeros((p.h, p.w)); p.glow = np.where(v < .45, 1., 0); return np.where((v < .45)[..., None], ramp(EY, 6.4 - 7. * v), ramp(VD, 3.6 - 2.6 * v))
        C(b, f'fx_sl{i + 1}', c - [w / 2, 3.75, .25], c + [w / 2, 3.75, .25], sp, (0, 0, math.degrees(a)), fl(c), noao=True)
bn('fx_rift', 'root', (0, 24, 0))                                                                      # 裂け目: 縦に開く目の形。奥は黒、縁が紫
for k, (w, h, z) in enumerate(((6, 44, 0), (12, 35, .1), (17, 24, .2), (20.5, 12, .3))):
    def rp(p, w=w, h=h):
        if p.face not in ('north', 'south'): return ramp(VD, np.ones((p.h, p.w)))
        q = 1 - np.minimum(1, np.abs(p.y - 24) / 23.5) ** 2; r = np.abs(p.x) / (10.5 * q + .01) + .1 * (noise(p.W, 2, 5) - .5); p.hole = p.hole | (r > 1); e = r > .84 - .1 * noise(p.W, 3, 8); p.glow = np.where(e, .9, 0); return np.where(e[..., None], ramp(EY, 1.5 + 3.6 * (r > .9)), ramp(VD, .6 + 1.4 * noise(p.W, 3, 6) * (r > .5)))
    rp.cut = True; C('fx_rift', f'fx_rf{k + 1}', (-w / 2, 24 - h / 2, -.25 - z), (w / 2, 24 + h / 2, .25 + z), rp, noao=True)
bn('fx_charge', 'chest', (0, 32, -4))
for k, w in enumerate((3, 2.5, 2.)): v = np.array([[w, w, 1.], [w - 1, 1, w], [1, w + .5, 1]][k]); c = np.array([0, 32, -4]); C('fx_charge', f'fx_c{k + 1}', c - v / 2, c + v / 2, glowp(5.6), (0, 0, 45 * (k == 2)), fl(c), noao=True)
bn('fx_wind', 'root', (0, 24, 0))                                                                      # 風: 体のまわりを回る虚ろの欠片
for k in range(8): a = math.radians(45 * k); r = 15 + 2 * (k % 3); c = np.array([r * math.sin(a), 24 + 5 * math.sin(k * 2.4), -r * math.cos(a)]); w = (5, 3.5, 2.5)[k % 3]; C('fx_wind', f'fx_w{k + 1}', c - [w / 2, .75, .25], c + [w / 2, .75, .25], flesh(1.6, .8) if k % 3 else glowp(3.6), (0, -45 * k, 14 * (-1) ** k), fl(c), noao=True)
bn('fx_dust', 'root', (0, 0, 0))
for k in range(6): a = math.radians(60 * k + 10); r = 5 + (k % 3); w = (1.5, 1., 2.)[k % 3]; c = np.array([r * math.sin(a), w * .5 + .5 * (k % 2), -r * math.cos(a)]); C('fx_dust', f'fx_d{k + 1}', c - w / 2, c + w / 2, rock(1., 0), (20 * k, 40 * k, 0), fl(c), noao=True)
for m, (b, P_) in enumerate((('chest', [((1.6, 33, -3.8), (.5, .1, -1)), ((-2, 31, -3.4), (-.6, -.2, -1)), ((-.4, 35, -4), (-.1, .6, -1)), ((2.5, 33, 3.8), (.5, .2, 1))]), ('body', [((2.6, 23.5, -3), (.6, -.1, -1)), ((-1.8, 21.8, -3), (-.4, -.5, -1)), ((-4.6, 23, .5), (-1, .1, .2))]))):  # 体の割れ目から漏れる光
    f = f'fx_leak_{m + 1}'; bn(f, b, M.bones[b]['origin'])
    for k, (q, e) in enumerate(P_): q, e = np.array(q), unit(e); seg(f, f'fx_lk{m + 1}{k + 1}', q, q + e * (6 + 2 * (k % 3)), .75, .5, glowp(5., 2.), (.1, 1, .1), noao=True)
if __name__ == '__main__':
    try: import king_move as Z
    except ImportError: Z = None
    finish(M, Z and Z.king)
