#!/usr/bin/env python3
"""重装 ocean_golem: 渦の水玉を抱えた巻き貝を背負う海の石の巨体。右手は桃色のはさみ。"""
from ocean import *
M = Model('ocean_golem', 128, 2, OCEAN_SHADE, uvh=256); C, S, bone = M.C, M.S, M.bone; M.pad = 1
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 11, 0)); bone('head', 'body', (0, 17, -4)); bone('shell', 'body', (0, 21, 3)); bone('heart', 'shell', (0, 26, 1))
UP, FR, FL = (.42, -.88, -.12), (.42, -.72, -.56), (-.1, -.97, -.18); EL = (10.75, 12.75, 0)
for s, n, f in ((1, 'right', FR), (-1, 'left', FL)):
    bone(f'{n}_leg', 'root', (3.75 * s, 10.5, .5)); bone(f'{n}_arm', 'body', (9 * s, 19.5, .5), euler(basis((-UP[0] * s, -UP[1], -UP[2]), (0, 0, 1)))); child(M, f'{n}_forearm', f'{n}_arm', (EL[0] * s, *EL[1:]), basis([-v for v in f], (0, 0, 1)))
mossy, plain, low = rock(.22, .03, lift=.1), rock(.1, .03), rock(.05, lift=-.6)
def crack(paint, lines, w=.3):
    """折れ線 (面の中のドット座標) の割れ目"""
    def f(q):
        if q.face in ('up', 'down'): return paint(q)
        for L in lines:
            for (x0, y0), (x1, y1) in zip(L, L[1:]):
                u = max(0, min(1, ((q.i - x0) * (x1 - x0) + (q.j - y0) * (y1 - y0)) / max(1e-6, (x1 - x0) ** 2 + (y1 - y0) ** 2)))
                if max(abs(q.i - x0 - u * (x1 - x0)), abs(q.j - y0 - u * (y1 - y0))) < w + .3: return ramp(OS, .1)
        return paint(q)
    return f
# ---- 脚
S('right_leg', 'thigh', (1.25, 6, -2.25), (5.75, 11.25, 2.75), rock(.25, 0, lift=0), (0, 0, 6), (3.5, 10.5, .5)); S('right_leg', 'shin', (1.25, .75, -2.5), (6.25, 6.75, 3), rock(.1, 0, .16, .05, py=(1, 7))); S('right_leg', 'knee', (1.75, 4.75, -3.75), (5.25, 8, -2), rock(.12, lift=.35)); S('right_leg', 'foot', (1, 0, -3), (6.5, 1.5, 3.25), rock(0, lift=-.1))
for k in range(3): S('right_leg', f'toe_{k + 1}', (1.15 + 1.75 * k, 0, -3.75), (2.75 + 1.75 * k, 1.75, -2.25), lambda q: ramp(BT, 1.0 + .5 * rnd(q.i, q.j, q.n) + (.5 if q.j == 0 else 0)))
# ---- 胴
C('body', 'pelvis', (-4.75, 9, -3), (4.75, 11.5, 3.5), rock(.05, lift=0)); C('body', 'waist', (-3.75, 11, -2.5), (3.75, 13, 3), dark); C('body', 'belly', (-6, 12, -3.5), (6, 14.5, 5), rock(.05, .08, lift=-.45)); C('body', 'torso', (-7.5, 14, -4), (7.5, 21, 6.5), plain)
S('body', 'breast', (3.75, 14.25, -5.25), (8, 21.5, -3), crack(mossy, [[(0, 9), (3, 9), (4, 6), (8, 6)]])); C('body', 'yoke', (-4, 19.5, -5), (4, 21.75, -1.5), rock(.15, lift=.45))
barn(M, 'body', 'barn_a', (-5.25, 19.25, -5.25), 1.75); barn(M, 'body', 'barn_b', (-4.6, 16.75, -5.25), 1.5); barn(M, 'body', 'barn_c', (6.5, 17.5, -5.25), 1.5)
# ---- 頭: 低く前へ突き出す。食いしばった石の歯
def face(q):
    if q.face == 'north':
        ax, y = abs(q.x), q.y
        if 16 <= y < 18.5 and .5 <= ax < 3.9: return glo(4 if ax < 2.5 and y < 17.25 else 2.8) if y < 16.6 + ax * .42 and ax >= 1 and ax < 3.5 else VOID
        if 14 < y < 16.5: return VOID
    return plain(q)
C('head', 'skull', (-4, 12.75, -9), (4, 19, -3.5), face)
C('head', 'brow', (-4.25, 18.25, -10), (4.25, 20.5, -4), crack(rock(.14, lift=.4), [[(9, 0), (9, 1), (11, 3), (11, 5)]])); S('head', 'brow_side', (2.75, 17.9, -9.9), (4.4, 18.6, -8.5), rock(0, lift=.35), (0, 0, 8), (3, 18, -9)); C('head', 'bump', (1, 20.25, -9.5), (3.25, 21.5, -7), mossy); C('head', 'nose', (-.5, 16.5, -9.5), (.5, 18.5, -8.5), rock(0, lift=.3)); S('head', 'cheek', (3.75, 13.5, -8.5), (4.75, 18, -5), rock(.1, lift=.2))
C('head', 'jaw', (-4.5, 11.75, -10.25), (4.5, 14.5, -4.25), crack(rock(.2, lift=.2), [[(4, 5), (4, 3), (6, 1)], [(13, 5), (12, 2)]]))
for k, x in enumerate((-4, -2, .5, 2.5)): C('head', f'tooth_{k + 1}', (x, 14, -10.4), (x + 1.4, 15.25 + .4 * (k % 2), -9.25), rock(0, lift=.6))
S('head', 'fang', (2, 10.75, -10.5), (3.5, 13.25, -9.5), rock(.1, lift=.4))
# ---- 腕
S('right_arm', 'shoulder', (7, 16, -3.75), (13, 21.75, 4.25), crack(mossy, [[(0, 6), (3, 7), (5, 5), (8, 5)], [(9, 11), (9, 8), (12, 8)]])); S('right_arm', 'upper', (8.5, 11.75, -2.25), (12.75, 16.5, 2.75), rock(.25, lift=-.35)); S('right_arm', 'elbow', (9.25, 10.5, -1.75), (12.25, 13.5, 2), dark)
barn(M, 'right_arm', 'barn_sr', (10.75, 18.5, -3.75), 1.75); barn(M, 'right_arm', 'barn_sr2', (8.4, 20.25, -3.75), 1.25); barn(M, 'left_arm', 'barn_sl', (-9.25, 19, -3.75), 2); barn(M, 'left_arm', 'barn_sl2', (-13, 18, .5), 1.5, 'w')
# 右の前腕: 角ばった石の塊と、桃色の太いはさみ
R_ = 'right_forearm'; C(R_, 'fore_r', (7.25, 4, -3.5), (14.25, 12.25, 4), crack(mossy, [[(0, 8), (4, 8), (5, 11), (9, 11)]])); C(R_, 'fore_r_top', (7.75, 11.5, -2.75), (13.75, 13, 3.25), rock(.12, lift=.35)); C(R_, 'fore_r_plate', (6.75, 4.5, -4.75), (14.75, 8, -1.5), rock(.12, lift=.45)); C(R_, 'fore_r_wrist', (8, 2.75, -2.5), (13.5, 4.5, 3), dark)
pinkc = lambda y0, y1: rock(0, 0, .55, .3, py=(y0, y1)); C(R_, 'pincer', (6.75, -.5, -3.5), (10.25, 4, 1), pinkc(-.5, 6)); C(R_, 'pincer_tip', (7.5, -3, -3.25), (11, 0, .75), rock(0, 0, 1.4, .3)); C(R_, 'pincer_edge', (9.75, .5, -2.75), (10.75, 1.75, .25), rock(0, 0, 1.4))
bone('claw', R_, (13, 3.5, 0)); C('claw', 'thumb', (11.75, .75, -2.75), (14.5, 4.25, 1), pinkc(0, 5)); C('claw', 'thumb_tip', (11.25, -1.5, -2.5), (13.75, 1, .75), rock(0, 0, 1.4, .3))
barn(M, R_, 'barn_fr', (11.75, 10.25, -3.5), 1.75); coral(M, R_, 'coral_fr', (13.75, 11, .5), (.75, .65, -.1), 1, 'Y', PK, 90)
# 左の前腕: 筒のような石に桃色のサンゴ、こぶしは石
L_ = 'left_forearm'; C(L_, 'fore_l', (-14, 4.75, -3.5), (-7.75, 13, 3.75), crack(rock(.14, .03, .5, .05, py=(4, 8.5)), [[(12, 7), (10, 9), (10, 12)]])); C(L_, 'fore_l_rim', (-14.5, 3.75, -4), (-7.25, 6.5, 4.25), rock(.03, 0, .75, .2, py=(3, 8.5))); C(L_, 'hand', (-13.25, .5, -2.5), (-8.5, 4, 3), rock(.05, lift=-.3))
for k, x in enumerate((-13.5, -11.75)): C(L_, f'finger_{k + 1}', (x, -1.5, -3), (x + 1.6, 1.25, 1.5), rock(0, lift=-.1))
C(L_, 'finger_up', (-13.5, 0, -3.75), (-10.25, 2.5, -2), rock(0, lift=.1)); C(L_, 'thumb_l', (-9.25, -.5, -3.5), (-7.5, 3, -.75), rock(0, lift=0)); C(L_, 'thumb_l_tip', (-9.75, -1.5, -3.25), (-8, 0, -1), rock(0, lift=.1))
barn(M, L_, 'barn_fl', (-10, 10.5, -3.5), 1.75); barn(M, L_, 'barn_fl2', (-12.25, 8.75, -3.5), 1.5); coral(M, L_, 'coral_fl', (-13.75, 9.75, 0), (-.35, 1, 0), 1.25, 'Y', PK, 80)
# ---- 肩のサンゴと錨
bush(M, 'body', 'reef_or', (4.75, 21.5, -3.75), 1, OR, 5, 1, 2.5); bush(M, 'body', 'reef_gr', (-4.75, 21.5, -4), 1, GR, 5, 2, 3, 24); bush(M, 'left_arm', 'reef_pk', (-8.75, 21.5, -1.75), 1.25, PK, 7, 3, 3, 42)
def anchor(b, name, p, d, u, tw=0, cs=((40, 42, 50), (66, 68, 78), (94, 96, 106), (128, 130, 138))):
    x, y, z = [float(v) for v in p]; R = aim(d, tw); pt = tone(list(cs), base=1.7)
    ring = lambda q: None if q.face in ('north', 'south') and min(edge(q)) >= max(1, q.w // 3) else pt(q)
    for k, (x0, y0, x1, y1, t) in enumerate([(-.5, .5, .5, 7, .5), (-2.5, 5, 2.5, 6, .55), (-1, 6.75, 1, 8.75, .4), (-3, -.25, 3, 1, .6), (-4, .75, -2.75, 2.25, .55), (2.75, .75, 4, 2.25, .55), (-4.5, 2, -2.25, 3, .45), (2.25, 2, 4.5, 3, .45), (-4, 2.75, -3, 4, .4), (3, 2.75, 4, 4, .4)]): C(b, f'{name}_{k + 1}', (x + x0 * u, y + y0 * u, z - t * u), (x + x1 * u, y + y1 * u, z + t * u), ring if k == 2 else pt, R, (x, y, z))
anchor('body', 'anchor_r', (11, 21.5, .5), (.24, 1, .02), 1.1, -10); anchor('body', 'anchor_l', (-11.5, 21.5, 1.5), (-.26, 1, .02), 1.1, 10)
# ---- 巻き貝: 前へ開いた段々のアーチ。奥は暗い海
sh = lambda *l: crack(rock(.2, .03, lift=.15), list(l)); cav = lambda q: glo(3.4) if rnd(q.i, q.j, q.n, 9) > .975 else ramp([(8, 22, 38), (16, 44, 64), (26, 68, 90)], 1.1 + (noise(q, 4) - .5) * 1.6)
def inner(p, side): return lambda q: cav(q) if q.face == side else p(q)
for s, n in ((1, 'r'), (-1, 'l')):
    X = lambda a, b: tuple(sorted((s * a, s * b)))
    for k, (x0, x1, y0, y1, z0, z1) in enumerate([(5.9, 9, 20.75, 29, -2.75, 9), (4.6, 7.9, 28.75, 31, -2.25, 9.75), (3.2, 6.4, 30.75, 32.75, -1.9, 9.25), (8.75, 10, 20.75, 26, 1, 8)]): x = X(x0, x1); C('shell', f'shell_{n}{k + 1}', (x[0], y0, z0), (x[1], y1, z1), inner(sh([(0, 5), (4, 5), (5, 8), (9, 8), (9, 12)] if k == 0 else [(6, 0), (6, 3)]), 'west' if s > 0 else 'east'))
C('shell', 'shell_top', (-3.75, 32.25, -2.75), (3.75, 34.5, 9), inner(sh([(7, 0), (7, 2), (9, 4)]), 'down')); C('shell', 'shell_hole', (-6, 21, 5.5), (6, 32.3, 9), cav); C('shell', 'shell_back', (-7.5, 20.75, 8.75), (7.5, 32.5, 11.75), sh([(3, 9), (9, 9), (10, 14), (20, 14)])); C('shell', 'shell_back_b', (-5, 23, 11.5), (5, 30, 13.25), sh([(8, 0), (8, 6)]))
for k, (w, y0, y1, z0, z1) in enumerate([(3.6, 31, 35.75, 6, 12), (2.4, 33.5, 37, 8.5, 13), (1.4, 35.5, 38.25, 10.75, 14)]): C('shell', f'spire_{k + 1}', (-w, y0, z0), (w, y1, z1), sh([(3, 0), (3, 4)]))
C('shell', 'shell_floor', (-6, 20.5, -3), (6, 21.5, 7), rock(.1, lift=-.3)); coral(M, 'shell', 'coral_shell', (8.75, 26.5, -1), (.55, 1, -.1), 1, 'Y', PK, 10)
# ---- 水玉: 角ばった球に、渦の白いすじ
OC = np.array([0, 26, .75])
def orb(q):
    d = np.array([q.x, q.y, q.z]) - OC; r = np.linalg.norm(d) + 1e-6; a = math.atan2(d[2], d[0]); h = d[1] / r
    v = 1.5 + 1.0 * h + (noise(q, 4, 3) - .5) * 1.5; w = math.sin(1.6 * a + 5.5 * h + (noise(q, 5, 5) - .5) * 1.2); v += 1.7 if w > .8 else .7 if w > .5 else -.3
    if min(edge(q)) == 0: v += .75
    if q.face == 'north' and -3 < d[0] - .5 < 3 and rnd(q.i // 2, q.j // 2, q.n, 4) > .93: v = 4
    return glo(v)
for k, (x, y, z) in enumerate([(5.5, 2.5, 3), (4.75, 3.25, 4), (3.5, 5, 3), (4, 4.25, 4), (3, 2.5, 5.5), (3.5, 3.5, 5), (4.75, 3.75, 3)]): C('heart', f'orb_{k + 1}', OC - (x, y, z), OC + (x, y, z), orb)
C('heart', 'orb_ring', OC - (5.75, .5, 4.2), OC + (5.75, .25, 4.2), lambda q: None if q.face in ('up', 'down') and min(edge(q)) > 1 or rnd(q.i // 3, q.face == 'north', 3) > .7 else glo(3.8), (0, 0, 14), OC)
if __name__ == '__main__':
    AN = []
    try: import ocean_small; AN = ocean_small.golem(M)
    except ImportError: pass
    settle(M).save(HERE + '/ocean_golem', AN)
