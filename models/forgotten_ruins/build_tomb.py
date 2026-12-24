#!/usr/bin/env python3
"""墓守の戦士 tomb_warrior: 首の代わりに火の入った鉄の檻を載せた石鎧。長柄の斧と、欠けた太陽の割れ目が光る大盾。背に鎖で縛った墓石。"""
from forgotten import *
M = Model('tomb_warrior', 256, 2, SH, uvh=128); C, S, bone = M.C, M.S, M.bone; M.pad = 1
ST2 = [mix(a, b, .3) for a, b in zip(SG, DS)]; st = lambda lift=0., rust=.22, **k: rock(ST2, 0, 0, lift=lift, rust=rust, **k); inn = tone(DS, (2, 2), .9); ri = tone(RI, (2, 2), 1.6); sd = lambda lift=0.: rock(SD, 0, 0, lift=lift - .5, rust=.1)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 17, 0)); bone('chest', 'body', (0, 21, 0)); bone('head', 'chest', (0, 29.5, 0)); bone('fire', 'head', (0, 30.5, 0)); bone('stone', 'chest', (-5.5, 26, 5))
for s, n in ((1, 'right'), (-1, 'left')):
    bone(f'{n}_arm', 'chest', (7.5 * s, 27, 0)); bone(f'{n}_pauldron', 'chest', (7.5 * s, 28, 0)); bone(f'{n}_forearm', f'{n}_arm', (7.5 * s, 21, 0)); bone(f'{n}_leg', 'root', (3 * s, 16.5, 0)); bone(f'{n}_shin', f'{n}_leg', (3 * s, 9.25, -.25)); bone(f'{n}_foot', f'{n}_shin', (3 * s, 2.25, 0)); bone(f'cloth_{n}', 'body', (3.75 * s, 17, 0), (0, 0, 8 * s))
bone('cloth_front', 'body', (0, 16.5, -3), (3, 0, 0)); bone('cloth_back', 'body', (0, 17, 3), (-4, 0, 0))
RH, LH = np.array([12.5, 21, -4.5]), np.array([-11.5, 18.5, -3.5])
limb(M, 'right_arm', 'right_forearm', (7.5, 14.5, 0), RH, (1, -1, .4)); limb(M, 'left_arm', 'left_forearm', (-7.5, 14.5, 0), LH, (-1, -.6, .6))
for s, n in ((1, 'right'), (-1, 'left')): Fs = limb(M, f'{n}_leg', f'{n}_shin', (3 * s, 2.25, 0), (4.5 * s, 2.25, .5 if s > 0 else -.75), (.35 * s, 0, -1)); M.bones[f'{n}_foot']['rot'] = euler(Fs.T @ rot((0, -14 * s, 0)))
# ---- 檻の頭: 鉄格子の中で火が燃える
X0, Y0, Y1 = 4, 29.5, 38.5
C('head', 'cage_floor', (-X0, Y0 - .5, -X0), (X0, Y0 + .75, X0), ri); C('head', 'cage_top', (-X0, Y1 - .75, -X0), (X0, Y1 + .25, X0), lambda q: ramp(RI, .2) if q.face == 'up' and 0 < (q.i % 4) < 3 and 0 < (q.j % 4) < 3 else ri(q))
for k, (x, z) in enumerate([(-X0, -X0), (X0 - 1, -X0), (-X0, X0 - 1), (X0 - 1, X0 - 1)]): C('head', f'cage_post{k + 1}', (x, Y0, z), (x + 1, Y1, z + 1), ri)
for k, u in enumerate((-2, -.25, 1.5)): u0 = u; C('head', f'cage_f{k + 1}', (u0, Y0, -X0 + .05), (u0 + .5, Y1, -X0 + .55), ri); C('head', f'cage_b{k + 1}', (u0, Y0, X0 - .55), (u0 + .5, Y1, X0 - .05), ri); S('head', f'cage_s{k + 1}', (X0 - .55, Y0, u0), (X0 - .05, Y1, u0 + .5), ri)
for k, y in enumerate((32, 35)): C('head', f'cage_hf{k + 1}', (-X0, y, -X0 - .1), (X0, y + .75, -X0 + .4), ri); C('head', f'cage_hb{k + 1}', (-X0, y, X0 - .4), (X0, y + .75, X0 + .1), ri); S('head', f'cage_hs{k + 1}', (X0 - .4, y, -X0 + .4), (X0 + .1, y + .75, X0 - .4), ri)
S('head', 'cage_ring', (.75, Y1, -.5), (1.5, Y1 + 2, .5), ri); C('head', 'cage_ring_t', (-1.5, Y1 + 1.75, -.5), (1.5, Y1 + 2.5, .5), ri); C('head', 'neck', (-2.25, 27.5, -2), (2.25, 29.5, 2), inn)
fl = lambda q: glowc(5 - 3.2 * (q.y - 30) / 7.5 - .35 * abs(q.x) + (rnd(q.i, q.j // 2, q.n) - .5) * 1.1)
C('fire', 'fire_a', (-1.5, 30, -1.5), (1.5, 35, 1.5), fl); C('fire', 'fire_b', (-2.5, 30, -1), (-1, 33.5, 1), fl); C('fire', 'fire_c', (1, 30, -1), (2.5, 32.5, 1), fl); C('fire', 'fire_d', (-.75, 35, -.75), (.75, 37.25, .75), fl); C('fire', 'fire_e', (-1, 30, 1), (1, 33, 2.5), fl); C('fire', 'ember', (-2.75, 29.9, -2.75), (2.75, 30.5, 2.75), lambda q: glowc(2 + 2 * rnd(q.i, q.j)))
# ---- 胴
C('chest', 'chest_in', (-5, 19, -2.5), (5, 27, 3), inn); S('chest', 'pec', (.1, 22, -4), (5.75, 28, -1.5), st(.2), (0, 0, 4), (3, 25, -3)); C('chest', 'back', (-6, 21.5, -1.5), (6, 28.25, 4), st(0)); C('chest', 'back_top', (-5, 28, -2.5), (5, 29, 3), st(.3)); S('chest', 'pec_low', (.5, 20.5, -3.5), (4.75, 22.5, -2), st(-.1), (0, 0, 8), (3, 21, -3)); C('chest', 'spine', (-2, 17, 1.5), (2, 22, 3.25), ri)
def weave(q): return ramp(DS, 1.8 if (q.i // 2 + q.j // 2) % 2 else .3)
C('body', 'waist', (-3.75, 16.5, -2.25), (3.75, 21, 2.25), weave)
for k, (p, q) in enumerate([((-5.75, 28, -4.3), (4.75, 21.25, -4.3)), ((5.75, 28, -4.35), (-4.75, 21.25, -4.35))]): flatchain(M, 'chest', f'cross_{k + 1}', p, q, 1.5, .5, (0, 0, 1), cs=RI)
for k, (p, q) in enumerate([((-4.75, 21.5, -4.1), (-6.25, 21.5, 3)), ((4.75, 21.5, -4.1), (6.25, 21.5, 3))]): flatchain(M, 'chest', f'cross_s{k + 1}', p, q, 1.5, .5, (1, 0, 0), cs=RI)
# ---- 腰: 帯の石、鎖、砂色の布
C('body', 'pelvis', (-4.5, 14.5, -2.75), (4.5, 17.5, 2.75), st(-.1)); C('body', 'buckle', (-2.25, 14.5, -4), (2.25, 18, -2.5), st(.3)); C('body', 'buckle_low', (-1.5, 13.75, -3.75), (1.5, 14.75, -2.75), st(0)); C('body', 'belt_chain', (-4.75, 17.25, -3), (4.75, 18.5, 3), lambda q: ramp(RI, 3.2 - (q.j % 2)) if q.i % 4 != 3 else ramp(RI, .3))
cl = lambda y, a, s=0, l=0.: rag([mix(p, q, .35) for p, q in zip(SD[1:], BC)], y, a, s, .5, l - .3); C('cloth_front', 'tabard', (-2.25, 6, -3.25), (2.25, 14.5, -2.75), cl(6, 3, 2)); C('cloth_back', 'skirt_b', (-3.5, 5.5, 3), (3.5, 16.5, 3.5), cl(5.5, 4, 3, -.2)); S('cloth_right', 'tasset', (3.5, 11.5, -2.75), (5.5, 17, 2.5), st(.05)); S('cloth_right', 'tasset_b', (4, 9, -2.25), (5.75, 12, 2), st(-.1))
# ---- 肩当て: 鉄の縁の石
for s, n in ((1, 'right'), (-1, 'left')):
    k = 1.15 if s < 0 else 1; b = f'{n}_pauldron'; mm = lambda a, z: ((min(a[0] * s, z[0] * s), a[1], a[2]), (max(a[0] * s, z[0] * s), z[1], z[2])); r = (0, 0, -12 * s); o = (7 * s, 28, 0)
    C(b, f'pd_{n[0]}', *mm((5.5, 25, -4 * k), (12 * k, 30.5, 4 * k)), st(.15), r, o); C(b, f'pd_{n[0]}_top', *mm((6, 30, -3), (10.5, 32, 3)), st(.35), r, o); C(b, f'pd_{n[0]}_rim', *mm((5.25, 24, -4.5 * k), (12.5 * k, 25.5, 4.5 * k)), ri, r, o); C(b, f'pd_{n[0]}_in', *mm((4.75, 25, -4.25 * k), (6, 32.5, 4.25 * k)), ri, r, o)
# ---- 腕
S('right_arm', 'arm_in', (6, 20.5, -1.5), (9, 27, 1.5), inn); S('right_arm', 'arm_pl', (5.75, 21, -2), (9.25, 24, 2), st(0)); S('right_forearm', 'fore', (5.5, 15.5, -2.25), (9.5, 21, 2.25), st(.1)); S('right_forearm', 'fore_rim', (5.25, 19.5, -2.5), (9.75, 21.25, 2.5), ri); S('right_forearm', 'hand', (5.75, 13, -2), (9.25, 16, 2), st(.2, 0)); 
for k in range(4): S('right_forearm', f'finger_{k + 1}', (5.25, 12.75, -2.1 + 1.05 * k), (6.5, 15, -1.2 + 1.05 * k), st(.35 - .1 * (k % 2), 0))
S('right_forearm', 'thumb', (8, 13.5, -2.75), (9.25, 15.5, -1.75), st(.4, 0))
bone('arm_chain', 'right_forearm', (8.5, 20, -2)); chain(M, 'arm_chain', 'ac_', [(8.5, 20, -2.4), (8.5, 10.5, -2.4)], 1.5, .5, ri, 2)
# ---- 脚
S('right_leg', 'thigh_in', (1.75, 9, -1.5), (4.25, 16.5, 1.5), weave); S('right_leg', 'thigh', (1.25, 10.5, -2.5), (4.75, 15.5, 2.25), st(.05)); S('right_shin', 'knee', (1.25, 8, -3.25), (4.75, 11.25, -.75), st(.4)); S('right_shin', 'shin', (1, 2, -2.5), (5, 9, 2.5), st(.05)); S('right_shin', 'shin_seam', (.75, 4, -2.75), (5.25, 5, 2.75), st(.3)); S('right_foot', 'foot', (.75, 0, -3), (5.25, 2.5, 3), st(0)); S('right_foot', 'toe', (1, 0, -5.25), (5, 1.75, -2.5), st(.25))
# ---- 背の墓石
r = (0, 0, -24); r2 = (0, 0, 24); o = (-5.5, 24, 5.5); tx = lambda q: ramp(ST2, .7) if q.face in ('north', 'south') and 33 < q.y < 39 and q.j % 3 == 1 and 1 < q.i < q.w - 2 and rnd(q.i, q.j, 5) > .25 else st(.15, .06)(q)
C('stone', 'tomb', (-8.5, 26, 4.25), (-2.5, 40.5, 6.75), tx, r2, o); C('stone', 'tomb_top', (-7.5, 40.5, 4.5), (-3.5, 42, 6.5), st(.3), r2, o); C('stone', 'tomb_tip', (-6.5, 42, 4.75), (-4.5, 43.25, 6.25), st(.4), r2, o); C('stone', 'tomb_base', (-9.5, 24.5, 3.75), (-1.5, 27.5, 7.25), ri, r2, o)
flatchain(M, 'stone', 'tomb_ch1', (-12.8, 35.5, 4), (-7, 37, 4), 1.5, .5, (0, 0, 1), cs=RI); chain(M, 'stone', 'tc_', [(-14.4, 35, 5.5), (-15.5, 31, 4.5), (-14, 27.5, 2.5)], 1.5, .5, ri, 2)
# ---- 長柄の斧: 右手。ローカル +Y が斧頭、-Z が刃
H = at_world(M, 'right_forearm', RH); H = np.array([round(float(v) * 4) / 4 for v in H]); R, _ = world(M, 'right_forearm'); bone('axe', 'right_forearm', H, euler(R.T @ basis((.12, 1, -.03), (-.93, .08, .3)))); A = lambda n, a, z, p, **k: C('axe', n, H + a, H + z, p, **k)
A('haft', (-.75, -19.5, -.75), (.75, 19, .75), grain()); A('haft_wrap', (-1, -8, -1), (1, 5, 1), lambda q: ramp(BC, 1.4 + 1.2 * (q.j % 3 > 0) + (rnd(q.i, q.j) - .5) * .5)); A('ferrule', (-1.5, -21, -1.5), (1.5, -18, 1.5), st(.1)); A('socket', (-1.25, 11, -1.75), (1.25, 20, 1.75), metal(DS, lift=.9)); A('socket_cap', (-1.5, 19.5, -1.5), (1.5, 21, 1.5), ri)
stl = metal([mix(a, b, .6) for a, b in zip(DS, SG)], lift=.5); bl = lambda q: ramp(RU, 1 + rnd(q.i, q.j)) if noise(q, 3.4, 8) < .2 else stl(q); edg = metal(SG, lift=1.5)
profile(M, 'axe', 'blade', H, [(4.5, 6, -9.5, -7.5), (6, 8, -10, -6), (8, 10, -10.25, -4), (10, 12, -10.25, -1.5), (12, 17, -10.5, -1.5), (17, 19, -10.25, -3), (19, 21, -10, -5.5), (21, 23, -9.5, -7), (23, 24.5, -8.75, -7.5)], 1, bl)
profile(M, 'axe', 'edge', H, [(3.5, 5.5, -9, -8.5), (5.5, 9, -11, -9.5), (9.5, 13.5, -11.5, -10), (14, 18, -11.5, -10), (18.5, 21.5, -11, -9.5), (22, 25.5, -9.75, -8.5)], .5, edg)
profile(M, 'axe', 'beak', H, [(13.5, 18.5, 1.5, 3.5), (14, 18, 3.5, 5.5), (14, 17, 5.5, 7.5), (13.5, 15.5, 7.5, 9)], 1, bl); profile(M, 'axe', 'spike', H, [(21, 23, -1.25, 1.25), (23, 26, -1.75, 1.75), (26, 28.5, -1, 1), (28.5, 30.5, -.5, .5)], 1, edg)
for k, (p, q) in enumerate([((-1.4, 12, -2), (-1.4, 18.5, 2)), ((-1.45, 18.5, -2), (-1.45, 12, 2)), ((1.4, 12, -2), (1.4, 18.5, 2)), ((1.45, 18.5, -2), (1.45, 12, 2))]): flatchain(M, 'axe', f'ax_ch{k + 1}', H + p, H + q, 1.5, .5, (1, 0, 0), cs=RI)
bone('axe_chain', 'axe', H + [0, 11, 1.5]); chain(M, 'axe_chain', 'axc_', [H + [0, 11.5, 1.75], H + [0, 6, 2.5], H + [0, 2.5, 1.25]], 1.5, .5, ri, 2)
# ---- 大盾: 左手。ローカル -Z が表
G = at_world(M, 'left_forearm', LH); G = np.array([round(float(v) * 4) / 4 for v in G]); R, _ = world(M, 'left_forearm'); bone('shield', 'left_forearm', G, euler(R.T @ rot((0, 26, 0)) @ rot((0, 0, -3)))); B = lambda n, a, z, p, **k: C('shield', n, G + a, G + z, p, **k); cx, cy = G[0] - 1, G[1] - 1
CRK = [[(-1, 5.5), (-.5, 8.5), (-1.5, 11)], [(3, 2), (4.5, 5), (4, 9)], [(-3.5, -2), (-5, -5.5), (-4, -9)], [(2, -3.5), (4, -7.5), (3.5, -12)]]
def shp(q):
    x, y = q.x - cx, q.y - cy
    if q.face == 'north':
        rx_ = [((0, 3.25), (-.5, 5), (.25, 6.75)), ((0, -3.25), (.75, -5), (0, -7), (.25, -9)), ((2.5, 1.75), (4, 2.75)), ((-2.5, 1.75), (-4, 2.75)), ((3.25, -.25), (5, -.25)), ((-3.25, -.25), (-5, -.25)), ((-2.5, -2), (-4, -4)), ((2.6, -2), (3.9, -3.5))]
        d = math.hypot(x, y * .92); a = math.degrees(math.atan2(-x, -y))
        if 1.9 < d < 3 and not (20 < a < 62): return glowc(4.4 - .5 * abs(d - 2.4) + (rnd(q.i, q.j) - .5) * .6)
        if any(near(L, x, y) < .5 for L in rx_): return glowc(3.6 + (rnd(q.i, q.j) - .5) * .8)
        if any(near(L, x, y) < .26 for L in CRK): return ramp(DS, .1)
        if min(edge(q)) == 2: return ramp(ST2, .8)
    return st(.2, .1)(q)
B('sh_main', (-6.5, -13.5, -2), (4.5, 11.5, -.5), shp); B('sh_wing', (-7.5, -11.5, -1.75), (5.5, 9.5, -.75), st(.05)); B('sh_top', (-4.5, 11.5, -1.75), (2.5, 12.5, -.75), st(.3)); B('sh_low', (-4.5, -14.5, -1.75), (2.5, -13.5, -.75), st(.05)); B('sh_back', (-3, -2, -.5), (1.5, 1, 1), ri)
for k, (a, z) in enumerate([((-7.75, -12, -2.25), (-6, 10, -1)), ((4, -12, -2.25), (5.75, 10, -1)), ((-5, 10.25, -2.25), (3, 12, -1)), ((-5, -14, -2.25), (3, -12.25, -1))]): B(f'sh_rim{k + 1}', a, z, st(.45, .3))
crescent(M, 'fx_slash', (0, 25, 1), 9, 36, 10)
if __name__ == '__main__':
    import forgotten_small; finish(M, getattr(forgotten_small, 'tomb', None))
