#!/usr/bin/env python3
"""石弓の番兵 moss_arbalist: 歯車で動く四本脚の石の機械兵。頭の後ろに欠けた太陽の歯車の輪。琥珀の弦の重い石弓。"""
from forgotten import *
M = Model('moss_arbalist', 256, 2, SH, uvh=64); C, S, bone = M.C, M.S, M.bone; M.pad = 1
GY = [mix(a, b, .35) for a, b in zip(SG, DS)]; st = lambda lift=0., moss=.05, **k: rock(GY, moss, .15, lift=lift, rust=.12, **k); mt = tone(GY, (2, 2), 1.5); dk = tone(DS, (2, 2), 1.2)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 17, 0)); bone('chest', 'body', (0, 20, 0)); bone('head', 'chest', (0, 30.5, 0)); bone('halo', 'head', (0, 36, 3)); bone('core', 'chest', (0, 26, -4))
for s, n in ((1, 'right'), (-1, 'left')):
    bone(f'{n}_arm', 'chest', (7.5 * s, 28, 0)); bone(f'{n}_pauldron', 'chest', (7.5 * s, 28, 0), (0, 0, 14 * s)); bone(f'{n}_forearm', f'{n}_arm', (7.5 * s, 21.75, 0)); bone(f'{n}_gear', f'{n}_forearm', (9.75 * s, 21.75, 0))
    for h, z in (('', -1), ('_hind', 1)): b = n + h; bone(f'{b}_leg', 'root', (3.5 * s, 15.5, 2.75 * z)); bone(f'{b}_shin', f'{b}_leg', (3.5 * s, 8, 2.75 * z)); bone(f'{b}_foot', f'{b}_shin', (3.5 * s, -2.5, 2.75 * z))
# ---- 頭: 四角い石の顔、丸い琥珀の目、額に紋章
def face(q):
    if q.face == 'north':
        ax = abs(q.x); r = math.hypot(ax - 2, q.y - 33.75)
        if r < .85: return glowc(4.9 - r * .8)
        if r < 1.45: return ramp(RC, 1.2 + (q.y > 33.75))
        if q.x < -2 and q.y < 33 and abs(q.x + 3 + .5 * ((int(q.y * 2)) % 2) - (q.y - 32)) < .4: return ramp(GY, .2)
    return st(.05, .03)(q)
C('head', 'skull', (-4.25, 30.75, -4.25), (4.25, 38.5, 3.5), stamp(face, ['.....#.....', '.#...#...#.', '..#.....#..', '....###....', '...#...#...', '##.#...#.##'], 0, 36.75, halo=False)); C('head', 'skull_top', (-3.5, 38.5, -3.5), (3.5, 39, 3), st(.2, .1)); C('head', 'nose', (-.75, 31.75, -5), (.75, 34, -4), st(.4, 0)); C('head', 'jaw', (-3.5, 30, -3.5), (3.5, 31, 3), dk); C('head', 'neck', (-2, 28.5, -2), (2, 31, 2), dk)
for s in (1, -1): gear(M, 'head', f'ear_{"r" if s > 0 else "l"}', (4.6 * s, 34.5, 0), 2.25, 1, GY, 'x', 0); C('head', f'ear_pin{s}', (min(4.25 * s, 5.25 * s), 34, -.5), (max(4.25 * s, 5.25 * s), 35, .5), tone(GY, base=2.8))
# 歯車の輪: 下が欠けている
rg = lambda q: st(.15, .03)(q); ringz(M, 'halo', 'halo', (0, 35.5, 4), 5.75, 1.5, 1.25, 16, rg, skip=(7, 8, 9)); T0 = [(0, 1.75, 4), (48, 1.75, 3.75), (-48, 1.75, 3.75), (90, 1.75, 3.5), (-90, 1.75, 3.5)]
teeth(M, 'halo', 'spike', (0, 35.5, 4), 6.25, T0, 1, st(.3, 0)); teeth(M, 'halo', 'spike_w', (0, 35.5, 4), 6.25, [(a, 2.75, 1.5) for a, _, _ in T0], .75, st(.1, 0)); teeth(M, 'halo', 'tooth', (0, 35.5, 4), 6.25, [(a, 1.25, 1.25) for a in (24, -24, 68, -68, 112, -112)], .75, mt); C('halo', 'halo_arm', (-1, 34, 3), (1, 36, 5), dk); C('halo', 'halo_bar', (-5.5, 35, 3.75), (5.5, 36, 4.5), dk)
# ---- 胴: 胸に大きな歯車と紋章
C('chest', 'chest_box', (-5.5, 20.5, -3.5), (5.5, 29, 3.5), st(.05, .06)); C('chest', 'chest_top', (-4.5, 28.75, -3), (4.5, 29.5, 3), st(.3, .15)); S('chest', 'rivet', (4, 27.5, -3.75), (4.75, 28.25, -3.25), tone(GY, base=3)); C('chest', 'waist', (-3, 18, -2.5), (3, 21, 2.5), dk); C('chest', 'waist_ring', (-3.5, 19, -3), (3.5, 20, 3), mt)
gear(M, 'core', 'gear', (0, 25, -3.75), 4.5, 1, GY, hub=0, lift=.5); sg = stamp(lambda r: None, SUN11, 0, 25, halo=False); S11 = lambda q: ramp(GY, .5) if math.hypot(q.x, q.y - 25) < 2.75 else None; flat(M, 'core', 'gear_disc', (-3, 22, -4.5), (3, 28, -4), S11); flat(M, 'core', 'gear_sun', (-3, 22, -5), (3, 28, -4.6), sg)
C('chest', 'pack', (-4, 21.5, 3.5), (4, 28, 5.5), st(-.1, .2)); gear(M, 'chest', 'pack_gear', (0, 25, 5.75), 3, .75, RC); S('chest', 'pipe', (4, 20, 3), (5, 27, 4.25), tone(RC, (1, 2), 1.3))
# ---- 肩: 四角い渦の彫り。右肩は崩れて蔦が通る
sh = key(st(.12, 0), GY); C('right_pauldron', 'sh_r', (6, 25.5, -3), (11.5, 31, 3), lambda q: moss_c(q) if q.face == 'up' and noise(q, 3, 4) < .55 else sh(q)); C('left_pauldron', 'sh_l', (-11.5, 25.5, -3), (-6, 31, 3), sh); C('left_pauldron', 'sh_l_ivy', (-11.75, 25, -1.5), (-11.25, 31, 2.5), vine(25, 4, 3, .8)); C('left_pauldron', 'sh_l_ivy_b', (-10.5, 26, -3.5), (-8, 31.5, -3), vine(26, 4, 4, .8)); C('left_pauldron', 'sh_l_top', (-11, 30.75, -2), (-7.5, 31.5, 3), moss_(.2)); S('right_pauldron', 'sh_in', (5, 26.5, -2), (7, 29.5, 2), dk)
# ---- 腕
S('right_arm', 'arm', (6.25, 21, -1.5), (8.75, 27, 1.5), st(0, 0)); S('right_arm', 'arm_in', (7, 20.75, -1), (8, 22, 1), dk); S('right_forearm', 'fore', (5.75, 15.75, -2), (9.25, 21, 2), key(st(.1, 0), GY)); S('right_forearm', 'elbow', (6.25, 20.5, -1.5), (8.75, 23, 1.5), mt); S('right_forearm', 'hand', (6, 13.5, -1.5), (9, 16, 1.5), st(.2, 0)); S('right_forearm', 'thumb', (5.25, 13, -1.75), (6.25, 15, -.25), st(.3, 0))
for s, n in ((1, 'right'), (-1, 'left')): gear(M, f'{n}_gear', f'{n}_elbow_gear', (9.5 * s, 21.75, 0), 2.25, 1, GY, 'x')
# ---- 腰の八角の台と四本脚
C('body', 'hub', (-5, 14, -3), (5, 18, 3), st(.05, .12)); C('body', 'hub_b', (-3, 13.75, -5), (3, 18.25, 5), st(.1, .1)); C('body', 'hub_low', (-3, 12, -3), (3, 14, 3), dk); C('body', 'hub_top', (-4, 18, -4), (4, 18.75, 4), st(.35, .2))
for k, y in enumerate((45, -45)): C('body', f'hub_d{k + 1}', (-3, 14.25, -4.9), (3, 17.75, 4.9), st(.05, .1), (0, y, 0), (0, 16, 0))
for s, n in ((1, 'right'), (-1, 'left')):
    for h, z in (('', -1), ('_hind', 1)):
        b = n + h; x, zz = 3.5 * s, 2.75 * z; at = lambda a, c: ((min(x + a[0], x + c[0]), a[1], zz + a[2]), (max(x + a[0], x + c[0]), c[1], zz + c[2]))
        C(f'{b}_leg', f'{b}_th', *at((-1, 7.5, -1), (1, 16, 1)), st(-.1, 0)); C(f'{b}_shin', f'{b}_kn', *at((-1.25, 5.25, -1.25), (1.25, 9, 1.25)), dk); C(f'{b}_shin', f'{b}_sh', *at((-1.75, 0, -1.75), (1.75, 6, 1.75)), key(st(.12, .06), GY)); C(f'{b}_shin', f'{b}_an', *at((-1.1, -2.5, -1.1), (1.1, .25, 1.1)), dk)
        C(f'{b}_foot', f'{b}_ft', *at((-1.25, -5, -1.25), (1.25, -2, 1.25)), st(.05, 0)); C(f'{b}_foot', f'{b}_toe', *at((-.9, -6, -.9), (.9, -5, .9)), mt)
        for j, e in enumerate((1, -1)): gear(M, f'{b}_shin', f'{b}_kg{j + 1}', (x + 1.75 * e, 8, zz), 2.25, 1, GY, 'x')
        gear(M, f'{b}_leg', f'{b}_hg', (x + 1.3 * s, 12.5, zz), 1.75, .75, GY, 'x')
        d = np.array([.86 * s, 0, .5 * z]); FT = np.array([13.25 * s, 3.5, 7.5 * z]); F_ = limb(M, f'{b}_leg', f'{b}_shin', (x, -2.5, zz), FT, (.75 * s, 1, .45 * z)); M.bones[f'{b}_foot']['rot'] = euler(F_.T @ rot((0, 0, 0)))
# ---- 石弓: 右手。ローカルの +Y が矢の向き、+Z が上。静止時は体の前で斜めに抱える
GR = np.array([4, 21, -4.5]); Fr = limb(M, 'right_arm', 'right_forearm', (7.5, 14.5, 0), GR, (1, -.5, .5)); D = unitv((-.75, -.2, -.63)); G = at_world(M, 'right_forearm', GR); G = np.array([round(float(v) * 4) / 4 for v in G]); R, _ = world(M, 'right_forearm'); W = basis(D, (0, 1, .1)); bone('bow', 'right_forearm', G, euler(R.T @ W)); LH = GR + W @ [0, 6.5, -1]; Fl = limb(M, 'left_arm', 'left_forearm', (-7.5, 14.5, 0), LH, (-1, -.5, .3))
B = lambda n, a, z, p, b='bow', **k: C(b, n, G + a, G + z, p, **k); wd = grain(WD_, .15)
B('stock', (-1.25, -5, 0), (1.25, 11, 2), wd); B('stock_low', (-.75, -3, -1.25), (.75, 7, 0), grain(WD_, -.3)); B('butt', (-1.75, -7, -1), (1.75, -4.5, 2.25), st(.1)); B('rail', (-.5, -3, 2), (.5, 10.5, 2.5), tone(DS, (1, 2), 1.4)); B('bow_nose', (-2.25, 9.5, -.75), (2.25, 12.5, 2.5), st(.25)); B('trigger', (-.5, -1, -2.25), (.5, 0, -1), dk); B('band_a', (-1.5, 3.5, -.25), (1.5, 4.5, 2.25), mt)
TP = {}
for s, n in ((1, 'right'), (-1, 'left')):
    p = G + [1.75 * s, 11, 1]; q1, q2, q3 = p + [4 * s, -.25, 0], p + [7.75 * s, -2.25, 0], p + [9.25 * s, -5, 0]; bone(f'limb_{n}', 'bow', p)
    seg(M, f'limb_{n}', f'limb_{n[0]}1', p, q1, 2.25, 2, wd, (0, 0, 1)); seg(M, f'limb_{n}', f'limb_{n[0]}2', q1, q2, 2, 1.75, wd, (0, 0, 1)); seg(M, f'limb_{n}', f'limb_{n[0]}3', q2, q3, 1.75, 1.5, wd, (0, 0, 1)); seg(M, f'limb_{n}', f'cap_{n[0]}', q3 - unitv(q3 - q2) * 1, q3 + unitv(q3 - q2) * 1, 2.25, 2, st(.2), (0, 0, 1)); seg(M, f'limb_{n}', f'bnd_{n[0]}', q1 - [.6 * s, 0, 0], q1 + unitv(q2 - q1) * .7, 2.5, 2.25, mt, (0, 0, 1)); TP[n] = q3
N0 = G + [0, -2, 2.75]
for n in TP: d = N0 - TP[n]; L = float(np.linalg.norm(d)); bone(f'string_{n}', f'limb_{n}', TP[n], aim(-d, 0)); o = np.array(M.bones[f'string_{n}']['origin']); C(f'string_{n}', f'string_{n}', o - [.25, L, .25], o + [.25, 0, .25], lambda q: glowc(4.2 + .6 * (q.j % 3 == 0)))
bone('arrow', 'bow', N0); o = N0; C('arrow', 'shaft', o + [-.5, 0, -.5], o + [.5, 13.5, .5], grain(WD_, .5)); C('arrow', 'fletch_a', o + [-1.5, .5, -.1], o + [1.5, 3.5, .1], lambda q: ramp(SM, 2.4 - (q.j % 2) * .8)); C('arrow', 'fletch_b', o + [-.1, .5, -.5], o + [.1, 3.5, 1.5], lambda q: ramp(SM, 2.4 - (q.j % 2) * .8)); C('arrow', 'arrow_neck', o + [-.75, 12.5, -.75], o + [.75, 13.5, .75], mt)
for k, (w, a, z) in enumerate([(2, 13.5, 14.5), (1.5, 14.5, 15.5), (1, 15.5, 17), (.5, 17, 18.5)]): C('arrow', f'head_{k + 1}', o + [-w, a, -.5 + .1 * k], o + [w, z, .5 - .1 * k], amber(4.6 + .1 * k, 3.4))
S('arrow', 'barb', o * [1, 1, 1] + [2, 12.5, -.4] - [o[0], 0, 0], o + [2.5, 14, .4] - [o[0], 0, 0], amber(3.8, 3), origin=(0, o[1], o[2])) if abs(o[0]) < 1e-6 else [C('arrow', f'barb_{k}', o + [min(1.5 * s, 2.5 * s), 12.75, -.4], o + [max(1.5 * s, 2.5 * s), 13.75, .4], amber(3.8, 3)) for k, s in enumerate((1, -1))]
# ---- 背の矢筒
bone('quiver', 'chest', (3, 23, 6)); C('quiver', 'q_box', (1.5, 20.5, 5.5), (5, 28, 8.5), st(-.15, .2), (0, 0, -16), (3, 23, 6)); C('quiver', 'q_rim', (1.25, 27, 5.25), (5.25, 28.25, 8.75), mt, (0, 0, -16), (3, 23, 6))
for k, (x, z, h) in enumerate([(2.25, 6.25, 31), (3.75, 6.5, 32), (3, 7.75, 31.5)]): C('quiver', f'q_s{k + 1}', (x, 26, z), (x + .5, h, z + .5), grain(), (0, 0, -16), (3, 23, 6)); C('quiver', f'q_f{k + 1}', (x - .75, h - 2, z + .15), (x + 1.25, h + .5, z + .35), lambda q: ramp(SM, 2.2 - (q.j % 2) * .8), (0, 0, -16), (3, 23, 6))
burst_(M, 'fx_flash', (0, 25, 0), 3, [(math.sin(a) * r, y, math.cos(a) * r, w, w, 1) for a, r, y, w in ((0, 0, 0, 3), (1, 3, 2, 1.5), (2.1, 4, -2, 1.5), (3.3, 3, 3, 2), (4.4, 5, 1, 1.5), (5.4, 4, -3, 1.5), (.5, 6, 0, 1.5), (3.8, 6, -1, 1.5))])
if __name__ == '__main__':
    import forgotten_small; finish(M, getattr(forgotten_small, 'arbalist', None))
