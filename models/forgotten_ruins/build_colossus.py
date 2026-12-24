#!/usr/bin/env python3
"""遺跡の大番人 ruin_colossus: 都の石・苔むした石・砂岩・深層岩を継ぎはぎした巨像。肋骨の奥で炉の火が燃え、両肩に崩れた門、背に塔と欠けた太陽の輪。右手に石柱の大槌、左手に棘の盾。"""
from forgotten import *
M = Model('ruin_colossus', 256, 2, SH, uvh=288); C, S, bone = M.C, M.S, M.bone; M.pad = 1
WS = [(60, 55, 52), (92, 86, 80), (126, 119, 110), (160, 152, 140), (196, 188, 174)]; st = lambda lift=0., moss=.03, **k: rock(WS, moss, .05, lift=lift, k=9, **k); lava_ = lambda lift=0., g=.35: rock(WS, .02, 0, g, lift, k=8); br = lambda lift=0., cs=WS, moss=.04, s=(7, 13): rock(cs, moss, .05, lift=lift, seams=s); jt = tone(WD_, (2, 2), .8); ch = tone(DS, (1, 1), 2.2); sand_ = lambda l=0.: rock([mix(a, b, .35) for a, b in zip(SD, WS)], 0, 0, lift=l - .4); deep = lambda l=0.: rock([mix(a, b, .35) for a, b in zip(DS, WS)], 0, 0, lift=l); mossr = lambda l=0.: rock(WS, .3, .3, lift=l)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 26, 0)); bone('chest', 'body', (0, 31, 0)); bone('head', 'chest', (0, 47, -5)); bone('core', 'chest', (0, 38, -3)); bone('halo', 'chest', (0, 61, 9)); bone('cloth_front', 'body', (0, 26, -7)); bone('cloth_back', 'body', (0, 26, 6))
for s, n in ((1, 'right'), (-1, 'left')):
    bone(f'{n}_arm', 'chest', (17 * s, 43, 0)); bone(f'{n}_pauldron', 'chest', (14 * s, 44, 0)); bone(f'{n}_forearm', f'{n}_arm', (17 * s, 32, 0)); bone(f'{n}_leg', 'root', (7 * s, 26, 0)); bone(f'{n}_shin', f'{n}_leg', (7 * s, 15, 0)); bone(f'{n}_foot', f'{n}_shin', (7 * s, 4, 0))
    bone(f'{n}_gate', f'{n}_pauldron', (19 * s, 51, 0), (0, 0, -20 * s)); bone(f'{n}_lantern', f'{n}_gate', (28 * s, 65, -5))
RH, LH = np.array([20, 21, -9]), np.array([-22, 21.5, -6]); limb(M, 'right_arm', 'right_forearm', (17, 19, 0), RH, (1, -.3, .7)); limb(M, 'left_arm', 'left_forearm', (-17, 19, 0), LH, (-1, -.3, .7))
for s, n in ((1, 'right'), (-1, 'left')): Fs = limb(M, f'{n}_leg', f'{n}_shin', (7 * s, 4, 0), (9 * s, 4, -.5 * s), (.4 * s, 0, -1)); M.bones[f'{n}_foot']['rot'] = euler(Fs.T @ rot((0, -8 * s, 0)))
# ---- 兜の頭 (目だけ細かく塗る)
def face(q):
    if q.face == 'north' and q.y < 55:
        ax = abs(q.x); lo = 52 + (ax - 1.5) * .28
        if ax < 1.5: return ramp(GO_, 1.4 + .6 * rnd(q.i, q.j // 2)) if q.y < 54 else st(.2)(q)
        if 1.5 <= ax < 4.75 and lo - .5 <= q.y < lo + 1.75: return glowc(4.9 - .6 * (ax > 3.5)) if lo <= q.y < lo + 1.25 and ax >= 1.75 else VOID
        if ax < 2.5 and q.y < 52: return VOID
    return st(.2)(q)
GO_ = [(88, 66, 38), (126, 98, 58), (166, 134, 84)]
C('head', 'helm', (-6, 46, -11), (6, 57, 1), face); C('head', 'helm_ridge', (-1, 54, -12), (1, 62, 0), st(.5)); C('head', 'helm_band', (-7, 55, -12), (7, 58, 2), st(.3)); C('head', 'helm_gem', (-1, 55, -13), (1, 58, -11), amber(4.9, 3)); S('head', 'cheek', (3, 45, -12), (7, 52, -10), st(.35)); S('head', 'helm_side', (6, 46, -8), (7, 55, 1), st(0))
for k, (x, z, h) in enumerate([(4, -12, 61), (6, -6, 63), (5, 0, 61), (1, 1, 62)]): S('head', f'crown_{k + 1}', (x, 57, z), (x + 2, h, z + 2), st(.4))
C('head', 'crown_top', (-5, 57, -10), (5, 60, 0), st(0)); C('chest', 'neck', (-5, 43, -8), (5, 48, 3), lambda q: VOID)
# ---- 胴: 肋骨の奥の炉
fc = fire_c((0, 38, -7), .42, 5.2, 7); C('core', 'fire_a', (-8, 31, -5), (8, 44, 3), fc); C('core', 'fire_b', (-4, 34, -7), (4, 42, -4), fc); C('core', 'fire_c', (-2, 36, -8), (2, 40, -6), fc); C('core', 'fire_low', (-6, 28, -4), (6, 32, 3), fc)
C('chest', 'back', (-11, 31, 3), (11, 47, 9), br(-.1, moss=.08)); S('chest', 'side', (9, 32, -3), (12, 45, 4), st(-.1)); C('chest', 'collar', (-9, 45, -2), (9, 49, 8), st(.1)); S('chest', 'collar_f', (3, 44, -9), (10, 47, -4), st(.4), (0, 0, -18), (6, 45, -6)); S('chest', 'collar_s', (8, 45, -7), (12, 51, 5), st(.2), (0, 0, -8), (10, 46, 0))
for k, (y, x0, w, a) in enumerate([(42, 3, 9, 16), (38.75, 4, 8.5, 6), (35.5, 4, 8, -4), (32.25, 4, 6.5, -14)]): S('chest', f'rib_{k + 1}', (x0, y - 1, -9), (x0 + w, y + 1, -6), st(.45), (0, 0, -a), (x0 + w, y, -7)); S('chest', f'rib_s{k + 1}', (x0 + w - 2, y - 1, -8), (x0 + w, y + 1, 4), st(.2), (0, 0, -a), (x0 + w, y, -7))
C('chest', 'spine', (-2, 26, 3), (2, 33, 7), jt)
# ---- 腰
C('body', 'pelvis', (-8, 23, -5), (8, 28, 5), deep(-.1)); C('body', 'belt', (-10, 26, -6), (10, 30, 6), st(.2)); S('body', 'belt_tile', (5, 26, -7), (9, 30, -5), key(sand_(.2), SD)); C('body', 'shield_top', (-4, 24, -9), (4, 30, -6), st(.4)); C('body', 'shield_mid', (-3, 22, -9), (3, 24, -7), st(.3)); C('body', 'shield_tip', (-1, 20, -9), (1, 22, -7), st(.1)); sn = stamp(lambda r: None, SUN11, 0, 27, halo=False, v=4.6); flat(M, 'body', 'belt_sun', (-3, 24, -9.6), (3, 30, -9.25), sn)
S('body', 'hip', (8, 21, -5), (12, 29, 5), st(.1), (0, 0, 16), (9, 28, 0)); S('body', 'hip_low', (9, 19, -4), (12, 22, 4), mossr(0), (0, 0, 16), (9, 28, 0)); rg = lambda y, a, s: rag(BC, y, a, s, 1.5, -.1); C('cloth_front', 'cloth_f', (-4, 9, -7), (4, 25, -6), rg(9, 7, 2)); C('cloth_back', 'cloth_b', (-6, 9, 5), (6, 26, 6), rg(9, 8, 3))
# ---- 肩: 割れ目の光る石と、崩れた門
S('right_pauldron', 'sh', (11, 42, -8), (25, 52, 8), lava_(.1, .4)); S('right_pauldron', 'sh_slab', (10, 39, -9), (26, 43, 9), st(.3)); S('right_pauldron', 'sh_in', (9, 46, -7), (14, 55, 7), br(.15)); S('right_pauldron', 'lamp', (12, 43, -11), (18, 49, -7), lambda q: framey_sq(q)); 
def framey_sq(q):
    m = min(edge(q))
    if q.face != 'north': return st(.3)(q)
    return st(.5)(q) if m < 3 else ramp(WS, .4) if m == 3 else glowc(4.9 - .5 * rnd(q.i, q.j))
for s, n in ((1, 'right'), (-1, 'left')):
    g = f'{n}_gate'; mm = lambda a, z: ((min(a[0] * s, z[0] * s), a[1], a[2]), (max(a[0] * s, z[0] * s), z[1], z[2])); cs = (sand_, mossr)[s > 0]
    C(g, f'gate_post_a{n[0]}', *mm((13, 50, -3), (17, 64, 3)), br(.1)); C(g, f'gate_post_b{n[0]}', *mm((23, 47, -3), (27, 64, 3)), cs(.1)); C(g, f'gate_arch_a{n[0]}', *mm((17, 61, -2), (19, 64, 2)), st(-.1)); C(g, f'gate_arch_b{n[0]}', *mm((21, 61, -2), (23, 64, 2)), st(-.1))
    C(g, f'gate_cap{n[0]}', *mm((12, 64, -4), (29, 66, 4)), st(.1)); C(g, f'gate_frieze{n[0]}', *mm((11, 66, -5), (31, 68, 5)), lambda q: ramp(WS, .7) if q.face in ('north', 'south') and q.i % 4 >= 2 else st(.2)(q)); C(g, f'gate_top{n[0]}', *mm((10, 68, -6), (30, 70, 6)), st(.35, .12)); C(g, f'gate_chip{n[0]}', *mm((11, 70, -4), (22, 71, 5)), cs(.3))
    p = np.array([28 * s, 65, -5.0]); L_ = f'{n}_lantern'; R, _ = world(M, L_); M.bones[L_]['rot'] = euler(R.T); chain(M, L_, f'lc{n[0]}_', [p, p - [0, 8, 0]], 2, .7, ch, 2.5); lantern(M, L_, f'lamp{n[0]}', p - [0, 7.75, 0], 2, WS)
    q_ = np.array([20 * s, 64, 0.0]); bone(f'{n}_chain', g, q_); R, _ = world(M, f'{n}_chain'); M.bones[f'{n}_chain']['rot'] = euler(R.T); chain(M, f'{n}_chain', f'gc{n[0]}_', [q_, q_ - [0, 6, 0]], 2, .7, ch, 2.5)
# ---- 背の塔、欠けた太陽の輪
def tw(q):
    if q.face == 'north' and abs(q.i - q.w // 2 + .5) < 2.2 and 10 <= q.j < 20 - abs(q.i - q.w // 2 + .5)*0: return VOID
    return br(0., s=(5, 9))(q)
S('chest', 'tower', (7, 46, 5), (14, 61, 12), tw, (0, 0, -5), (10, 46, 8)); S('chest', 'tower_top', (6, 61, 4), (15, 64, 13), st(.2), (0, 0, -5), (10, 46, 8))
for k, (x, z) in enumerate([(6, 4), (9.5, 4), (13, 4), (6, 11), (9.5, 11), (13, 11)]): S('chest', f'merlon_{k + 1}', (x, 64, z), (x + 2, 66, z + 2), st(.35), (0, 0, -5), (10, 46, 8))
hp = lambda q: st(.15)(q); ringz(M, 'halo', 'halo', (0, 62, 10), 9, 3, 3, 16, hp, skip=(1, 7, 8, 9)); teeth(M, 'halo', 'ray', (0, 62, 10), 10, [(0, 2, 7), (-45, 2, 6), (45, 2, 7), (-90, 2, 5.5), (90, 2, 6), (-68, 2, 2.5), (68, 2, 2.5)], 2, st(.35)); teeth(M, 'halo', 'ray_w', (0, 62, 10), 10, [(a, 4, 2.5) for a in (0, -45, 45, -90, 90)], 2, st(.1)); C('chest', 'halo_arm', (-2, 46, 7), (2, 54, 10), deep()); C('halo', 'halo_glow', (-2, 53, 9), (2, 54, 11), amber(3.8, 2.5))
for k, (x, y, w) in enumerate([(-7, 74, 1), (-10, 71, 1), (-5, 71.5, 1.5)]): bone(f'rubble_{k + 1}', 'halo', (x, y, 10), (20, 30 * k, 15)); C(f'rubble_{k + 1}', f'rubble_{k + 1}_c', (x - w, y - w, 10 - w), (x + w, y + w, 10 + w), st(.2))
# ---- 腕
S('right_arm', 'arm_in', (14, 31, -3), (20, 42, 3), jt); S('right_arm', 'arm', (12, 33, -5), (22, 40, 5), st(0)); S('right_arm', 'arm_b', (13, 38, -4), (21, 43, 4), st(-.2)); S('right_forearm', 'elbow', (14, 29, -3), (20, 34, 3), jt)
C('right_forearm', 'fr_r', (11, 20, -6), (23, 31, 6), mossr(.05)); C('right_forearm', 'fr_r_cap', (10, 28, -7), (24, 32, 7), st(.3)); C('left_forearm', 'fr_l', (-23, 25, -6), (-11, 31, 6), lava_(.1, .5)); C('left_forearm', 'fr_l_cap', (-24, 29, -7), (-10, 32, 7), st(.3)); C('left_forearm', 'fr_l_low', (-24, 20, -7), (-10, 25, 7), st(.15)); C('left_forearm', 'fr_l_seam', (-21, 24, -7.4), (-13, 26, -6), amber(3.8, 2.6))
for k, (p, q, n) in enumerate([((11, 21, -6.6), (23, 29, -6.6), (0, 0, 1)), ((23, 21, -6.7), (11, 29, -6.7), (0, 0, 1)), ((23.6, 21, -6), (23.6, 29, 6), (1, 0, 0)), ((23.7, 29, -6), (23.7, 21, 6), (1, 0, 0)), ((10.4, 21, -6), (10.4, 29, 6), (1, 0, 0))]): flatchain(M, 'right_forearm', f'arm_ch{k + 1}', p, q, 2, .5, n)
S('right_forearm', 'hand', (13, 16, -4), (21, 21, 4), deep(.3))
for k in range(3): S('right_forearm', f'finger_{k + 1}', (11, 15, -4 + 2.75 * k), (14, 20, -1.5 + 2.75 * k), deep(.6 - .2 * (k % 2)))
S('right_forearm', 'thumb', (19, 16, -6), (22, 20, -3), deep(.6))
# ---- 脚: 上の細い塔の脚
S('right_leg', 'thigh_in', (4, 15, -3), (10, 26, 3), jt); S('right_leg', 'thigh', (3, 18, -5), (12, 26, 5), br(.05)); S('right_shin', 'knee', (3, 13, -8), (11, 20, -2), key(sand_(.35), SD)); S('right_shin', 'shin', (2, 8, -6), (12, 18, 6), br(.1)); S('right_shin', 'shin_low', (1, 4, -7), (13, 9, 7), br(.2, moss=.1)); S('right_foot', 'foot', (0, 0, -9), (14, 5, 8), br(0., moss=.12)); S('right_foot', 'toe', (4, 0, -12), (10, 5, -8), st(.35)); S('right_foot', 'toe_s', (0, 0, -11), (4, 3, -8), st(.1)); S('right_foot', 'toe_t', (10, 0, -11), (14, 3, -8), st(.1))
# ---- 大槌: ローカル +Y が頭の向き、Z が石柱の軸
H = at_world(M, 'right_forearm', RH); H = np.array([float(round(float(v))) for v in H]); R, _ = world(M, 'right_forearm'); bone('hammer', 'right_forearm', [float(v) for v in H], euler(R.T @ basis((.8, -.06, -.58), (0, 1, 0)))); A = lambda n, a, z, p, **k: C('hammer', n, H + a, H + z, p, **k)
A('haft', (-1, -5, -1), (1, 12, 1), grain()); A('haft_end', (-2, -7, -2), (2, -4, 2), st(.2)); A('haft_wrap', (-1.5, 8, -1.5), (1.5, 11, 1.5), jt)
def pil(q): return (hot(q, 2, .035, .5, 9) if q.face not in ('north', 'south') else None) or st(.1)(q)
def capg(q): return hot(q, 2, .035, .45, 9) or st(.45)(q)
A('pillar', (-6, 11, -9), (6, 23, 9), pil); A('cap_a', (-8, 9, 11), (8, 25, 15), capg); A('cap_b', (-7, 10, 9), (7, 24, 11), capg); A('base_a', (-7, 10, -11), (7, 24, -9), capg); A('base_b', (-8, 9, -15), (8, 25, -11), capg); A('stud_a', (6, 15, -2), (8, 19, 2), st(.5)); A('stud_b', (-8, 15, -2), (-6, 19, 2), st(.5)); A('stud_c', (-2, 23, -2), (2, 25, 2), st(.5))
hc = lambda q: (lambda a, m: ramp(DS, 3.5 - .8 * (m == 3)) if (a % 5 in (0, 3) and 0 <= m < 4) or (m in (0, 3) and a % 5 < 4) else ramp(DS, 2.2) if a % 5 == 4 and m in (1, 2) else ramp(DS, .2))(*((q.j, q.i) if q.face in ('east', 'west') else (q.i, q.j)))
A('chain_a', (-6.6, 10.4, 5.5), (6.6, 23.6, 7.5), hc); A('chain_b', (-6.6, 10.4, -7.5), (6.6, 23.6, -5.5), hc)
# ---- 盾: ローカル -Z が表、下がとがる
G = at_world(M, 'left_forearm', LH + [-3, 1, -1]); G = np.array([float(round(float(v))) for v in G]); R, _ = world(M, 'left_forearm'); bone('shield', 'left_forearm', [float(v) for v in G], euler(R.T @ rot((0, 48, 0)) @ rot((6, 0, 0)))); B = lambda n, a, z, p, **k: C('shield', n, G + a, G + z, p, **k)
pk = lambda q: ramp(WD_, .3) if q.face in ('north', 'south') and q.i % 8 == 7 else grain(WD_, .1)(q)
B('plank', (-8, -8, -4), (8, 13, -2), pk); B('plank_b', (-6, -12, -4), (6, -8, -2), pk); B('plank_c', (-3, -16, -4), (3, -12, -2), pk); B('rim_t', (-10, 12, -5), (10, 15, -1), st(.35)); S_ = lambda n, a, z, p, **k: [B(n + m, (min(a[0] * s, z[0] * s), a[1], a[2]), (max(a[0] * s, z[0] * s), z[1], z[2]), p, **k) for s, m in ((1, 'r'), (-1, 'l'))]
S_('rim_s', (8, -9, -5), (10, 12, -1), st(.25)); S_('rim_u', (6, -13, -5), (9, -8, -1), st(.15)); S_('rim_v', (3, -17, -5), (7, -12, -1), st(.1)); B('rim_tip', (-3, -20, -5), (3, -15, -1), st(.2)); B('mid', (-1.5, -16, -5), (1.5, 14, -3.5), st(.4)); B('boss', (-4, -3, -6), (4, 5, -4), st(.5)); B('boss_b', (-2, -1, -8), (2, 3, -6), st(.6)); B('boss_c', (-1, 0, -11), (1, 2, -8), st(.8)); B('sh_back', (-3, -3, -2), (3, 3, 2), jt)
for k, (x, y) in enumerate([(5, 9), (5, -5), (5, 2)]): S_(f'spike_{k + 1}', (x - 1, y - 1, -6), (x + 1, y + 1, -4), st(.5)); S_(f'spike_t{k + 1}', (x - .5, y - .5, -9), (x + .5, y + .5, -6), st(.9))
crescent(M, 'fx_slash', (0, 38, 5), 9, 46, 14); burst_(M, 'fx_shock', (0, 36, 5), 10, [(math.sin(.7 * k) * r, 0, math.cos(.7 * k) * r, w, h, 0) for k, (r, w, h) in enumerate([(12, 6, 16), (13, 6, 12), (12, 6, 18), (13, 6, 13), (12, 6, 16), (13, 6, 11), (12, 6, 15), (13, 6, 13), (12, 6, 17)])] + [(math.sin(.9 * k + .4) * 19, 0, math.cos(.9 * k + .4) * 19, 5, 7, 1) for k in range(7)], rock(WS))
if __name__ == '__main__':
    import forgotten_big; finish(M, getattr(forgotten_big, 'colossus', None))
