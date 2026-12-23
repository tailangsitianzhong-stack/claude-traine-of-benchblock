#!/usr/bin/env python3
"""守護者 shiden_seraph: 金縁の黒鉄の騎士。石の骨組みに稲妻の走る羽板の翼と、左手の長い結晶の槍。1ユニット = 1ドット。"""
from shiden import *
ember.BIG = True
M = Model('shiden_seraph', 256, 2, SHADE_, uvh=256); bone = M.bone; M.pad = 1
def C(*a, **k): M.C(*a, **{'dens': 1, **k})
def S(*a, **k): M.S(*a, **{'dens': 1, **k})
def X(b, n, p, d, w, L, tip=None, tw=20): cryst(M, b, n, p, d, w, L, tip, tw, 1, dens=1)
GO, LE, IR, RD, DK, LV = ember.GO, ember.LE, ember.IR, ember.RD, ember.DK, ember.LV; VOID = ember.VOID
HIP, KN, SH, EL = (6, 26, 0), (7.5, 15, -.5), (12, 42, 0), (15.5, 32, .5)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 27, 0)); bone('chest', 'body', (0, 32, 0)); bone('head', 'chest', (0, 45, -.5)); bone('core', 'chest', (0, 38, -8))
for s, n, a, f in ((1, 'right', (4, 0, 9), (20, 0, -12)), (-1, 'left', (14, 0, -20), (64, 0, -10))):
    bone(f'{n}_arm', 'chest', (SH[0] * s, *SH[1:]), a); bone(f'{n}_pauldron', 'chest', (SH[0] * s, *SH[1:]), a); bone(f'{n}_forearm', f'{n}_arm', (EL[0] * s, *EL[1:]), f)
    bone(f'{n}_leg', 'root', (HIP[0] * s, *HIP[1:]), (0, 0, 8 * s)); bone(f'{n}_shin', f'{n}_leg', (KN[0] * s, *KN[1:]), (0, 0, -8 * s)); bone(f'{n}_foot', f'{n}_shin', (7.5 * s, 4.5, 0)); bone(f'cloth_{n}', 'body', (7.5 * s, 27, 0), (0, 0, 9 * s))
    bone(f'wing_{n}', 'chest', (4.5 * s, 41, 6), (0, -14 * s, 0)); bone(f'wing_{n}_b', f'wing_{n}', (19 * s, 58, 7.5), (0, -8 * s, 0))
bone('cloth_front', 'body', (0, 26, -6), (4, 0, 0)); bone('cloth_back', 'body', (0, 26, 5.5), (-8, 0, 0))
steel, hi, low = iron(.25, '', .1), iron(.05, '', .75), iron(.2, '', -.9); gold_ = brass; mail = lambda q: ramp(DK, .5 + 1.4 * ((q.i + q.j // 2) % 2) + .5 * (rnd(q.i, q.j, q.n) - .5)); fr = framed(iron(.3, '', .15))
def gtrim(paint, top=0, bot=0, side=0):
    def f(q):
        e, t, b = edge(q); return gold_(q) if q.face not in ('up', 'down') and (t < top or b < bot or e < side) or q.face == 'up' and min(e, t, b) < side else paint(q)
    return f
# ---- 兜: T字の覗き穴、金の鶏冠、耳の羽根
def face(q):
    if q.face == 'north' and 1.25 <= abs(q.x) < 4.5:
        lo = 48.4 + (abs(q.x) - 1.25) * .25
        if lo <= q.y < lo + 1.6: return glowc(5 if abs(q.x) < 3.75 else 3.6)
    return VOID if q.face == 'north' else steel(q)
C('head', 'head_core', (-5, 44, -5), (5, 53.5, 4.5), face, dens=2)
def cheek(q): return gold_(q) if q.face == 'north' and (abs(q.x) < 2.5 or q.y > 47) or q.face in ('east', 'west') and q.y > 47 and q.z < -5 else iron(.1, '', .35)(q)
S('head', 'cheek', (1.5, 43, -6.5), (5.75, 48, -4.5), cheek, dens=2); S('head', 'helm_side', (4.75, 43, -4.5), (6, 53, 4.75), iron(.2, 'c', .1)); C('head', 'helm_back', (-5, 43, 4.25), (5, 53, 5.5), steel)
C('head', 'brow', (-6.25, 51, -6.75), (6.25, 53.5, 5.75), gold_, dens=2); C('head', 'brow_v', (-1, 49.75, -6.9), (1, 51.5, -6), gold_, dens=2); C('head', 'dome', (-5.5, 53.5, -5.5), (5.5, 57, 5), iron(.25, '', .2)); C('head', 'dome_top', (-4.25, 57, -4.25), (4.25, 58.5, 4), iron(.25, '', .35))
C('head', 'crest', (-1.25, 53, -7), (1.25, 60, 4.75), gold_, dens=2); C('head', 'brow_gem', (-1.75, 51.25, -7.9), (1.75, 55, -6.5), gemp(wide=1), dens=2); S('head', 'ear', (6, 48.75, -1.75), (7.25, 53, 2), gold_, dens=2)
fe = tone([(108, 104, 128), (150, 146, 172), (186, 180, 206), (216, 208, 230)], (1, 3), 1.9)
for k, (y, z, L, a) in enumerate([(52.5, 0, 13, 8), (51.5, 1.75, 10.5, 17), (50.5, 3.25, 8, 28), (49.5, 4.5, 5.5, 40)]): S('head', f'plume_{k + 1}', (6.4 + .2 * k, y, z - 1), (7.4 + .2 * k, y + L, z + 1.5), fe, (a, 0, -9 - 2 * k), (6.75, y, z))
# ---- 胸
def breast(q):
    if q.face == 'north':
        ax = abs(q.x)
        if q.y < 34.5 + ax * .28 and q.y > 33 + ax * .28: return gold_(q)
        if q.y <= 33 + ax * .28: return steel(q)
        for s in (1, -1):
            for (x0, y0), (x1, y1) in (((3.5, 38), (6, 39.5)), ((6, 39.5), (6.5, 42)), ((6, 39.5), (8.5, 40)), ((3.5, 36.5), (6.5, 36.8))):
                u = max(0, min(1, ((ax - x0) * (x1 - x0) + (q.y - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2)))
                if max(abs(ax - x0 - u * (x1 - x0)), abs(q.y - y0 - u * (y1 - y0))) < .45: return glowc(3.6)
    return iron(.3, '', .15)(q)
C('chest', 'breast', (-9.5, 33, -6), (9.5, 43.5, 5.5), breast, dens=2); S('chest', 'pec', (.75, 36.5, -7), (8.75, 42, -5.5), veins(iron(.25, '', .4), [[(s * a, b) for a, b in l] for s in (1, -1) for l in ([(3.2, 38), (5.5, 39.2), (6, 41.2)], [(5.5, 39.2), (7.8, 38.6)])], .3), dens=2)
C('chest', 'plackart', (-6.5, 30.5, -5.75), (6.5, 34, 4.5), iron(.2, '', 0)); C('chest', 'plackart_v', (-3.5, 29.5, -6.5), (3.5, 33, -5), lambda q: None if q.face in ('north', 'south') and q.y < 29.5 + abs(q.x) * .7 else hi(q)); C('body', 'waist', (-6, 26, -4), (6, 32, 4), mail)
def core(q):
    ax, ay = abs(q.x), abs(q.y - 38); k = ax / 3.6 + ay / 5.2
    if k > 1 or q.face not in ('north', 'south'): return None
    return gold_(q) if k > .7 or q.face == 'south' else glowc(5.2 - 4.6 * k + (.8 if q.x > 0 and q.y > 38 else 0))
C('core', 'core', (-3.75, 32.5, -8.5), (3.75, 43.5, -7.5), core, dens=2); C('core', 'core_in', (-1, 36.5, -9), (1, 39.5, -8.4), lambda q: glowc(5), dens=2)
C('chest', 'gorget', (-5.5, 42.5, -5.5), (5.5, 45.5, 5), hi); S('chest', 'strap', (5, 41.5, -6.5), (7.5, 44.5, 5), leather); S('chest', 'strap_clasp', (4.75, 40.5, -7.75), (7.75, 43.25, -6.25), gemp(wide=1), dens=2); C('chest', 'back_plate', (-7, 34, 5), (7, 43, 7), framed(iron(.3, '', 0)))
# ---- 帯と腰
C('body', 'belt', (-7.75, 25.5, -5.5), (7.75, 29, 5.5), studs(leather, GO, 4)); C('body', 'buckle', (-3, 24.75, -7.25), (3, 29.75, -5.25), gemp(wide=2), dens=2)
cl = cloth(RD, .5, 0, 1)
C('cloth_front', 'tabard', (-4.5, 8, -6.5), (4.5, 26, -5.5), torn(lambda q: ramp(RD, 1.2 + 1.3 * abs(math.sin(q.x * .9)) + (rnd(q.i, q.j // 4, q.n) - .5) * .5), 8, 6, 1, 3)); C('cloth_back', 'cloth_back', (-8, 7, 5), (8, 26.5, 6), torn(cl, 7, 6, 1, 4))
def tas(b, n, a, z): S(b, n, a, z, fr, dens=2)
tas('cloth_right', 'tasset_a', (3.5, 21, -7.25), (10, 27.5, -5)); tas('cloth_right', 'tasset_b', (4.25, 15.5, -6.75), (10.5, 21.75, -4.75)); tas('cloth_right', 'tasset_side_a', (8.75, 21, -5), (10.75, 27.5, 5)); tas('cloth_right', 'tasset_side_b', (9.25, 15.5, -4.75), (11, 21.75, 5)); S('cloth_right', 'side_cloth', (7.5, 8, -4.5), (8.5, 22, 5), torn(cl, 8, 6, 1, 5)); S('cloth_right', 'front_cloth', (4, 8.5, -5.25), (8.5, 22, -4.25), torn(cl, 8.5, 6, 1, 6))
# ---- 脚
S('right_leg', 'thigh', (2.75, 14, -3.5), (9.75, 26, 3.75), mail); S('right_shin', 'shin', (3.75, 4, -4), (10.75, 15.5, 4), iron(.35, '', .1)); S('right_shin', 'knee', (3.25, 11, -5.75), (10.5, 18, -3), framed(iron(.2, '', .2)), dens=2); S('right_shin', 'knee_tip', (5.25, 9.25, -5.25), (8.5, 11.25, -3.5), gold_, dens=2); S('right_shin', 'ankle', (3.25, 4.5, -4.75), (11.25, 6.75, 4.5), gold_, dens=2)
S('right_foot', 'foot', (3.25, 0, -5.5), (11.25, 4.75, 5), iron(.25, '', .1)); S('right_foot', 'toe', (3.75, 0, -8.75), (10.75, 3.5, -5), iron(.1, '', .5)); S('right_foot', 'sole', (3, 0, -9), (11.5, 1, 5.25), low)
# ---- 肩と腕
PR = dict(rot=(0, 0, -8), origin=(12, 43, 0))
vb = [[(9, 45), (11.5, 43), (13, 43.6), (15, 41.4), (18.5, 42)], [(13, 43.6), (14, 45.6)]]
S('right_pauldron', 'pauldron', (7.5, 39, -6), (18, 47, 6), veins(iron(.3, '', .25), vb, .45), dens=2, **PR); S('right_pauldron', 'pauldron_rim', (8.5, 37.25, -6.75), (18.75, 39.75, 6.75), gold_, dens=2, **PR); S('right_pauldron', 'pauldron_edge', (6.5, 40, -6.75), (8.75, 48.25, 6.75), gold_, dens=2, **PR); S('right_pauldron', 'pauldron_low', (9.5, 34.25, -5), (18, 37.5, 5), framed(iron(.2, '', 0)), dens=2, **PR)
S('right_arm', 'upper', (10, 31, -3.25), (16.75, 41, 3.25), mail)
def fore(q): return glowc(3.8) if q.face in ('east',) and abs(q.j - q.h * .45) < 1 and rnd(q.i, 3) > .3 else iron(.25, '', .15)(q)
S('right_forearm', 'fore', (11.5, 21.5, -3.75), (19, 32.5, 4), iron(.25, '', .15)); S('right_forearm', 'cuff', (11, 21, -4.25), (19.5, 23, 4.5), gold_, dens=2); S('right_forearm', 'fore_top', (11, 30.5, -4.25), (19.5, 32.75, 4.5), hi)
S('right_forearm', 'guard', (18.25, 24, -3), (20.5, 33.5, 3.5), lambda q: glowc(3.9) if q.face == 'east' and (abs(q.j - 6) < 1.5 and 4 <= q.i < q.w - 4 or abs(q.i - q.w / 2 + .5) < 1.2 and 6 <= q.j < 12) else framed(iron(.2, '', .2), wide=2)(q), dens=2)
gl = iron(.1, '', -.2); S('right_forearm', 'hand', (12, 15, -3), (18.5, 21.25, 3.25), gl); S('right_forearm', 'fingers', (11.75, 14.25, -4.75), (18.25, 18.5, -2.5), lambda q: ramp(IR, .3) if q.face in ('north', 'down') and q.i % 2 == 1 else gl(q)); S('right_forearm', 'thumb', (11, 17, -4.5), (13, 21, -2), gl); S('right_forearm', 'hand_plate', (18, 15.5, -2.5), (19.25, 21, 2.75), framed(iron(.1, '', .2)), dens=2)
# ---- 翼: (x, y) 平面に並べる。a: 向き (度)
def E(b, n, p, a, L, w, z0, th, paint, dens=1): S(b, n, (p[0], p[1] - w / 2, z0), (p[0] + L, p[1] + w / 2, z0 + th), paint, (0, 0, a), (p[0], p[1], z0), dens=dens)
STN = [(40, 38, 48), (60, 57, 67), (82, 79, 88), (108, 104, 112)]; MOS = [(74, 70, 58), (98, 90, 66), (120, 110, 78)]
def bar(q):
    if q.face not in ('up', 'down') and noise(q, 3.5, 4) < .33: return ramp(MOS, 2 * rnd(q.i, q.j, q.n))
    return ramp(STN, 1.6 + (.9 if q.j == 0 and q.face != 'down' else -.8 if q.j == q.h - 1 else 0) + (rnd(q.i // 3, q.j, q.n) - .5))
def feather(b, n, p, a, L, w, z, seed, tip=.34, th=1.5):
    """羽板: 根元は苔のついた石、先は紫に光る。稲妻のすじが走る"""
    ang = math.radians(a); d = np.array([math.cos(ang), math.sin(ang)]); n_ = max(3, round(L / 4)); V = [(p[0] + L * (.14 + .74 * k / n_), p[1] + w * ((.27 if k % 2 else -.25) * (.5 + .9 * rnd(k, seed, 2)))) for k in range(n_ + 1)]; k = n_ // 2; B = [V[k], (V[k][0] + L * .1, p[1] + w * .42), (V[k][0] + L * .17, p[1] + w * .3)]
    def f(q):
        u = (q.x - p[0]) / L; v = q.y - p[1]; e = edge(q); jag = .1 * (rnd(int(v + 9), seed, 3) - .5)
        if tip > .2 and q.face in ('north', 'south') and (near(V, q.x, q.y) < .3 or seed % 2 and near(B, q.x, q.y) < .26): return glowc(4.2)
        if u > 1 - tip + jag: return glowc(.2 + 2.9 * (u - 1 + tip) / tip + (rnd(q.i // 4, q.j // 2, q.n) - .5) * .8 + (.6 if min(e) == 0 else 0))
        if q.face in ('north', 'south') and noise(q, 6, 4) < .24: return ramp(MOS, 1.8 * rnd(q.i // 2, q.j // 2, q.n))
        k = max(0, (u - .4) * 1.5); return mix(ramp(STN, 1.4 + (.9 if e[1] < 2 else -.8 if e[2] < 2 else 0) + (rnd(q.i // 5, q.j // 2, q.n) - .5) * .8), ramp(LV, .2), min(.7, k))
    E(b, n, p, a, L, w, z, th, f, 2); r = np.array(p) + d * (L - .02); g = lambda q: glowc(3.2 + (rnd(q.i // 2, q.j // 2, q.n) - .5))
    if tip > .2: E(b, n + '_t', r + np.array([-d[1], d[0]]) * w * .14, a, 2.5, w * .6, z + .02, th - .04, g, 2)
w, wb = 'wing_right', 'wing_right_b'; J = (19, 58); Eo = (35, 43)
E(w, 'wing_root', (4, 40), 48, 12, 6, 6, 3.5, bar); E(w, 'wing_arm', (10.5, 47.5), 52, 13.5, 5.5, 6.2, 3.2, bar)
ao = math.degrees(math.atan2(Eo[1] - J[1], Eo[0] - J[0])); E(wb, 'wing_spar', J, ao, 22, 5, 5.8, 3.6, bar); E(wb, 'wing_cap', (J[0] - 3.4, J[1] + .2), ao, 7, 7.5, 5.2, 4.8, framed(lambda q: framed(bar, STN)(q) if 2 <= min(edge(q)) else bar(q), STN)); E(wb, 'wing_end', (Eo[0] - 1.6, Eo[1] + 1.4), ao, 4, 6.5, 5.4, 4.4, bar)
for n, P, L, s in ((w, [((7, 42.5), -80, 14, 4.5), ((10.5, 46.5), -78, 19, 5), ((14.5, 51), -77, 23, 5)], 1, 1), (wb, [((19, 54.5), -76, 28, 5.5), ((23.5, 51.5), -74, 30, 5.5), ((28, 48), -72, 31, 5.5), ((32, 44.5), -70, 32, 5.5), ((35.5, 42), -72, 29, 5)], 1, 1)):
    for k, (p, a, L, wd) in enumerate(P): feather(n, f'feather_{n[-1]}{k + 1}', p, a, L, wd, 7.6 + .35 * (k % 3), k + (3 if n == wb else 0))
for n, P in ((w, [((9, 44.5), -76, 10, 5), ((13, 49.5), -74, 12, 5)]), (wb, [((17.5, 55), -73, 14, 5.5), ((22, 53), -70, 15, 5.5), ((26.5, 49.5), -68, 15, 5.5), ((31, 46), -66, 14, 5)])):
    for k, (p, a, L, wd) in enumerate(P): feather(n, f'covert_{n[-1]}{k + 1}', p, a, L, wd, 6.4 + .3 * (k % 2), k + 11, .12, 1.2)
for s, n in ((1, 'right'), (-1, 'left')):
    for k, (x, y, d, wd, L) in enumerate([(19.5, 61.5, (.35, 1), 3, 6), (24.5, 55.8, (.15, 1), 3, 5), (29, 51, (.25, 1), 2, 4), (34.5, 46.5, (.7, 1), 2, 4)]): X(f'wing_{n}_b', f'wing_cr_{n[0]}{k + 1}', (s * x, y, 7.6), (s * d[0], d[1], 0), wd, L, None, 15 + 20 * k)
# ---- 槍: 左手で立てる。握りが原点、+Y が穂先
def world(b):
    ch = []
    while b: ch.append(b); b = M.bones[b]['parent']
    R, t = np.eye(3), np.zeros(3)
    for n in reversed(ch): o, pa = np.array(M.bones[n]['origin']), M.bones[n]['parent']; t = t + R @ (o - (np.array(M.bones[pa]['origin']) if pa else 0)); R = R @ rot(M.bones[n]['rot'])
    return R, t
H = np.array([-15.25, 17.5, -2.]); R, t = world('left_forearm'); hand = t + R @ (H - np.array(M.bones['left_forearm']['origin'])); W = basis((-.1, 1, -.04), (0, 0, 1)); bone('spear', 'left_forearm', H, euler(R.T @ W)); print('槍の手', hand.round(1)); YB = -hand[1] / W[1, 1] + .3
def K(n, hw, y0, y1, paint, b='spear', hz=None, r=(0, 0, 0), o=None, **k): hz = hz or hw; C(b, n, H + (-hw, y0, -hz), H + (hw, y1, hz), paint, r, [float(v) for v in H + (o or (0, 0, 0))], **{'dens': 2, **k})
def shaft(q): y = q.y - H[1]; return ramp(RD, .5 if int(q.y * 2 + (q.x + q.z) * 1.4) % 5 == 0 else 1.7) if y > -9 else ramp(RD, .7 + (rnd(q.i, q.j // 3) - .5) * .7)
yb = round(YB + 8); K('shaft', 1.25, yb, 18, shaft); K('butt_ring', 2, yb - 1.5, yb + 1, gold_)
cg = lambda y0, y1: (lambda q: crystal_paint(CR, H[1] + y0, H[1] + y1)(q)); bp = crystal_paint(CR, H[1] + yb - 1, H[1] + YB - 1)
K('butt_a', 1.25, yb - 4, yb - 1.4, bp); K('butt_b', 1.75, yb - 5.6, yb - 3, bp); K('butt_c', 1, yb - 7.2, yb - 5.5, bp); K('butt_d', .5, YB, yb - 7, bp)
K('socket', 2, 16.5, 19, gold_); K('socket_b', 2.6, 19, 25.5, lambda q: glowc(4.6 - .4 * abs(q.i - 5)) if q.face in ('north', 'south') and 3 <= q.i < q.w - 3 and 3 <= q.j < q.h - 3 else gold_(q)); K('socket_c', 1.5, 25.5, 27.5, gold_)
def pt(n, x0, x1, y0, y1, th, paint, r=0, o=None): C('spear', n, H + (x0, y0, -th / 2), H + (x1, y1, th / 2), paint, (0, 0, r), [float(v) for v in H + (*(o or (0, 0)), 0)], dens=2)
def crys(q):
    u = (q.y - H[1] - 25) / 27; x = q.x - H[0]
    if q.face in ('north', 'south') and abs(x - 1.1 * math.sin(u * 13) * (.5 + .5 * math.sin(u * 31))) < .4 and .08 < u < .85: return glowc(5)
    return glowc(1.3 + 2.5 * u + (.9 if x > 1.4 else -.4 if x < -1 else .2) + (rnd(q.i // 2, q.j // 2, q.n) - .5) * 1.1)
for s, n in ((1, 'a'), (-1, 'b')):
    g = lambda q: glowc(1.7 + 2.4 * (q.y - H[1] - 22) / 11 + (rnd(q.i, q.j, q.n) - .5) * .8); q = lambda a, b: (min(s * a, s * b), max(s * a, s * b)); pt(f'wing_{n}1', *q(2, 5.5), 22, 25, 1.8, g); pt(f'wing_{n}2', *q(4.5, 7), 23.5, 28, 1.6, g); pt(f'wing_{n}3', *q(6, 7.5), 27.5, 31.5, 1.4, g); pt(f'wing_{n}4', *q(3, 4.5), 20.5, 23, 1.4, g)
for k, (hw, y0, y1, th) in enumerate([(2, 26.5, 30, 2.4), (3, 29.5, 44, 2), (2.25, 43.9, 47.5, 1.9), (1.5, 47.4, 50, 1.8), (.75, 49.9, 52.5, 1.6)]): pt(f'blade_{k + 1}', -hw, hw, y0, y1, th, crys)
pt('blade_ridge', -.6, .6, 29, 46, 3, lambda q: glowc(3.8 + rnd(q.j // 2, 3))); pt('blade_spur', -4.25, -2.9, 34, 38, 1.4, crys, 0)
bone('spark_a', 'spear', H + (0, 34, 0)); bone('spark_b', 'spear', H + (0, 42, 0))
bolt(M, 'spark_a', 'arc_a', [H + p for p in ((-2.5, 30, -1), (-5.5, 32, -1.6), (-4.2, 34.5, -1), (-6.8, 37, -1.4), (-5, 40, -.6), (-2.8, 41.5, -1))], .75); bolt(M, 'spark_b', 'arc_b', [H + p for p in ((2.8, 33, -1), (5.8, 34.5, -1.4), (4.6, 37.5, -.8), (6.6, 40, -1.2), (4.4, 43, -.6), (2.2, 44, -1))], .75)
# ---- 演出: 落雷 (床から空へ立つ稲妻。ふだんは胸の中に隠す)
thunder(M, 'fx_bolt', (0, 34, 0), 5, [(0, 0, 74, 4.5, 3), (4, 2, 44, 2.6, 7), (-5, -2, 36, 2.6, 9), (13, 3, 13, 2.5, 4), (-13, 5, 12, 2.5, 6), (2, -14, 13, 2.5, 8), (-7, 13, 11, 2.5, 5), (9, -11, 10, 2.5, 12)])
if __name__ == '__main__':
    import shiden_big
    settle(M).save(HERE + '/shiden_seraph', shiden_big.seraph(M) if '--rest' not in sys.argv else ())
