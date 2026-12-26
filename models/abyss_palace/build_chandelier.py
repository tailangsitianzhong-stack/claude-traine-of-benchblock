#!/usr/bin/env python3
"""墜ちた大燭台 fallen_chandelier: 天井から落ちた大きな金の輪に影が潜りこみ、太い腕と脚を生やして立ち上がった重装。火皿は8つ。火が残るのは2つだけで、輪の真ん中に丸い1つ目が燃える。"""
from palace import *
M = Model('fallen_chandelier', 256, 2, SH, uvh=160); C, S, bone = M.C, M.S, M.bone; sb = shade
base(M, (0, 9.5, 0), (0, 13, 0), (0, 21, -5.2), (10.5, 20.5, 0), (12.5, 13.5, 0), (4.5, 9.5, 0), (4.75, 5.25, -.3), (4.75, 2, 0), (9.5, 21.5, 0))
RH, LH = np.array([14.5, 4.5, -4.5]), np.array([-14.5, 4.5, -4.5]); limb(M, 'right_arm', 'right_forearm', (12.75, 5, 0), RH, (1, -.1, .8)); limb(M, 'left_arm', 'left_forearm', (-12.75, 5, 0), LH, (-1, -.1, .8)); feet(M, 4.5, 2, lambda s: (5.6 * s, 2, -.4 * s), 10)
iron = lambda l=0.: irn(l, False)
# ---- 影の胴: 輪の中を満たす塊
C('body', 'hips', (-5, 8, -3.25), (5, 12.5, 3.25), sb(-.3)); C('body', 'belly', (-4.25, 11, -3), (4.25, 15.5, 3), sb(0), (0, 45, 0), (0, 13, 0)) if 0 else None
C('chest', 'core', (-6, 12.25, -3.75), (6, 26.5, 4), sb(0)); C('chest', 'core_w', (-8.25, 15, -3), (8.25, 24, 3.25), sb(.2)); C('chest', 'back', (-5, 14.5, 3.25), (5, 24.5, 6.25), sb(.3)); C('chest', 'back_t', (-3.25, 23.75, 2), (3.25, 27.5, 5.5), sb(.5))
# ---- 大きな輪: 正面を向いた16角。鉄の芯に金のふち、内側へ伸びる腕木
CO = (0, 20.5, -3.5); bone('wheel', 'chest', CO)
def rimp(q):
    if q.face == 'up': return goldm(.6, .08)(q)
    if q.face == 'down': return ramp(AU, 1.6)
    if q.face in ('north', 'south'):
        if q.j in (0, q.h - 1): return ramp(AU, 5.2 if q.j == 0 else 3.) if rnd(q.i // 2, q.n) > .12 else ramp(SB, .8)
        return ramp(AU, 4.8) if abs(q.i - (q.w - 1) / 2) < 1.1 and 1 < q.j < q.h - 2 else iron(.2)(q)
    return iron(-.4)(q)
ringz(M, 'wheel', 'rim', CO, 9., 2.5, 3.5, 16, rimp); ringz(M, 'wheel', 'rin', (0, 20.5, -4.6), 5.1, 1., 1.5, 12, goldm(.2, .1))
for k in range(8): a = 45 * k + 22.5; C('wheel', f'spk_{k + 1}', (-.6, CO[1] + 5.2, -5), (.6, CO[1] + 8.2, -3.9), goldm(-.2, .1), (0, 0, a), CO); share(M, 'spk'); C('wheel', f'spb_{k + 1}', (-1., CO[1] + 6.4, -5.4), (1., CO[1] + 7.3, -4.4), goldm(.5, 0), (0, 0, a), CO); share(M, 'spb')
# ---- 頭 = 中央の1つ目: 金のまぶたの奥で燃える
def eye(q):
    if q.face != 'north': return sb(-.4)(q)
    x, y = q.x, q.y - 20.5; r = math.hypot(x, y); d = 1 - (abs(x) / 3.9) ** 1.7 - (abs(y) / 2.7) ** 1.7
    if d < 0: return VOID if d > -.35 else ramp(SB, 2.2)
    return ramp(SB, .3) if abs(x) < .3 and abs(y) < 1.9 else em(5.2 - 1.2 * r + .8 * math.sin(math.atan2(x, y) * 9) * (r > 1)) 
C('head', 'eye', (-4.25, 16.25, -5.4), (4.25, 24.75, -3), eye); bone('lid_up', 'head', (0, 24, -5)); bone('lid_low', 'head', (0, 17, -5)); lid = lambda s: (lambda q: goldm(.3, .12)(q) if q.face not in ('north', 'south') else None if (q.y - 20.5) * s < 2.55 * (max(0, 1 - (abs(q.x) / 4.) ** 1.8)) ** .55 or math.hypot(q.x, q.y - 20.5) > 4.75 else goldm(.2, .1)(q))
C('lid_up', 'lidu', (-4.5, 20.75, -6), (4.5, 25, -5.35), cut(lid(1))); C('lid_low', 'lidl', (-4.5, 16, -6), (4.5, 20.25, -5.35), cut(lid(-1)))
# ---- 火皿: 輪の外に8つ。火は右上と左の2つだけ。残りは溶けた黒い蝋だけ
LITS = {1: 1.15, 6: .9}
for k, a in enumerate((-22, 22, 58, 100, 138, 222, 260, 302)):
    t = math.radians(a); R1 = 10.4; p = np.array([R1 * math.sin(t), CO[1] + R1 * math.cos(t), -3.5]); n = f'cup_{k + 1}'; bone(n, 'wheel', fl(p)); u = p + [1.7 * math.sin(t), max(.5, 1.6 * math.cos(t) + .6), 0]
    C(n, f'arm_{k + 1}', p + [-.6, -.4, -.6], p + [.6, 2., .6], goldm(-.3, 0), (0, 0, -a if abs(math.cos(t)) > .3 else (-70 if a < 180 else 70)), fl(p)); share(M, 'carm')
    C(n, f'dish_{k + 1}', u + [-1.6, .4, -1.6], u + [1.6, 1.1, 1.6], goldm(.4, .1)); share(M, 'dish'); C(n, f'rimd_{k + 1}', u + [-1.25, .9, -1.25], u + [1.25, 1.5, 1.25], lambda q: VOID if q.face == 'up' and min(edge(q)) > 0 else goldm(.6, 0)(q)); share(M, 'rimd'); C(n, f'wax_{k + 1}', u + [-1.8, -1.9, -1.8], u + [1.8, .7, 1.8], melt(sb(1.), -1.9 + u[1], 1.7, k, step=1.1))
    if k in LITS: bone(f'flame_{k + 1}', n, fl(u + [0, 1.4, 0])); w = LITS[k]; fire(M, f'flame_{k + 1}', f'fl{k + 1}', u + [0, 1.4, 0], 2.8 * w, 4.6 * w, 3 * k); C(n, f'stub_{k + 1}', u + [-.6, 1.2, -.6], u + [.6, 2., .6], ember(3.4))
    else: C(n, f'wick_{k + 1}', u + [-.4, 1.2, -.4], u + [.4, 2.1 + .5 * (k % 3), .4], sb(1.4))
# ---- 吊り金具: 頂に残った鎖と折れた飾り
C('wheel', 'crown_b', (-2.25, 30.5, -5), (2.25, 32.25, -2), goldm(.1)); C('wheel', 'crown_c', (-1.25, 32, -4.4), (1.25, 33.5, -2.6), iron(.4)); bone('chain', 'chest', (0, 33, -3.5)); links(M, 'chain', 'ch', [(0, 33, -3.5), (.8, 35.2, -2.6), (2.8, 34.2, -.6), (4.2, 30.5, 2.2), (4.4, 26, 5.8)], 2., 3.25, .6, .5)
for k, (x, y, L) in enumerate(((-5.6, 12.4, 4.5), (-2.4, 11.2, 5.5), (1.6, 11.2, 5), (5.2, 12.6, 4))): bone(f'drop_{k + 1}', 'wheel', (x, y, -4)); b = f'drop_{k + 1}'; C(b, f'dl_{k + 1}', (x - .25, y - L + 1.8, -4.25), (x + .25, y, -3.75), goldm(0, 0)); C(b, f'dg_{k + 1}', (x - .75, y - L, -4.75), (x + .75, y - L + 2.1, -3.25), lambda q: em(2.4 + 1.4 * (q.i == 0), .8) if q.j < 2 and rnd(q.n, q.i) > .4 else ramp(MR, 4.6 - 1.4 * (q.i + q.j) / 4), (0, 45, 0), (x, y, -4))
# ---- 腕: 影の塊に鉄の輪。先ほど太く、こぶしは大きい
S('right_pauldron', 'sh', (7.75, 18.25, -3.75), (14.25, 23.75, 3.75), sb(.3)); S('right_pauldron', 'sh_g', (8.5, 22.75, -4.2), (14.7, 24.25, 4.2), gild(iron(.3), 1, 'tb', gap=.12)); S('right_pauldron', 'sh_t', (11.75, 24, -1), (13.25, 26.5, .5), goldm(.4, 0), (0, 0, -18), (12.5, 24, 0))
S('right_arm', 'arm', (9.5, 13.25, -2.5), (14.5, 20.5, 2.5), sb(.2)); S('right_forearm', 'fore', (9.25, 7, -3.25), (15.75, 14.5, 3.25), sb(.3)); S('right_forearm', 'band_1', (8.9, 11.75, -3.6), (16.1, 13.25, 3.6), gild(iron(.3), 1, 'tb', gap=.14)); S('right_forearm', 'band_2', (8.9, 7.75, -3.6), (16.1, 9.25, 3.6), gild(iron(.3), 1, 'tb', gap=.2)); S('right_forearm', 'spat', (8.6, 4.75, -4), (16.4, 8.25, 4), melt(sb(.6), 4.75, 2.4, 5, step=1.6))
def fist(q): return sb(.6)(q)
for s, n in side2():
    h = f'{n}_fist'; bone(h, f'{n}_forearm', (12.75 * s, 5, 0)); C(h, f'palm_{n[0]}', *mm(s, (9.5, 1.5, -3.5), (16, 7.25, 3)), fist)
    for k in range(3): C(h, f'fing_{n[0]}{k + 1}', *mm(s, (9.6 + 2.15 * k, .9, -4.9), (11.6 + 2.15 * k, 5.6, -3)), sb(1.)); C(h, f'nail_{n[0]}{k + 1}', *mm(s, (10 + 2.15 * k, .2, -5.2), (11.2 + 2.15 * k, 1.9, -4)), goldm(.2, 0))
    C(h, f'thmb_{n[0]}', *mm(s, (8.4, 1.6, -3), (9.9, 5.4, -.6)), sb(.9))
twin(M, 'palm_r', 'palm_l'); twin(M, 'fing_r', 'fing_l'); twin(M, 'nail_r', 'nail_l'); twin(M, 'thmb_r', 'thmb_l')
# ---- 脚: 短く太い。足首に落ちた飾りの輪
S('right_leg', 'thigh', (1.75, 4.75, -2.75), (7.25, 10.25, 2.75), sb(.1)); S('right_shin', 'shin', (1.75, 1.75, -3), (7.75, 6.25, 2.75), sb(.3)); S('right_shin', 'ank', (1.4, 3, -3.35), (8.1, 4.25, 3.1), gild(iron(.4), 1, 'tb', gap=.16)); S('right_foot', 'foot', (1.25, 0, -4.75), (8.25, 2.75, 3.5), sb(.5))
for k in range(3): S('right_foot', f'toe_{k + 1}', (1.75 + 2.15 * k, 0, -5.75), (3.25 + 2.15 * k, 1.5, -4.5), goldm(0, 0))
C('body', 'loin', (-4.5, 3.5, -3.75), (4.5, 10.5, -3.2), melt(satin(.2, hem=None), 3.5, 3, 3)); C('body', 'loin_b', (-4.5, 2.5, 3.2), (4.5, 10.5, 3.75), melt(satin(0), 2.5, 3.5, 6)); C('body', 'beltc', (-5.4, 9.5, -3.6), (5.4, 11, 3.6), gild(iron(.4), 1, 'tb', gap=.12))
import palace_big as Z; Z.chandelier_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'chandelier', None))
