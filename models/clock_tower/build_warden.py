#!/usr/bin/env python3
"""鐘守 bell_warden: 苔むした石の巨人。肩に回した黒い鎖で銅の大鐘を背負い、両手に丸太の撞木。胸に欠けた太陽の彫り。"""
from clock import *
M = Model('bell_warden', 256, 2, SH, uvh=160); C, S, bone = M.C, M.S, M.bone; st = stone; iron = met(DS, .5, .8)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 23, 0)); bone('chest', 'body', (0, 28, 0)); bone('head', 'chest', (0, 40, -5))
for s, n in side2():
    bone(f'{n}_arm', 'chest', (13.5 * s, 38, 0)); bone(f'{n}_pauldron', 'chest', (11 * s, 39, 0)); bone(f'{n}_forearm', f'{n}_arm', (14.5 * s, 27.5, 0)); bone(f'{n}_leg', 'root', (6 * s, 23, 0)); bone(f'{n}_shin', f'{n}_leg', (6 * s, 13, -.5)); bone(f'{n}_foot', f'{n}_shin', (6 * s, 4, 0))
RH, LH = np.array([18.5, 17, -7]), np.array([-18.5, 17, -7]); limb(M, 'right_arm', 'right_forearm', (14.5, 13.5, 0), RH, (1, -.3, .8)); limb(M, 'left_arm', 'left_forearm', (-14.5, 13.5, 0), LH, (-1, -.3, .8)); feet(M, 6, 4, lambda s: (8.5 * s, 4, -1.5 * s), 14)
# ---- 頭: 眉の下の暗い目の溝、下から突き出す歯
def face(q):
    if q.face == 'north' and 41.5 <= q.y < 44 and abs(q.x) < 4.5:
        if abs(q.x) < 1: return st(0, 0, .2)(q)
        return glowc(4.7 - .7 * (q.y < 42.5) - .6 * (abs(q.x) > 3.5)) if 1.5 <= abs(q.x) < 4 and 42 <= q.y < 43 else VOID
    return st(.28, .35, .05, crack=.35)(q)
C('head', 'skull', (-5, 37, -13), (5, 48, -3), face); C('head', 'brow', (-5.25, 43, -14.25), (5.25, 45, -11), st(.12, .1, -.75)); C('head', 'nose', (-1.1, 40.5, -13.9), (1.1, 44.75, -12.5), st(0, 0, .4)); C('head', 'jaw', (-5.5, 35.5, -14.25), (5.5, 39.5, -4), st(.2, .25, .15)); S('head', 'tusk', (3.25, 39, -14.5), (5.25, 42, -12.75), st(0, 0, 1.2)); C('head', 'tooth', (-1, 39, -14.5), (1, 41, -12.75), st(0, 0, 1.2)); S('head', 'tooth_s', (1.5, 38.9, -14.4), (2.75, 40, -12.75), st(0, 0, 1)); C('head', 'top', (-3.5, 47.5, -11.5), (3.5, 49, -5), st(.6, .5)); C('head', 'neck', (-4, 36, -6), (4, 42, 1), st(0, 0, -.5))
# ---- 胴
C('chest', 'chest_box', (-10.5, 30, -7), (10.5, 41, 6), st(.32, .45, .05, crack=.35)); C('chest', 'emblem', (-4.75, 26.25, -7.9), (4.75, 35.75, -6.5), stamp(trim(st(0, 0, -.7, crack=0), SG, lift=.5), SUN17, 0, 31, halo=False)); C('chest', 'chest_top', (-9, 40.5, -5.5), (9, 43, 6.5), st(.55, .6, .1)); C('chest', 'chest_low', (-9.5, 26.5, -6), (9.5, 30.5, 5), st(.2, .25, .0, crack=.35)); C('chest', 'back', (-8.5, 28.5, 5.5), (8.5, 41.5, 8.5), st(.4, .5, .1)); S('chest', 'pec', (6.75, 34, -7.9), (10.25, 40.25, -6.5), st(.3, .4, .25))
C('body', 'waist', (-7, 23, -4.5), (7, 27, 4.5), st(0, 0, -.45)); C('body', 'pelvis', (-8.5, 20, -5), (8.5, 24, 5), st(.2, .25, .1)); C('body', 'belt', (-8.9, 22.5, -5.4), (8.9, 24.5, 5.4), rivets(met(DS, .8), RC, 6)); C('body', 'loin', (-3, 15.5, -6), (3, 22.75, -4.5), trim(st(.3, .4, .15), DS, sides='b', lift=.3)); C('body', 'loin_b', (-3.5, 15, 4.5), (3.5, 22.5, 6), st(.4, .5)); S('body', 'hip', (7.75, 16.5, -4.25), (10, 23, 4.25), st(.3, .4, .1), (0, 0, 9), (8.5, 23, 0))
# ---- 腕
R_ = (0, 0, -7); O_ = (11, 39, 0)
S('right_pauldron', 'pad', (9.5, 33.5, -6), (19, 43, 6), st(.42, .6, .12, crack=.35), R_, O_); S('right_pauldron', 'pad_t', (10.5, 42.5, -4.5), (17, 44.25, 4.5), st(.7, .3, .1), R_, O_); S('right_pauldron', 'pad_l', (11, 31.75, -5), (18.5, 34, 5), st(.15, .1, -.15), R_, O_)
S('right_arm', 'arm', (10.75, 26.5, -3.25), (17, 38, 3.25), st(.15, .1, -.1)); S('right_forearm', 'elbow', (10.75, 24.5, -3.75), (17.5, 28.5, 3.75), st(.35, .3, .2)); S('right_forearm', 'fore', (9.9, 16.75, -4.75), (18.75, 26, 4.75), st(.3, .4, .05, crack=.35)); S('right_forearm', 'cuff', (9.4, 17.25, -5.25), (19.25, 20, 5.25), rivets(met(DS, 1.1), RC, 7)); S('right_forearm', 'hand', (11, 11.5, -3.75), (17.75, 17, 3.75), st(.05, 0, .1))
for k in range(3): S('right_forearm', f'finger_{k + 1}', (9.75, 10.75, -3.9 + 2.65 * k), (12.75, 15, -1.5 + 2.65 * k), st(0, 0, .35 - .2 * (k % 2)))
# ---- 脚
S('right_leg', 'thigh', (2, 12.5, -4), (9.75, 22.5, 4), st(.25, .3, -.1, crack=.3)); S('right_shin', 'shin', (1.75, 3.5, -4), (10.25, 13.5, 4), st(.28, .35, 0, crack=.3)); S('right_shin', 'knee', (2.5, 10, -6), (9.5, 16, -3), st(.2, .3, .3)); S('right_foot', 'foot', (1.5, 0, -4.5), (10.5, 4.75, 4.5), st(.2, .2, .05)); [S('right_foot', f'toe_{k + 1}', (1.4 + 3.1 * k, 0, -7.5), (4.2 + 3.1 * k, 3.75, -4), st(.12, .2, .3)) for k in range(3)]
# ---- 撞木: +Y が先
def log_(n, m, P, d):
    H = hold(M, n, f'{m}_forearm', P, d, (0, 1, 0)); w = 6; g = lambda nm, a, z, p: C(n, f'{m[0]}{nm}', H + a, H + z, p)
    def bark(q):
        if q.face in ('up', 'down'): r = max(abs(q.x - H[0]), abs(q.z - H[2])) + .35 * min(abs(q.x - H[0]), abs(q.z - H[2])); return ramp(PL, 2.9 if int(r * 1.5) % 2 == 0 else 1.7) if r < 2.9 else ramp(LB, 1.6)
        return grain(LB, .15)(q)
    drum(M, n, f'{m[0]}log', H + [0, 3.5, 0], w, 29, bark, 'y', .2)
    for k, y in enumerate((13, -8.5)): drum(M, n, f'{m[0]}band_{k + 1}', H + [0, y, 0], w + .75, 2.25, rivets(met(DS, 1.1), RC, 6, faces=('north', 'south', 'east', 'west')), 'y', .2)
    b = f'{m}_log_chain'; p = H + [0, 13, -3.5]; bone(b, n, p); upright(M, b); chain1(M, b, b + '_', [p, p - [0, 7.5, 0]], DS, 2, 3.5, .5, .3); return H
HR = log_('log_right', 'right', RH, (.16, .16, -1)); HL = log_('log_left', 'left', LH, (-.16, .16, -1)); twin(M, 'rlog', 'llog'); twin(M, 'rband', 'lband')
# ---- 大鐘 (原点は肩の環の下)
B0 = np.array([0., 62, 11.5]); bone('bell', 'chest', B0, (-24, 0, 0)); B = lambda n, a, z, p, *r: C('bell', n, B0 + a, B0 + z, p, *r); bz = lambda l=0.: met(CO, l + .1, 1.1)
def frieze(q):
    if q.face in ('up', 'down'): return bz()(q)
    P_ = ['########', '#......#', '#.####.#', '#.#..#..'] ; i, j = q.i % 8, q.j
    return ramp(CO, .7) if 0 <= j - (q.h - 4) // 2 < 4 and P_[(j - (q.h - 4) // 2)][i] == '.' else bz(.45)(q)
inner = lambda p: (lambda q: (ramp(CO, .1) if min(edge(q)) > 2 else ramp(CO, 1)) if q.face == 'down' else p(q))
for k, (y0, y1, w, p) in enumerate([(-2, 0, 10.5, bz(.5)), (-7.5, -1.75, 14, bz()), (-10.5, -7.25, 15, frieze), (-17, -10.25, 15.5, bz(-.1)), (-20.25, -16.75, 18, bz(.2)), (-23, -20, 21, bz(.35)), (-24.75, -22.75, 22.75, inner(bz(.6)))]): B(f'bell_{k + 1}', (-w / 2, y0, -w / 2), (w / 2, y1, w / 2), p)
B('ear_a', (-1.25, -.25, -1.5), (1.25, 5, 1.5), bz(.5)); [B(f'ear_{m}', *mm(s, (2.25, -.25, -1.25), (4, 3.25, 1.25)), bz(.2)) for s, m in ((1, 'b'), (-1, 'c'))]; B('ear_t', (-4.25, 2.5, -1), (4.25, 4, 1), bz(.7)); C('bell', 'seal', B0 + [-4.75, -18, 7], B0 + [4.75, -8.5, 8.5], stamp(lambda q: ramp(CO, .5 + .4 * rnd(q.i // 2, q.j // 2, 3)) if 0 < min(edge(q)) else ramp(CO, 3), SUN17, 0, B0[1] - 13.25, ('south',), halo=False))
bone('clapper', 'bell', B0 + [0, -12, 0]); C('clapper', 'clap_rod', B0 + [-.6, -25, -.6], B0 + [.6, -12, .6], iron); ball(M, 'clapper', 'clap', B0 + [0, -24.5, 0], 4, ballp(DS, B0 + [0, -24.5, 0], 4))
# ---- 鎖: 胸に巻いた所と、肩から鐘の環へ張った所
for s, n in side2():
    chain1(M, 'chest', f'cchain_{n[0]}', [(7.5 * s, 44, -2), (7 * s, 43.75, -6.5), (6.5 * s, 41, -8.6), (6 * s, 31, -8.6), (7.5 * s, 27, -7.75), (10.9 * s, 26.5, -3), (10.5 * s, 28, 5)], DS, 2.25, 3.75, .75, .35)
    a = np.array([7.5 * s, 44, -2]); R, t = world(M, 'bell'); e = t + R @ np.array([3.2 * s, 3.2, 0]); e = at_world(M, 'chest', e); d = e - a; b = f'{n}_bell_chain'; bone(b, 'chest', a, euler(basis(d, (0, 0, 1)))); chain1(M, b, b + '_', [a, a + [0, np.linalg.norm(d), 0]], DS, 2.25, 3.75, .75, .35)
import clock_big as Z; Z.warden_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'warden', None))
