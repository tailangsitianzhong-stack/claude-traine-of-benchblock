#!/usr/bin/env python3
"""ボス shiden_knight_lord: 紫晶の角と肩を持つ、鎖を巻いた黒鉄の騎士。右手に星球 (フレイル型のモーニングスター)。1ユニット = 1ドット。
武器: 柄は下寄りを握り、鎖は柄の「先端」の口金から出て鉄球につながる。鎖は chain_1 → chain_7 → ball の順につながったボーン。"""
from shiden import *
ember.BIG = True
M = Model('shiden_knight_lord', 256, 2, SHADE_, uvh=512); bone = M.bone; M.pad = 1
def C(*a, **k): M.C(*a, **{'dens': 1, **k})
def S(*a, **k): M.S(*a, **{'dens': 1, **k})
def X(b, n, p, d, w, L, tip=None, tw=20, sink=1): cryst(M, b, n, p, d, w, L, tip, tw, sink, dens=1)
GO, LE, IR, RD, DK, LV = ember.GO, ember.LE, ember.IR, ember.RD, ember.DK, ember.LV; VOID = ember.VOID
HIP, KN, SH, EL = (8, 38, 0), (10, 23, -1), (19, 62, 0), (22.5, 46.5, 1)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 40, 0)); bone('chest', 'body', (0, 46, 0)); bone('head', 'chest', (0, 67, -2)); bone('core', 'chest', (0, 57, -13))
for s, n, a, f in ((1, 'right', (6, 0, 20), (64, 0, -14)), (-1, 'left', (2, 0, -14), (22, 0, 8))):
    bone(f'{n}_arm', 'chest', (SH[0] * s, *SH[1:]), a); bone(f'{n}_pauldron', 'chest', (SH[0] * s, *SH[1:]), a); bone(f'{n}_forearm', f'{n}_arm', (EL[0] * s, *EL[1:]), f)
    bone(f'{n}_leg', 'root', (HIP[0] * s, *HIP[1:]), (0, 0, 9 * s)); bone(f'{n}_shin', f'{n}_leg', (KN[0] * s, *KN[1:]), (0, 0, -9 * s)); bone(f'{n}_foot', f'{n}_shin', (10 * s, 6.5, -1)); bone(f'cloth_{n}', 'body', (10.5 * s, 39, 0), (0, 0, 8 * s))
bone('cloth_front', 'body', (0, 38, -9), (4, 0, 0)); bone('cape', 'chest', (0, 65, 9), (-11, 0, 0)); bone('cape_low', 'cape', (0, 38, 10), (-11, 0, 0))
steel, hi, low = iron(.25, '', .05), iron(.05, '', .7), iron(.15, '', -.9); gold_ = tone(GO, (2, 2), 1.9); fr = framed(iron(.3, '', .1), wide=2)
mail = lambda q: ramp(DK, .4 + 1.5 * ((q.i // 2 + q.j // 2) % 2) + .5 * (rnd(q.i, q.j, q.n) - .5))
# ---- 兜
def face(q):
    if q.face == 'north' and 1.5 <= abs(q.x) < 6:
        lo = 73.2 + (abs(q.x) - 1.5) * .3
        if lo <= q.y < lo + 2: return glowc(5 if abs(q.x) < 4.75 else 3.6)
    return VOID if q.face == 'north' else steel(q)
C('head', 'head_core', (-6.5, 66, -7), (6.5, 80, 6), face, dens=2)
def cheek(q): return gold_(q) if q.face == 'north' and (abs(q.x) < 3.25 or q.y > 71) or q.face in ('east', 'west') and q.y > 71 else iron(.15, '', .3)(q)
S('head', 'cheek', (2, 65, -9.5), (7.5, 72.5, -6.5), cheek, dens=2); S('head', 'helm_side', (6.25, 65, -6.5), (8.25, 78, 6.5), iron(.2, 'c', .1)); C('head', 'helm_back', (-6.25, 65, 5.5), (6.25, 78, 8), steel); S('head', 'temple', (6, 72, -9.25), (8.5, 78, -6), gold_, dens=2)
C('head', 'brow', (-8.75, 76.5, -9.75), (8.75, 79.5, 8.25), gold_, dens=2); C('head', 'dome', (-7.5, 79, -8), (7.5, 83.5, 7), iron(.25, '', .1)); C('head', 'dome_top', (-5.75, 83.5, -6), (5.75, 85.5, 5.5), iron(.25, '', .3)); S('head', 'dome_rib', (4, 79.5, -8.75), (5.25, 84.5, 7.5), low)
C('head', 'crest', (-2.25, 78.5, -10.5), (2.25, 87, 6.5), gold_, dens=2)
def diam(rx, ry, cx=0, cy=0, wide=.26, sig=None, back=None):
    """菱形に切り抜いた金枠の宝石"""
    def f(q):
        x, y = q.x - cx, q.y - cy; k = abs(x) / rx + abs(y) / ry
        if q.face not in ('north', 'south') or k > 1: return None
        if k > 1 - wide or q.face == 'south': return gold_(q)
        if sig and sig(x, y): return glowc(5)
        return ramp(LV, .4 + rnd(q.i // 2, q.j // 2)) if sig and back is None else glowc(4.7 - 3 * k / (1 - wide) + (.6 if x > 0 and y > 0 else -.5 if x < 0 and y < 0 else 0))
    f.cut = True; return f
C('head', 'brow_gem', (-3, 75.5, -12), (3, 83.5, -10.5), diam(3, 4, 0, 79.5, .3), dens=2)
def horn(b, p, segs):
    p = np.array(p, float)
    for k, (d, w, L) in enumerate(segs):
        o = [float(v) for v in p]; v0 = .2 + 3.6 * k / len(segs)
        S(b, f'horn_{k + 1}', (o[0] - w / 2, o[1] - 1.2, o[2] - w / 2), (o[0] + w / 2, o[1] + L, o[2] + w / 2), (lambda v0, y, L: lambda q: glowc(v0 + .9 * (q.y - y) / L + (rnd(q.i, q.j // 2, q.n) - .5) * .8 + (.5 if edge(q)[0] == 0 else 0)) if v0 > .3 else iron(.8, '', -.2)(q))(v0, o[1], L), aim(d, 0), o); p = p + unitv(d) * L
horn('head', (7.5, 78, -1), [((1, .15, -.05), 7, 5), ((1, .75, -.05), 6, 5.5), ((.25, 1, 0), 6, 6), ((-.35, 1, 0), 5, 5.5), ((-.1, 1, -.05), 3, 5), ((.25, 1, -.05), 2, 4)])
# ---- 胸
def breast(q):
    if q.face == 'north':
        if near([(-14.5, 63), (-8, 61.5), (0, 63.5), (8, 61.5), (14.5, 63)], q.x, q.y) < .8 or q.y < 48.5: return gold_(q)
    return iron(.3, '', .1)(q)
ck = [[(s * a, b) for a, b in l] for s in (1, -1) for l in ([(8, 57), (10, 58.5), (9.4, 60)], [(9, 54), (11, 52.8), (10.4, 50.4)])]
C('chest', 'breast', (-15, 48, -9), (15, 65, 9), breast); S('chest', 'pec', (.75, 51.5, -11), (14, 60.5, -8.5), veins(iron(.25, '', .3), ck, .4), dens=2); C('chest', 'abs', (-9, 43, -8), (9, 49, 7.5), iron(.2, '', 0)); C('chest', 'abs_v', (-5, 42, -9.5), (5, 48.5, -7), lambda q: None if q.face in ('north', 'south') and q.y < 42 + abs(q.x) * .8 else hi(q)); C('body', 'waist', (-10, 38, -7), (10, 46, 7), mail)
C('chest', 'gorget', (-9, 62.5, -9.5), (9, 68.5, 8), lambda q: ramp(IR, .3) if q.face == 'north' and 3 < abs(q.x) < 4 and q.y > 66 else iron(.1, 'c', .4)(q)); S('chest', 'cape_collar', (6, 63, -8), (12, 69, 9), cloth(RD, .2, 0, 2))
def zap(x, y): return near([(1.3, 5.2), (-1.2, .8), (1.2, .4), (-1.2, -5)], x, y) < .85
C('core', 'emblem', (-7, 48, -13), (7, 66, -11.5), diam(7, 9, 0, 57, .2, zap), dens=2)
# 胸に交差した鎖
for s, n in ((1, 'r'), (-1, 'l')):
    C('chest', f'chain_up_{n}', (min(s * 4, s * 15), 59.5, -11.8), (max(s * 4, s * 15), 62.5, -10.6), chainp, (0, 0, s * 32), (s * 5, 60, -11)); C('chest', f'chain_dn_{n}', (min(s * 3, s * 16), 50.5, -11.9), (max(s * 3, s * 16), 53.5, -10.7), chainp, (0, 0, -s * 27), (s * 3, 52, -11))
S('chest', 'chain_side', (13.8, 44.5, -10.5), (15.4, 47.5, 8), chainp)
# ---- 帯・腰
C('body', 'belt', (-12, 37, -8.5), (12, 42, 8.5), studs(tone(LE, (3, 2), 1.7), GO, 5)); C('body', 'buckle', (-5.5, 34.5, -11.5), (5.5, 44, -8), gemp(wide=3), dens=2); C('body', 'buckle_top', (-3, 43.5, -11), (3, 45, -8.5), gold_, dens=2)
S('body', 'belt_plate', (8, 36.5, -10), (10.5, 43, -8), gold_, dens=2)
S('cloth_right', 'belt_chain', (6.5, 31.5, -10.9), (14.5, 34.5, -9.7), chainp, (0, 0, 14), (10, 33, -10)); S('cloth_right', 'belt_chain_b', (5.5, 34.5, -11), (8.5, 39, -9.8), chainp)
def shieldp(x0, y0, w):
    """下のとがった金縁の板"""
    def f(q):
        if q.face not in ('north', 'south'): return gold_(q) if q.y > y0 + w else None
        m = q.y - y0 - abs(q.x - x0) * .8
        return None if m < 0 else gold_(q) if m < 2.2 or edge(q)[0] < 4 or q.j < 3 else iron(.25, '', .3 + (.3 if q.x > x0 else 0))(q)
    f.cut = True; return f
C('cloth_front', 'tab', (-6, 25, -10.8), (6, 37, -9.3), shieldp(0, 25, 5), dens=2); C('cloth_front', 'cloth_front', (-6, 11, -9.4), (6, 38, -8.4), torn(cloth(RD, .5, 0, 2), 11, 8, 1, 1))
S('cloth_right', 'tasset_a', (5.5, 29.5, -10), (15, 38.5, -7), fr, dens=2); S('cloth_right', 'tasset_b', (6.5, 20.5, -9.5), (16, 30, -6.5), fr, dens=2); S('cloth_right', 'tasset_side_a', (13, 29.5, -7), (15.5, 38.5, 8), fr, dens=2); S('cloth_right', 'tasset_side_b', (13.75, 20.5, -6.75), (16.5, 30, 8), fr, dens=2); C('body', 'cloth_back', (-8, 15, 7), (8, 38, 8), torn(cloth(RD, 0, 0, 2), 15, 8, 1, 2))
# ---- 脚
S('right_leg', 'thigh', (3, 22, -5.5), (13, 38, 5.5), mail); S('right_shin', 'shin', (4, 5, -6.5), (15.5, 22, 6), iron(.35, '', 0)); S('right_shin', 'shin_ridge', (7.5, 8, -7.75), (12, 18, -6), hi); S('right_shin', 'ankle', (3, 6, -7.75), (16.5, 9, 7), gold_, dens=2); S('right_shin', 'calf_strap', (3.5, 17, -5), (16, 20, 6.75), leather)
def kneep(q):
    if q.face not in ('north', 'south'): return gold_(q) if q.y > 19 else None
    m = q.y - 14.5 - abs(q.x - 9.75) * .75
    return None if m < 0 else gold_(q) if m < 2 or edge(q)[0] < 3 or q.j < 3 else iron(.2, '', .2)(q)
kneep.cut = True
S('right_shin', 'knee', (4, 14.5, -9.5), (15.5, 28.5, -6.5), kneep, dens=2); S('right_shin', 'knee_block', (4.5, 19.5, -6.75), (15, 27.5, -2), steel)
for s, n in ((1, 'right'), (-1, 'left')): X(f'{n}_shin', f'knee_cr_{n[0]}1', (9.75 * s, 24, -9.5), (0, 1, -.35), 3, 4, 2, 45, 1); X(f'{n}_shin', f'knee_cr_{n[0]}2', (11.5 * s, 22.5, -9.5), (.9 * s, .35, -.5), 2, 2.5, 1.5, 45); X(f'{n}_shin', f'knee_cr_{n[0]}3', (8 * s, 22.5, -9.5), (-.9 * s, .35, -.5), 2, 2.5, 1.5, 45)
S('right_foot', 'foot', (2.5, 0, -8), (17, 7, 7), iron(.25, '', 0)); S('right_foot', 'instep', (4, 5, -10), (15.5, 8.5, -4), iron(.1, '', .3)); S('right_foot', 'toe', (3, 0, -13.5), (16.5, 5.5, -7.5), iron(.1, '', .4)); S('right_foot', 'sole', (2.2, 0, -14), (17.3, 1.75, 7.25), low)
# ---- 肩: 金の枠、鎖、結晶
PR = dict(rot=(0, 0, -7), origin=(19, 63, 0))
S('right_pauldron', 'pauldron', (15.5, 60, -9), (31, 73, 9), veins(iron(.3, '', .15), [[(20, 66), (23, 63.5), (25, 65), (28, 62.8), (30.5, 64)]], .45, ('north', 'south')), **PR); S('right_pauldron', 'pauldron_top', (17, 73, -7), (28.5, 75.5, 7), iron(.3, '', .3), **PR)
S('right_pauldron', 'pauldron_rim', (17, 57.5, -10), (32.5, 61, 10), gold_, dens=2, **PR); S('right_pauldron', 'pauldron_edge', (12.5, 62, -10), (16, 77, 10), gold_, dens=2, **PR); S('right_pauldron', 'pauldron_block', (12, 57, -12.5), (19, 64, -9), gemp(wide=2), dens=2, **PR); S('right_pauldron', 'pauldron_low', (17.5, 53, -7.5), (29.5, 58, 7.5), fr, dens=2, **PR); S('right_pauldron', 'pauldron_chain', (16.5, 62, -10.4), (19.5, 74, -9.2), lambda q: chain_v(q), **PR); S('right_pauldron', 'pauldron_chain_t', (16.5, 74.5, -9), (19.5, 76, 9), lambda q: chain_v(q), **PR)
def chain_v(q):
    if q.face in ('up', 'down') and q.name.endswith(('chain_t_r', 'chain_t_l')) or q.face in ('north', 'south'): k = (q.j + q.n) % 5; m = q.i; return ramp(IR, .2) if k > 2 and m != 1 else ramp(IR, 2.2) if k > 2 else ramp(IR, .1) if k == 1 and m == 1 else ramp(IR, 3.4 if k == 0 else 2.6)
    return ramp(IR, 1.2)
for s, n in ((1, 'right'), (-1, 'left')):
    R7 = rot((0, 0, -7 * s))
    for k, (x, y, z, d, w, L) in enumerate([(26.5, 74, -1, (.55, 1, -.1), 6, 9), (21.5, 75, -3, (.05, 1, -.15), 3, 4.5), (30, 70, -4, (1, .75, -.25), 4, 6), (30.5, 65, -5, (1, .25, -.3), 3, 4), (24, 75, 4, (.2, 1, .4), 4, 6), (30.5, 69, 4, (1, .5, .35), 3, 5)]):
        o = np.array([19 * s, 63, 0.]); p = o + R7 @ (np.array([x * s, y, z]) - o); X(f'{n}_pauldron', f'sh_cr_{n[0]}{k + 1}', p, R7 @ np.array([d[0] * s, d[1], d[2]]), w, L, None, 20 * k + 10, 1.5)
    for k, (x, y) in enumerate([(24, 68), (22, 59.5), (28.5, 59.5)]): o = np.array([19 * s, 63, 0.]); p = o + R7 @ (np.array([x * s, y, -9 if k == 0 else -10]) - o); X(f'{n}_pauldron', f'sh_stud_{n[0]}{k + 1}', p, (0, .1, -1), 3 if k == 0 else 2, 1.5, 1, 45, .5)
S('right_arm', 'upper', (16, 45, -4.5), (27, 58, 4.5), mail)
# ---- 前腕: 鎖を巻いた籠手
S('right_forearm', 'fore', (16.5, 32, -6), (28.5, 47, 7), iron(.3, '', .05)); S('right_forearm', 'cuff', (15.5, 30.5, -7), (29.5, 33.5, 8), gold_, dens=2); S('right_forearm', 'fore_top', (15.75, 45, -6.75), (29.25, 48, 7.75), hi)
for k, y in enumerate((34.25, 37.25, 40.25)): S('right_forearm', f'fore_chain_{k + 1}', (15.6 - .1 * k, y, -6.9 - .1 * k), (29.4 + .1 * k, y + 3, 7.9 + .1 * k), chainp, (0, 0, 3 if k % 2 else -3), (22.5, y + 1.5, .5))
def crestp(q):
    if q.face == 'east':
        k = abs(q.z - .5) / 5.5 + abs(q.y - 45) / 7.5
        return None if k > 1.25 else gold_(q) if k > .55 else glowc(4.6 - 3 * k)
    return gold_(q)
S('right_forearm', 'fore_crest', (29, 38, -4.5), (31, 52, 5.5), crestp, dens=2)
for s, n in ((1, 'right'), (-1, 'left')): X(f'{n}_forearm', f'fore_cr_{n[0]}', (30.5 * s, 41, .5), (s, -.1, 0), 2, 2.5, 1.5, 45)
def gl(q): return ramp(IR, .3) if q.name.startswith('hand') and q.face == 'down' and q.i % 3 == 2 else ramp(IR, 1.7 + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .8) if q.face == 'down' else iron(.05, '', .25)(q)
S('right_forearm', 'hand', (17.5, 22.5, -4.5), (27, 30.75, 5), gl); S('right_forearm', 'fingers', (17, 21.5, -7.5), (27.5, 27.5, -3.75), lambda q: ramp(IR, .3) if q.face in ('north', 'down') and q.i % 3 == 2 else gl(q)); S('right_forearm', 'thumb', (15.5, 25, -7), (18.5, 31, -3), gl); S('right_forearm', 'hand_plate', (26.75, 23, -3.5), (28.75, 30.5, 4.5), framed(iron(.05, '', .2)), dens=2)
for k in range(3): S('right_forearm', f'knuckle_{k + 1}', (28.5, 25.5, -2.75 + 2.5 * k), (30, 27, -1.25 + 2.5 * k), hi)
# ---- 外套
C('cape', 'cape_up', (-17, 38, 9.5), (17, 66, 10.5), cloth(RD, -.2, 0, 3)); C('cape_low', 'cape_low', (-22, 4, 9.6), (22, 39, 10.6), torn(cloth(RD, -.2, 0, 3), 4, 14, 2, 6))
# ---- 星球: 握り (柄の下寄り) が原点、+Y が柄の先端
def world(b):
    ch = []
    while b: ch.append(b); b = M.bones[b]['parent']
    R, t = np.eye(3), np.zeros(3)
    for n in reversed(ch): o, pa = np.array(M.bones[n]['origin']), M.bones[n]['parent']; t = t + R @ (o - (np.array(M.bones[pa]['origin']) if pa else 0)); R = R @ rot(M.bones[n]['rot'])
    return R, t
H = np.array([22.25, 25.5, -3.]); R, t = world('right_forearm'); hand = t + R @ (H - np.array(M.bones['right_forearm']['origin'])); hd = unitv([.5, .78, -.42]); W = basis(hd, (.3, 0, 1)); bone('flail', 'right_forearm', H, euler(R.T @ W))
def K(n, hw, y0, y1, paint, hz=None, b='flail', r=(0, 0, 0), **k): hz = hz or hw; C(b, n, H + (-hw, y0, -hz), H + (hw, y1, hz), paint, r, [float(v) for v in H], **k)
wrap = lambda q: ramp(LE, (.3 if (q.j + (q.i if q.face in ('north', 'east') else -q.i)) % 4 == 0 else 1.7) + (rnd(q.i, q.j, q.n) - .5) * .6); band = iron(.05, 'c', .4)
HT = 23                                                                                 # 鎖の付け根 (柄の先端) の高さ
K('grip', 1.75, -9, 18, wrap); K('pommel', 2.75, -12.5, -8.5, band); K('collar', 2.5, 6, 8, gold_, dens=2); K('head_cap', 3, 16.5, 21, band); K('head_top', 2, 21, 22.25, hi)
for k, (x, z) in enumerate([(1, 0), (-1, 0), (0, 1), (0, -1)]): C('flail', f'cap_stud_{k + 1}', H + (3 * x - .75, 18, 3 * z - .75), H + (3 * x + .75, 19.5, 3 * z + .75), hi)
for n, a, z in (('a', (-2.5, 22, -.75), (-1.25, 25, .75)), ('b', (1.25, 22, -.75), (2.5, 25, .75)), ('c', (-2.5, 25, -.75), (2.5, 26.25, .75))): C('flail', f'eye_{n}', H + a, H + z, hi)     # 鎖を通す環
TIPL = np.array([0, HT + 1.5, 0]); tipw = hand + W @ TIPL; NL, LL = 7, 5.8; BR = 10.5
# 静止時の鎖: 先端から床の鉄球の環まで、たるみを持って下がる形を力のつり合いで求める
from bbanim import turn
BALL0 = np.array([tipw[0] + 1.5, BR + 3.6, tipw[2] - 6.5]); LOOP = BR + 2.6                                       # LOOP: 球の中心から環まで
def hang(a, b, P=None, n=NL, L=LL, it=400, floor=1.2):
    """両端を止めた鎖の形 (点の列)。P: 前の形"""
    a, b = np.array(a, float), np.array(b, float); P = np.array([a + (b - a) * k / n for k in range(n + 1)]) + [[0, -.01 * k, .02 * k] for k in range(n + 1)] if P is None else np.array(P)
    for _ in range(it):
        P[1:-1, 1] -= .05
        for _ in range(6):
            P[0], P[-1] = a, b; d = P[1:] - P[:-1]; l = np.linalg.norm(d, axis=1, keepdims=True); e = d * (1 - L / np.maximum(l, 1e-6)) * .5; P[:-1] += e; P[1:] -= e; P[0], P[-1] = a, b; P[1:-1, 1] = np.maximum(P[1:-1, 1], floor)
    return P
up0 = unitv((tipw - BALL0) * [.35, 1, .35]); P0 = hang(tipw, BALL0 + up0 * LOOP); print('柄を握る手', hand.round(1), '柄の先端', tipw.round(1), '鎖の節', np.linalg.norm(P0[1:] - P0[:-1], axis=1).round(2))
prevR, prevO, par, pd = R @ rot(M.bones['flail']['rot']), hand, 'flail', None; pH = H; ROT = []
link_c = iron(.05, '', .35)
for k in range(NL):
    d = unitv(P0[k + 1] - P0[k]); Rk = turn(np.array([0, -1., 0]), d) if k == 0 else turn(pd, d) @ prevR; o = pH + prevR.T @ (P0[k] - prevO); n = f'chain_{k + 1}'; bone(n, par, o, euler(prevR.T @ Rk)); o = np.array(M.bones[n]['origin'], float)
    link(M, n, f'link_{k + 1}a', o + (0, .7, 0), (0, -1, 0), (1, 0, 0) if k % 2 else (0, 0, 1), 3.4, 4.6, 1, link_c, 1); link(M, n, f'link_{k + 1}b', o + (0, -2.3, 0), (0, -1, 0), (0, 0, 1) if k % 2 else (1, 0, 0), 3.4, 4.6, 1, link_c, 1); prevR, prevO, par, pd, pH = Rk, P0[k], n, d, o
Rb = basis(up0, (.3, 0, 1)); o = pH + prevR.T @ (P0[NL] - prevO); bone('ball', par, o, euler(prevR.T @ Rb)); BO = np.array(M.bones['ball']['origin'], float); BC = BO - [0, LOOP, 0]   # 球の中心 (ball のローカル)
STB = [(38, 35, 46), (60, 56, 70), (86, 80, 96), (114, 107, 124), (148, 140, 158)]
def orb(q):
    c = min(q.w, q.h) >= 8 and hot(q, 1, .045, .45, 6)
    if c: return c
    e = min(edge(q)); return ramp(STB, 1.7 + (noise(q, 5, 2) - .5) * 2 + (.5 if q.face == 'up' else -.6 if q.face == 'down' else 0) + (rnd(q.i, q.j, q.n) - .5) * .5 + (.5 if e == 0 else 0))
r = BR                                                                                  # 丸く見えるように、段のある箱を重ねる
for n, a in (('x', (1, .46, .46)), ('y', (.46, 1, .46)), ('z', (.46, .46, 1)), ('xy', (.9, .62, .42)), ('yx', (.62, .9, .42)), ('yz', (.42, .9, .62)), ('zy', (.42, .62, .9)), ('xz', (.9, .42, .62)), ('zx', (.62, .42, .9)), ('m1', (.8, .8, .56)), ('m2', (.56, .8, .8)), ('m3', (.8, .56, .8)), ('m', (.72, .72, .72))): a = np.round(np.array(a) * r * 2) / 2; C('ball', f'ball_{n}', BC - a, BC + a, orb)
C('ball', 'ball_cap', BC + (-3.5, BR - .5, -3.5), BC + (3.5, BR + 1.5, 3.5), hi); link(M, 'ball', 'ball_eye', BC + (0, BR + .75, 0), (0, 1, 0), (1, 0, 0), 4, 3.4, 1.2, hi, 1)
SPK = [(1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1), (0, -1, 0)] + [(x, y, z) for x in (.62, -.62) for y in (.5, -.5) for z in (.62, -.62)] + [(.75, .75, 0), (-.75, .75, 0), (0, .75, -.75), (0, .75, .75), (.8, -.7, 0), (-.8, -.7, 0), (0, -.7, -.8)]
for k, d in enumerate(SPK):
    d = unitv(d); big = k < 5; R1 = BR if big else BR * .93
    if k == 4: X('ball', f'spike_{k + 1}', BC + d * (R1 - .4), d, 4, 1.4, .0001 + .8, 20, 1); continue
    X('ball', f'spike_{k + 1}', BC + d * (R1 - .4), d, 5 if big else 4, 4 if big else 3.4, 3.5 if big else 3, 20 * k, 1)
bone('spark_a', 'ball', BC); bone('spark_b', 'ball', BC); bone('spark_c', 'chain_3', M.bones['chain_3']['origin'])
def around_(seed, r0, a0, n, tilt): Q = rot(tilt); return [np.maximum(p, [-999, BO[1] - LOOP - BR - .8, -999]) for p in [BC + Q @ np.array([math.cos(a0 + .5 * k) * (r0 + 1.6 * (k % 2)), (rnd(k, seed) - .5) * 5, math.sin(a0 + .5 * k) * (r0 + 1.6 * (k % 2))]) for k in range(n)]]
bolt(M, 'spark_a', 'arc_a', around_(1, BR + 2.5, .2, 5, (20, 0, 30)), .7); bolt(M, 'spark_b', 'arc_b', around_(2, BR + 2.5, 3.2, 5, (-35, 0, 60)), .7)
co = np.array(M.bones['chain_3']['origin'], float); bolt(M, 'spark_c', 'arc_c', [co + p for p in ((2, 2, 0), (4.5, 0, 1), (3, -3, 1.5), (5.2, -6, .4), (2.8, -9, 1), (1, -10.5, 0))], .7)
# ---- 演出
RG = [(18 * math.cos(a), 18 * math.sin(a), 12 + 8 * rnd(k, 3), 3, k) for k, a in enumerate(np.arange(8) * math.pi / 4 + .2)]
thunder(M, 'fx_burst_a', (0, 55, 0), 5, [(0, 0, 100, 6, 3), (5, 3, 62, 4, 7), (-6, -2, 54, 4, 9)]); thunder(M, 'fx_burst_b', (0, 55, 0), 5, RG)
for n in 'rl': thunder(M, 'fx_gate_' + n, (0, 55, 0), 5, [(0, 0, 90, 6, 11 + (n == 'l')), (6, 3, 50, 4, 5), (-6, -2, 44, 4, 8), (13, -6, 14, 3, 2), (-13, 7, 15, 3, 4), (2, -14, 13, 3, 6)])
if __name__ == '__main__':
    import shiden_big
    settle(M).save(HERE + '/shiden_knight_lord', shiden_big.boss(M) if '--rest' not in sys.argv else ())
