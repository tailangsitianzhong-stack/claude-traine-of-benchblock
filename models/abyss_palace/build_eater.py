#!/usr/bin/env python3
"""灯喰らい light_eater: 灯の無い宮殿の主。王の外套を腰で引きずる、猫背で腕の長い影の獣。小さな顔は冠の付いた滑らかな金の仮面で、本当の口は縦に裂けた腹。奥に、食べた灯りが星のように溜まる。
肩から背中と両腕は闇の衣 shroud が覆い、これが消えると、ひび割れて橙の光がにじむ体が現れる。"""
from palace import *
M = Model('light_eater', 512, 2, SH, uvh=256); C, S, bone = M.C, M.S, M.bone; sa, sb = satin, shade; bn = lambda l=0., thr=.5, cell=6.5, seed=0, v=3.9: burnt(sb(l), thr + .06, cell * 1.12, seed, v)
base(M, (0, 21, 4), (0, 29, 3), (0, 50, -13), (15.5, 49, -1), (19, 31, 1), (6.5, 20.5, 4), (6.5, 11.5, 3.5), (6.5, 3.5, 4), (15, 50, 0))
RH, LH = np.array([21, 12.5, -14]), np.array([-21, 12.5, -14]); limb(M, 'right_arm', 'right_forearm', (19, 9, 0), RH, (1, .1, .9)); limb(M, 'left_arm', 'left_forearm', (-19, 9, 0), LH, (-1, .1, .9)); feet(M, 6.5, 3.5, lambda s: (8.75 * s, 3.5, (0 if s > 0 else 4)), 14, (.5, 0, -1))
# ---- 胴: 腹の空洞を囲む壁。奥は真っ黒で、星くずが散る
def cave(q):
    r = rnd(q.i // 1, q.j, q.n, 5); return em(2.4 + 2 * rnd(q.i, q.j), .8) if r < .012 else em(.4, .6) if r < .03 else VOID
def inner(face, p): return lambda q: cave(q) if q.face == face else p(q)
C('body', 'pelvis', (-9, 16.5, -3), (9, 24, 10), sb(-.3)); C('body', 'pel_s', (-10.5, 18, 0), (10.5, 24.5, 8.5), sb(-.1)); C('chest', 'core', (-11, 23, -2), (11, 47.5, 10), inner('north', bn(.1, .62)))
S('chest', 'wall', (8.75, 22.5, -11), (12, 45.5, -1.75), inner('west', bn(0, .6, 6, 2))); C('chest', 'shelf_t', (-9, 42.75, -11.25), (9, 47.75, -1.7), inner('down', sb(.1))); C('chest', 'shelf_b', (-9, 19.75, -10.75), (9, 23.75, -1.7), inner('up', sb(-.2)))
S('chest', 'flank', (10.5, 26, -8), (14, 44.5, 7.5), bn(.2, .55, 6.5, 3)); C('chest', 'back_l', (-9, 25, 9), (9, 45, 13), bn(.2, .5, 7, 4))
C('chest', 'yoke', (-15.5, 43.5, -6.5), (15.5, 54, 9.5), bn(.3, .52, 7, 5)); C('chest', 'hump_1', (-12.5, 49.5, -4.5), (12.5, 61, 13), bn(.4, .5, 7.5, 6), (10, 0, 0), (0, 52, 4)); C('chest', 'hump_2', (-8.5, 58.5, -2), (8.5, 65.5, 10.5), bn(.6, .5, 7, 7), (14, 0, 0), (0, 58, 4)); C('chest', 'neck', (-5.25, 45.5, -14.5), (5.25, 56.5, -4), sb(.2))
for k, (y, z, r, L) in enumerate(((63., 8.5, 48, 3), (57.5, 12.5, 66, 3), (51., 12., 82, 3), (44, 12., 92, 2.5), (37, 12., 100, 2.5))): C('chest', f'spine_{k + 1}', (-1.1, y, z - 1.1), (1.1, y + L, z + 1.1), bn(.9, .3, 3, 8 + k), (-r + 180 if 0 else r, 0, 0), (0, y, z)); C('chest', f'spint_{k + 1}', (-.5, y + L - .2, z - .5), (.5, y + L + 1.2, z + .5), goldm(-.2, 0), (r, 0, 0), (0, y, z))
for k in range(4): S('chest', f'rib_{k + 1}', (9.75, 27.5 + 4.6 * k, -9 + .4 * k), (14.9, 29.5 + 4.6 * k, 8.5), sb(.8), (8, 0, 6), (10, 28 + 4.6 * k, 0)); share(M, 'rib') if 0 else None
S('chest', 'pec', (1.5, 44.5, -13.25), (11.5, 50.5, -6), bn(.6, .6, 5.5, 33), (0, 14, -12), (6, 47, -8)); S('chest', 'clav', (2, 50.75, -9.5), (15, 52.5, -7), goldm(-.6, .25), (0, 12, -16), (3, 51.5, -8)); S('chest', 'scap', (2.75, 45, 11.75), (12, 56, 14.25), bn(.8, .5, 6, 34), (0, -8, 13), (7, 50, 12)); S('chest', 'trap', (4.75, 53, -9), (12, 58.5, -2), bn(.5, .55, 5.5, 35), (0, 0, -22), (6, 55, -5))
# ---- 腹の口: 左右へ開く。へりは光り、噛み合う歯は飲みこんだ燭台の金の針
for s, n in side2():
    j = f'jaw_{n}'; bone(j, 'chest', (10.75 * s, 33.5, -10.5)); lip = lambda p: (lambda q: p(q) if q.face not in ('west', 'north') or (q.face == 'north' and abs(q.x) > .55) else em(4.6 - .9 * rnd(q.j // 2, q.n)))
    P_ = lambda l, sd: lip(bn(l, .6, 6, sd, 3.4))
    for k, (x1, y0, y1, z0, z1) in enumerate(((8.75, 38.25, 43.25, -13.25, -10.75), (10.5, 28.5, 38.75, -14.5, -10.9), (8.75, 23., 29, -13.25, -10.8))): C(j, f'jw_{n[0]}{k + 1}', *mm(s, (.1, y0, z0), (x1, y1, z1)), P_(.3 - .15 * k, 11 + k))
    C(j, f'jb_{n[0]}', *mm(s, (4.5, 26, -15.5), (9.75, 41, -13)), bn(.5, .55, 5, 15, 3.4)); 
    for k in range(3): C(j, f'jr_{n[0]}{k + 1}', *mm(s, (1.6, 27.25 + 4.9 * k, -16.1), (9.25, 29 + 4.9 * k, -14.25)), sb(1.1), (0, 0, 13 * s), (5 * s, 28 + 4.9 * k, -15))
flip(M, 'jw_r', 'jw_l'); flip(M, 'jb_r', 'jb_l'); flip(M, 'jr_r', 'jr_l')
for s, n, ys in ((1, 'right', (25, 29.2, 33.6, 38, 41.6)), (-1, 'left', (27, 31.4, 35.8, 40))):
    for k, y in enumerate(ys): L = (3.2, 4.4, 5.2, 4.4, 3.2)[k] if s > 0 else (4., 5., 5., 3.8)[k]; zt = -14.6 if 28 < y < 39 else -13.4; claw(M, f'jaw_{n}', f'th_{n[0]}{k + 1}', (1.4 * s, y, zt), (-s, .12 * (33 - y) / 8, -.35), 1.75, L, goldm(.6, .0), k=3); C(f'jaw_{n}', f'tb_{n[0]}{k + 1}', (1.4 * s - 1.1, y - 1.1, zt - 1.), (1.4 * s + 1.1, y + 1.1, zt + 1.), sb(1.3))
# ---- 腹の灯り: 星のように溜まった、食べた火。ゲームが大きさを変える
LB = np.array([0, 32.5, -6.]); bone('belly_light', 'chest', fl(LB)); R_ = np.random.RandomState(7); bone('bl_stars', 'belly_light', fl(LB)); bone('bl_fires', 'belly_light', fl(LB + [0, -8.5, 0])); bone('bl_glint', 'belly_light', fl(LB))
C('belly_light', 'bl_core', LB + [-2.25, -2.75, -1.5], LB + [2.25, 2.75, 1.5], ember(4.6), (0, 0, 45), fl(LB)); C('belly_light', 'bl_core2', LB + [-2, -2, -2], LB + [2, 2, 2], ember(5.), (45, 45, 0), fl(LB))
for k in range(18): a = 2.4 * k; r = 2.6 + 4.2 * math.sqrt(k / 18); p = LB + [r * .95 * math.cos(a), r * 1.35 * math.sin(a), 1.6 * (R_.rand() - .7)]; w = (.5, 1, .5, .75)[k % 4]; C('bl_stars', f'st_{k + 1}', p - w, p + w, ember(4.4 + .9 * (k % 3 == 0)), (0, 0, 45 if k % 2 else 0), fl(p))
for k, (x, y, w, h) in enumerate(((-3.4, -7.8, 3, 5), (3.2, -8.2, 3, 5.5), (0, -8.6, 4, 7), (-5.5, -7., 2, 3.5), (5.6, -7.2, 2, 4))): fire(M, 'bl_fires', f'bf{k + 1}', LB + [x, y, .3 * (k % 2) - .4], w, h, 2 * k)
SP = star(13, 0, .9, 4)
for k, (x, y) in enumerate(((-4.6, 5.6), (4.9, 4.2), (-1.2, 7.8), (5.2, -2.2), (-5.4, -1.4))): p = LB + [x, y, -2.4 - .05 * k]; C('bl_glint', f'sk_{k + 1}', p - [3.25 * (.7 if k % 2 else 1), 3.25 * (.7 if k % 2 else 1), .25], p + [3.25 * (.7 if k % 2 else 1), 3.25 * (.7 if k % 2 else 1), .25], pix(SP, IRN, pal={'#': lambda q: em(6), 'o': lambda q: em(4.4)}))
# ---- 頭: 冠と一つながりの、つるりとした金の仮面
C('head', 'skull', (-4.75, 45.5, -20), (4.75, 57, -11), sb(-.2)); bone('mane', 'head', (0, 55, -11.5), (8, 0, 0)); C('mane', 'mane_b', (-6, 38, -12), (6, 57, -11), melt(sb(.4), 38, 7, 21, step=1.6)); 
for s, n in side2(): bone(f'lock_{n}', 'head', (5 * s, 56, -14), (0, 0, 5 * s)); C(f'lock_{n}', f'lk_{n[0]}', *mm(s, (4.9, 40, -18.5), (5.6, 57, -10.5)), melt(sb(.6), 40, 7, 23, step=1.5))
def mask(q):
    if q.face != 'north': return goldm(.2, 0)(q)
    x, y = q.x, q.y; ax = abs(x)
    if ax > 4.1 - .3 * max(0, 47.5 - y) ** 1.3: return None
    e = eyeh(math.copysign(2.05, x), 51.4, 1.75, .95, math.copysign(20, x))(x, y)
    if e > -.7: return em(5.2) if e > .55 else em(4.) if e > .15 else VOID
    if abs(x - 1.9 - .5 * math.sin(y * 1.7)) < .3 and y < 50: return em(3.2) if y > 47 else ramp(AU, .3)                                        # 目から走るひび
    u = 1 - (x + 1.3) ** 2 / 22 - (y - 53) ** 2 / 110; return ramp(AU, 2.2 + 3.1 * u + (noise(q, 6, 3) - .5) * .35 + (.9 if ax < .3 and y > 47 else 0))
C('head', 'mask_1', (-4.25, 44.5, -22.75), (4.25, 57.5, -20.75), cut(mask)); C('head', 'mask_2', (-5.25, 46.25, -21.5), (5.25, 57.25, -17), goldm(.1, .06)); C('head', 'chin', (-2.5, 43.5, -22.25), (2.5, 46.25, -18.5), goldm(-.3, 0)); C('head', 'nose', (-.6, 47.5, -23.4), (.6, 53, -22.5), goldm(.5, 0))
C('head', 'cr_band', (-5.9, 56.25, -23.25), (5.9, 58.75, -11.25), goldm(.5, .14)); C('head', 'cr_drip', (-5.75, 53.75, -23.5), (5.75, 57.25, -23), melt(goldm(.4, 0), 53.75, 2.4, 31, step=1.5, drop=0)); C('head', 'cr_gem', (-1, 56.5, -24), (1, 58.5, -22.75), ember(4.2), (0, 0, 45), (0, 57.5, -23.3)); C('head', 'cr_in', (-5, 57, -22.25), (5, 59.25, -12.25), lambda q: VOID if q.face == 'up' else sb(0)(q))
for k, (x, z, h, rx_, rz_) in enumerate(((0, -22.5, 6.5, 8, 0), (3.6, -22.2, 5, 8, -7), (-3.6, -22.2, 4.5, 8, 7), (5.4, -19, 5, 0, -13), (-5.4, -19, 5.5, 0, 13), (5.4, -14.5, 6, -6, -14), (-5.4, -14.5, 3, -6, 14), (2.4, -12, 5, -12, -5), (-2.4, -12, 6, -12, 5))): o = (x, 58, z); C('head', f'cr_{k + 1}', (x - .9, 57.75, z - .9), (x + .9, 58 + h * .6, z + .9), goldm(.3, .1), (rx_, 0, rz_), o); C('head', f'crt_{k + 1}', (x - .45, 57.9 + h * .6, z - .45), (x + .45, 58 + h, z + .45), goldm(.9, 0) if h != 3 else ember(2.8), (rx_, 0, rz_), o)
# ---- 肩と腕: 床に届く長い腕。ひびから橙の光がにじむ
S('right_pauldron', 'sho', (11, 43, -5.5), (21, 54.5, 6.5), bn(.5, .48, 6, 41), (0, 0, -8), (15.5, 49, 0)); S('right_pauldron', 'sho_t', (12.5, 53.75, -3.75), (19, 57, 4.75), bn(.7, .5, 5, 42), (0, 0, -8), (15.5, 49, 0))
for k, (x, z, h) in enumerate(((14, -1, 2.5), (17.5, 1.5, 3))): S('right_pauldron', f'spk_{k + 1}', (x - 1, 56, z - 1), (x + 1, 56 + h, z + 1), bn(1., .3, 3, 43 + k), (0, 0, -14 - 8 * k), (x, 56, z))
S('right_arm', 'arm_u', (12.75, 38, -4), (21, 50, 4), bn(.2, .45, 6, 44)); S('right_arm', 'arm_l', (14.25, 30, -3.4), (21.5, 39, 3.6), bn(.1, .45, 5.5, 45)); S('right_forearm', 'elb', (15, 28.25, -3.75), (23, 34, 4.5), bn(.5, .45, 5, 46)); S('right_forearm', 'fore_u', (14.75, 19, -4.25), (23.25, 30, 4), bn(.3, .42, 6, 47)); S('right_forearm', 'fore_l', (15.75, 8.75, -3.4), (22.25, 20, 3.4), bn(.2, .45, 5.5, 48))
S('right_forearm', 'brace', (14.9, 10.75, -4.1), (23.1, 14, 4.1), gild(sb(.8), 1, 'tb', gap=.16)); S('right_forearm', 'brace_2', (15.2, 14.9, -3.8), (22.8, 16, 3.8), goldm(-.2, .2)); claw(M, 'right_forearm', 'esp_r', (19, 31, 4), (.1, .5, 1), 2.5, 6.5, bn(.9, .3, 3, 49), k=2); claw(M, 'left_forearm', 'esp_l', (-19, 31, 4), (-.1, .5, 1), 2.5, 6.5, bn(.9, .3, 3, 49), k=2); twin(M, 'esp_r', 'esp_l')
def tipc(q): u = (q.j + .5) / q.h if q.face not in ('up', 'down') else .5; return em(3.8 + rnd(q.i, q.j, q.n) * .8)
for s, n in side2():
    h = f'{n}_hand'; p = hold(M, h, f'{n}_forearm', RH if s > 0 else LH, (0, 1, -.42), (.12 * s, .42, 1)); c = n[0]
    C(h, f'palm_{c}', p + [-4, -1.6, -6.5], p + [4, 1.9, 1.5], bn(.6, .4, 5, 51)); C(h, f'pad_{c}', p + [-3.5, -2.4, -6], p + [3.5, -1.4, .5], sb(-.4)); C(h, f'knk_{c}', p + [-4.25, .4, -7.25], p + [4.25, 2.5, -4.75], sb(1.2))
    for k, (x, z, a, L, w) in enumerate(((-3, -6.5, 11, 6.5, 2), (0, -7, 0, 7.5, 2.25), (3, -6.5, -11, 6.5, 2), (-4 * s if 0 else -3.6, -.5, 58, 5.5, 2.25))):
        x = x * s; a = a * s; q = p + np.array([x, .3, z]); b = f'{n}_f{k + 1}'; bone(b, h, fl(q), (12, a, 0)); C(b, f'fa{k + 1}_{c}', q + [-w / 2, -1, -L], q + [w / 2, 1.1, .6], sb(1.)); C(b, f'fr{k + 1}_{c}', q + [-w / 2 - .2, -.4, -L * .55], q + [w / 2 + .2, 1.3, -L * .55 + 1.1], goldm(.2, 0)) if k in (1, 3) else None
        b2 = b + 'b'; q2 = q + [0, 0, -L + .2]; bone(b2, b, fl(q2), (-38, 0, 0)); L2 = L * .72; C(b2, f'fb{k + 1}_{c}', q2 + [-w / 2 + .15, -.85, -L2], q2 + [w / 2 - .15, .85, .4], sb(1.4)); C(b2, f'fc{k + 1}_{c}', q2 + [-.65, -.6, -L2 - 2.5], q2 + [.65, .6, -L2 + .1], lambda q: em(2.2, .7) if q.j % 3 == 0 else goldm(-.4, 0)(q)); C(b2, f'fd{k + 1}_{c}', q2 + [-.35, -.35, -L2 - 5], q2 + [.35, .35, -L2 - 2.4], tipc)
for n in ('palm', 'pad', 'knk', *(f'f{x}{k}' for x in 'abcdr' for k in (1, 2, 3, 4))): flip(M, f'{n}_r', f'{n}_l')
# ---- 脚: 短く、折り曲げた獣の脚
S('right_leg', 'thigh', (2.25, 10, -1.5), (11, 22.5, 9.5), sb(.1)); S('right_shin', 'knee', (3, 8.75, -2), (10.25, 14, 6), sb(.5)); S('right_shin', 'shin', (3.5, 2.75, -.25), (9.5, 11, 7), sb(.2)); S('right_shin', 'ankb', (3.1, 4, -.7), (9.9, 5.75, 7.4), goldm(-.2, .16)); S('right_foot', 'foot', (2.25, 0, -4.5), (10.75, 4, 8.5), sb(.4))
for k in range(3): x = 3.9 + 2.6 * k; S('right_foot', f'toe_{k + 1}', (x - 1.1, 0, -7.25), (x + 1.1, 2.75, -4), sb(1.)); S('right_foot', f'tcl_{k + 1}', (x - .5, 0, -9.5), (x + .5, 1.5, -7), goldm(.2, 0))
# ---- 王の外套: 肩からずり落ち、腰の金の鎖で引きずる
C('body', 'girdle', (-11.25, 20.5, -3.75), (11.25, 23.25, 10.75), gild(sa(.6, 3), 1, 'tb', gap=.16)); C('body', 'buckle', (-2.5, 18.75, -5), (2.5, 23.75, -3.5), goldm(.4, .1)); C('body', 'buckle_g', (-1.25, 20., -5.75), (1.25, 22.5, -4.5), ember(3.), (0, 0, 45), (0, 21.25, -5.1))
KG = lambda l=0., sd=0: damask(sa(l, 6, seed=sd), AU, 9, .8, rows=('....#....', '...###...', '.#..#..#.', '.##.#.##.', '..#####..', '.##.#.##.', '.#..#..#.', '...###...', '....#....')); fur = lambda q: ramp(MR, 5.2 + (rnd(q.i, q.j, q.n) - .5)) if (q.i * 3 + q.j * 5) % 11 or rnd(q.i // 2, q.j // 2, q.n) > .5 else ramp(SB, 1.)
def cloakp(l, sd, hw=2, sides='s'):
    k = KG(l, sd)
    def f(q):
        if q.face in ('up', 'down'): return ramp(AU, 3.4)
        d = min(q.i, q.w - 1 - q.i); return ramp(AU, 4.2 - .8 * (d == hw - 1) + (rnd(q.j // 2, q.n, d) - .5)) if d < hw and rnd(q.j // 3, q.n, sd) > .1 else k(q)
    return f
bone('cloak_1', 'body', (0, 23, 10.5), (-20, 0, 0)); bone('cloak_2', 'cloak_1', (0, 11.5, 10.5), (-26, 0, 0)); bone('cloak_3', 'cloak_2', (0, 1, 10.5), (-40, 0, 0)); 
C('cloak_1', 'ck_1', (-11, 11, 10.25), (11, 23.5, 11), cloakp(.2, 0)); C('cloak_2', 'ck_2', (-12.5, .75, 10.1), (12.5, 12, 10.85), cloakp(.1, 1)); C('cloak_3', 'ck_3', (-14, -14, 10.2), (14, 1.5, 10.8), melt(cloakp(0, 2), -14, 5, 3, step=2, hem=AU)); C('cloak_1', 'ck_roll', (-12.5, 21.5, 9.5), (12.5, 25.5, 13), sa(.8, 4))
for s, n in side2():
    a = f'cloak_{n}1'; bone(a, 'body', (10 * s, 22.5, 6), (-14, 48 * s, 0)); bone(a[:-1] + '2', a, (10 * s, 10.5, 6), (-24, 0, 0)); C(a, f'cs1_{n[0]}', *mm(s, (4.5, 10, 5.7), (15.5, 23, 6.4)), cloakp(.1, 4)); C(a[:-1] + '2', f'cs2_{n[0]}', *mm(s, (4, -3.5, 5.6), (17, 11, 6.3)), melt(cloakp(0, 5), -3.5, 5, 6, step=2, hem=AU))
    bone(f'cloth_{n}', 'body', (9.75 * s, 21.5, 1), (0, 0, 10 * s)); C(f'cloth_{n}', f'cw_{n[0]}', *mm(s, (9.6, 7, -4), (10.2, 22, 6)), melt(sa(.2, 5, seed=3), 7, 5, 7, step=1.8, hem=AU))
flip(M, 'cs1_r', 'cs1_l'); flip(M, 'cs2_r', 'cs2_l'); flip(M, 'cw_r', 'cw_l'); bone('cloth_front', 'body', (0, 20, -4.2), (6, 0, 0)); C('cloth_front', 'cf', (-5, 5.5, -4.6), (5, 20, -4), melt(cloakp(.4, 9, 1), 5.5, 4, 8, step=1.5, hem=AU))
# ==== 闇の衣 shroud: 肩・背中・両腕を覆う黒い布と煙。ゲーム側が骨ごと消す。中の体は全部残っている
sm = lambda l=0., s=0: shade(l - .9, .8, 60 + s, 1)
def smoke(l, y0, amp, seed=0, step=2.): 
    """煙と布のあいだ: 縦に流れるむら。ところどころ穴が開き、裾は雫になる"""
    base_ = melt(sm(l, seed), y0, amp, seed, step=step, k=1.6)
    def f(q):
        c = base_(q)
        if c is None or q.face in ('up', 'down') or q.w < 3: return c
        a = ax_(q); w = noise(q, 5, 70 + seed); t = .5 + .5 * math.sin(a * 1.1 + 2.4 * w + q.y * .12); return None if w > .8 and t > .75 else mix(c[:3], DR[3], .35 * max(0, t - .45))
    return cut(f)
bone('shroud', 'chest', (0, 50, 2)); sh = lambda k, p, r=(0, 0, 0), parent='shroud': bone(f'shroud_{k}', parent, p, r)
# 1-4: 両腕の袖 (腕の動きを毎コマなぞる)。骨の位置は腕の骨と同じ
for s, n, k in ((1, 'right', 1), (-1, 'left', 2)):
    for b, kk in ((f'{n}_arm', k), (f'{n}_forearm', k + 2)):
        R, p = world(M, b); bone(f'shroud_{kk}', 'shroud', fl(p), euler(R)); d = np.array(M.bones[f'shroud_{kk}']['origin']) - np.array(M.bones[b]['origin'])
        def B_(name, a, z, paint, d=d, kk=kk, s=s): a, z = mm(s, a, z); C(f'shroud_{kk}', name, fl(d + a), fl(d + z), (lambda p_, d: (lambda f: (setattr(f, 'cut', getattr(p_, 'cut', 0)), f)[1])(lambda q: (setattr(q, 'x', (q.x - d[0]) * s), setattr(q, 'y', q.y - d[1]), setattr(q, 'z', q.z - d[2]), p_(q))[3]))(paint, d))
        c = n[0]
        if kk <= 2: B_(f'sv_a{c}', (12, 34, -5), (22.25, 51, 5.2), smoke(.3, 34, 6, 1)); B_(f'sv_b{c}', (20.75, 30.2, -4.5), (23.25, 49.8, 5), smoke(.6, 30, 9, 2)); B_(f'sv_c{c}', (13, 29, 4.6), (22, 49, 6.4), smoke(.4, 29, 9, 3))
        else: B_(f'sw_a{c}', (14, 15, -5), (24, 33.5, 5.2), smoke(.2, 15, 8, 4)); B_(f'sw_b{c}', (22.8, 12, -4), (24.8, 31, 4.75), smoke(.5, 12, 9, 5)); B_(f'sw_c{c}', (15, 12.5, 4.75), (23, 32, 6.5), smoke(.3, 12.5, 9, 6)); B_(f'sw_d{c}', (15.5, 12, -6.4), (22.5, 30, -4.6), smoke(.5, 12, 9, 7))
# 5-7: 肩と背のかたまり
sh(5, (0, 52, 4)); C('shroud_5', 'so_y', (-17, 45, -7.5), (17, 55.5, 10.75), smoke(.4, 45, 4, 8)); C('shroud_5', 'so_h1', (-13.75, 50.5, -5.5), (13.75, 62.25, 14.25), smoke(.6, 50.5, 3, 9), (10, 0, 0), (0, 52, 4)); C('shroud_5', 'so_h2', (-9.75, 59, -3), (9.75, 66.75, 11.75), smoke(.8, 59, 2, 10), (14, 0, 0), (0, 58, 4))
for s, n in side2(): C('shroud_5', f'so_s{n[0]}', *mm(s, (10, 42.5, -6.75), (22.25, 56, 7.75)), smoke(.7, 42.5, 4, 11), (0, 0, -8 * s), (15.5 * s, 49, 0)); C('shroud_5', f'so_t{n[0]}', *mm(s, (11.5, 55, -4.75), (20, 60, 5.75)), sm(1., 2), (0, 0, -8 * s), (15.5 * s, 49, 0))
S('shroud_5', 'so_f', (4.75, 41, -14.75), (16.5, 55.75, -6.25), smoke(.6, 41, 4, 17)); flip(M, 'so_sr', 'so_sl'); flip(M, 'so_tr', 'so_tl')
sh(6, (0, 58, 14), (-14, 0, 0)); sh(7, (0, 38, 14.5), (-10, 0, 0), 'shroud_6'); C('shroud_6', 'sb_1', (-14, 37, 13.75), (14, 60, 14.5), smoke(.3, 37, .5, 12)); C('shroud_7', 'sb_2', (-15, 14, 13.7), (15, 38.5, 14.45), smoke(.1, 14, 11, 13, 2.4))
for k, (x, y0, y1, w, z, a) in enumerate(((-9.5, 24, 57, 9, 15.6, 5), (9.5, 27, 58, 9, 15.6, -4), (0, 20, 55, 10, 16.6, 2), (-4.5, 38, 61, 8, 17.8, -6), (5, 41, 61, 8, 17.8, 5))): C('shroud_6', f'sf_{k + 1}', (x - w / 2, y0, z), (x + w / 2, y1, z + .5), smoke(.9 + .25 * (k % 3), y0, 13, 30 + k, 1.8), (-3, 0, a), (x, y1, z))
for s, n, k in ((1, 'r', 8), (-1, 'l', 9)): sh(k, (13 * s, 55, 9), (-10, 34 * s, 8 * s)); C(f'shroud_{k}', f'sd_{n}', *mm(s, (6, 24, 8.8), (17, 56, 9.7)), smoke(.6, 24, 13, 14, 2.2)); k2 = k + 2; sh(k2, (12 * s, 51, -7), (10, -20 * s, 6 * s)); C(f'shroud_{k2}', f'se_{n}', *mm(s, (9.75, 27, -8.6), (17.5, 53, -7.7)), smoke(.6, 27, 13, 15, 2.))
flip(M, 'sd_r', 'sd_l'); flip(M, 'se_r', 'se_l')
# 12-: 立ちのぼる煙の房 (3節ずつ)
TND = []
for k, (x, y, z, rx_, rz_, w) in enumerate(((0, 62, 9, -30, 0, 6.5), (8, 59, 9, -46, -20, 5.5), (-8, 60, 8, -38, 24, 5.5), (16, 54, 1, -30, -26, 5.5), (-16, 54, 1, -24, 30, 5.5), (10, 53, 13, -70, -16, 5), (-10, 51, 13, -64, 20, 5), (20, 47, 3, -52, -52, 4.5), (-20, 48, 3, -46, 54, 4.5))):
    b = f'shroud_{12 + k}'; sh(12 + k, (x, y, z), (rx_, 0, rz_)); sd = 1 if x > 0 else -1; L = 5.5 + .5 * (k % 3); ch = [b]; C(b, f'td{k + 1}_a', (x - w / 2, y - 2, z - w / 2), (x + w / 2, y + L, z + w / 2), sm(.7, k)); y2 = y + L - 1
    for m, (g, r, q_) in enumerate(((.76, 24, -20), (.54, 30, -26), (.32, 38, -18))): b2 = f'{b}{"bcd"[m]}'; bone(b2, ch[-1], (x, y2, z), (r, 25 * sd, q_ * sd)); v = max(1, round(w * g * 2) / 2); l2 = L * (.95 - .1 * m); C(b2, f'td{k + 1}_{"bcd"[m]}', (x - v / 2, y2 - .5, z - v / 2), (x + v / 2, y2 + l2, z + v / 2), sm(1. + .35 * m, k)); y2 += l2 - .8; ch.append(b2)
    TND.append(ch)
M.TND = TND
import palace_boss as Z; Z.eater_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'eater', None))
