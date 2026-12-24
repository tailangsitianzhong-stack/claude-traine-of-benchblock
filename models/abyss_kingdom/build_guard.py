#!/usr/bin/env python3
"""深淵の玉座の守護巨像 abyss_royal_guard: 王城の石で組まれた四本腕の巨像。両肩に折れた城の塔、胸の石の格子の奥に魂の火。右上の手に大槌、右下と左上の手に欠けた大鉈、左下は拳。"""
from abyss import *
M = Model('abyss_royal_guard', 512, 2, SH, uvh=256); C, S, bone = M.C, M.S, M.bone; M.pad = 1
st = lambda l=0., s=(7, 12), **k: rock(BS, 0, 0, lift=l, k=8, **{'crack': .2, 'seams': s, **k}); pl = lambda l=0., **k: rock(BS, 0, 0, lift=l, k=8, crack=.2, **k)
def lk(l=0., need=.55, seed=1): p = pl(l); return lambda q: (hot(q, seed, .05, need, 7) if q.face != 'down' else None) or p(q)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 24, 0)); bone('chest', 'body', (0, 30, 0)); bone('head', 'chest', (0, 47, -4)); bone('core', 'chest', (0, 37, -2)); bone('cloth_front', 'body', (0, 25, -7)); bone('cloth_back', 'body', (0, 25, 6))
for s, n in side2():
    bone(f'{n}_arm', 'chest', (15 * s, 45, 0)); bone(f'{n}_pauldron', 'chest', (13 * s, 47, 0)); bone(f'{n}_forearm', f'{n}_arm', (15 * s, 32, 0)); bone(f'{n}_arm2', 'chest', (11 * s, 36, -1)); bone(f'{n}_forearm2', f'{n}_arm2', (11 * s, 25, -1)); bone(f'{n}_leg', 'root', (6.5 * s, 24, 0)); bone(f'{n}_shin', f'{n}_leg', (6.5 * s, 14, 0)); bone(f'{n}_foot', f'{n}_shin', (6.5 * s, 4, 0)); bone(f'{n}_tower', 'chest', (14 * s, 48, 8), (-6, 0, -11 * s))
HR, HL, HR2, HL2 = np.array([27, 55.5, -9]), np.array([-28, 23, -9]), np.array([20.5, 21, -10]), np.array([-17, 25, -11])
limb(M, 'right_arm', 'right_forearm', (15, 18, 0), HR, (1, -.6, .1)); limb(M, 'left_arm', 'left_forearm', (-15, 18, 0), HL, (-1, 0, .6)); limb(M, 'right_arm2', 'right_forearm2', (11, 14, -1), HR2, (1, -.1, .6)); limb(M, 'left_arm2', 'left_forearm2', (-11, 14, -1), HL2, (-1, -.3, .6)); feet(M, 6.5, 4, lambda s: (10 * s, 4, -1.5 * s), 14)
# ---- 兜の頭
def face(q):
    if q.face == 'north':
        ax = abs(q.x); lo = 53.5 + max(0, ax - 1.5) * .3
        if 1.5 <= ax < 5 and lo - .5 <= q.y < lo + 2: return glowc(5) if lo <= q.y < lo + 1.5 and ax >= 2 else VOID
        if ax < 2 and 48.5 <= q.y < 52: return glowc(4.8) if (ax < 1.5 and (q.y < 50 or ax > .5) and q.y < 51.5) else VOID
        if q.y < 48.5 and ax < 4: return VOID
    return pl(.3)(q)
C('head', 'helm', (-6, 46, -10), (6, 59, 2), face); C('head', 'helm_ridge', (-1.25, 53, -11.25), (1.25, 62, 2.5), pl(.8)); S('head', 'helm_rib', (2.5, 57, -10.75), (5, 60.5, 2.5), pl(.6)); S('head', 'cheek', (2.75, 46, -11.25), (6.5, 53, -9), pl(.6)); S('head', 'cheek_s', (5.75, 46, -9), (7, 57, 1), pl(.2)); S('head', 'brow', (.75, 56, -11.75), (6.5, 57.75, -9.5), pl(1.), (0, 0, 10), (1, 56.5, -11)); C('head', 'chin', (-2.5, 45, -11), (2.5, 47.5, -8.5), pl(.5))
for s, m in ((1, 'r'), (-1, 'l')): path(M, 'head', f'horn_{m}', (6 * s, 56.5, -3), [((1 * s, .1, 0), 3.5, 3.5), ((.8 * s, 1, 0), 3, 3.5), ((-.1 * s, 1, 0), 2.25, 3.5), ((-.5 * s, 1, 0), 1.25, 2.5)], lambda u: soft(BS, .8 + .8 * u))
C('chest', 'neck', (-5, 42, -7), (5, 48, 4), void)
# ---- 胴: 石の格子の奥の火
fc = fires((0, 33, -6), 5.3, .38, 6); C('core', 'fire_a', (-9, 28.5, -4), (9, 43, 3), fc); C('core', 'fire_b', (-7, 27.5, -6), (7, 32, -3), lambda q: glowc(4.6 + .9 * (rnd(q.i // 2, q.j // 2, q.n) - .4))); C('chest', 'back', (-12, 28, 3), (12, 48, 10), st(0)); S('chest', 'side', (9, 32, -5), (12, 46, 4), st(0)); C('chest', 'beam', (-12, 43, -8), (12, 48, 3), pl(.3)); C('chest', 'beam_c', (-5.5, 41, -9.5), (5.5, 45, -7), pl(.6)); C('chest', 'beam_d', (-6.5, 45, -10), (6.5, 47, -7), pl(.9))
S('chest', 'post', (9, 40, -9.5), (13, 48, -5), lambda q: VOID if q.face == 'north' and 3 <= q.i < 5 and 5 <= q.j < 9 else pl(.6)(q)); C('chest', 'pillar', (-2, 31, -8), (2, 42, -5.5), st(.4, (5, 9))); C('chest', 'pillar_t', (-3.5, 38.5, -8.5), (3.5, 41.5, -6), pl(.6)); C('chest', 'pillar_d', (-1, 28.5, -7.5), (1, 31.5, -6), pl(.4))
for k, y in enumerate((38.5, 35, 31.5)): S('chest', f'rib_{k + 1}', (3.5 + .5 * k, y, -7.5), (11.5 - .5 * k, y + 1.75, -4.75), pl(.5), (0, 0, -6), (3, y, -6)); S('chest', f'rib_d{k + 1}', (6 + .5 * k, y - 2, -7), (7.5 + .5 * k, y + .5, -5), pl(.2))
GF = ['..#..#..', '..#..#..', '........', '.######.', '.#.##.#.']; C('body', 'belt', (-10, 24, -6), (10, 28.5, 6), st(.4, (9, 11))); C('body', 'belt_r', (-10.5, 27, -6.5), (10.5, 29, 6.5), pl(.8)); C('body', 'buckle', (-3.5, 23, -8), (3.5, 29, -6), art(pl(.9), GF, 2, 27.5, .5, {'#': void})); C('body', 'pelvis', (-7.5, 20.5, -4.5), (7.5, 24.5, 4.5), st(-.2)); C('cloth_front', 'tabard', (-4.5, 8, -7), (4.5, 24, -6.5), rag(TL, 8, 6, 3, 1, .3)); C('cloth_back', 'skirt_b', (-6, 8, 6), (6, 25, 6.5), rag(TL, 8, 7, 4, 1, .1))
# ---- 肩当て
for s, n in side2():
    b, m, r, o = f'{n}_pauldron', n[0], (0, 0, -20 * s), (13 * s, 47, 0); B = lambda nm, a, z, p: C(b, nm + m, *mm(s, a, z), p, r, o)
    B('pd_', (10.5, 44, -7.5), (24, 53, 7), lk(.2)); B('pd_t_', (11.5, 53, -6), (22, 55, 5.5), pl(.6)); B('pd_f_', (12, 45.5, -8.5), (23, 53, -7), lambda q: pl(.9)(q) if min(edge(q)) < 3 else lk(-.1, .4, 6)(q)); B('pd_d_', (12, 42, -6.5), (24.5, 44.5, 6), pl(.7))
    # 塔: 石積みの胴、張り出し、銃眼
    b = f'{n}_tower'; B = lambda nm, a, z, p: C(b, nm + m, *mm(s, a, z), p); xs = 14
    B('tw_', (xs - 5, 46, 3), (xs + 5, 66, 13), lambda q: VOID if q.face in ('north', 'south') and abs(q.i - q.w / 2 + .5) < 2 and 6 <= q.j < 14 else st(0, (6, 9))(q)); B('tw_c_', (xs - 6.5, 65, 1.5), (xs + 6.5, 70, 14.5), st(.3, (6, 9))); B('tw_v_', (xs - 5, 69.6, 3), (xs + 5, 70.2, 13), void)
    for k, (x, z) in enumerate([(-6.5, 1.5), (-1.75, 1.5), (3, 1.5), (-6.5, 11), (-1.75, 11), (3, 11), (-6.5, 6.25), (3, 6.25)]): B(f'mer_{k + 1}_', (xs + x, 70, z), (xs + x + 3.5, 73 - (rnd(k, s > 0) > .72) * 1.5, z + 3.5), pl(.6))
    for k, (x, z) in enumerate([(-6, 1.25), (4, 1.25)]): B(f'corb_{k + 1}_', (xs + x, 62.5, z), (xs + x + 2, 65.5, z + 2.5), pl(.2))
bone('back_fire', 'chest', (-6, 50, 7)); flame(M, 'back_fire', 'bf', (-6, 49, 7), 7, 11, 5, 2, 3); C('chest', 'back_block', (-10, 46, 4), (-3, 50, 11), pl(.2))
for n, bb, p, L, w in (('right_lantern', 'right_tower', (7, 65, 1), 8, 4), ('left_lantern', 'left_tower', (-22, 68, 1), 11, 5)):
    hangchain(M, bb, n, p, L, IS, 2.5, 4.5, 1); q = np.array(p, float) - [0, L, 0]; lamp(M, n, n + '_l', q, w, w + 1, IS, post=1)
C('left_tower', 'lan_arm', (-23, 67, .25), (-20, 69, 1.75), isl); hangchain(M, 'left_tower', 'tower_chain', (-11, 64, 1), 12, IS, 2.5, 4.5, 1)
# ---- 上の腕 (左は棘と鎖を巻く)
S('right_arm', 'arm', (11, 31, -4.5), (19, 46, 4.5), st(.1)); S('right_forearm', 'elbow', (10.5, 29, -5.25), (19.5, 34, 5.25), pl(.5)); S('right_forearm', 'fore', (10.5, 21, -5), (19.5, 30, 5), st(.2)); S('right_forearm', 'wrist', (10, 20, -5.5), (20, 22.5, 5.5), pl(.7)); S('right_forearm', 'hand', (11.5, 14, -4), (18.5, 20.5, 4), pl(.1))
for k in range(4): S('right_forearm', f'finger_{k + 1}', (10, 14, -4.4 + 2.2 * k), (13, 19, -2.5 + 2.2 * k), pl(.7 - .4 * (k % 2)))
for k, (x, y, z, d) in enumerate([(-19, 32, 0, (-1, .3, 0)), (-19, 27, -3, (-1, .1, -.4)), (-19, 27, 3, (-1, .1, .4)), (-17, 34, 4, (-.4, .7, .8))]): path(M, 'left_forearm', f'aspike_{k + 1}', (x, y, z), [(d, 2.5, 3), (np.array(d) + [0, .4, 0], 1.5, 2)], lambda u: soft(BS, .6 + u))
cw = lambda q: ramp(IS, 2.8 - .8 * (q.j == 3)) if q.i % 6 < 5 and not (q.j in (1, 2) and q.i % 6 in (1, 2, 3)) else ramp(BS, .3)
for k, y in enumerate((23.5, 26.5)): C('left_forearm', f'awrap_{k + 1}', (-20, y, -5.5), (-10, y + 2, 5.5), cw)
# ---- 下の腕
S('right_arm2', 'arm2', (8, 24, -4), (14, 37, 2), st(0)); S('right_forearm2', 'elbow2', (7.5, 22.5, -4.75), (14.5, 26.5, 2.75), pl(.4)); S('right_forearm2', 'fore2', (7.5, 16, -4.5), (14.5, 23.5, 2.5), st(.2)); S('right_forearm2', 'wrist2', (7, 15, -5), (15, 17, 3), pl(.7)); S('right_forearm2', 'hand2', (8.25, 10.5, -4), (13.75, 15.5, 2), pl(.1))
for k in range(4): S('right_forearm2', f'finger2_{k + 1}', (7, 10.5, -4.3 + 1.65 * k), (9.5, 14.5, -2.9 + 1.65 * k), pl(.7 - .4 * (k % 2)))
for s, n in side2(): hangchain(M, f'{n}_forearm', f'{n}_wrist_chain', (19 * s, 21, 2), 13, IS, 2.5, 4.5, 1); hangchain(M, f'{n}_forearm2', f'{n}_wrist_chain2', (13 * s, 15.5, 2), 11, IS, 2.5, 4.5, 1)
# ---- 脚
S('right_leg', 'thigh', (2, 13, -5), (11, 24, 5), st(0)); S('right_shin', 'knee', (2.25, 11, -7), (10.75, 17.5, -3), pl(.6)); S('right_shin', 'shin', (1.75, 4, -5), (11.25, 14, 5.5), st(.2)); S('right_foot', 'foot', (1, 0, -6), (12, 5.5, 7), st(0)); S('right_foot', 'heel', (1.5, 0, 6), (11.5, 3.5, 9), pl(.1))
for k in range(3): S('right_foot', f'toe_{k + 1}', (.75 + 3.9 * k, 0, -11), (4.25 + 3.9 * k, 4.25, -5.5), pl(.5)); S('right_foot', f'toen_{k + 1}', (1 + 3.9 * k, 0, -13), (4 + 3.9 * k, 2.75, -10.75), pl(.3))
# ---- 大槌
H = hold(M, 'hammer', 'right_forearm', HR, (-.7, .7, -.12), (.1, .2, 1)); A = lambda n, a, z, p, *r: C('hammer', n, H + a, H + z, p, *r)
A('haft', (-1.5, -11, -1.5), (1.5, 20, 1.5), grain(LB, .2)); A('butt', (-2.75, -16, -2.75), (2.75, -10.5, 2.75), lambda q: ramp(IS, 3.8) if min(edge(q)) >= 4 else isl(q)); A('neck_h', (-2.75, 14, -2.75), (2.75, 19, 2.75), lambda q: ramp(IS, 3.8) if min(edge(q)) >= 4 else isl(q))
hb = lambda l, sd, need=.42: (lambda q: hot(q, sd, .075, need, 6) or pl(l)(q)); A('head_m', (-6, 19, -5), (6, 27, 5), hb(-.2, 3)); A('head_a', (-9.5, 18, -6.5), (-3, 28, 6.5), hb(.2, 4)); A('head_b', (3, 18, -6.5), (9.5, 28, 6.5), hb(.2, 7)); A('head_c', (-12, 19.5, -5), (-9, 26.5, 5), hb(0, 8)); A('head_d', (9, 19.5, -5), (12, 26.5, 5), hb(0, 9)); A('head_t', (-3.5, 26, -4), (3.5, 28.5, 4), pl(.4))
hf = H + [-11.5, 24, 0]; bone('hammer_fire', 'hammer', hf); upright(M, 'hammer_fire'); R, t = world(M, 'hammer'); flame(M, 'hammer_fire', 'hf', hf, 10, 11, 8, 2, 4)
# ---- 大鉈: ローカル +Y が切っ先、-X が刃
def cleaver(b, H, L, k):
    A = lambda n, a, z, p, *r: C(b, n + k, H + a, H + z, p, *r); q_ = lambda l=0.: ar(l, k=4)
    A('cg_', (-1.25, -5, -1.25), (1.25, 4, 1.25), lb); A('cp_', (-1.75, -8, -1.75), (1.75, -4.75, 1.75), isl); A('cu_', (-5, 4, -1.75), (5, 6.5, 1.75), q_(.5)); A('cu2_', (-6.5, 5.5, -1.25), (-4, 9, 1.25), q_(.7)); A('cu3_', (4, 2.5, -1.25), (6.5, 6, 1.25), q_(.7)); A('gem_', (-2, 3.5, -2.25), (2, 7.5, 2.25), gemsq(AR, 1, 5), (0, 0, 45), [float(v) for v in H + [0, 5.5, 0]])
    n = 5; g = (L - 6) / n
    for i in range(n): w = (-4 - .7 * i, 3 - .35 * i); y = 6 + round(g * i * 2) / 2; y1 = 6 + round(g * (i + 1) * 2) / 2; A(f'cb{i + 1}_', (round(w[0] * 2) / 2, y, -.9 + .05 * (i % 2)), (round(w[1] * 2) / 2 - (i % 2) * .5, y1 + (.01 if i < n - 1 else 0), .9 - .05 * (i % 2)), lambda q: (hot(q, 5, .05, .62, 5) if q.face in ('north', 'south') else None) or q_(.1)(q))
    def ed(q):
        if q.face not in ('north', 'south'): return None
        y, x = q.y - H[1], q.x - H[0]; u = (y - 7) / (L - 5); xe = -5.5 - 3 * u - 1.2 * ((y / 2.5) % 1); 
        if x < xe or (y > L - 1 and x > -9 + (L + 3 - y) * 2.2): return None
        return ramp(IS, 3.7 + (rnd(q.i // 2, q.j // 2) - .5) * .9 - (1.2 if x > xe + 2 else 0))
    ed.cut = True; A('ce_', (-10, 7, -.25), (0, L + 2, .25), ed)
    for i, y in enumerate((14, 20, 26)):
        if y < L - 3: A(f'cn{i + 1}_', (1.5, y, -.6), (3.5 - .3 * i, y + 1.75, .6), q_(.8))
E1 = hold(M, 'blade_low', 'right_forearm2', HR2, (.78, .52, -.35), (.3, .15, 1)); cleaver('blade_low', E1, 27, 'a'); E2 = hold(M, 'blade_up', 'left_forearm', HL, (.82, -.42, -.4), (.3, -.1, 1)); cleaver('blade_up', E2, 31, 'b')
import abyss_big; abyss_big.guard_fx(M)
if __name__ == '__main__': finish(M, abyss_big.guard)
