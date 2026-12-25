#!/usr/bin/env python3
"""試練の王 trial_pharaoh: 黄金の仮面と高い冠、青と金の縞の頭巾、背に広がる黄金と瑠璃の翼。右手に王笏、左手に黄金の曲刀、まわりに象形文字の石板が4枚浮かぶ。帯の金具と背に欠けた太陽。"""
from trial import *
M = Model('trial_pharaoh', 256, 2, SH, uvh=256); C, S, bone = M.C, M.S, M.bone; M.pad = 1; go = gold; sk = skin; iv = lambda l=0.: clothp(WR, l + .9)
def lapis(l=0., k=4.): return lambda q: ramp(LP, 1.6 + l + (noise(q, k, 3) - .5) * 1.8 + (rnd(q.i, q.j, q.n) - .5) * .4 + (.5 if q.face == 'up' else 0))
gb = lambda l=0., sides='tb', w=1: trim(lapis(l), GD, w, sides=sides)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 35.5, 0)); bone('chest', 'body', (0, 41, 0)); bone('head', 'chest', (0, 53.5, 0)); bone('cloth_front', 'body', (0, 35, -5)); bone('cloth_back', 'body', (0, 36, 4.5), (-4, 0, 0))
for s, n in side2():
    bone(f'{n}_arm', 'chest', (11.25 * s, 50.5, 0)); bone(f'{n}_pauldron', 'chest', (9 * s, 51.5, 0)); bone(f'{n}_forearm', f'{n}_arm', (11.75 * s, 40.5, 0)); bone(f'{n}_leg', 'root', (4.25 * s, 35, 0)); bone(f'{n}_shin', f'{n}_leg', (4.25 * s, 18.5, -.5)); bone(f'{n}_foot', f'{n}_shin', (4.25 * s, 4, 0)); bone(f'cloth_{n}', 'body', (6 * s, 35.5, 0), (0, 0, 7 * s))
RH, LH = np.array([18.5, 37, -8.5]), np.array([-18.5, 30, -5.5]); limb(M, 'right_arm', 'right_forearm', (11.75, 28.75, 0), RH, (1, -.6, .5)); limb(M, 'left_arm', 'left_forearm', (-11.75, 28.75, 0), LH, (-1, -.3, .7)); feet(M, 4.25, 4, lambda s: (6 * s, 4, -1.75 * s), 14)
# ---- 黄金の仮面
FC = ['GGGGGGGGGGGGGGGGGG', 'GGGGGGGGGGGGGGGGGG', 'GLLLLGGGGGGGGLLLLG', 'GGGGLLLGGGGLLLGGGG', 'GGLLLLLGGGGLLLLLGG', 'GLLEEEELGGLEEEELLG', 'LLLEEEELGGLEEEELLL', 'GGLLLLLGGGGLLLLLGG', 'GGGGGGGGGGGGGGGGGG', 'gGGGGGGGGGGGGGGGGg', 'ggGGGGGGGGGGGGGGgg', 'ggGGGGGdGGdGGGGGgg', '.ggGGGGGGGGGGGGgg.', '.gggGGddddddGGggg.', '..ggGGGHHHHGGGgg..', '..gggGGGGGGGGggg..', '...ggggGGGGgggg...', '....ggggggggggg...']
def face(q):
    if q.face == 'north' and q.y < 62.5:
        k = FC[min(17, math.floor((62.5 - q.y) * 2))][min(17, max(0, math.floor(9 - q.x * 2)))]
        if k == 'E': return glowc(4.6 if 2 < abs(q.x) < 3 else 2.2)
        return VOID if k == 'L' else ramp(GD, {'G': 2.7, 'g': 1.7, 'd': 1, 'H': 3.6, '.': .6}[k] + (rnd(q.i, q.j) - .5) * .35 + (.4 if abs(q.x) < 1 and q.y > 57 else 0))
    return go(.1)(q)
C('head', 'mask', (-4.5, 53.5, -5), (4.5, 63.5, 3.5), face); C('head', 'nose', (-.75, 57, -5.75), (.75, 60, -4.75), go(1)); S('head', 'ear', (4.25, 57.5, -2.5), (5.75, 60.5, -1), go(.5)); C('head', 'chin', (-2, 53, -5.6), (2, 54.75, -4.5), go(.4))
bone('beard', 'head', (0, 53.5, -5.5), (-6, 0, 0)); C('beard', 'beard_a', (-1.25, 47.5, -6.5), (1.25, 53.75, -4.75), lambda q: ramp(LP, 3 if (q.i + q.j) % 3 == 0 else 1.6)); C('beard', 'beard_b', (-1.5, 45.75, -6.75), (1.5, 47.75, -4.5), go(.6))
nm = lambda: nemes(GD, LP, 2); C('head', 'nem_t', (-5.25, 60.5, -4.5), (5.25, 65.5, 5), nm()); S('head', 'nem_s', (4.5, 52, -3.5), (7.5, 63, 4.5), nm(), (0, 0, 9), (5, 63, 0)); C('head', 'nem_b', (-6.5, 48, 3.5), (6.5, 64, 6.25), nm()); C('head', 'tail', (-1.5, 40, 5.5), (1.5, 49, 7), nemes(GD, LP, 2, GD)); S('head', 'lappet', (4, 43.5, -6.75), (7.25, 57, -3.5), nemes(GD, LP, 2, GD), (0, 0, 2), (5, 57, 0))
# ---- 高い冠
C('head', 'crown', (-6, 62.75, -6), (6, 66, 6), trim(go(-.5), GD, lift=.5)); C('head', 'crown_i', (-4.75, 65.5, -4.75), (4.75, 68, 4.75), lapis(-.2)); C('head', 'crown_r', (-6.4, 62.25, -6.4), (6.4, 63.5, 6.4), go(.7))
def spike(n, x, z, w, y1, put, t=1., r=0):
    for k, (kw, a, b) in enumerate(((1, 0, .5), (.66, .48, .82), (.34, .8, 1))): v = max(.5, round(w * kw * 2) / 2); h = y1 - 65.5; put('head', f'{n}_{k + 1}', (x - v / 2, 65.5 + h * a, z - t / 2), (x + v / 2, 65.5 + h * b, z + t / 2), go(.2 + .4 * k), (0, 0, r), (x, 65.5, z))
spike('sp_a', 2.9, -5.5, 1.5, 72, S, r=-5); spike('sp_b', 5.4, -5.4, 1.5, 71, S, r=-10); spike('sp_c', 5.4, 5.4, 1.5, 70, S, r=-10); spike('sp_d', 1.75, 5.4, 1.5, 71, S, r=-3)
C('head', 'cob_a', (-1.75, 63, -7.25), (1.75, 67.75, -5.75), boxgem(GD, TG)); C('head', 'cob_b', (-1.25, 67.5, -7), (1.25, 71, -5.75), go(.4)); C('head', 'cob_c', (-1.75, 70, -7.1), (1.75, 72, -5.6), go(.7)); C('head', 'cob_d', (-.9, 71.75, -6.9), (.9, 74, -5.8), go(.9)); C('head', 'cob_e', (-.4, 73.75, -6.7), (.4, 75.5, -6), go(1.2)); C('head', 'cob_h', (-.75, 67.75, -8.25), (.75, 69.25, -6.5), go(1))
# ---- 胴
C('chest', 'chest_box', (-8, 43.5, -4), (8, 53, 4), sk(l=-.05)); S('chest', 'pec', (.1, 45, -5), (7.5, 50.5, -3.5), sk(l=.3), (0, 4, 0), (0, 48, -4)); ABS = [[(0, 44), (0, 34)], [(.2, 42), (2.6, 42.2)], [(.2, 39.8), (2.6, 40)], [(.2, 37.6), (2.6, 37.8)], [(3, 45), (3, 36)]]; C('chest', 'abs', (-6, 40, -3.4), (6, 44.5, 3.4), shape(sk(l=-.1), ABS, SN)); C('body', 'waist', (-5.5, 34, -3.2), (5.5, 41.25, 3.2), shape(sk(l=-.1), ABS, SN)); C('chest', 'neck', (-2.75, 52, -2.75), (2.75, 55, 2.75), gb(0)); C('chest', 'back', (-7, 43.5, 3.5), (7, 52.5, 5), shape(sk(l=.1), [[(0, 43), (0, 53)], [(6, 52), (1.5, 47)]], SN, 1.1, ('south',)))
C('chest', 'collar_f', (-9, 44, -6), (9, 53.5, -5.5), arccollar(0, 54.5, (3.5, 9.9), (TQ, LP, RD_), 14)); C('chest', 'collar_b', (-9, 44, 5.05), (9, 53.5, 5.55), arccollar(0, 54.5, (3.5, 9.9), (TQ, LP, RD_), 14)); C('chest', 'collar_t', (-8.5, 52, -5.5), (8.5, 53.5, 5.05), collar([[LP, GD, TQ, GD]])); C('chest', 'gem', (-2, 44.25, -7), (2, 49.25, -5.75), boxgem(GD, GEM, 2)); C('chest', 'gem_b', (-1, 42.75, -6.75), (1, 44.5, -5.9), go(.5))
P_ = lambda n, a, z, p: S('right_pauldron', n, a, z, p, (0, 0, -12), (9, 51.5, 0)); P_('pd_a', (7.5, 51, -4.25), (13.5, 54, 4.25), trim(go(.3), GD, lift=.4)); P_('pd_b', (9, 49.5, -4.75), (15.5, 52, 4.75), trim(go(0), GD, lift=.4)); P_('pd_c', (10.5, 47.75, -4.4), (16, 50, 4.4), gb(.1, 'bs'))
# ---- 腕
S('right_arm', 'arm', (9, 39.5, -2.6), (14, 50.5, 2.6), sk(l=.05)); S('right_arm', 'armlet', (8.6, 42.5, -3), (14.4, 45.5, 3), trim(go(-.6), GD, lift=.4, sides='tb')); S('right_forearm', 'elbow', (9.25, 38.75, -2.5), (13.9, 42, 2.5), sk()); S('right_forearm', 'fore', (9, 32.5, -2.9), (14.4, 39.25, 2.9), gb(.3)); S('right_forearm', 'fore_o', (13.25, 32, -2.4), (15.25, 40.5, 2.4), trim(lapis(.1), GD)); S('right_forearm', 'fore_b', (8.7, 31.5, -3.2), (14.75, 33, 3.2), go(.5)); S('right_forearm', 'hand', (9.4, 26.75, -2.4), (13.8, 32, 2.4), sk(l=.2)); [S('right_forearm', f'finger_{k + 1}', (8.75, 26.5, -2.5 + 1.7 * k), (10.75, 29.5, -.95 + 1.7 * k), sk(l=.45 - .25 * (k % 2))) for k in range(3)]
# ---- 腰と長い布
C('body', 'belt', (-6.75, 33.75, -4.4), (6.75, 37.25, 4.4), trim(lambda q: ramp(GD, 2.6) if q.i % 7 < 2 else lapis(.4)(q), GD, sides='tb')); C('body', 'buckle', (-3.25, 32.25, -5.75), (3.25, 38.75, -4), sun(trim(trim(lambda q: ramp(CO, .3), GD), GD), 0, 35.5, v=4)); C('body', 'pelvis', (-5.75, 29, -3.5), (5.75, 34.5, 3.5), iv(-.3)); C('body', 'back_s', (-3.25, 33, 4.2), (3.25, 38.5, 5.5), boxgem(GD, LP, 2))
def tabp(q):
    if q.face not in ('north', 'south'): return ramp(GD, 2)
    e, t, b = edge(q); m = min(e, t, b)
    if m == 0 or b in (2, 5): return ramp(GD, 3.2)
    if m == 1 or b < 5: return ramp(GD, 1.5)
    return ramp(GD, 2.5)
C('cloth_front', 'tab', (-2.75, 12, -6), (2.75, 34, -5.5), glyphs(tabp, TQ, ('north', 'south'), 3, 5, v=.9)); C('cloth_front', 'loin', (-4, 15.5, -5.25), (4, 34, -4.75), torn(iv(-.4), 15.5, 2, 1, 4))
def hemp(p, w=2):
    """金の裾"""
    def f(q):
        if q.face in ('up', 'down'): return p(q)
        b = q.h - 1 - q.j; return ramp(GD, (3 if b in (0, 5) or q.i % 4 == 0 else 1.6) + (rnd(q.i, q.j) - .5) * .4) if b < 6 else ramp(GD, 2.7) if edge(q)[0] < w // 2 + 0 else p(q)
    return f
S('cloth_right', 'drape_f', (.75, 21.5, -5.6), (7.25, 35, -4.9), hemp(iv(.1)), (0, 0, 5), (6, 35, -5)); S('cloth_right', 'drape_s', (6.5, 21.5, -4.9), (7.25, 35, 4.75), hemp(iv(-.1))); S('cloth_right', 'coat_f', (5, 6, -5), (8, 33, -4.5), hemp(lapis(-.1))); S('cloth_right', 'coat_s', (7.5, 6, -4.5), (8, 33, 5.5), hemp(glyphs(lapis(-.2), GD, ('east', 'west'), 4, 3, v=2.6) if 0 else lapis(-.2))); C('cloth_back', 'coat_b', (-7.75, 5, 5.5), (7.75, 36, 6), hemp(lambda q: ramp(GD, 2.6) if q.i in (9, 21) else lapis(-.1)(q)))
# ---- 脚
S('right_leg', 'thigh', (1.5, 17.5, -3), (7.25, 34, 3), sk(l=-.1)); S('right_shin', 'shin', (1.6, 3.5, -2.8), (6.9, 19, 2.8), sk()); S('right_shin', 'knee', (2.25, 16.75, -3.6), (6.25, 20.5, -2.5), sk(l=.35)); S('right_shin', 'calf', (2.1, 9.5, 2.5), (6.4, 16.5, 3.75), sk(l=.1)); S('right_shin', 'anklet', (1.2, 4.75, -3.25), (7.3, 9.25, 3.25), trim(lambda q: ramp(GD, 2.7) if q.i % 6 < 2 else lapis(.4)(q), GD, sides='tb')); S('right_foot', 'foot', (1.4, 0, -4), (7.1, 4.25, 3.25), sk(l=.05)); [S('right_foot', f'toe_{k + 1}', (1.4 + 1.95 * k, 0, -7), (3.2 + 1.95 * k, 2.5 - .25 * k, -3.75), sk(l=.35 - .15 * (k % 2))) for k in range(3)]
# ---- 翼: 黄金の腕木から、瑠璃・象牙・金の羽
bone('right_wing', 'chest', (4.5, 47.5, 5.5), (0, 0, 0)); bone('left_wing', 'chest', (-4.5, 47.5, 5.5), (0, 0, 0)); P0 = np.array([4.5, 46.5, 7.5]); ARM = [P0, np.array([9.5, 49.5, 8]), np.array([12, 55.5, 8.4]), np.array([12.75, 62, 8.6]), np.array([15.75, 66, 8.6])]
def sseg(b, n, p, q, w, t, paint, over=.4, nrm=(0, 0, 1)):
    p, q = np.array(p, float), np.array(q, float); L = float(np.linalg.norm(q - p)); o = fl(p); S(b, n, (o[0] - w / 2, o[1] - over, o[2] - t / 2), (o[0] + w / 2, o[1] + L + over, o[2] + t / 2), paint, euler(basis(q - p, nrm)), o)
for k, (a, b) in enumerate(zip(ARM, ARM[1:])): sseg('right_wing', f'wa_{k + 1}', a, b, 3.5 - .25 * k, 2.25 - .1 * k, trim(go(.1), GD, sides='s', lift=.7))
S('right_wing', 'wa_tip', (14.4, 64.75, 7.4), (17.4, 67.75, 9.8), go(.6), (0, 0, -35), (15.9, 66.25, 8.6)); FN = 11
def fp(kind):
    def f(q):
        if q.face not in ('north', 'south'): return ramp(GD, 2.2)
        e = edge(q)[0]
        if e == 0 and kind != 'tip': return ramp(GD, 3 if q.i == 0 else 1.7)
        c = q.w // 2; v = (.5 if q.i < c else -.3) + (rnd(q.i, q.j // 2, q.n) - .5) * .7
        if kind == 'blue': return ramp(LP, 1.6 + v) if q.j > 2 + (q.i % 3) else ramp(WR, 2.6 + v)
        if kind == 'ivory': return ramp(WR, 2.7 + v) if q.j > 1 + (q.i % 3) else ramp(GD, 2.6 + v)
        return ramp(GD, 2.7 + v)
    return f
for g in (1, 2, 3):
    for s, n in side2(): b0 = ARM[(3, 2, 1)[g - 1]]; bone(f'{n}_plume_{g}', f'{n}_wing', (b0[0] * s, b0[1], b0[2]))
for k in range(FN):
    u = k / (FN - 1); v = u * 3.55; i = min(3, int(v)); p = ARM[4 - i] + (ARM[3 - i] - ARM[4 - i]) * (v - i); a = math.radians(58 - 112 * u ** .92); d = np.array([math.cos(a), math.sin(a), .16]); d /= np.linalg.norm(d); L = 21 - 3 * abs(u - .3) - 7.5 * max(0, u - .45) / .55; g = 1 if k < 4 else 2 if k < 8 else 3; b = f'right_plume_{g}'; p = p + [0, 0, .35 * (k % 3) - .2 + .05 * k]; w = 3.75
    sseg(b, f'fb_{k + 1}', p, p + d * L * .5, w, 1, fp('blue'), .2); sseg(b, f'fi_{k + 1}', p + d * L * .5, p + d * L * .82, w - .5, .8, fp('ivory'), .2); sseg(b, f'ft_{k + 1}', p + d * L * .82, p + d * L, w - 1.25, .75, fp('tip'), .2)
    if k % 2 == 0 and k < FN - 1: a2 = a - .1; d2 = np.array([math.cos(a2), math.sin(a2), .05]); sseg(b, f'fc_{k + 1}', p + [0, 0, -1.1], p + [0, 0, -1.1] + d2 * L * .28, 4, .75, lambda q: ramp(LP, 2.7 + (rnd(q.i, q.j // 2) - .5) * .8 - .8 * (q.i == q.w - 1)) if q.j > 1 or q.face not in ('north', 'south') else ramp(GD, 3), .2)
C('chest', 'back_disc', (-4.75, 42.75, 5), (4.75, 52.25, 8.75), stamp(trim(lambda q: ramp(BZ, .1 + .4 * rnd(q.i // 2, q.j // 2)), GD, 1), SUN17, 0, 47.5, ('south',), halo=False))
# ---- 王笏: +Y が先
H = hold(M, 'sceptre', 'right_forearm', RH, (.05, 1, -.08)); A = lambda n, a, z, p, *r: C('sceptre', n, H + a, H + z, p, *r); O = H + [0, 21, 0]
A('haft', (-.9, -19, -.9), (.9, 13, .9), nemes(LP, GD, 3)); A('sc_low', (-1.2, -21, -1.2), (1.2, -18.5, 1.2), go(.3)); A('sc_pom', (-1.75, -24, -1.75), (1.75, -20.75, 1.75), go(.5), (0, 45, 0), fl(H)); A('sc_tip', (-.75, -25.5, -.75), (.75, -23.75, .75), go(.8)); [A(f'sc_n{k + 1}', (-w, y, -w), (w, y + 1.25, w), go(.6)) for k, (y, w) in enumerate(((-6.5, 1.3), (5, 1.3), (12, 1.7), (15.5, 1.7)))]; A('sc_neck', (-1.2, 12.5, -1.2), (1.2, 17, 1.2), go(-.1))
ball(M, 'sceptre', 'sc_orb', O, 5, lambda q: glowc(4.6 - 1.2 * rnd(q.i // 2, q.j // 2, q.n) - .7 * (min(edge(q)) == 0)))
for k in range(4): a = math.radians(90 * k + 45); e = np.array([math.cos(a), 0, math.sin(a)]); [seg(M, 'sceptre', f'sc_r{k + 1}{"ab"[m]}', O + np.array(p) * [1, 1, 1], O + np.array(q), 1.25, 1, go(.5 + .3 * m), e) for m, (p, q) in enumerate(((e * 1.2 + [0, -4.5, 0], e * 3.6 + [0, 0, 0]), (e * 3.6, e * .8 + [0, 4.5, 0])))]
A('sc_top', (-1, 24.75, -1), (1, 27, 1), go(1)); A('sc_spk', (-.5, 26.75, -.5), (.5, 29, .5), go(1.3))
for s, m in ((1, 'a'), (-1, 'b')): path(M, 'sceptre', f'sc_h{m}', H + [1 * s, 14.5, 0], [((s, .3, 0), 1.25, 2.25), ((.35 * s, -1, 0), 1, 2.25)], lambda u: go(.5 + .4 * u))
# ---- 黄金の曲刀
kp = [((-.2, 2.4), (-.2, 4.2), 1.5), ((-.3, 3.9), (1.7, 5.1), 1.5), ((1.5, 4.8), (2.7, 6.6), 1.75), ((2.6, 6.4), (3.2, 8.6), 2.25), ((3.2, 8.4), (3., 10.6), 2.5), ((3, 10.4), (2, 12.4), 2.5), ((2, 12.2), (.4, 13.7), 2.25), ((.4, 13.6), (-1.2, 14.5), 1.5), ((-1.2, 14.4), (-2.3, 14.8), .75)]
G = hold(M, 'khopesh', 'left_forearm', LH, (-.6, -.62, -.5), (.1, .2, -1)); khopesh(M, 'khopesh', 'kh', G, 2.1, GD, LB, None, .1, kp, .7); C('khopesh', 'kh_gem', G + [-1.5, 3.25, -1.9], G + [1.5, 5.5, 1.9], boxgem(GD, GEM))
# ---- 浮かぶ石板
def slab(seed, gl=False):
    base = skin(SX, .1, 4)
    def b(q): return ramp(SX, 3.6 if q.j == 0 or q.i == 0 else .9) if q.face in ('north', 'south') and min(edge(q)) == 0 else base(q)
    if gl: return cut(lambda q: glyphs(lambda q: None, GD, ('north', 'south'), 2, seed, True, 4.)(q) if q.face in ('north', 'south') else None)
    return glyphs(b, SX, ('north', 'south'), 2, seed, v=.3)
TB = [((12, 74, 0), -10), ((-12, 74, 0), 10), ((28, 41, -3), 8), ((-28, 41, -3), -8)]
for k, (p, r) in enumerate(TB): p = np.array(p, float); b = f'tablet_{k + 1}'; bone(b, 'root', p, (0, 0, r)); C(b, f'slab_{k + 1}', p - [3.5, 5, 1], p + [3.5, 5, 1], slab(k)); bone(f'fx_glyph_{k + 1}', b, p); C(f'fx_glyph_{k + 1}', f'glyph_{k + 1}', p - [3.5, 5, 1.25], p + [3.5, 5, 1.25], slab(k, True))
import trial_big as Z; Z.pharaoh_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'pharaoh', None))
