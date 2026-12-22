#!/usr/bin/env python3
"""支援 crystal_mausoleum_acolyte: 顔の代わりに光が浮かぶ頭巾、結晶の灯の杖、左手の小さな灯籠。"""
from crystal import *
M = Model('crystal_mausoleum_acolyte', 128, 2, SHADE); C, S, bone = M.C, M.S, M.bone
RA, LA = euler(basis((-.5, .55, .62), (.1, .7, .6))), (6, 0, -9)
SHR, SHL = (4.4, 14.5, 0), (-4.4, 14.5, 0)
M.pad = 1
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 8, 0)); bone('head', 'body', (0, 16, 0)); bone('face_light', 'head', (0, 19.5, -3.2))
bone('right_arm', 'body', SHR, RA); bone('left_arm', 'body', SHL, LA)
for s, n in ((1, 'right'), (-1, 'left')): bone(f'{n}_leg', 'root', (1.7 * s, 7.5, 0)); bone(f'robe_{n}', 'body', (3.2 * s, 8.5, 0), (0, 0, 5 * s))
bone('robe_front', 'body', (0, 8.5, -2.5), (4, 0, 0)); bone('robe_back', 'body', (0, 8.5, 2.3), (-6, 0, 0))
hood = stone(moss=.13, lift=-.25)

# ---- 頭巾
def halfw(y): return 0 if not 16.75 < y < 22.75 else 2 if y > 22.25 or y < 17.25 else 2.5 if y > 21.75 or y < 17.75 else 3
def face(q):
    if q.face != 'north' or abs(q.x) > 3.2 or not 16.6 < q.y < 22.8: return hood(q)
    d = math.hypot(q.x - .1, q.y - 19.9) * 1.12 + .35 * (rnd(q.i, q.j, 3) - .5); k = abs(abs(q.x) - abs(q.y - 19.9))
    if d < .75: return lit((214, 255, 252))
    if d < 1.2: return lit((112, 226, 240))
    if d < 1.6: return lit((92, 140, 238))
    if d < 2.1 + .25 * k: return lit((106, 78, 208))
    return VOID if d > 2.7 else (30, 25, 52)
C('head', 'hood', (-4, 15.75, -3), (4, 23.25, 5), face)
C('head', 'hood_top', (-3.5, 23.25, -3.5), (3.5, 24.25, 4.5), hood)
rim = opening(halfw, gold, hood, .5)
C('head', 'rim_top', (-4, 22.75, -4), (4, 23.75, -3), rim)
S('head', 'rim_a', (2, 22.25, -4), (4, 22.75, -3), rim); S('head', 'rim_b', (2.5, 21.75, -4), (4, 22.25, -3), rim); S('head', 'rim_side', (3, 17.75, -4), (4, 21.75, -3), rim)
S('head', 'rim_c', (2.5, 17.25, -4), (4, 17.75, -3), rim); S('head', 'rim_d', (2, 16.75, -4), (4, 17.25, -3), rim); C('head', 'rim_chin', (-4, 15.75, -4), (4, 16.75, -3), rim)
crystal(M, 'face_light', 'cr_float_a', (1.9, 18.3, -3.9), (.5, .8, -.2), .5, 1, MX, sink=0); crystal(M, 'face_light', 'cr_float_b', (-1.7, 21, -3.9), (-.6, .7, -.1), .5, 1, PU, sink=0)
crystal(M, 'head', 'cr_top_a', (.6, 24.25, -2.4), (.05, 1, 0), 2, 3, MX, 1.5, 0); crystal(M, 'head', 'cr_top_b', (2.3, 24.25, -2.5), (.4, 1, -.05), 1.5, 1.5, MX, 1, 10); crystal(M, 'head', 'cr_top_c', (-1, 24.25, -2), (-.3, 1, .05), 1, 1.75, MX, .75, 0)
crystal(M, 'head', 'cr_side_a', (-4, 20.9, -.2), (-.8, .55, -.35), 1.5, 1.75, MX, 1, 0); crystal(M, 'head', 'cr_side_b', (-4, 19.6, -.2), (-1, -.25, -.4), 1, 1.25, MX, .75, 0); crystal(M, 'head', 'cr_side_c', (4, 21, 1.6), (.9, .6, .2), 1.5, 1.25, MX, 1, 0)

# ---- 胴と飾り
C('body', 'torso', (-3.25, 8, -2), (3.25, 15.5, 2), dark)
C('body', 'scarf', (-3.75, 14.25, -2.75), (3.75, 16.25, 2.75), purple)
C('body', 'belt', (-3.5, 8, -2.5), (3.5, 9.5, 2.5), leather, inflate=.02)
C('body', 'belt_gem', (-1.25, 7.75, -3.25), (1.25, 9.75, -2.5), jewel(CY)); C('body', 'chest_gem', (-1.25, 11, -2.9), (1.25, 14, -2), jewel(PU))
def stole(q):
    if q.face in ('up', 'down'): return gold(q)
    e, t, b = edge(q)
    return gold(q) if e == 0 or b == 0 else purple(q)
S('body', 'stole', (1.5, 5, -3), (3.25, 14.5, -2.5), stole)
S('body', 'brooch', (1.6, 13.5, -3.5), (3.6, 15.5, -2.75), jewel(CY), (0, 0, 45), (2.6, 14.5, -3))
# 前垂れ: 先は段々に細く
def tabard(q):
    ax = abs(q.x); w = 1.5 if q.y > 3.5 else 1 if q.y > 3 else .5 if q.y > 2.5 else 0
    if q.face in ('up', 'down') or q.face in ('east', 'west') and q.y < 3.5: return None if q.face != 'up' else purple(q)
    if ax > w and q.y < 3.5: return None
    return gold(q) if ax > w - .5 or (q.y < 4 and ax > 1) or q.y < 3 and ax > w - .5 else purple(q)
C('robe_front', 'tabard', (-1.5, 2.5, -3.25), (1.5, 8, -2.75), tabard)
def robe(q):
    if q.face == 'north' and abs(q.x) < 1.75: return gold(q)
    return (purple if patch(q, 3) < .3 and q.y < 5 else dark)(q)
S('robe_front', 'robe_front', (1.25, .5, -2.75), (3.75, 8.5, -2.25), tatter(robe, .5, 1.6, .5, 1))
S('robe_right', 'robe_side', (3.2, .5, -2.5), (3.7, 8.5, 2.5), tatter(robe, .5, 2.2, .5, 2)); C('robe_back', 'robe_back', (-3.5, .5, 2.25), (3.5, 8.5, 2.75), tatter(robe, .5, 2.2, .5, 3))
crystal(M, 'robe_right', 'cr_robe_a', (3.6, 5.6, -1.4), (1, .5, -.3), 1, 1.5, MX, .75, 0); crystal(M, 'robe_right', 'cr_robe_b', (3.6, 5.1, -1.8), (.4, -.6, -.8), 1, 1, PU, .5, 0)
S('right_leg', 'leg', (.4, 1, -1.75), (3, 7.5, 1.75), dark); S('right_leg', 'boot', (.25, 0, -2.25), (3.25, 1.5, 2), stone(lift=-.2))
# 本
def book(q):
    if q.face in ('north', 'up', 'down') and 0 < (q.i if q.face == 'north' else q.i) < q.w - 1: return ramp([(150, 128, 110), (208, 190, 164), (232, 220, 196)], 1 + rnd(q.i, q.n) - .3)
    if q.face in ('east', 'west') and (q.i in (0, q.w - 1)) and (q.j < 2 or q.j > q.h - 3): return ramp(CY, .9)
    return gold(q) if q.face in ('east', 'west') and spiral(q, 1, 1) and q.i < 4 and 2 < q.j < 5 else purple(q)
C('body', 'book', (-5.1, 4.5, -1.75), (-3.85, 8, .75), book, (0, 0, -5), (-4, 8, 0)); C('body', 'book_strap', (-4.7, 7.75, -.75), (-4.2, 9, -.25), leather)
# 背負った石柱と大きな結晶
C('body', 'shrine', (-4.5, 9, 2.75), (-.5, 15.5, 5.75), stone(moss=.2, carve=True)); C('body', 'shrine_cap', (-5, 15.5, 2.5), (0, 17, 6.25), stone(moss=.15, lift=.4))
C('body', 'shrine_gem', (-4.75, 12, 3.5), (-4.25, 14, 5), lambda q: lit(ramp(CY, 3.4 - .7 * q.j)))
crystal(M, 'body', 'cr_shrine_a', (-2.6, 17, 4.9), (-.25, 1, .12), 2.5, 5, MX, 2, 0); crystal(M, 'body', 'cr_shrine_b', (-3.9, 17, 5.2), (-.7, 1, .3), 1.5, 2.5, PU, 1, 0); crystal(M, 'body', 'cr_shrine_c', (-4.5, 10.8, 4.4), (-1, .3, .3), 1, 1.5, PU, .75, 0)
crystal(M, 'body', 'cr_shrine_d', (-1.2, 17, 5), (.4, 1, .3), 1.5, 2, MX, 1, 0)

# ---- 腕: 袖口は紫と金
def sleeve(q):
    if q.face in ('up', 'down'): return VOID if q.face == 'down' else dark(q)
    k = q.y - 6
    if k < .5 or 2 <= k < 2.5: return gold(q)
    if k < 2: return gold(q) if q.i == 0 else purple(q)
    return dark(q)
S('right_arm', 'arm', (3.1, 8, -1.6), (5.9, 15, 1.6), dark); S('right_arm', 'sleeve', (2.75, 6, -2), (6.25, 11, 2), sleeve)
def pauld(q):
    if q.face == 'north' and 2 <= q.i < 4 and 3 <= q.j < 5 or q.face in ('east', 'west') and q.w // 2 - 1 <= q.i < q.w // 2 + 1 and 3 <= q.j < 5: return lit(ramp(CY, 3 - (q.j - 3) - .4 * (q.i % 2)))
    return gold(q) if q.face not in ('up', 'down') and (q.h - 1 - q.j == 0 or q.i in (0,) and q.j > 3) else stone(moss=.15, lift=.1)(q)
S('right_arm', 'pauldron', (2.65, 12, -2.35), (6.65, 16, 2.4), pauld)
crystal(M, 'right_arm', 'cr_sh_r', (4.8, 16, .4), (.4, 1, .1), 1.5, 1.5, MX, 1, 0)
crystal(M, 'left_arm', 'cr_sh_l1', (-4.6, 16, -.5), (-.2, 1, 0), 1.5, 2.5, MX, 1, 0); crystal(M, 'left_arm', 'cr_sh_l2', (-3.4, 16, -1.2), (.35, 1, -.1), 1, 1.5, PU, .5, 0)
crystal(M, 'left_arm', 'cr_arm_l1', (-6.25, 10.1, -1), (-.8, .8, -.2), 1, 1.5, MX, .75, 0); crystal(M, 'left_arm', 'cr_arm_l2', (-6, 10.8, -1.6), (-.3, 1, -.4), .5, 1.5, PU, 0, 0)
C('right_arm', 'hand_r', (3, 4, -1.5), (6, 6.5, 1.5), stone(moss=.1, lift=.05)); C('left_arm', 'hand_l', (-5.75, 5, -1.25), (-3.25, 6.5, 1.25), stone(moss=.1, lift=.05))

# ---- 杖: 手の中を通し、体に対してほぼ垂直に
H = np.array([4.5, 5.25, 0]); hand = np.array(SHR) + rot(RA) @ (H - SHR); print('杖を持つ手の高さ', hand.round(2))
bone('staff', 'right_arm', H, euler(rot(RA).T @ rot((3, 0, -9))))
bone('staff_light', 'staff', (H[0], H[1] + 14, H[2]))
yb = -float(hand[1]) / math.cos(math.radians(9)) + .15                                           # 石突きが床に届く長さ
def T(name, hw, y0, y1, paint, b='staff', dx=0, dz=0, hz=None, **k): hz = hz or hw; C(b, name, (H[0] + dx - hw, H[1] + y0, H[2] + dz - hz), (H[0] + dx + hw, H[1] + y1, H[2] + dz + hz), paint, **k)
yb = math.ceil(yb * 2) / 2 + .5
def shaft(q):
    k = q.y - H[1]
    if q.face in ('up', 'down'): return ramp(PL, .6)
    if 2 <= k < 2.5 or 3 <= k < 3.5 or -4 <= k < -3.5 or -3 <= k < -2.5: return gold(q)
    if 1.5 <= k < 4 or -4.5 <= k < -2: return ramp(GO, .5)
    return ramp([(38, 32, 44), (58, 46, 62), (78, 66, 80)], .9 + 1.3 * (rnd(q.i, q.j // 3, q.n, F(q)) - .5) + (.5 if q.i == 0 else 0))
T('staff_shaft', .75, yb + 1, 8, shaft)
def dotted(q): return lit(ramp(CY, 2.6)) if q.face not in ('up', 'down') and q.i in (q.w // 2 - 1, q.w // 2) and q.j in (q.h // 2 - 1, q.h // 2) else stone(moss=.12, lift=.2)(q)
T('staff_foot', 1.25, yb, yb + 2, dotted); T('staff_neck', 1.25, 8, 10, dotted)
st = stone(moss=.15, lift=.35)
T('lamp_base_a', 1.75, 10, 10.75, st); T('lamp_base_b', 3, 10.75, 11.75, st)
for i, (a, b) in enumerate([(1, 1), (1, -1), (-1, 1), (-1, -1)]): T(f'lamp_post_{i + 1}', .5, 11.75, 16.25, st, dx=2.5 * a, dz=2.5 * b)
T('lamp_roof_a', 3, 16.25, 17.25, st); T('lamp_roof_b', 2, 17.25, 18.25, st); T('lamp_roof_c', 1, 18.25, 19.75, st)
T('lamp_crystal_a', 1.25, 11.75, 15.75, crystal_paint(MX, H[1] + 11.75, H[1] + 16), 'staff_light', -.3, .2, rot=(0, 20, 0)); T('lamp_crystal_b', 1, 11.75, 14.75, crystal_paint(PU, H[1] + 11.5, H[1] + 14.5), 'staff_light', .9, -.9, rot=(0, -15, 0))
bone('motes', 'staff', (H[0], H[1] + 14, H[2]))
def plus(c): return lambda q: lit(c) if q.face not in ('north', 'south') or q.i == 1 or q.j == 1 else None
for k, (x, y, z, c, big) in enumerate([(3.6, 17, -1.2, PU[3], 1), (-3.9, 18.4, .6, CY[3], 1), (3.3, 12, -2, CY[3], 1), (-3.8, 12, -1.2, CY[3], 0), (-4.2, 15, 1, PU[3], 0), (3.9, 14.2, 1.4, PU[3], 0), (1.6, 9.4, -2.4, PU[3], 0)]):
    a = .75 if big else .25; P = H + (x, y, z); C('motes', f'mote_{k + 1}', P - (a, a, .25), P + (a, a, .25), (lambda c: lambda q: lit(c) if q.face not in ('north', 'south') or 1 in (q.i, q.j) else None)(c) if big else (lambda c: lambda q: lit(c))(c))

# ---- 左手の灯籠
L = np.array([-4.5, 5, 0]); bone('lantern', 'left_arm', L, (-6, 0, 9))
def G(name, hw, y0, y1, paint, dx=0, dz=0, **k): C('lantern', name, L + (dx - hw, y0, dz - hw), L + (dx + hw, y1, dz + hw), paint, **k)
G('lantern_chain', .25, -.5, .25, st); G('lantern_cap_a', .75, -1, -.5, st); G('lantern_cap_b', 1.5, -1.5, -1, st); G('lantern_base', 1.5, -4, -3.5, st)
for i, (a, b) in enumerate([(1, 1), (1, -1), (-1, 1), (-1, -1)]): G(f'lantern_post_{i + 1}', .25, -3.5, -1.5, st, 1.1 * a, 1.1 * b)
G('lantern_crystal', .75, -3.5, -1.75, crystal_paint(MX, L[1] - 3.5, L[1] - 1.5), rot=(0, 25, 0)); G('lantern_drip', .5, -4.75, -4, crystal_paint(PU, L[1] - 5, L[1] - 3.5), rot=(0, 45, 0))
if __name__ == '__main__':
    import anim_small
    M.save(HERE + '/crystal_mausoleum_acolyte', anim_small.acolyte(M))
