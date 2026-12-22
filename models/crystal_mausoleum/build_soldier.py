#!/usr/bin/env python3
"""前衛 crystal_soldier: 青銅の縁の兜、階段状の結晶の剣、結晶の生えた盾。"""
from crystal import *
M = Model('crystal_soldier', 128, 2, SHADE); C, S, bone = M.C, M.S, M.bone
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 5.5, 0)); bone('head', 'body', (0, 12, 0))
for s, n in ((1, 'right'), (-1, 'left')):
    bone(f'{n}_arm', 'body', (3.5 * s, 11, 0), (0, 0, 5 * s)); bone(f'{n}_leg', 'root', (1.5 * s, 5.5, 0))
HAND = (4.5, 5, -.5)
bone('sword', 'right_arm', HAND, (0, 40, 6)); bone('shield', 'left_arm', (-5.5, 6.5, -.5), (0, -24, 5))

# ---- 頭
def face(q):
    if q.face != 'north': return VOID
    ax = abs(q.x)
    if 14 <= q.y < 15 and 1 <= ax < 2.5: return lit((132, 255, 214) if ax < 1.5 else (54, 226, 172) if ax < 2 else (96, 244, 196))
    return VOID if rnd(q.i // 3, q.j // 2, 4) > .3 else (24, 25, 34)
C('head', 'head_core', (-3.25, 12.05, -3.25), (3.25, 16.55, 3.5), face)
S('head', 'helm_cheek', (2.5, 12, -4), (4, 14, 3), stone(lift=.3))
S('head', 'helm_temple', (3, 14, -4), (4, 16, 3), stone(lift=.2))
C('head', 'helm_back', (-4, 12, 3), (4, 16, 4), stone())
C('head', 'helm_dome', (-4, 16, -4), (4, 20, 4), stone(lift=-.15))
def brim(q): return ramp(BR, (2.7 if q.j == 0 else 1.6 if q.j == 1 else 1) + .7 * (rnd(q.i // 3, q.n, F(q)) - .5)) if q.face not in ('up', 'down') else bronze(q)
C('head', 'helm_brim', (-4.5, 15.5, -4.5), (4.5, 17, 4.5), brim)
C('head', 'helm_ridge_front', (-1.5, 17, -5), (1.5, 21, -3.5), bronze)
C('head', 'helm_ridge_top', (-1.5, 20, -3.5), (1.5, 21, 5), bronze)
C('head', 'helm_ridge_back', (-1.5, 17, 4), (1.5, 20, 5), bronze)
def gem(q):
    v = 4 - .9 * q.j - .35 * q.i; return lit(ramp(PU, v))
C('head', 'helm_gem', (-1, 17.25, -5.5), (1, 19.25, -4.75), gem)
crystal(M, 'head', 'cr_head_a', (2.8, 20, -2.2), (.35, 1, -.1), 1.5, 1.5, CY)
crystal(M, 'head', 'cr_head_b', (1.9, 20, 1.2), (.25, 1, .1), 1.5, 2.5, PU)
crystal(M, 'head', 'cr_head_c', (-2.7, 20, .8), (-.3, 1, .25), 1.5, 1.5, PU, twist=50)
crystal(M, 'head', 'cr_head_d', (-3.4, 19, -1.8), (-.55, 1, -.1), 1.5, 2, CY)
crystal(M, 'head', 'cr_head_e', (-2.2, 20, -2.6), (-.1, 1, -.35), 1, 1, PU, twist=0)

# ---- 胴
def chest(q):
    if q.face == 'north':
        ax, d = abs(q.x), 12 - q.y
        if abs(d - (.75 + 1.4 * max(0, 1 - ax / 2))) < .55 and ax < 2.5: return bronze(q)      # V 字の襟
        if d < .5: return bronze(q)
        if 3 < d < 3.5 and ax < 1.6 or 2.5 < d < 3 and 1.6 <= ax < 2.3: return ramp(ST, .7)     # 胸当ての段
    return stone(lift=.25)(q)
C('body', 'torso', (-3, 7, -2), (3, 12, 2), chest)
C('body', 'hips', (-2.75, 4.5, -1.75), (2.75, 7, 1.75), teal)
C('body', 'belt', (-3.25, 5.5, -2.25), (3.25, 7.25, 2.25), leather)
C('body', 'belt_buckle', (-1, 5.5, -2.75), (1, 7.5, -2), inflate=.03, paint=lambda q: ramp(BR, 1.2) if q.face == 'north' and 1 <= q.i < 3 and 1 <= q.j < 3 else ramp(BR, 2.8 - .3 * q.j))
def tasset(q):
    e, t, b = edge(q)
    if q.face not in ('up', 'down') and b == 0: return bronze(q)
    if q.face == 'north' and abs(q.x) < 1.4 and b < 3: return bronze(q)
    return stone(lift=.1)(q)
S('body', 'tasset_front', (.9, 3.75, -2.5), (3.4, 5.75, -1.5), tasset)
S('body', 'tasset_side', (2.65, 3.5, -1.5), (3.65, 5.75, 2.5), tasset)
C('body', 'tasset_back', (-2.6, 3.5, 1.6), (2.6, 5.75, 2.6), tasset)

# ---- 腕・肩
def sleeve(q):
    if q.face in ('up', 'down'): return ramp(TE, .8)
    if 6.25 < q.y < 7.25: return bronze(q)
    if q.y < 5.5: return stone(lift=-.2)(q)
    return teal(q)
S('right_arm', 'arm', (3, 4.5, -1.5), (5.5, 11.5, 1.5), sleeve)
S('right_arm', 'pauldron', (2.9, 9, -2), (5.9, 12, 2), stone(trim='bs', lift=.2))
C('right_arm', 'cr_shoulder_r', (4, 10, -1.5), (6.5, 12.5, 1), crystal_paint(PU, 9, 13), (0, 0, -8), (5, 11, 0))
crystal(M, 'right_arm', 'cr_shoulder_r2', (5, 12, .8), (.4, 1, .1), 1, 1.5, CY)
C('left_arm', 'cr_shoulder_l', (-6.25, 10.75, -1.75), (-3.25, 13, 1.25), crystal_paint(CY, 10.5, 13.6), (0, 0, 3), (-5, 11, 0))
crystal(M, 'left_arm', 'cr_shoulder_l2', (-4.6, 13, .2), (.2, 1, -.1), 1, 1.5, PU, twist=35)

# ---- 剣: 1ドットずつずらした柱で階段の刃を作る。s = 刃の向き (外・前)
hx, hy, hz = HAND
def col(name, s0, s1, y0, y1, th, paint): C('sword', name, (hx + s0 / 2, hy + y0 / 2, hz - th / 2), (hx + s1 / 2, hy + y1 / 2, hz + th / 2), paint, inflate=.02 if name.startswith(('guard', 'sword')) else 0)
def blade(q):
    s, y = (q.x - hx) * 2, (q.y - hy) * 2; a, l = y - s, (y + s) / 2                    # a: 刃の幅方向 l: 根元からの長さ
    n = (rnd(s + 40, y + 40, 3) - .5) * 1.1; t = (l - 4) / 11
    if q.face == 'down': return lit(ramp(PU, 1 + 2 * t))
    if a > 1: return lit(ramp(CY, 1.2 + 2.2 * t + n))
    if a < -1.8: return lit(ramp(PU, .4 + 2.6 * t + n))
    return lit(ramp(PU, 1.4 + 2.6 * t + n))
for k in range(4, 15): col(f'blade_{k - 3:02d}', k, k + 1, k - 3, min(k + 3, 16), 1, blade)
for k in range(-4, 5): col(f'guard_{k + 5}', 3 + k, 4 + k, 2 - k, 4 - k, 1.6, bronze)
for k in range(-3, 3): col(f'grip_{k + 4}', k, k + 1, k - 1, k + 1, 1, leather)
col('sword_pommel', -5, -3, -5, -3, 1.4, bronze)

# ---- 盾: 縁を一段高く
X0, X1, Y0, Y1, Z0, Z1 = -7, -6, 2.5, 11.5, -4, 3
C('shield', 'shield_panel', (X0 + .25, Y0 + .5, Z0 + .5), (X1 - .25, Y1 - .5, Z1 - .5), lambda q: ramp(ST, .5) if q.face == 'west' and min(edge(q)) == 1 else stone(lift=-.2)(q))
C('shield', 'shield_rim_top', (X0, Y1 - 1, Z0), (X1, Y1, Z1), bronze); C('shield', 'shield_rim_bottom', (X0, Y0, Z0), (X1, Y0 + 1, Z1), bronze)
C('shield', 'shield_rim_front', (X0, Y0 + 1, Z0), (X1, Y1 - 1, Z0 + 1), bronze); C('shield', 'shield_rim_back', (X0, Y0 + 1, Z1 - 1), (X1, Y1 - 1, Z1), bronze)
for k, (y, z, w, L, cs, d) in enumerate([(9.2, -1.8, 1, .75, CY, (-1, .2, 0)), (9.2, 1.2, 1.5, 1, CY, (-1, .3, .3)), (7, -.6, 2, 1, PU, (-1, 0, 0)), (5.2, 1.2, 1.5, 1, CY, (-1, -.3, .3)), (4, -1.6, 1, 1, PU, (-1, .1, -.2))]):
    crystal(M, 'shield', f'cr_shield_{k + 1}', (X0 + .25, y, z), d, w, L, cs, twist=0 if k == 2 else 25)
C('shield', 'shield_grip', (-6.4, 6, -1), (-5.2, 7, .5), leather)

# ---- 脚
def leg(q): return stone()(q) if q.y < 2.8 else teal(q)
S('right_leg', 'leg', (.4, 0, -1.5), (2.9, 5.5, 1.5), leg, inflate=-.03)
def boot(q):
    if q.face in ('up',) or q.j == 0: return ramp(BR, 2.2 + .6 * (rnd(q.i // 2, q.n, F(q)) - .5))
    return ramp(ST, .5 + rnd(q.i // 2, q.n) * .5) if q.h - 1 - q.j == 0 else stone(lift=.2)(q)
S('right_leg', 'boot', (.25, 0, -2), (3.25, 2.25, 2), boot)
if __name__ == '__main__':
    import anim_small
    M.save(HERE + '/crystal_soldier', anim_small.soldier(M))
