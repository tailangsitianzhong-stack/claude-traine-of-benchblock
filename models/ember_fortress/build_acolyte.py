#!/usr/bin/env python3
"""支援 ember_acolyte: 赤黒い法衣の祭司。火の籠の長杖と、熾火の香炉。"""
from ember import *
M = Model('ember_acolyte', 128, 2, EMBER_SHADE, uvh=64); C, S, bone = M.C, M.S, M.bone; M.pad = 1
RA, LA = euler(basis((-.55, .6, .5), (.1, .6, .7))), (4, 0, -20); SHR, SHL = (4.2, 14.25, 0), (-4.2, 14.25, 0)
MA = [(33, 23, 27), (49, 34, 38), (68, 46, 49), (90, 62, 62)]                         # 赤黒い法衣
SK = [(64, 48, 47), (92, 70, 66), (118, 92, 86), (142, 114, 104)]                      # 灰色の肌
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 8, 0)); bone('head', 'body', (0, 15.5, 0)); bone('face_light', 'head', (0, 19.25, -3.2)); bone('right_arm', 'body', SHR, RA); bone('left_arm', 'body', SHL, LA)
for s, n in ((1, 'right'), (-1, 'left')): bone(f'{n}_leg', 'root', (1.7 * s, 7.5, 0)); bone(f'robe_{n}', 'body', (3.2 * s, 8.5, 0), (0, 0, 6 * s))
bone('robe_front', 'body', (0, 8.5, -2.5), (4, 0, 0)); bone('robe_back', 'body', (0, 8.5, 2.3), (-7, 0, 0))
robe, hoodc, red, inner = cloth(MA, 0, .02), cloth(MA, .4), cloth(RD, .6), cloth(DK, .3); trim = tone(GO, (2, 1), 2.1)

# ---- 頭巾
def halfw(y): return 0 if not 16 < y < 21.75 else 1.25 if y > 21.25 else 2 if y > 20.75 else 2.5 if y > 20 else 3 if y > 16.75 else 2.5
def hood(q):
    if q.face in ('up', 'south', 'north') and 1.25 <= abs(q.x) < 1.75: return trim(q)
    return red(q) if q.face in ('up', 'south', 'north') and abs(q.x) < 1.25 else hoodc(q)
def face(q):
    if q.face != 'north' or abs(q.x) > 3.2: return hoodc(q)
    if q.y < 18.25: return ramp(SK, 1.6 + (rnd(q.i // 2, q.j // 2, 3) - .5) - (.9 if abs(q.x) > 2.4 else 0) + (.6 if q.y > 17.7 else 0))
    return VOID
C('head', 'hood', (-4, 15.25, -2.75), (4, 22.25, 4.25), lambda q: face(q) if q.face == 'north' else hood(q) if q.face == 'south' else hoodc(q)); C('head', 'hood_top', (-3.5, 22.25, -3.5), (3.5, 23.5, 3.75), hood); C('head', 'hood_tail', (-2.25, 18.5, 4.25), (2.25, 22, 5.25), hoodc); C('head', 'hood_tail_b', (-1.25, 20, 5.25), (1.25, 21.75, 6.25), hoodc)
rimp = opening(halfw, trim, hood, .5); C('head', 'rim_top', (-4, 20.75, -4), (4, 22.75, -2.75), rimp); S('head', 'rim_side', (2.75, 16.25, -4), (4.25, 20.75, -2.75), rimp); C('head', 'rim_chin', (-3.5, 15.25, -3.75), (3.5, 16.25, -2.75), rimp)
S('face_light', 'eye', (.75, 18.75, -3.1), (2.25, 19.75, -2.6), lambda q: glowc(5 if q.i in (1, 0) else 3.8))

# ---- 胴と帯
C('body', 'torso', (-3.25, 8, -2), (3.25, 15.25, 2), robe); C('body', 'scarf', (-3.75, 14, -2.75), (3.75, 15.75, 2.75), red); C('body', 'belt', (-3.5, 8.25, -2.5), (3.5, 9.5, 2.5), leather, inflate=.02); C('body', 'placket', (-1.5, 9, -2.6), (1.5, 14, -1.9), inner)
def clasp(q):
    e = min(edge(q)); return brass(q) if q.face != 'north' or e == 0 else ramp(GO, .4) if e == 1 else ramp(GO, 3)
def gem(q): return trim(q) if q.face != 'north' or min(edge(q)) == 0 else glowc(3.6 - .8 * q.j + .4 * q.i)
C('body', 'belt_buckle', (-1.25, 7.75, -3.25), (1.25, 10.25, -2.4), clasp); C('body', 'chest_gem', (-1.25, 12.25, -3.3), (1.25, 14.5, -2.4), gem); S('body', 'clasp', (2, 13.25, -3.25), (3.75, 15, -2.5), clasp)
RUNE = ['.##', '#..', '##.', '...', '#.#', '.#.', '#.#', '...', '##.', '.##', '#..', '...', '.#.', '###', '.#.', '...']
def stole(q):
    e, t, b = edge(q)
    if q.face in ('up', 'down') or e == 0 or b == 0: return trim(q)
    return glowc(3.4) if q.face == 'north' and 1 <= q.i < 4 and RUNE[q.j % 16][q.i - 1] == '#' and q.w >= 5 else red(q)
S('body', 'stole', (1.4, 4.75, -3.05), (3.9, 13.75, -2.55), stole)
# ---- 裾
def tab(q):
    ax = abs(q.x); w = 1.5 if q.y > 3.25 else 1 if q.y > 2.75 else .5 if q.y > 2.25 else 0
    if q.face in ('east', 'west') and q.y < 3.25 or ax > w and q.y < 3.25 or q.face == 'down': return None
    return trim(q) if ax > w - .5 else red(q)
C('robe_front', 'tabard', (-1.5, 1.75, -3.25), (1.5, 8.5, -2.75), tab)
def skirt(q): return trim(q) if q.face == 'north' and abs(q.x) < 1.75 else robe(q)
goldhem = lambda y0, seed: (lambda q: trim(q) if q.face not in ('up', 'down') and q.y - y0 < 1.0 * rnd(q.i, seed, 3) + .5 else glowc(1.4 + 1.6 * rnd(q.i, q.j)) if q.y - y0 < 3 and rnd(q.i, q.j, seed, 9) > .72 else skirt(q))
S('robe_front', 'robe_front', (1.25, 1.75, -2.75), (3.75, 8.5, -2.25), goldhem(1.75, 1)); S('robe_right', 'robe_side', (3.2, 1.75, -2.5), (3.7, 8.5, 2.5), goldhem(1.75, 2)); C('robe_back', 'robe_back', (-3.5, 1.75, 2.25), (3.5, 8.5, 2.75), goldhem(1.75, 3))
S('right_leg', 'under', (.1, .75, -2.1), (3.2, 7.75, 2.1), inner); S('right_leg', 'boot', (.4, 0, -2.6), (3, 1.25, 1.75), leather)
# ---- 腕
def sleeve(q):
    if q.face in ('up', 'down'): return VOID if q.face == 'down' else robe(q)
    k = q.y - 6.5; return trim(q) if k < .5 else glowc(1.6 + 1.6 * rnd(q.i, q.j, 6)) if k < 2.5 and rnd(q.i, q.j, q.n, 8) > .78 else robe(q)
S('right_arm', 'arm', (3, 8, -1.6), (5.8, 14.75, 1.6), robe); S('right_arm', 'sleeve', (2.65, 6.5, -2), (6.25, 11, 2), sleeve)
def cape(q): return trim(q) if q.face not in ('up', 'down') and q.h - 1 - q.j == 0 else glowc(1.4 + 1.6 * rnd(q.i, q.j, 6)) if q.face not in ('up', 'down') and q.h - 1 - q.j < 4 and rnd(q.i, q.j, q.n, 8) > .7 else hoodc(q)
S('right_arm', 'mantle', (2.5, 11, -2.4), (6.6, 15.25, 2.4), cape)
hand = tone(SK, base=1.6); C('right_arm', 'hand_r', (3, 4.25, -1.5), (6, 6.75, 1.5), hand); C('left_arm', 'hand_l', (-5.65, 5.25, -1.2), (-3.35, 6.75, 1.2), hand)

# ---- 長杖と火の籠
H = np.array([4.5, 5.5, 0]); hp = np.array(SHR) + rot(RA) @ (H - SHR); print('杖を持つ手', hp.round(2)); bone('staff', 'right_arm', H, euler(rot(RA).T @ rot((2, 0, -4))))
def T(name, hw, y0, y1, paint, b='staff', dx=0, dz=0, hz=None, **k): hz = hz or hw; C(b, name, (H[0] + dx - hw, H[1] + y0, H[2] + dz - hz), (H[0] + dx + hw, H[1] + y1, H[2] + dz + hz), paint, **k)
yb = -math.floor((hp[1] - .1) * 2 / math.cos(math.radians(4.5))) / 2; bone('staff_light', 'staff', (H[0], H[1] + 14.5, H[2])); bone('motes', 'staff', (H[0], H[1] + 14, H[2]))
def shaft(q): k = (q.y - H[1]) % 1.5; return ramp(WR, (1 if k < .5 else 2.1) + (rnd(q.i, q.j, q.n) - .5) * .8)
T('staff_shaft', .75, yb + 1, 8.5, shaft); T('staff_foot', 1.25, yb, yb + 2, clasp)
for k, y in enumerate((4.5, 7)): T(f'staff_ring_{k + 1}', 1.25, y, y + 1.25, brass)
T('basket_neck', 1.25, 8.25, 9.75, iron(0, '', 0)); T('basket_base', 2, 9.5, 10.75, iron(0, '', .3))
T('basket_core', 2.25, 10.75, 14, lava(1, 4, 2.4, .25), 'staff')
def lattice(q):
    if q.face in ('up', 'down'): return None
    return tone(GO, base=1.7)(q) if q.i % 3 == 1 or q.j in (3, q.h - 1) or q.i in (0, q.w - 1) else None
T('basket_cage', 2.75, 10.5, 14, lattice); T('basket_rim', 3.25, 14, 15, lambda q: ramp(RU, .2) if q.face == 'up' and min(edge(q)) >= 1 else brass(q))
for i, (a, b) in enumerate([(1, 1), (1, -1), (-1, 1), (-1, -1)]): T(f'basket_horn_{i + 1}', .6, 13.5, 17, brass, dx=2.9 * a, dz=2.9 * b)
for i, (x, z, w, r) in enumerate([(-1, .8, 1.2, 20), (1.2, -.6, 1.1, 50), (-.4, -1.5, .9, 35), (1, 1.5, .9, 10)]): T(f'coal_{i + 1}', w, 14.5, 15.75 + .25 * i, lava(.8, 3, 2, .5), 'staff_light', x, z, rot=(0, r, 0))
fire(M, 'staff_light', 'fl_staff', (H[0], H[1] + 15, H[2]), 5, 6.5, 3, sparks=2)
for k, (x, y, z, c) in enumerate([(3.4, 9, -1.2, 2), (-3.6, 8.2, .6, 3), (3.9, 18, -1, 2), (-3.8, 19, 1, 3), (-3.3, 11, -2.6, 2), (3.2, 12.4, 2.8, 3)]): P = H + (x, y, z); a = .5 if k < 2 else .25; C('motes', f'mote_{k + 1}', P - a, P + a, lambda q, c=c: glowc(c + rnd(q.i, q.j)))

# ---- 香炉
L = np.array([-4.5, 5.5, 0]); bone('lantern', 'left_arm', L, (-4, 0, 20)); ir = iron(.2, '', .3)
def G_(name, hw, y0, y1, paint, dx=0, dz=0, hz=None, **k): hz = hz or hw; C('lantern', name, L + (dx - hw, y0, dz - hz), L + (dx + hw, y1, dz + hz), paint, **k)
G_('lantern_handle', 1.25, -.75, -.25, ir, hz=.25); [G_(f'lantern_chain_{n}', .25, -3, -.5, ir, s * 1.25) for s, n in ((1, 'r'), (-1, 'l'))]
G_('lantern_coals', 1.5, -5.25, -2.5, lava(1.2, 4.6, 2, .15)); G_('lantern_rim', 2, -4, -3.25, iron(.1, '', .6)); G_('lantern_bowl', 1.25, -6, -5, lava(.6, 2.6, 2, .4))
if __name__ == '__main__':
    import ember_small
    settle(M).save(HERE + '/ember_acolyte', ember_small.acolyte(M))
