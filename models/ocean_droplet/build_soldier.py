#!/usr/bin/env python3
"""前衛 ocean_soldier: 巻き貝を背負ったやどかりの戦士。右腕は氷のはさみ、左手に二枚貝の盾、脚は6本。"""
from ocean import *
M = Model('ocean_soldier', 128, 2, OCEAN_SHADE, uvh=128); C, S, bone = M.C, M.S, M.bone; M.pad = 1
SHR, SHL = (5, 15.25, 0), (-5, 15.25, 0)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 9, 0)); bone('head', 'body', (0, 16.5, 0)); bone('shell', 'body', (0, 17, 3))
dr = (.6, -.58, -.56); bone('right_arm', 'body', SHR, euler(basis([-v for v in dr], (0, -1, .1)))); dl = (-.42, -.78, -.46); bone('left_arm', 'body', SHL, euler(basis([-v for v in dl], (0, -.3, 1))))
bone('claw', 'right_arm', (5.75, 3.5, 1.25), (-16, 0, 0))
stone_, light = rock(.06, .14), rock(.03, .08, lift=.5)

# ---- 胴: 骨盤 -> 細い腰 -> 二つに割れた胸当て
C('body', 'pelvis', (-3.75, 6.75, -3), (3.75, 9.25, 3), rock(.05, 0, lift=.25)); C('body', 'pelvis_low', (-2.75, 5.25, -2.25), (2.75, 7, 2.25), rock(0, 0, lift=-.5)); C('body', 'waist', (-2.5, 9.25, -2), (2.5, 11, 2), dark)
C('body', 'belly', (-3.5, 10.5, -2.75), (3.5, 12.5, 2.5), rock(.03, 0, lift=0)); C('body', 'chest', (-4.25, 12, -2.75), (4.25, 16.5, 3), stone_)
def pec(q):
    if q.face == 'north' and abs(q.x) < .75: return ramp(OS, .1)
    return rock(.04, .22, lift=.35)(q)
S('body', 'pec', (.02, 12.75, -3.75), (4.25, 16.25, -2.5), pec); S('body', 'pec_low', (.5, 11.75, -3.5), (3.25, 12.75, -2.5), rock(0, .1, lift=0)); S('body', 'collar', (2.5, 16, -3.75), (4.5, 17.75, -1.75), light); S('body', 'collar_side', (3.25, 16, -1.75), (4.5, 17, 2.5), stone_)
barn(M, 'body', 'barnacle_pec', (-2.75, 14.75, -3.75), 1.5)
# ---- 頭: 闇の中の目
def face(q):
    if q.face == 'north' and 18 <= q.y < 19.5 and 1 <= abs(q.x) < 2.5:
        return glo(4 if abs(q.x) < 2 and q.y > 18.5 else 3)
    if q.face == 'north' and 17.5 <= q.y < 20 and .5 <= abs(q.x) < 3: return (16, 34, 52)
    return VOID
C('head', 'face', (-3.25, 16.5, -2.75), (3.25, 21, 2.5), face)
# ---- 殻: 段になった渦巻き。側面に放射状の継ぎ目と渦
CY, CZ = 21.25, 4.25
def shellp(q):
    base = rock(.05, .16, lift=.2)
    if q.face in ('east', 'west'):
        dy, dz = q.y - CY, q.z - CZ; r = math.hypot(dy, dz); a = math.degrees(math.atan2(dy, dz)) + r * 3
        if r > 2.4 and abs((a + 18) % 45 - 22.5) * math.pi / 180 * r < .3: return ramp(OS, .1)
        c = ramp(OS, 1.4 + .9 * ((int((a + 40.5 + 360) // 45)) % 2) + (rnd(q.i // 2, q.j // 2, q.n) - .5) * 1.1)
        return c if noise(q, 2.6, 6) > .16 else base(q)
    return base(q)
for n, w, y0, y1, z0, z1 in [('brim', 5, 19.75, 22.75, -4.25, 12), ('b', 4.6, 22.75, 24.5, -3.25, 11.25), ('c', 4.2, 24.5, 26.25, -2, 10.25), ('d', 3.7, 26.25, 28, -.25, 8.5), ('e', 4.7, 16.75, 19.75, 2.5, 12), ('f', 4.2, 14.5, 16.75, 4, 10.75)]: C('shell', 'shell_' + n, (-w, y0, z0), (w, y1, z1), shellp)
S('shell', 'shell_cheek', (3.25, 17.25, -3.75), (4.9, 19.75, 2.5), rock(.05, .08, lift=.1)); C('shell', 'shell_back', (-3.5, 18.5, 11.5), (3.5, 23.5, 13), shellp)
def hub(q):
    if q.face in ('east', 'west') and spiral(q, (q.w - 7) // 2, (q.h - 7) // 2, True): return ramp(OS, .1)
    return rock(0, .05, lift=.3)(q)
S('shell', 'shell_hub', (4.6, 19.25, 2.25), (5.5, 23.25, 6.25), hub)
for k, p in enumerate([((2.6, 23.75, -3.25), 'n', 1.5), ((-1.9, 25.25, -2), 'n', 1.5), ((-1.5, 28, 3), 'u', 1.5), ((4.6, 24, 1), 'e', 1.5), ((4.7, 18.5, 8), 'e', 1.5), ((-4.2, 25.5, 4), 'w', 1.5), ((-5, 21, 9.5), 'w', 2), ((-4.6, 23.5, 0), 'w', 1.5)]): barn(M, 'shell', f'barnacle_{k + 1}', *[p[0], p[2], p[1]])

# ---- 腕: 肩当て・暗い上腕
S('right_arm', 'shoulder', (3.75, 12.75, -2.25), (7.5, 16.5, 2.25), rock(.05, .1, lift=.3)); S('right_arm', 'shoulder_low', (3.5, 12, -2.5), (7.75, 13.25, 2.5), rock(.02, 0, lift=.6)); S('right_arm', 'upper', (4.5, 8.5, -1.25), (7, 13, 1.25), dark)
coral(M, 'right_arm', 'coral_r', (5.75, 14.75, -2), (.2, .9, -1.2), .75, 'Y', CO, 20); coral(M, 'left_arm', 'coral_l', (-5.5, 15.75, -.5), (.1, 1, -.35), .75, 'Y', CO, 90)
# ---- 右: 前腕とはさみ (腕のローカル: -Y が先、-Z が上)
C('right_arm', 'fore', (3.75, 5.25, -2.5), (7.75, 10, 2.25), rock(.05, .08, .3, .1, py=(5, 9))); C('right_arm', 'fore_cuff', (3.5, 5, -2.75), (8, 6.25, 2.5), rock(0, .1, .45, .3))
ice = lambda a, b: water(.7, 3.3, 'y', a, b, k=2.2)
C('right_arm', 'claw_base', (4, 1.5, -2.75), (7.5, 5.5, 2.25), ice(8, -5)); C('right_arm', 'jaw_top', (4.25, -3.5, -4), (7.25, 2, -1), ice(5, -6)); C('right_arm', 'jaw_top_tip', (4.5, -5.75, -3.5), (7, -3.25, -.5), ice(3, -7)); C('right_arm', 'jaw_hook', (4.75, -6.5, -1.75), (6.75, -4.5, .5), ice(2, -7))
for k, (y, z, h) in enumerate([(-1.75, 0, .75)]): C('right_arm', f'tooth_{k + 1}', (5.25, y - .5, -1.25), (6.25, y + .5, -.25), ice(3, -4))
for k, (y, h) in enumerate([(3.5, 3.5), (2.5, 1.75), (-.75, 3), (-1.75, 1.75)]): C('right_arm', f'spike_{k + 1}', (5.25, y - .5, -2.5 - h - (y < 2)), (6.25, y + .5, -2.5 - (y < 2)), ice(5, -3) if k % 2 else water(1.5, 4, 'z', -2, -5.5, k=2))
C('claw', 'jaw_low', (4.75, -2, 1.25), (6.75, 3.75, 3.25), ice(6, -4)); C('claw', 'jaw_low_tip', (5, -4.25, 1), (6.5, -1.75, 2.5), ice(4, -5)); C('claw', 'tooth_3', (5.25, -1.25, .5), (6.25, -.25, 1.5), ice(3, -3))
# ---- 左: 前腕と二枚貝の盾
C('left_arm', 'fore_l', (-7.25, 5.75, -1.75), (-4.25, 10, 1.75), stone_); C('left_arm', 'fist_l', (-6.75, 4.25, -1.25), (-4.75, 6, 1.25), dark)
child(M, 'shield', 'left_arm', (-5.75, 6, 0), rot((-6, 16, 4))); O = np.array([-5.75, 6, 0.])
def rib(k):
    def f(q):
        if q.face in ('north', 'south'):
            if q.j == 0 or q.j == q.h - 1: return ramp(SC, 2.6 + (rnd(q.i, q.n) - .5))
            if q.i == q.w - 1 and k < 6 or q.i == 0 and k < 0: return ramp(SC, .3 + .5 * rnd(q.i, q.j // 2))
            v = 1.6 + (rnd(q.i // 2, q.j // 3, q.n, F(q)) - .5) * 1.5 + .6 * (1 - q.j / q.h); c = ramp(SC, v); return mix(c, (92, 142, 136), .4) if noise(q, 3, 5) < .42 else c
        return ramp(SC, 1.3 + rnd(q.i, q.j, q.n))
    return f
for k, (x0, x1, y0, y1, z) in enumerate([(-1.5, 1.5, -6.5, 6.5, -1.25), (1.5, 3.75, -5.75, 6, -1), (-3.75, -1.5, -5.75, 6, -1.05), (3.75, 5.5, -4, 5, -.6), (-5.5, -3.75, -4, 5, -.65), (5.5, 6.75, -1.75, 3.5, -.2), (-6.75, -5.5, -1.75, 3.5, -.25)]): C('shield', f'shield_{k + 1}', O + (x0, y0 + .5, -2.5 + z), O + (x1, y1 + .5, -1.25 + z * .3), rib(k))
C('shield', 'shield_hinge', O + (-2.5, -7, -2.75), O + (2.5, -5.25, -1.5), rock(0, 0, lift=.8, cs=SC)); C('shield', 'shield_grip', O + (-1, -1, -1.75), O + (1, 1, .25), dark)
for k, (x, y, z, s) in enumerate([(2.6, 3.4, -3.5, 1), (.2, 4.6, -3.75, 1), (-2.6, 4.4, -3.55, 1.25), (2, 1, -3.5, 1), (-2.4, .6, -3.55, 1.5), (1, -2.2, -3.75, 1.5), (-4.6, 2, -3.15, 1)]): C('shield', f'pearl_{k + 1}', O + (x - s / 2, y - s / 2, z - .4), O + (x + s / 2, y + s / 2, z + .5), lambda q: glo(4 if q.i == 0 and q.j == 0 else 2.6 - .4 * q.j))

# ---- 脚: 6本。ひざが持ち上がり、すねが下りる
for s, n in ((1, 'right'), (-1, 'left')):
    for k, (z, yaw) in enumerate([(-2, 38), (0, 2), (2, -36)]):
        b = f'{n}_leg_{"abc"[k]}'; h = (3.25 * s, 8, z); bone(b, 'root', h, (0, yaw * s, 0)); P = rock(.03, .1 if k == 0 else 0, lift=-.35)
        X = lambda a, z_: tuple(sorted((s * a, s * z_))); hx = 3.25; kn = (hx + 5.4, 10.7)
        x = X(hx - .5, hx + 5.6); M.C(b, f'thigh_{n}_{k}', (x[0], 6.9, z - 1.2), (x[1], 9.1, z + 1.2), P, (0, 0, 26 * s), h)
        bone(b + '_shin', b, (kn[0] * s, kn[1], z), (0, 0, 9 * s)); x = X(kn[0] - 1.1, kn[0] + 1.15); L = kn[1] / math.cos(math.radians(9)); M.C(b + '_shin', f'shin_{n}_{k}', (x[0], kn[1] - L + 3, z - 1.25), (x[1], kn[1] + .4, z + 1.25), rock(.04, .2, lift=-.1)); x = X(kn[0] - .75, kn[0] + .75); M.C(b + '_shin', f'tip_{n}_{k}', (x[0], kn[1] - L + .12, z - .85), (x[1], kn[1] - L + 3.25, z + .85), rock(0, 0, lift=-.5))
if __name__ == '__main__':
    A = []
    try: import ocean_small; A = ocean_small.soldier(M)
    except ImportError: pass
    settle(M).save(HERE + '/ocean_soldier', A)
