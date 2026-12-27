#!/usr/bin/env python3
"""封印の門 sealed_gate: 深淵の玉座の間に立つ、黒い石と骨の枠の門。両開きの扉の真ん中に大きな閉じた目があり、鎖が扉を縛る。開いた扉の向こうは空けてある。
目 (great_eye) と瞼は扉の手前に浮いた台座ごと扉ではなく root に付く: 開く時は縦の細い光に閉じて消え、そこから扉が割れる。"""
import void as _v
from void import *
_v.TALL = 0.
M = VModel('sealed_gate', 256, 2, uvh=384); M.gap = .06; C, S2, bn, seg, spike = M.C, M.S2, M.bone, M.seg, M.spike; vo = flesh
def bo(l=.5, crack=.5, *m, cell=9., chip=.5, glow=0., seed=0, **k): return bone(l - .5, crack, cell, .4, chip, .8, glow, seed, mods=m, **k)
def st(l=0., brick=None, crack=.55, glow=0., seed=0, *m): return moss(rock(l, crack, 9., seed, m, brick, glow), .3, seed=seed)
bn('root', None, (0, 0, 0)); bn('frame', 'root', (0, 0, 0)); bn('door_right', 'root', (28.5, 0, 1)); bn('door_left', 'root', (-28.5, 0, 1))
F = 'frame'
# ================ 枠: 石の柱と、骨の柱・まぐさ
S2(F, 'base_a', (27.5, 0, -8), (40, 6, 8), st(.3, None, .4, seed=1)); S2(F, 'base_b', (28.5, 6, -7), (39.25, 10, 7), st(.7, None, .3, seed=2)); C(F, 'sill', (-28, 0, -3), (28, 1.5, 5), st(-.2, None, .5, seed=3))
S2(F, 'post_a', (31, 10, -5), (38.5, 48, 6), st(0., (7, 11), seed=4)); S2(F, 'post_b', (31.25, 47.5, -4.75), (38.25, 84, 5.75), st(.1, (7, 11), seed=5)); S2(F, 'post_in', (28.75, 9.5, -2), (31.5, 84, 5), st(-.7, (9, 6), seed=6))
S2(F, 'cap_a', (28.5, 83, -6.5), (39.75, 88, 7), st(.7, None, .4, seed=7)); C(F, 'lin_a', (-31, 86.5, -4.5), (31, 98, 5.5), st(0., (6, 13), .6, .1, 8)); C(F, 'lin_u', (-28.5, 82.5, -2), (28.5, 87.5, 4.5), st(-.6, None, .5, seed=9)); S2(F, 'hau', (14, 77, -1.5), (29.5, 83, 4.25), st(-.4, None, .5, seed=10), (0, 0, -16), (29, 82, 1)); C(F, 'lin_b', (-22, 97.5, -3.75), (22, 102.5, 4.75), st(.4, None, .5, seed=11))
# 骨の柱: 背骨のような節が石の柱を登る
for k in range(9): y = 11 + 8 * k; w = 5.5 - .22 * k; S2(F, f'rib{k + 1}', (35 - w / 2 + .3 * (k % 2), y, -8.25 + .12 * (k % 3)), (35 + w / 2 + .3 * (k % 2), y + 6.75, -4), bo(.8 + .06 * k, .5, carve((35 + .3 * (k % 2), y + 3.4, 1.9 - .06 * k, 1.2, 0)) if k % 2 == 0 else grooves((y + 2.2, y + 4.6), .5), seed=20 + k))
for k, (y, L) in enumerate(((22, 5), (38, 6), (54, 7), (70, 8))): spike(F, f'rbs{k + 1}', (32.8, y, -5.4), (-1, .5, -.35), 3, L, bo(1.2, .2), 2, (0, 0, 1), True, curve=(.1, .8, .1), t=.8)
S2(F, 'sho_a', (30, 86.5, -8), (40, 95, -1), bo(.9, .6, carve((35, 91, 3.6, 2, 8)), glow=.12, seed=31), (0, 0, 10), (35, 90, -4)); S2(F, 'sho_b', (35.5, 88, -4), (39.9, 97.5, 5), bo(.5, .5, seed=32), (0, 0, 7), (37, 92, 1)); spike(F, 'sho_s', (36, 95, -2), (.12, 1, 0), 5, 14, bo(1.2, .3), 3, (0, 0, 1), True, curve=(-.55, .2, 0), t=.9)
# まぐさの骨: 弓なりに並ぶ、眠る目の額
for k, (x, y, w, a) in enumerate(((5.2, 97.6, 10.4, 0), (15.2, 96.3, 10.2, -10), (24.6, 93.3, 10, -22))): S2(F, f'arc{k + 1}', (x - w / 2, y - 4.5, -7.75 + .12 * k), (x + w / 2, y + 4.5, -3), bo(1. - .15 * k, .5, carve((x, y - .2, 3.6, 2.1, 0)), glow=.1, seed=35 + k), (0, 0, a), (x, y, -5))
C(F, 'key_a', (-4.25, 91, -8.75), (4.25, 105, -2.5), bo(1.3, .4, carvev((0, 98, 2, 4.6, 0)), seed=39)); C(F, 'key_b', (-2.75, 104, -7.5), (2.75, 109, -2.5), bo(1.5, .2)); C(F, 'key_c', (-1.5, 108, -6.75), (1.5, 112, -3.5), bo(1.8, 0)); S2(F, 'key_w', (3.5, 101, -6.5), (10, 104.25, -2.5), bo(1.1, .3), (0, 0, -14), (4, 102, -4))
# 欠けた輪の冠がまぐさの後ろに立つ
for k, a in enumerate((-78, -58, -38, 2, 22, 42, 62, 80)): t = math.radians(a); r = 21.; c = np.array([r * math.sin(t), 88 + r * math.cos(t), 1.5 + .12 * (k % 2)]); C(F, f'ring{k + 1}', c - [3.75, 2.25, 1.25], c + [3.75, 2.25, 1.25], bo(.5, .4, carve((c[0], c[1], 2.6, 1.3, 0)), seed=60 + k), (0, 0, -a), fl(c))
for k, (a, L) in enumerate(((-68, 5), (52, 5), (71, 6))): t = math.radians(a); spike(F, f'rsp{k + 1}', (23 * math.sin(t), 88 + 23 * math.cos(t), 1.5), (math.sin(t), math.cos(t), 0), 2.5, L, bo(1.2, .2), 2, (0, 0, 1), t=.7) if 88 + (23 + L) * math.cos(t) < 111.9 else None
# 背面
S2(F, 'bk_r', (33, 12, 5.5), (37, 80, 7.5), bo(.0, .5, grooves(np.arange(18, 80, 8.), .6), seed=70))
# ================ 扉: 石の板に、骨の筋と眠る目
for s, n in ((1, 'right'), (-1, 'left')):
    D = f'door_{n}'; X = lambda a, b: (min(a * s, b * s), max(a * s, b * s))
    def B(nm, x0, x1, y0, y1, z0, z1, p, r=(0, 0, 0), o=None, D=D, s=s): a, b = min(x0 * s, x1 * s), max(x0 * s, x1 * s); C(D, f'{nm}_{n[0]}', (a, y0, z0), (b, y1, z1), p, (r[0], r[1] * s, r[2] * s), None if o is None else (o[0] * s, o[1], o[2]), sd=s)
    for k, (y0, y1) in enumerate(((1.75, 29), (28.75, 56), (55.75, 82.25))): B(f'dr{k + 1}', .1, 28.4, y0, y1, -.5 - .1 * (k % 2), 3 + .1 * (k % 2), st(-.1 + .15 * k, (9, 14), .6, .12, 12 + k))
    B('ed', .1, 3., 2, 82, -1.6, 3.6, bo(.4, .6, grooves(np.arange(9, 82, 9.), .6), seed=80)); B('hin', 25.5, 28.3, 2.25, 82, -1.5, 3.4, bo(.1, .6, grooves(np.arange(12, 82, 14.), .6), seed=81))
    for k, (y, h, l) in enumerate(((4.5, 5.5, .2), (62, 5, .7), (76, 5, .9))): B(f'bar{k + 1}', 2.75, 26, y, y + h, -2.1, 0, bo(l, .6, carve((9.5, y + h / 2, 2.7, 1.5, 0), (19, y + h / 2, 2.7, 1.5, 0)), glow=.1, seed=82 + k))
    for k, (x, y, w, h, a) in enumerate(((14, 16.5, 5., 2.8, 0), (20.5, 69.8, 3.4, 2., 12), (10, 70.6, 3.4, 2., -8))): B(f'pl{k + 1}', x - w - 1.5, x + w + 1.5, y - h - 1.2, y + h + 1.2, -1.75, 0, bo(.7, .4, carve((x, y, w, h, 0)), seed=88 + k), (0, 0, a), (x, y, 0))
    for k, (y1, y2, x2) in enumerate(((49, 58, 24.5), (43, 43, 26), (37, 30, 24.5))): seg(D, f'rad{k + 1}', (13, y1, -1.8), (x2, y2, -1.4), 3.5, 2, bo(.6, .4, seed=91 + k), (0, 0, -1), 0, sd=s) if s > 0 else seg(D, f'rad{k + 1}l', (13, y1, -1.8), (x2, y2, -1.4), 3.5, 2, bo(.6, .4, seed=91 + k), (0, 0, -1), 0, sd=-1)
# ================ 真ん中の大きな目
GE = np.array([0, 43, -2.5]); bn('great_eye', 'root', fl(GE)); bn('great_lid_up', 'root', fl(GE)); bn('great_lid_low', 'root', fl(GE)); G_ = iris(GE, 10.4, slit=.7, big=True, pupil=.001, seed=2)
for k, (x, y, z) in enumerate(((7.25, 9.5, -3.6), (9.5, 7.25, -3.3), (4, 9.9, -2.9), (10.4, 4, -3.), (5, 5.5, -4.4))): C('great_eye', f'ge{k + 1}', GE + [-x, -y, z], GE + [x, y, 1.75 - .1 * k], G_, noao=True)
bn('great_pupil', 'great_eye', fl(GE))                                                                  # 白い瞳は別の骨: 鍵穴の方へ動く
for k, (x, y, z, p) in enumerate(((2.9, 5.6, -4.75, _v.void), (1.1, 4.9, -5.2, glowp(6.2)), (1.9, 2.9, -5.05, glowp(6.)))): C('great_pupil', f'gp{k + 1}', GE + [-x, -y, z], GE + [x, y, -3.9 + .06 * k], p, noao=True)
def lid(b, k, el, y, z, w, h, l, *m):                                                                # 瞼: 上下2枚ずつの丸い殻
    t = 1.75; c = GE + [0, y, z]; C(b, f'{b[10:]}{k}', c - [w / 2, h / 2, t / 2], c + [w / 2, h / 2, t / 2], bo(l, .4, *m, seed=100 + k), (el, 0, 0), fl(c), noao=True)
def fold(y, up): return lambda p, D: (p.face == 'north') * (-2.2 * (np.abs((p.Q[..., 1] - y) * up - (2.2 - 3.6 * (p.x / 10.5) ** 2)) < .32) - 1.2 * (p.x / 10.5) ** 2 - 1.6 * ((p.Q[..., 1] - y) * up < -2.4) * (np.abs((p.x / 2.4) % 1 - .5) < .12))
for k, (el, y, z, w, h, l) in enumerate(((23, 2.9, -6.8, 21, 6.6, 1.1), (50, 8.3, -4.7, 18.5, 6.4, .7))): lid('great_lid_up', k + 1, el, y, z, w, h, l, *((fold(43, 1),) if k == 0 else ()))
for k, (el, y, z, w, h, l) in enumerate(((-24, -3.1, -6.8, 21, 6.4, .7), (-51, -8.3, -4.7, 18.5, 6.2, .3))): lid('great_lid_low', k + 1, el, y, z, w, h, l, *((fold(43, -1),) if k == 0 else ()))
C('great_lid_up', 'lash', GE + [-9.75, -.75, -8.9], GE + [9.75, .75, -6.9], bo(-1.8, 0, chip=.0), noao=True)
bn('eye_rim', 'root', fl(GE)); bn('rim_right', 'door_right', fl(GE)); bn('rim_left', 'door_left', fl(GE))                                        # 縁は左右の扉に半分ずつ
for k in range(12):
    a = 15 + 30 * k; t = math.radians(a); s = 1 if math.sin(t) > 0 else -1; c = GE + [13.6 * math.sin(t), 13.6 * math.cos(t), -.6 - .12 * (k % 2)]; C('rim_right' if s > 0 else 'rim_left', f'rim{k + 1}', c - [3.6, 2.25, 2.4], c + [3.6, 2.25, 2.2], bo(.9 * math.cos(t) + .5, .5, seed=110 + k, *(() if k % 3 else ())), (0, 0, -a), fl(c), noao=True)
    if k in (1, 4, 7, 10): spike('rim_right' if s > 0 else 'rim_left', f'rims{k}', GE + [15.4 * math.sin(t), 15.4 * math.cos(t), -1], (math.sin(t), math.cos(t), -.1), 3, 5, bo(1.1, .2), 2, (0, 0, 1), t=.8)
# ================ 鍵穴: 目の下
C('door_right', 'kh_r', (0.05, 22.5, -3.6), (3.9, 30, -1), iron(.7), (0, 0, 0)); C('door_left', 'kh_l', (-3.9, 22.5, -3.6), (-.05, 30, -1), iron(.7), (0, 0, 0), sd=-1); C('door_right', 'kh_a', (.02, 26, -3.9), (1.25, 28.5, -3.2), VOIDP := _v.void); C('door_left', 'kh_b', (-1.25, 26, -3.9), (-.02, 28.5, -3.2), VOIDP, sd=-1); C('door_right', 'kh_c', (.02, 23.5, -3.85), (.6, 26.5, -3.2), VOIDP); C('door_left', 'kh_d', (-.6, 23.5, -3.85), (-.02, 26.5, -3.2), VOIDP, sd=-1)
# ================ 扉を縛る鎖: 柱の杭から、目の上下を通ってたすきに渡る
for k, (x, y) in enumerate(((29.5, 66), (-29.5, 66), (29.5, 18), (-29.5, 18))):
    s = 1 if x > 0 else -1; seg(F, f'pin{k + 1}', (x, y, -1), (x + .6 * s, y + .5, -10), 3.5, 3.5, iron(.2), (0, 1, 0)); seg(F, f'pinh{k + 1}', (x + .55 * s, y + .45, -9), (x + .7 * s, y + .6, -11), 6, 6, iron(.8), (0, 1, 0))
def half(k, p, q, z, sag=2.):
    """1本の鎖の半分: 杭 p から真ん中の q まで。骨は根元と先の2つ"""
    p, q = np.array([p[0], p[1], z]), np.array([q[0], q[1], z]); m = (p + q) / 2 + [0, -sag, 0]; b, c = f'chain_{k}', f'chain_{k}b'; bn(b, 'root', fl(p)); bn(c, b, fl(m)); chain(M, [b, c], f'ch{k}_', [p, m, q], w=4.75, L=8.5, t=1.5)
for k, (p, q, z) in enumerate((((29.5, 66), (0, 60.5), -8.2), ((-29.5, 66), (-1, 60.5), -8.2), ((29.5, 18), (0, 25.4), -8.2), ((-29.5, 18), (-1, 25.4), -8.2))): half(k + 1, p, q, z)
for k, (a, b) in enumerate((('chain_1b', (0, 60.5, -8.2)), ('chain_3b', (0, 25.4, -8.2)))):
    c = np.array(b, float); C(a, f'lk{k + 1}', c - [3.25, 3., 1.75], c + [3.25, 3., 1.75], iron(.5, .4, mods=(grooves((c[1] - 1.8, c[1] + 1.8), .5),)), (0, 0, 45), fl(c), noao=True)
# ================ 演出
bn('fx_dust', 'root', (0, 0, 0))
for k in range(6): x = -34 + 13.6 * k; w = (3.5, 2.5, 4.5)[k % 3]; c = np.array([x, w * .4, -9 + 1.5 * (k % 3)]); C('fx_dust', f'fx_d{k + 1}', c - w / 2, c + w / 2, rock(.8, .3, 5.), (20 * k, 40 * k, 0), fl(c), noao=True)
bn('fx_shard', 'root', (0, 43, -10))
for k in range(6): a = math.radians(60 * k + 20); c = np.array([5 * math.sin(a), 43 + 5 * math.cos(a), -10]); C('fx_shard', f'fx_s{k + 1}', c - [1, 1.75, .5], c + [1, 1.75, .5], iron(1.) if k % 2 else glowp(4.4), (0, 0, 50 * k), fl(c), noao=True)
if __name__ == '__main__':
    try: import prop_move as Z
    except ImportError: Z = None
    finish(M, Z and Z.gate)
