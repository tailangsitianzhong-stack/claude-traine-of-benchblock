#!/usr/bin/env python3
"""霧の術師 mist_caller: 枝角の石兜をかぶった黒衣の術師。裾は霧に溶けて浮く。右手に太陽の輪の杖、まわりを文字入りの石が巡る。"""
from forgotten import *
M = Model('mist_caller', 256, 2, SH, uvh=64); C, S, bone = M.C, M.S, M.bone; M.pad = 1
GR = [(50, 49, 48), (80, 78, 76), (112, 109, 105), (146, 142, 136), (180, 176, 168)]; st = lambda lift=0., **k: rock(GR, 0, 0, lift=lift, **k); dark = lambda l=0.: ember.cloth(NV, l); br = [(46, 34, 32), (70, 52, 46), (98, 74, 62), (126, 98, 80)]; brown = lambda l=0.: ember.cloth(br, l); gold = tone([(120, 76, 28), (168, 114, 40), (214, 158, 62), (244, 200, 108)], base=1.7)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 17, 0)); bone('chest', 'body', (0, 19, 0)); bone('head', 'chest', (0, 29.5, 0)); bone('ring', 'chest', (0, 33.5, 5)); bone('scarf', 'chest', (0, 29, 0)); bone('robe_front', 'body', (0, 17, -2.5)); bone('robe_back', 'body', (0, 17, 2.5))
for s, n in ((1, 'right'), (-1, 'left')): bone(f'{n}_arm', 'chest', (6.5 * s, 27, 0)); bone(f'{n}_forearm', f'{n}_arm', (6.5 * s, 20.75, 0)); bone(f'{n}_sleeve', f'{n}_forearm', (6.5 * s, 19, 0)); bone(f'{n}_leg', 'body', (3.25 * s, 17, 0), (0, 0, 6 * s)); bone(f'{n}_sash', 'chest', (3.75 * s, 27.5, -3.6), (0, 0, 5 * s))
RT, LT = np.array([12.5, 21.5, -5]), np.array([-13, 21.5, -6]); limb(M, 'right_arm', 'right_forearm', (6.5, 14, 0), RT, (.8, -1, .3)); Fl = limb(M, 'left_arm', 'left_forearm', (-6.5, 14, 0), LT, (-.8, -1, .3))
# ---- 兜
def face(q):
    if q.face == 'north' and q.y < 34:
        ax = abs(q.x)
        if ax < .9: return st(.5)(q)
        if 32.4 <= q.y < 34 and ax < 3.1: return glowc(4.8 if 1.25 <= ax < 2.6 and 32.9 <= q.y < 33.5 else 0) if 1.25 <= ax < 2.6 and 32.9 <= q.y < 33.5 else VOID
        if ax < 1.6 + .15 * (32.4 - q.y): return VOID
    return st(.1)(q)
C('head', 'helm', (-3.75, 29.25, -4), (3.75, 37, 3.25), face); C('head', 'helm_top', (-2.75, 37, -3.25), (2.75, 38.25, 2.25), st(.35)); C('head', 'nasal', (-.75, 30, -4.75), (.75, 34.5, -3.75), st(.6)); S('head', 'cheek', (2.25, 29, -4.6), (3.9, 32.5, -3.5), st(.35)); S('head', 'brow', (.5, 33.9, -4.75), (4.25, 35, -3.5), st(.5), (0, 0, 8), (.5, 34, -4))
sun = stamp(lambda r: None, SUN15, 0, 36.5, halo=False, v=4.5); flat(M, 'head', 'helm_sun', (-3.75, 32.75, -5.25), (3.75, 40.25, -4.85), sun); C('head', 'sun_core', (-1, 35.5, -5.4), (1, 37.5, -4), amber(5, 4)); C('head', 'sun_plate', (-2.5, 34.5, -4.8), (2.5, 39, -3.5), st(.3))
def antler(n, pts, w, t=1.25, l=.3):
    for k, (p, q) in enumerate(zip(pts, pts[1:])):
        for s, m in ((1, 'r'), (-1, 'l')): seg(M, 'head', f'{n}_{k + 1}_{m}', np.array(p) * [s, 1, 1], np.array(q) * [s, 1, 1], w, t, st(l), (0, 0, 1), w / 2 - .05)
antler('ant_a', [(2, 38, -2.5), (2, 41, -2.5), (1.6 + .9, 43, -2.5), (2.5, 45.5, -2.5)], 1.25); antler('ant_b', [(3.25, 36.5, -2.4), (5, 38.5, -2.4), (5, 42, -2.4)], 1.25, 1.1); antler('ant_c', [(3.5, 35, -2.3), (7, 35.5, -2.3), (7, 38.5, -2.3)], 1.25, 1); antler('ant_d', [(2, 41, -2.45), (3.75, 41, -2.45)], 1, 1.15)
C('head', 'neck', (-2.5, 26.5, -2.5), (2.5, 29.5, 2.5), lambda q: VOID)
# ---- 頭の後ろの切れた石の輪
ringz(M, 'ring', 'ring', (0, 33.5, 5.5), 8, 1.5, 1.5, 14, st(0), skip=(0, 1, 5, 6, 7, 8, 13)); ringz(M, 'ring', 'ring_low', (-1, 20, 6), 7, 1.5, 1.5, 12, st(0), skip=(0, 1, 2, 4, 5, 6, 7, 8, 9, 10, 11))
# ---- 首布、肩板
C('scarf', 'scarf_a', (-5, 26, -4), (5, 28.5, 3.75), brown(.1)); C('scarf', 'scarf_b', (-4.25, 28, -3.5), (4.25, 30, 3.5), lambda q: ramp(br, .3) if q.face == 'up' else brown(.45)(q)); C('scarf', 'scarf_c', (-3.75, 24.75, -4.5), (3.75, 27, -2.5), brown(.3)); C('scarf', 'scarf_d', (-2, 23.5, -4.4), (2, 25, -2.75), brown(-.1))
S('chest', 'plate', (3.25, 27.25, -4.75), (8, 29.25, -2), lambda q: glowc(4) if q.face == 'north' and q.j in (1, 2) and rnd(q.i, q.j, 7) > .5 and 1 < q.i < q.w - 2 else st(.3)(q), (0, 0, -12), (4, 28, -3)); S('chest', 'sh', (4.5, 25.5, -3.25), (9.75, 28.5, 3.25), framey(brown(0.), gold, 1), (0, 0, -20), (5, 28, 0)); S('chest', 'sh_b', (6, 24, -2.75), (10, 26.25, 2.75), st(-.1), (0, 0, -28), (6, 26, 0))
# ---- 胴
C('chest', 'chest_box', (-5, 19, -2.75), (5, 27.5, 2.75), dark(.1)); flat(M, 'chest', 'chest_mark', (-2.5, 20.75, -3.25), (2.5, 23.75, -2.85), lambda q: glowc(4) if q.j < 6 and ['....##....', '#...##...#', '##.####.##', '.###..###.', '..######..', '....##....'][q.j][q.i % 10] == '#' else None)
C('body', 'belt', (-5.25, 17, -3), (5.25, 19, 3), brown(.2)); C('body', 'gem_frame', (-1.75, 16.25, -4), (1.75, 19.75, -2.75), st(.4), (0, 0, 45), (0, 18, -3.5)); C('body', 'gem', (-1, 17, -4.4), (1, 19, -3.5), amber(4.9, 3), (0, 0, 45), (0, 18, -3.5)); C('robe_front', 'tab', (-1.5, 11.5, -3.9), (1.5, 17, -3.1), st(.2)); C('robe_front', 'tab_tip', (-.75, 10.25, -3.8), (.75, 11.75, -3.2), st(.1))
# ---- 文字の帯
sash = lambda y, a, s: (lambda f: setattr(f, 'cut', True) or f)(lambda q, t=torn(framey(runes(brown(.1), 4.1, 6), gold, 1), y, a, 1, s): t(q))
S('right_sash', 'sash', (2, 10, -4.25), (5, 28, -3.75), sash(10, 2.5, 3))
# ---- 法衣の裾
rb = lambda y, a, s, l=0., c=NV: rag(c, y, a, s, 1, l); C('body', 'hip', (-5, 13.5, -2.75), (5, 17.25, 2.75), dark(-.1)); C('robe_front', 'rf', (-2.5, 6.5, -3.25), (2.5, 17, -2.75), rb(6.5, 4, 1, .1, br)); S('right_leg', 'ra', (1.5, 6, -3.5), (6, 17, -3), rb(6, 4, 2, .25), (0, 0, 4), (3, 17, -3)); S('right_leg', 'rs', (5, 5.5, -3), (5.5, 17, 3), rb(5.5, 4, 3), (0, 0, 9), (5, 17, 0)); C('robe_back', 'rbk', (-3, 5.5, 3), (3, 17, 3.5), rb(5.5, 4, 4)); S('right_leg', 'rbs', (1.5, 6, 2.75), (6, 17, 3.25), rb(6, 4, 5, -.1), (0, 0, 4), (3, 17, 3)); S('right_leg', 'trim', (3.25, 12.5, -3.9), (6.25, 17, -3.4), st(0), (0, 0, 14), (4.5, 17, -3.5)); C('body', 'robe_in', (-3.5, 9, -2), (3.5, 14, 2), lambda q: ramp(NV, .1 + .7 * rnd(q.i // 2, 1)))
# ---- 裾の下の霧
for k, (y, r, n, w) in enumerate([(7.5, 3, 6, 3.25), (4.75, 4, 7, 2.75), (2.5, 4.6, 7, 2)]):
    b = f'mist_{k + 1}'; bone(b, 'body', (0, y, 0)); C(b, f'{b}_core', (-2.75 + .5 * k, y - 1.5, -2.75 + .5 * k), (2.75 - .5 * k, y + 1.5, 2.75 - .5 * k), puff(warm=.2))
    for j in range(n): a = 6.283 * j / n + k; c = np.array([math.sin(a) * r, y + (rnd(j, k) - .5) * 1.5, math.cos(a) * r]); cloud(M, b, f'{b}_{j + 1}', c, w, w * .7, (0, 57.3 * a, 0))
# ---- 腕と広い袖
S('right_arm', 'arm', (4.75, 19.5, -2), (8.25, 27.5, 2), dark(.2)); slv = framey(brown(.1), gold, 0)
def cuff(q):
    if q.face not in ('up', 'down') and q.y < 17.25: return gold(q) if q.y < 15.5 or q.y >= 16.75 else glowc(4) if rnd(q.i, q.j, q.n, 5) > .5 else brown(.2)(q)
    return VOID if q.face == 'down' else dark(.15)(q)
S('right_sleeve', 'sleeve', (4.25, 15, -2.75), (8.75, 21.5, 2.75), cuff); S('right_sleeve', 'sleeve_drop', (4.75, 14.75, 2.75), (8.25, 20.5, 6.25), cuff); S('right_sleeve', 'sleeve_tail', (5.25, 10.75, 3.25), (7.75, 14.75, 5.75), rag(NV, 10.75, 2, 7, 1, .1)); S('right_forearm', 'hand', (5.4, 12.75, -1.25), (7.6, 15.5, 1.25), st(.2, crack=0))
for k in range(4): C('right_forearm', f'finger_r{k + 1}', (5, 12.5, -1.5 + .75 * k), (6.25, 14.25, -.9 + .75 * k), st(.5 - .15 * (k % 2), crack=0))
bone('left_hand', 'left_forearm', (-6.5, 14, 0)); R, _ = world(M, 'left_hand'); M.bones['left_hand']['rot'] = euler(R.T @ basis((-.55, .25, -.8), (0, 1, .3)))
sk = tone([(120, 100, 84), (160, 138, 118), (196, 172, 148)], base=1.6); C('left_hand', 'palm', (-7.75, 13.5, -.5), (-5.25, 16.25, .5), sk)
for k in range(4): C('left_hand', f'finger_l{k + 1}', (-7.85 + .7 * k, 16, -.3), (-7.35 + .7 * k, 18 + .5 * (k in (1, 2)), .3), sk, (18 - 6 * k, 0, 6 - 4 * k), (-7.6 + .7 * k, 16, 0))
C('left_hand', 'thumb', (-5.25, 14, 0), (-4.5, 16, .6), sk, (20, 0, -25), (-5, 14, 0))
# ---- 杖: ローカル +Y が上、-Z が正面
H = at_world(M, 'right_forearm', RT); H = np.array([round(float(v) * 4) / 4 for v in H]); R, _ = world(M, 'right_forearm'); bone('staff', 'right_forearm', H, euler(R.T @ basis((.07, 1, -.04), (-.12, 0, 1)))); A = lambda n, a, z, p, b='staff', **k: C(b, n, H + a, H + z, p, **k)
A('haft', (-.75, -17, -.75), (.75, 10, .75), grain()); A('wrap', (-1, -5.5, -1), (1, 7.5, 1), lambda q: ramp(BC, 1.5 + 1.2 * (q.j % 3 > 0) + (rnd(q.i, q.j) - .5) * .5)); A('foot', (-1.5, -18, -1.5), (1.5, -16, 1.5), st(.2)); A('foot_gem', (-1.25, -19, -1.25), (1.25, -18, 1.25), amber(4.3, 3)); A('foot_tip', (-1, -20.25, -1), (1, -19, 1), st(0))
A('collar', (-1.5, 8, -1.5), (1.5, 9.25, 1.5), st(.2)); A('block', (-1.75, 10, -1.75), (1.75, 13.5, 1.75), st(.15)); A('block_gem', (-.5, 11, -2), (.5, 12.75, -1), amber(4.6, 3.5)); A('wing_a', (1.75, 9, -.75), (3, 13, .75), st(0)); A('wing_b', (-3, 9, -.75), (-1.75, 13, .75), st(0)); A('block_top', (-2.25, 13.25, -1.5), (2.25, 14.5, 1.5), st(.3))
RC_ = H + [0, 20, 0]; rf = lambda q: glowc(3.6 + rnd(q.i, q.j)) if q.face == 'down' else st(.15)(q); ringz(M, 'staff', 'sr', RC_, 5, 1.5, 2, 12, rf); teeth(M, 'staff', 'sr_t', RC_, 5.25, [(0, 2, 5.5)] + [(a, 1.75, 3.75) for a in (45, -45, 90, -90)] + [(a, 1.75, 3) for a in (135, -135)], 1.5, st(.3))
bone('orb', 'staff', RC_); C('orb', 'orb_a', RC_ - 1.75, RC_ + 1.75, lambda q: glowc(5 - .35 * rnd(q.i, q.j, q.n))); C('orb', 'orb_b', RC_ - 1.75, RC_ + 1.75, lambda q: glowc(4.3 - rnd(q.i, q.j, q.n)), (0, 0, 45), [float(v) for v in RC_], inflate=.2)
for k in range(8): a = .785 * k + .3; r = 3.1; p = RC_ + [math.cos(a) * r, math.sin(a) * r, (rnd(k, 3) - .5) * 1.5]; w = .5 + .5 * (k % 2); C('orb', f'orb_s{k + 1}', p - w / 2, p + w / 2, lambda q: glowc(3.4))
# ---- 巡る石
gly = [['#.#', '##.', '#.#', '##.'], ['##.', '#.#', '##.', '#.#'], ['.##', '#..', '.#.', '##.']]
def runecube(b, p, w, r, smoke=0, k0=0):
    bone(b, 'root', p, r); p = np.array(p, float); g = gly[k0 % 3]
    def f(q):
        i, j = q.i - (q.w - 3) // 2, q.j - (q.h - 4) // 2
        if q.face not in ('up', 'down') and 0 <= i < 3 and 0 <= j < 4: return glowc(4.2) if gly[(k0 + F(q)) % 3][j][i] == '#' else ramp(GR, .3)
        return st(.1)(q)
    C(b, b + '_cube', p - w / 2, p + w / 2, f)
    if smoke:
        C(b, b + '_ember', p + [-1.25, w / 2, -1.25], p + [1.25, w / 2 + .75, 1.25], lambda q: glowc(3 + 2 * rnd(q.i, q.j)))
        for j, (x, z, s) in enumerate([(0, 0, 1.5), (.75, .25, 1.25), (-.25, .5, 1), (.5, .25, .75)]): c = p + [x, w / 2 + 1.5 + 1.4 * j, z]; cloud(M, b, f'{b}_smoke{j + 1}', c, s, s, warm=.1)
runecube('stone_1', (17, 11, -3), 4.5, (0, 25, 0), 1, 0); runecube('stone_2', (-16, 9.5, -5), 4.5, (0, -20, 0), 1, 1); runecube('stone_3', (-13, 35, 1), 4, (12, -25, 10), 0, 2)
for k, (p, w) in enumerate([((18, 24, 2), 1.25), ((-17, 30.5, 0), 2), ((8.5, 6, -8), 1.5), ((-12, 6, 2), 2.25), ((-9.5, 3.5, -3), 1.5)]): bone(f'pebble_{k + 1}', 'root', p, (20 * k, 30 * k, 10)); C(f'pebble_{k + 1}', f'pebble_{k + 1}_c', np.array(p) - w / 2, np.array(p) + w / 2, st(.1, crack=0))
bone('fx_circle', 'root', (0, 23.25, 0)); CF = np.array([0, 23.25, 0.]); CART = ['.......#.......', '.....#####.....', '...##.....##...', '..#..#...#..#..', '..#...###...#..', '.#.#.#...#.#.#.', '.#..#..#..#..#.', '##..#.###.#..##', '.#..#..#..#..#.', '.#.#.#...#.#.#.', '..#...###...#..', '..#..#...#..#..', '...##.....##...', '.....#####.....', '.......#.......']
flat(M, 'fx_circle', 'circle', CF - [3.75, 3.75, .25], CF + [3.75, 3.75, .25], lambda q: glowc(4.3) if CART[min(14, q.j)][min(14, q.i)] == '#' else None)
burst_(M, 'fx_flash', (0, 24.5, 0), 3, [(math.sin(a) * r, y, math.cos(a) * r, w, w, 1) for a, r, y, w in ((0, 0, 0, 3), (1, 3, 2, 1.5), (2.1, 4, -2, 1.5), (3.3, 3, 3, 2), (4.4, 5, 1, 1.5), (5.4, 4, -3, 1.5), (.5, 6, 0, 1.5), (3.8, 6, -1, 1.5))])
if __name__ == '__main__':
    import forgotten_small; finish(M, getattr(forgotten_small, 'caller', None))
