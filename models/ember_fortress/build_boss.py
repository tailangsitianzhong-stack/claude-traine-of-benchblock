#!/usr/bin/env python3
"""ボス ember_forge_master: 砦の塔を両肩に載せた鍛冶の王。鎖を巻いた赤熱の大槌と、左手の熾火。1ユニット = 1ドット。"""
import ember
from ember import *
ember.BIG = True
M = Model('ember_forge_master', 256, 1, EMBER_SHADE, uvh=512); C, S, bone = M.C, M.S, M.bone; M.pad = 1
HIP, KN, SH, EL = (8, 39, 0), (10, 24, -1), (20, 63, 0), (23, 47, 1)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 41, 0)); bone('chest', 'body', (0, 46, 0)); bone('head', 'chest', (0, 67, -2)); bone('flame_head', 'head', (0, 85, -2))
for s, n, a, f in ((1, 'right', (6, 0, 12), (24, 0, -8)), (-1, 'left', (-4, 0, -17), (62, 0, -16))):
    bone(f'{n}_arm', 'chest', (SH[0] * s, *SH[1:]), a); bone(f'{n}_forearm', f'{n}_arm', (EL[0] * s, *EL[1:]), f)
    bone(f'{n}_leg', 'root', (HIP[0] * s, *HIP[1:]), (0, 0, 9 * s)); bone(f'{n}_shin', f'{n}_leg', (KN[0] * s, *KN[1:]), (0, 0, -9 * s)); bone(f'{n}_foot', f'{n}_shin', (10 * s, 6.5, -1)); bone(f'cloth_{n}', 'body', (11 * s, 40, 0), (0, 0, 9 * s))
bone('cloth_front', 'body', (0, 38, -9), (4, 0, 0)); bone('cape', 'chest', (0, 65, 9), (-14, 0, 0)); bone('cape_low', 'cape', (0, 38, 10), (-12, 0, 0))
plate, bright, low = iron(.3, '', .1), iron(.05, '', .6), iron(.15, '', -.9)
mail = lambda q: ramp(IR, .35 + 1.0 * ((q.i // 2 + q.j // 2) % 2) + .5 * (rnd(q.i, q.j, q.n) - .5))
gline = tone(GO, base=1.9)

# ---- 頭: 王冠の兜。格子の面頬
def face(q):
    if q.face == 'north':
        ax, y = abs(q.x), q.y
        if 75 <= y < 78 and 2 <= ax < 7 and y < 75.6 + (ax - 1) * .5 + .9: return glowc(4.9 if 3 <= ax < 6 and y > 76 else 3.2)
        if ax < 3 and y < 73: return glowc(1.2 + 2.6 * rnd(q.i, q.j // 2, 3)) if 68.5 < y < 72 and ax > .6 else (26, 14, 12)
    return VOID
C('head', 'head_core', (-7, 66.5, -8), (7, 80, 6), face)
def visor(q):
    if q.face == 'north' and 68 <= q.y < 73 and int(abs(q.x)) in (4, 6): return VOID if q.y > 71 else glowc(.9)
    return iron(.15, '', .35)(q)
S('head', 'visor', (2.5, 66, -11), (8.5, 74.5, -7.5), visor); S('head', 'helm_side', (7, 66, -7.5), (9, 78, 6), iron(.3, 'c')); C('head', 'helm_back', (-7, 66, 5), (7, 78, 8), iron(.35, '', -.2))
S('head', 'brow', (1.5, 78.2, -11.5), (9.5, 81, -7), iron(.05, '', .5), (0, 0, 7), (5, 78, -9)); C('head', 'helm_band', (-9.5, 79, -10), (9.5, 84, 8), iron(.2, 'm', .3)); C('head', 'nasal', (-1.5, 73, -13), (1.5, 91, -9), bright)
C('head', 'crown_floor', (-7.5, 83, -8), (7.5, 85, 6), lambda q: glowc(2.6 + 1.8 * noise(q, 2.5)) if q.face == 'up' else ramp(IR, 1))
for k, (x, z) in enumerate([(-7.5, -8), (7.5, -8), (-8, -1), (8, -1), (-7.5, 6), (7.5, 6), (0, 6.5), (-4, -9), (4, -9)]): C('head', f'merlon_{k + 1}', (x - 1.5, 84, z - 1.5), (x + 1.5, 89 + (k % 3 == 0) * 1, z + 1.5), bright)
def seg(b, name, p, segs, paint):
    p = np.array(p, float)
    for k, (d, w, L) in enumerate(segs): o = [float(v) for v in p]; S(b, f'{name}_{k + 1}', (o[0] - w / 2, o[1] - 1.5, o[2] - w / 2), (o[0] + w / 2, o[1] + L, o[2] + w / 2), paint(k), aim(d, 0), o); p = p + unitv(d) * L
seg('head', 'horn', (9, 79, -1), [((1, .1, -.1), 8, 6), ((.8, 1, -.1), 6, 7), ((.05, 1, -.05), 5, 7), ((-.35, 1, 0), 3, 6)], lambda k: iron(.45 if k < 2 else .15, '', .1 + .25 * k))
fire(M, 'flame_head', 'fl_head', (0, 85, -2), 13, 13, 4, sparks=3)

# ---- 胸
def chest(q):
    if q.face == 'north' and abs(q.x) < 1 and q.y > 52: return ramp(IR, 2.9)
    return iron(.35, '', .15)(q)
cr = [[(s * a, b) for a, b in l] for s in (1, -1) for l in ([(6, 65), (7.5, 62), (6, 59), (9, 56.5), (8.5, 53), (10.5, 50)], [(9, 56.5), (12, 55)])]
C('chest', 'breast', (-15, 52, -10), (15, 66, 9), veins(chest, cr, .55)); C('chest', 'breast_low', (-13, 47, -9), (13, 52.5, 8), veins(iron(.3, '', -.1), cr, .55)); S('chest', 'pec', (1, 54, -11.5), (13, 62, -9.5), veins(iron(.25, '', .3), cr, .55)); C('body', 'waist', (-10.5, 39, -7), (10.5, 48, 7), mail); C('body', 'plackart', (-7.5, 44.5, -9.25), (7.5, 49, -6), iron(.1, '', .2))
C('chest', 'gorget', (-10, 63, -10.5), (10, 69, 8), lambda q: gline(q) if q.face not in ('up', 'down') and q.j == 0 or q.face == 'up' and min(edge(q)) == 0 else iron(.1, 'm', .3)(q)); C('chest', 'gorget_v', (-5, 59.5, -12.5), (5, 65, -9.5), lambda q: None if q.face in ('north', 'south') and abs(q.x) > (q.y - 58) * .8 + .5 else gline(q) if q.face in ('north', 'south') and abs(q.x) > (q.y - 58) * .8 - 1 else iron(.05, '', .6)(q)); C('head', 'neck', (-6, 64.5, -6), (6, 68, 5), low)
# ---- 帯・前垂れ・草摺り
C('body', 'belt', (-13, 37.5, -9), (13, 43, 9), studs(tone(LE, (3, 2), 1.7), IR, 5))
def buckle(q):
    if q.face == 'north' and 3 <= q.i < q.w - 3 and 3 <= q.j < q.h - 2: return glowc(4.3 - .5 * abs(q.j - q.h / 2) + (rnd(q.i, q.j) - .5) * 1.4) if not (q.j < 5 and abs(q.x) < 2) else iron(0, '', .5)(q)
    return iron(.05, '', .7)(q)
C('body', 'buckle', (-6, 35, -12), (6, 45, -8.5), buckle)
def tab(q):
    if q.face in ('north', 'south'):
        w = 5 if q.y > 26 else 3.5 if q.y > 24 else 1.5
        if abs(q.x) > w: return None
        if abs(q.x) > w - 1 or q.y < 23 or (q.y < 27 and abs(q.x) > 2.5): return gline(q)
    return iron(.15, '', .4)(q)
C('cloth_front', 'tab', (-5, 22, -11), (5, 37, -10), tab); C('cloth_front', 'cloth_front', (-7.5, 8, -9.8), (7.5, 38, -8.8), burnt(cloth(RD, .5), 8, 11, 1, 1, .1))
def tasset(q):
    e, t, b = edge(q)
    if q.face == 'north' and b < 2 or q.face == 'north' and q.i in ((2, 3) if q.j > 6 else (4, 5)) or q.face in ('east',) and b < 2: return gline(q)
    return iron(.25, '', .1)(q)
S('cloth_right', 'tasset', (6.5, 24, -10), (16.5, 38, -7), tasset); S('cloth_right', 'tasset_side', (14, 25, -7), (16.5, 38, 8), tasset); C('body', 'cloth_back', (-8, 18, 7), (8, 38, 8), burnt(cloth(RD, 0), 18, 9, 1, 2, .1))

# ---- 脚
S('right_leg', 'thigh', (3, 23, -5.5), (13.5, 39, 5.5), mail); S('right_leg', 'cuisse', (3.5, 25, -7), (13.5, 33, -5), iron(.15, '', -.1))
def knee(q): return ramp(RU, 1.4) if q.face == 'north' and min(edge(q)) == 2 else iron(.2, '', .3)(q)
S('right_shin', 'knee', (3.5, 19, -9.5), (15.5, 30, -4), knee); S('right_shin', 'shin', (4, 5, -7), (16, 22, 6.5), lambda q: glowc(1.2 + 2.4 * rnd(q.i, 3)) if q.face != 'up' and q.y < 9.5 + 3 * rnd(q.i // 1, q.n) and rnd(q.i // 2, q.n, 5) > .72 else iron(.4, '', 0)(q)); S('right_shin', 'cuff', (3, 6, -8), (17, 9.5, 7.5), iron(.1, '', .4))
S('right_foot', 'foot', (2.5, 0, -9), (17.5, 7.5, 7), iron(.3, '', 0)); S('right_foot', 'toe', (3, 0, -14), (17, 6, -8.5), iron(.1, 'c', .4))

# ---- 肩の塔: 上に溶岩の池、前へあふれる
PR = dict(rot=(0, 0, -6), origin=(20, 64, 0))
def tower(q):
    if q.face == 'up': return glowc(2.4 + 2 * noise(q, 3))
    f = drip(iron(.3, '', .1), [(.45, 2.6, 13)], ('north', 'south')); g = drip(iron(.3, '', .1), [(.4, 3.2, 10), (.8, 1.5, 6)], ('east',)); return (g if q.face == 'east' else f)(q)
S('right_arm', 'tower', (17, 60, -8.5), (32, 74, 8.5), tower, **PR); S('right_arm', 'tower_base', (15.5, 56.5, -10.5), (34, 61, 10.5), iron(.1, 'm', .3), **PR); S('right_arm', 'tower_skirt', (17.5, 53, -8), (30, 57, 8), iron(.3, '', -.3), **PR)
for k, (x, z) in enumerate([(18, -8), (31.5, -8), (18, 8), (31.5, 8), (32, 0)]): S('right_arm', f'battlement_{k + 1}', (x - 2.5, 70, z - 2), (x + 2, 78.5 if k % 2 else 77, z + 2), iron(.15, '', .5), **PR)
S('right_arm', 'wall', (13, 57, -9.5), (17, 80, 9.5), lambda q: iron(.2, '', .4)(q) if min(edge(q)) < 2 else iron(.4, '', -.5)(q), **PR); S('right_arm', 'boss', (12.5, 56, -13), (19, 63, -10), lambda q: ramp(IR, .3) if q.face == 'north' and min(edge(q)) in (1, 2) and q.i not in (3,) else bright(q), **PR)
S('right_arm', 'upper', (17.5, 46, -5), (27, 58, 5), mail)
# ---- 前腕
def brace(q): return hot(q, 3, .05, .55, 4) or iron(.35, '', .1)(q)
S('right_forearm', 'fore', (17, 33, -6), (29, 47, 7), brace); S('right_forearm', 'fore_top', (16.5, 45, -6.5), (29.5, 48, 7.5), bright); S('right_forearm', 'fore_strap', (16.5, 39, -6.5), (29.5, 42, 7.5), studs(tone(LE, (3, 2), 1.8), GO, 4)); S('right_forearm', 'fore_cuff', (16, 31, -7), (30, 34, 8), iron(.05, 'm', .5))
def guard(q): return gline(q) if q.face not in ('up', 'down') and min(edge(q)) < 2 else iron(.2, '', .2)(q)
S('right_forearm', 'fore_guard', (28.5, 34, -5), (31.5, 47, 6), guard)
for s, n in ((1, 'right'), (-1, 'left')): [spike(M, f'{n}_forearm', f'guard_spike_{n[0]}{k + 1}', (31 * s, y, .5), (s, .5, 0), 4, 5, bright, 2) for k, y in enumerate((44, 38))]
gl = iron(.05, '', -.25)
C('right_forearm', 'hand_r', (18, 23.5, -4.5), (27.5, 31.5, 5), gl); C('right_forearm', 'fingers_r', (17.5, 22.5, -7.5), (28, 28, -3.5), lambda q: ramp(IR, .4) if q.face in ('north', 'down') and q.i % 3 == 2 else gl(q)); C('right_forearm', 'thumb_r', (19, 28, -7.5), (22.5, 32, -3.5), gl)
# 左手: 手のひらを上へ向け、熾火を載せる。前腕のローカルでは -Y が指先、-Z が上
C('left_forearm', 'palm', (-28.5, 22, -1), (-17.5, 31.5, 4), gl)
for k in range(4): x = -28.5 + 2.85 * k; C('left_forearm', f'finger_{k + 1}', (x, 18.5, -1.5), (x + 2.45, 22.5, 3), bright); C('left_forearm', f'finger_{k + 1}t', (x, 17.5, -6), (x + 2.45, 20, -1), bright)
C('left_forearm', 'thumb_l', (-18, 25, -7), (-15, 28.5, 1), bright, (0, 0, -8), (-17, 27, 0)); bone('ember', 'left_forearm', (-23, 26, -6))
C('ember', 'ember_core', (-27.5, 21.5, -10.5), (-18.5, 30.5, -1.5), coal, (12, 25, 20), (-23, 26, -6)); C('ember', 'ember_b', (-26.5, 22.5, -10.5), (-19.5, 29.5, -3.5), coal, (40, -15, 50), (-23, 26, -6))

# ---- 大槌: 柄は +X (外・前へ)、打つ面は下
def world(b):
    ch = []
    while b: ch.append(b); b = M.bones[b]['parent']
    R, t = np.eye(3), np.zeros(3)
    for n in reversed(ch): o, pa = np.array(M.bones[n]['origin']), M.bones[n]['parent']; t = t + R @ (o - (np.array(M.bones[pa]['origin']) if pa else 0)); R = R @ rot(M.bones[n]['rot'])
    return R, t
H = np.array([23, 26, -3.]); R, t = world('right_forearm'); hand = t + R @ (H - np.array(M.bones['right_forearm']['origin'])); lx = unitv([.66, -.12, -.74]); up = unitv(np.array([0, 1., 0]) - lx * lx[1])
bone('hammer', 'right_forearm', H, euler(R.T @ np.stack([lx, up, np.cross(lx, up)], 1))); print('槌を持つ手', hand.round(1))
def K(name, a, z, paint, r=(0, 0, 0), o=(0, 0, 0), b='hammer', **k): C(b, name, H + a, H + z, paint, r, [float(v) for v in H + o], **k)
haft = lambda q: ramp(WR, (.5 if int(q.x + 90) % 4 == 0 else 1.8) + (.5 if q.j == 0 else 0) + (rnd(q.i // 2, q.j, q.n) - .5) * .6)
K('haft', (-20, -1.5, -1.5), (16, 1.5, 1.5), haft); K('haft_pommel', (-24, -2.5, -2.5), (-19, 2.5, 2.5), iron(.05, '', .5)); K('haft_collar', (12, -3.5, -3.5), (17, 3.5, 3.5), iron(.05, 'c', .4))
body_ = lambda q: hot(q, 2, .05, .5, 5) or ramp([(74, 26, 22), (108, 38, 26), (142, 52, 30), (170, 70, 36)], 1.2 + (noise(q, 4) - .5) * 1.6 + (.7 if edge(q)[0] == 0 else 0))
CX = 24; K('hammer_core', (CX - 7.5, -11, -7.5), (CX + 7.5, 11, 7.5), body_); molten = lava(2, 4.4, 3); band = iron(.1, 'm', .3)
for s, n in ((1, 't'), (-1, 'b')):
    y = sorted((s * 8.5, s * 13)); K(f'hammer_band_{n}', (CX - 8.5, y[0], -8.5), (CX + 8.5, y[1], 8.5), band); y = sorted((s * 13, s * 17)); K(f'hammer_face_{n}', (CX - 8, y[0], -8), (CX + 8, y[1], 8), molten)
def chain(q): k = (q.i + q.n) % 4; return ramp(IR, .4) if k == 3 and q.j != 1 else ramp(IR, 1.1) if k in (1, 2) and q.j == 1 else ramp(IR, 2.9 if q.j == 0 else 1.9)
for k, (y, r) in enumerate([(5, 0), (-6, 0), (0, 24), (0, -24)]): K(f'hammer_chain_{k + 1}', (CX - 8.2 - .15 * k, y - 1.5, -8.2 - .15 * k), (CX + 8.2 + .15 * k, y + 1.5, 8.2 + .15 * k), chain, (0, 0, r), (CX, y, 0))
K('hammer_plug_n', (CX - 2.5, -3, -9.5), (CX + 2.5, 2, -7.5), iron(.4, '', .2)); K('hammer_plug_s', (CX - 2.5, -3, 7.5), (CX + 2.5, 2, 9.5), iron(.4, '', .2)); K('hammer_plug_e', (CX + 7.5, -3, -2.5), (CX + 9.5, 2, 2.5), iron(.4, '', .2))
bone('flame_hammer', 'hammer', H + (CX, 17, 0)); fire(M, 'flame_hammer', 'fl_hammer', tuple(H + (CX, 16.5, 0)), 12, 14, 9, sparks=3)
# ---- 外套
def capep(q): return cloth(RD, .1, 0, 3)(q)
C('cape', 'cape_up', (-18, 38, 9.5), (18, 66, 10.5), burnt(capep, 0, .1, 1, 5, 0, .0)); C('cape_low', 'cape_low', (-23, 7, 9.6), (23, 39, 10.6), burnt(capep, 7, 15, 2, 6, 1, holes=.07))
# ---- 演出
eruption(M, 'fx_burst_a', (0, 50, 0), 4, [(0, 0, 0, 10, 38), (10, 4, 20, 8, 28), (-10, 5, 22, 8, 26), (3, -11, 20, 8, 30), (-6, -9, 24, 6, 20), (14, -6, 34, 6, 17), (-15, -2, 36, 5, 16), (2, 13, 30, 6, 18)])
eruption(M, 'fx_burst_b', (0, 50, 0), 4, [(28 * math.cos(a), 28 * math.sin(a), 30, 5 + 2 * (k % 3 == 0), 13 + 6 * rnd(k, 3)) for k, a in enumerate(np.arange(10) * math.pi / 5 + .2)])
for n in 'rl': eruption(M, 'fx_gate_' + n, (0, 50, 0), 4, [(0, 0, 0, 10, 46), (8, 0, 14, 7, 32), (-8, 2, 15, 7, 34), (1, -8, 18, 7, 24), (0, 9, 18, 6, 26), (12, -7, 34, 5, 14), (-12, -7, 34, 5, 15)])
if __name__ == '__main__':
    import ember_big
    settle(M).save(HERE + '/ember_forge_master', ember_big.boss(M))
