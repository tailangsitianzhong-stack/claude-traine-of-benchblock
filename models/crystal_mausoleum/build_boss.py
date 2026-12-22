#!/usr/bin/env python3
"""ボス mausoleum_crystal_golem: 霊廟の石でできた巨人。胸の門の奥に結晶、結晶の刃の大斧。1ユニット = 1ドット。"""
from crystal import *
M = Model('mausoleum_crystal_golem', 256, 1, dict(north=1.3, east=1.38, west=1.38, south=1.3, up=1.12, down=1.4), uvh=512); C, S, bone = M.C, M.S, M.bone
def X(b, name, p, d, w, L, cs, tip=0, tw=0, sink=2): crystal(M, b, name, p, d, w, L, cs, tip, tw, sink, u=1)
HIP, KN, SH, EL = (8, 38, 0), (10, 24, -1), (20, 63, 0), (22, 47, 0)
M.pad = 1
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 40, 0)); bone('chest', 'body', (0, 44, 0)); bone('head', 'chest', (0, 66, -3)); bone('crown', 'head', (0, 83, -4))
for s, n, ax, fx in ((1, 'right', 8, 22), (-1, 'left', -3, 9)):
    bone(f'{n}_arm', 'chest', (SH[0] * s, *SH[1:]), (ax, 0, 10 * s)); bone(f'{n}_forearm', f'{n}_arm', (EL[0] * s, *EL[1:]), (fx, 0, -6 * s))
    bone(f'{n}_leg', 'root', (HIP[0] * s, *HIP[1:]), (0, 0, 9 * s)); bone(f'{n}_shin', f'{n}_leg', (KN[0] * s, *KN[1:]), (0, 0, -9 * s))
    bone(f'{n}_foot', f'{n}_shin', (10 * s, 6.5, -1)); bone(f'cloth_{n}', 'body', (13 * s, 36, 0), (0, 0, 14 * s))
bone('cloth_front', 'body', (0, 35, -10), (5, 0, 0)); bone('cloth_back', 'body', (0, 35, 9), (-7, 0, 0))
B, slab = brick(.2), stone(moss=.14, lift=.6)

# ---- 頭
def face(q):
    if q.face == 'north' and 75 <= q.y < 78 and 2 <= abs(q.x) < 6: return lit((190, 255, 246) if 3 <= abs(q.x) < 5 and q.y > 76 else (70, 224, 212))
    if q.face == 'north' and 74 <= q.y < 79 and 1 <= abs(q.x) < 7: return (20, 58, 64)
    if q.face == 'north' and q.y < 74: return ramp(ST, .15 + .5 * (int(abs(q.x)) % 2 == 0))
    return ramp(ST, .1)
C('head', 'head_core', (-7, 67.2, -10), (7, 82.2, 5), face)
S('head', 'head_side', (6, 67, -9), (9, 81, 6), stone(moss=.15)); C('head', 'head_back', (-6, 67, 5), (6, 81, 7), stone(moss=.2))
S('head', 'cheek', (2.5, 67, -13), (9.5, 73, -8), stone(lift=.6), inflate=.05); S('head', 'cheek_step', (6.5, 73, -12), (9.5, 76, -8), stone(lift=.35))
C('head', 'nose', (-1.5, 73, -13), (1.5, 87, -9), stone(lift=.75))
C('head', 'dome', (-8, 81, -11), (8, 86, 6), brick(.15, 5, 8, .1)); C('head', 'brow', (-9.5, 79, -12), (9.5, 82, 7.5), slab, inflate=.05)
for k, (x, z, d, w, L, cs) in enumerate([(0, -5, (.02, 1, -.05), 6, 9, PU), (5, -5, (.4, 1, -.05), 5, 6, PU), (-5.2, -4, (-.4, 1, 0), 5, 5, PU), (2.8, -9, (.15, 1, -.25), 3, 3, CY), (-3, -8.5, (-.2, 1, -.3), 4, 4, CY), (1.5, 1, (.1, 1, .35), 5, 6, CY), (-4, 2, (-.3, 1, .4), 4, 5, PU)]):
    X('crown', f'cr_head_{k + 1}', (x, 86, z), d, w, L, cs, 0, 12 * k)

# ---- 胸: 門の形の彫り。奥は暗く、結晶が詰まる
meander = lambda q: q.face == 'north' and (spiral(q, 1, 3, True) or spiral(q, q.w - 8, 3, True, True))
def chest(q):
    if q.face == 'north' and abs(q.x) < 9 and q.y < 61: return VOID
    return ramp(ST, .5) if meander(q) else brick(.22, 5, 10)(q)
C('chest', 'chest', (-16, 45, -10), (16, 65, 10), chest)
C('body', 'waist', (-10, 38, -7), (10, 46, 7), brick(0, 3, 30, -1.1))
C('head', 'neck', (-6, 63.5, -7), (6, 68, 4), stone(lift=-1.4)); C('chest', 'collar', (-9, 64, -9), (9, 67, 8), stone(moss=.3, lift=-.2))
S('chest', 'gate_pillar', (8.5, 43, -14), (12.5, 54, -9), lambda q: ramp(ST, 1.1 if q.face == 'north' and q.i == q.w // 2 else 2.7 + (rnd(q.i, q.j // 3, q.n) - .5)))
S('chest', 'gate_impost', (8, 54, -14.5), (13.5, 56, -9), slab)
S('chest', 'gate_arch_a', (8, 56, -14), (12, 59, -9), slab); S('chest', 'gate_arch_b', (6, 58.5, -13.75), (10, 62, -9), slab); S('chest', 'gate_arch_c', (2.5, 61, -14), (7.5, 64.5, -9), slab)
C('chest', 'gate_keystone', (-3, 60.5, -15), (3, 67, -9), lambda q: ramp(ST, .7) if q.face == 'north' and 1 <= q.i < 5 and 1 <= q.j < 5 and not (2 <= q.i < 4 and 2 <= q.j < 4) else stone(lift=.6)(q))
bone('heart', 'chest', (0, 52, -10))
for k, (x, y, z, w, r, cs) in enumerate([(1, 52.5, -11.5, 6, (18, 28, 12), CY), (-3.5, 58, -11, 5, (15, 30, -10), PU), (-3.5, 47.5, -11.5, 5, (20, 25, -10), PU), (5.8, 48, -11, 5, (10, -25, 18), PU), (-6, 52.5, -10.8, 3, (0, 20, 15), CY), (5, 57.5, -10.6, 3, (25, 10, 20), MX), (1.5, 46, -11, 2, (10, 45, 0), CY)]):
    C('heart', f'heart_{k + 1}', (x - w / 2, y - w / 2, z - w / 2), (x + w / 2, y + w / 2, z + w / 2), shine(cs, 'y', y - w / 2, y + w / 2, k, 1, 3.4), r, (x, y, z))
C('heart', 'heart_glow', (-9, 45.5, -10.25), (9, 61.5, -9.75), lambda q: lit(mix((22, 34, 66), (74, 96, 204), max(0, 1 - math.hypot(q.x, (q.y - 52) * .9) / 11) + .35 * (rnd(q.i // 2, q.j // 2, 6) - .5))) if q.face == 'north' else None)

# ---- 帯と布
def belt(q):
    if q.face in ('north', 'south') and any(spiral(q, i, 1) for i in (1, 7, q.w - 12, q.w - 6)): return ramp(ST, .5)
    return stone(moss=.1, lift=.55)(q)
C('body', 'belt', (-15, 34, -10.5), (15, 41, 10.5), belt)
C('body', 'belt_buckle', (-6, 33, -13), (6, 42, -10), lambda q: ramp(ST, .5) if q.face == 'north' and (min(edge(q)) == 1 or q.j in (3, 5) and q.i in (4, 7) or q.j == 6 and 4 < q.i < 7) else stone(lift=.5)(q))
def cloth(q):
    v = 1.7 + (rnd((q.x + 60) // 2 if q.face in ('north', 'south') else (q.z + 60) // 2, 7) - .5) * 1.8 + (rnd(q.i, q.j // 4, q.n) - .5) * .6 - (.4 if q.y < 14 else 0); return ramp(PL, v)
C('cloth_front', 'cloth_front', (-6.5, 8, -10.5), (6.5, 35, -9.5), tatter(cloth, 8, 8, 1, 1)); C('cloth_front', 'cloth_front_b', (-4, 6, -11.6), (4, 34, -10.6), tatter(cloth, 6, 9, 1, 6))
S('cloth_right', 'cloth_side', (13, 9, -8), (14, 36, 8), tatter(cloth, 9, 12, 1, 2)); S('cloth_right', 'cloth_side_front', (9, 13, -10), (14, 36, -9), tatter(cloth, 13, 12, 1, 3))
C('cloth_back', 'cloth_back', (-13, 8, 9), (13, 35, 10), tatter(cloth, 8, 10, 1, 4))
X('cloth_front', 'cr_belt_a', (1.5, 33, -11.5), (0, -1, 0), 3, 9, MX, 0, 0, 1); X('cloth_front', 'cr_belt_b', (-1.5, 33, -11.3), (0, -1, 0), 3, 5, CY, 0, 0, 1); X('cloth_front', 'cr_belt_c', (4, 33, -11.2), (0, -1, 0), 2, 4, MX, 0, 0, 1)

# ---- 脚
S('right_leg', 'thigh', (3, 23, -6), (14, 38, 6), brick(.28, 6, 9)); S('right_leg', 'knee_joint', (5, 21, -5), (15, 26, 5), stone(lift=-1.2))
S('right_shin', 'shin', (3.5, 6, -7), (16.5, 23, 6), brick(.24, 6, 9)); S('right_foot', 'foot', (2.5, 0, -11), (17.5, 7, 7), brick(.08, 7, 5, .1))
for s, b in ((1, 'right_shin'), (-1, 'left_shin')):
    n = 'rl'[s < 0]; X(b, f'cr_knee_{n}1', (12 * s, 17, -7.5), (.12 * s, 1, -.28), 5, 9, MX, 0, 0, 1); X(b, f'cr_knee_{n}2', (7 * s, 17, -7.5), (-.15 * s, 1, -.35), 4, 5, PU, 0, 0, 1)

# ---- 肩と腕
S('right_arm', 'pauldron', (15, 57, -9), (28, 72, 9), lambda q: ramp(ST, .5) if q.face == 'north' and spiral(q, 3, 3, True) or q.face == 'east' and spiral(q, 6, 3, True) else brick(.2, 5, 8, .1)(q), (0, 0, -7), (20, 64, 0))
S('right_arm', 'pauldron_inner', (13, 58, -10), (16, 75, 10), slab, (0, 0, -7), (20, 64, 0)); S('right_arm', 'pauldron_rim', (14, 54, -10), (30.5, 58, 10), slab, (0, 0, -7), (20, 64, 0))
S('right_arm', 'arm_upper', (17, 45, -5.5), (27, 57, 5.5), brick(.25, 6, 7, -.15)); S('right_forearm', 'forearm', (15.5, 32, -7), (28.5, 46, 7), brick(.22, 5, 8))
S('right_forearm', 'arm_band', (14.5, 28.5, -8), (29.5, 32.5, 8), slab)
fist = stone(moss=.12, lift=-.05)
C('left_forearm', 'hand_l', (-27.5, 18, -6), (-16.5, 28.5, 6), brick(.12, 11, 4, -.1)); C('left_forearm', 'thumb_l', (-18, 19, -9), (-14, 27, -4), fist, (0, 0, 6), (-16, 27, -6))
C('right_forearm', 'hand_r', (16.5, 19, -5), (27.5, 28.5, 6), brick(.12, 11, 4, -.1)); C('right_forearm', 'fingers_r', (16, 18, -8), (28, 23, -4), brick(.05, 5, 3, .1)); C('right_forearm', 'thumb_r', (18, 24, -8.5), (22, 30, -4), fist)
for k, (b, p, d, w, L, cs) in enumerate([
        ('right_arm', (20, 72, 0), (.1, 1, 0), 7, 8, PU), ('right_arm', (24.5, 71, 3), (.45, 1, .3), 4, 5, CY), ('right_arm', (28, 67, -3), (1, .5, -.2), 5, 5, CY), ('right_arm', (23, 64, -9), (.2, .1, -1), 5, 3, CY), ('right_arm', (24, 70, 7), (.3, .6, 1), 5, 6, PU),
        ('right_forearm', (28.5, 43, -1), (1, .8, -.1), 5, 5, PU), ('right_forearm', (28.5, 37, 1), (1, .2, .1), 4, 3, CY), ('right_forearm', (21, 38, -7), (-.1, .1, -1), 4, 3, PU),
        ('left_arm', (-20, 72, -1), (.05, 1, 0), 6, 9, PU), ('left_arm', (-16.5, 72, -5), (.1, 1, -.15), 4, 5, CY), ('left_arm', (-28, 66, -1), (-1, .6, -.1), 5, 9, CY), ('left_arm', (-28.5, 61, -2), (-1, .1, -.2), 5, 4, PU),
        ('left_forearm', (-28.5, 43, -1), (-1, .8, -.1), 6, 5, PU), ('left_forearm', (-28.5, 38, -4), (-1, .1, -.4), 4, 3, CY), ('left_forearm', (-28.5, 35, 0), (-1, 0, 0), 4, 4, CY), ('left_forearm', (-20, 37, -7), (.1, .1, -1), 4, 3, PU),
        ('chest', (13.5, 63.5, -9), (.15, 1, -.45), 5, 4, PU), ('chest', (-13, 60.5, -10), (-.1, 1, -.35), 5, 8, MX), ('chest', (-11.5, 59, -12), (.1, .3, -1), 4, 3, CY),
        ('chest', (-11, 64, 8), (-.35, 1, .3), 6, 17, CY), ('chest', (-7, 64, 9), (.05, 1, .45), 6, 10, PU), ('chest', (-14, 63, 7), (-.8, 1, .3), 5, 8, PU), ('chest', (9, 62, 10), (.3, .7, 1), 6, 9, PU), ('chest', (3, 57, 10), (0, .4, 1), 5, 6, CY), ('chest', (-4, 52, 10), (-.2, .2, 1), 5, 4, PU), ('chest', (10, 53, 10), (.4, .1, 1), 4, 5, MX)]):
    X(b, f'cr_{k + 1:02d}', p, d, w, L, cs, 0, 17 * k)

# ---- 斧: 柄は +X (外・前へ)、刃は下。右手に握る
def world(b):
    ch = []
    while b: ch.append(b); b = M.bones[b]['parent']
    R, t = np.eye(3), np.zeros(3)
    for n in reversed(ch): o, pa = np.array(M.bones[n]['origin']), M.bones[n]['parent']; t = t + R @ (o - (np.array(M.bones[pa]['origin']) if pa else 0)); R = R @ rot(M.bones[n]['rot'])
    return R, t
H = np.array([22, 22.5, -3.]); R, t = world('right_forearm'); hand = t + R @ (H - np.array(M.bones['right_forearm']['origin']))
lx = np.array([.62, -.06, -.78]); lx /= np.linalg.norm(lx); up = np.array([0, 1., 0]) - lx * lx[1]; up /= np.linalg.norm(up)
W = np.stack([lx, up, np.cross(lx, up)], 1); bone('axe', 'right_forearm', H, euler(R.T @ W)); print('斧を持つ手', hand.round(1))
def K(name, x0, x1, y0, y1, th, paint, **k): C('axe', name, H + (x0, y0, -th / 2), H + (x1, y1, th / 2), paint, **k)
haft = lambda q: ramp([(40, 30, 28), (62, 47, 42), (84, 66, 56)], (.3 if int(q.x) % 4 == 0 else 1.2) + (.5 if q.j == 0 else 0) + (rnd(q.i // 2, q.j, q.n) - .5) * .6)
iron = lambda l=0: stone(lift=-.25 + l)
K('axe_haft', -20, 19, -1.5, 1.5, 3, haft); K('axe_pommel', -23, -20, -2, 2, 4, iron(.4))
K('axe_collar', 18, 23, -3, 3, 7, iron(.3)); K('axe_head', 22, 36, -4, 5, 8, lambda q: ramp(ST, .5) if q.face in ('north', 'south') and min(edge(q)) == 2 else iron(.3)(q)); K('axe_butt', 36, 41, -3, 3, 6, iron(.1))
K('axe_neck_a', 24, 34, -8, -4, 6, iron()); K('axe_neck_b', 22, 36, -12, -8, 5, lambda q: ramp(ST, .5) if q.face in ('north', 'south') and spiral(q, 5, 0) else iron()(q)); K('axe_neck_c', 25, 33, -15, -12, 4.5, iron(-.1), inflate=-.04)
for k in range(15):
    dx = 2 * k - 14; x = 29 + dx; y1 = round(-13 + .034 * dx * dx); y0 = round(-21.5 + .043 * dx * dx); n = f'axe_blade_{k + 1:02d}'
    def blade(q, y0=y0, y1=y1, dx=dx):
        y = q.y - H[1]; d = (y - y0) / (y1 - y0); tipk = max(0, abs(dx) - 9) / 5
        if d < .34 and tipk < .8: return lit(ramp(CY, 3.3 - 4 * d + 1.1 * (rnd(q.i, q.j, dx + 20) - .5)))
        return lit(ramp(PU, .4 + 2.6 * tipk + (.5 if d > .8 else 0) + 1.5 * (rnd((q.x + 90) // 2, (q.y + 90) // 2, 8) - .5)))
    K(n, x - 1, x + 1, y0, y1, 3 if k % 2 else 3.04, blade)
for k, (x, h) in enumerate([(33, 7), (30, 10.0), (27, 13), (24, 16)]): K(f'axe_spike_{k + 1}', x - 1.5, x + 1.5, 4, 4 + h - 2, 5 - .04 * k, shine(MX, 'y', H[1] + 18, H[1] + 2, k, -.2, 3.6))
# ---- 演出: 地面から突き出す結晶。胸の中に小さく隠しておき、動きの中で K 倍に広げる
burst(M, 'fx_burst_a', (0, 46, 0), 4, [(0, 0, 0, 0, 9, 40), (9, 4, 20, 0, 8, 28), (-9, 5, 22, 1, 7, 26), (3, -10, 20, 1, 8, 30), (-6, -8, 24, 0, 6, 20), (13, -6, 34, 1, 5, 17), (-14, -2, 36, 0, 5, 16), (2, 12, 30, 1, 6, 18)])
burst(M, 'fx_burst_b', (0, 46, 0), 4, [(27 * math.cos(a), 27 * math.sin(a), 30, k % 2, 5 + 2 * (k % 3 == 0), 14 + 6 * rnd(k, 3)) for k, a in enumerate(np.arange(10) * math.pi / 5 + .2)])
for n in 'rl': burst(M, 'fx_gate_' + n, (0, 46, 0), 4, [(0, 0, 0, 1, 9, 46), (8, 0, 14, 0, 7, 32), (-8, 2, 15, 0, 7, 34), (1, -8, 18, 1, 6, 24), (0, 9, 18, 0, 6, 26), (12, -7, 34, 1, 4, 14), (-12, -7, 34, 0, 4, 15)])
if __name__ == '__main__':
    import anim_big
    M.save(HERE + '/mausoleum_crystal_golem', anim_big.boss(M))
