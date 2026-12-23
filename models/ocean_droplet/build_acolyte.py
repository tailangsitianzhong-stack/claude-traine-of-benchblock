#!/usr/bin/env python3
"""支援 ocean_acolyte: サンゴの冠の祭司。下半身は渦を巻く水。左手に水の灯の杖、右手に泡。"""
from ocean import *
M = Model('ocean_acolyte', 128, 2, OCEAN_SHADE, uvh=128); C, S, bone = M.C, M.S, M.bone; M.pad = 1
SHR, SHL = (4.5, 18.75, 0), (-4.5, 18.75, 0); DR, DL = (.7, -.58, -.42), (-.62, -.68, -.38)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 13.5, 0)); bone('head', 'body', (0, 20.25, 0)); bone('right_arm', 'body', SHR, euler(basis([-v for v in DR], (0, -.2, 1)))); bone('left_arm', 'body', SHL, euler(basis([-v for v in DL], (0, -.2, 1))))
for s, n in ((1, 'right'), (-1, 'left')): bone(f'robe_{n}', 'body', (3 * s, 13.75, 0), (0, 0, 15 * s))
bone('robe_front', 'body', (0, 13.5, -2.4), (3, 0, 0)); bone('robe_back', 'body', (0, 13.75, 2), (-12, 0, 0)); bone('drop', 'root', (0, 32, 0)); bone('bubbles', 'root', (0, 21, 0))
gray = rock(0, 0, lift=.35)
GRAD = [(40, 36, 84), (58, 54, 116), (52, 84, 140), (40, 118, 142), (62, 158, 152)]
def robe(y0, y1, lift=0.0, stripe=3):
    """紫から青緑へ変わる布。縦のすじで色がずれる"""
    def f(q):
        if q.face in ('up', 'down'): return ramp(CLP, .6 if q.face == 'down' else 1.8)
        a = q.i // 1; u = 1 - (q.y - y0) / (y1 - y0); k = rnd(a // stripe, q.n, F(q)); v = 3.4 * (u * .9 + (k - .5) * .55) + lift + (rnd(q.i, q.j // 3, q.n, F(q)) - .5) * .7
        c = ramp(GRAD, max(0, v)); return mul(c, 1.14 if q.i % 4 == 0 else .88 if q.i % 4 == 2 else 1)
    return f
edgeg = lambda q: ramp(CU, 2 + (rnd(q.i, q.j, q.n) - .5) * .8)
# ---- 頭: 石の兜。目と口の切れ込みの奥が暗い
def face(q):
    if q.face == 'north':
        if 23 <= q.y < 24.25 and 1 <= abs(q.x) < 2.5: return glo(4 if q.y > 23.5 else 3)
        return VOID
    return gray(q)
C('head', 'core', (-2.75, 20.25, -2.5), (2.75, 25, 2.75), face); S('head', 'helm_side', (2.5, 20.25, -3.25), (3.25, 25, 2.75), gray); S('head', 'cheek', (1.25, 20, -3.4), (3, 22.75, -2.5), rock(0, lift=.6)); C('head', 'helm_back', (-3, 20.75, 2.5), (3, 25, 3.25), gray)
C('head', 'band', (-3.5, 24.5, -3.75), (3.5, 26, 3.5), rock(0, lift=.55)); C('head', 'helm_top', (-2.75, 26, -2.75), (2.75, 27, 2.75), gray); C('head', 'crest', (-.9, 24, -4.35), (.9, 28.5, -3.4), lambda q: edgeg(q) if q.face != 'north' or min(edge(q)) == 0 or q.y > 26.75 else glo(3.7 - (26.75 - q.y) * .9))
coral(M, 'head', 'crown_r', (2, 25.9, -.5), (.12, 1, 0), .8, 'A', CO, 0, True); coral(M, 'head', 'crown_l', (-2, 25.9, -.5), (-.12, 1, 0), .8, 'A', CO, 0, False); S('head', 'crown_side', (3.2, 24.75, 0), (4.75, 25.75, 1), coralp(CO, 24, 28)); S('head', 'crown_side_up', (4, 25.5, 0), (5, 27.5, 1), coralp(CO, 24, 28))
# ---- 胸と肩
C('body', 'torso', (-3.25, 14, -2), (3.25, 20, 2), robe(4, 21, -.3)); C('body', 'waterchest', (-2, 14.25, -2.3), (2, 16.75, -1.75), water(1.4, 3.6, 'y', 14, 17, k=2.2))
C('body', 'plate', (-2.5, 15.75, -2.75), (2.5, 19, -1.75), lambda q: None if q.face in ('north', 'south') and q.y < 16.5 and (q.i // 2) % 2 or q.face == 'down' or q.face in ('east', 'west') and q.y < 16.5 else gray(q)); C('body', 'scarf', (-3, 19, -2.75), (3, 20.75, 3), lambda q: ramp(CLT, 1.6 + (rnd(q.i // 2, q.j, q.n, F(q)) - .5) * 1.2 + (.6 if q.j == 0 else 0))); C('body', 'scarf_l', (-4, 19.5, -2.25), (-2.5, 21.25, 1.5), lambda q: ramp([(46, 82, 124), (72, 116, 158), (108, 154, 184)], 1 + (rnd(q.i, q.j // 2, q.n) - .5)))
def pad(q):
    if q.face == 'north' and spiral(q, max(0, (q.w - 5) // 2), max(0, (q.h - 5) // 2)): return ramp(OS, .1)
    return rock(0, lift=.3)(q)
S('body', 'pad', (3, 18.25, -2.75), (6.5, 20.75, 2.75), pad); S('body', 'pad_out', (6.25, 18.75, -2), (7.75, 20, 2), gray); S('body', 'pad_tip', (7.5, 19.75, -1.5), (8.5, 21, 1.5), rock(0, lift=.6)); S('body', 'pad_under', (3.5, 17.5, -2.25), (5.75, 18.5, 2.25), rock(0, lift=-.4))
coral(M, 'body', 'reef_r', (5, 20.6, .3), (.1, 1, 0), .85, 'Y', CO, 0, True); coral(M, 'body', 'reef_l', (-5, 20.6, .3), (-.1, 1, 0), .85, 'Y', CO, 0); S('body', 'reef_low', (6.6, 19.9, .2), (7.4, 21.75, 1), coralp(CO, 19, 23))
S('body', 'brooch', (2, 18, -3.5), (3.75, 19.75, -2.6), lambda q: ramp(CU, .3) if q.face == 'north' and min(edge(q)) == 1 else edgeg(q)); C('body', 'chain', (-2.25, 18.25, -3.1), (2.25, 19, -2.6), lambda q: ramp(CU, 1 + q.i % 2)); C('body', 'amulet', (-1.25, 17, -3.65), (1.25, 19.5, -2.7), setting())
def stole(q):
    if q.face in ('north', 'south'):
        if q.y < 10.25 + 1.25 * rnd(q.i, 7): return None
        if q.y < 11.75 and rnd(q.i, q.j, 5) > .45: return edgeg(q)
        return ramp(CLP, 2.1 + .6 * (rnd(q.j // 2, 3) - .5)) if 0 < q.i < q.w - 1 else ramp(CLT, 2.3 + (rnd(q.i, q.j // 2, 3) - .5))
    return None if q.y < 10.75 or q.face == 'down' else ramp(CLT, 1)
S('body', 'stole', (2, 10, -3.05), (3.5, 18.25, -2.55), stole)
C('body', 'belt', (-3.6, 12.75, -2.4), (3.6, 14.25, 2.4), studs(tone(LE, (3, 1), 1.7), CU, 5)); C('body', 'buckle', (-1.4, 12.25, -3.4), (1.4, 15, -2.4), setting()); C('body', 'pouch', (-5, 10.25, -2), (-3.25, 14, 1.25), lambda q: edgeg(q) if q.face not in ('up', 'down') and (q.h - 1 - q.j < 2 or q.j == 0) else ramp([(40, 24, 44), (62, 38, 64), (88, 56, 84)], 1 + (rnd(q.i // 2, q.j // 2, q.n) - .5)))
# ---- 裾
def tab(q):
    if q.face in ('up', 'down'): return None
    ax = abs(q.x); w = 1.75 if q.y > 9 else 1.25 if q.y > 8.25 else .75
    if ax > w or q.face in ('east', 'west') and q.y < 9: return None
    return edgeg(q) if ax > w - .5 or q.y < 7.75 else ramp(CLT, 2.1 + (rnd(q.i // 2, q.j // 2, 4) - .5) * 1.4)
C('robe_front', 'tabard', (-1.75, 7.25, -3), (1.75, 13, -2.5), tab)
tt = lambda y0, a, seed: (lambda f: lambda q: None if q.w <= 1 and q.face != 'up' else f(q))(tatter(robe(y0, 14, .1), y0, a, 1, seed))
S('robe_front', 'coat_front', (1.4, 6.25, -2.6), (4, 13.5, -2.1), tt(6.25, 3, 1), (0, 0, 13), (2.5, 13.5, -2.4)); S('robe_right', 'coat_side', (3, 5.75, -2.4), (3.5, 13.75, 2.6), tt(5.75, 3.5, 2)); C('robe_back', 'coat_back', (-4, 5.75, 1.9), (4, 13.75, 2.4), tt(5.75, 3.5, 3)); S('robe_back', 'coat_back_s', (3.25, 6.25, 1.6), (5, 13.5, 2.1), tt(6.25, 3, 4), (0, 0, 9), (4, 13.5, 2)); C('body', 'lining', (-2.75, 9.5, -1.8), (2.75, 13, 1.8), tatter(lambda q: ramp(CLP, .5 + rnd(q.i, q.j // 3)), 9.5, 1.5, 1, 6))
# ---- 水の下半身: らせんを描いて細くなる
par = 'body'; PT = [((0, 11.25, 0), 5), ((.4, 9.75, -.2), 5), ((.3, 8.4, -.3), 4.75), ((-.4, 7.1, -.2), 4.5), ((-1.1, 5.8, 0), 4), ((-1.2, 4.6, .2), 3.5), ((-.3, 3.5, .2), 3.25), ((.9, 2.6, 0), 2.75), ((1.1, 1.8, -.1), 2), ((.3, 1.1, 0), 1.75), ((-.6, .6, 0), 1)]
def swirl(q):
    v = 1.7 + (noise(q, 2.6, 2) - .5) * 1.8; k = math.sin(q.i * .55 + q.j * .8 + q.n * 1.1); return glo(v + (1.7 if k > .6 else 0) + (.4 if min(edge(q)) == 0 else 0))
for k, (p, w) in enumerate(PT):
    if k in (0, 4, 7): b = 'tail_' + 'abc'[(0, 4, 7).index(k)]; bone(b, par, p); par = b
    h = .9 if k < 7 else .6; C(b, f'swirl_{k + 1}', (p[0] - w / 2, p[1] - h, p[2] - w / 2), (p[0] + w / 2, p[1] + h - .1 * (k == 0), p[2] + w / 2), swirl, (0, 11 * k, 9 * math.sin(k * .9 + .5)), p)
bone('wisps', 'root', (0, 4, 0))
for k, (a, y, r, L) in enumerate([(-60, 5.25, 4, 2), (-35, 4.5, 4.1, 1.5), (-15, 4, 4.2, 1), (130, 2.25, 3.6, 1.5), (105, 3, 3.9, 2), (80, 3.75, 4, 1.25)]): t = math.radians(a); p = (math.sin(t) * r, y, -math.cos(t) * r); C('wisps', f'wisp_{k + 1}', (p[0] - L / 2, y - .3 - .2 * (k % 2), p[2] - .25), (p[0] + L / 2, y + .45, p[2] + .25), lambda q: glo(3.2 + rnd(q.i, q.j, q.n)), (0, -a, 12), p)
# ---- 腕: 広い袖
def sleeve(q):
    if q.face == 'down': return None
    k = q.y - 9.5
    if q.face != 'up' and k < 1.6 * rnd(q.i, q.n, F(q), 3): return None
    e = q.i if q.face in ('east', 'west') else 9
    return ramp([(120, 150, 92), (164, 184, 116)], rnd(q.j, 2)) if q.face in ('north', 'south') and 2.75 <= k < 3.4 else ramp(CLT, 1.6 + 1.2 * (rnd(q.i, q.n) - .5) + (rnd(q.i, q.j) - .5) * .6) if k < 2.75 and q.face != 'up' else robe(6, 21, 0)(q)
S('right_arm', 'arm', (3.1, 13, -1.75), (6.1, 19, 1.75), robe(6, 21)); S('right_arm', 'sleeve', (2.6, 9.5, -2.25), (6.6, 14.5, 2.75), sleeve); S('right_arm', 'sleeve_tail', (3, 7.5, 1.5), (6.2, 13, 3.25), tatter(robe(6, 21, .6), 7.5, 2, 1, 9))
hw = lambda q: ramp([(58, 122, 160), (92, 164, 190), (136, 204, 216), (180, 228, 232)], 1.6 + (rnd(q.i, q.j, q.n, F(q)) - .5) * 1.1 + (.7 if q.face == 'up' or q.j == 0 else 0))
# 右手: 手のひらを上に開く / 左手: 杖を握る
C('right_arm', 'palm', (3.4, 7, -1.25), (5.9, 10, 1.25), hw)
for k in range(3): C('right_arm', f'finger_{k + 1}', (3.4 + .9 * k, 5.25, -1.1 - .3 * (k == 1)), (4.1 + .9 * k, 7.25, -.2), hw); C('right_arm', f'fingertip_{k + 1}', (3.4 + .9 * k, 4.75, -2 - .3 * (k == 1)), (4.1 + .9 * k, 5.6, -.5), hw)
C('right_arm', 'thumb_r', (5.7, 7.5, -1.75), (6.5, 8.5, .5), hw)
C('left_arm', 'fist', (-6.1, 7, -1.75), (-3, 10, 1.5), hw)
G = np.array([-4.55, 8.25, -.4]); child(M, 'staff', 'left_arm', G, rot((3, 0, -3))); hp = at(M, 'left_arm', G); print('杖を持つ手', hp.round(1)); bone('lamp', 'staff', G + (0, 14.6, 0))
def T(n, w, y0, y1, p, b='staff', dx=0, dz=0, wz=None, **k): wz = wz or w; C(b, n, G + (dx - w, y0, dz - wz), G + (dx + w, y1, dz + wz), p, **k)
yb = -math.floor((hp[1] - 1.2) * 2) / 2
shaft = lambda q: ramp(WO, (.7 if int(q.j) % 6 == 0 and q.y > G[1] - 1 else 2) + (.5 if q.i == 0 else 0) + (rnd(q.i, q.j, q.n) - .5) * .7)
T('shaft', .7, yb + 2, 7, shaft); T('foot_a', 1.1, yb + 2.5, yb + 4.5, patina); T('foot_b', 1.5, yb + 1, yb + 2.75, patina); T('foot_c', .8, yb, yb + 1.25, coralp(CO, G[1] + yb, G[1] + yb + 2))
T('neck_a', 1.1, 6.5, 8.5, patina); T('neck_b', 1.4, 8.25, 9.25, patina); T('neck_c', 1, 9, 10.75, patina); T('cup', 1.75, 10.5, 11.5, copper); T('cup_b', 1.25, 11.5, 12.25, patina)
T('lamp_core', 1.25, -1.25, 1.25, glass(AQ, 2), 'lamp'); M.cubes[-1].update(a=[round(float(v), 4) for v in G + (-1.25, 13.1, -1.25)], z=[round(float(v), 4) for v in G + (1.25, 15.6, 1.25)])
for k, (a, c) in enumerate([(1, 1), (1, -1), (-1, 1), (-1, -1)]): T(f'pane_{k + 1}', .3, 12.25, 16.25, lambda q: ramp(JE, 3.3 + .7 * rnd(q.j, 1)), dx=1.6 * a, dz=1.6 * c)
T('roof', 2.4, 16.25, 17, patina); T('roof_b', 1.3, 17, 17.75, copper); T('finial', .75, 17.75, 19.25, glass(AQ, 2.2))
for s, n in ((1, 'r'), (-1, 'l')): cc = coralp(CO, G[1] + 7, G[1] + 15); X = lambda a, b: tuple(sorted((s * a, s * b))); [C('staff', f'arm_{n}{k + 1}', G + (X(a, b)[0], y0, -.5 - .01 * k), G + (X(a, b)[1], y1, .5 + .01 * k), cc) for k, (a, b, y0, y1) in enumerate([(1.5, 2.75, 10.75, 11.75), (2.25, 3.25, 11.25, 13.5), (2.75, 3.75, 13 if s > 0 else 12.5, 14.75), (.9, 2.25, 7.5 + (s > 0), 8.4 + (s > 0)), (1.75, 2.6, 8 + (s > 0), 10 + (s > 0))])]
# ---- 頭上のしずくと、まわりの泡
for k, (w, y0, y1) in enumerate([(.25, 34.25, 35), (.5, 33.25, 34.25), (1, 32.25, 33.25), (1.5, 30.5, 32.25), (1, 30, 30.5)]): C('drop', f'drop_{k + 1}', (-w, y0, -max(.25, w * .6)), (w, y1, max(.25, w * .6)), lambda q: glo((3.6 if q.x > .3 and q.face == 'north' else 1.6 + (q.y - 30) * .35) + (rnd(q.i, q.j, q.n) - .5) * .8 + (.7 if min(edge(q)) == 0 else 0)))
pearl = lambda q: lit(ramp([(150, 140, 150), (190, 178, 184), (226, 216, 214), (248, 244, 238)], 2.6 if min(edge(q)) == 0 else 1.4 + rnd(q.i, q.j)))
for k, (x, y, z, s, p) in enumerate([(9.5, 19, -3.5, 2.5, 0), (10.5, 21.75, -2.5, 1, 0), (8.5, 23, -3, .75, 0), (6.5, 27, -1.5, 2, 1), (5.5, 29.5, 0, .75, 0), (-4.5, 29.5, -1, 2, 0), (-2.75, 31, .5, .75, 0), (-5.5, 26.5, -3, .75, 0), (-11, 17.5, -3.5, 1.25, 1), (8, 15.5, -4.5, .75, 0)]): C('bubbles', f'bubble_{k + 1}', (x - s / 2, y - s / 2, z - s / 2), (x + s / 2, y + s / 2, z + s / 2), pearl if p else glass(AQ, 1.7), (0, 20 * k, 0), (x, y, z))
if __name__ == '__main__':
    AN = []
    try: import ocean_small; AN = ocean_small.acolyte(M)
    except ImportError: pass
    settle(M).save(HERE + '/ocean_acolyte', AN)
