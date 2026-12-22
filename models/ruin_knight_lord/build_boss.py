#!/usr/bin/env python3
"""ボス ruin_knight_lord 改修版「城塞の王」。剣を正面に突き立て、両手を柄に置いて立つ。"""
import math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from bbgen import Model, rnd, mix, mul, rot, euler

M = Model('ruin_knight_lord', 256, 2, dict(north=1.12, east=1.2, west=1.2, south=1.08, down=1.25), uvh=512)
bone = M.bone
def C(*a, **k): M.C(*a, **{'dens': 1, **k})
def S(*a, **k): M.S(*a, **{'dens': 1, **k})

# ---------------------------------------------------------------- 色
ST = [(30, 34, 38), (50, 57, 61), (72, 81, 84), (96, 107, 108), (136, 149, 146)]     # 石: 暗 -> 明
UN = [(16, 18, 21), (24, 28, 31), (34, 39, 43)]                                     # 鎧の下
AU = [(104, 70, 30), (158, 112, 44), (206, 156, 64), (244, 208, 116)]
EM = [(8, 74, 54), (18, 140, 96), (56, 214, 146), (190, 255, 222)]
MO = [(48, 68, 32), (74, 100, 42), (106, 134, 58)]
CL = [(12, 42, 32), (18, 64, 46), (28, 90, 62), (42, 116, 78)]
STEEL = [(62, 72, 76), (100, 112, 114), (150, 164, 162), (206, 218, 210)]
LE = [(38, 26, 22), (58, 40, 30), (80, 56, 40)]

def edge(q): return min(q.i, q.w - 1 - q.i), q.j, q.h - 1 - q.j
def stone(q, moss=.0, lift=0.0):
    """縁を明るく面取りした石の装甲板。"""
    e, t, b = edge(q)
    r = rnd(q.i // 3, q.j // 2, q.n, ord(q.face[0]))
    v = 2 + lift + (.55 if r > .82 else -.55 if r < .2 else 0) + (.35 if rnd(q.i, q.j, q.n) > .9 else 0)
    if min(q.w, q.h) >= 4:
        if t == 0: v += 1.5
        elif e == 0: v += .6
        if b == 0: v -= 1.1
    if q.face == 'up': v += .5
    if q.face == 'down': v = .6
    if q.face == 'south': v -= .3
    c = ramp(ST, v)
    if min(q.w, q.h) >= 7 and rnd(q.n, ord(q.face[0]), 9) > .62:                        # ひび: 折れ曲がった短い線
        x0 = q.w * (.25 + .5 * rnd(q.n, 11)); L = q.h * (.35 + .3 * rnd(q.n, 13)); up = rnd(q.n, 15) > .5
        d = t if up else b
        if d < L and q.i == int(x0 + sum(rnd(q.n, k, 19) * 2.6 - 1.3 for k in range(d // 2 + 1))): c = ST[0] if d < L * .7 else ST[1]
    if moss:
        m = rnd(q.i // 2, q.j // 2, q.n, 77)
        lim = moss * (2.0 if q.face == 'up' else max(0, 1.2 - q.j / 3))
        if m < lim: c = MO[int(rnd(q.i, q.j, q.n, 3) * 2.99)]
    return c
def ramp(cs, v):
    v = max(0, min(len(cs) - 1, v)); k = int(v); return cs[k] if k == len(cs) - 1 else mix(cs[k], cs[k + 1], v - k)
def plate(gold='', moss=0.0, lift=0.0):
    """gold: b=下端 t=上端 s=左右 の縁を金にする。"""
    def f(q):
        e, t, b = edge(q)
        if q.face not in ('up', 'down') and (('b' in gold and b == 0) or ('t' in gold and t == 0) or ('s' in gold and e == 0)): return gold_(q)
        return stone(q, moss, lift)
    return f
def gold_(q):
    r = rnd(q.i // 2, q.j, q.n, 21)
    v = 2 + (.7 if r > .75 else -.7 if r < .25 else 0)
    if min(q.w, q.h) >= 3: v += .7 if q.j == 0 else -.8 if q.j == q.h - 1 else 0
    if q.face == 'up': v += .5
    if q.face == 'down': v = .5
    return ramp(AU, v)
def under(q):
    return UN[0] if q.j % 3 == 2 else ramp(UN, 1 + (rnd(q.i // 2, q.j // 3, q.n) - .3))
def gem(q):
    d = max(abs(q.i - (q.w - 1) / 2) / max(1, q.w / 2), abs(q.j - (q.h - 1) / 2) / max(1, q.h / 2))
    v = 3 - 2.0 * d - (.4 if (q.i + q.j) % 3 == 0 else 0)
    return ramp(EM, v)
def dark(q): return (8, 10, 12)
def glow(q): return EM[3] if 2 < abs(q.x) < 4 else EM[2]
def cloth(q):
    fold = rnd(math.floor((q.x + 60) / 2), 17)
    v = 1.2 + (fold - .5) * 1.6 + (.3 if rnd(q.i, q.j // 4, q.n) > .8 else 0)
    if q.face == 'north': v -= .5
    if q.face in ('up', 'down'): v = .5
    return ramp(CL, v)

# ---------------------------------------------------------------- ボーン
HIP, KNEE, SH, EL = (7.5, 39.85, 0), (7.5, 20, 0), (15, 68, -1), (15, 49, -1)
bone('root', None, (0, 0, 0))
bone('body', 'root', (0, 40, 0))
bone('head', 'body', (0, 73, 0))
bone('cape_upper', 'body', (0, 71, 9), (-4, 0, 0))
bone('cape_lower', 'cape_upper', (0, 44, 10), (-3, 0, 0))
bone('tabard_front', 'body', (0, 44, -6.5), (3, 0, 0))
for s, n in ((1, 'right'), (-1, 'left')):
    bone(f'{n}_pauldron', 'body', (15 * s, 71, 0), (0, 0, -7 * s))
    bone(f'{n}_tasset', 'body', (9 * s, 45, 0), (0, 0, 13 * s))
    bone(f'{n}_leg', 'root', (HIP[0] * s, HIP[1], 0), (0, 0, 7 * s))
    bone(f'{n}_shin', f'{n}_leg', (KNEE[0] * s, KNEE[1], 0), (0, -14 * s, -7 * s))
    bone(f'{n}_foot', f'{n}_shin', (KNEE[0] * s, 4, 0))

# ---------------------------------------------------------------- 胴
C('body', 'pelvis', (-8, 36, -5.5), (8, 45, 5.5), under)
C('body', 'waist', (-7.5, 44, -5.5), (7.5, 55, 5.5), under)
C('body', 'belly_lame_a', (-8, 46, -6.5), (8, 49, 6.5), plate('b'))
C('body', 'belly_lame_b', (-9, 49, -7), (9, 52, 7), plate('b'))
C('body', 'belly_lame_c', (-10, 52, -7.5), (10, 55, 7.5), plate('b'))
C('body', 'belt', (-9, 42.5, -6.5), (9, 46, 6.5), gold_)
C('body', 'belt_gem', (-2, 42, -7.5), (2, 46, -6), gem)
C('body', 'chest', (-12, 55, -8), (12, 71, 8), plate(moss=.12))
S('body', 'pectoral', (1, 57, -10.5), (12.5, 70, -8), plate('b', .1, .4))
S('body', 'pectoral_step', (3, 60, -11.5), (11, 68, -10), plate('', 0, .7))
C('body', 'sternum', (-1.5, 55, -11), (1.5, 63, -8), gold_)
C('body', 'core_frame', (-3.5, 62.5, -12.5), (3.5, 69.5, -10), gold_, rot=(0, 0, 45), origin=(0, 66, -11))
C('body', 'core_gem', (-2.5, 63.5, -13.25), (2.5, 68.5, -11.5), gem, rot=(0, 0, 45), origin=(0, 66, -11))
C('body', 'back_plate', (-11, 54, 8), (11, 70, 9.5), plate('b', .15))
# 首まわり: 高い襟で頭を沈める
C('body', 'gorget', (-9, 70, -8), (9, 74, 8), plate('', .15))
C('body', 'gorget_front', (-7, 70.5, -10), (7, 75, -7.5), plate('t'))
S('body', 'gorget_side', (7.5, 71, -8.5), (10, 78, 6), plate('t', .1))
C('body', 'gorget_back', (-8.5, 72, 6), (9, 80, 8.5), plate('t', .2))

# ---------------------------------------------------------------- 頭: T 字のスリットの兜と王冠
C('head', 'skull', (-6, 73, -7), (6, 87, 6), plate('', .1))
C('head', 'visor_dark', (-5.5, 74, -7.6), (5.5, 84, -6.9), dark)
S('head', 'cheek', (1.25, 72, -9.5), (6.5, 80, -6), plate('s', 0, .4))
S('head', 'cheek_low', (1.25, 70.5, -9), (4.5, 72.5, -6), plate('', 0, 0))
S('head', 'cheek_side', (5.5, 73, -7), (7, 83, 3), plate('b'))
S('head', 'eye', (1.5, 80.25, -8.2), (5.5, 82.25, -7.4), glow, rot=(0, 0, 12), origin=(1.5, 81, -8))
S('head', 'brow', (0, 82.5, -10), (7.25, 85, -6), plate('b', 0, .6), rot=(0, 0, 12), origin=(0, 83, -8))
C('head', 'crown_ring', (-7.5, 85, -9), (7.5, 88, 7), gold_)
C('head', 'crown_front', (-2, 85, -10.5), (2, 92, -8), gold_)
C('head', 'crown_front_tip', (-1, 92, -10), (1, 95, -8.5), gold_)
C('head', 'crown_gem', (-1, 86.5, -11.25), (1, 90.5, -10), gem)
S('head', 'crown_spike_front', (4, 88, -9), (6.5, 91.5, -7), gold_)
S('head', 'crown_spike_side', (6, 88, -2), (7.5, 92, 1), gold_)
S('head', 'crown_spike_back', (3.5, 88, 5), (6, 91.5, 7), gold_)
S('head', 'horn_a', (7, 83.5, -5), (10.5, 87, -1), plate('', .2))
S('head', 'horn_b', (9, 86, -4.75), (12, 91, -1.25), plate('', .2, .2))
S('head', 'horn_tip', (10, 90.5, -4.25), (12.25, 95.5, -1.75), gold_)

# ---------------------------------------------------------------- 肩当て: 城壁の形
P = 'right_pauldron'
S(P, 'pauldron_main', (10.5, 63, -9.5), (23.5, 74, 9.5), plate('b', .08, .1))
S(P, 'pauldron_top', (10.5, 74, -8), (21.5, 77.5, 8), plate('', .16, .3))
S(P, 'pauldron_lame', (12.5, 59, -8.5), (23, 63.5, 8.5), plate('b', 0, -.3))
S(P, 'pauldron_front', (13, 65.5, -10.75), (20.5, 73, -9), plate('st', 0, .4))
S(P, 'pauldron_gem', (15.25, 67.75, -11.5), (18.25, 70.75, -10.25), gem)
S(P, 'pauldron_wall', (10.5, 77, -7.5), (13, 80, 7.5), plate('t', 0, .2))
for k, z in enumerate((-7.5, -1.75, 4)):
    S(P, f'merlon_{k}', (15.5, 77, z), (21.25, 81, z + 3.5), plate('', .12, .5))
    S(P, f'merlon_cap_{k}', (15.25, 80.5, z - .25), (21.75, 82, z + 3.75), gold_)

# ---------------------------------------------------------------- 腰当てと前垂れ
T = 'right_tasset'
S(T, 'tasset_a', (7.5, 36, -6.5), (11, 45, 6.5), plate('b', .1))
S(T, 'tasset_b', (8.5, 28, -6), (11.75, 37, 6), plate('b', 0, -.2))
S(T, 'tasset_front', (3.5, 33, -7.75), (9.5, 44, -5.75), plate('sb'))
def tabard(q):
    e, t, b = edge(q)
    if q.face == 'north' and (e == 0 or b == 0): return AU[2] if rnd(q.i, q.j) > .3 else AU[1]
    return cloth(q)
C('tabard_front', 'tabard', (-7, 18, -7.25), (7, 43, -6.5), tabard)
C('tabard_front', 'tabard_tail', (-4, 13, -7.2), (4, 18.5, -6.55), tabard)

# ---------------------------------------------------------------- 脚
L, N = 'right_leg', 'right_shin'
S(L, 'thigh', (3, 19, -4.5), (12, 40, 4.5), under)
S(L, 'cuisse', (3.5, 24, -6), (12.5, 37, 3), plate('b', 0, .1))
S(N, 'greave', (2.5, 4, -5.5), (12.5, 19, 5.5), plate('b', .1))
S(N, 'greave_front', (4, 5, -7), (11, 18, -5), plate('s', 0, .5))
S(N, 'knee', (2, 17, -7.5), (13, 24, 4), plate('b', .1, .3))
S(N, 'knee_cap', (4.5, 18.5, -9), (10.5, 25.5, -7), plate('t', 0, 1))
S('right_foot', 'boot', (1.5, -.15, -7), (13.5, 5, 6.5), plate('', .25))
S('right_foot', 'boot_toe', (2.5, -.15, -11), (12.5, 3.5, -6.5), plate('t', .1))
S('right_foot', 'boot_tip', (4.5, -.15, -13), (10.5, 2, -10.5), gold_)

# ---------------------------------------------------------------- 腕 (2ボーン)。肘と手の位置から回転を求める
GRIP_Z = -21.0
def solve(s, elbow, hand):
    """肩-肘-手 の位置 (モデル座標) から、腕と前腕の回転 (ZYX) を返す。拳の前後の面が柄と直交するよう前腕をひねる。"""
    sh = np.array([SH[0] * s, SH[1], SH[2]]); d1 = np.array(elbow) - sh
    print('上腕 %.1f (設計 %.1f)' % (np.linalg.norm(d1), SH[1] - EL[1]), end='  ')
    def aim(d):                                                                       # (0,-1,0) を d へ向ける
        d = d / np.linalg.norm(d); a = math.asin(max(-1, min(1, -d[2]))); b = math.atan2(d[0], -d[1]); return rot((math.degrees(a), 0, math.degrees(b)))
    A = aim(d1); el = sh + A @ np.array([0, -(SH[1] - EL[1]), 0]); d2 = np.array(hand) - el
    F = aim(d2); u = F.T @ np.array([0, 1, 0]); F = F @ rot((0, math.degrees(math.atan2(-u[0], -u[2])), 0))
    print('前腕の長さ %.2f' % np.linalg.norm(d2), '柄と前腕 %.1f 度' % math.degrees(math.acos(-(F @ [0, -1, 0])[1])))
    return euler(A), euler(A.T @ F), F, np.linalg.norm(d2)
RH, LH = (0, 43.5, GRIP_Z), (0, 52.5, GRIP_Z)                                            # 右手は鍔寄り、左手は柄頭寄り
arms = {}
def fist(q):
    """籠手の拳: 指の節で溝を入れる。"""
    if q.face in ('up', 'down'): return ST[2] if q.i % 2 else ST[1]
    return ramp(ST, 3.4 - .5 * (q.j % 3) if q.j < q.h - 1 else 1.4)
def cuff(q): return UN[1] if q.face == 'down' else gold_(q)
for s, n, el, h in ((1, 'right', (17.2, 50.4, -8.4), RH), (-1, 'left', (-17.8, 51.3, -9.6), LH)):
    ra, rf, F, ln = solve(s, el, h); arms[n] = (F, ln)
    bone(f'{n}_arm', 'body', (SH[0] * s, SH[1], SH[2]), ra)
    bone(f'{n}_forearm', f'{n}_arm', (EL[0] * s, EL[1], EL[2]), rf)
    hy = EL[1] - ln; x, z = EL[0] * s, EL[2]                                           # 手の中心 (回転前)
    C(f'{n}_arm', f'{n}_upper', (x - 4, 50.5, z - 4), (x + 4, 69, z + 4), under)
    C(f'{n}_arm', f'{n}_rerebrace', (x - 4.75, 53, z - 4.75), (x + 4.75, 62, z + 4.75), plate('b'))
    f = f'{n}_forearm'
    C(f, f'{n}_elbow', (x - 5.25, 44.5, z - 5.25), (x + 5.25, 52.5, z + 5.25), plate('t', .1, .3))
    C(f, f'{n}_gauntlet', (x - 4.75, hy + 11, z - 4.75), (x + 4.75, 46, z + 4.75), plate('b', 0, .1))
    C(f, f'{n}_gauntlet_low', (x - 3.75, hy + 5, z - 3.75), (x + 3.75, hy + 12, z + 3.75), plate('', 0, .5))
    C(f, f'{n}_cuff', (x - 4.25, hy + 4, z - 4.25), (x + 4.25, hy + 5.5, z + 4.25), cuff)
    C(f, f'{n}_fist', (x - 3.5, hy - 3.5, z - 3.25), (x + 3.5, hy + 4.5, z + 3.25), fist)

# ---------------------------------------------------------------- 大剣: +Y が柄頭。地面に刺さったまま手を離せるように root の子にする
o = np.array(RH, float)
bone('greatsword', 'root', o)
G = lambda n, a, z, p, **k: C('greatsword', 'sword_' + n, (a[0] + o[0], a[1] + o[1] - 43.5, a[2] + o[2]), (z[0] + o[0], z[1] + o[1] - 43.5, z[2] + o[2]), p,
                              origin=tuple(np.array(k.pop('at', (0, 43.5, 0))) + [o[0], o[1] - 43.5, o[2]]), **k)
def G2(n, a, z, p, **k):
    r = k.pop('rot', (0, 0, 0)); at = k.pop('at', (0, 43.5, 0))
    G(n + '_r', a, z, p, rot=r, at=at, **k)
    k['mirror_of'] = len(M.cubes) - 1
    G(n + '_l', (-z[0], a[1], a[2]), (-a[0], z[1], z[2]), p, rot=(r[0], -r[1], -r[2]), at=(-at[0], at[1], at[2]), **k)
def grip(q): return AU[2] if q.j % 6 == 5 else LE[2] if (q.i + q.j) % 3 == 0 else LE[1]
def blade(q):
    if q.face in ('up', 'down'): return STEEL[1]
    ax = abs(q.x - o[0]); v = 1 + (rnd(q.i // 2, q.j // 4, q.n) - .5) * .7
    if ax > 4.4: v -= .5
    if 1.6 < ax < 2.6: v = .1                                                          # 溝の影
    if rnd(q.i, q.j, 31) > .985: v = 0
    return ramp(STEEL, v)
def edge_(q):
    if q.face in ('up', 'down'): return STEEL[2]
    out = abs(q.x - o[0]) > 6.8
    v = 2.9 if out else 1.9
    if out and rnd(q.j // 2, q.n, 8) > .86: v = 1.2                                     # 刃こぼれ
    return ramp(STEEL, v)
def fuller(q):
    k = (q.j + 2) % 6
    if q.face in ('north', 'south'):
        if k == 0: return EM[0]
        return EM[3] if k in (2, 3) else EM[2]
    return EM[1]
G('grip', (-1.25, 39.5, -1.25), (1.25, 58, 1.25), grip)
G('pommel', (-2.5, 56.5, -2.5), (2.5, 60.5, 2.5), gold_)
G('pommel_gem', (-1.5, 57, -3), (1.5, 60, 3), gem)
G('pommel_cap', (-1.5, 60.5, -1.5), (1.5, 62, 1.5), gold_)
G('guard_core', (-4.5, 34.5, -3), (4.5, 40.0, 3), gold_)
G('guard_gem', (-2, 35.5, -3.75), (2, 39.0, 3.75), gem)
G2('guard_arm', (4, 36.0, -2), (12.5, 39.5, 2), plate('tb'))
G2('guard_drop', (11.5, 33.5, -2.25), (15.5, 40, 2.25), gold_)
G2('guard_point', (12.5, 30.5, -1.5), (14.5, 34.0, 1.5), gold_)
G('ricasso', (-6, 26.5, -1.75), (6, 35.0, 1.75), plate('', 0, .4))
G2('lug', (5.5, 25.0, -1.25), (10.5, 28.5, 1.25), plate('', 0, .8), rot=(0, 0, 25), at=(5, 26.5, 0))
G('blade', (-5.5, 0, -1.25), (5.5, 27.5, 1.25), blade)
G2('edge', (5.5, 0, -.6), (8, 26.5, .6), edge_)
G('blade_low', (-4, -4, -1.2), (4, 0, 1.2), blade)
G2('edge_low', (4, -4, -.55), (6, 0, .55), edge_)
G('blade_tip', (-2, -7.5, -.9), (2, -4, .9), edge_)
G('fuller', (-1, 3, -2), (1, 32.5, 2), fuller)

# ---------------------------------------------------------------- マント
def cape(q):
    e, t, b = edge(q)
    if q.face in ('south', 'north') and (q.i == 0 and q.x * (1 if q.face == 'north' else -1) > 14 or q.i == q.w - 1 and q.x * (1 if q.face == 'north' else -1) < -14): return AU[1] if rnd(q.j, 5) > .4 else AU[2]
    c = cloth(q)
    if q.face == 'south':                                                             # 背中の紋章 (塔と剣)
        X, Y = abs(q.x), q.y
        tower = 34 <= Y < 42 and X < 6 and not (Y >= 39 and 2 <= X < 4) and not (Y < 37 and X < 1)   # 城壁の塔
        sword = 24 <= Y < 32.5 and X < 1 or 30 <= Y < 31.5 and X < 4                                  # その下に剣
        if tower or sword: c = AU[2] if rnd(q.i, q.j, 6) > .3 else AU[1]
    if q.y < 20 and rnd(math.floor(q.x + 60) // 2, math.floor(q.y) // 2, 41) > .7 + q.y / 90: c = MO[1]
    return c
C('cape_upper', 'cape_mantle', (-13, 66, 9.25), (13, 73, 12), lambda q: MO[int(rnd(q.i // 2, q.j, q.n) * 2.99)] if rnd(q.i, q.j // 2, 3) > .25 else CL[2])
C('cape_upper', 'cape_back', (-14.5, 43, 10), (14.5, 68, 11.5), cape)
S('cape_upper', 'cape_flare', (14.5, 43, 10.25), (18, 60, 11.25), cape)
C('cape_lower', 'cape_wide', (-20.5, 22, 10.25), (20.5, 45, 11.75), cape)
for k, (x0, x1, y) in enumerate([(-23, -15, 4), (-15, -8.5, 8.5), (-8.5, -1, 3.5), (-1, 6, 7.5), (6, 14, 3.5), (14, 23, 6)]):
    C('cape_lower', f'cape_hem_{k}', (x0, y, 10.5), (x1, 23, 11.5 + .3 * (k % 2)), cape)

# ---------------------------------------------------------------- 演出 (アニメーション中だけ見える)
# 鎧の光: 鎧と同じ形の殻を内側に隠しておき、ボーンを少し拡大すると表面に光の線が浮き出る。線以外は透明なので鎧の模様は残る。
def rune(q):
    e, t, b = edge(q)
    if min(e, t, b) == 0: return EM[3] if rnd(q.i // 2, q.j // 2, 5) > .45 else EM[2]
    if q.face in ('up', 'down') or min(q.w, q.h) < 7: return None
    c = abs(q.i - (q.w - 1) / 2); m = q.j - q.h // 2                                      # 中央のルーン文字
    k = int(c) + abs(m)
    if k == 3: return EM[2]
    if k == 0: return EM[3]
GLOW = {}
def shell(name, parent, origin, cubes, scale):
    bone(name, parent, origin); GLOW[name] = scale
    for c in [c for c in M.cubes if c['name'] in cubes]:
        C(name, 'glow_' + c['name'], c['a'], c['z'], rune, c['rot'], c['origin'], inflate=c['inflate'] - .3)
shell('fx_glow_body', 'body', (0, 58, 0), ['pectoral_r', 'pectoral_l', 'pectoral_step_r', 'pectoral_step_l', 'belly_lame_a', 'belly_lame_b', 'belly_lame_c', 'gorget_front'], 1.09)
shell('fx_glow_head', 'head', (0, 79, 0), ['cheek_r', 'cheek_l', 'skull'], 1.1)
for s, n in ((1, 'right'), (-1, 'left')):
    q = n[0]
    shell(f'fx_glow_pauldron_{n}', f'{n}_pauldron', (17 * s, 68, 0), [f'pauldron_{k}_{q}' for k in ('main', 'front', 'lame', 'top')], 1.1)
    shell(f'fx_glow_arm_{n}', f'{n}_forearm', (EL[0] * s, 40, EL[2]), [f'{n}_elbow', f'{n}_gauntlet', f'{n}_gauntlet_low'], 1.14)
    shell(f'fx_glow_tasset_{n}', f'{n}_tasset', (9 * s, 37, 0), [f'tasset_a_{q}', f'tasset_b_{q}', f'tasset_front_{q}'], 1.13)
    shell(f'fx_glow_shin_{n}', f'{n}_shin', (7.5 * s, 14, 0), [f'greave_{q}', f'greave_front_{q}', f'knee_{q}'], 1.12)

# 地面に出るもの: 胸の中に 1/K の大きさで隠し、アニメーションで位置と大きさを与える。座標は出現位置の中心から見た実寸。
FXO, FXK = (0, 63, 0), {}
def fx(name, K): bone(name, 'root', FXO); FXK[name] = K
def FX(b, name, a, z, paint, rot=(0, 0, 0), at=(0, 0, 0), **k):
    K = FXK[b]; f = lambda v: tuple(FXO[i] + v[i] / K for i in range(3)); M.C(b, name, f(a), f(z), paint, rot, f(at), **k)
def lit(v): return lambda q: ramp(EM, v + (.4 if rnd(q.i, q.j, q.n) > .5 else -.2))

fx('fx_aura', 6)                                                                       # 足元の魔法陣
for k in range(12):
    FX('fx_aura', f'aura_ring_{k}', (-9.2, .1, -35), (9.2, .7, -33.2), lit(2.4), rot=(0, 30 * k, 0))
    if k % 2 == 0: FX('fx_aura', f'aura_ray_{k}', (-.8, .1, -33.5), (.8, .5, -24), lit(1.6), rot=(0, 30 * k, 0))
for k in range(2):
    for j in range(3): FX('fx_aura', f'aura_tri_{k}{j}', (-21, .15 + .1 * k, -12.7), (21, .55 + .1 * k, -11.3), lit(2), rot=(0, 120 * j + 60 * k, 0))
fx('fx_beams', 7)                                                                      # 立ちのぼる光の柱
for k in range(12):
    h = (46, 72, 34, 60)[k % 4]
    FX('fx_beams', f'beam_{k}', (-.9, 0, -34.9), (.9, h, -33.3), lit(2.5 if k % 2 else 1.9), rot=(0, 30 * k + 15, 0))
fx('fx_cracks', 6)                                                                     # 光る亀裂: 折れ線を放射状に
for k in range(9):
    ang = math.radians(40 * k + 14 * (rnd(k, 3) - .5)); x = z = 0; d = ang; w = 3.2
    for j in range(4):
        L = 8.5 + 4 * rnd(k, j, 7); cx, cz = x - math.sin(d) * L / 2, z - math.cos(d) * L / 2
        lift = .02 * k + .05 * j
        FX('fx_cracks', f'crack_{k}_{j}', (cx - w / 2 - .7, 0, cz - L / 2 - .4), (cx + w / 2 + .7, .4 + lift, cz + L / 2 + .4), dark, rot=(0, math.degrees(d), 0), at=(cx, 0, cz))
        FX('fx_cracks', f'crack_glow_{k}_{j}', (cx - w / 2, 0, cz - L / 2), (cx + w / 2, .9 + lift, cz + L / 2), lit(2.6 - .4 * j), rot=(0, math.degrees(d), 0), at=(cx, 0, cz))
        x -= math.sin(d) * L; z -= math.cos(d) * L; d += (rnd(k, j, 11) - .5) * 1.5; w = max(1, w - .7)
ROCKS = 6
for k in range(ROCKS):
    fx(f'fx_rock_{k}', 3); s = 2.5 + 2 * rnd(k, 5)
    FX(f'fx_rock_{k}', f'rock_{k}', (-s, -s * .7, -s * .8), (s, s * .7, s * .8), plate('', .25, .4), rot=(20 * k, 35 * k, 0))
    FX(f'fx_rock_{k}', f'rock_{k}b', (-s * .5, s * .3, -s * .6), (s * 1.2, s * 1.2, s * .5), plate('', .25, .7), rot=(20 * k, 35 * k, 0))
# 召喚される苔むした石の兵士 (K=4、1ドット=2ユニット)
def mstone(q):
    e, t, b = edge(q); v = 2.3 + (rnd(q.i, q.j, q.n) - .5) * 1.3 + (1 if t == 0 else 0) - (.8 if b == 0 else 0)
    return MO[int(rnd(q.i, q.j, q.n, 3) * 2.99)] if rnd(q.i, q.j, q.n, 7) < (.6 if q.face == 'up' else .16 if q.j < 3 else .05) else ramp(ST, v)
def mface(q):
    if q.face != 'north': return mstone(q)
    c = abs(q.i - (q.w - 1) / 2)
    if q.j == 2: return dark(q) if c < .6 or c > 2.6 else EM[3]
    if q.j > 2 and c < .6: return dark(q)
    return mstone(q)
def msteel(q): return ramp(STEEL, 1.6 + rnd(q.i, q.j, q.n))
for s, n in ((1, 'r'), (-1, 'l')):
    b = 'fx_minion_' + n; fx(b, 4); P_ = lambda nm, a, z, p, **k: FX(b, f'minion_{n}_{nm}', a, z, p, **k)
    P_('leg_a', (1, 0, -3), (7, 10, 3), mstone); P_('leg_b', (-7, 0, -3), (-1, 10, 3), mstone)
    P_('body', (-8, 10, -4), (8, 24, 4), mstone); P_('belt', (-8.5, 10, -4.5), (8.5, 12.5, 4.5), gold_); P_('gem', (-2, 16, -5), (2, 20, -4), gem)
    P_('head', (-7, 24, -6), (7, 36, 6), mface); P_('brow', (-8, 33, -7), (8, 36, -5), mstone); P_('crest', (-1.5, 36, -5), (1.5, 40, 5), mstone)
    P_('shoulder_a', (7, 19, -5), (14, 26, 5), mstone); P_('shoulder_b', (-14, 19, -5), (-7, 26, 5), mstone)
    P_('arm_a', (8, 10, -3), (13, 20, 3), mstone, rot=(35, 0, 0), at=(10, 20, 0)); P_('arm_b', (-13, 10, -3), (-8, 20, 3), mstone, rot=(25, 0, 0), at=(-10, 20, 0))
    P_('blade', (9.5, 11, -26), (11.5, 15, -8), msteel, rot=(35, 0, 0), at=(10, 20, 0)); P_('hilt', (8, 9, -8), (13, 17, -6), gold_, rot=(35, 0, 0), at=(10, 20, 0))
    P_('shield', (-15, 5, -10), (-4, 19, -8), mstone); P_('shield_gem', (-11.5, 10, -11), (-7.5, 14, -10), gem)

if __name__ == '__main__':
    import animate
    M.save(HERE, animate.build(M, sys.modules[__name__]))
