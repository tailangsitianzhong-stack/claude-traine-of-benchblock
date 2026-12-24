#!/usr/bin/env python3
"""深淵の王城処刑人 abyss_knight: 錆びた鉄兜をかぶった前かがみの巨漢。背に魂を閉じ込めた檻を負い、ひび割れて燃える大斧を両手で構える。手首から切れた鎖が垂れる。"""
from abyss import *
M = Model('abyss_knight', 256, 2, SH, uvh=128); C, S, bone = M.C, M.S, M.bone; M.pad = 1
FE = [(44, 42, 46), (74, 71, 76), (106, 103, 108), (142, 139, 144), (182, 179, 182)]; forgotten.RU = ember.RU
def fe(lift=0., rust=.3, **k):
    b = soft(FE, lift, k=4.5, **k); RS = [(88, 48, 34), (124, 70, 46), (152, 92, 62)]
    def f(q):
        c = b(q); return ramp(RS, .4 + 1.6 * rnd(q.i // 2, q.j // 2, q.n)) if noise(q, 4., 13) < rust * .75 + .08 and rnd(q.i // 2, q.j // 2, q.n, 5) > .15 else c
    return f
FR = [(70, 68, 72), (108, 106, 110), (146, 144, 148), (184, 182, 186)]; fer = lambda l=.2, r=.3, **k: rim(fe(l, r), FR, 1, **k); ob = lambda l=0.: ar(l, k=3.5)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 18, 0)); bone('chest', 'body', (0, 21, 0)); bone('head', 'chest', (0, 31.5, -6)); bone('head_fire', 'head', (0, 41.5, -6)); bone('cage', 'chest', (-7, 34, 8)); bone('cage_fire', 'cage', (-7, 38, 8)); bone('cloth_front', 'body', (0, 18, -3.5))
for s, n in ((1, 'right'), (-1, 'left')):
    bone(f'{n}_arm', 'chest', (11 * s, 31.5, -1)); bone(f'{n}_pauldron', 'chest', (10 * s, 32, -1)); bone(f'{n}_forearm', f'{n}_arm', (11 * s, 24, -1)); bone(f'{n}_leg', 'root', (4 * s, 17.5, 0)); bone(f'{n}_shin', f'{n}_leg', (4 * s, 10, -.25)); bone(f'{n}_foot', f'{n}_shin', (4 * s, 2.75, 0))
RH, LH = np.array([11.5, 19.5, -11.5]), np.array([-8.5, 17.5, -11.5]); limb(M, 'right_arm', 'right_forearm', (11, 15, -1), RH, (1, -.6, .6)); limb(M, 'left_arm', 'left_forearm', (-11, 15, -1), LH, (-1, -.4, .6)); feet(M, 4, 2.75, lambda s: (6 * s, 2.75, -1 * s), 14)
# ---- 兜 (前へ突き出す)
HF = ['....................', '....................', '....................', '....................', '....................', '....................', 'rrrrrrrrrrrrrrrrrrrr', 'r########rr########r', 'r##ooooo#rr#ooooo##r', 'r###oooo#rr#oooo###r', 'r########rr########r', 'rrrrrrrrrrrrrrrrrrrr', '....................', '..##..##....##..##..', '..##..##....##..##..', '..##..##....##..##..', '..##..##....##..##..', '..##..##....##..##..', '..##..##....##..##..', '..##..##....##..##..', '..##..##....##..##..', '..##..##....##..##..']
fr_ = lambda q: ramp(FR, 2.2 + (rnd(q.i, q.j) - .5)); C('head', 'helm', (-5, 29, -11), (5, 40, -1), art(fe(.35, .34), HF, 5, 40, .5, {'#': void, 'o': 5., 'r': fr_})); C('head', 'helm_ridge', (-1, 28.5, -11.75), (1, 41, 0), fe(.7, .2)); C('head', 'helm_top', (-4.25, 40, -10), (4.25, 40.75, -1.5), fe(.5)); S('head', 'brow', (.9, 36.75, -11.75), (5.4, 37.75, -10.5), fe(.8, .2), (0, 0, 6), (1, 37, -11)); S('head', 'cheek', (4.5, 29.5, -10.5), (5.5, 33.5, -3), fe(.2)); S('head', 'side_band', (4.75, 34, -11.4), (5.5, 37, -2), fe(.5, .2))
flame(M, 'head_fire', 'hf', (0, 40.5, -6), 9, 9, 7, 3, 5); hd = lambda y0, a, s, l=0.: rag(TL, y0, a, s, 1, l); C('head', 'hood', (-4.75, 29, -1.5), (4.75, 40.25, 1), ember.cloth(TL, .1)); C('chest', 'scarf', (-6, 28, -8), (6, 31.5, 2), ember.cloth(TL, .2)); C('chest', 'scarf_f', (-5.25, 21.5, -9), (5.25, 30, -8.5), hd(21.5, 5, 3, .3), (8, 0, 0), (0, 30, -8)); C('chest', 'neck', (-3.5, 29, -6.5), (3.5, 32.5, 0), void)
# ---- 胴 (前かがみ)
r, o = (-14, 0, 0), (0, 21, 0); C('body', 'waist', (-5.75, 17.5, -3.5), (5.75, 23, 3.5), lambda q: ramp(AR, .3) if q.face not in ('up', 'down') and (q.j % 4 == 3 or q.i % 5 == 4) else ramp(AR, 1.7 + .5 * rnd(q.i // 5, q.j // 4, q.n))); C('chest', 'chest_in', (-7.25, 21.5, -4), (7.25, 31, 5), ob(0), r, o); S('chest', 'pec', (.25, 23.5, -5), (7.75, 30, -2.5), fer(.2, .3, sides='b'), (-14, 0, -4), o); C('chest', 'back', (-8, 23, 2), (8, 32.5, 7), fe(0, .3), r, o)
S('chest', 'plate_low', (3, 21.75, -4.6), (7.25, 24.25, -1), fe(.3), (-14, 0, 14), o); hangchain(M, 'chest', 'chest_chain_r', (6, 28.5, -8.75), 7); hangchain(M, 'chest', 'chest_chain_l', (-6, 28.5, -8.75), 8)
C('body', 'belt', (-6.5, 17.5, -4.25), (6.5, 20.25, 4.25), lb); C('body', 'buckle', (-2.25, 17, -5), (2.25, 20.75, -4), art(isl, ['.........', '.........', '..####...', '..#......', '..####...', '..#......', '..####...'], 2.25, 20.75, .5, {'#': lambda q: ramp(LB, .5)})); C('body', 'pelvis', (-5.5, 14.5, -3.25), (5.5, 18, 3.25), ob(-.1)); C('cloth_front', 'tabard', (-3.25, 4.5, -4.5), (3.25, 17.5, -4), rag(TL, 4.5, 4, 5, .5, .3)); bone('cloth_back', 'body', (0, 18, 4)); C('cloth_back', 'skirt_b', (-4.5, 5, 4), (4.5, 18, 4.5), rag(TL, 5, 5, 6, .5))
# ---- 肩当てと鎖
for s, n in ((1, 'right'), (-1, 'left')):
    b = f'{n}_pauldron'; m = n[0]; r2, o2 = (-6, 0, -16 * s), (10 * s, 32, -1); mm = lambda a, z: ((min(a[0] * s, z[0] * s), a[1], a[2]), (max(a[0] * s, z[0] * s), z[1], z[2]))
    C(b, f'pd_{m}', *mm((7.5, 29.5, -6), (16, 35.5, 4.5)), fe(.3), r2, o2); C(b, f'pd_{m}_top', *mm((8, 35.5, -4.5), (13.5, 37.25, 3)), fe(.5), r2, o2); C(b, f'pd_{m}_rim', *mm((7, 27, -6.75), (17, 29.75, 5.25)), fer(.2), r2, o2); C(b, f'pd_{m}_in', *mm((6.25, 28.5, -7), (7.75, 38.5, 5.5)), fer(.3, .3), r2, o2)
    R = rot(r2); w = lambda p: np.array(o2) + R @ (np.array([p[0] * s, p[1], p[2]]) - o2); chain1(M, b, f'pc_{m}', [w((8, 30.5, -7.3)), w((12, 33.5, -7.1)), w((16.6, 34.5, -5.5)), w((16.9, 34, 2))], FR, 1.75, 2.75)
# ---- 腕
S('right_arm', 'arm', (8.25, 23, -4), (13.75, 31, 2), ob(.1)); S('right_forearm', 'fore', (8.25, 17.5, -4), (13.75, 24.5, 2), fer(.25)); S('right_forearm', 'fore_in', (8.75, 16.5, -3.5), (13.25, 18, 1.5), ob(0)); S('right_forearm', 'hand', (8.75, 12.75, -3.5), (13.25, 17, 1.5), ob(.1)); [S('right_forearm', f'finger_{k + 1}', (8, 12.75, -3.75 + 1.4 * k), (10, 15.75, -2.55 + 1.4 * k), ob(.6 - .3 * (k % 2))) for k in range(4)]
for k, y in enumerate((22.25, 20)): S('right_forearm', f'cuff_{k + 1}', (7.9, y, -4.35), (14.1, y + 1.5, 2.35), lambda q: ramp(FR, 2.6 - .8 * (q.j == 2)) if q.i % 5 < 4 and not (q.j == 1 and q.i % 5 in (1, 2)) else ramp(FE, .2))
for s, n, L in ((1, 'right', 10), (-1, 'left', 11)): hangchain(M, f'{n}_forearm', f'{n}_wrist_chain', (13 * s, 18, 1), L, FR, 1.75, 2.75)
# ---- 脚
S('right_leg', 'thigh', (1.25, 9.5, -3), (6.75, 17.5, 3), ob(.1)); S('right_shin', 'knee', (1, 8, -4), (7, 13, -1), fer(.4)); S('right_shin', 'shin', (1.25, 2.75, -2.75), (6.75, 10, 3), ob(-.1)); S('right_foot', 'foot', (.75, 0, -3.5), (7.25, 3.25, 3.5), ob(0)); S('right_foot', 'toe', (1, 0, -6.5), (7, 2.5, -3.25), ob(.35))
# ---- 背の檻
bx = [-12.5, 34, 2.5], [-1.5, 45, 13.5]; ct = metal(FE, lift=-.2)
def bars(q):
    if q.face in ('up', 'down'): return None if (q.i % 5) in (1, 2, 3) and (q.j % 5) in (1, 2, 3) else ct(q)
    return ct(q) if q.i % 5 == 0 or q.j % 9 in (0, 1) or edge(q)[0] < 1 else None
bars.cut = True; C('cage', 'cage_bars', (-12.5, 35, 2.5), (-1.5, 44.5, 13.5), bars); C('cage', 'cage_floor', (-13, 34, 2), (-1, 35.25, 14), ct); 
for k, (a, z) in enumerate([((-13, 44, 2), (-1, 45.5, 3.25)), ((-13, 44, 12.75), (-1, 45.5, 14)), ((-13, 44, 3.25), (-11.75, 45.5, 12.75)), ((-2.25, 44, 3.25), (-1, 45.5, 12.75))]): C('cage', f'cage_rim{k + 1}', a, z, fe(.4))
for k, (x, z) in enumerate([(-13, 2), (-2.25, 2), (-13, 12.75), (-2.25, 12.75)]): C('cage', f'cage_post{k + 1}', (x, 35, z), (x + 1.25, 44.25, z + 1.25), fe(.2))
flame(M, 'cage_fire', 'cg', (-7, 35.25, 8), 9, 9, 13, 3, 0); C('cage_fire', 'cg_core', (-8.75, 35.25, 6.25), (-5.25, 39.5, 9.75), soul(35, 40, 3, 5.2)); C('cage_fire', 'cg_sp1', (-5.5, 47, 7), (-4.5, 48, 8), lambda q: glowc(2.4)); C('cage_fire', 'cg_sp2', (-9, 48.5, 9), (-8, 49.5, 10), lambda q: glowc(1.8)); C('chest', 'cage_arm', (-9, 29, 5), (-5, 34.25, 9), fe(-.2))
# ---- 大斧: ローカル +Y が頭、-Z が刃、+Z がとげ
H = hold(M, 'axe', 'right_forearm', RH, unitv(RH - LH + [3, .4, -.5]), (.05, 1, .15)); A = lambda n, a, z, p, *r, **k: C('axe', n, H + a, H + z, p, *r, **k)
A('haft', (-1, -27, -1), (1, 17, 1), lambda q: ramp(AR, 2 + (rnd(q.i, q.j) - .5)) if -15 < q.y - H[1] < -8 else grain(LB, .2)(q)); A('butt', (-2, -28, -2), (2, -23.5, 2), rim(isl, FR)); A('butt_t', (-1.25, -29.5, -1.25), (1.25, -28, 1.25), lb); A('cap', (-1.25, 16, -1.25), (1.25, 18.5, 1.25), lb)
stud = lambda q: ramp(IS, 4.) if q.face in ('east', 'west') and q.i % 8 in (3, 4) and q.j in (q.h // 2 - 1, q.h // 2) else isl(q); A('socket', (-1.75, 7, -2.25), (1.75, 16, 2.25), lambda q: ramp(IS, 4.) if q.face in ('east', 'west') and (int((q.y - H[1]) * 2) - 14) % 6 in (2, 3) and abs(q.z - H[2]) < .6 else isl(q))
def ax(q):
    if q.face in ('east', 'west'):
        c = hot(q, 4, .05, .3, 5)
        if c: return c
    return ob(.1)(q)
for k, (z0, z1, y0, y1) in enumerate([(-5, -2, 8, 15), (-7.5, -5, 6.5, 16.5), (-10, -7.5, 5, 18.5), (-12, -10, 3, 20.5)]): A(f'blade_{k + 1}', (-.75 + .05 * k, y0, z0 - .05), (.75 - .05 * k, y1, z1), ax)
def bl_edge(q):
    if q.face not in ('east', 'west'): return None
    y, z = q.y - H[1] - 11.75, -(q.z - H[2]); lim = 14.6 - .045 * y * y - .9 * rnd(int((y + 40) * 2) // 3, 2)
    if z > lim or abs(y) > 10.4: return None
    return glowc(4.2 + .8 * rnd(q.i, q.j)) if z > lim - .9 else ramp(IS, 3.4 + (rnd(q.i // 2, q.j // 2) - .5))
bl_edge.cut = True; A('edge', (-.25, 1, -15), (.25, 22.5, -9), bl_edge); A('horn_a', (-.6, 20, -13), (.6, 22, -10.5), ob(.4)); A('horn_b', (-.6, 1.5, -13), (.6, 3.5, -10.5), ob(.4))
for k, (z0, z1, y0, y1) in enumerate([(2, 4.5, 8.5, 14.5), (4.5, 7, 9.5, 13.5), (7, 9.5, 11, 13.5), (9.5, 12, 12, 13.5)]): A(f'spike_{k + 1}', (-.7 + .06 * k, y0, z0), (.7 - .06 * k, y1, z1), metal([mix(a, b, .15 + .2 * k) for a, b in zip(AR, IS)]))
bone('axe_fire', 'axe', H + [0, 11, 2]); R, _ = world(M, 'axe_fire'); M.bones['axe_fire']['rot'] = euler(R.T); o_ = H + [0, 11, 2]; flame(M, 'axe_fire', 'af', o_, 7, 11, 17, 3, 4)
arc(M, 'fx_slash', (0, 27, 1), 8, 38, 6); burst_(M, 'fx_chips', (0, 25, 0), 5, [(math.sin(.8 * k) * r, 0, math.cos(.8 * k) * r, w, h, g) for k, (r, w, h, g) in enumerate([(4, 4, 10, 0), (6, 4, 8, 0), (5, 4, 11, 0), (6, 3, 7, 0), (4, 4, 9, 0), (6, 4, 8, 0), (5, 3, 10, 0), (6, 4, 7, 0), (9, 2, 4, 1), (10, 2, 3, 1), (9, 2, 4, 1), (10, 2, 3, 1)])], rock(BS))
if __name__ == '__main__':
    import abyss_small; finish(M, abyss_small.executioner)
