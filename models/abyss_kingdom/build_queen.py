#!/usr/bin/env python3
"""深淵の王妃 soulfire_archer: 黒い冠と魂の火の髪をもつ骸骨の王妃。裾の内側で火が燃える黒いドレス、鏡のような宝玉の杖、左の手のひらに魂火の玉。王家の旗が鎖で従う。"""
from abyss import *
M = Model('soulfire_archer', 256, 2, SH, uvh=128); C, S, bone = M.C, M.S, M.bone; M.pad = 1
QN = [(20, 18, 32), (34, 31, 50), (50, 46, 70), (72, 67, 96), (102, 97, 128)]; qn = lambda l=0., **k: soft(QN, l, **k); lace = [(70, 82, 100), (106, 122, 140), (146, 162, 178), (190, 204, 214)]
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 25, 0)); bone('chest', 'body', (0, 28, 0)); bone('head', 'chest', (0, 37, 0)); bone('crown_fire', 'head', (0, 45.5, 0)); bone('hair_back', 'head', (0, 44, 4)); bone('robe_front', 'body', (0, 25.5, -3)); bone('robe_back', 'body', (0, 25.5, 3))
for s, n in ((1, 'right'), (-1, 'left')): bone(f'{n}_arm', 'chest', (5.75 * s, 34.75, 0)); bone(f'{n}_forearm', f'{n}_arm', (5.75 * s, 28, 0)); bone(f'{n}_sleeve', f'{n}_forearm', (5.75 * s, 26, 0)); bone(f'{n}_leg', 'body', (3 * s, 25.5, 0))
RT, LT = np.array([14, 27.5, -5]), np.array([-14.5, 28, -7]); limb(M, 'right_arm', 'right_forearm', (5.75, 20.5, 0), RT, (.7, -1, .4)); limb(M, 'left_arm', 'left_forearm', (-5.75, 20.5, 0), LT, (-.7, -1, .4))
# ---- 頭、髪、冠
skull(M, 'head', (0, 38, 0), 1); hr = lambda y0, a, s, l=0.: torn(lambda q: glowc(2.7 + l + 1.3 * rnd(q.i // 1, q.n, s) + .7 * (rnd(q.i, q.j // 4, q.n) - .5)), y0, a, .5, s)
S('head', 'hair_s', (4, 33, -4), (5, 45.5, 4), hr(33, 3, 1, .2), (0, 0, 5), (4, 45, 0)); S('head', 'hair_f', (2.5, 35, -5), (5, 45.5, -4), hr(35, 5, 2, .5), (0, 0, 4), (4, 45, -4)); S('head', 'hair_l', (4.5, 33.5, -4.5), (5.5, 41, -1), hr(33.5, 3, 3), (0, 0, 8), (4.5, 41, -3)); C('hair_back', 'hair_b', (-4.75, 30, 3.75), (4.75, 45.5, 4.75), hr(30, 5, 4)); C('hair_back', 'hair_b2', (-3.75, 28, 4.75), (3.75, 44.5, 5.25), hr(28, 5, 5, .4)); C('head', 'scalp', (-4.5, 44.5, -4.5), (4.5, 46.25, 4.5), lambda q: glowc(2.8 + rnd(q.i, q.n)))
def bnd(q):
    if q.face in ('up', 'down'): return VOID
    if q.j in (0, q.h - 1): return ramp(QN, 3.2)
    return glowc(4.4) if q.i % 4 == 1 and q.j in (2, 3) else qn(.3)(q)
C('head', 'band', (-5, 43.75, -5), (5, 46.75, 5), bnd); C('head', 'gem_f', (-1.75, 43.5, -5.75), (1.75, 47, -4.5), art(qn(.8), ['...oo..', '..oooo.', '.oooooo', '..oooo.', '...oo..'], 1.75, 46.5, .5, {'o': 4.8}), (0, 0, 45), (0, 45.25, -5)); C('head', 'gem_drop', (-.5, 41.5, -5.5), (.5, 43.5, -4.75), qn(.6))
tip = lambda q: glowc(4.6 - .4 * q.j)
for k, (x, z, h, w) in enumerate([(0, -4.75, 52.5, 1.5), (4.5, -4.5, 50.5, 1.25), (4.75, 0, 51.5, 1.5), (4.5, 4.5, 50.5, 1.25), (0, 4.75, 51.5, 1.5), (2.5, -4.75, 48.75, 1), (2.5, 4.75, 48.75, 1), (4.75, -2.4, 48.75, 1), (4.75, 2.4, 48.75, 1)]):
    f = lambda n, a, z_, p: (S if x else C)('head', n, a, z_, p); u = w / 2; f(f'spike_{k + 1}', (x - u, 46.5, z - u), (x + u, h - 1.5, z + u), qn(.4)); f(f'spike_t{k + 1}', (x - .25 - .25 * (w > 1), h - 1.5, z - .25 - .25 * (w > 1)), (x + .25 + .25 * (w > 1), h, z + .25 + .25 * (w > 1)), tip)
    if w > 1.2: f(f'spike_k{k + 1}', (x - u - .5, h - 4, z - u - .5), (x + u + .5, h - 2.75, z + u + .5), qn(.7))
flame(M, 'crown_fire', 'cf', (0, 46, 0), 7, 7, 5, 3, 5); C('chest', 'neck', (-1.5, 34.5, -1.5), (1.5, 37.5, 1.5), tone(BO, (3, 1), 1.6))
# ---- 胴: 光る筋の入った胸衣
C('chest', 'bust', (-4.75, 30.5, -3.25), (4.75, 35.5, 3), qn(.1)); S('chest', 'bust_f', (.25, 30.75, -4.5), (4.25, 33.75, -2.75), qn(.35), (0, 5, 0), (0, 32, -4)); C('chest', 'waist', (-3.5, 26, -2.5), (3.5, 31, 2.5), qn(0)); C('chest', 'corset', (-1, 26, -3.25), (1, 32, -2.25), lambda q: glowc(4.4 - 1.6 * (abs(q.i + .5 - q.w / 2) > 1) + (rnd(q.i, q.j) - .5) * 1.2) if q.face == 'north' else qn(0)(q))
def nk(q):
    if q.face not in ('north', 'up'): return qn(.4)(q)
    d = (35.75 - q.y) * 1. + abs(q.x) * .95
    return ramp(lace, 1.6 + 1.8 * rnd(q.i, q.j)) if d < 3.6 else ramp(QN, 3) if d < 4.2 else None
nk.cut = True; C('chest', 'neckline', (-4, 31, -4.75), (4, 36, -4.25), nk); C('chest', 'brooch', (-.75, 33.5, -5.25), (.75, 35, -4.5), gemsq(lace, 0)); C('chest', 'brooch_b', (-.5, 32, -5.1), (.5, 33, -4.5), gemsq(lace, 0))
S('body', 'belt', (0, 24.75, -3.75), (5, 26.25, 3.25), rim(qn(.4), lace, 1, sides='b', lift=-.6), (0, 0, 12), (0, 25, 0)); C('body', 'belt_gem', (-1.5, 23.25, -4.75), (1.5, 26.25, -3.5), art(qn(.8), ['..oo..', '.oooo.', 'oooooo', 'oooooo', '.oooo.', '..oo..'], 1.5, 26.25, .5, {'o': 4.7}), (0, 0, 45), (0, 24.75, -4))
# ---- 肩: 羽のように反る黒い棘と、青白い毛
for s, n in ((1, 'right'), (-1, 'left')):
    m = n[0]
    for k, (x, y, z, d) in enumerate([(4, 35, -2, (1, .15, -.25)), (4, 35.5, .5, (1, .4, 0)), (3.5, 35, 2.5, (1, .2, .4))]): path(M, 'chest', f'thorn_{m}{k + 1}', (x * s, y, z), [((d[0] * s, d[1], d[2]), 2.25, 3.25), ((d[0] * s, d[1] + .1, d[2]), 1.75, 2), ((.45 * s, 1, d[2]), 1.25, 1.75)], lambda u: qn(.2 + .5 * u))
    panel(M, 'chest', f'fur_{m}', (4.5 * s, 34.5, 0), 0, -90 * s, 62, 6.5, 4.5, torn(lambda q: ramp(LV, 3.2 + rnd(q.i, q.j)), 30, 2, .5, 8)); 
# ---- スカート: 内側の火と、段になった黒い布
O = (0, 25.5, 0); ed = lambda y0, a, s, l=0.: (lambda b: torn(lambda q: ramp(lace, 1.6 + rnd(q.i, q.j)) if q.y < y0 + a * rnd(((q.x if q.face in ('north', 'south') else q.z) + 90) / 1, s, 41) ** 1.3 + 1 else b(q), y0, a, 1, s))(qn(l))
C('body', 'pelvis', (-3.75, 21, -2.75), (3.75, 25.5, 2.75), qn(-.2)); bone('soul_skirt', 'body', (0, 22, 0))
for k in range(8): panel(M, 'soul_skirt', f'sk_{k + 1}', (0, 20, 0), 2.6, 45 * k + 22.5, 13, 5, 19.5, torn(soul(0, 20, 4.6, 1.8), .5, 4, 1, 20 + k))
chev = lambda q: ramp(lace, 1.8) if q.face in ('north', 'south') and abs(q.x) < 1.6 and int(q.y * 2 - abs(q.x) * 2.5) % 9 < 1 and q.y > 9 else qn(.25)(q)
def tab(q):
    if q.face in ('north', 'south') and q.y < 4.5 + abs(q.x) * 3.4: return None
    return ramp(lace, 1.9) if edge(q)[0] == 0 or q.y < 4.5 + abs(q.x) * 3.4 + 1 else chev(q)
tab.cut = True; panel(M, 'robe_front', 'tabard', (0, 25.5, 0), 3.6, 0, 6, 4.5, 21, tab)
for s, n in ((1, 'right'), (-1, 'left')):
    for k, (a, t, w, L) in enumerate([(38, 13, 5, 24), (76, 19, 5.5, 25.5), (114, 19, 5.5, 25.5), (150, 15, 5, 25)]):
        panel(M, f'{n}_leg', f'sd_{n[0]}{k + 1}', O, 3.4, -a * s, t, w, L, soulrag(QN, 25.5 - L, 6, 9, 30 + k + 5 * (s > 0), 1, .15)); panel(M, f'{n}_leg', f'su_{n[0]}{k + 1}', O, 3.9, -a * s, t + 5, w + .5, 11.5 - 1.5 * (k == 0), ed(14 + 1.5 * (k == 0), 3, 40 + k, .3))
panel(M, 'robe_back', 'sb', O, 3.6, 180, 13, 6, 25, soulrag(QN, .5, 6, 9, 50, 1, .1)); panel(M, 'robe_back', 'sb_u', O, 4.1, 180, 18, 6, 12, ed(13.5, 3, 51, .3))
# ---- 腕と、裂けた広い袖
def slv(q):
    if q.face == 'down': return VOID
    if q.face != 'up' and q.y < 23.5: return ramp(lace, 2.4) if q.y < 21.5 and q.y >= 20.5 else ramp(lace, 1.6 + rnd(q.i, q.j)) if (q.i // 2 + q.j // 2) % 3 == 0 else qn(0)(q)
    return qn(.1)(q)
S('right_arm', 'arm', (4.25, 27, -1.75), (7.25, 34.75, 1.75), qn(.1)); S('right_sleeve', 'sleeve', (3.75, 20.5, -2.5), (7.75, 28.5, 2.5), slv); S('right_sleeve', 'sleeve_d', (4, 19.5, 2.25), (7.5, 26.5, 4.75), slv)
S('right_sleeve', 'sleeve_t', (3.75, 13, 2.75), (7.75, 20.5, 3.25), soulrag(QN, 13, 4, 16, 60)); S('right_sleeve', 'sleeve_t2', (4.25, 12, 4.25), (7.25, 20, 4.75), soulrag(TL, 12, 4, 15, 61, 1, .4))
bn = lambda l=0.: soft(BO, l, k=3); C('right_forearm', 'hand_r', (4.75, 19, -1.25), (7, 21.5, 1.25), bn()); [C('right_forearm', f'finger_r{k + 1}', (4.25, 18.75, -1.5 + .75 * k), (5.5, 20.75, -.9 + .75 * k), bn(.5 - .5 * (k % 2))) for k in range(4)]
hx = -5.75; bone('left_hand', 'left_forearm', (hx, 20.5, 0)); R, _ = world(M, 'left_hand'); M.bones['left_hand']['rot'] = euler(R.T @ basis((-.75, .12, -.62), (0, -1, 0))); C('left_hand', 'palm', (hx - 1.4, 19.5, -.6), (hx + 1.4, 22.5, .5), bn())
for k in range(4): C('left_hand', f'finger_l{k + 1}', (hx - 1.5 + .8 * k, 22.25, -.35), (hx - .9 + .8 * k, 24.25 + .5 * (k in (1, 2)), .35), bn(.4), (-14, 0, 7 - 5 * k), (hx - 1.2 + .8 * k, 22.25, 0)); C('left_hand', f'finger_t{k + 1}', (hx - 1.45 + .8 * k, 24 + .5 * (k in (1, 2)), .1), (hx - .95 + .8 * k, 25.75 + .5 * (k in (1, 2)), .7), bn(.2), (-38, 0, 7 - 5 * k), (hx - 1.2 + .8 * k, 23.5, 0))
C('left_hand', 'thumb', (hx + 1.2, 20, -.7), (hx + 1.9, 22.5, 0), bn(.3), (-20, 0, -32), (hx + 1.4, 20, 0))
# ---- 手のひらの魂火
OP = np.array([-16.5, 33.5, -8.5]); bone('orb', 'root', OP); C('orb', 'orb_a', OP - 1.75, OP + 1.75, lambda q: glowc(5.1 - .8 * rnd(q.i, q.j, q.n)), (0, 20, 0), [float(v) for v in OP]); C('orb', 'orb_b', OP - 1.75, OP + 1.75, lambda q: glowc(3.6 + rnd(q.i, q.j, q.n)), (45, 20, 45), [float(v) for v in OP]); flame(M, 'orb', 'of', OP - [0, 1.5, 0], 5.5, 8.5, 9, 2, 4)
# ---- 杖
H = hold(M, 'staff', 'right_forearm', RT, (.1, 1, -.06), (-.12, 0, 1)); A = lambda n, a, z, p, b='staff', *r: C(b, n, H + a, H + z, p, *r); qi = metal([mix(a, b, .5) for a, b in zip(QN, IS)], lift=.2)
A('haft', (-.75, -15.5, -.75), (.75, 8, .75), lambda q: ramp(QN, 2.4 - (q.j % 6 == 5) + (rnd(q.i, q.j // 2) - .5))); A('foot', (-1.25, -16.5, -1.25), (1.25, -15, 1.25), qi); A('foot_gem', (-1, -18.5, -1), (1, -16.5, 1), lambda q: glowc(4.6 - rnd(q.i, q.j))); A('foot_gem2', (-1.5, -18, -.75), (1.5, -17, .75), lambda q: glowc(3)); A('ringa', (-1.25, 5, -1.25), (1.25, 6.25, 1.25), qi); A('ringb', (-1.5, 7, -1.5), (1.5, 8, 1.5), qi)
A('boss', (-1.75, 8, -1.5), (1.75, 11.5, 1.5), art(qn(.7), ['..oo..', 'oooooo', 'oooooo', '..oo..', '..oo..'], H[0] + 1.5, H[1] + 11, .5, {'o': 4.7})); A('fr_low', (-3.5, 11, -1), (3.5, 12.5, 1), qi)
for s, m in ((1, 'a'), (-1, 'b')):
    path(M, 'staff', f'fr_{m}', H + [3.25 * s, 11.75, 0], [((.6 * s, 1, 0), 1.5, 2), ((.12 * s, 1, 0), 1.5, 3.5), ((-.25 * s, 1, 0), 1.25, 2.5), ((.5 * s, 1, 0), 1, 1.75)], lambda u: qi); path(M, 'staff', f'fs_{m}', H + [4.5 * s, 14.5, 0], [((1 * s, .3, 0), 1, 1.75), ((.1 * s, 1, 0), .75, 1)], lambda u: qi); path(M, 'staff', f'ft_{m}', H + [2 * s, 9.5, 0], [((1 * s, .1, 0), 1, 2), ((.1 * s, 1, 0), .75, 1)], lambda u: qi)
    bone(f'staff_chain_{m}', 'staff', H + [3.25 * s, 9.5, 0]); chain1(M, f'staff_chain_{m}', f'sc{m}_', [H + [3.25 * s, 9.5, 0], H + [3.25 * s, 3.5, 0]])
def mir(q):
    x, y = (q.x - H[0]) / 2.5, (q.y - H[1] - 16) / 3.75; r = x * x + y * y
    if q.face not in ('north', 'south'): return None
    if r > 1.05: return None
    return ramp(IS, 3.6) if r > .72 else glowc(4.9 if (q.i + q.j) % 7 in (0, 1) else 4.2 - .5 * r)
mir.cut = True; A('mirror', (-2.5, 12.25, -.5), (2.5, 19.75, .5), mir); A('mirror_in', (-1.5, 13.5, -.4), (1.5, 18.5, .4), lambda q: glowc(4)); bone('staff_fire', 'staff', H + [0, 20.5, 0]); flame(M, 'staff_fire', 'sf', H + [0, 20.25, 0], 2.5, 4, 11, 2, 1)
# ---- 王家の旗: 冠をかぶった髑髏
EM = ['.........', '.o..o..o.', '.oo.o.oo.', '.ooooooo.', '..#ooo#..', '.oo#o#oo.', '..ooooo..', '..o#o#o..', '...ooo...', '....o....']
def flag(b, name, p):
    x, y, z = p; w = 2.25
    def f(q):
        if q.face not in ('north', 'south'): return None if q.face == 'down' else ramp(QN, 2)
        i, j = int((x + w - q.x) * 2) if q.face == 'north' else int((q.x - x + w) * 2), int((y - q.y) * 2); c = abs(i - 4)
        if j > 11 + (3 - c) * 1.2 + (2 if c < 1 else 0) - 1.5 * (rnd(i, 3) > .6): return None
        if 0 <= j - 1 < 10 and 0 <= i < 9 and EM[j - 1][i] == 'o': return lit((86, 150, 170) if j < 9 else (66, 122, 146))
        return ramp(QN, 2.6 - .8 * (c == 4) + (rnd(i, j) - .5) * .5)
    f.cut = True; C(b, name, (x - w, y - 7.5, z - .25), (x + w, y, z + .25), f)
for k, p in enumerate([(9.5, 45, 4), (-10.5, 48, 3)]): bone(f'banner_{k + 1}', 'root', p, (0, (-14, 14)[k], 0)); flag(f'banner_{k + 1}', f'bn_{k + 1}', p)
for s, n in ((1, 'right'), (-1, 'left')):
    p, q = np.array([3.5 * s, 26, 3.5]), np.array([15. * s, 13, 5]); b = f'{n}_tether'; bone(b, 'body', p); m = (p + q) / 2 - [0, 1.5, 0]; chain1(M, b, f'tc_{n[0]}', [p, m, q], [mix(a, c, .45) for a, c in zip(IS, LV[1:])], 1.5, 2.75, .5); bone(f'{n}_banner', b, q); flag(f'{n}_banner', f'bt_{n[0]}', q + [0, .25, 0])
for k, (x, y, z) in enumerate([(12, 5, -4), (-12, 6, -5), (-14, 12, -3), (9, 14, -8), (-6, 2.5, -13), (5, 1.5, -13)]): bone(f'spark_{k + 1}', 'root', (x, y, z), (0, 30 * k, 0)); C(f'spark_{k + 1}', f'spark_{k + 1}_c', (x - .5, y - .5, z - .5), (x + .5, y + .5, z + .5), lambda q, k=k: glowc(3 + k % 2))
burst_(M, 'fx_flash', (0, 30, 0), 3, [(math.sin(a) * r, y, math.cos(a) * r, w, w, 1) for a, r, y, w in ((0, 0, 0, 3), (1, 3, 2, 1.5), (2.1, 4, -2, 1.5), (3.3, 3, 3, 2), (4.4, 5, 1, 1.5), (5.4, 4, -3, 1.5), (.5, 6, 0, 1.5), (3.8, 6, -1, 1.5))])
if __name__ == '__main__':
    import abyss_small; finish(M, abyss_small.queen)
