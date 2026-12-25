#!/usr/bin/env python3
"""角の大番 antler_keeper: 大きな枝角の石兜、苔と樹脂に覆われた太い体。両手で大灯籠の鎚を持つ。腰の留め金に欠けた太陽。"""
from mist import *
M = Model('antler_keeper', 256, 2, SH, uvh=160); C, S, bone = M.C, M.S, M.bone; M.pad = 1; st = lambda m=.3, d=.4, l=0., **k: rock(SG, m, d, lift=l + .15, crack=.35, **k); fu = lambda l=0.: tone(FU, (2, 3), 1.6 + l); br = tone(LB, (3, 2), 1.6)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 17.5, 0)); bone('chest', 'body', (0, 21.5, 0)); bone('head', 'chest', (0, 32.5, -2.5)); bone('cloth_front', 'body', (0, 17.5, -5)); bone('cloth_back', 'body', (0, 17.5, 4.5), (-4, 0, 0))
for s, n in side2():
    bone(f'{n}_arm', 'chest', (12 * s, 30.5, 0)); bone(f'{n}_pauldron', 'chest', (9 * s, 32, 0)); bone(f'{n}_forearm', f'{n}_arm', (12.75 * s, 21.5, 0)); bone(f'{n}_leg', 'root', (5 * s, 17.5, 0)); bone(f'{n}_shin', f'{n}_leg', (5 * s, 10.25, -.5)); bone(f'{n}_foot', f'{n}_shin', (5 * s, 3.5, 0)); bone(f'cloth_{n}', 'body', (6.5 * s, 18, 0), (0, 0, 8 * s))
RH, LH = np.array([12.5, 17.5, -11.5]), np.array([-10.5, 13.5, -11.5]); limb(M, 'right_arm', 'right_forearm', (12.75, 10.5, 0), RH, (1, -.3, .8)); limb(M, 'left_arm', 'left_forearm', (-12.75, 10.5, 0), LH, (-1, -.3, .8)); feet(M, 5, 3.5, lambda s: (7 * s, 3.5, -1.5 * s), 16)
# ---- 石の兜: T 字の暗い穴の中に琥珀の目
def helm(q):
    if q.face == 'north':
        u = abs(q.x)
        if u < 4.5 and 36.25 <= q.y < 38.25 or u < 1.75 and q.y < 36.25: return glowc(4.9 - .6 * (q.y < 36.9) - .5 * (u > 3.25)) if 1.75 <= u < 3.75 and 36.5 <= q.y < 37.75 else VOID
        if u < 5 and 35.75 <= q.y < 38.75 and u < 5 or u < 2.25 and q.y < 36: return ramp(SG, 3.1 + (rnd(q.i, q.j) - .5) * .5)
    return st(.45, .5, 0.)(q)
C('head', 'helm', (-5.25, 32, -8.25), (5.25, 43, 2.25), helm); C('head', 'helm_t', (-4, 43, -7), (4, 44, 1), st(.6, .4, .1)); C('head', 'ridge', (-1.25, 38.5, -9.25), (1.25, 44.75, -7), st(.1, .1, .6)); C('head', 'ridge_t', (-1.25, 43.75, -7), (1.25, 44.75, 2), st(.4, .1, .4)); C('head', 'nose', (-1, 36.25, -9), (1, 39, -8), st(0, 0, .7)); S('head', 'brow', (1.25, 38.25, -9), (5.75, 39.5, -7), st(.05, .1, .55)); S('head', 'side', (4.75, 32.5, -9), (5.9, 38.5, -5.5), st(.1, .2, .4)); S('head', 'cheek', (2, 31.75, -9), (5.5, 35.75, -8), st(.1, .2, .35)); C('head', 'neck', (-4, 30, -4), (4, 33.5, 4), fu(-.6))
AP_ = [[(4.75, 41, -2.5), (9, 42.5, -2.5), (12.75, 46, -3), (13, 51, -3.5), (11.5, 54.5, -3.5)], [(9.5, 42.75, -2.5), (13, 40.5, -4), (15.5, 41.5, -5)], [(12.5, 45.75, -3), (17, 46.5, -4), (18.25, 50.5, -4.5)], [(10.5, 43.75, -2.75), (9.25, 47, -4.5), (8.75, 49.5, -5)], [(13, 50.25, -3.5), (15.75, 53.25, -4)]]
antlers(M, 'head', 'ant', AP_, [(2.75, 2.5, 2, 1.25), (1.5, 1), (2, 1.25), (1.5, 1), (1.25,)], None, .4)
# ---- 胴: 苔むした胸板と腹筋の板
def plate(l=0.): return shape(st(.42, .7, l), [[(0, 20), (0, 33)]], SG, .5)
C('chest', 'chest_box', (-9.5, 24, -5.5), (9.5, 33, 5), st(.35, .5, -.1)); S('chest', 'pec', (.1, 25.25, -7), (9.25, 32, -5), st(.42, .8, .1), (0, 5, 0), (0, 28, -5.5)); C('chest', 'collar', (-6, 32.25, -5.5), (6, 34, 4.5), st(.8, .6, 0)); C('chest', 'back', (-8.5, 23.5, 4.5), (8.5, 33.5, 7.5), st(.75, .8, 0)); C('chest', 'hump', (-6, 31, 3.5), (6, 35.5, 7), moss_(-.1))
C('chest', 'abs_a', (-6.75, 20.75, -5), (6.75, 24.5, 4), shape(st(.3, .3, -.1), [[(0, 18), (0, 25)], [(3.5, 18), (3.5, 25)]], SG, .4)); C('body', 'abs_b', (-6, 17, -4.5), (6, 21.25, 3.75), shape(st(.25, .2, -.2), [[(0, 16), (0, 22)], [(3.25, 16), (3.25, 22)], [(0, 19), (6, 19.2)]], SG, .4))
C('body', 'pelvis', (-7, 14, -4.25), (7, 18, 4.25), fu(-.3)); C('body', 'belt', (-7.4, 16, -5.1), (7.4, 18.5, 4.9), rivets(tone(LB, (3, 1), 1.4), SG, 7)); C('body', 'buckle', (-3.75, 13.25, -6.75), (3.75, 20.75, -4.75), sun(trim(lambda q: ramp(SG, .2 + .3 * rnd(q.i // 2, q.j // 2)), SG, 1, lift=.5), 0, 17, SUN13, v=4.6))
C('cloth_front', 'flap', (-3.25, 4.5, -5.75), (3.25, 16.5, -5.25), rag(LB, 4.5, 5, 3, .5, .2)); S('cloth_right', 'skirt_f', (1.75, 9, -5.25), (7.5, 17.5, -4.75), vine(9, 4, 4)); S('cloth_right', 'skirt_s', (7, 8.5, -4.75), (7.5, 17.5, 4.5), vine(8.5, 4, 5)); C('cloth_back', 'flap_b', (-6, 6, 4.75), (6, 17.5, 5.25), rag(LB, 6, 5, 6, .5, -.2))
# ---- 肩当て: 石の縁、苔、樹脂の塊、若い枝
R_, O_ = (0, 0, -16), (9, 32, 0); P_ = lambda n, a, z, p: S('right_pauldron', n, a, z, p, R_, O_)
P_('pad', (7.5, 28.5, -5.5), (17, 35, 5.5), st(.6, .8, .05)); P_('pad_rim', (7, 28.25, -6.25), (8.75, 36.25, 6.25), st(.05, .1, .5)); P_('pad_low', (8.75, 26.5, -6), (18, 29, 6), st(.15, .3, .35)); P_('pad_t', (9, 34.75, -4), (15, 36.5, 4), moss_(.1)); P_('pad_v', (17.5, 22, -4.5), (18, 28.5, 4.5), vine(22, 4, 7)); P_('pad_vf', (9.5, 21.5, -5.5), (17.5, 27, -5), vine(21.5, 4, 8))
P_('res_a', (10.5, 35.25, -5.75), (15.5, 37.25, .5), res(.5, .25)); P_('res_b', (11.25, 31.5, -6.1), (13.25, 35.5, -5.25), res(.2, .3)); P_('res_c', (14, 33.5, -6), (15, 35.5, -5.25), res(.3, .3))
for k, (p, q, w) in enumerate((((14.5, 36, 1), (16, 41, 0), 1), ((15.5, 39, .4), (18, 41.5, -.5), .75), ((12, 36, 2.5), (11, 40, 3), .75))): sseg(M, 'right_pauldron', f'twig_{k + 1}', p, q, w, w, lambda q: moss_c(q, .2) if q.j < 3 or rnd(q.i, q.j, 4) > .6 else ramp(AN, 1.5), .2)
# ---- 胸の樹脂の粒
for k, (x, y, w, h) in enumerate(((-4.75, 28.5, 3, 4), (5.75, 30, 1.75, 2), (3.75, 26.5, 1.25, 1.75), (6.25, 25.5, 1, 1.5))): blob(M, 'chest', f'drop_{k + 1}', (x, y, -7.1 + .02 * k), w, h, (0, 5 if x > 0 else -5, 0))
# ---- 腕: 毛皮の二の腕、石の手甲
S('right_arm', 'arm', (9.25, 20.5, -3.5), (16, 31, 3.5), fu(0)); S('right_arm', 'arm_f', (8.9, 19.5, -3.9), (16.4, 24, 3.9), torn(fu(.3), 19.5, 2.5, .5, 4)); S('right_forearm', 'fore', (9.5, 13.5, -3.5), (16, 22.5, 3.5), fu(-.1)); S('right_forearm', 'guard', (13.5, 13, -4.5), (17.75, 23.5, 4.5), st(.35, .6, .15)); S('right_forearm', 'guard_f', (9, 14, -4.75), (15, 21.75, -3.25), st(.3, .5, .25)); S('right_forearm', 'cuff', (8.9, 12.5, -4.25), (17.25, 14.5, 4.25), moss_(-.2)); S('right_forearm', 'hand', (10, 7.75, -3.1), (15.5, 13.25, 3.1), br)
[S('right_forearm', f'finger_{k + 1}', (8.75, 7.25, -3.25 + 2.2 * k), (11.75, 11, -1.25 + 2.2 * k), tone(LB, (2, 2), 2.1 - .3 * (k % 2))) for k in range(3)]; blob(M, 'left_forearm', 'drop_5', (-13, 18.5, -4.8), 2, 2.5); blob(M, 'left_forearm', 'drop_6', (-10.5, 16, -4.78), 1.25, 1.5)
# ---- 脚
S('right_leg', 'thigh', (1.4, 9.5, -3.5), (8.75, 17, 3.5), fu(.1)); S('right_shin', 'shin', (1.25, 3, -3.5), (8.75, 11, 3.5), st(.35, .6, -.1)); S('right_shin', 'knee', (1.75, 8.5, -5.25), (8.25, 13.5, -3), st(.2, .4, .3)); S('right_shin', 'knee_m', (1, 3, -3.9), (9, 5.5, 3.9), vine(3, 1.5, 9)); S('right_foot', 'foot', (1.25, 0, -4), (8.75, 3.75, 4), st(.25, .3, -.1)); [S('right_foot', f'toe_{k + 1}', (1.15 + 2.6 * k, 0, -6.75), (3.5 + 2.6 * k, 3, -3.75), tone(LB, (2, 2), 1.9 - .25 * (k % 2))) for k in range(3)]
# ---- 大灯籠の鎚: +Y が頭、±Z が打面
H = hold(M, 'hammer', 'right_forearm', RH, RH - LH, (0, 1, .25)); A = lambda n, a, z, p, *r: C('hammer', n, H + a, H + z, p, *r); O = H + [0, 15.5, 0]; B_ = lambda n, a, z, p: C('hammer', n, O + a, O + z, p)
A('haft', (-1.1, -28.5, -1.1), (1.1, 11.5, 1.1), grain(LB, .1)); A('ferrule', (-2, 7, -2), (2, 11.25, 2), st(0, 0, .3)); A('butt', (-2.25, -32, -2.25), (2.25, -28, 2.25), sidep(trim(st(0, 0, .1), SG, lift=.6))); A('butt_n', (-1.6, -28.25, -1.6), (1.6, -26.75, 1.6), br); [A(f'wrap_{k + 1}', (-1.3, y, -1.3), (1.3, y + 2, 1.3), wrapp(LR, -.4, 2, .3)) for k, y in enumerate((-3, -21))]
def cage(q):
    """格子窓: 四隅の柱の間に、中の炎が見える"""
    if q.face in ('north', 'south'): return st(0, 0, 0)(q)
    long_i = q.face in ('up', 'down')                                                  # 上下の面は縦が Z、横の面は横が Z
    a, b = (q.j, q.i) if long_i else (q.i, q.j); L, W_ = (q.h, q.w) if long_i else (q.w, q.h); e, f_ = min(a, L - 1 - a), min(b, W_ - 1 - b)
    if e < 2 or f_ < 2: return ramp(SG, 2.4 + (rnd(q.i // 2, q.j // 2, q.n) - .5) * 1.2)
    if (e < 5 and f_ < 5 and (e == 4 or f_ == 4) and not (e == 4 and f_ == 4)) or (e in (2, 3) and f_ in (2, 3)): return ramp(SG, 2.9)
    u = a / L; k = .5 + .5 * math.sin(b * 1.9 + 3 * rnd(b, 7)); return glowc(4.9 - 2.6 * abs(u - .35 - .2 * k) - 1.2 * rnd(b, a // 2, 5)) if rnd(b, a // 3, q.n) > .12 else ramp(RS, 1.4)
B_('lan_core', (-4.25, -4.25, -5), (4.25, 4.25, 5), cage)
for k, (x, y) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1))): B_(f'lan_post{k + 1}', (min(x * 3.5, x * 5), min(y * 3.5, y * 5), -5), (max(x * 3.5, x * 5), max(y * 3.5, y * 5), 5), st(.05, .1, .25))
for s, n in ((1, 'a'), (-1, 'b')):
    for k, (r, z0, z1, l) in enumerate(((5.75, 4.75, 6, .2), (7, 6, 8.5, .1), (5.5, 8.5, 9.75, .35), (1.75, 9.75, 11.5, .5))): B_(f'cap_{n}{k + 1}', (-r, -r, min(z0 * s, z1 * s)), (r, r, max(z0 * s, z1 * s)), sidep(rock(SG, .12 if s > 0 else 0, .3, lift=l + .15, crack=.35)))
B_('lan_knob', (-1.75, 4.5, -1.75), (1.75, 6.25, 1.75), st(0, 0, .4))
import mist_big as Z; Z.keeper_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'keeper', None))
