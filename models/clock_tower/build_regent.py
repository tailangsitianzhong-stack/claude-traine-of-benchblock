#!/usr/bin/env python3
"""刻の番人王 clockwork_regent: 黒鋼と黄金の鎧の王。背に針の動く大きな文字盤の光輪と三つの歯車、腰に鎖と振り子。右手に長針の光る大剣、左手に短針の銀の剣。"""
from clock import *
M = Model('clockwork_regent', 256, 2, SH, uvh=256); C, S, bone = M.C, M.S, M.bone; M.pad = 1
bk = lambda l=0.: met(BK, l - .1, 1.1); go = lambda l=0.: met(GD, l + .1); tb = lambda l=0., w=2, sides='tbs': trim(bk(l), GD, w, sides=sides)
def filig(p, cs=GD, k=4.5, amt=.34):
    """黒鋼の上の、はげかけた金の象嵌"""
    def f(q):
        if q.face not in ('up', 'down') and min(q.w, q.h) > 6 and edge(q)[1] > 2 and edge(q)[2] > 2 and abs(noise(q, k, 4) - .5) < .07 and noise(q, k * 2.4, 9) < .4 + amt: return ramp(cs, 1.7 + 1.4 * rnd(q.i, q.j, q.n))
        return p(q)
    return f
mail = lambda q: ramp(CO, .5 + (rnd(q.i, q.j, q.n) - .5) * .4) if (q.i + 2 * (q.j // 2)) % 4 < 2 and rnd(q.i // 4, q.j // 4, q.n) > .72 else ramp(BK, (.5 if (q.i + q.j // 2) % 2 == 0 else 1.3) + (.5 if q.j % 2 == 0 else 0))
leather_ = tone(LB, (2, 2), 1.); red = lambda l=0.: clothp(CL, l + .3)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 37, 0)); bone('chest', 'body', (0, 42, 0)); bone('head', 'chest', (0, 55.5, -.5)); bone('halo', 'chest', (0, 67.5, 10)); bone('cloth_front', 'body', (0, 37, -5.5)); bone('cloth_back', 'body', (0, 38, 5), (7, 0, 0)); bone('pendulum', 'body', (0, 36, -9))
for s, n in side2():
    bone(f'{n}_arm', 'chest', (13.5 * s, 51.5, 0)); bone(f'{n}_pauldron', 'chest', (10.5 * s, 52.5, 0)); bone(f'{n}_forearm', f'{n}_arm', (14.25 * s, 41, 0)); bone(f'{n}_leg', 'root', (5.25 * s, 36.5, 0)); bone(f'{n}_shin', f'{n}_leg', (5.25 * s, 19, -.5)); bone(f'{n}_foot', f'{n}_shin', (5.25 * s, 4.5, 0)); bone(f'cloth_{n}', 'body', (7 * s, 37.5, 0), (0, 0, 7 * s))
RH, LH = np.array([20.5, 31.5, -9]), np.array([-20.5, 31.5, -9]); limb(M, 'right_arm', 'right_forearm', (14.25, 28.5, 0), RH, (1, -.4, .8)); limb(M, 'left_arm', 'left_forearm', (-14.25, 28.5, 0), LH, (-1, -.4, .8)); feet(M, 5.25, 4.5, lambda s: (8 * s, 4.5, -1.5 * s), 16)
# ---- 兜: 黒鋼に黄金の T 字の縁
HK = ['######################', '######################', '##..................##', '##..................##', '##...EEE......EEE...##', '##...EEEE....EEEE...##', '###................###', '########......########', '.#######......#######.', '..######......######..', '...#####......#####...', '....####......####....', '....####......####....', '....####......####....', '....####......####....', '....####......####....']
def helm(q):
    if q.face == 'north':
        i, j = math.floor(11 - q.x * 2), math.floor((63.5 - q.y) * 2)
        if 0 <= j < 16 and 0 <= i < 22 and HK[j][i] == 'E': return glowc(4.9 - .5 * (j == 5) - .6 * (i in (5, 16)))
        if 0 <= j < 16 and 0 <= i < 22 and HK[j][i] == '.' and (j < 7 or 8 <= i < 14): return VOID
    return filig(bk(.1), amt=.1)(q)
def visor(q):
    if q.face not in ('north', 'south'): return go()(q)
    j, i = min(15, q.j), min(21, q.i); k = HK[j][i]
    if k != '#': return None
    e = any(HK[min(15, max(0, j + b))][min(21, max(0, i + a))] != '#' for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))); return ramp(GD, 3.3 if e else 1.9 + (rnd(i // 2, j // 2) - .5))
C('head', 'helm', (-5.5, 55, -6), (5.5, 65, 5), helm); C('head', 'visor', (-5.5, 55.5, -6.75), (5.5, 63.5, -6), cut(visor)); C('head', 'ridge', (-.75, 60.5, -7.5), (.75, 64, -6.25), go(.6)); S('head', 'cheek', (5.25, 55.5, -4.5), (6, 61, 2.5), tb(.1, 1)); S('head', 'hinge', (5.5, 60, -2), (6.75, 62.5, .5), boxgem(GD, GEM)); C('head', 'nape', (-5, 54, 3), (5, 60, 5.75), tb(-.2, 1))
# ---- 王冠
def band_(q):
    if q.face == 'up': return VOID
    if q.face == 'down': return ramp(GD, .8)
    if q.j in (0, 1, q.h - 1): return ramp(GD, 3.2 if q.j == 0 else 2.6)
    return ramp(GD, 1.7 + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .9)
C('head', 'crown_band', (-6.5, 63.5, -7), (6.5, 67, 6), band_); C('head', 'crown_rim', (-6.9, 63.1, -7.4), (6.9, 64.25, 6.4), go(.7))
def spike(nm, x, z, w, H, put, d=1.5, side=0):
    u, v = (d, w) if side else (w, d)
    for k, (a, y0, y1) in enumerate(((1, 66.75, 66.75 + H * .42), (.62, 66.6 + H * .42, 66.75 + H * .74), (.3, 66.6 + H * .74, 66.75 + H))): p, q = (u if side else max(.5, u * a)), (max(.5, v * a) if side else v); put('head', f'{nm}_{k + 1}', (x - p / 2, y0, z - q / 2), (x + p / 2, y1, z + q / 2), go(.1 + .35 * k))
spike('sp_f', 0, -6.4, 4.5, 8.5, C); spike('sp_b', 0, 5.4, 4, 6, C); spike('sp_c', 5.25, -6.4, 2.75, 6.5, S); spike('sp_d', 5.25, 5.4, 2.5, 5.5, S); spike('sp_s', 5.9, -.5, 3.25, 5.5, S, side=1); spike('sp_m', 2.85, -6.1, 1.75, 3.5, S, 1.25)
C('head', 'jewel', (-1.4, 64.25, -8), (1.4, 67.75, -6.75), boxgem(GD, GEM)); S('head', 'jewel_s', (3.4, 64.6, -7.6), (5, 66.25, -6.75), gemp()); S('head', 'jewel_e', (6.4, 64.6, -1.3), (7.1, 66.25, .3), gemp()); S('head', 'jewel_t', (6.4, 64.6, -4.6), (7.1, 66, -3.2), gemp())
# ---- 胴
C('chest', 'chest_box', (-9, 43, -5), (9, 54, 5), filig(bk(), amt=.15)); C('chest', 'chest_in', (-7, 38, -4), (7, 44, 4), mail); S('chest', 'pec', (.4, 45.75, -6.4), (8.9, 52.5, -4.5), lambda q: ramp(GD, 2.8 - .5 * (q.y < 46.25)) if q.face == 'north' and q.y < 46.75 + abs(q.x - .4) * .0 or q.face == 'down' else bk(.5)(q), (0, 6, -5), (0, 49, -5)); C('chest', 'collar', (-6.5, 52.5, -5.75), (6.5, 56.25, 5.25), trim(go(-.5), GD, lift=.6)); C('chest', 'collar_f', (-5, 51.25, -6.75), (5, 53.75, -5), go(.2)); C('chest', 'neck', (-4, 53, -3.5), (4, 57, 3.5), lambda q: VOID)
C('chest', 'emblem', (-4.75, 40.5, -6.9), (4.75, 50, -5.25), stamp(lambda q: (ramp(GD, 3 - (q.j > 9)) if min(edge(q)) == 0 else ramp(BK, .5 + .5 * rnd(q.i // 2, q.j // 2, 3))), SUN17, 0, 45.25, halo=False), (0, 0, 0)); S('chest', 'rib', (4.5, 41, -5.4), (7.6, 43.5, -3), tb(.3, 1, 'b'), (0, 0, -10), (5, 43, 0)); C('chest', 'back', (-7.5, 42.5, 4.5), (7.5, 53.5, 7), tb(.1)); C('chest', 'spine', (-1.75, 40, 6.5), (1.75, 55, 8), go(-.2))
C('chest', 'medal', (-2.4, 50, -8), (2.4, 54.5, -6.5), boxgem(GD, GEM, 2)); S('chest', 'clasp', (6, 50.5, -7.4), (9.5, 54, -5.5), boxgem(GD, ST, 1)); chain1(M, 'chest', 'neckl_', [(7, 51.5, -7.1), (4.5, 50.2, -7.4), (2.2, 50.5, -7.5)], GD, 1.75, 2.5, .5, .4); chain1(M, 'chest', 'neckm_', [(-7, 51.5, -7.1), (-4.5, 50.2, -7.4), (-2.2, 50.5, -7.5)], GD, 1.75, 2.5, .5, .4)
# ---- 腰
C('body', 'pelvis', (-7, 32.5, -4), (7, 38, 4), mail); C('body', 'belt', (-8, 35.75, -5.2), (8, 39.25, 5.2), rivets(trim(leather_, LB, lift=.5, sides='tb'), GD, 8, 3)); C('body', 'buckle', (-2.75, 34.75, -6.6), (2.75, 40.25, -4.8), lambda q: ramp(LB, .4) if q.face == 'north' and 2 <= min(edge(q)) and not (q.j in (5, 6) and q.i > 3 or q.j in (3, 7) and q.i < 5) else go(.4)(q)); C('body', 'belt_b', (-3, 34.5, 4.8), (3, 40, 6.2), boxgem(GD, GEM, 2))
def tab(q):
    if q.face not in ('north', 'south'): return ramp(GD, 1.8)
    u, y = abs(q.x), q.y - 23.5
    if y < u * 1.1: return None
    if y < u * 1.1 + 1.1 or u > 2.25: return ramp(GD, 2.5 + (rnd(q.i // 2, q.j // 2) - .5))
    return ramp(GD, 1.9) if abs(u + abs((y % 5) - 2.5) - 1.6) < .35 else red(.1)(q)
C('cloth_front', 'tabard', (-3, 23.5, -6.4), (3, 37, -5.9), cut(tab)); S('cloth_right', 'tasset_f', (2.75, 26.5, -6.9), (8.5, 38, -5.4), tb(.2), (-4, 0, 2), (5, 38, -6)); S('cloth_right', 'tasset_s', (8, 26, -4.75), (9.5, 38, 4.75), tb(.1)); S('cloth_right', 'tasset_k', (2.4, 25.6, -7.2), (8.9, 27.4, -5.2), go(.4), (-4, 0, 2), (5, 38, -6)); S('cloth_right', 'tasset_g', (4.7, 31, -7.4), (6.7, 33.5, -6.4), boxgem(GD, GEM), (-4, 0, 2), (5, 38, -6))
for s, n in side2():
    p = np.array([2.9 * s, 35.5, -7.5]); bone(f'{n}_hip_chain', 'body', p); chain1(M, f'{n}_hip_chain', f'{n}_hc_', [p, p - [0, 14.5, 0]], ST, 2.25, 3.25, .5, -.6)
    p = np.array([7.4 * s, 35.5, 5.5]); bone(f'{n}_back_chain', 'body', p); chain1(M, f'{n}_back_chain', f'{n}_bc_', [p, p + [-1 * s, -6, 1.2], p + [-5 * s, -8.5, 1.5]], ST, 2.25, 3.25, .5, -.6)
C('body', 'pend_h', (-1.25, 35.75, -9.9), (1.25, 37.25, -6), go(.5)); C('pendulum', 'pend_rod', (-.5, 17.5, -9.35), (.5, 36.5, -8.65), go(.4)); C('pendulum', 'pend_kn', (-1.1, 24, -9.65), (1.1, 26, -8.35), go(.6)); disc = cogp(GD, (0, 15, -9), 3.6, lift=.4, hub=.28, hubc=lambda q: ramp(GEM, 3), ring=.45, dark=CO); drum(M, 'pendulum', 'pend_d', (0, 15, -9), 6.5, 1.5, disc, k=.2)
C('cloth_back', 'cape', (-8, 6, 5), (8, 38, 5.5), torn(lambda q: ramp(GD, 2.2 + rnd(q.i // 2, q.j) * .8) if q.i in (2, 3) or q.w - q.i in (3, 4) else red()(q), 6, 7, 1, 4)); S('cloth_right', 'skirt_s', (8.2, 8, -3.5), (8.7, 30, 5.5), torn(red(-.1), 8, 8, 1, 6)); S('cloth_right', 'skirt_f', (4.25, 9.5, -5.2), (8.5, 32, -4.7), torn(red(.1), 9.5, 7, 1, 8)); S('cloth_right', 'skirt_b', (4, 7, 4.7), (9, 34, 5.2), torn(red(-.2), 7, 7, 1, 9))
# ---- 肩
R_, O_ = (0, 0, -9), (10.5, 52.5, 0)
P_ = lambda n, a, z, p, *r: S('right_pauldron', n, a, z, p, *(r or (R_, O_)))
P_('pd', (9.5, 51.5, -6.5), (20, 56.5, 6.5), filig(bk(.2), amt=.6)); P_('pd_t', (10.5, 56, -5), (18, 58.25, 5), filig(bk(.5), amt=.6)); P_('pd_rim', (9, 50, -7), (21, 52, 7), go(.3)); P_('pd_l', (10.5, 47.5, -5.75), (19.5, 50.5, 5.75), tb(0, 2, 'b')); P_('pd_g', (8.4, 53, -5.5), (10.6, 61, 5.5), trim(go(-.2), GD, lift=.7)); P_('pd_gt', (8.8, 60.5, -3.5), (10.4, 62.5, 3.5), go(.6)); P_('pd_b', (14, 52.75, -7.5), (17, 55.75, -6.25), boxgem(GD, GEM)); P_('pd_e', (19.6, 53, -4), (20.8, 57.5, 4), go(.5)); P_('pd_spk', (19, 56.5, -1.25), (21.5, 60, 1.25), go(.7), (0, 0, -30), (20, 57, 0))
# ---- 腕
S('right_arm', 'arm', (11, 40, -3.25), (17, 51, 3.25), mail); S('right_arm', 'arm_b', (10.75, 45.5, -3.6), (17.25, 47.25, 3.6), go(-.2)); S('right_forearm', 'elbow', (10.75, 38.5, -3.75), (17.75, 43.5, 3.75), tb(.3)); S('right_forearm', 'elbow_w', (16.75, 37.5, -3), (19, 45.5, 3), lambda q: (ramp(CO, 1.5) if min(edge(q)) in (2, 3) else go(.4)(q)) if q.face == 'east' else go(.3)(q)); S('right_forearm', 'fore', (10.75, 31, -3.9), (17.75, 39, 3.9), filig(bk(.2), amt=.3)); S('right_forearm', 'fore_t', (10.4, 36.5, -4.3), (18.1, 38, 4.3), go(.3)); S('right_forearm', 'fore_r', (10.25, 30, -4.5), (18.25, 32, 4.5), go(.4)); S('right_forearm', 'fore_s', (12.75, 32, -4.75), (15.75, 36.5, -3.5), trim(go(-.4), GD, lift=.5)); S('right_forearm', 'hand', (11.5, 26, -3), (17, 30.5, 3), tone(LD, (2, 2), 1.))
for k in range(3): S('right_forearm', f'finger_{k + 1}', (10.6, 25.5, -3.1 + 2.1 * k), (13.2, 29, -1.2 + 2.1 * k), tone(LD, (1, 2), 1.5))
S('right_forearm', 'knuck', (16.4, 27, -3.2), (17.6, 30.5, 3.2), bk(.4))
# ---- 脚
S('right_leg', 'thigh', (1.75, 18.5, -3.75), (8.75, 35, 3.75), mail); S('right_leg', 'cuisse', (2.25, 23, -4.75), (9, 31.5, 2), tb(.1, 1)); S('right_shin', 'shin', (1.75, 5.5, -3.75), (8.75, 19.5, 3.75), filig(bk(.1), amt=.2)); S('right_shin', 'knee', (1.9, 15, -6), (8.6, 22.5, -3), trim(go(-.1), GD, lift=.6)); S('right_shin', 'knee_m', (3.5, 16.5, -7), (7, 21, -5.5), boxgem(GD, CO, 1)); S('right_shin', 'knee_t', (3.4, 22, -5.6), (7.1, 24, -3.5), go(.5)); S('right_shin', 'knee_d', (3.75, 12, -5.25), (6.75, 15.5, -3.4), go(.2)); S('right_shin', 'knee_e', (4.5, 10, -4.9), (6, 12.25, -3.4), go(.4)); S('right_shin', 'calf', (2.5, 9, 3.25), (8, 18, 5), bk(-.1)); S('right_shin', 'ankle', (1.3, 6.5, -4.3), (9.2, 9, 4.3), go(.2)); S('right_shin', 'garter', (1.4, 13, -4), (9.1, 14.25, 4.1), leather_)
S('right_foot', 'foot', (1.25, 0, -5.5), (9.25, 6, 4.75), bk(-.1)); S('right_foot', 'toe', (1.1, 0, -10.5), (9.4, 4, -5), go(.1)); S('right_foot', 'toe_u', (2, 3.75, -8.5), (8.5, 5.5, -4.75), go(.5)); S('right_foot', 'heel', (2, 0, 4.5), (8.5, 4, 6), go(-.1)); S('right_foot', 'foot_b', (1, 4.6, -5.8), (9.5, 6.4, 5), go(.4))
# ---- 文字盤の光輪: 光る面、赤銅と黄金の輪、長針と短針、背の歯車
HC = np.array([0, 67.5, 10.]); H_ = lambda n, a, z, p, *r, b='halo': C(b, n, HC + a, HC + z, p, *r)
RI = [mix(a, b, .3) for a, b in zip(CO, GD)]
def ringp(q): k = rnd(q.n, 3); return ramp(GD if k > .62 else RI, 2.2 + (.9 if q.face == 'up' or q.j == 0 else -.9 if q.j == q.h - 1 else 0) + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .8)
H_('dial', (-19.5, -19.5, -.4), (19.5, 19.5, .4), pic(dial(19.4, 11.4, size=5.2, dots=False), 0, 67.5, flip=True)); ringz(M, 'halo', 'rim', HC, 20.6, 2.75, 2.25, 20, ringp); ringz(M, 'halo', 'rim_i', HC, 11.9, 1.4, 1.75, 14, met(RI, .3)); teeth(M, 'halo', 'ray', HC, 21.5, [(45 * k, 3 if k % 2 == 0 else 2.25, 3.25 if k % 2 == 0 else 2.25) for k in range(8) if k != 4], 1.5, go(.4))
for s, m in ((1, 'a'), (-1, 'b')): seg(M, 'halo', f'strut_{m}', (5 * s, 52, 7), (9.5 * s, 59.5, 10), 2, 1.5, go(-.3)); H_(f'lug_{m}', *mm(s, (8.4, -9.8, -1.6), (11, -7.2, 1.6)), boxgem(GD, GEM))
for k in range(12):
    if k % 3 or k == 6: a = math.radians(30 * k); H_(f'stud_{k + 1}', (math.sin(a) * 20.6 - .9, math.cos(a) * 20.6 - .9, -1.6), (math.sin(a) * 20.6 + .9, math.cos(a) * 20.6 + .9, 1.6), go(.7), (0, 0, -30 * k), fl(HC + [math.sin(a) * 20.6, math.cos(a) * 20.6, 0]))
for s, n in side2(): p = HC + [18.6 * s, -11.5, 0]; bone(f'{n}_halo_chain', 'halo', p); chain1(M, f'{n}_halo_chain', f'{n}_lc_', [p, p - [0, 11, 0]], GD, 2.25, 3.25, .5, -.3); C(f'{n}_halo_chain', f'{n}_lw_a', p + [-1.5, -15.5, -1.5], p + [1.5, -11, 1.5], boxgem(GD, None, 1)); C(f'{n}_halo_chain', f'{n}_lw_b', p + [-.75, -17.5, -.75], p + [.75, -15.25, .75], go(.4)); C(f'{n}_halo_chain', f'{n}_lw_c', p + [-1.9, -11.75, -1.9], p + [1.9, -10.75, 1.9], go(.5))
bone('hand_long', 'halo', HC + [0, 0, 1.2]); bone('hand_short', 'halo', HC + [0, 0, 1.2]); spear(M, 'hand_long', 'hl', HC, 16.5, 3, .6, [mix(a, b, .5) for a, b in zip(ST, BK)], 0, 4, 1.); spear(M, 'hand_short', 'hs', HC, 11, 3, .6, ST, 90, 3, -.9); drum(M, 'halo', 'hub', HC, 4, 3.2, boxgem(GD, GEM, 2), k=.2)
for k, (x, y, R) in enumerate([(8.5, 47.5, 6.25), (-8.5, 47.5, 6.25), (0, 41, 4.75)]): z = 13 - 2.75 * (k == 2); bone(f'gear_{k + 1}', 'chest', (x, y, z)); cog(M, f'gear_{k + 1}', f'gr_{k + 1}', (x, y, z), R, 1.5, (CO, CO, GD)[k], hub=.3, ring=.52, dark=(BK, BK, CO)[k]); C('chest', f'gax_{k + 1}', (x - .9, y - .9, 5), (x + .9, y + .9, z + 1.4), go(.5))
# ---- 剣: +Y が切っ先、±X が刃、-Z 側に飾り
def sword(nm, parent, P, d, n, L, w, cs, glow):
    H = hold(M, nm, parent, P, d, n); t = nm[6]; A = lambda a_, a, z, p, *r: C(nm, f'{t}_{a_}', H + a, H + z, p, *r); y1 = 7.5
    A('grip', (-1, -5, -1), (1, 4.5, 1), lambda q: ramp(LB, .8 if (q.i + q.j) % 4 < 2 else 1.8)); drum(M, nm, f'{t}_pom', H + [0, -6.5, 0], 3.5, 2.25, boxgem(GD, GEM, 2), k=.22); A('neck', (-1.4, 3.5, -1.4), (1.4, 5, 1.4), go(.4))
    A('boss', (-2.25, 4.5, -2), (2.25, 9, 2), boxgem(GD, GEM, 2)); A('rica', (-1.75, 8.5, -1.1), (1.75, 14, 1.1), bk(.3)); A('rica_t', (-1, 13.5, -1.2), (1, 16.5, 1.2), bk(.8))
    for s, m in ((1, 'a'), (-1, 'b')): path(M, nm, f'{t}_q{m}', H + [1.8 * s, 6.5, 0], [((1 * s, -.25, 0), 2.5, 3.5), ((1 * s, .35, 0), 2, 2.75), ((.2 * s, 1, 0), 1.75, 2.75)], lambda u: go(.2 + .6 * u))
    def bl(q):
        u = (q.y - H[1] - 8) / (L - 8); e = edge(q)[0]; c = abs(q.x - H[0]); v = 2.4 + 1.6 * u + (.9 if e == 0 else 0) - (.8 if c < .5 else 0) + (rnd(q.i, q.j // 3, 3) - .5) * .7
        return glowc(min(5, v + .5)) if glow else ramp(cs, min(4, v - .1 - (.5 if q.x > H[0] else 0)))
    rows = [(8, 12, w * .72), (11.9, 15, w), (14.9, L - 8, w * .84), (L - 8.1, L - 4.5, w * .62), (L - 4.6, L - 2, w * .4), (L - 2.1, L, w * .2)]
    for k, (a, b, ww) in enumerate(rows): v = max(.5, round(ww * 2) / 2); A(f'bl_{k + 1}', (-v / 2, a, -.55 + .03 * (k % 2)), (v / 2, b, .55 - .03 * (k % 2)), bl)
    A('ridge', (-.5, 16, -.8), (.5, L - 7, .8), (lambda q: glowc(5)) if glow else met(ST, 1.4)); return H
sword('sword_long', 'right_forearm', RH, (.42, -.62, -.66), (.2, -.6, .7), 40, 5.5, None, True); sword('sword_short', 'left_forearm', LH, (-.3, -.66, -.68), (-.2, -.6, .7), 31, 5, ST, False)
import clock_big as Z; Z.regent_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'regent', None))
