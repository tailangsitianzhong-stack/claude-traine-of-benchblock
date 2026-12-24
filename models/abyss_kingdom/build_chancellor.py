#!/usr/bin/env python3
"""深淵の魂術宰相 abyss_priest: 高い宝冠をかぶった骸骨の術師。法衣の裾は魂の火に溶け、火の輪の上に浮く。右手に水晶の杖、左手に術の円、まわりに灯籠。"""
from abyss import *
M = Model('abyss_priest', 256, 2, SH, uvh=128); C, S, bone = M.C, M.S, M.bone; M.pad = 1
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 22, 0)); bone('chest', 'body', (0, 24, 0)); bone('head', 'chest', (0, 32.5, 0)); bone('robe_front', 'body', (0, 22.5, -3)); bone('robe_back', 'body', (0, 22.5, 3)); bone('cape', 'chest', (0, 31, 3.5), (-8, 0, 0))
for s, n in ((1, 'right'), (-1, 'left')): bone(f'{n}_arm', 'chest', (6.75 * s, 30.5, 0)); bone(f'{n}_forearm', f'{n}_arm', (6.75 * s, 24.25, 0)); bone(f'{n}_sleeve', f'{n}_forearm', (6.75 * s, 22, 0)); bone(f'{n}_leg', 'body', (3.5 * s, 22.5, 0)); bone(f'{n}_sash', 'chest', (4 * s, 30, -4.4), (0, 0, 5 * s))
RT, LT = np.array([13, 24.5, -5]), np.array([-13.5, 26, -6.5]); limb(M, 'right_arm', 'right_forearm', (6.75, 17.5, 0), RT, (.8, -1, .3)); limb(M, 'left_arm', 'left_forearm', (-6.75, 17.5, 0), LT, (-.8, -1, .3))
pc = lambda l=0.: soft(PC, l); edgy = lambda p, w=1, **k: rim(p, IS, w, **k)
# ---- 骸骨と宝冠
skull(M, 'head', (0, 33, 0), 1)
C('head', 'band', (-4.5, 39.5, -4.5), (4.5, 42.5, 4.5), lambda q: ramp(IS, 3) if q.face in ('up', 'down') or q.j in (0, q.h - 1) else ramp(PC, 2) if (q.i // 2) % 3 == 0 else ramp(IS, 2.4))
C('head', 'mitre', (-4, 42.5, -3.75), (4, 46, 3.75), pc(.2)); C('head', 'mitre_b', (-3, 46, -3.25), (3, 48, 3.25), pc(.4)); C('head', 'mitre_c', (-2, 48, -2.5), (2, 49, 2.5), pc(.6)); C('head', 'plate', (-1.75, 42, -5), (1.75, 49.5, -3.5), isl); C('head', 'plate_t', (-1, 49.5, -4.75), (1, 51, -3.25), isl); C('head', 'plate_tt', (-.5, 51, -4.5), (.5, 52, -3.5), isl)
C('head', 'gem_a', (-1.75, 39, -5.75), (1.75, 42.5, -4.25), gemsq(IS)); C('head', 'gem_b', (-1, 43.25, -5.5), (1, 45.25, -4.75), gemsq(IS)); C('head', 'gem_c', (-1, 46.5, -5.5), (1, 48.5, -4.75), gemsq(IS))
for k, z in enumerate((-4.6, 3.6)): S('head', f'post_{k + 1}', (3.75, 41, z), (4.75, 48.5, z + 1), isl)
C('chest', 'neck', (-2.25, 29.5, -2), (2.25, 33, 2), tone(BO, (2, 2), .8))
# ---- 立ち襟、肩、胴
S('chest', 'collar', (3, 29, -4), (4, 35, 2.5), edgy(soft(TL, .2)), (0, 0, -24), (3.5, 29, 0)); C('chest', 'collar_b', (-4.5, 29, 2.5), (4.5, 34.5, 3.5), edgy(soft(TL, .2)), (12, 0, 0), (0, 29, 3)); S('chest', 'collar_f', (2.5, 28.5, -5), (4, 34.5, -4), isl, (14, 0, -22), (3, 28.5, -4.5))
S('chest', 'sh_a', (3.5, 28.5, -3.75), (8, 31.5, 3.75), edgy(pc(.2)), (0, 0, -8), (4, 30, 0)); S('chest', 'sh_b', (7.5, 28.75, -3.25), (10.5, 31, 3.25), edgy(pc(.4)), (0, 0, 6), (7.5, 30, 0)); S('chest', 'sh_c', (10, 30, -2.5), (11.25, 34.5, 2.5), isl, (0, 0, 6), (7.5, 30, 0)); S('chest', 'sh_d', (9.25, 33.5, -2.25), (10.5, 34.75, 2.25), isl, (0, 0, 6), (7.5, 30, 0))
C('chest', 'chest_in', (-4.5, 23.5, -2.5), (4.5, 30, 3), ember.cloth(PC, -.4)); S('chest', 'gem_s', (2.75, 27.5, -5.5), (5.25, 30, -4.25), gemsq(IS)); C('chest', 'gem_m', (-1.5, 26, -4.5), (1.5, 29, -3.25), gemsq(IS)); C('chest', 'sternum', (-.75, 23.5, -3.75), (.75, 26.5, -2.5), tone(BO, (1, 2), 2.2))
for k, y in enumerate((27.75, 26, 24.25)): S('chest', f'rib_{k + 1}', (.5, y, -3.5), (4.75 - .4 * k, y + .9, -2), tone(BO, (2, 1), 2.4 - .3 * k), (0, 0, -8), (0, y, -3))
bone('heart', 'chest', (0, 24, -2)); C('heart', 'heart_a', (-2.25, 22.75, -3), (2.25, 24.25, -1.5), lambda q: glowc(2.5 + 2 * rnd(q.i, q.j)) if rnd(q.i // 2, q.j // 2, 5) > .4 else ramp(TL, .3))
C('body', 'belt', (-4.75, 21.5, -3.25), (4.75, 23.5, 3.25), lb); C('body', 'buckle', (-1.5, 21, -4.5), (1.5, 24, -3), gemsq(IS)); C('body', 'hip', (-4.25, 18, -2.75), (4.25, 21.75, 2.75), ember.cloth(PC, -.4))
# ---- 帯 (端は二又に裂ける)
def sashp(y0):
    def f(q):
        if q.face not in ('north', 'south'): return None if q.face == 'down' else ramp(IS, 1.6)
        e = edge(q)[0]; c = abs(q.i + .5 - q.w / 2)
        if q.y - y0 < 3.2 - c * .9 + 1.2 * rnd(q.i, 3): return None
        return ramp(IS, 2.8 - .8 * (e == 0) + (rnd(q.i, q.j // 2) - .5) * .8) if e < 2 or q.y < y0 + 4 else glowc(2.6) if rnd(q.i // 2, q.j // 3, 7) > .93 else pc(.5)(q)
    f.cut = True; return f
S('right_sash', 'sash', (2.5, 18, -4.75), (5.5, 28, -4.25), edgy(pc(.4), sides='s')); bone('right_sash_low', 'right_sash', (4, 18.25, -4.5), (0, 0, 14)); bone('left_sash_low', 'left_sash', (-4, 18.25, -4.5), (0, 0, -14)); S('right_sash_low', 'sash_low', (2.5, 9.25, -4.75), (5.5, 18.25, -4.25), sashp(9.25))
# ---- 法衣の裾: まわりに並ぶ裂けた布と、中の魂の火
rb = lambda L, a, s, l=0.: soulrag(PC, 22.5 - L, a, 14, s, 1, l); O = (0, 22.5, 0)
panel(M, 'robe_front', 'rf', O, 3.4, 0, 4, 4, 13, torn(edgy(pc(.2), sides='s'), 9.5, 4, 1, 2))
for s, n in ((1, 'right'), (-1, 'left')):
    for k, (a, t, w, L) in enumerate([(30, 11, 4.5, 15), (66, 17, 4.5, 16), (102, 18, 5, 17), (138, 13, 4.5, 15)]): panel(M, f'{n}_leg', f'rs_{n[0]}{k + 1}', O, 3.5, -a * s, t, w, L, soulrag((PC, TL)[k % 2], 22.5 - L, 6, 14.5, k + (s > 0) * 4, 1, .1))
panel(M, 'robe_back', 'rb', O, 3.6, 180, 9, 6, 16, soulrag(TL, 6.5, 6, 14, 12)); C('cape', 'cape', (-8.5, 9, 3.75), (6.5, 31, 4.25), soulrag(TL, 9, 9, 13, 15, 1, .15))
for k, (y0, y1, w) in enumerate([(12, 19, 5.5), (6.5, 13, 4), (1.5, 7.5, 2.75)]):
    b = f'soul_{k + 1}'; bone(b, 'body' if k == 0 else f'soul_{k}', (0, y1 - .5, 0)); w = round(w * 2) / 2
    def sp(q, y0=y0, y1=y1, k=k):
        v = 4.6 - .5 * k - 1.2 * abs((q.y - y0) / (y1 - y0) - .5) + (rnd(q.i // 2, q.j // 2, q.n) - .5) * 2.6; return None if min(edge(q)[0], 2) < 1 and rnd(q.j // 2, q.n, F(q)) > .6 else glowc(v)
    sp.cut = True; C(b, f'soul_{k + 1}a', (-w / 2, y0, -w / 2), (w / 2, y1, w / 2), sp, (0, 45 * k, 0), (0, y0, 0)); C(b, f'soul_{k + 1}b', (-w / 2 + .5, y0 + 1, -w / 2 + .5), (w / 2 - .5, y1 + .5, w / 2 - .5), sp, (0, 45 * k + 45, 0), (0, y0, 0))
bone('ring', 'root', (0, 0, 0)); firering(M, 'ring', 'fr', (0, 0, 0), 8, 10, 6, 5, 4)
for k, (x, y, z) in enumerate([(8, 9, -3), (-9, 11, 2), (-11.5, 7, -2), (10, 5, 3), (-8, 4.5, -6), (6, 3.5, -8)]): bone(f'spark_{k + 1}', 'root', (x, y, z), (0, 30 * k, 0)); C(f'spark_{k + 1}', f'spark_{k + 1}_c', (x - .5, y - .5, z - .5), (x + .5, y + .5, z + .5), lambda q, k=k: glowc(2 + k % 3))
# ---- 腕と袖
def cuff(q):
    if q.face == 'down': return VOID
    if q.face != 'up' and q.y < 20.5: return ramp(IS, 2.6) if q.y < 18.5 or rnd(q.i // 2, q.j // 2, q.n) > .62 else soft(TL, .4)(q)
    return ember.cloth(PC, 0)(q)
S('right_arm', 'arm', (5, 23.25, -2), (8.5, 30.5, 2), ember.cloth(PC, .1)); S('right_sleeve', 'sleeve', (4.5, 18, -2.75), (9, 25, 2.75), cuff); S('right_sleeve', 'sleeve_d', (5, 18, 2.5), (8.5, 23.5, 5), cuff); S('right_sleeve', 'sleeve_t', (5.25, 13.5, 3), (8.25, 18, 4.5), rag(TL, 13.5, 2.5, 7, 1, .2))
bn = lambda l=0.: soft(BO, l, k=3); C('right_forearm', 'hand_r', (5.5, 16.25, -1.4), (8, 19, 1.4), bn()); [C('right_forearm', f'finger_r{k + 1}', (5, 16, -1.5 + .75 * k), (6.5, 18, -.9 + .75 * k), bn(.5 - .5 * (k % 2))) for k in range(4)]
bone('left_hand', 'left_forearm', (-6.75, 17.5, 0)); R, _ = world(M, 'left_hand'); M.bones['left_hand']['rot'] = euler(R.T @ basis((-.5, .55, -.65), (.3, .6, .4))); hx = -6.75
C('left_hand', 'palm', (hx - 1.4, 16.5, -.6), (hx + 1.4, 19.5, .6), bn())
for k in range(4): C('left_hand', f'finger_l{k + 1}', (hx - 1.5 + .8 * k, 19.25, -.35), (hx - .9 + .8 * k, 21.5 + .5 * (k in (1, 2)), .35), bn(.4), (22 - 5 * k, 0, 7 - 5 * k), (hx - 1.2 + .8 * k, 19.25, 0)); C('left_hand', f'finger_t{k + 1}', (hx - 1.45 + .8 * k, 21.25 + .5 * (k in (1, 2)), -.3), (hx - .95 + .8 * k, 22.75 + .5 * (k in (1, 2)), .3), bn(.2), (22 - 5 * k, 0, 7 - 5 * k), (hx - 1.2 + .8 * k, 19.25, 0))
C('left_hand', 'thumb', (hx + 1.2, 17, 0), (hx + 1.9, 19.25, .6), bn(.3), (20, 0, -30), (hx + 1.4, 17, 0))
# ---- 術の円
def circ(R0, seed):
    def f(q):
        r = math.hypot(q.x - CC[0], q.y - CC[1]); a = math.atan2(q.y - CC[1], q.x - CC[0])
        for d, gap in ((R0, .16), (R0 - 1.5, .3), (R0 - 2.5, .5)):
            if abs(r - d) < .36: return None if rnd(int((a + 4) * 5), int(d * 4), seed) < gap else glowc(4 - .8 * rnd(q.i, q.j))
        return None
    return f
CC = np.array([-15, 28.5, -9.5]); bone('circle', 'root', CC, (0, 14, 0)); flat(M, 'circle', 'circle_a', CC - [5, 5, .25], CC + [5, 5, .25], circ(4.6, 1)); bone('circle_b', 'circle', CC + [0, 0, 1], (10, 30, 0)); flat(M, 'circle_b', 'circle_c', CC + [-4, -4, .75], CC + [4, 4, 1.25], circ(3.6, 2))
# ---- 杖
H = hold(M, 'staff', 'right_forearm', RT, (.08, 1, -.05), (-.1, 0, 1)); A = lambda n, a, z, p, b='staff', *r, **k: C(b, n, H + a, H + z, p, *r, **k)
A('haft', (-.75, -15.5, -.75), (.75, 11, .75), lambda q: ramp(PC, 2 - 1.2 * (q.j % 4 == 3) + (rnd(q.i, q.j) - .5) * .6) if q.y > H[1] - 8 else ramp(TL, 2.4 + (rnd(q.i, q.j) - .5))); A('foot', (-1.25, -16.5, -1.25), (1.25, -15, 1.25), isl); A('foot_gem', (-1, -18.5, -1), (1, -16.5, 1), lambda q: glowc(4.4 - .5 * q.j + (rnd(q.i, q.j) - .5)) if edge(q)[0] else ramp(IS, 2.4)); A('foot_tip', (-.5, -19.25, -.5), (.5, -18.5, .5), isl)
A('collar', (-1.25, 6.5, -1.25), (1.25, 8, 1.25), isl); A('block', (-2, 10, -1.75), (2, 12.5, 1.75), gemsq(IS)); A('block_t', (-1.25, 12.5, -1), (1.25, 13.75, 1), isl)
dk = metal(IS, lift=-.5)
for s, m in ((1, 'a'), (-1, 'b')):
    path(M, 'staff', f'fork_{m}', H + [.75 * s, 13, 0], [((1 * s, .35, 0), 1.25, 2.25), ((.75 * s, .9, 0), 1.25, 1.75), ((0, 1, 0), 1, 1.25)], lambda u: dk); path(M, 'staff', f'arch_{m}', H + [4.25 * s, 20, 0], [((-.1 * s, 1, 0), 1.25, 1.75), ((-1 * s, .55, 0), 1.25, 2.5), ((-1 * s, .3, 0), 1.25, 1.75)], lambda u: dk)
    bone(f'staff_chain_{m}', 'staff', H + [2 * s, 11.5, 0]); chain1(M, f'staff_chain_{m}', f'sc{m}_', [H + [2.75 * s, 11.5, 0], H + [2.75 * s, 4.5, 0]])
A('top_gem', (-1.25, 22.5, -1.25), (1.25, 25, 1.25), lambda q: ramp(IS, 3) if min(edge(q)) == 0 and rnd(q.i, q.j, 3) > .5 else glowc(4.2 + rnd(q.i, q.j) * .6)); A('top_tip', (-.75, 25, -.75), (.75, 26, .75), lambda q: glowc(3.4))
OC = H + [0, 17.5, 0]; bone('orb', 'staff', OC); C('orb', 'orb_a', OC - 1.75, OC + 1.75, lambda q: glowc(4.9 - 2 * (q.i + q.j) / 12 + (rnd(q.i, q.j) - .5) * .5), (0, 0, 45), [float(v) for v in OC]); C('orb', 'orb_b', OC - 1.5, OC + 1.5, lambda q: glowc(4.4 - rnd(q.i, q.j)), (45, 0, 45), [float(v) for v in OC])
bone('orb_ring', 'staff', OC, (12, 0, 9))
for k in range(8): a = 45 * k; panel(M, 'orb_ring', f'or_{k + 1}', OC, 4.25, a, 90, 2.5 + (k % 2), 1.25, lambda q: glowc(3.6 + rnd(q.i // 2, q.j, q.n)), .5)
# ---- まわりの灯籠
for k, (x, y, z) in enumerate([(10.5, 45.5, 5.5), (-10, 48, 5), (-17, 43.5, 3)]): b = f'lantern_{k + 1}'; bone(b, 'root', (x, y, z), (0, 20 * (k - 1), 0)); chain1(M, b, f'lc{k + 1}_', [(x, y, z), (x, y - 4.5, z)]); lamp(M, b, f'lamp{k + 1}', (x, y - 4.5, z), 2.5, 3, [mix(c, (20, 20, 30), .35) for c in IS])
burst_(M, 'fx_flash', (0, 26, 0), 3, [(math.sin(a) * r, y, math.cos(a) * r, w, w, 1) for a, r, y, w in ((0, 0, 0, 3), (1, 3, 2, 1.5), (2.1, 4, -2, 1.5), (3.3, 3, 3, 2), (4.4, 5, 1, 1.5), (5.4, 4, -3, 1.5), (.5, 6, 0, 1.5), (3.8, 6, -1, 1.5))])
if __name__ == '__main__':
    import abyss_small; finish(M, abyss_small.chancellor)
