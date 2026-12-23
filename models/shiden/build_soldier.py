#!/usr/bin/env python3
"""前衛 shiden_soldier: 光る鍬形の兜と面頬、段重ねの大袖の侍。稲妻をまとう刀。"""
from shiden import *
M = Model('shiden_soldier', 128, 2, SHADE_, uvh=96); C, S, bone = M.C, M.S, M.bone; M.pad = 1
GO, LE, IR, RD, DK = ember.GO, ember.LE, ember.IR, ember.RD, ember.DK; VOID = ember.VOID
SHR, SHL = np.array([4.6, 14.25, 0]), np.array([-4.6, 14.25, 0])
RAm, LAm = turnm((0, -1, 0), (.5, -.82, -.28)), turnm((0, -1, 0), (-.36, -.93, -.08)); RA, LA = euler(RAm), euler(LAm)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 8, 0)); bone('head', 'body', (0, 15, 0)); bone('right_arm', 'body', SHR, RA); bone('left_arm', 'body', SHL, LA)
bone('cloth_front', 'body', (0, 9, -2.75), (5, 0, 0)); bone('cloth_back', 'body', (0, 9, 2.5), (-7, 0, 0))
for s, n in ((1, 'right'), (-1, 'left')): bone(f'{n}_leg', 'root', (1.95 * s, 8, 0)); bone(f'cloth_{n}', 'body', (3.6 * s, 9, 0), (0, 0, 13 * s))
plate = iron(.22, '', .15); hi = iron(0, '', 1.0); dk = cloth(DK, .4)

# ---- 兜と面頬
def face(q):
    if q.face != 'north': return iron(.2, '', -.9)(q)
    ax = abs(q.x); lo = 18.25 + (ax - .75) * .22
    if .75 <= ax < 3.25 and lo <= q.y < lo + (1.1 if ax < 2.6 else .7): return glowc(5 if 1.1 <= ax < 2.7 else 3.8)
    return VOID
C('head', 'head_core', (-3.5, 15.25, -3.5), (3.5, 21, 3.5), face)
def menpo(q):
    if q.face == 'north' and abs(q.x) > 2.1 and (15.9 <= q.y < 16.4 or 16.9 <= q.y < 17.3): return VOID
    return iron(.1, '', .2)(q)
C('head', 'menpo', (-3.5, 15, -4.25), (3.5, 17.5, -3.25), menpo); S('head', 'menpo_cheek', (2, 17.25, -4.25), (3.75, 18.25, -3.25), hi, (0, 0, 12), (3, 17.5, -4))
C('head', 'menpo_nose', (-1.25, 15.25, -5), (1.25, 18, -4), iron(0, '', .7)); C('head', 'menpo_chin', (-1.75, 14.5, -4.75), (1.75, 15.5, -3.5), iron(0, '', 0)); C('head', 'menpo_top', (-.5, 17.75, -4.5), (.5, 18.75, -3.75), hi)
C('head', 'helm_dome', (-4.25, 20.5, -4.25), (4.25, 23.25, 4.5), iron(.25, '', -.35)); C('head', 'helm_dome2', (-3.25, 23.25, -3.25), (3.25, 24, 3.75), iron(.25, '', -.2)); C('head', 'helm_ridge', (-1, 22.5, -4.5), (1, 24.5, 4.75), iron(0, '', .6))
C('head', 'helm_band', (-4.9, 19.75, -4.9), (4.9, 21, 4.75), iron(0, 'm', .9))
def crest(q): return glowc(4.6 - .8 * abs(q.j - q.h / 2)) if q.face == 'north' and 1 <= q.i < 4 and 2 <= q.j < q.h - 2 and (q.i == 2 or 2 < q.j < q.h - 3) else silver(q)
C('head', 'crest', (-1.25, 19.5, -5.6), (1.25, 22.5, -4.7), crest)
hp = lambda y: glowc(1.6 + 3.2 * max(0, (y - 20.5)) / 6.5)
horn = lambda q: glowc(1.9 + 3 * (q.y - 20.5) / 6.5 + (rnd(q.i, q.j, q.n) - .5) * .8)
for k, (x0, x1, y0, y1) in enumerate([(1.25, 4, 20.75, 22), (2.75, 4.5, 21.75, 23.75), (3.5, 5.5, 23, 24.75), (4, 5.5, 24.5, 26), (3.75, 4.75, 25.75, 27.25)]): S('head', f'kuwagata_{k + 1}', (x0, y0, -5.45 + .03 * k), (x1, y1, -4.7 - .03 * k), horn)
sh = rows(IR, 4, RD, .1, 4)
for k, (y, o) in enumerate([(18.25, 0), (16.6, .55), (15, 1.1)]):
    S('head', f'shikoro_{k + 1}', (4.1 + o, y, -2.75 + .2 * k), (5.1 + o, y + 2, 4.6 + o), rows(IR, 4, None, .3 - .1 * k), (0, 0, 6), (4.1 + o, y + 2, 0)); C('head', f'shikoro_back_{k + 1}', (-4.2 - o, y, 4.1 + o), (4.2 + o, y + 2, 5.1 + o), rows(IR, 4, None, .1 - .1 * k), (-6, 0, 0), (0, y + 2, 4.5))
S('head', 'fukigaeshi', (4.5, 18.75, -4.1), (5.6, 20.25, -2.6), hi)
# ---- 鉢巻き: 後ろへなびく2本
rib = lambda q: ramp(RD, 2.2 + (rnd(q.i // 3, q.n, 3) - .5) * 1.4 + (.6 if q.j == 0 else 0)) if rnd(q.i, q.j, q.n, 2) > .06 else ramp(PK, 2)
C('head', 'knot', (-1, 19.6, 5.1), (1, 21.2, 6.4), rib)
def endcut(q):
    if q.face in ('east', 'west') and abs(q.j - q.h / 2 + .5) < 1 and q.z > zend - .75 or q.face == 'south': return None
    return rib(q)
for n, y, ya, xa in (('a', 20.7, -22, 14), ('b', 20.0, -38, -12)):
    bone(f'ribbon_{n}', 'head', (0, y, 6), (xa, ya, 0)); bone(f'ribbon_{n}2', f'ribbon_{n}', (0, y, 11.5), (-14 if n == 'a' else 16, 12, 0)); zend = 18.5
    C(f'ribbon_{n}', f'ribbon_{n}_1', (-.25, y - .9, 5.8), (.25, y + .85, 11.75), rib); C(f'ribbon_{n}2', f'ribbon_{n}_2', (-.24, y - 1.15, 11.25), (.26, y + 1.1, 18.5), endcut)

# ---- 胴
def cuirass(q):
    if q.face == 'north':
        ax = abs(q.x)
        if q.y < 11.75 and ax < 1.75: return ramp(IR, .4)
        if q.y < 12.25 and ax < 2.25: return ramp(IR, 3.2)
    return iron(.4, '', .25)(q)
C('body', 'under', (-3.25, 8, -2), (3.25, 15, 2), dk); C('body', 'cuirass', (-3.9, 11, -2.9), (3.9, 14.75, 2.9), cuirass); C('body', 'cuirass_low', (-3.6, 9.25, -2.6), (3.6, 11.25, 2.6), rows(IR, 2, RD, .1, 3)); C('body', 'scarf', (-2.75, 14.25, -3), (2.75, 15.75, 2.75), cloth(RD, .4))
S('body', 'strap', (2, 13.25, -3.3), (3, 15.25, 2.9), leather); S('body', 'strap_clasp', (1.85, 12.9, -3.6), (3.15, 14, -3), silver)
C('body', 'belt', (-4, 8.6, -3), (4, 10, 3), leather)
C('body', 'buckle', (-1.4, 8.3, -3.6), (1.4, 10.4, -2.9), lambda q: ramp(SI, .2) if q.face == 'north' and 2 <= q.i < 4 and 1 <= q.j < 3 else silver(q))
ks = rows(IR, 3, RD, .3, 4, PK)
C('cloth_front', 'kusazuri_front', (-2, 4.5, -3.35), (2, 9, -2.65), ks); S('cloth_front', 'kusazuri_fs', (2.2, 4.75, -3.1), (4.2, 9, -2.4), ks, (0, 0, 7), (2.5, 9, -2.8)); C('cloth_back', 'kusazuri_back', (-3.25, 4.5, 2.4), (3.25, 9, 3.1), ks); S('cloth_right', 'kusazuri_side', (3.5, 4.75, -2.1), (4.2, 9, 2.3), ks)

# ---- 肩と腕
def sleeve(q):
    if q.face in ('up', 'down'): return ramp(LE, 1)
    if q.y < 6.75: return leather(q)
    s = (q.y + (q.x if q.face in ('north', 'south') else q.z) * .35 * (1 if q.face in ('north', 'west') else -1)) % 1.75
    return tone(LE, (3, 1), 2)(q) if s < .6 and q.y < 11 else dk(q)
S('right_arm', 'arm', (3.25, 5, -1.4), (6, 14.75, 1.4), sleeve); S('right_arm', 'kote', (5.25, 6.75, -1.8), (6.6, 10.5, 1.8), framed(iron(.3, '', .3), SI)); S('right_arm', 'kote_front', (3.4, 7, -1.9), (5.4, 9.75, -1.3), iron(.1, '', .2))
for k in range(3): S('right_arm', f'sode_{k + 1}', (5.2 + .3 * k, 13.1 - 1.7 * k, -2.5), (6.5 + .3 * k, 15.4 - 1.7 * k, 2.5), rows(IR, 5, None, .5 - .15 * k, rim=PK if k == 2 else None), (0, 0, 10), (5.2, 15.4, 0))
S('right_arm', 'sode_top', (3.25, 14.4, -2.25), (6.25, 15.4, 2.25), iron(.3, '', .3), (0, 0, 10), (5.2, 15.4, 0))

# ---- 鞘 (左腰)
P = np.array([-4.6, 9.4, -2.5]); bone('scabbard', 'body', P, aim((-.42, -.52, .78), 0))
def T(name, w, d, a, z, p): C('scabbard', name, P + (-w, a, -d), P + (w, z, d), p)
T('saya', .6, .9, 0, 13, lambda q: ramp(RD, 1.1 + (rnd(q.i, q.j // 4, 3) - .5) * .8 + (.7 if q.i == 0 else 0))); T('saya_mouth', .85, 1.15, -.5, 1.25, silver); T('saya_cord', .8, 1.1, 2.5, 3.75, tone(PK, base=1)); T('saya_cap', .8, 1.1, 12, 13.5, iron(0, '', .6))

# ---- 刀: 握りが原点、刃は +Y、刃先は -Z
H = np.array([4.6, 5.9, 0]); BD = unitv((.7, -.36, -.6)); bone('sword', 'right_arm', H, euler(RAm.T @ basis(BD, (-.1, 1, .1)))); BL = [2.5, 13.5]
def K(name, a, z, paint, b='sword'): C(b, name, H + a, H + z, paint)
K('tsuka', (-.45, -3.5, -.6), (.45, 2, .65), lambda q: ramp(PK, 1.2) if (q.j + (q.i % 2) * 2) % 4 < 1 else ramp(RD, .9)); K('tsuka_cap', (-.6, -4, -.75), (.6, -3.25, .8), silver); K('tsuba', (-.75, 1.75, -1.75), (.75, 2.5, 1.75), silver)
def blade(q):
    if q.face in ('up', 'down'): return glowc(4)
    u = (q.y - H[1] - BL[0]) / (BL[1] - BL[0]); e = q.z - H[2]
    if q.face == 'north': return glowc(4.9)
    if q.face == 'south': return ramp(ember.LV, .6)
    if e < -.5: return glowc(4.3 + .6 * u)
    n = noise(q, 3, 2)
    if abs(e - .25 - .8 * (abs((q.y * .55) % 2 - 1) - .5)) < .3 and rnd(q.j // 3, 5) > .25: return glowc(4.9)
    return glowc(1.1 + 1.7 * u + 1.1 * (n - .5)) if e < .6 else glowc(.4 + 1.6 * u)
K('blade', (-.25, BL[0], -1.25), (.25, BL[1], 1), blade); K('blade_t1', (-.24, BL[1], -1.25), (.26, BL[1] + 1, .25), blade); K('blade_t2', (-.25, BL[1] + 1, -1.25), (.25, BL[1] + 2, -.5), blade); K('habaki', (-.45, 2.4, -1.4), (.45, 3.25, 1.1), brass)
bone('spark_a', 'sword', H + (0, 5, 0)); bone('spark_b', 'sword', H + (0, 10, 0))
bolt(M, 'spark_a', 'arc_a', [H + p for p in ((.2, 3.5, .8), (.9, 4.2, 2.2), (.3, 5.8, 2.6), (1.1, 6.6, 3.2), (-.2, 7.8, 2.2), (.4, 8.6, 1))]); bolt(M, 'spark_b', 'arc_b', [H + p for p in ((-.2, 6.5, -1), (-1.2, 7.4, -2.6), (-.2, 9.2, -3), (-1, 10.6, -3.4), (.3, 11.6, -2.2), (0, 12.2, -1.2))])
bolt(M, 'spark_b', 'arc_c', [H + p for p in ((.2, 10, .8), (1, 11, 2), (.1, 12.4, 2.2), (.8, 13.2, 1.2))])

# ---- 脚
def leg(q):
    if q.y < 5 and q.face != 'north' and (q.y + q.i * .12) % 1.75 < .6: return leather(q)
    return dk(q)
S('right_leg', 'leg', (.45, .75, -1.5), (3.45, 8.5, 1.5), leg); S('right_leg', 'shin', (.35, 1.5, -2.1), (3.55, 4.75, -1.1), iron(.45, '', .2)); S('right_leg', 'knee', (.25, 4.5, -2.5), (3.65, 6.75, -1.1), iron(.1, '', .75)); S('right_leg', 'thigh_plate', (3.1, 3, -1.25), (3.8, 6.25, 1.25), iron(.4, '', 0))
S('right_leg', 'boot', (.2, 0, -2.4), (3.7, 1.75, 1.9), iron(.5, '', -.1)); S('right_leg', 'boot_toe', (.35, 0, -3.1), (3.55, 1.25, -2.3), iron(.3, '', .3))
if __name__ == '__main__':
    import shiden_small
    settle(M).save(HERE + '/shiden_soldier', shiden_small.soldier(M) if '--rest' not in sys.argv else ())
