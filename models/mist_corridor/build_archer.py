#!/usr/bin/env python3
"""灯火の射手 lamp_archer: 先の曲がった麦わら帽子と灰緑のぼろ布。腰と弓に灯籠をいくつも下げ、弓と矢に火を灯す。胸に欠けた太陽。弓は左手。"""
from mist import *
M = Model('lamp_archer', 128, 2, SH, uvh=96); C, S, bone = M.C, M.S, M.bone; gr = lambda l=0.: clothp(FG, l + .5); lea = tone(LB, (3, 1), 1.3); wrap_ = wrapp(LR, -.4, 3, .4)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 11.5, 0)); bone('chest', 'body', (0, 13.25, 0)); bone('head', 'chest', (0, 19.5, 0)); bone('cloth_front', 'body', (0, 11.5, -2.5)); bone('cloth_back', 'chest', (0, 19.5, 2.75), (-6, 0, 0))
for s, n in side2():
    bone(f'{n}_arm', 'chest', (5 * s, 18.5, 0)); bone(f'{n}_forearm', f'{n}_arm', (5.1 * s, 14.25, 0)); bone(f'{n}_leg', 'root', (2.25 * s, 11.5, 0)); bone(f'{n}_shin', f'{n}_leg', (2.25 * s, 6.5, -.25)); bone(f'{n}_foot', f'{n}_shin', (2.25 * s, 2, 0)); bone(f'cloth_{n}', 'body', (3.25 * s, 11.5, 0), (0, 0, 9 * s))
D = unitv((-.72, -.06, -.69)); GP = np.array([-8, 14.5, -7.25]); RT = GP - D * 7.25
limb(M, 'left_arm', 'left_forearm', (-5.1, 9.25, 0), GP, (-1, -.5, .3)); limb(M, 'right_arm', 'right_forearm', (5.1, 9.25, 0), RT, (1, -.35, .3)); feet(M, 2.25, 2, lambda s: (3.6 * s, 2, -1. * s), 18)
# ---- 頭: 頭巾の中の暗い顔と、麦わら帽子
def face(q):
    if q.face == 'north' and 19.75 <= q.y < 24.5 and abs(q.x) < 2.75 - .5 * (q.y < 20.5):
        u = abs(q.x); lo = 22 + (u - .75) * .35
        if .75 <= u < 2.25 and lo <= q.y < lo + .8: return glowc(4.9)
        if .25 <= u < 2.75 and lo - .5 <= q.y < lo + 1.2: return VOID
        return VOID if q.y > 22 or u > 2 else ramp(RS, .2 + 1. * (q.i % 2) * (q.y < 21.5) + .5 * rnd(q.i, q.j))
    return gr(.3 if q.face != 'north' else .6)(q)
C('head', 'hood', (-3.5, 19.25, -3.25), (3.5, 25, 3.25), face); S('head', 'hood_s', (2.75, 18.75, -4), (4, 24.5, 0), gr(.4)); C('head', 'hood_b', (-3, 18.5, 2.5), (3, 24, 4.25), gr(-.1))
def brim(q):
    if q.face in ('up', 'down'):
        r = math.hypot(q.x, q.z); a = math.degrees(math.atan2(q.x, q.z)) % 360
        return None if r > 7.6 - .9 * rnd(int(a / 7), 3) else ramp(SW, 1.4 + 1.5 * rnd(int(a / 9), int(r), 4) - (.5 if int(r * 1.3) % 3 == 0 else 0) - (1.2 if q.face == 'down' else 0))
    return None if edge(q)[0] < 2 else ramp(SW, .9 + rnd(q.i, q.n))
C('head', 'brim', (-8, 24, -8), (8, 24.5, 8), cut(brim), (2, 0, -3), (0, 24, 0)); fr = lambda y, s: torn(lambda q: ramp(SW, .7 + 1.8 * rnd(q.i, q.n, 3)), y, 1.25, .5, s)
for k, (a, L) in enumerate(((0, 10), (90, 10), (180, 10), (270, 10))): C('head', f'fringe_{k + 1}', (-L / 2, 22.75, -6.75), (L / 2, 24.5, -6.25), fr(22.75, k), (0, a, 0), (0, 24, 0))
hat = lambda l=0.: lambda q: ramp(SW, 1.9 + l + (rnd(q.i // 2, q.j, q.n) - .5) * 1.5 - (.6 if q.j % 3 == 2 and q.face != 'up' else 0))
C('head', 'hat_a', (-4, 24.25, -4), (4, 26.5, 4), hat()); C('head', 'hat_band', (-4.25, 24.25, -4.25), (4.25, 25.25, 4.25), tone(LR, (2, 2), 1)); C('head', 'hat_b', (-3, 26.25, -3), (3, 28.25, 3), hat(.1), (0, 0, -6), (0, 26, 0)); C('head', 'hat_c', (-1.75, 28, -2), (2, 30, 2), hat(.2), (0, 0, -16), (0, 28, 0)); seg(M, 'head', 'hat_d', (.75, 29, 0), (4, 30.75, 0), 2.5, 2.5, hat(.2)); seg(M, 'head', 'hat_e', (3.75, 30.9, 0), (6, 29, 0), 1.5, 1.5, hat(.4))
# ---- 胴: 首巻き、ぼろの上着
C('chest', 'chest_box', (-4, 14.75, -2.4), (4, 19.75, 2.4), gr(.2)); C('chest', 'ribs', (-3.5, 12.5, -2.1), (3.5, 15, 2.1), gr(-.1)); C('chest', 'scarf', (-4.25, 18, -3.5), (4.25, 20, 3), clothp(CL, .5)); C('chest', 'scarf_f', (-3.25, 15.5, -3.75), (3.25, 18.75, -3.25), taper(clothp(CL, .3), 15.5, 18.5, 0, 3.25)); C('chest', 'strap', (-.75, 12, -2.9), (.75, 20, -2.4), lea, (0, 0, 42), (0, 16, -2.6)); medal(M, 'chest', 'sun', (0, 16.5, -3.9), BK)
S('right_arm', 'shoulder', (3.5, 15.5, -2.25), (7, 19.5, 2.25), torn(gr(.3), 15.5, 1.5, .5, 4)); S('right_arm', 'arm', (3.9, 13.5, -1.5), (6.4, 18.5, 1.5), gr(-.4)); S('right_forearm', 'fore', (3.75, 10, -1.6), (6.5, 14.75, 1.6), wrap_); S('right_forearm', 'hand', (3.9, 8, -1.35), (6.35, 10.25, 1.35), tone(LB, (2, 2), .9))
C('body', 'waist', (-3.5, 10, -2), (3.5, 13, 2), gr(-.3)); C('body', 'belt', (-3.9, 11, -2.5), (3.9, 12.5, 2.5), lea); C('body', 'buckle', (-1.25, 10.75, -3), (1.25, 12.75, -2.25), lambda q: ramp(BG, 3) if min(edge(q)) == 0 else ramp(LB, .3))
rg = lambda y, a, s, l=0.: torn(gr(l), y, a, .5, s)
C('cloth_front', 'coat_f', (-2.75, 4, -3), (2.75, 11.75, -2.5), rg(4, 3.5, 1, .2)); S('cloth_right', 'coat_r', (1, 3.5, -2.9), (4, 11.75, -2.4), rg(3.5, 3, 2, 0)); S('cloth_right', 'coat_s', (3.5, 3.5, -2.4), (4, 11.75, 2.5), rg(3.5, 3, 3, -.1))
hole = lambda p: cut(lambda q: None if q.face in ('north', 'south') and q.y < 12 and rnd(q.i // 2, q.j // 3, 7) > .95 else p(q)); C('cloth_back', 'cloak', (-5.75, 2.5, 3), (5.75, 19.5, 3.5), hole(rg(2.5, 5, 8, .1))); C('chest', 'cloak_t', (-5.5, 17.5, 1.75), (5.5, 20, 4), gr(.3)); S('cloth_back', 'cloak_s', (5.5, 4.5, .5), (6, 18.5, 3.5), rg(4.5, 5, 9, -.1))
# ---- 脚
S('right_leg', 'thigh', (.7, 6, -1.75), (3.85, 11.5, 1.75), tone(FG, (1, 3), .9)); S('right_shin', 'shin', (.85, 1.75, -1.7), (3.65, 6.75, 1.6), wrapp(LB, -.8, 3, .5, 2)); S('right_foot', 'foot', (.7, 0, -3.5), (3.8, 2.25, 1.75), tone(LB, (2, 2), 1.1))
# ---- 矢筒
bone('quiver', 'body', (4.5, 11, 1.5), (0, 0, 0)); r = (24, 0, -24); o = (4.75, 10, 1.75); C('quiver', 'q_box', (3.5, 6, .5), (6, 12, 3), tone(LR, (2, 2), 1.1), r, o); C('quiver', 'q_rim', (3.25, 11, .25), (6.25, 12.25, 3.25), brz(.1), r, o)
for k, (x, z, h) in enumerate(((3.75, 1, 15.5), (5, .75, 16.25), (4.5, 2, 15.75))): C('quiver', f'q_f{k + 1}', (x, 12, z), (x + .5, h, z + .5), lambda q: ramp(BN, 3.2 - q.j % 2) if q.j < 5 else ramp(WD_, 2), r, o)
# ---- 腰の灯籠
for k, p in enumerate(((5.25, 11, -3.75), (2.4, 10.5, -4.25), (-2.4, 10.25, -4.25), (-5.5, 11, -3.25))): bone(f'lamp_{k + 1}', 'body', p); lamp(M, f'lamp_{k + 1}', f'lp{k + 1}', p, 1.)
bone('lamp_5', 'head', (-6.5, 24, -1.5)); lamp(M, 'lamp_5', 'lp5', (-6.5, 24, -1.5), .66)
# ---- 弓: 左手。ローカル +Y が上、-Z が矢の向き
H = at_world(M, 'left_forearm', GP); H = np.array([round(float(v) * 4) / 4 for v in H]); R, _ = world(M, 'left_forearm'); bone('bow', 'left_forearm', fl(H), euler(R.T @ basis((-.1, 1, .05), -D))); B = lambda n, a, z, p, b='bow', *r: C(b, n, H + a, H + z, p, *r)
B('grip', (-.6, -2, -.6), (.6, 2, .6), wrapp(LB, -.6, 2, .5)); TP = {}
for s, n in side2()[:0] or ((1, 'top'), (-1, 'low')):
    L = lambda y, z: H + [0, y * s, z]; bone(f'limb_{n}', 'bow', fl(L(2, 0))); lb = f'limb_{n}'; P = [L(1.5, 0), L(4.5, -.75), L(8, .5), L(11, 3.25), L(13, 3.5), L(14, 1.75)]; B(f'{n}_ring', (-.9, min(1.75 * s, 2.75 * s), -.9), (.9, max(1.75 * s, 2.75 * s), .9), brz(.5))
    for k, w in enumerate((1.5, 1.5, 1.25, 1, .75)): seg(M, lb, f'{n}_{k + 1}', P[k], P[k + 1], w, w, grain(WD_, -.2 if k < 3 else .3), (1, 0, 0), .3)
    TP[n] = P[3] + [0, 0, .5]
N0 = H + [0, 0, 7.25]
for n in TP: d = N0 - TP[n]; L_ = round(float(np.linalg.norm(d)) * 2) / 2; bone(f'string_{n}', f'limb_{n}', fl(TP[n]), aim(-d, 0)); o_ = np.array(M.bones[f'string_{n}']['origin']); C(f'string_{n}', f'string_{n}', o_ - [.15, L_, .15], o_ + [.15, 0, .15], lambda q: glowc(4.3 + .6 * (q.j % 3 == 0)))
bone('arrow', 'bow', fl(N0)); A = lambda n, a, z, p, b='arrow': C(b, n, N0 + a, N0 + z, p); A('shaft', (-.25, -.25, -10.5), (.25, .25, .5), lambda q: glowc(4.2 + rnd(q.i, q.j) - 1.6 * (q.face == 'down'))); A('fletch_a', (-1, -.1, -2.75), (1, .1, -.25), lambda q: ramp(BN, 3.2 - q.j % 2))
A('head_1', (-.25, -1, -11.5), (.25, 1, -10.5), amber(4.8, 4)); bone('flame_arrow', 'arrow', fl(N0 + [0, 0, -10.5])); Z_ = np.array(M.bones['flame_arrow']['origin']); upright(M, 'flame_arrow'); ember.fire(M, 'flame_arrow', 'faf', fl(Z_), 3, 4, 3, .5, None, 0)
q = H + [0, 4.5, -.75]; bone('flame_bow', 'limb_top', fl(q)); upright(M, 'flame_bow'); ember.fire(M, 'flame_bow', 'fbf', fl(q), 3, 5, 5, .5, None, 0)
for k, (b, p) in enumerate((('limb_top', H + [0, 8.5, .25]), ('limb_low', H + [0, -4.5, -1.5]), ('limb_low', H + [0, -9.5, 1.5]))): n = f'lamp_{k + 6}'; bone(n, b, fl(p)); upright(M, n); lamp(M, n, f'lp{k + 6}', fl(p), (.66, 1., .66)[k])
import mist_small as Z; Z.archer_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'archer', None))
