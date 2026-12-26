#!/usr/bin/env python3
"""牢番長 gaol_captain: 落とし格子の面の兜に、鉄杭を扇に並べた飾り。丈の長い藍の外套、右肩から胸へ太い鎖を巻き、先に鉤付きの枷。右手に鍵の歯の形をした斧槍、左手に魂の灯り籠。"""
from gaol import *
M = Model('gaol_captain', 256, 2, SH, uvh=160); C, S, bone = M.C, M.S, M.bone; ct = lambda l=0., k=5.: fold(CO_, l, k); pl = lambda l=0., **k: plate(NV_, l, **k)
base(M, (0, 20, 0), (0, 25, 0), (0, 36, -.75), (8.25, 33.5, 0), (9.25, 25.5, 0), (3.6, 20, 0), (3.6, 11, -.4), (3.6, 3, 0), (8, 34.5, 0))
for n, z, r in (('front', -4.5, -3), ('back', 4.25, 5)): bone(f'cloth_{n}', 'body', (0, 21, z), (r, 0, 0))
for s, n in side2(): bone(f'cloth_{n}', 'body', (6 * s, 21, 0), (0, 0, 7 * s)); bone(f'tail_{n}', 'body', (3.6 * s, 21, 3.75), (6, 0, 4 * s))
RH, LH = np.array([13.5, 23, -9]), np.array([-11.5, 24.5, -9.5]); limb(M, 'right_arm', 'right_forearm', (9.75, 16, 0), RH, (1, -.4, .8)); limb(M, 'left_arm', 'left_forearm', (-9.75, 16, 0), LH, (-1, -.6, .5)); feet(M, 3.6, 3, lambda s: (4.8 * s, 3, -1.2 * s), 14)
# ---- 兜: 落とし格子の面。格子の先はとがった杭
def inner(q): return glowc(4.7 - .36 * math.hypot(q.x * .9, q.y - 40.3) + (noise(q, 2.6, 4) - .5) * 1.8) if q.face == 'north' and 36.75 <= q.y < 43 and abs(q.x) < 3.25 else gild(pl(.15), 1, 'bs')(q)
C('head', 'helm', (-4.25, 36.25, -4.75), (4.25, 44, 3.75), inner); C('head', 'helm_t', (-3.75, 43.75, -4.25), (3.75, 45.25, 3.25), pl(.5)); C('head', 'nape', (-4.75, 35.25, .5), (4.75, 39.5, 4.75), gild(pl(0), 1, 'b'), (-10, 0, 0), (0, 39, 3))
def portc(q):
    if flat_(q): return irn(.8)(q)
    x = q.i if q.face == 'north' else q.w - 1 - q.i; y = q.h - 1 - q.j; c = x % 3; col = x // 3
    if c != 2 and y >= (0 if c == 0 and col % 2 == 0 else 1.5): return ramp(IRN, 5 - 1.8 * c - .7 * q.j / q.h) if y > 2 or c == 0 else ramp(IRN, 5.6)
    return ramp(IRN, 3.2) if q.j in (0, 4, 5, 10) and y > 2 else None
C('head', 'gate', (-3.5, 35.5, -5.75), (3.5, 43, -5.25), cut(portc)); C('head', 'lintel', (-4.75, 42.25, -6.25), (4.75, 44, -4), au(.1)); S('head', 'jamb', (3.4, 35.75, -6), (4.9, 42.5, -4), irn(.9, True)); C('head', 'key_st', (-1.1, 41.75, -6.9), (1.1, 44.75, -5.75), jewel_())
for k in range(7):
    a = -54 + 18 * k; L = 6.5 - .28 * abs(k - 3) ** 1.4; C('head', f'stake_{k + 1}', (-.6, 44.2, -.35 - .02 * (k % 2)), (.6, 44.2 + L, .85 + .02 * (k % 2)), lambda q: au(.3, 0)(q) if q.j < 4 and not flat_(q) else irn(1.)(q), (0, 0, a), (0, 42.5, .25)); share(M, ('stk', round(L, 1)))
C('head', 'crest', (-3.25, 44.75, -.75), (3.25, 46.5, 1.25), au(0)); S('head', 'crest_s', (2.5, 42.75, -.7), (5, 44.75, 1.2), au(-.1), (0, 0, -38), (3.5, 44, 0))
# ---- 胴: 立ち襟の外套の上に胸甲
C('chest', 'coat', (-6.75, 24.5, -3.75), (6.75, 35, 3.75), ct()); C('chest', 'breast', (-6, 26.5, -5), (6, 34.25, -3.25), hole(gild(pl(.25), 1), 0, 31, 5)); C('chest', 'breast_l', (-4.75, 24.25, -4.75), (4.75, 27, -3.25), gild(pl(-.1), 1, 'b')); C('chest', 'back', (-6, 26, 3.25), (6, 34.5, 4.75), gild(pl(0), 1)); C('chest', 'neck', (-3.75, 34.5, -3), (3.75, 36.5, 3), fold(VT, -.7))
for s, n in side2(): C('chest', f'collar_{n[0]}', *mm(s, (3.6, 34, -4.25), (5.1, 39.25, 3.75)), lambda q: au(.2)(q) if q.j < 2 and not flat_(q) else fold(VT, -.2, 4)(q), (0, 0, -14 * s), (4.2 * s, 34, 0))
twin(M, 'collar_r', 'collar_l'); C('chest', 'collar_b', (-4.75, 34, 3), (4.75, 39.75, 4.5), lambda q: au(.2)(q) if q.j < 2 and not flat_(q) else fold(VT, -.2, 4)(q), (-12, 0, 0), (0, 34, 3.5))
C('body', 'waist', (-5.75, 19, -3.4), (5.75, 25, 3.4), ct(-.2)); C('body', 'belt', (-6.75, 21, -4.4), (6.75, 23.25, 4.4), strap(.4)); C('body', 'buckle', (-2.25, 20, -5.5), (2.25, 24.25, -4.25), jewel_()); q = hang(M, 'keys', 'body', (-6, 21.5, -4.5)); keyring(M, 'keys', 'key', q)
for n, a in (('a', 15.5), ('b', 12.5)): S('body', f'tasset_{n}', (3.1, a, -5.4 + .3 * (n == 'b')), (7, a + 5.5, -4.2 + .3 * (n == 'b')), gild(pl(.1 if n == 'a' else -.2), 1, 'bs'), (4, 0, 6), (5, 21, -4.5))
C('cloth_front', 'tab', (-3, 8, -4.75), (3, 21, -4.25), mark(rags(fold(VT, .3, 4), 8, 2.5, 3, .5, AU), KEYA[::1], 0, 16.5, AU, 4.6)); M.cubes[-1]['paint'].cut = True
S('tail_right', 'tail', (.5, 4, 3.5), (7.25, 21.5, 4), rags(ct(.4), 4, 2.5, 5, .5, VT)); S('tail_right', 'tail_in', (.75, 6.5, 3), (6.5, 21, 3.5), rags(fold(VT, -.6), 6.5, 2.5, 6, .5)); S('cloth_right', 'side', (5.75, 5.5, -3.5), (6.25, 21.5, 4), rags(ct(.2), 5.5, 2.5, 8, .5, VT))
# ---- 肩: 左は重ね板の肩当て、右は鎖の巻き束。左の背に片掛けの布
R_, O_ = (0, 0, 10), (-8, 34.5, 0)
for k, (a, z, l) in enumerate((((-14, 31.5, -4), (-6.25, 36.5, 4), .3), ((-14.75, 29.25, -3.6), (-8, 32.5, 3.6), .1), ((-15, 27.25, -3.2), (-9.5, 30, 3.2), -.1))): C('left_pauldron', f'lame_{k + 1}', a, z, gild(pl(l), 1, 'b'), R_, O_)
C('left_pauldron', 'lp_ridge', (-12.5, 36.25, -1), (-8, 38.5, 1), au(.1), R_, O_); C('right_pauldron', 'rp', (6.25, 31, -3.75), (13, 35.5, 3.75), gild(irn(.3, True), 1, 'b'), (0, 0, -8), (8, 34.5, 0))
for k in range(3):
    x = 7.6 + 1.9 * k; y = 36.1 - .35 * k; links(M, 'right_pauldron', f'coil{k + 1}_', [(x, y - 6.5, -4.6), (x, y - .5, -4.6), (x, y + .3, 0), (x, y - .5, 4.6), (x, y - 6.5, 4.6)], 2.25, 4.25, .5)
links(M, 'chest', 'sash_', [(7.25, 35.4, -5.4), (2, 29.5, -6), (-6.75, 24.5, -5.4)], 2.5, 4.25, .5); links(M, 'chest', 'sashb_', [(7.25, 35, 5.4), (0, 29.5, 5.6), (-6.75, 24.5, 5.2)], 2.5, 4.25, .5)
q = hang(M, 'hook', 'chest', (-6.9, 24.5, -4.6)); links(M, 'hook', 'hk_c', [q, q - [0, 5, 0]], 2, 3.75); trinket(M, 'hook', 'hk_o', q - [0, 4.5, 0], circ(11, 2.4, (100, 150)), IRN, (0, 30, 0), 1.2, t=1)
bone('cape_1', 'chest', (-6.5, 34.5, 4.75), (8, 0, -5)); C('cape_1', 'cp_a', (-12, 21.5, 4.75), (-1.5, 34.75, 5.25), cut(lambda q: None if q.face == 'down' else fold(VT, .3, 5, seed=1)(q))); bone('cape_2', 'cape_1', (-6.5, 21.75, 5), (3, 0, 0)); C('cape_2', 'cp_b', (-12, 7.5, 4.75), (-1.5, 21.75, 5.25), rags(fold(VT, .1, 5, seed=1), 7.5, 4, 9, .5, AU))
# ---- 腕
S('right_arm', 'arm', (6.75, 24.5, -2.5), (11.5, 34, 2.5), ct(.3, 4)); S('right_arm', 'elbow', (6.6, 23.75, -3.1), (12, 27, 2.75), gild(pl(.4, rv=False), 1, 'tb')); S('right_forearm', 'fore', (7.1, 17.5, -2.4), (12.1, 25.5, 2.4), ct(-.1, 4)); S('right_forearm', 'vambrace', (6.75, 18.25, -2.9), (12.5, 23.25, 2.9), gild(pl(.2), 1, 'tb')); S('right_forearm', 'cuff', (6.5, 17.5, -3.2), (12.75, 18.75, 3.2), irn(1.)); S('right_forearm', 'hand', (7.4, 14, -2.2), (12, 17.75, 2.2), irn(-.1)); S('right_forearm', 'knuckle', (7.2, 14.75, -2.8), (12.2, 16.25, -1.75), au(0))
# ---- 脚: 高い鉄靴
S('right_leg', 'thigh', (.9, 10.5, -2.75), (6.3, 20.5, 2.75), ct(-.4, 4)); S('right_shin', 'shin', (1.1, 2.75, -2.6), (6.1, 11.5, 2.4), strap(-.3)); S('right_shin', 'greave', (.9, 3.25, -3.5), (6.3, 11, -1.75), gild(pl(.3), 1)); S('right_shin', 'knee', (1.25, 9.75, -4.6), (5.9, 13.5, -2.5), gild(irn(.6), 1, 'tb')); S('right_shin', 'kspk', (3, 11, -6), (4.2, 12.25, -4.25), irn(1.6)); S('right_foot', 'boot', (.9, 0, -3), (6.3, 3.5, 3), irn(-.2)); S('right_foot', 'toe', (1.2, 0, -6), (6, 2.5, -2.75), pl(.3)); S('right_foot', 'toe_c', (2.4, 0, -7.25), (4.8, 1.5, -5.75), au(0))
# ---- 斧槍: +Y が先、+X が刃。刃は鍵の歯のように欠きがある
H = hold(M, 'halberd', 'right_forearm', RH, (.03, 1, .05), (0, 0, 1)); A = lambda n, a, z, p, *r: C('halberd', n, H + a, H + z, p, *r)
A('hb_pole', (-.75, -22, -.75), (.75, 26, .75), lambda q: ramp(AU, 3.6) if q.j % 26 in (0, 1) and not flat_(q) else grain([(24, 18, 30), (40, 30, 44), (60, 46, 62), (84, 66, 82)], .4)(q)); A('hb_butt', (-1.1, -23, -1.1), (1.1, -20.5, 1.1), irn(1.)); A('hb_grip', (-1, -4.5, -1), (1, 4, 1), strap(.3, stud=4)); A('hb_sock', (-1.4, 17.5, -1.4), (1.4, 28, 1.4), gild(irn(.5), 1, 'tb')); A('hb_gem', (-1.75, 21, -1.75), (1.75, 24.5, 1.75), jewel_())
eb = lambda q: ramp(IRN, 6) if q.face == 'east' else (irn(1.2)(q) if q.face not in ('north', 'south') else ramp(IRN, 5.4 - 2.6 * min(1, (H[0] + 11 - q.x) / 5) + (rnd(q.i, q.j // 3, 5) - .5) * .7))
for k, (y0, y1, x0, x1, t) in enumerate(((25, 27.5, 1.2, 6.5, 1.), (22.75, 25.2, 1.2, 9, 1.1), (20.25, 22.9, 1.2, 6.75, 1.3), (17.5, 20.4, 1.2, 9.5, 1.1), (15, 17.6, 3.5, 7.5, 1.))): A(f'hb_bl{k + 1}', (x0, y0, -t / 2), (x1, y1, t / 2), gild(irn(.6), 1, 'tb', gap=.1) if k == 2 else eb)
A('hb_edge', (8.25, 17, -.4), (10.75, 26.5, .4), eb); A('hb_edge2', (6.75, 14.25, -.35), (9.25, 17.5, .35), eb, (0, 0, -24), fl(H + [8.5, 17.25, 0])); A('hb_edge3', (6.5, 26.25, -.35), (9, 29.25, .35), eb, (0, 0, 28), fl(H + [8.5, 26.5, 0]))
for k, (x0, x1, w) in enumerate(((-4.5, -1.2, 2.2), (-7, -4.25, 1.4))): A(f'hb_hook{k + 1}', (x0, 21.5 - k * .9, -.5), (x1, 21.5 + w - k * .9, .5), irn(1.2))
A('hb_hook3', (-7.25, 17.75, -.45), (-6, 21.5, .45), irn(1.6)); [A(f'hb_sp{k + 1}', (-w / 2, y0, -w / 2 * .7), (w / 2, y1, w / 2 * .7), irn(1.4 + .2 * k)) for k, (y0, y1, w) in enumerate(((27.75, 32, 2), (32, 36, 1.25), (36, 38.5, .5)))]
bone('tassel', 'halberd', H + [0, 17.25, 0]); C('tassel', 'tas', H + [-1.75, 11.5, -1.75], H + [1.75, 17.5, 1.75], rags(fold(VT, .6, 2.5), H[1] + 11.5, 3, 5, .5))
# ---- 左手の灯り籠: 屋根の下に鉄の籠、中に魂の火
q = hang(M, 'lantern', 'left_forearm', LH + [0, -.5, 0]); L_ = lambda n, a, z, p, *r: C('lantern', n, q + a, q + z, p, *r)
trinket(M, 'lantern', 'ln_ring', q + [0, 1.5, 0], circ(9, 2), AU, l=.6, t=.75); L_('ln_top', (-1.25, -4, -1.25), (1.25, -2.5, 1.25), au(.2)); L_('ln_roof', (-3, -5.25, -3), (3, -3.9, 3), irn(.8)); L_('ln_eave', (-3.75, -6, -3.75), (3.75, -5.1, 3.75), gild(pl(.4), 1)); L_('ln_cage', (-3, -13, -3), (3, -5.9, 3), barsp(irn(.8), 1, 3, IRN, 7)); L_('ln_base', (-3.5, -14.25, -3.5), (3.5, -12.9, 3.5), irn(.6)); L_('ln_foot', (-2, -15.25, -2), (2, -14.1, 2), au(0)); [L_(f'ln_post_{k + 1}', (2.6 * a - .5, -13, 2.6 * b - .5), (2.6 * a + .5, -5.9, 2.6 * b + .5), irn(1.2)) for k, (a, b) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1)))]
bone('soul', 'lantern', fl(q + [0, -12.75, 0])); wisp(M, 'soul', 'sl', q + [0, -12.75, 0], 4, 6.5, 2)
import gaol_big as Z; Z.captain_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'captain', None))
