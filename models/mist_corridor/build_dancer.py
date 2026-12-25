#!/usr/bin/env python3
"""霧の剣舞者 mist_dancer: 銀白の狐の面、金茶の上着に白い袖、赤橙の帯。両手に細剣。胸に欠けた太陽。足元に橙の霧。"""
from mist import *
M = Model('mist_dancer', 128, 2, SH, uvh=96); C, S, bone = M.C, M.S, M.bone; fx = lambda l=0.: met(FX_, l, .7); ct = lambda l=0.: clothp(MC, l); wh = lambda l=0.: clothp(SL, l + .9); lea = tone(LB, (2, 2), 1.5)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 11.5, 0)); bone('chest', 'body', (0, 13.25, 0)); bone('head', 'chest', (0, 19.75, 0)); bone('cloth_front', 'body', (0, 11.75, -2.4)); bone('cloth_back', 'body', (0, 11.75, 2.25), (-8, 0, 0))
for s, n in side2():
    bone(f'{n}_arm', 'chest', (5 * s, 18.5, 0)); bone(f'{n}_pauldron', 'chest', (4 * s, 19.25, 0)); bone(f'{n}_forearm', f'{n}_arm', (5.1 * s, 14.25, 0)); bone(f'{n}_leg', 'root', (2.25 * s, 11.5, 0)); bone(f'{n}_shin', f'{n}_leg', (2.25 * s, 6.5, -.25)); bone(f'{n}_foot', f'{n}_shin', (2.25 * s, 2, 0)); bone(f'cloth_{n}', 'body', (3.25 * s, 11.75, .5), (0, 0, 12 * s))
RH, LH = np.array([11.5, 15, -2.75]), np.array([-7.5, 11, -5.25]); limb(M, 'right_arm', 'right_forearm', (5.1, 9.25, 0), RH, (.6, -1, .5)); limb(M, 'left_arm', 'left_forearm', (-5.1, 9.25, 0), LH, (-1, -.4, .8)); feet(M, 2.25, 2, lambda s: (3.4 * s, 2, -1.1 * s), 16)
# ---- 狐の面
MARK = [[(0, 25.5), (.75, 24.75), (0, 24)], [(1.75, 25.25), (2.75, 25.25), (2.75, 24.75)]]
def face(q):
    if q.face == 'north':
        u = abs(q.x); lo = 21.75 + (u - 1.25) * .5
        if 1.25 <= u < 3. and lo <= q.y < lo + .75: return glowc(4.9 if 1.5 <= u < 2.5 else 3.7)
        if .75 <= u < 3.5 and lo - .5 <= q.y < lo + 1.3: return ramp(RU, .1)
    return shape(fx(.35), MARK, FX_, .7)(q)
C('head', 'skull', (-3.5, 20.25, -3), (3.5, 25.75, 3), face); C('head', 'crown', (-2.5, 25.5, -2.5), (2.5, 26.25, 2.5), fx(.5)); C('head', 'nape', (-3, 18.5, 1.5), (3, 23.5, 4), torn(clothp(FX_, -.4), 18.5, 1.5, .5, 3))
C('head', 'snout_a', (-1.75, 19.5, -5), (1.75, 21.25, -2), fx(.4)); C('head', 'snout_b', (-1.25, 19.25, -7.25), (1.25, 20.75, -4.75), fx(.7)); C('head', 'snout_t', (-.75, 20.5, -6.5), (.75, 22.5, -2.75), fx(.8), (-18, 0, 0), (0, 21.5, -3)); C('head', 'nose', (-.75, 20.25, -7.75), (.75, 21.25, -6.75), met(OB, .4))
S('head', 'cheek', (2.25, 19.25, -3.5), (3.75, 21.25, 0), fx(.1), (0, 0, -24), (3, 21, -2)); S('head', 'tuft', (3.75, 18.5, -2.5), (4.25, 22.5, 1.5), torn(clothp(FX_, -.2), 18.5, 2.5, .5, 5), (0, 0, 22), (4, 22.5, 0))
def ear(q): return ramp(AN, .5 + .8 * rnd(q.i, q.j // 2)) if q.face == 'north' and 0 < q.i < q.w - 1 and (q.h > 3 or q.w > 3) else fx(.3)(q)
for k, (x0, x1, y0, y1, d) in enumerate(((-2.25, 1.75, -.5, 1.5, 1), (-1.5, 1.25, 1.5, 3, .75), (-.75, .5, 3, 4.5, .5))): S('head', f'ear_{k + 1}', (2.25 + x0, 25.25 + y0, -.75 - d), (2.25 + x1, 25.25 + y1, -.75 + d), ear, (0, -10, -8), (2.25, 25.25, -.75))
def fea(q): return ramp(SL, 3) if q.face == 'up' else None if q.face == 'down' or q.w <= 1 else ramp(SL, (.9 if q.i == q.w // 2 and q.w > 2 else 2.7 if (q.i + q.j) % 3 else 1.7) + (rnd(q.i, q.j // 2, q.n) - .5) * .8)
for k, (x, y, z, d, L, w) in enumerate([(3.25, 24, .75, (.7, 1, .3), 7.5, 2), (3.25, 23, 1, (1, .75, .4), 6, 2), (3.25, 22, 1.25, (1, .25, .5), 4.5, 1.5)]):
    for m, (kw, a, b) in enumerate(((1, -.5, L * .7), (.5, L * .68, L))): v = max(.5, round(w * kw * 2) / 2); C('head', f'fea_{k + 1}{"ab"[m]}', (x - v / 2, round((y + a) * 2) / 2, z - .25), (x + v / 2, round((y + b) * 2) / 2, z + .25), cut(fea), euler(basis(d, (-.1, .1, -1))), (x, y, z))
# ---- 胴: 襟飾り、胴着、羽毛の肩掛け
vest = shape(ct(.2), [[(1.5, 13), (1.5, 20)], [(3, 13), (2.6, 20)]], BG, 2.6)
C('chest', 'chest_box', (-3.75, 15, -2.25), (3.75, 19.75, 2.25), vest); C('chest', 'ribs', (-3.25, 12.75, -2), (3.25, 15.25, 2), vest); C('chest', 'neck', (-1.75, 19, -1.75), (1.75, 20.5, 1.75), lambda q: ramp(AN, .3)); C('chest', 'back', (-2.75, 14, 2), (2.75, 19, 2.75), fili(ct(0), k=.3))
frill = lambda y, s: torn(lambda q: ramp(SL, (3.4 if q.i % 3 == 0 else 2.2 if q.i % 3 == 1 else 1.1) + (rnd(q.i, q.j // 2) - .5) * .5), y, 1, .5, s)
C('chest', 'crav_a', (-2.25, 17.5, -3.5), (2.25, 20, -2.5), frill(17.5, 1)); C('chest', 'crav_b', (-1.5, 16.25, -3.25), (1.5, 17.75, -2.75), frill(16.25, 2)); medal(M, 'chest', 'sun', (0, 14.75, -2.55), BG)
FE = [(56, 42, 34), (86, 66, 52), (118, 94, 74), (150, 124, 100)]
S('right_pauldron', 'mant', (2.5, 18.25, -2.75), (6.25, 20.25, 2.75), hem_(fili(ct(.3), k=.35), sides='b', v=3), (0, 0, -20), (3, 20, 0)); S('right_pauldron', 'fea_s', (4.25, 16, -2.5), (6.75, 18.5, 2.5), torn(lambda q: ramp(FE, .5 + 2.2 * rnd(q.i // 2, q.n, 3) + (rnd(q.i, q.j) - .5) - .6 * (q.i % 2)), 16, 1.5, .5, 4), (0, 0, -20), (3, 20, 0)); C('chest', 'col_b', (-3, 19, .75), (3, 21.5, 3.25), hem_(ct(-.2), sides='st'))
C('body', 'waist', (-3, 11, -1.9), (3, 13.25, 1.9), ct(-.3)); C('body', 'belt', (-3.5, 11, -2.25), (3.5, 12.5, 2.25), lea); C('body', 'buckle', (-1, 10.75, -2.75), (1, 12.75, -2), lambda q: ramp(SI, 3) if min(edge(q)) == 0 else ramp(LB, .3)); C('body', 'sash', (-3.6, 12.25, -2.35), (3.6, 13, 2.35), clothp(RB, .2))
# ---- 裾の分かれた長い上着
S('cloth_right', 'tip', (.75, 7.25, -3), (3.75, 11.75, -2.5), taper(fili(ct(.3), k=.2), 7.25, 10, 2.25, 1.5, BG), (0, 0, -8), (2.25, 11.75, -2.7)); S('cloth_right', 'coat_s', (3.5, 3, -2.25), (4, 12, 3.25), hem_(ct(0), sides='sb')); S('cloth_right', 'coat_l', (3.45, 3, -2.75), (5.95, 7.5, -2.25), taper(ct(.1), 3, 7.5, 3.45, 2.5, BG))
def tail_(q): return None if q.face in ('north', 'south') and abs(q.x) < .5 + .16 * max(0, 9 - q.y) else (lambda p: ramp(BG, 2.7) if q.face in ('north', 'south') and abs(q.x) < 1 + .16 * max(0, 9 - q.y) and q.y < 9.5 else p)(hem_(ct(-.1))(q))
C('cloth_back', 'coat_b', (-4, 2, 2.5), (4, 12, 3), cut(tail_))
bone('scabbard', 'body', (-4, 11.5, .5), (0, 0, 0)); seg(M, 'scabbard', 'scab', (-4.6, 12, -.5), (-6.5, 4.5, 6.5), 1.25, 1, lea, (1, 0, 0)); seg(M, 'scabbard', 'scab_t', (-6.3, 5.2, 5.9), (-6.7, 3.7, 7.2), 1.5, 1.25, brz(.4), (1, 0, 0), .1)
# ---- 白いふくらんだ袖、革の手袋なしの白手袋
S('right_arm', 'arm', (3.75, 14.5, -1.75), (6.75, 18.5, 1.75), wh(-.1)); S('right_arm', 'puff', (3.5, 13.75, -2.1), (7.25, 16, 2.1), wh(.1)); S('right_forearm', 'fore', (3.75, 11.5, -1.9), (7, 14.75, 1.9), wh(.2)); S('right_forearm', 'cuff', (3.5, 10.5, -2.1), (7.25, 11.75, 2.1), lambda q: ramp(SL, 3.6 if (q.i + q.j) % 3 else 1.3) if q.face not in ('up', 'down') else ramp(SL, 1.5)); S('right_forearm', 'hand', (4, 8, -1.3), (6.35, 10.75, 1.3), fx(.7))
# ---- 脚: 革の長靴
S('right_leg', 'thigh', (.7, 6, -1.75), (3.85, 11.5, 1.75), tone(MC, (1, 3), 1.1)); S('right_shin', 'boot', (.9, 1.75, -1.6), (3.6, 6.75, 1.6), tone(LR, (2, 2), 1.2)); S('right_shin', 'fold', (.55, 5.25, -2), (3.95, 7.25, 2), hem_(tone(LR, (2, 2), 1.9), LR, 1, 'b', .4)); S('right_foot', 'foot', (.75, 0, -3.25), (3.75, 2.25, 1.7), tone(LR, (2, 2), 1.4)); S('right_foot', 'toe', (1, 0, -4), (3.5, 1.5, -3), tone(LR, (2, 2), 1.7))
# ---- 細剣: +Y が先
def rapier(nm, t, H):
    A = lambda n, a, z, p, *q: C(nm, f'{t}_{n}', H + a, H + z, p, *q); st = met(SI, .2)
    bl = lambda q: ramp(SI, 3.8 if q.i == 0 else 1.7 if q.w > 1 else 3) if q.face in ('north', 'south') else ramp(SI, 2.4)
    A('grip', (-.5, -1.75, -.5), (.5, 1.5, .5), lambda q: ramp(LB, .8 if (q.i + q.j) % 3 == 0 else 1.8)); A('pom', (-.75, -2.75, -.75), (.75, -1.5, .75), st); A('cup', (-1.5, 1.5, -1.5), (1.5, 2.25, 1.5), lambda q: ramp(SI, .6 if min(edge(q)) == 1 else 2.8) if q.face in ('up', 'down') else st(q)); A('quil', (-2.75, .9, -.25), (2.75, 1.4, .25), st)
    for k, (p, q) in enumerate((((0, 1.4, 1.4), (0, -.4, 2.1)), ((0, -.3, 2.1), (0, -2.1, .7)))): seg(M, nm, f'{t}_bow{k + 1}', H + p, H + q, .5, .5, st, (1, 0, 0), .15)
    A('blade', (-.5, 2.25, -.25), (.5, 11.5, .25), bl); A('blade_t', (-.25, 11.5, -.22), (.25, 14, .22), bl)
H = hold(M, 'sword_right', 'right_forearm', RH, (.72, -.52, -.46), (-.3, .35, .9)); rapier('sword_right', 'r', H); G = hold(M, 'sword_left', 'left_forearm', LH, (.5, -.4, -.77), (.5, .3, .8)); rapier('sword_left', 'l', G); twin(M, 'r_', 'l_')
# ---- 帯と霧
ribbon(M, 'rib_a', 'body', (3.25, 12.5, 1.5), (1, .15, .55), 11, 1.5, (.1, .5, -1), RB, (.2, .7, .3)); ribbon(M, 'rib_b', 'body', (-3.25, 12.5, 1.5), (-1, .3, .6), 11, 1.5, (.1, .5, -1), RB, (-.2, .6, .2)); ribbon(M, 'rib_d', 'chest', (-2.5, 18.5, 2.75), (-.8, .3, .9), 9, 1.5, (.1, .5, -1), RB, (-.4, .5, .3))
bone('mist_1', 'root', (0, 2.5, 0)); swirl(M, 'mist_1', 'mi_a', (0, 0, 0), (9.5, 5), (5.5, 1.5), (95, 300), 4, 3); bone('mist_2', 'root', (0, 2.5, 0)); swirl(M, 'mist_2', 'mi_b', (0, 0, 0), (9.5, 6), (4.5, 1.25), (-85, 60), 3, 2.5)
import mist_small as Z; Z.dancer_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'dancer', None))
