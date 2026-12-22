#!/usr/bin/env python3
"""前衛 ember_soldier: 頭頂と両肩に火のともる大兜の兵。溶けかけた槌と、3枚折りの塔の盾。"""
from ember import *
M = Model('ember_soldier', 128, 2, EMBER_SHADE, uvh=64); C, S, bone = M.C, M.S, M.bone; M.pad = 1
RA, LA = (20, 0, 22), (2, 0, -20)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 6, 0)); bone('head', 'body', (0, 13.5, 0)); bone('flame_head', 'head', (0, 22.5, -.5))
for s, n, r in ((1, 'right', RA), (-1, 'left', LA)):
    bone(f'{n}_arm', 'body', (4.5 * s, 12.25, 0), r); bone(f'{n}_leg', 'root', (1.9 * s, 6, 0)); bone(f'flame_{n}', f'{n}_arm', (5.25 * s, 14, 0))

# ---- 大兜
def face(q):
    if q.face != 'north': return VOID
    ax = abs(q.x)
    if 17 <= q.y < 18 and 1 <= ax < 3: return glowc(5 if 1.5 <= ax < 2.5 else 3.6)
    if 16.5 <= q.y < 18.5 and .5 <= ax < 3.4: return glowc(.5)
    return VOID
C('head', 'head_core', (-3.5, 13.6, -3.5), (3.5, 21, 3.5), face)
def cheek(q):
    if q.face == 'north' and 14.75 <= q.y < 16.25 and 2 <= abs(q.x) < 2.5: return VOID
    return iron(.12, '', .3)(q)
S('head', 'helm_cheek', (1, 13.25, -4.5), (4.25, 17, -3.5), cheek)
S('head', 'helm_side', (3.25, 13.25, -3.5), (4.25, 18.5, 4), iron(.4, 'c')); C('head', 'helm_back', (-3.25, 13.25, 3.25), (3.25, 18.5, 4.25), iron(.35))
C('head', 'helm_brow', (-4.5, 18.25, -4.75), (4.5, 19.75, 4.5), iron(.15, 'm', .4))
C('head', 'helm_dome', (-4, 19.75, -4.25), (4, 22.25, 4), iron(.5, '', -.1)); S('head', 'helm_ear', (4.25, 16.25, -1), (4.75, 18, 1), iron(0, '', .8))
C('head', 'helm_ridge', (-.75, 17.25, -5.25), (.75, 22.75, -4.25), iron(0, '', .9)); C('head', 'helm_ridge_top', (-.75, 22, -4.25), (.75, 22.75, 4.5), iron(.1, '', .7)); C('head', 'helm_ridge_back', (-.75, 18, 4), (.75, 22, 4.75), iron(.1, '', .5))
fire(M, 'flame_head', 'fl_head', (0, 22.25, -.5), 5, 6, 1, sparks=3)

# ---- 胴
def breast(q):
    if q.face == 'north' and q.w > 10:
        ax = abs(q.x)
        if ax < .5 and q.y > 10: return ramp(IR, 2.9)                                            # 中央の折れ目
        if q.y < 9.5 and ax > 2.6 or q.y < 9 and ax > 1.9: return ramp(IR, .5)
    return iron(.3, '', .25)(q)
C('body', 'mail', (-3.25, 6, -2), (3.25, 13.25, 2), cloth(RD, .3)); C('body', 'breast', (-3.5, 8.75, -2.75), (3.5, 13, 2.75), breast); C('body', 'gorget', (-3, 12.75, -2.5), (3, 13.75, 2.5), iron(.1, '', .4))
C('body', 'belt', (-3.75, 6.75, -2.5), (3.75, 8.25, 2.5), leather); C('body', 'belt_buckle', (-1.25, 6.5, -3.1), (1.25, 8.75, -2.4), lambda q: ramp(RU, .6) if q.face == 'north' and 2 <= q.i < 3 and 2 <= q.j < 3 else iron(0, '', .9)(q))
scale = lambda q: ramp(IR, 1.1 + 1.6 * ((q.i + q.j) % 2) + .6 * (rnd(q.i, q.j, q.n) - .5)) if rnd(q.i, q.j, q.n, 4) > .2 else ramp(RU, 1)
C('body', 'tasset_mid', (-1.75, 4, -2.75), (1.75, 7, -2), scale); S('body', 'tasset_side', (1.9, 4.25, -2.5), (4, 7, 2), iron(.3, '', 0), (0, 0, 7), (3, 7, 0)); C('body', 'tasset_back', (-2.5, 4, 2), (2.5, 7, 2.75), scale)

# ---- 肩と腕
def sleeve(q):
    if q.face in ('up', 'down'): return ramp(IR, .8)
    return cloth(RD, .5)(q) if q.y > 8.75 else leather(q) if q.y > 7 else iron(.2)(q)
S('right_arm', 'arm', (3.75, 5, -1.5), (6.5, 12.5, 1.5), sleeve); S('right_arm', 'arm_plate', (6, 6.75, -1.75), (7, 9.75, 1.75), iron(.15, 'c', .3))
S('right_arm', 'pauldron', (3.5, 10.25, -2.25), (7, 14, 2.25), iron(.45, 'c', .1)); S('right_arm', 'pauldron_rim', (3.25, 10, -2.5), (7.25, 10.75, 2.5), iron(0, '', .7)); C('left_arm', 'pauldron_wall', (-3.75, 10.75, -2.5), (-3, 15, 2.5), iron(.1, '', .5))
fire(M, 'flame_right', 'fl_r', (5.25, 13.75, 0), 3, 4, 5, sparks=2); fire(M, 'flame_left', 'fl_l', (-5.25, 13.75, 0), 3, 4.5, 8, sparks=2)

# ---- 槌: 握りが原点、柄は +Y。外・前・下へ下げる
H = np.array([5.1, 5.75, 0]); bone('mace', 'right_arm', H, euler(rot(RA).T @ basis((.72, -.42, -.55), (0, 1, 0))))
def K(name, a, z, paint, r=(0, 0, 0), o=(0, 0, 0), **k): C('mace', name, H + a, H + z, paint, r, [float(v) for v in H + o], **k)
K('mace_haft', (-.5, -2, -.5), (.5, 5, .5), wood); K('mace_pommel', (-.75, -2.75, -.75), (.75, -1.75, .75), iron(0, '', .4)); K('mace_collar', (-1, 4, -1), (1, 5.25, 1), iron(0, '', .6))
ore = lava(.5, 3.2, 2.4, .5)
c = np.array([0, 7.5, 0]); K('mace_head', c - 2.25, c + 2.25, ore)
def prong(y0): return lambda q: glowc(1.6 + 2.6 * (q.y - H[1] - y0) / 1.5 + (rnd(q.i, q.j, q.n) - .5))
for k, d in enumerate([(0, 1, 0), (1, 0, 0), (-1, 0, 0), (0, 0, 1), (.75, .75, .6), (-.75, .75, -.6), (.8, -.7, -.7), (-.8, -.7, .7), (.75, .7, -.75), (-.75, .7, .75)]):
    d = np.array(d, float); m = 2 if k < 4 else 2.9; p = c + unitv(d) * m; K(f'mace_prong_{k + 1}', p + (-.5, 0, -.5), p + (.5, 1.75 if k < 4 else 1.5, .5), prong(p[1]), aim(d, 20), p)
K('mace_boss', (-.75, 6.75, -2.75), (.75, 8.25, -2.25), lambda q: ramp(RU, 1.6 - .5 * q.j)); K('mace_boss_b', (-.75, 6.75, 2.25), (.75, 8.25, 2.75), lambda q: ramp(RU, 1.6 - .5 * q.j))

# ---- 盾: 3枚折り。表は -Z。向きは左前
G = np.array([-5.1, 6.5, -.5]); bone('shield', 'left_arm', G, euler(rot(LA).T @ rot((0, 34, 0))))
Y0, Y1 = -5.5, 7.75
def P(name, a, z, paint, yaw=0, hinge=0, **k): o = G + (hinge, 0, -3); C('shield', name, G + a, G + z, paint, (0, yaw, 0), [float(v) for v in o], **k)
def panel(q):
    if q.face != 'north': return iron(.3, '', -.6)(q)
    return ramp(RU, .5 + 1.3 * noise(q, 3) + .6 * (rnd(q.i, q.j // 2, q.n) - .5) - (.5 if q.i in (0, q.w - 1) else 0))
gx, gy = G[0], G[1]; cracks = lambda *L: veins(panel, [[(gx + a, gy + b) for a, b in l] for l in L], .3)
P('shield_mid', (-2, Y0 + .5, -3.5), (2, Y1 - .5, -2.75), cracks([(-1.5, -5), (-1, -3.6), (-1.4, -2.6)], [(-1, -3.6), (0, -2.4), (.2, -1)], [(1.4, -5), (1, -3.4), (1.6, -2.2)])); rim = iron(.1, 'm', .5)
for s, n in ((1, 'r'), (-1, 'l')):
    x = sorted((s * 2, s * 5)); P(f'shield_wing_{n}', (x[0], Y0 + .5, -3.5), (x[1], Y1 - .5, -2.75), cracks([(s * 3.8, -4.8), (s * 3, -3.5), (s * 3.6, -2.3), (s * 2.8, -1)], [(s * 3, -3.5), (s * 2.2, -2.8)], [(s * 3.2, 6.8), (s * 3.6, 5.6), (s * 2.9, 4.6), (s * 3.3, 3)]), -s * 24, s * 2)
    for t, (a, z) in dict(top=(Y1 - 1, Y1), bottom=(Y0, Y0 + 1)).items(): P(f'shield_{t}_{n}', (x[0], a, -3.9), (x[1], z, -2.5), iron(.1, '', .5), -s * 24, s * 2)
    x = sorted((s * 4.5, s * 5.75)); P(f'shield_post_{n}', (x[0], Y0 + .5, -4), (x[1], Y1 - .5, -2.4), iron(.2, '', .3), -s * 24, s * 2)
    x = sorted((s * 4.25, s * 6)); [P(f'shield_corner_{n}{t}', (x[0], a, -4.25), (x[1], a + 2, -2.15), iron(0, '', .8), -s * 24, s * 2) for t, a in (('t', Y1 - 1.25), ('b', Y0 - .5))]
    x = sorted((s * 2, s * 4.5)); P(f'shield_band_{n}', (x[0], -.25, -3.85), (x[1], 1, -3.25), iron(.1, 'm', .4), -s * 24, s * 2)
P('shield_top', (-2, Y1 - 1, -3.9), (2, Y1, -2.5), iron(.1, '', .5)); P('shield_bottom', (-2, Y0, -3.9), (2, Y0 + 1, -2.5), iron(.1, '', .5))
def window(q):
    if q.face == 'north' and min(edge(q)) >= 1: return glowc(4.6 - 1.3 * abs(q.i - q.w / 2 + .5) / (q.w / 2) * 2 + (rnd(q.i, q.j) - .5))
    return iron(0, '', .8)(q)
P('shield_window', (-2.25, 3.5, -4.25), (2.25, 5.75, -3.25), window)
def emblem(q):
    if q.face == 'north' and 3 <= q.i < q.w - 3 and 2 <= q.j < q.h - 2: return glowc(4.4 - .5 * abs(q.j - q.h / 2 + .5))
    return iron(0, 'c', .5)(q)
P('shield_emblem', (-1.75, -1.5, -4.25), (1.75, 2.25, -3.25), emblem); P('shield_grip', (-.6, -1, -2.8), (.6, 1, .5), leather)

# ---- 脚
def leg(q): return cloth(RD, .2)(q) if q.y > 4.5 else iron(.5)(q)
S('right_leg', 'leg', (.4, 1, -1.5), (3.4, 6, 1.5), leg); S('right_leg', 'knee', (.65, 3.25, -2.25), (3.15, 5.25, -1.25), iron(.2, '', .6)); S('right_leg', 'boot', (.15, 0, -2.25), (3.65, 2, 2), iron(.35, '', .1)); S('right_leg', 'boot_toe', (.4, 0, -3), (3.4, 1.25, -2.25), iron(.2, '', .5))
if __name__ == '__main__':
    import ember_small
    settle(M).save(HERE + '/ember_soldier', ember_small.soldier(M))
