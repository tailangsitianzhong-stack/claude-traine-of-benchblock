#!/usr/bin/env python3
"""霧の狩人 mist_stalker: 角のある石の獣面をかぶった、前かがみの獣人。欠けた太陽の肩当て、両手に刃の焼けた鎌。体から霧がたなびく。"""
from forgotten import *
M = Model('mist_stalker', 256, 2, SH, uvh=64); C, S, bone = M.C, M.S, M.bone; M.pad = 1
GR = [(52, 49, 47), (82, 78, 74), (114, 109, 103), (148, 142, 134), (184, 178, 168)]; st = lambda lift=0., **k: rock(GR, 0, 0, lift=lift, rust=.1, **k); dk = tone([(28, 24, 24), (42, 36, 34), (58, 50, 46)], (2, 2), 1); le = tone([(58, 34, 24), (88, 52, 36), (118, 74, 50), (146, 98, 68)], (2, 1), 1.5); FU = [(48, 36, 28), (74, 56, 42), (102, 80, 60), (130, 106, 80)]; ct = lambda y, a, s=0, l=0.: rag(FU, y, a, s, 1, l)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 17, .5)); bone('chest', 'body', (0, 19.5, 0)); bone('head', 'chest', (0, 30, -6.5)); bone('jaw', 'head', (0, 29, -8)); bone('lantern', 'body', (-5.5, 17, -2))
for s, n in ((1, 'right'), (-1, 'left')):
    bone(f'{n}_arm', 'chest', (7 * s, 28, -2.5)); bone(f'{n}_forearm', f'{n}_arm', (7 * s, 20, -2.5)); bone(f'{n}_leg', 'root', (3 * s, 17, .5)); bone(f'{n}_shin', f'{n}_leg', (3 * s, 8.25, .5)); bone(f'{n}_foot', f'{n}_shin', (3 * s, -.75, .5))
bone('left_pauldron', 'chest', (-7, 28.5, -2.5)); bone('cloth_front', 'body', (0, 16.5, -3)); bone('cloth_back', 'body', (0, 16.5, 3.5), (-6, 0, 0))
RH, LH = np.array([14, 16, -8.5]), np.array([-13.5, 15, -7])
limb(M, 'right_arm', 'right_forearm', (7, 12, -2.5), RH, (1, -.3, .8)); limb(M, 'left_arm', 'left_forearm', (-7, 12, -2.5), LH, (-1, -.3, .8))
for s, n in ((1, 'right'), (-1, 'left')): Fs = limb(M, f'{n}_leg', f'{n}_shin', (3 * s, -.75, .5), (5.75 * s, 2, 1 - .8 * s), (.5 * s, 0, -1)); M.bones[f'{n}_foot']['rot'] = euler(Fs.T @ rot((0, -14 * s, 0)))
# ---- 頭: 石の獣面
def face(q):
    if q.face == 'north':
        ax = abs(q.x); lo = 31.75 + (ax - 1.25) * .45
        if 1.25 <= ax < 3.4 and lo <= q.y < lo + 1.1: return glowc(4.7 - .7 * (ax > 2.6))
        if .9 <= ax < 3.9 and lo - .6 <= q.y < lo + 1.5: return ramp(RU, .1)
    return st(.1)(q)
C('head', 'skull', (-4, 30, -10.5), (4, 36.5, -4), stamp(face, SUN9, 0, 34.9, v=4.4, halo=False)); C('head', 'skull_up', (-3.5, 36.25, -9.5), (3.5, 37.25, -4.5), st(.35)); S('head', 'cheek', (3.25, 28.5, -9.75), (5, 32.5, -5.5), st(0), (0, 0, 6), (4, 32, -7)); S('head', 'brow', (.75, 32.9, -11.25), (4.5, 33.9, -9.75), st(.55), (0, 0, 22), (.75, 33, -10))
def mz(q):
    if q.face == 'north' and .5 <= abs(q.x) < 1.25 and 30.5 <= q.y < 31.5: return ramp(DS, .1)
    return st(.3)(q)
C('head', 'muzzle', (-2, 28.75, -13), (2, 32, -9), mz); C('head', 'muzzle_top', (-1.25, 31.75, -12.25), (1.25, 33.25, -9.5), st(.5)); C('head', 'mouth_in', (-1.75, 27, -11.75), (1.75, 29, -7), lambda q: VOID)
for k, x in enumerate((-2, -.75, .5, 1.5)): C('head', f'fang_{k + 1}', (x, 27.75 + .5 * (k in (1, 2)), -12.9), (x + .5, 29, -12.4), fang(GR))
C('jaw', 'jaw', (-2, 25.25, -12.25), (2, 26.75, -7), st(.15)); C('jaw', 'jaw_teeth', (-1.75, 26.5, -12), (1.75, 27.5, -11.5), lambda q: ramp(GR, 3.6) if q.i % 2 == 0 else None); S('jaw', 'jaw_side', (1.75, 26, -9.5), (2.75, 29, -6.5), st(0)); M.bones['jaw']['rot'] = [-4, 0, 0]
S('head', 'ear', (4, 33, -7), (7.5, 34.75, -5.75), st(0), (0, -15, 18), (4, 34, -6.5)); S('head', 'ear_tip', (7.25, 33.5, -6.9), (9, 34.5, -5.9), st(.2), (0, -15, 18), (4, 34, -6.5)); C('head', 'nape', (-3.25, 29, -4.5), (3.25, 35, -2), tone(FU, (1, 3), 1.2))
hn = lambda u: grain([(58, 42, 32), (88, 66, 50), (118, 92, 70), (150, 122, 94)], .5 * u)
path(M, 'head', 'horn', (2.5, 36.5, -7), [((.55, 1, .1), 2.75, 2.75), ((.75, 1, .15), 2.25, 2.75), ((-.05, 1, .1), 1.75, 3), ((.35, 1, -.1), 1.25, 2.5)], hn, .5, True); path(M, 'head', 'tine_a', (5.6, 40.8, -6.2), [((1, .35, 0), 1.75, 2), ((.45, 1, 0), 1.25, 2.25)], hn, .5, True); path(M, 'head', 'tine_b', (3.8, 38.8, -6.8), [((-.35, 1, -.5), 1.25, 2)], lambda u: hn(1), .3, True)
# ---- 胴: 前かがみの肋骨、肩掛け
r = (-26, 0, 0); o = (0, 20, 0); C('body', 'waist', (-2.75, 15.5, -1.75), (2.75, 21.5, 2.25), dk); C('chest', 'chest_in', (-4.5, 21, -2.5), (4.5, 29, 3), dk, r, o); C('chest', 'back', (-5.5, 24, 1), (5.5, 31, 4), st(-.1), r, o)
for k, (y, w) in enumerate([(26, 5), (24, 4.75), (22, 4)]): S('chest', f'rib_{k + 1}', (.75, y, -4), (w, y + 1.25, -2.75), st(.6), (-26, 0, 0), o); S('chest', f'rib_s{k + 1}', (w - .75, y + .1, -3), (w + .25, y + 1.1, 2), st(.2), (-26, 0, 0), o)
C('chest', 'sternum', (-1, 21.5, -3.75), (1, 28, -2.75), st(.1), r, o); C('chest', 'spine', (-1, 19, 2.5), (1, 31, 4.75), lambda q: st(.3)(q) if q.j % 4 < 3 else ramp(DS, .2), r, o)
C('chest', 'mantle', (-6.5, 28, -5), (6.5, 31.5, 4.5), tone(FU, (1, 3), 1.6), (-14, 0, 0), (0, 29, 0)); C('chest', 'mantle_b', (-4.5, 29.5, -6.5), (4.5, 33, 1), tone(FU, (1, 3), 1.2), (-14, 0, 0), (0, 29, 0))
C('chest', 'mantle_f', (-2, 23, -6.75), (6, 29, -6.25), ct(23, 4, 1, .2), (-6, 0, 0), (0, 29, -6)); C('chest', 'mantle_f2', (-4, 24.5, -7.35), (3.5, 29.5, -6.85), ct(24.5, 3, 5, .5), (-6, 0, 0), (0, 29, -6)); S('chest', 'mantle_s', (6.25, 22.5, -5.5), (6.75, 30.5, 3.5), ct(22.5, 5, 6, -.1), (0, 0, 8), (6.5, 30, 0)); C('chest', 'mantle_back', (-6, 19, 5), (6, 29, 5.5), ct(19, 5, 7, 0.), (10, 0, 0), (0, 29, 5))
# ---- 腰
C('body', 'pelvis', (-4, 14, -2), (4, 17, 3), dk); C('body', 'belt', (-4.75, 16, -2.75), (4.75, 18, 3.5), le); C('body', 'buckle', (-1.75, 15.5, -3.5), (1.75, 18.5, -2.5), lambda q: ramp(GR, 3) if min(edge(q)) == 0 or q.face != 'north' else ramp(GR, 2.6) if q.i == q.w // 2 or q.j == q.h // 2 else ramp(RU, .6)); C('cloth_front', 'flap', (-2.5, 6, -3.25), (2.5, 16, -2.75), ct(6, 4, 9, .3)); C('cloth_back', 'flap_b', (-4, 6, 3.25), (4, 16.5, 3.75), ct(6, 5, 10)); S('body', 'hip_cloth', (4.75, 10.5, -2.5), (5.25, 17, 3), ct(10.5, 4, 11), (0, 0, 14), (5, 17, 0))
S('body', 'hip_cloth_f', (2.5, 10.5, -3), (5.5, 16.5, -2.5), ct(10.5, 4, 12, .1), (0, 0, 10), (4, 16.5, -3)); chain(M, 'body', 'bc_', [(-1.75, 16.5, -3.75), (-3.5, 14.75, -4.25), (-5.25, 16.25, -3.75)], 1.25, .4, None, 1.5); lantern(M, 'lantern', 'lamp', (-8.25, 15.75, -3.5), 1.25, [(44, 38, 36), (72, 62, 56), (104, 90, 80), (138, 122, 108)]); chain(M, 'lantern', 'lc_', [(-5.25, 17, -3), (-8.25, 15.6, -3.5)], 1, .35, None, 1.25)
# ---- 左の肩当て: 45 度に傾いた板に紋章
P0 = np.array([-10.25, 30.25, -3.5]); pr = (0, 24, 38); pf = lambda q: framed_(q); inner = lambda q: ramp(RI, .9 + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .8); framed_ = stamp(lambda q: inner(q) if min(edge(q)) > 1 and q.face == 'north' else st(.25)(q), SUN15, -10.25, 30.25, halo=False)
C('left_pauldron', 'pd_plate', P0 - [4.5, 4.5, 1], P0 + [4.5, 4.5, 0], pf, pr, P0); C('left_pauldron', 'pd_rim_a', P0 + [-5, 4, -1.5], P0 + [5, 5.25, 1.5], st(.4), pr, P0); C('left_pauldron', 'pd_rim_b', P0 + [-5.25, -4.75, -1.5], P0 + [-4, 4.5, 1.5], st(.2), pr, P0); C('left_pauldron', 'pd_rim_c', P0 + [4, -3, -1.5], P0 + [5.25, 4.5, 1.5], st(.3), pr, P0); C('left_pauldron', 'pd_box', P0 + [-4, -4, 0], P0 + [4, 4, 4], st(-.1), pr, P0); C('right_arm', 'sh_r', (5.5, 25.5, -5), (9.5, 29.5, 0), st(.1), (0, 0, -10), (7, 28, -2.5)); C('right_arm', 'sh_r_low', (6, 23.5, -4.5), (9, 26, -.5), st(-.1))
# ---- 腕: 石の節
S('right_arm', 'arm_in', (6, 19.25, -3.5), (8, 26.5, -1.5), le); S('right_arm', 'arm_seg', (5.5, 21, -4.25), (8.75, 24.5, -.75), st(.05)); S('right_forearm', 'fr_in', (6, 13, -3.5), (8, 20.5, -1.5), le); S('right_forearm', 'fr_a', (5, 17.25, -4.5), (9, 19.75, -.5), st(.25)); S('right_forearm', 'fr_b', (5.25, 14, -4.25), (8.75, 16.75, -.75), st(.05)); S('right_forearm', 'hand', (5.75, 11, -3.9), (8.25, 14, -1.1), st(-.1, crack=0))
for k in range(4): S('right_forearm', f'finger_{k + 1}', (5.25, 10.75, -4.1 + .85 * k), (6.75, 12.75, -3.35 + .85 * k), st(.3 - .15 * (k % 2), crack=0))
path(M, 'left_forearm', 'thorn', (-9, 18.5, -2.5), [((-.5, 1, .3), 1.75, 2), ((-.2, 1, .4), 1.25, 2), ((.1, 1, .3), .75, 1.5)], lambda u: st(.2 + .3 * u), .5); path(M, 'left_forearm', 'thorn_b', (-9, 15.5, -2), [((-1, .9, .3), 1.25, 1.5), ((-.4, 1, .3), .75, 1.25)], lambda u: st(.2 + .3 * u), .5); C('left_forearm', 'crackle', (-9.1, 14.5, -4.6), (-7, 19, -3.9), lambda q: glowc(3.5 + rnd(q.i, q.j)) if abs(q.i - 2 - (q.j // 2) % 2) < 1 or rnd(q.i, q.j, 4) > .86 else None)
# ---- 脚
S('right_leg', 'thigh_in', (2, 7.75, -.5), (4, 16.5, 1.5), le); S('right_leg', 'thigh', (1.25, 11.5, -1.75), (5, 16.5, 2.75), st(.05)); S('right_leg', 'thigh_b', (1, 13, -2), (5.25, 14, 3), le); S('right_shin', 'knee', (1, 6.5, -2.25), (5, 10.25, 1.75), st(.35)); S('right_shin', 'shin_in', (2.1, -.75, -.4), (3.9, 7.75, 1.4), le); S('right_shin', 'shin', (1.25, .5, -1.25), (4.75, 5.75, 2.25), st(.1))
S('right_foot', 'foot', (1, -2.75, -2.5), (5, -.25, 2.5), st(0)); S('right_foot', 'spur', (2, -2.75, 2.25), (4, -1.25, 4), st(.2))
for k, (x, a) in enumerate([(.75, 14), (2.4, 0), (4.1, -14)]): S('right_foot', f'toe_{k + 1}', (x, -2.75, -5.25), (x + 1.4, -1, -2), st(.25), (0, a, 0), (x + .7, 0, -2)); S('right_foot', f'claw_{k + 1}', (x + .3, -2.75, -6.5), (x + 1.1, -1.75, -5), st(.7, crack=0), (0, a, 0), (x + .7, 0, -2))
# ---- 鎌: ローカル +Y が柄の先、-Z が刃の付け根から外。刃は手元へ巻く
bd = metal([mix(a, b, .5) for a, b in zip(GR, DS)], lift=.6); eg = lambda q: glowc(3.9 + (rnd(q.i, q.j, q.n) - .5) * 2)
def sickle(n, T, up, out):
    H = at_world(M, f'{n}_forearm', T); H = np.array([round(float(v) * 4) / 4 for v in H]); R, _ = world(M, f'{n}_forearm'); b = f'{n}_sickle'; bone(b, f'{n}_forearm', H, euler(R.T @ basis(up, -np.array(out)))); A = lambda m, a, z, p: C(b, f'{n[0]}_{m}', H + a, H + z, p)
    A('haft', (-.75, -4.5, -.75), (.75, 8, .75), le); A('butt', (-1, -6, -1), (1, -4, 1), st(.3)); A('head', (-1.25, 7, -2.75), (1.25, 11, 1.5), st(.15)); A('head_gem', (-1.4, 8.25, -1.5), (1.4, 9.5, 0), amber(4, 3)); A('head_top', (-1, 10.5, -1.5), (1, 12, 2.5), st(.35)); A('head_low', (-1, 5.75, -1.5), (1, 7.5, 1), st(0))
    P = [(9.5, -2), (10.25, -5.5), (9.25, -9), (7, -12), (3.75, -14.25), (.25, -15.25)]; w = (3.25, 3, 2.75, 2.25, 1.25)
    for k in range(5):
        p, q = (H + [0, *v] for v in (P[k], P[k + 1])); seg(M, b, f'{n[0]}_blade_{k + 1}', p, q, w[k], 1, bd, (1, 0, 0), .35); d = unitv(q - p); inn = np.array([0, d[2], -d[1]]); inn = inn if inn[1] < 0 else -inn; e = inn * (w[k] / 2 - .1); seg(M, b, f'{n[0]}_edge_{k + 1}', p + e + d * .3, q + e, 1 - .1 * k, .6, eg, (1, 0, 0), .2)
    return b, H
b, H = sickle('right', RH, (.72, .55, -.42), (.45, -.75, -.5)); bone('right_chain', b, H + [0, -5.5, 0]); R, _ = world(M, 'right_chain'); dn = R.T @ np.array([0, -1, 0.]); o = np.array(M.bones['right_chain']['origin']); chain(M, 'right_chain', 'rc_', [o, o + dn * 6.5], 1.25, .4, None, 1.75); e = o + dn * 7.75; C('right_chain', 'weight', e - 1.25, e + 1.25, metal(DS, lift=.8), euler(R.T), [float(v) for v in e]); [C('right_chain', f'weight_{k + 1}', e - np.array(v) / 2, e + np.array(v) / 2, metal(DS, lift=1.2), euler(R.T), [float(t) for t in e]) for k, v in enumerate([(3.5, 1, 1), (1, 3.5, 1), (1, 1, 3.5)])]
b, H = sickle('left', LH, (.5, -.35, -.75), (-.72, -.62, -.2)); bone('left_chain', b, H + [0, -5.5, 0]); R, _ = world(M, 'left_chain'); dn = R.T @ np.array([0, -1, 0.]); o = np.array(M.bones['left_chain']['origin']); chain(M, 'left_chain', 'lch_', [o, o + dn * 6], 1.25, .4, None, 1.75)
# ---- 霧
for k, (b, p, items) in enumerate([('chest', (-2, 32, 5), [(0, 0, 0, 4), (1.5, 3, 1.5, 3), (-2, 4.5, 3, 3.5), (-4.5, 6, 4.5, 2.5), (.5, 7, 4, 2)]), ('chest', (-8, 32, 3), [(0, 0, 0, 3.5), (-1.5, 3, 1.5, 3), (-4, 4.5, 2.5, 3), (-6, 6.5, 4, 2), (-3, 7.5, 4, 1.5)]), ('chest', (4, 30, 6), [(0, 0, 0, 3), (1.5, 2.5, 2, 2.5), (3, 5, 3, 2), (2, 7, 4.5, 1.5)]), ('left_forearm', (-9.5, 17, 0), [(0, 0, 0, 2), (-1.5, 1.5, 1, 1.5), (-2.5, 3.5, 1.5, 1)]), ('right_forearm', (9, 17, 0), [(0, 0, 0, 2), (1, 2, 1, 1.5), (1.5, 4, 1.5, 1)])]):
    bone(f'mist_{k + 1}', b, p)
    for j, (x, y, z, w) in enumerate(items): c = np.array(p) + (x, y, z); cloud(M, f'mist_{k + 1}', f'mist_{k + 1}_{j + 1}', c, w, w, warm=.3)
crescent(M, 'fx_slash', (0, 25.5, 1), 10, 28, 9); crescent(M, 'fx_slash_b', (0, 24, 1), 10, 28, 9)
if __name__ == '__main__':
    import forgotten_small; finish(M, getattr(forgotten_small, 'stalker', None))
