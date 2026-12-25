#!/usr/bin/env python3
"""霧幻の主 mist_sovereign: 高い冠と枝角、頭巾の奥の暗闇に光る目。灰の深衣に何重もの橙の薄衣をまとい、裾は霧に溶けて浮く。右手に長柄の大灯籠、まわりを小さな灯籠が4つ巡る。帯の金具に欠けた太陽。"""
from mist import *
M = Model('mist_sovereign', 256, 2, SH, uvh=256); C, S, bone = M.C, M.S, M.bone; M.pad = 1
rb = lambda l=0.: clothp(RG, l + .1); vl = lambda l=0.: clothp(VL, l + .3); gl = lambda l=0.: met(HT, l - .4, .6); pale = lambda l=0.: clothp(HT, l + .3)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 34, 0)); bone('chest', 'body', (0, 39, 0)); bone('head', 'chest', (0, 53, 0)); bone('robe_front', 'body', (0, 34, -4.5)); bone('robe_back', 'body', (0, 34, 4.5), (-5, 0, 0)); bone('tabard', 'robe_front', (0, 34, -5.75)); bone('veil_back', 'chest', (0, 52, 5.5), (-6, 0, 0))
for s, n in side2():
    bone(f'{n}_arm', 'chest', (9.5 * s, 49.5, 0)); bone(f'{n}_pauldron', 'chest', (7 * s, 51, 0)); bone(f'{n}_forearm', f'{n}_arm', (10.25 * s, 39.75, 0)); bone(f'{n}_sleeve', f'{n}_forearm', (10.25 * s, 37, 0)); bone(f'{n}_leg', 'body', (5 * s, 34, 0), (0, 0, 7 * s)); bone(f'{n}_stole', 'chest', (4.75 * s, 50, -5.5), (0, 0, 2 * s)); bone(f'{n}_stole_low', f'{n}_stole', (5 * s, 34, -6))
RH, LH = np.array([19.5, 37, -8]), np.array([-16.5, 30, -6.5]); limb(M, 'right_arm', 'right_forearm', (10.25, 28.5, 0), RH, (.8, -1, .5)); limb(M, 'left_arm', 'left_forearm', (-10.25, 28.5, 0), LH, (-.8, -.7, .6))
# ---- 頭: 頭巾の奥の暗闇、琥珀の目、青緑の額当て
def face(q):
    if q.face == 'north' and q.y < 62:
        u = abs(q.x); w = 3.1 if q.y < 60 else 3.6
        if u < w:
            lo = 58 + (u - .75) * .4
            if .75 <= u < 2.75 and lo <= q.y < lo + 1.1: return glowc(4.9 if u < 2.2 else 4)
            return ramp(RU, .1) if .25 <= u < 3 and lo - .5 <= q.y < lo + 1.6 else VOID
        if u < w + .5: return ramp(BG, 3)
    return pale(-.2)(q)
C('head', 'cowl', (-5, 53.5, -5), (5, 63, 4.5), face); C('head', 'visor', (-3.5, 60.75, -5.75), (3.5, 62.25, -4.75), trim(met(CU, .3), BG, sides='b')); S('head', 'visor_s', (2.75, 58.75, -5.6), (4, 61.5, -4.75), met(CU, 0)); S('head', 'cowl_e', (3.75, 50.5, -5.75), (5.75, 61.5, -4.25), hem_(pale(.2), BG)); S('head', 'cowl_s', (4.75, 47.5, -4.75), (5.75, 62, 5), torn(pale(0), 47.5, 2.5, .5, 1)); C('head', 'cowl_b', (-5.25, 46, 4.25), (5.25, 62, 5.5), torn(pale(-.2), 46, 3, .5, 2)); C('head', 'neck', (-3, 50.5, -3), (3, 54, 3), lambda q: VOID)
# ---- 冠: 青銅の帯、尖り、青い宝石、枝角
C('head', 'crown', (-5.75, 61.75, -5.75), (5.75, 64.75, 5.25), trim(fili(met(BG, -.6), BG, 3.2, .3), BG, lift=.4)); C('head', 'crown_r', (-6.1, 61.25, -6.1), (6.1, 62.25, 5.6), brz(.6)); C('head', 'crown_i', (-4.75, 64.5, -4.75), (4.75, 65.75, 4.25), pale(-.6))
def cspike(n, x, z, w, y1, put, r=0, t=1.):
    for k, (kw, a, b) in enumerate(((1, 0, .45), (.6, .43, .78), (.3, .76, 1))): v = max(.5, round(w * kw * 2) / 2); h = y1 - 64; put('head', f'{n}_{k + 1}', (x - v / 2, 64 + h * a, z - t / 2), (x + v / 2, 64 + h * b, z + t / 2), brz(.2 + .4 * k), (0, 0, r), (x, 64, z))
cspike('sp_c', 0, -5.4, 2.5, 74, C); cspike('sp_a', 2.9, -5.3, 1.5, 71, S, -4); cspike('sp_b', 5.2, -5, 1.5, 69.5, S, -9); cspike('sp_d', 5, 4.6, 1.5, 69, S, -9); cspike('sp_e', 0, 4.8, 2, 70.5, C)
C('head', 'gem_f', (-1.5, 62, -7), (1.5, 66.25, -5.5), brz(.5)); C('head', 'gem', (-.75, 62.75, -7.4), (.75, 65.25, -6), boxgem(BG, CY[:3] + [(190, 236, 250)], 0)); C('head', 'gem_t', (-.75, 66, -6.75), (.75, 67.5, -5.75), brz(.8)); S('head', 'curl', (1.75, 62.5, -6.5), (3.75, 64.25, -5.6), key(brz(0), BG)); S('head', 'curl_b', (4, 62.5, -6.4), (5.5, 64, -5.6), brz(.7))
AP_ = [[(5, 63.5, -.5), (8.75, 66.5, 0), (11, 71, 0), (10, 76, -.5), (8.5, 79, -1)], [(8.5, 66.25, 0), (12.75, 67, -1), (15, 70, -1.5)], [(10.75, 70.5, 0), (14, 73.5, -.75), (14, 77, -1)], [(9.5, 68, 0), (7.75, 71.5, -1), (7.5, 73.5, -1.25)], [(10.25, 75, -.5), (12.5, 78.75, -1)]]
antlers(M, 'head', 'ant', AP_, [(2, 1.75, 1.5, 1), (1.25, 1), (1.25, 1), (1.25, .75), (1,)], None, .4)
# ---- 胸: 深衣、緑の光の筋、襟の布
def chest_(q):
    if q.face == 'north' and any(near(L, q.x, q.y) < .3 for L in ([(-.6, 41), (.2, 44), (-.3, 48)], [(.2, 44), (1.6, 46.5)], [(0, 42.2), (-1.5, 44)])): return lit(ramp(TG, 1.6 + rnd(q.i, q.j)))
    return shape(rb(0), [[(3, 38), (2.4, 50)], [(3.5, 38), (2.9, 50)]], BG, 2.6)(q)
C('chest', 'chest_box', (-7.5, 41, -4), (7.5, 51.5, 4), chest_); C('chest', 'ribs', (-6, 36.5, -3.4), (6, 41.25, 3.4), chest_); C('chest', 'back', (-6.5, 40, 3.75), (6.5, 51, 5.25), hem_(rb(-.1), sides='sb')); 
for k, (w, y0, y1, z, l) in enumerate(((6.5, 49.5, 53, -5.25, .2), (5.5, 47.5, 50.5, -5.75, .45), (4.25, 45.5, 48.5, -5.3, .1))): C('chest', f'cowlneck_{k + 1}', (-w, y0, z), (w, y1, -3.25 if k else 4.75), pale(l), (6 * k, 0, 0), (0, y1, z))
# ---- 肩: 彫りのある金茶の肩当てと、重なる薄衣
P_ = lambda n, a, z, p, r=-14: S('right_pauldron', n, a, z, p, (0, 0, r), (7, 51, 0)); P_('pd_a', (4.5, 50.75, -5.25), (13, 53, 5.25), trim(fili(met(BG, -.7), BG, 3.1, .25), BG, lift=.4)); P_('pd_b', (10.5, 49, -5.75), (15.5, 51.75, 5.75), trim(fili(met(BG, -.7), BG, 3.1, .3, 1), BG, lift=.4)); P_('pd_t', (14.5, 50.5, -1.5), (17.25, 52, 1.5), brz(.7)); P_('pd_k', (6, 52.5, -5.75), (8.5, 54, -4.5), brz(.6)); P_('cape_a', (10, 40.5, -5.25), (15, 50, -4.75), torn(veil(40.5, 50, .1, 3), 40.5, 4, .5, 3)); P_('cape_s', (15.25, 38.5, -4.75), (15.75, 50, 5), torn(veil(38.5, 50, -.1, 4), 38.5, 5, .5, 4)); P_('cape_b', (9, 39, 5), (15.25, 50, 5.5), torn(veil(39, 50, -.2, 5), 39, 5, .5, 5))
# ---- 帯と盾形の留め金: 欠けた太陽
C('body', 'waist', (-6, 32.5, -4), (6, 37.5, 4), rb(-.3)); C('body', 'belt', (-6.9, 33, -4.9), (6.9, 36.75, 4.9), trim(fili(tone(LB, (2, 2), .9), BG, 2.4, .2), BG, sides='tb')); C('body', 'belt_low', (-7.2, 31.75, -5.1), (7.2, 33, 5.1), tone(LB, (3, 1), 1.5))
C('body', 'shield', (-4.25, 30.75, -6.75), (4.25, 39.25, -5), sun(trim(trim(lambda q: ramp(BG, .0 + .4 * rnd(q.i // 2, q.j // 2)), BG), BG, lift=.6), 0, 35, SUN13, v=4.8)); C('body', 'shield_t', (-2.5, 39, -6.5), (2.5, 40.25, -5.25), brz(.6)); C('body', 'shield_b', (-2.5, 29.25, -6.5), (2.5, 31, -5.25), brz(.3)); C('body', 'shield_p', (-1.25, 28, -6.35), (1.25, 29.5, -5.4), brz(.6)); S('body', 'shield_s', (4, 33.25, -6.4), (5.5, 36.75, -5), key(brz(.4), BG)); S('body', 'belt_g', (6.6, 33.25, -1.75), (7.75, 36.5, 1.75), boxgem(BG, None, v=4.2))
# ---- 長い前垂れと深衣の裾
def tabp(q):
    if q.face not in ('north', 'south'): return ramp(BG, 2)
    n = min(q.i, q.w - 1 - q.i); d = (q.y - 9.5) - abs(q.x) * 1.3
    if d < 0: return None
    if n == 0 or d < .8: return ramp(BG, 3)
    if n == 1 or d < 1.4: return ramp(RG, .4)
    c = any(near(L, abs(q.x), q.y) < .28 for L in ([(0, 28), (0, 14)], [(0, 26), (1.75, 23.5), (0, 21)], [(0, 21), (1.5, 18), (.4, 16)], [(1.75, 28), (1.75, 26)]))
    return ramp(RG, 4 if c else 2.3 + (rnd(q.i // 2, q.j // 4) - .5) * .7)
C('tabard', 'tab', (-3.5, 9.5, -6.5), (3.5, 32.5, -6), cut(tabp)); S('tabard', 'tab_s', (3.25, 15, -6.1), (5.25, 32.5, -5.6), taper(hem_(rb(.35)), 15, 19, 4.25, 1, BG))
rg = lambda y, a, s, l=0., cs=RG: torn(clothp(cs, l + .1), y, a, .5, s); mix_ = lambda y, a, s, l=0.: (lambda p: cut(lambda q: p(q) if q.y > y + a + 5 or q.face in ('up', 'down') else (lambda c: None if c is None else ramp(VL, 1 + 2.2 * noise(q, 3, 3)) if rnd(q.i, q.j // 2, s) > (q.y - y) / (a + 5) + .15 else c)(p(q))))(rg(y, a, s, l))
C('body', 'hip', (-6.5, 26, -4.25), (6.5, 33, 4.25), rb(-.2)); C('robe_front', 'rf', (-4.5, 6, -5.5), (4.5, 33, -5), mix_(6, 5, 1, .1)); S('right_leg', 'ra', (2.5, 6, -5.25), (8.5, 33, -4.75), mix_(6, 5, 2, .35), (0, 0, 3), (5, 33, -5)); S('right_leg', 'rs', (7.75, 5.5, -5), (8.25, 33, 5), mix_(5.5, 6, 3, 0), (0, 0, 7), (7.75, 33, 0)); C('robe_back', 'rbk', (-5, 5.5, 4.75), (5, 33, 5.25), mix_(5.5, 6, 4, -.1)); S('right_leg', 'rbs', (2.5, 6, 4.5), (8.5, 33, 5), mix_(6, 5, 5, -.1), (0, 0, 3), (5, 33, 5)); bone('robe_core', 'body', (0, 33, 0)); C('robe_core', 'robe_in', (-4.5, 12, -3.5), (4.5, 27, 3.5), lambda q: ramp(RG, .1 + .8 * rnd(q.i // 2, 1))); C('robe_core', 'robe_in2', (-3, 6.5, -2.5), (3, 12.5, 2.5), torn(lambda q: ramp(VL, .4 + 1.6 * noise(q, 3, 2)), 6.5, 3, .5, 9))
S('right_leg', 'over_f', (4.25, 11, -6), (9, 34, -5.5), taper(veil(11, 34, .1, 6), 11, 20, 6.6, 2.4), (0, 0, 8), (6, 34, -5.5)); S('right_leg', 'over_s', (8.75, 10, -4.5), (9.25, 34, 4.5), torn(veil(10, 34, -.1, 7), 10, 9, .5, 7), (0, 0, 11), (8, 34, 0)); S('right_leg', 'over_b', (3.5, 9, 5.5), (9.5, 34, 6), torn(veil(9, 34, -.2, 8), 9, 9, .5, 8), (0, 0, 7), (6, 34, 5.5))
# ---- 首から垂れる長い薄衣 (2節)
stp = lambda y, a, s, l: torn(veil(13, 51, l + .3, 21, True, .75), y, a, .5, s)
S('right_stole', 'stole', (3, 33.5, -6.6), (7, 51.5, -6.1), cut(stp(33.5, 0, 1, .2))); S('right_stole_low', 'stole_l', (3.25, 13, -6.9), (7.25, 34, -6.4), cut(stp(13, 5, 2, .1)), (3, 0, 3), (5, 34, -6.5)); C('veil_back', 'veil', (-7.5, 22, 5.75), (7.5, 52, 6.25), torn(veil(22, 52, -.1, 11), 22, 8, .5, 11)); S('veil_back', 'veil_s', (4.5, 14, 6.4), (9.5, 47, 6.9), torn(veil(14, 47, .1, 12), 14, 9, .5, 12), (0, 0, 6), (7, 47, 6.5))
# ---- 腕: 広い袖、灰の手甲
S('right_arm', 'arm', (7.25, 38.75, -2.75), (12.75, 50, 2.75), rb(.1)); S('right_arm', 'arm_v', (6.9, 37.5, -3.25), (13.25, 44, 3.25), torn(veil(35, 44, 0, 13, False), 37.5, 3, .5, 13)); S('right_forearm', 'fore', (7.9, 31, -2.6), (12.6, 40.5, 2.6), rb(0)); S('right_forearm', 'brace', (7.5, 30.5, -3), (13, 32.75, 3), trim(met(RG, .6), BG, sides='tb'))
def cuff(q):
    if q.face == 'down': return VOID
    b = q.h - 1 - q.j; return ramp(BG, 2.9) if b in (0, 3) and q.face != 'up' else ramp(RG, .7 + rnd(q.i // 2, 2)) if b < 3 and q.face != 'up' else rb(.35)(q)
S('right_sleeve', 'slv', (6.75, 32.5, -4), (13.75, 39.75, 4), cuff); S('right_sleeve', 'slv_d', (7.5, 24, 2.25), (13, 36, 7.25), torn(hem_(rb(.2), sides=''), 24, 3.5, .5, 16)); S('right_sleeve', 'slv_v', (13.75, 21, -3.5), (14.25, 38.5, 6.5), torn(veil(21, 38, .1, 14), 21, 9, .5, 14)); S('right_sleeve', 'slv_t', (7, 17, 7.5), (13.5, 35, 8), torn(veil(17, 35, 0, 15), 17, 7, .5, 15))
S('right_forearm', 'hand', (8.4, 26.5, -2), (12.2, 31, 2), met(RG, .9)); [S('right_forearm', f'finger_{k + 1}', (7.75, 25.75, -2.1 + 1.45 * k), (9.75, 28.5, -.9 + 1.45 * k), met(RG, 1.3 - .3 * (k % 2))) for k in range(3)]
# ---- 長柄の大灯籠: +Y が先
H = hold(M, 'staff', 'right_forearm', RH, (.05, 1, -.03)); A = lambda n, a, z, p, *r, b='staff': C(b, n, H + a, H + z, p, *r); O = H + [0, 21, 0]; L_ = lambda n, a, z, p, *r, b='staff': C(b, n, O + a, O + z, p, *r)
A('haft', (-1, -30, -1), (1, 16, 1), grain(LB, -.3)); A('st_tip', (-1.4, -33, -1.4), (1.4, -29.5, 1.4), brz(.2)); A('st_tip2', (-.75, -35, -.75), (.75, -33, .75), brz(.5)); [A(f'st_ring{k + 1}', (-w, y, -w), (w, y + 1.5, w), brz(.4)) for k, (y, w) in enumerate(((-12, 1.5), (5, 1.5), (9, 1.6), (14.5, 2)))]; A('st_neck', (-1.5, 10, -1.5), (1.5, 15, 1.5), fili(brz(-.4), BG, 3.2, .3))
hexa(M, 'staff', 'lb_a', O + [0, -4.75, 0], 3, 1.75, brz(.2)); hexa(M, 'staff', 'lb_b', O + [0, -3, 0], 5.25, 1.25, brz(.5)); hexa(M, 'staff', 'lb_c', O + [0, -1.75, 0], 6, 1, brz(.1))
def pane(q):
    """六角の火袋: 枠と、上が山形の窓。中に炎"""
    if q.face not in ('north', 'south'): return brz(0)(q)
    e, t, b = edge(q); c = (q.w - 1) / 2; u = abs(q.i - c); arch = t < 3 + max(0, 2 - u) * 0 + (u > c - 3) * 2
    if e == 0 or b < 2 or t < 2 or arch and t < 4 and (q.i + t) % 2 == 0 or e == 1 and (b < 4 or t < 6): return ramp(BG, 2.7 - .8 * (e == 0 and q.i > c) + (rnd(q.i, q.j) - .5) * .5)
    v = 4.9 - .55 * u - 2.4 * max(0, 1 - (b - 1) / q.h * 1.7 - .25); w = 1 - b / q.h; return glowc(max(2.2, 4.9 - .5 * abs(q.i - c - 1.2 * math.sin(b * .5)) - 1.8 * (b / q.h) + (rnd(q.i, q.j // 2) - .5) * .7))
hexa(M, 'staff', 'pane', O + [0, -.75, 0], 5, 11.5, pane)
for k in range(6):
    a = math.radians(60 * k + 30); r = 5.9; p = O + [math.sin(a) * r, 0, -math.cos(a) * r]; C('staff', f'lpost_{k + 1}', p + [-.5, -.75, -.5], p + [.5, 10.75, .5], brz(.5), (0, -60 * k - 30, 0), fl(p)); share(M, 'lpost')
hexa(M, 'staff', 'eave', O + [0, 10.75, 0], 7.5, 1, brz(.2)); hexa(M, 'staff', 'roof_a', O + [0, 11.75, 0], 6, 1.25, lambda q: ramp(BK, 2.3 + .6 * (q.i % 3 == 0) + (rnd(q.i, q.j) - .5) * .5)); hexa(M, 'staff', 'roof_b', O + [0, 13, 0], 4.25, 1.25, lambda q: ramp(BK, 2.7 + .6 * (q.i % 3 == 0) + (rnd(q.i, q.j) - .5) * .5)); hexa(M, 'staff', 'roof_c', O + [0, 14.25, 0], 2.5, 1.5, brz(.4))
for k in range(6):
    a = math.radians(60 * k + 30); d = np.array([math.sin(a), 0, -math.cos(a)]); p = O + d * 7.75 + [0, 11.25, 0]; seg(M, 'staff', f'hook_{k + 1}a', p, p + d * 2 + [0, .9, 0], 1.5, 1, brz(.5), (0, 1, 0), .3); share(M, 'hookA'); p = p + d * 2 + [0, .6, 0]; seg(M, 'staff', f'hook_{k + 1}b', p, p + d * .4 + [0, 2, 0], 1.25, 1, brz(.8), d, .3); share(M, 'hookB')
L_('knob', (-1.25, 15.5, -1.25), (1.25, 17.25, 1.25), brz(.6)); ringz(M, 'staff', 'hring', O + [0, 19, 0], 1.75, .75, .75, 6, brz(.8))
for k in range(4): a = math.radians(90 * k + 45); d = np.array([math.sin(a), 0, -math.cos(a)]); p = O + d * 3 + [0, -4.5, 0]; seg(M, 'staff', f'scr_{k + 1}a', p, p + d * 2.5 + [0, -2, 0], 1.25, 1, brz(.4), (0, 1, 0), .3); share(M, 'scrA'); p = p + d * 2.5 + [0, -2, 0]; seg(M, 'staff', f'scr_{k + 1}b', p, p - d * .5 + [0, -2, 0], 1, 1, brz(.7), d, .3); share(M, 'scrB')
for k in range(3):
    a = math.radians(120 * k + 90); d = np.array([math.sin(a), 0, -math.cos(a)]); p = O + d * 9.4 + [0, 11.75, 0]; bone(f'pend_{k + 1}', 'staff', fl(p)); C(f'pend_{k + 1}', f'pn_{k + 1}c', p + [-.25, -4, -.25], p + [.25, 0, .25], lambda q: ramp(BG, 3.2 if q.j % 3 else 1)); share(M, 'pnc'); C(f'pend_{k + 1}', f'pn_{k + 1}g', p + [-.6, -5.5, -.6], p + [.6, -4, .6], amber(4.6, 3.6)); share(M, 'png')
bone('flame', 'staff', fl(O + [0, 1, 0])); C('flame', 'fl_core', O + [-2, .5, -2], O + [2, 9, 2], lambda q: glowc(4.9 - 1.4 * (1 - q.j / q.h) * 0 - rnd(q.i, q.j // 2)))
# ---- まわりを巡る小さな灯籠
for k, p in enumerate(((17, 56, 21.5), (-17, 60, 21.5), (-25.5, 41, -9), (12.5, 18, -24))): bone(f'orb_{k + 1}', 'root', p); lamp(M, f'orb_{k + 1}', f'ob{k + 1}', p, 1.6)
# ---- 霧の帯: 裾、腰、肩
for k, (R, Y, A_, n, h, z) in enumerate((((15, 9), (3, 6), (60, 300), 8, 4, 0), ((9, 16), (2.5, 9), (-120, 70), 7, 4, 0), ((17, 13), (24, 33), (120, 285), 6, 3, 0), ((13, 17), (44, 57), (-60, 95), 5, 2.5, 3))): bone(f'mist_{k + 1}', 'root', (0, (4, 5, 28, 50)[k], 0)); swirl(M, f'mist_{k + 1}', f'mi{"abcd"[k]}', (0, 0, z), R, Y, A_, n, h)
for k, (p, d, L, w, sw, b) in enumerate((((6, 52, 5), (.7, .1, .9), 17, 2.5, (.5, -.6, .3), 'chest'), ((-6, 52, 5), (-.8, .25, .7), 20, 2.5, (-.4, -.7, .3), 'chest'), ((8, 31, 4), (.7, -.4, .7), 20, 2.5, (.5, -.3, .5), 'body'), ((-8, 31, 3), (-.9, -.5, .5), 22, 3, (-.6, .1, .4), 'body'), ((-8.5, 28, -3), (-.7, -.8, .1), 18, 2, (-.6, .4, .3), 'body'), ((8.5, 28, -3), (.7, -.9, .1), 17, 2, (.6, .3, .2), 'body'))): ribbon(M, f'rib_{"abcdef"[k]}', b, p, d, L, w, (.1, .4, -1) if abs(d[2]) < .8 else (.1, 1, -.3), VL, sw, -.3 + .3 * (k % 2))
import mist_big as Z; Z.sovereign_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'sovereign', None))
