#!/usr/bin/env python3
"""ボス kessho_knight_lord: 背に結晶の山を負う、鎖を巻かれた骸骨の巨人。右は結晶のかぎ爪、左手に鎖でつながった大斧。1ユニット = 1ドット。"""
from kessho import *
ember.BIG = True
M = Model('kessho_knight_lord', 256, 2, SHADE_, uvh=512); bone = M.bone; M.pad = 1
def C(*a, **k): M.C(*a, **{'dens': 1, **k})
def S(*a, **k): M.S(*a, **{'dens': 1, **k})
def X(b, n, p, d, w, L, tip=None, tw=20, sink=1): cryst(M, b, n, p, d, w, L, tip, tw, sink, CR, 1)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 30, 0)); bone('chest', 'body', (0, 37, 0)); bone('head', 'chest', (0, 55, -10)); bone('jaw', 'head', (0, 53, -12), (-6, 0, 0)); bone('core', 'chest', (0, 45, -9)); bone('crag', 'chest', (0, 58, 9))
for s, n in ((1, 'right'), (-1, 'left')):
    bone(f'{n}_arm', 'chest', (19 * s, 55, -1)); bone(f'{n}_pauldron', 'chest', (19 * s, 55, -1), (0, 0, 4 * s)); bone(f'{n}_forearm', f'{n}_arm', (19 * s, 38, -1)); bone(f'{n}_leg', 'root', (8.5 * s, 29, 0)); bone(f'{n}_shin', f'{n}_leg', (8.5 * s, 16.5, 0)); bone(f'{n}_foot', f'{n}_shin', (8.5 * s, 5, 0)); bone(f'cloth_{n}', 'body', (9.5 * s, 31, 0), (0, 0, 14 * s))
bone('cloth_front', 'body', (0, 30, -9), (4, 0, 0)); bone('cloth_back', 'body', (0, 30, 8), (-7, 0, 0))
HR, HL = np.array([32, 21, -8.]), np.array([-26, 28.5, -14.]); limb(M, 'right_arm', 'right_forearm', (19, 17, -1), HR, (1, -.1, .5)); limb(M, 'left_arm', 'left_forearm', (-19, 17, -1), HL, (-1, -.2, .6))
for s, n in ((1, 'right'), (-1, 'left')): Fs = limb(M, f'{n}_leg', f'{n}_shin', (8.5 * s, 5, 0), (14.5 * s, 5.5, 0), (.6 * s, 0, -1)); M.bones[f'{n}_foot']['rot'] = euler(Fs.T @ rot((0, -12 * s, 0)))
rk = lambda lift=0., crack=.14, k=6., gem=0.: facet(BS, k, crack, lift, gem=gem, seam=1); gf = lambda inner=None, w=2: framed(inner or rk(-.1, .2), GO, w); steel = iron(.15, '', -.6); link_ = tone([(44, 34, 38), (74, 60, 62), (112, 95, 93), (156, 138, 132)], (1, 1), 1.7); joint = raw(.4, FL, 4)
# ---- 頭: 骨の顔。大きく開いた口が燃える
def skull(q):
    if q.face != 'north': return bone_(q)
    ax = abs(q.x); lo = 57.5 + (ax - 1.5) * .35
    if 1.5 <= ax < 5.75 and lo <= q.y < lo + 2.75: return glowc(4.6) if 2.5 <= ax < 4.5 and lo + .5 <= q.y < lo + 2.25 else ramp(FL, .3)
    if ax < 1.25 and 54.5 <= q.y < 57.25 and ax < (57.5 - q.y) * .6: return VOID
    if q.y > 61 and ax < 1: return glowc(2)
    return bone_(q)
C('head', 'skull', (-6.5, 53.5, -20), (6.5, 64, -8), skull, dens=2); C('head', 'cranium', (-5, 64, -18), (5, 66, -9), bone_); S('head', 'brow', (.75, 60, -21.5), (6.75, 62, -19), tone(BN, (2, 1), 2.6), (0, 0, 16), (1, 60, -20)); S('head', 'cheek', (4.75, 51.5, -20.5), (7.5, 57.5, -12), bone_); S('head', 'cheek_sp', (7, 54, -13), (9, 58, -9), bone_, (0, 0, -20), (7, 56, -11)); C('head', 'nose_b', (-1, 57, -20.75), (1, 60, -19.5), tone(BN, (2, 1), 2.4))
C('head', 'throat', (-4.5, 47, -17), (4.5, 54, -9), lambda q: glowc(4.4 - .35 * abs(q.x) - .1 * abs(q.y - 50)) if q.face == 'north' else ramp(FL, .6), dens=2); C('head', 'neck', (-5.5, 47, -12), (5.5, 58, 0), joint)
for k, (x, L) in enumerate([(-5.75, 2.5), (-4.25, 4), (-2.25, 2), (-.5, 1.75), (1.25, 2), (3.25, 4), (5, 2.5)]): C('head', f'fang_{k + 1}', (x - .1, 54 - L, -20.25), (x + 1.15, 54.5, -19), fang(), dens=2)
C('jaw', 'jaw', (-5.5, 43.5, -20), (5.5, 47, -10), bone_); C('jaw', 'chin', (-3.5, 42, -20.75), (3.5, 45, -17), tone(BN, (2, 2), 1.5)); S('jaw', 'jaw_side', (4.75, 46, -16), (6.75, 53, -10), bone_)
for k, (x, L) in enumerate([(-5.4, 2), (-3.9, 3.5), (-1.75, 1.75), (.5, 1.75), (2.75, 3.5), (4.4, 2)]): C('jaw', f'tusk_{k + 1}', (x, 46.5, -20.25), (x + 1.15, 47 + L, -19), fang(), dens=2)
X('head', 'brow_cr', (0, 63, -19), (0, 1, -.35), 3, 4); X('head', 'brow_cr2', (1.9, 64.5, -17), (.4, 1, -.1), 2, 3); X('head', 'brow_cr3', (-1.9, 64.5, -17), (-.4, 1, -.1), 2, 2.5)
path(M, 'head', 'horn', (5.5, 62, -13), [((1, .05, .1), 6, 5), ((.85, .75, 0), 6, 5), ((.1, 1, 0), 5, 6), ((-.45, 1, 0), 4, 5), ((-.1, 1, 0), 3, 4), ((.1, 1, 0), 1, 3)], lambda u: lambda q: ramp(HN, .7 + 1.9 * u + (1. if q.j % 4 == 0 else 0) + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .8 + (.6 if edge(q)[0] == 0 else 0)) if u < .75 else lit(ramp(CR, 1.4 + 2 * (u - .75) * 4)), 1.5, True); path(M, 'head', 'horn_b', (5, 64.5, -12), [((.6, 1, 0), 3, 2.5), ((-.2, 1, 0), 2, 3)], horned(), 1, True)
# ---- 胴: 前かがみの岩の体。肋骨の奥と腹の割れ目が燃える
C('chest', 'trunk', (-13, 38, -7), (13, 52, 8), rk(0, .2)); C('chest', 'upper', (-16, 48, -10), (16, 60, 8), rk(.1, .16)); C('chest', 'hump', (-14, 46, 6), (14, 63, 14), rk(-.1, .1)); C('chest', 'hump_top', (-10, 58, 1), (10, 65, 12), rk(0, .12)); S('chest', 'trap', (6, 57, -8), (15, 62, 4), rk(.2, .12), (0, 0, -16), (8, 60, 0)); S('chest', 'pec', (.5, 49.5, -11.5), (12, 56, -8), rk(.4, .1), (0, 0, 9), (6, 53, -9))
def fire_(q): r = math.hypot(q.x * .9, q.y - 48.5); return glowc(max(.3, 4.8 - .42 * r + (noise(q, 3.2, 4) - .5) * 3.2))
C('core', 'fire', (-9, 39, -8.5), (9, 51, -6.5), fire_); C('core', 'fire_star', (-1.5, 47, -9.5), (1.5, 50, -8), lambda q: glowc(5), dens=2)
rb = tone(BS, (3, 1), 2.4)
for k, (y, x0, w, a) in enumerate([(47, 2, 10, 14), (44, 2.75, 9.5, 11), (41, 3.5, 8.5, 6)]): S('chest', f'rib_{k + 1}', (x0, y, -10.5), (x0 + w, y + 1.75, -8), rb, (0, 0, a), (x0 + w, y, -9)); S('chest', f'ribs_{k + 1}', (x0 + w - 1, y, -9.5), (x0 + w + 1, y + 2, 5), rb, (0, 0, a), (x0 + w, y, -9))
gut = facet(FL, 4, .9, -.6)
C('body', 'waist', (-9.5, 29, -6.5), (9.5, 40, 6.5), gut); C('body', 'pelvis', (-11, 26, -7), (11, 32, 7), rk(-.2, .1))
# 体の鎖
def strap(b, n, p, q, z, w=3): seg(M, b, n, (*p, z), (*q, z), w, 1.5, lambda c: chainv(c), over=.5, dens=2)
def chainv(q):
    """縦に続く鎖 (幅6ドット): 正面を向いた輪と、横を向いた輪が交互に並ぶ"""
    if q.face not in ('north', 'south') and q.w < 6: return None
    if q.face in ('up', 'down'): return None
    k = q.j % 9; m = min(q.i, q.w - 1 - q.i); c = m == q.w // 2 - 1
    if k < 6: return None if (k in (0, 5) and m == 0) or m >= 2 and 1 < k < 4 else ramp(LK, 3 - k * .3 if m == 0 or k in (0, 1) else 1.2)
    return ramp(LK, 2.2 if q.i < q.w / 2 else .6) if c else None
LK = [(44, 34, 38), (74, 60, 62), (112, 95, 93), (156, 138, 132)]
chainv.cut = False
strap('chest', 'ch_a', (-10, 60), (11, 40), -12.2); strap('chest', 'ch_b', (-9, 60), (-13.5, 41), -12); strap('chest', 'ch_c', (14, 41), (10.5, 39), -11); strap('chest', 'ch_back', (-12, 60), (12, 42), 14.8)
for k, (x0, y0, x1, y1) in enumerate([(-11, 33.5, -3, 30.5), (3, 30.5, 11, 33.5)]): strap('body', f'belt_ch{k}', (x0, y0), (x1, y1), -8.2)
C('body', 'belt', (-11.5, 30, -7.5), (11.5, 33.5, 7.5), leather); C('body', 'buckle', (-3.5, 26.5, -10.5), (3.5, 33.5, -8), lambda q: brass(q) if q.face != 'north' or min(edge(q)) < 3 else glowc(4.5 - .2 * (q.i + q.j - 6)), (0, 0, 45), (0, 30, -9), dens=2)
rust = cloth([(62, 28, 26), (92, 42, 36), (122, 58, 48), (152, 78, 64)], .3)
C('cloth_front', 'loin', (-5, 10, -9.5), (5, 30, -8.5), torn(rust, 10, 6, 1, 3)); C('cloth_back', 'loin_b', (-7, 9, 7.5), (7, 30, 8.5), torn(rust, 9, 6, 1, 4))
S('cloth_right', 'tasset', (3, 21.5, -9), (11, 31, -7), gf()); S('cloth_right', 'tasset_s', (10, 21, -7.5), (12, 31, 7), gf()); S('cloth_right', 'tasset_low', (5.5, 18, -8.5), (11, 23, -6.75), gf())
# ---- 背中の結晶の山
for k, (x, y, z, d, w, L) in enumerate([(-7, 62, 8, (-.18, 1, .12), 10, 21), (3, 63, 9, (.12, 1, .2), 7, 14), (9, 61, 8, (.4, 1, .15), 6, 11), (-12, 60, 10, (-.55, 1, .3), 7, 12), (-1, 62, 12, (-.05, 1, .75), 7, 14), (7, 58, 13, (.3, .7, 1), 6, 11), (-8, 57, 13, (-.35, .7, 1), 7, 12), (0, 52, 14, (0, .35, 1), 6, 10), (11, 53, 12, (.7, .3, 1), 5, 8), (-12, 52, 12, (-.8, .35, 1), 5, 8), (0, 64, 3, (.05, 1, -.15), 5, 8), (-4.5, 63.5, 1, (-.2, 1, -.3), 4, 6), (6, 63, 2, (.4, 1, -.25), 4, 6), (12.5, 60, 3, (.7, 1, -.1), 4, 6), (4, 47, 14, (.2, -.1, 1), 4, 6), (-5, 46, 14, (-.2, -.1, 1), 4, 6)]): X('crag', f'crag_{k + 1}', (x, y, z), d, w, L, None, 15 + 17 * k)
# ---- 肩当て: 金の枠と結晶。左が大きい
C('right_pauldron', 'pr', (13, 49, -9), (27, 60, 8), rk(.1, .2, gem=.25)); C('right_pauldron', 'pr_rim', (12, 48.5, -10.5), (15, 63, 9), brass); C('right_pauldron', 'pr_low', (15, 46, -10), (28.5, 50.5, 9), gf()); C('right_pauldron', 'pr_low2', (19, 43, -8), (28, 47, 7), gf(steel))
for k, a in enumerate([(20, 59, -1, (.3, 1, 0), 6, 9), (25.5, 57, 1, (.9, 1, .1), 5, 8), (27, 52.5, -3, (1, .35, -.2), 4, 6), (22, 57.5, -7, (.35, .9, -.8), 4, 5), (18, 59.5, 4, (.1, 1, .4), 4, 6)]): X('right_pauldron', f'prc_{k + 1}', a[:3], *a[3:], None, 21 * k)
C('left_pauldron', 'pl', (-29, 48.5, -10), (-13, 61, 9), rk(.1, .2, gem=.3)); C('left_pauldron', 'pl_rim', (-15.5, 48, -12), (-12, 65, 10), brass); C('left_pauldron', 'pl_low', (-31, 45.5, -11), (-15, 50, 10), gf()); C('left_pauldron', 'pl_low2', (-30, 41.5, -9), (-20, 46.5, 8), gf(steel)); C('left_pauldron', 'pl_gem', (-17.5, 48, -13), (-11.5, 54, -11), lambda q: brass(q) if q.face != 'north' or min(edge(q)) < 3 else glowc(4.3 - .25 * (q.i + q.j - 6)), (0, 0, 6), (-14.5, 51, -12), dens=2)
for k, a in enumerate([(-24, 60, 0, (-.55, 1, 0), 8, 14), (-19, 60.5, -4, (-.1, 1, -.3), 5, 7), (-28, 57, -2, (-1, .75, -.1), 5, 9), (-29, 52, 3, (-1, .35, .2), 4, 6), (-22, 57, -10, (-.2, .6, -1), 4, 4), (-26, 55, -9, (-.6, .5, -1), 4, 4), (-20, 60, 6, (-.3, 1, .5), 5, 8)]): X('left_pauldron', f'plc_{k + 1}', a[:3], *a[3:], None, 21 * k)
# ---- 腕
S('right_arm', 'arm_up', (14, 38, -6), (24, 54, 5), rk(.05, .3)); S('right_arm', 'arm_bulge', (13.5, 42, -7), (25, 50, 6), rk(.25, .2)); S('right_forearm', 'elbow', (15, 34, -5), (23, 41, 3.5), joint)
C('right_forearm', 'fa_r', (13.5, 20, -6.5), (24.5, 36, 4.5), facet(CR, 6, .15, -.6)); C('left_forearm', 'fa_l', (-24.5, 20, -6.5), (-13.5, 36, 4.5), facet(CR, 6, .15, -.6))
for k, a in enumerate([(22, 32, -1, (.5, 1, 0), 6, 13), (24, 27, -2, (.8, 1, -.1), 5, 10), (24, 22, 0, (1, .7, .1), 4, 8), (17, 31, -5, (-.1, 1, -.5), 4, 7), (21, 26, -6, (.3, .9, -.8), 4, 6), (15, 25, -5, (-.5, .8, -.6), 4, 6), (18, 28, 4, (0, .9, .9), 5, 8), (13.5, 30, -1, (-1, .8, 0), 4, 6), (23, 24, 4, (.8, .8, .8), 4, 7)]): X('right_forearm', f'far_{k + 1}', a[:3], *a[3:], None, 19 * k)
for k, a in enumerate([(-22, 33, -1, (-.5, 1, 0), 6, 12), (-17, 33, -5, (.15, 1, -.4), 5, 9), (-24, 30, 0, (-.9, 1, .1), 4, 7), (-20, 32, 4, (-.2, 1, .7), 5, 8), (-14, 32, 0, (.7, 1, 0), 4, 6)]): X('left_forearm', f'fal_{k + 1}', a[:3], *a[3:], None, 19 * k)
for k, (y, a) in enumerate([(29.5, 9), (26, -8), (22.5, 5)]):
    for f_, (p, q, n_) in enumerate([((-25.6, y, -7.2), (-12.4, y, -7.2), (0, 0, 1)), ((-25.6, y, 5.2), (-12.4, y, 5.2), (0, 0, 1)), ((-25.4, y, -7.4), (-25.4, y, 5.4), (1, 0, 0)), ((-12.6, y, -7.4), (-12.6, y, 5.4), (1, 0, 0))]): seg(M, 'left_forearm', f'wrap_{k}{f_}', np.array(p) + [0, math.tan(math.radians(a)) * (p[0] + 19), 0], np.array(q) + [0, math.tan(math.radians(a)) * (q[0] + 19), 0], 3, 1, chainv, n_, .4, 2)
# 右手: 3節のかぎ爪
bone('claw', 'right_forearm', (19, 19, -1)); C('claw', 'palm', (13.5, 13, -6), (24.5, 21, 4), facet(HN, 5, .1, .2)); X('claw', 'palm_c1', (22, 19, -5), (.4, .3, -1), 4, 3); X('claw', 'palm_c2', (17, 19, -5.5), (-.2, .4, -1), 4, 3)
for k, (x, z, a, t) in enumerate([(24, -4.5, -6, 8), (24.5, -.5, -8, 2), (23.5, 3.5, -6, -6), (14, -4.5, 22, 16)]):
    f = f'talon_{k + 1}'; bone(f, 'claw', (x, 14.5, z), (t, 0, -a if k < 3 else -a)); C(f, f'{f}_a', (x - 2, 9, z - 2), (x + 2, 15.5, z + 2), facet(HN, 4, 0, .5)); bone(f + 'b', f, (x, 9.5, z), (10, 0, -22 if k < 3 else 26)); C(f + 'b', f'{f}_b', (x - 1.75, 4, z - 1.75), (x + 1.75, 10, z + 1.75), facet(HN, 4, 0, .8)); cryst(M, f + 'b', f'{f}_c', (x, 5, z), (-.25 if k < 3 else .25, -1, -.15), 4, 5, 4, 0, 1, CR, 1)
# 左手: 斧を握る拳
C('left_forearm', 'fist', (-25, 12.5, -7), (-13.5, 21, 4), facet(HN, 5, .1, .1))
for k in range(4): x = -23.6 + 2.75 * k; C('left_forearm', f'knuckle_{k + 1}', (x - 1.25, 12, -8.75), (x + 1.25, 18, -5), facet(HN, 4, 0, .6)); cryst(M, 'left_forearm', f'kn_c{k + 1}', (x, 18, -8), (0, .8, -1), 2, 2.5, None, 0, 1, CR, 1)
# ---- 脚
S('right_leg', 'thigh', (2.5, 15, -6.5), (14.5, 30, 6), rk(.05, .2)); S('right_shin', 'calf', (3.5, 5, -5), (13.5, 18, 5.5), rk(-.1, .22)); S('right_shin', 'greave', (3, 5.5, -7), (14, 13, -3), rk(.45, .1)); S('right_shin', 'greave_t', (2.5, 11.5, -8), (14.5, 15.5, -2.5), rk(.6, .1)); X('right_shin', 'knee_r', (8.5, 14.5, -5.5), (.1, 1, -.35), 8, 7, 3); X('left_shin', 'knee_l', (-8.5, 14.5, -5.5), (-.1, 1, -.35), 7, 6, 3); X('right_shin', 'knee_r2', (12, 14, -5), (.6, 1, -.3), 4, 4); X('left_shin', 'knee_l2', (-12, 14, -5), (-.6, 1, -.3), 4, 4)
S('right_foot', 'foot', (2.5, 0, -7.5), (14.5, 6.5, 6.5), rk(0, .15))
for s, n in ((1, 'right'), (-1, 'left')):
    for k, (x, a) in enumerate([(4.5, -.3), (8.5, 0), (12.5, .3)]): C(f'{n}_foot', f'toe_{n[0]}{k + 1}', (x * s - 2, 0, -11), (x * s + 2, 4, -6.5), facet(HN, 4, 0, .3)); seg(M, f'{n}_foot', f'toen_{n[0]}{k + 1}', (x * s, 1.5, -10.5), (x * s + a * 3 * s, 1.5, -14), 3, 3, crystal_paint(CR, -1, 4), (0, 1, 0), .5, 1)
# ---- 大斧: 柄は左手から右前の床へ。刃は柄の先の下側
AX = unitv(np.array([40, -10.5, -5.])); DN = np.array([-.25, -1, -.05]); DN = unitv(DN - AX * (DN @ AX)); W = np.stack([DN, -AX, np.cross(DN, -AX)], 1)                      # ローカル: +X=刃の向き, +Y=柄尻
R, _ = world(M, 'left_forearm'); G = at_world(M, 'left_forearm', HL); bone('axe', 'left_forearm', G, euler(R.T @ W)); o = G; P = lambda x, y, z=0: o + np.array([x, y, z], float)
wood2 = veins(tone([(50, 20, 26), (76, 30, 36), (106, 42, 46), (138, 58, 58)], (2, 4), 1.5), [], 0); C('axe', 'haft', P(-1.75, -36, -1.75), P(1.75, 13, 1.75), wood2); C('axe', 'haft_wrap', P(-2.25, -8, -2.25), P(2.25, 10, 2.25), tone([(72, 50, 38), (102, 74, 54), (132, 100, 74), (160, 126, 96)], (4, 1), 1.5)); C('axe', 'pommel', P(-3, 11, -3), P(3, 15, 3), iron(.2, '', 0))
for k, (dx, dz) in enumerate([(0, 0), (.6, .2), (-.5, .4), (0, -.7)]): X('axe', f'pom_{k + 1}', P(0, 14, 0), (dx, 1, dz), 4 if not k else 3, 4 if not k else 3, 3)
blk = iron(.2, '', -.9); C('axe', 'head_blk', P(-5.5, -39, -4), P(6, -29, 4), blk); C('axe', 'head_blk2', P(-6.5, -37.5, -3), P(8, -30.5, 3), blk); C('axe', 'rivet', P(-1, -35, -4.75), P(1, -33, 4.75), iron(0, '', .7))
def bladep(k0):
    def f(q):
        x, y = q.x - o[0], q.y - o[1]; u = (x - 5) / 15
        if near([(6, -34), (10, -31), (13, -35), (17, -33)], x, y) < .7 or near([(8, -39), (12, -43), (14, -40), (18, -46)], x, y) < .7 or near([(9, -28), (12, -24), (16, -25)], x, y) < .7: return glowc(4.2)
        return lit(ramp(CR, .3 + 3 * u + (rnd((q.i + q.j) // 4, q.j // 4, q.n) - .5) * 1.4)) if u > .28 + .25 * noise(q, 4, 5) else facet(BS, 5, .25, -.4)(q)
    return f
for k, (x0, x1, y0, y1, t) in enumerate([(5, 11, -40, -28, 2.5), (10, 15, -44, -25, 2), (14, 18, -46, -23, 1.5), (17, 20, -44, -26, 1)]): C('axe', f'blade_{k + 1}', P(x0, y0, -t), P(x1, y1, t), bladep(k))
for n, s, y, L in (('up', 1, -24, 11), ('dn', -1, -45, 8)):
    seg(M, 'axe', f'bl_{n}1', P(14, y - 1 * s), P(12, y + 6 * s), 7, 3, bladep(9), dens=1); seg(M, 'axe', f'bl_{n}2', P(12.5, y + 5 * s), P(9, y + 5 * s + L * .6 * s), 5, 2, lambda q: lit(ramp(CR, 2 + rnd(q.i // 2, q.j // 2, q.n))), dens=1); seg(M, 'axe', f'bl_{n}3', P(9.5, y + (5 + L * .55) * s), P(5, y + (5 + L) * s), 2, 1.5, lambda q: lit(ramp(CR, 3.4)), dens=1)
for k, a in enumerate([(-6, -34, -1, 0, 4, 6), (-5, -30.5, -1, .5, 3, 7), (-5, -38, -.8, -.7, 3, 5)]): X('axe', f'back_sp{k + 1}', P(a[0], a[1]), (a[2], a[3], 0), a[4], a[5], None, 0)
[seg(M, 'axe', f'hd_ch{k}', P(*p, z), P(*q, z), 3, 1, chainv, dens=2) for k, (p, q, z) in enumerate([((-7, -30), (8, -38), -4.8), ((-7, -38), (8, -30), -5.1), ((-7, -30), (8, -38), 4.8), ((-7, -38), (8, -30), 5.1)])]
[seg(M, 'axe', f'hf_ch{k}', P(-2.8, y, z), P(2.8, y + 2.5, z), 3, 1, chainv, dens=2) for k, (y, z) in enumerate([(-25, -2.4), (-21, -2.4), (-14, -2.4), (-25, 2.4), (-20, 2.4), (-14, 2.4)])]
bone('axe_chain', 'left_forearm', at_world(M, 'left_forearm', HL)); Wo = world(M, 'axe'); wp = lambda p: Wo[0] @ (np.array(p) - o) + Wo[1]
A0, B0 = wp(P(0, 13, 0)), HL + [3, 3, -7]; ch = [A0 + (B0 - A0) * u + np.array([0, -17, -3]) * 4 * u * (1 - u) for u in np.linspace(0, 1, 13)]; ll = [at_world(M, 'left_forearm', p) for p in ch]
for k, (p, q) in enumerate(zip(ll, ll[1:])): d = q - p; L = float(np.linalg.norm(d)); link(M, 'axe_chain', f'lk{k}_', p - d / L * .5, d, (1, 0, .3) if k % 2 else (.2, 0, 1), 3, L + 1, 1, link_, 1)
bone('spark_a', 'axe', P(14, -34, 0)); bone('spark_b', 'axe', P(14, -34, 0)); bolt(M, 'spark_a', 'arc_a', [P(*p) for p in ((18, -26, -2), (22, -24, -3), (20, -20, -2), (24, -15, -3))], 1); bolt(M, 'spark_b', 'arc_b', [P(*p) for p in ((12, -46, -2), (8, -49, -3), (9, -54, -2), (4, -57, -3))], 1); bolt(M, 'spark_a', 'arc_c', [P(*p) for p in ((8, -40, -3), (4, -44, -4), (7, -48, -3), (2, -52, -4))], 1)
# ---- 演出
RG = [(math.cos(a) * r, math.sin(a) * r, 34, 6 + 2 * (k % 2), 16 + 6 * (k % 3)) for k, (a, r) in enumerate((2 * math.pi * i / 7, 11) for i in range(7))]
for k, h in enumerate((26, 38, 52)): erupt(M, f'fx_rift_{k + 1}', (0, 44, 0), 6, [(0, 0, 0, 10 + 2 * k, h), (7, 2, 26, 7, h * .6), (-7, -2, 26, 7, h * .65), (3, -7, 24, 6, h * .5), (-4, 7, 26, 6, h * .45)], 2)
erupt(M, 'fx_quake', (0, 44, 0), 6, RG, 2)
for n in 'rl': erupt(M, 'fx_gate_' + n, (0, 44, 0), 6, [(0, 0, 0, 12, 48), (8, 2, 22, 8, 32), (-8, -3, 22, 8, 30), (3, -9, 26, 7, 24), (-3, 9, 26, 7, 26), (10, -9, 38, 5, 16), (-10, 8, 38, 5, 16)], 2)
bone('fx_chain', 'root', (0, 43, 0)); [link(M, 'fx_chain', f'fx_ch{j}_', (0, 43 + 1.5 * j - .25, 0), (0, 1, 0), (1, 0, 0) if j % 2 else (0, 0, 1), 1.5, 2, .5, link_, 2) for j in range(10)]
for k in range(6): b = f'fx_fly_{k + 1}'; bone(b, 'root', (0, 44, 0)); shard(M, b, b, (0, 44, 0), (1.25, 1, 1.5)[k % 3], (3, 2.5, 3.5)[k % 3], (0, 0, 0), 2)
if __name__ == '__main__':
    import kessho_big; finish(M, getattr(kessho_big, 'boss', None))
