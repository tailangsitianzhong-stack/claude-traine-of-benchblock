#!/usr/bin/env python3
"""砂の射手 sand_archer: 山犬の頭の砂岩の像。胴と腰が砂でつながり、脚の代わりに解けた包帯が渦を巻いて浮く。背に欠けた太陽の後光。"""
from forgotten import *
M = Model('sand_archer', 256, 2, SH, uvh=64); C, S, bone = M.C, M.S, M.bone; M.pad = 1
SB = [(118, 98, 70), (158, 136, 98), (198, 176, 132), (224, 206, 166), (242, 230, 200)]; st = lambda lift=0., **k: rock(SB, 0, 0, lift=lift, rust=.05, **k); gd = tone([(120, 76, 28), (168, 114, 40), (214, 158, 62), (244, 200, 108)], base=1.8); GRP = [(56, 28, 28), (84, 44, 40), (112, 62, 54)]
sandp = lambda q: ramp([(150, 104, 52), (196, 146, 78), (230, 184, 108), (250, 220, 156)], 3.2 * rnd(q.i, q.j, q.n)) if rnd(q.i, q.j, q.n, 3) > .1 else glowc(3.6); BND = [(110, 94, 72), (148, 130, 100), (182, 164, 130), (210, 194, 160)]
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 16, 0)); bone('chest', 'body', (0, 19.5, 0)); bone('head', 'chest', (0, 28, -.5)); bone('halo', 'chest', (0, 36, 6)); bone('waist_sand', 'body', (0, 18, 0)); bone('quiver', 'chest', (-5, 24, 4.5))
for s, n in ((1, 'right'), (-1, 'left')): bone(f'{n}_arm', 'chest', (7 * s, 26, 0)); bone(f'{n}_forearm', f'{n}_arm', (7 * s, 20, 0))
bone('right_leg', 'body', (1.5, 13.5, 0)); bone('left_leg', 'body', (-1.5, 13.5, 0)); bone('wrap_1', 'body', (0, 12, 0)); bone('wrap_2', 'wrap_1', (0, 7.5, 0)); bone('wrap_3', 'wrap_2', (0, 4.5, 0))
D = unitv((.78, -.03, -.62)); GP = np.array([10.5, 24, -10]); NK = GP - D * 9.5; RT = GP.copy(); LT = NK - D * .5
limb(M, 'right_arm', 'right_forearm', (7, 13, 0), RT, (1, -1, .2)); limb(M, 'left_arm', 'left_forearm', (-7, 13, 0), LT, (-1, -.15, -.5))
# ---- 頭
HB = lambda q: ramp(SB, .9 + (rnd(q.i, q.j, q.n) - .5) * .5) if (q.j // 2) % 2 and q.face not in ('up', 'down') else st(.2)(q)
def face(q):
    if q.face == 'north':
        ax = abs(q.x); lo = 32.75 + (ax - 1.5) * .3
        if 1.5 <= ax < 3.6 and lo <= q.y < lo + 1.1: return glowc(4.7 - .5 * (ax > 2.6))
        if 1.1 <= ax < 4 and lo - .5 <= q.y < lo + 1.6: return ramp(GRP, .3)
    if q.face in ('east', 'west') and q.z < -4.4 and 33 <= q.y < 34.5: return glowc(3.8)
    return st(.1)(q)
C('head', 'skull', (-4, 29.5, -5.5), (4, 36, 2), face); C('head', 'brow', (-3.5, 35.5, -5.75), (3.5, 37, 1.5), st(.4)); S('head', 'brow_edge', (.75, 34.5, -6.25), (4.25, 35.5, -4.5), st(.6), (0, 0, 8), (.75, 34.5, -5))
C('head', 'muzzle', (-2, 29.75, -11.5), (2, 32.75, -5), st(.35)); C('head', 'muzzle_top', (-1.25, 32.5, -9.5), (1.25, 33.75, -5), st(.5)); C('head', 'jaw', (-1.75, 28.5, -10.5), (1.75, 30, -4.5), st(-.35)); C('head', 'nose', (-1.25, 31.25, -12), (1.25, 33, -11), lambda q: ramp(DS, .4 + .6 * (q.face == 'up')))
for k, (y0, y1, w, d) in enumerate([(36, 39.5, 1.25, 1.5), (39.5, 42, 1, 1.25), (42, 44, .75, 1)]): S('head', f'ear_{k + 1}', (2.5 - w + .4, y0, -1 - d), (2.5 + w + .15, y1, -1 + d), (lambda q: ramp(SB, .6) if q.face == 'north' and 0 < q.i < q.w - 1 and q.w > 2 else st(.3)(q)), (0, 0, -5), (2.5, 36, -1))
C('head', 'hood', (-4.75, 28, -2.5), (4.75, 36.75, 3.75), HB); S('head', 'lappet', (3.25, 23.5, -4.25), (5.25, 32, -1.5), HB, (0, 0, 5), (4.25, 32, -3)); C('head', 'hood_tail', (-3, 24, 2.75), (3, 30, 4.5), HB); C('head', 'neck', (-2.25, 26.5, -2.5), (2.25, 29.5, 2), lambda q: ramp(BND, .4 + .8 * (q.j % 2)))
# ---- 胴
def collar(q):
    if q.face == 'up': r = math.hypot(q.x, q.z + .5); return ramp(SB, 1 if int(r * 1.4) % 2 else 3)
    if q.j % 4 == 3: return ramp(SB, .5)
    return ramp(SB, .7) if q.i % 4 == 0 and q.j % 4 != 0 else st(.45)(q)
C('chest', 'chest_box', (-5.5, 21, -3), (5.5, 27, 3), key(st(0), SB)); C('chest', 'collar', (-5, 25, -4), (5, 27.75, 3.5), collar); C('chest', 'collar_low', (-3.75, 23, -3.9), (3.75, 25.25, -2.5), collar); C('chest', 'collar_tip', (-2, 21.75, -3.75), (2, 23.25, -2.75), stamp(st(.5), SUN7, 0, 22.75))
for k, (x0, x1, y) in enumerate([(-5, -2.5, 19.75), (-2.5, .5, 20.5), (.5, 3, 19.5), (3, 5, 20.25)]): C('chest', f'chest_chip{k + 1}', (x0, y, -2.5), (x1, 21.25, 2.5), st(-.25))
C('waist_sand', 'ws_a', (-2.5, 17.5, -1.5), (2.5, 20.5, 1.5), sandp); C('waist_sand', 'ws_b', (-3.25, 17.25, -2), (3, 18.5, 2), sandp); 
for k, (x, y, z) in enumerate([(-3.5, 18.8, -1.5), (3.2, 19.2, -.5), (2.6, 18.6, -2.2), (-2.8, 19.6, 1.5), (4, 18.2, 1)]): C('waist_sand', f'ws_g{k + 1}', (x, y, z), (x + .5 + .5 * (k % 2), y + .5, z + .5), sandp)
# ---- 腰の石帯、裂けた布
C('body', 'belt', (-5, 14.25, -3.25), (5, 17.5, 3.25), key(st(.1), SB)); C('body', 'belt_front', (-2.25, 13.5, -4), (2.25, 17.75, -3), key(st(.4), SB)); S('body', 'belt_side', (4.5, 14, -2), (5.75, 17.75, 2), key(st(.3), SB)); C('body', 'belt_in', (-3.75, 13, -2.25), (3.75, 14.5, 2.25), lambda q: ramp(BND, .3))
cl = lambda y, a, s, l=0.: rag(BND, y, a, s, 1, l)
C('body', 'cloth_f', (-1.5, 5.5, -3.25), (2, 14.5, -2.75), cl(5.5, 3, 1, .3)); S('right_leg', 'cloth_a', (1.5, 6, -3.5), (5, 14.5, -3), cl(6, 3.5, 2), (0, 0, 14), (3, 14.5, -3)); S('right_leg', 'cloth_s', (4.25, 5.5, -2.5), (4.75, 14.5, 2.5), cl(5.5, 4, 3, -.15), (0, 0, 24), (4.5, 14.5, 0)); S('right_leg', 'cloth_b', (.5, 6, 2.75), (4.5, 14.5, 3.25), cl(6, 4, 4, -.2), (0, 0, 12), (2, 14.5, 3))
# ---- 解けた包帯の渦
wp = lambda q: ramp(BND, 1.7 + (rnd(q.i // 2, q.n, 3) - .5) * 1.2 + (.8 if q.j == 0 else -.9 if q.j == q.h - 1 else 0) - (.9 if q.face == 'south' else 0))
def coil(b, pre, y0, y1, r0, r1, a0, a1, n, h):
    P = [np.array([(r0 + (r1 - r0) * k / n) * math.sin(math.radians(a0 + (a1 - a0) * k / n)), y0 + (y1 - y0) * k / n, -(r0 + (r1 - r0) * k / n) * math.cos(math.radians(a0 + (a1 - a0) * k / n))]) for k in range(n + 1)]
    for k, (p, q) in enumerate(zip(P, P[1:])):
        m = (p + q) / 2; seg(M, b, f'{pre}_{k + 1}', p, q, h, .5, wp, (m[0], 0, m[2]), .2)
C('wrap_1', 'wrap_core', (-1.75, 9, -1.5), (1.75, 13.5, 1.5), lambda q: ramp(BND, .4 + .9 * (q.j % 3 > 0))); C('wrap_1', 'wrap_core_b', (-1, 7, -1), (1, 9.25, 1), sandp)
coil('wrap_1', 'coil_a', 11, 8, 4.2, 3.9, -100, 215, 8, 2.25); coil('wrap_2', 'coil_b', 7.5, 4.75, 3.6, 2.8, -40, 230, 7, 2.25); coil('wrap_3', 'coil_c', 3.75, 1.5, 2.4, 1.2, 40, 280, 5, 1.75); C('wrap_3', 'wrap_end', (-.25, .25, -.75), (.75, 1.25, .25), wp, (0, 20, 15), (.25, .75, -.25))
# ---- 腕: 彫りのある砂岩
S('right_arm', 'shoulder', (5.5, 24, -2.5), (10, 28, 2.5), key(st(.25), SB), (0, 0, -10), (7, 27, 0)); S('right_arm', 'arm_in', (6, 19.5, -1), (8, 25, 1), sandp); S('right_arm', 'arm', (5.5, 20.75, -1.5), (8.5, 24, 1.5), st(0)); S('right_forearm', 'fore', (5, 15.25, -1.9), (9, 19.5, 1.9), key(st(.2), SB)); S('right_forearm', 'fore_b', (5.25, 14.5, -1.65), (8.75, 15.25, 1.65), st(-.3)); S('right_forearm', 'hand', (5.75, 12, -1.5), (8.25, 14.75, 1.5), st(.35, crack=0))
for k in range(3): S('right_forearm', f'finger_{k + 1}', (5.25, 11.75, -1.4 + 1 * k), (6.75, 13.5, -.5 + 1 * k), st(.55, crack=0))
# ---- 後光: 左下が欠けた輪と光条
ha = lambda q: glowc(3.7 + (rnd(q.i // 2, q.j, q.n) - .5) * 1.6 - .5 * (min(edge(q)) == 0)); HC = (0, 36, 6.5)
ringz(M, 'halo', 'halo', HC, 7, 1.25, .75, 18, ha, skip=(11, 12, 13)); RY = (0, 45, -45, 90, -90, 135)
teeth(M, 'halo', 'ray', HC, 9, [(a, 1, 3.5) for a in RY], .5, ha); teeth(M, 'halo', 'ray_w', HC, 9, [(a, 2.5, 1.25) for a in RY], .75, ha); teeth(M, 'halo', 'dash', HC, 9.5, [(a, .75, 1.5) for a in (22, -22, 67, -67, 112)], .5, ha)
# ---- 矢筒
r = (0, 0, 22); o = (-5, 22, 5); C('quiver', 'q_box', (-6.75, 18.5, 3.5), (-3.25, 28, 6.5), tone(GRP, (2, 3), 1.5), r, o); C('quiver', 'q_rim', (-7.25, 27, 3), (-2.75, 29, 7), gd, r, o); C('quiver', 'q_low', (-7, 20, 3.25), (-3, 21, 6.75), gd, r, o)
for k, (x, z, h) in enumerate([(-6.25, 4, 32.5), (-4.5, 4.25, 33.5), (-5.5, 5.5, 33)]): C('quiver', f'q_s{k + 1}', (x, 27, z), (x + .5, h, z + .5), grain(), r, o); C('quiver', f'q_f{k + 1}', (x - .75, h - 2.5, z + .1), (x + 1.25, h + .5, z + .4), lambda q: ramp(BND, 3.2 - (q.j % 2)), r, o)
bone('scarf', 'chest', (-5.5, 21, 4)); C('scarf', 'scarf_a', (-10.5, 13.5, 4), (-7, 21, 4.5), cl(13.5, 4, 8, -.5), (0, 0, -24), (-8, 21, 4)); C('chest', 'strap', (-.75, 19.5, -3.4), (.75, 29.5, -2.9), tone(GRP, (1, 2), 1.4), (0, 0, -40), (0, 24, -3))
# ---- 弓: 右手。ローカル +Y が上、-Z が矢の向き
H = at_world(M, 'right_forearm', GP); H = np.array([round(float(v) * 4) / 4 for v in H]); R, _ = world(M, 'right_forearm'); W = basis((.22, 1, .12), -D); WI = W.T; bone('bow', 'right_forearm', H, euler(R.T @ W)); B = lambda n, a, z, p, b='bow', **k: C(b, n, H + a, H + z, p, **k)
B('grip', (-.75, -3, -.75), (.75, 3, .75), lambda q: ramp(GRP, 1 + .9 * (q.j % 3 > 0))); 
TP = {}
for s, n in ((1, 'top'), (-1, 'low')):
    L = lambda y, z: H + [0, y * s, z]
    B(f'{n}_gold', *[np.array(v) for v in ((-1.25, min(3 * s, 6 * s), -1.25), (1.25, max(3 * s, 6 * s), 1.25))], gd); B(f'{n}_gold_w', *[np.array(v) for v in ((-1.75, min(2.75 * s, 3.75 * s), -1.75), (1.75, max(2.75 * s, 3.75 * s), 1.75))], gd); bone(f'limb_{n}', 'bow', L(6, 0)); lb = f'limb_{n}'; P = [L(5.5, 0), L(9, -.75), L(13, 1.25), L(16.5, 4.5), L(18.5, 4.75), L(19.25, 2.75)]
    for k, (w, t) in enumerate([(2.25, 2.25), (2, 2), (1.75, 1.75), (1.75, 1.75), (1.5, 1.5)]): seg(M, lb, f'{n}_{k + 1}', P[k], P[k + 1], w, t, st(.15), (1, 0, 0), .4)
    for k, j in enumerate((2, 3)): d = unitv(P[j] - P[j - 1]); seg(M, lb, f'{n}_ring{k + 1}', P[j] - d * 1, P[j] + d * .1, 2.5, 2.5, gd, (1, 0, 0), .1)
    TP[n] = P[3] + [0, 0, .75]
N0 = H + [0, 0, 9.5]
for n in TP: d = N0 - TP[n]; L_ = float(np.linalg.norm(d)); bone(f'string_{n}', f'limb_{n}', TP[n], aim(-d, 0)); o_ = np.array(M.bones[f'string_{n}']['origin']); C(f'string_{n}', f'string_{n}', o_ - [.2, L_, .2], o_ + [.2, 0, .2], lambda q: glowc(4.3 + .6 * (q.j % 3 == 0)))
bone('arrow', 'bow', N0); A = lambda n, a, z, p, **k: C('arrow', n, N0 + a, N0 + z, p, **k); A('shaft', (-.4, -.4, -14), (.4, .4, .5), grain(WD_, .3)); A('fletch_a', (-1.4, -.1, -3.5), (1.4, .1, -.25), lambda q: ramp(BND, 3.2 - q.j % 2)); A('fletch_b', (-.1, -1.4, -3.5), (.1, 1.4, -.25), lambda q: ramp(BND, 3.2 - q.i % 2))
for k, (w, a, z) in enumerate([(1.9, -15, -14), (1.4, -16, -15), (.9, -17.25, -16), (.45, -18.5, -17.25)]): A(f'head_{k + 1}', (-.45 + .08 * k, -w, a), (.45 - .08 * k, w, z), amber(4.7, 3.5))
for k, s in enumerate((1, -1)): A(f'barb_{k + 1}', (-.35, min(1.3 * s, 2.3 * s), -14.25), (.35, max(1.3 * s, 2.3 * s), -13.25), amber(4, 3.2))
# ---- 体からこぼれる砂
for k, (b, p) in enumerate([('chest', (6.5, 19.5, 2)), ('chest', (-6.5, 21, 1.5)), ('body', (3.5, 12, 3)), ('body', (-3.5, 10, -3))]):
    bone(f'sand_{k + 1}', b, p)
    for j in range(4): u = [p[i] + (rnd(k, j, i, 9) - .5) * (3, 5, 3)[i] for i in range(3)]; w = .5 + .5 * (j % 2); C(f'sand_{k + 1}', f'sand_{k + 1}_{j + 1}', u, [v + w for v in u], sandp)
burst_(M, 'fx_sand', (0, 24, 0), 3, [(math.sin(a) * r, y, math.cos(a) * r, w, w, g) for a, r, y, w, g in ((0, 0, 0, 3, 1), (1, 4, 2, 1.5, 0), (2.1, 3, -3, 1.5, 1), (3.3, 5, 1, 2, 0), (4.4, 3, 4, 1.5, 1), (5.4, 5, -1, 1.5, 0), (.5, 6, 4, 1.5, 0), (3.9, 6, 3, 1.5, 1), (2.6, 7, -2, 1.5, 0), (5.9, 7, 0, 1.5, 1))], sandp)
if __name__ == '__main__':
    import forgotten_small; finish(M, getattr(forgotten_small, 'sand', None))
