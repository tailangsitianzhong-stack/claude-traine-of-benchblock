"""霧シリーズの防具4点 (頭巾・胸・脚・靴) と、全部着せた見本。使い方: python3 build_mist.py [helmet chestplate leggings boots set ...]"""
from clothkit import *
TL = [(14, 22, 36), (24, 40, 55), (34, 66, 76), (49, 97, 99), (74, 132, 125), (118, 174, 160)]            # 青緑の布
PU = [(20, 18, 38), (36, 34, 62), (52, 52, 88), (74, 72, 112), (102, 96, 138), (138, 130, 168)]             # 布の紫の所
SV = [(34, 39, 45), (66, 74, 81), (103, 112, 118), (142, 151, 155), (182, 190, 192), (224, 230, 229)]       # 銀
SC = [(22, 32, 38), (48, 64, 70), (82, 102, 107), (120, 141, 143), (164, 183, 181), (212, 225, 220)]        # うろこ (青みの銀)
LT = [(24, 18, 18), (46, 35, 32), (72, 56, 48), (98, 79, 66), (128, 105, 88), (158, 134, 114)]              # くすんだ革
GL = [(8, 74, 94), (18, 132, 150), (48, 196, 200), (130, 244, 230), (226, 255, 250)]                        # 光る石
FE = [(18, 16, 22), (36, 32, 42), (58, 52, 65), (84, 77, 92), (112, 105, 120)]                              # 黒い羽
TR = [(13, 19, 22), (25, 35, 37), (40, 54, 54), (60, 76, 73), (82, 98, 92)]                                 # ズボン
FI = lambda q: clip(.55 * (q.z > 3) + .06 * abs(q.x) + .05 * (24 - q.y if q.y < 24 else 0) - .2 - .06 * q.x)
cl = lambda k, bow=0, base=3.1, amp=1., warp=.35, m=FI: cloth(TL, k, bow, base, amp, warp, PU, m)
sv, lt = metal(SV, 2.7), lambda b=2.1, s=True: leather(LT, b, s)
edge = lambda q: ramp(SV, 3.0 + n2(q) * .9 + side(q) * .3)
def bottle(M, b, n, c):
    """緑の薬が入ったガラスびん"""
    c = V(*c)
    def g(q):
        if q.face in ('up', 'down'): return ramp(GL, 2.6)
        v = up(q) / q.h
        if border(q) == 0: return (168, 214, 214) if q.i == 0 or q.j == 0 else (92, 146, 160)
        return glow([(18, 104, 84), (40, 168, 126), (104, 226, 170), (196, 255, 220)], 1.2 + 1.4 * v + n1(q) * .8 + (.9 if q.i == 2 else 0)) if v < .62 else (126, 176, 196) if (q.i + q.j) % 4 else (206, 236, 238)
    M.C(b, n, c - V(1, 1, 1), c + V(1, 1, 1), g, dens=4); M.C(b, n + '_n', c + V(-.5, .9, -.5), c + V(.5, 1.9, .5), lambda q: (190, 222, 224) if q.i == 0 else (120, 168, 182), dens=4); M.C(b, n + '_r', c + V(-.75, 1.8, -.75), c + V(.75, 2.3, .75), sv, dens=4); M.C(b, n + '_k', c + V(-.45, 2.2, -.45), c + V(.45, 2.9, .45), lambda q: ramp([(74, 42, 24), (120, 74, 42), (164, 108, 64)], 1.2 + side(q) + n1(q)), dens=4)

def helmet(M):
    M.snap = True; H = 'head'; C = M.C; hood(M, cl, edge); s = len(M.cubes)
    # 額の横の銀の巻き飾り、耳の羽飾り
    C(H, 'brow', (2.6, 29.9, -6.1), (4.6, 30.4, -5.6), sv, dens=4); M.bar(H, 'curl_a', (1.6, 30.0, -6.2), (2.9, 31.0, -6.2), .75, .5, sv, Z, dens=4); M.bar(H, 'curl_b', (2.7, 30.4, -6.15), (2.6, 32.0, -6.15), .5, .5, sv, Z, dens=4); M.bar(H, 'brow_d', (4.4, 30.1, -5.95), (5.3, 28.6, -5.95), .5, .5, sv, Z, dens=4)
    m = V(5.75, 29.0, -2.6)
    for k, a in enumerate((0, 45)): M.put(H, f'med_{k}', m - V(.4 + .03 * k, 1.0, .9), m + V(.4 + .03 * k, 1.0, .9), sv, None, (a, 0, 0), m.tolist(), dens=4)
    o = m + V(.4, 0, 0); C(H, 'med_g', o - V(.25, .5, .5), o + V(.25, .5, .5), gemside(GL), dens=4); C(H, 'med_s', (5.3, 27.4, -3.4), (5.8, 28.4, 2.4), lt(2.2), dens=4)
    for k, (d, L, w, O) in enumerate((((.42, 1, .2), 7.0, 2.0, (.5, -.1, -1)), ((.75, .75, .45), 5.0, 1.75, (.5, -.2, -1)), ((.3, 1, .75), 4.5, 1.5, (1, -.1, -.5)))): u = unit(d); p = m + V(.1, .3, .15 * k); M.bar(H, f'plume_{k}', p, p + u * L, w, .5, feather(SV, L, w, 2.9), O, dens=4)
    M.mirror(s); gem(M, H, 'gem', (0, 30.6, -6.45), 3.0, 4.5, 1.1, SV, GL); scarf(M, cl)
    M.bone('motes', H, (0, 30, 0)); motes(M, 'motes', 'mote', ((7.4, 31.5, -2.0), (-3.0, 34.6, -6.6), (-7.8, 28.6, 2.0), (2.4, 33.2, 7.4), (5.2, 27.0, -6.6)), GL)

def chestplate(M):
    M.snap = True; B = 'body'; C = M.C; s = len(M.cubes); A = 'right_arm'; G = 'right_leg'
    C(A, 'sleeve', (4, 15.6, -2), (8, 24, 2), cloth(TR, (.2, .5, .2), 0, 1.7, .7), inflate=.35, dens=4); C(A, 'cuff', (3.7, 14.8, -2.6), (8.8, 17.4, 2.6), fray(cloth(TR, (.2, .5, .2), 0, 2.2, .7), .8), dens=4); C(A, 'armband', (3.6, 17.2, -2.7), (8.7, 18.5, 2.7), lt(2.4), dens=4)
    # 肩: 黒い羽を重ね、その下に銀の縁の板2枚
    P = plate(SC, SV, base=1.6); pads(M, P, metal(SV, 3.0), 'bc'); fl = lambda q: ramp(FE, 1.6 + side(q) * .8 + (.9 if (q.i + (q.j // 3) * 2) % 5 == 0 else 0) - (.8 if q.j % 3 == 2 else 0) + n1(q) * .6); turn(M, A, 'down', (7.0, 23.2, 0), (4.2, 2.5, 6.6), fl, -20)
    for k, (a, L, y, z) in enumerate(((4, 6.2, 24.3, -3.2), (-16, 6.6, 23.6, -3.5), (-38, 5.6, 22.9, -3.8))):
        for sz, nm in ((1, 'f'), (-1, 'b')): d = V(cos(a), sin(a), 0); p = V(4.9 + .3 * k, y, z * sz); M.bar(A, f'fe_{nm}{k}', p, p + d * L, 2.0, .5, feather(FE, L, 2, 2.0 + .35 * k, .35), (.1, .25, -sz), None, dens=4)
    for k, (z, L, a) in enumerate(((-1.9, 6.4, -8), (0, 7.0, -2), (1.9, 6.4, -8))): d = V(cos(a), sin(a), .08 * z); p = V(5.2, 24.7, z); M.bar(A, f'fe_t{k}', p, p + d * L, 2.25, .5, feather(FE, L, 2.25, 2.4, .35), (.15, 1, 0), None, dens=4)
    # 首と肩を包む布
    C(B, 'neck_s', (3.9, 21.7, -3.55), (5.3, 24.7, 3.65), cl((0, .55, .1), 0, 3.0), dens=4); C(B, 'loop', (2.6, 11.0, -4.15), (3.1, 13.5, -3.65), sv, dens=4); M.bar(B, 'hang', (4.6, 9.4, -4.65), (3.0, 11.6, -4.35), .75, .5, sv, Z, dens=4)
    bottle(M, G, 'bottle', (6.5, 9.3, -2.6)); M.bar(G, 'sling', (6.0, 8.0, -4.55), (2.8, 9.5, -4.75), 1.25, .5, lt(2.4), Z, dens=4)
    tasset(M, lambda u, y, q: scales(SC, u, y, q), edge, lambda q: ramp(LT, 1.9 + n2(q) * .9 - (1. if q.i % 5 == 0 else 0)), d=1.3); M.put(G, 'tasset_e', (1.2, 6.8, -4.75), (1.9, 11.4, -4.25), edge, None, (0, 0, 7), (2.0, 11.5, 0), dens=4); M.mirror(s)
    def torso(q):
        if q.face in ('up', 'down'): return ramp(LT, .8)
        if q.face not in NS: return scales(SC, q.z, q.y, q)
        x, y = abs(q.x), q.y; w = 4.2 + .5 * clip((21 - y) / 2) - .5 * clip((16.4 - y) / 2.4); return scales(SC, q.x, y, q) if x < w else ramp(SV, 2.7 + n2(q)) if x < w + .3 else ramp(LT, 1.4 + n2(q) * .7)
    C(B, 'torso', (-5.0, 12.4, -3.2), (5.0, 23.0, 3.2), torso, dens=4); straps(M, lt, sv, ((.66, 1), (.22, -1)), ((.24, 1), (.74, -1)))
    C(B, 'belt_u', (-5.1, 12.9, -3.5), (5.1, 14.3, 3.5), lt(1.8), dens=4); C(B, 'belt', (-5.3, 11.3, -3.85), (5.3, 13.1, 3.85), lt(2.3), dens=4)
    c = V(0, 12.4, -5.1); C(B, 'clasp', c - V(1.75, 2.0, .25), c + V(1.75, 2.0, .25), hexa(c, 3.5, 4.0, 1.0, rimp(SV, .5)), dens=4); C(B, 'clasp_b', c - V(1.25, 1.0, -.1), c + V(1.25, 1.0, 1.4), metal(SV, 1.6), dens=4); o = c - V(0, 0, .35); M.put(B, 'clasp_g', o - V(.6, .6, .3), o + V(.6, .6, .3), lambda q: ramp(SV, (3.4, 4.2, 1.8, 2.6)[fac(q)] + n1(q) * .3), None, (0, 0, 45), o.tolist(), dens=4)
    C(B, 'neck_b', (-5.25, 21.4, 2.8), (5.25, 24.9, 4.6), cl((.04, .5, .1), .02, 2.8), dens=4); N = lambda b: cl((.06, .55, 0), .05, b, 1.15)
    C(B, 'neck_f', (-5.0, 21.0, -4.4), (5.0, 24.4, -3.3), drape(5.0, lambda x: 21.4 + .06 * x * x, None, under(N(2.8), lambda x: 22.4 + .055 * x * x, 1.2)), dens=4); C(B, 'neck_g', (-5.3, 18.8, -4.85), (5.3, 24.0, -3.5), drape(5.3, lambda x: 19.0 + .55 * abs(x) + .3 * (int(abs(x) * 2) % 2), lambda x: 22.4 + .055 * x * x, N(3.4)), dens=4)
    gem(M, B, 'gem', (0, 20.9, -5.42), 2.5, 4.0, 1.3, SV, GL); s = len(M.cubes); M.bar(B, 'curl_a', (1.0, 21.6, -4.95), (2.5, 22.7, -4.95), .5, .5, sv, Z, dens=4); M.bar(B, 'curl_b', (2.5, 22.7, -4.95), (3.2, 21.6, -4.95), .5, .5, sv, Z, dens=4); M.bar(B, 'curl_c', (3.2, 21.7, -4.95), (2.2, 21.2, -4.95), .5, .5, sv, Z, dens=4); M.mirror(s)
    # 前垂れ
    b = 'tabard'; M.bone(b, B, (0, 11.4, -4.2)); T = vfold(TL, 3.3, PU, lambda q: .15)
    def tab(q): return None if q.face not in NS or q.y < 2.6 + 1.5 * abs(q.x) + 1.5 * rnd(q.i // 2, 31) * (abs(q.x) > .5) else T(q)
    tab.holes = True; C(b, 'tabard', (-2.25, 2.4, -4.8), (2.25, 11.6, -4.3), tab, dens=4)
    # マント: 裾が裂け、左右の長い端は紫
    b = 'cape'; M.bone(b, B, (0, 22.0, 4.6)); Q = lambda q: clip((14 - q.y) / 13); W = cl((.3, .03, 0), 0, 2.8, 1.2, .3, Q)
    def cape(q): return None if q.face not in NS or q.y < 2.4 + 3.2 * rnd(q.i // 3, 7) + 1.0 * rnd(q.i, 8) or 6 < q.y < 8.4 and rnd(q.i // 3, 17) > .86 else W(q)
    cape.holes = True; M.put(b, 'cape', (-5.0, 2.0, 5.0), (5.0, 22.2, 5.5), cape, None, (-7, 0, 0), (0, 22.0, 5.0), dens=4); s = len(M.cubes); q0, q1 = V(8.6, 1.0, 7.6), V(4.6, 21.8, 5.2)
    def wing(q): t = up(q) / q.h; x = (q.i + .5) / q.w; return None if q.face not in NS or t < .10 * (1 + math.sin(x * 9)) + .16 * rnd(q.i // 3, 5) + .12 * abs(x - .5) else mix(cloth(TL, (.6, .04, 0), 0, 3.2, 1.)(q), ramp(PU, 2.6 + 1.2 * math.sin(q.x * 3)), clip((.42 - t) * 2.6))
    wing.holes = True; M.bar(b, 'cape_w', q0, q1, 3.75, .5, wing, (.35, .1, -1), dens=4); M.mirror(s)

def leggings(M):
    M.snap = True; B = 'body'; C = M.C; s = len(M.cubes); A = 'right_leg'; T = lambda b: cloth(TR, (.22, .26, .2), 0, b, .7, .6)
    C(A, 'thigh', (.02, 6.6, -2.7), (4.5, 11.4, 2.7), T(1.9), dens=4); C(A, 'puff', (.04, 6.4, -3.05), (4.8, 8.6, 3.05), T(2.2), dens=4); C(A, 'band', (.05, 5.3, -3.15), (4.85, 6.5, 3.15), lt(1.9), dens=4); knee(M, SV)
    # 膝の下の革の折り返しと、革の靴下
    def flap(q):
        if q.face in ('up', 'down'): return ramp(LT, 1.2)
        d = abs(q.x - 2.4) if q.face == 'north' else 9; lo = 3.3 + (1.0 - d if d < 1 else 0) + .25 * (q.i % 5 == 0); return None if q.y < lo else ramp(SV, 2.2 + n2(q)) if q.y < lo + .4 else ramp(LT, 2.3 + n2(q) * .8 + side(q) * .4)
    flap.holes = True; C(A, 'flap', (.05, 3.3, -3.25), (5.05, 5.6, 3.25), flap, dens=4); C(A, 'calf', (.1, 1.3, -2.5), (4.3, 3.9, 2.5), legwrap(LT, 2.0), dens=4); C(A, 'shoe', (.05, 0, -2.75), (4.4, 1.6, 2.75), lt(1.7), dens=4)
    # 上着の裾 (銀の縁) と、後ろの長い裾
    F = cl((.5, .06, .4), 0, 3.0, 1.0, .3, lambda q: clip(.25 * (q.z > 0) + .1 * (q.x - 3)))
    def coat(q):
        if q.face in ('west', 'down'): return None
        if q.face == 'up': return ramp(TL, 1.5)
        u = q.x if q.face in NS else 5.4; lo = 5.6 + 1.6 * abs(math.sin(u * 2.3 + .5)) + 1.2 * rnd(q.i // 3, q.n, F_(q)) if q.face in NS else 5.0 + 1.0 * rnd(q.i // 3, 3); e = q.y - lo; return None if e < 0 else edge(q) if e < .4 or q.face == 'north' and q.x < 1.95 + .1 * (11 - q.y) else F(q)
    coat.holes = True; M.put(A, 'coat', (1.4, 4.8, -3.8), (5.3, 11.2, 3.8), coat, None, (0, 0, 5), (2, 11, 0), dens=4)
    b = 'right_drape'; M.bone(b, A, (5.0, 10.0, 1.6)); D = cl((.0, .1, .5), 0, 2.6, 1., .3, lambda q: .75)
    def dr(q): return None if q.face not in NS or up(q) < 5 * ed(q) / q.w * 2 * (1 if q.i > q.w / 2 else .4) else edge(q) if ed(q) == 0 or up(q) < 3 + 5 * ed(q) / q.w else D(q)
    dr.holes = True; M.bar(b, 'drape', (6.9, 1.6, 2.6), (4.9, 10.2, 1.8), 4.0, .5, dr, (1, .2, .1), dens=4)
    # 腰の革の小物入れと、前で下がる革帯
    c = V(6.7, 8.6, -.6); C(A, 'pouch', c - V(.95, 1.6, 1.4), c + V(.95, 1.4, 1.4), lt(2.1), dens=4); C(A, 'pouch_l', c + V(-1.0, .3, -1.6), c + V(1.2, 1.7, 1.6), lt(2.6), dens=4); C(A, 'pouch_k', c + V(1.0, -.5, -.3), c + V(1.5, .9, .3), sv, dens=4)
    M.bar(B, 'hip', (5.6, 8.3, -4.1), (.3, 10.8, -4.0), 1.25, .5, lt(2.4), Z, None, ext=.2, dens=4)
    def flap2(q): return edge(q) if q.j < 2 or q.face == 'north' and q.i > q.w - 3 else cl((.4, .1, 0), 0, 2.8)(q)
    C(B, 'lapel', (1.6, 12.4, -3.15), (4.7, 13.9, 3.1), flap2, dens=4); M.mirror(s)
    C(B, 'waist', (-4.4, 11.4, -2.6), (4.4, 13.2, 2.6), T(1.6), dens=4); C(B, 'belt', (-5.0, 10.8, -3.35), (5.0, 12.6, 3.35), lt(2.3), dens=4); C(B, 'hips', (-4.6, 8.4, -3.2), (4.6, 11.0, 3.2), fray(T(2.0), .6, ('north', 'south')), dens=4)
    def fr(q): return sv(q) if q.face not in NS or border(q) < 2 else ramp(SV, 3.2 + n1(q)) if q.j in (q.h // 2, q.h // 2 - 1) and not .4 < (q.i + .5) / q.w < .6 else None
    fr.holes = True; C(B, 'buckle', (-1.75, 10.4, -3.9), (1.75, 13.0, -3.4), fr, dens=4); C(B, 'loop', (2.4, 10.5, -3.65), (2.9, 12.9, -3.15), sv, dens=4); M.bar(B, 'hip_k', (2.6, 9.7, -4.35), (3.4, 9.35, -4.35), 1.75, .5, lambda q: sv(q) if border(q) == 0 or q.face not in NS else ramp(LT, 1), Z, dens=4)
    b = 'sash'; M.bone(b, B, (-2.9, 11.0, -3.9)); C(b, 'sash', (-3.5, 7.6, -4.75), (-2.3, 12.4, -4.25), lt(2.6), dens=4); C(b, 'sash_t', (-3.65, 6.9, -5.05), (-2.15, 8.0, -4.05), sv, dens=4)

def boots(M):
    M.snap = True; C = M.C; s = len(M.cubes); A = 'right_leg'; X = 2.45
    bootbase(M, cloth(TL, (.1, .35, .1), 0, 1.7, .9), LT, SC, lambda q: ramp(SC, .8 + n2(q) * .6 + (.9 if q.j == 0 else 0)), leather(LT, 1.6))
    # 口の黒い毛皮: 裾をぎざぎざに
    fur = lambda b: fray(lambda q: ramp(FE, b + side(q) * .4 + (rnd(q.i, q.j // 4, q.n) - .5) * 1.5 - (.5 if q.i % 4 == 0 else 0)) if q.face != 'up' or border(q) < 2 else (12, 10, 14), 1.4, None, 1); C(A, 'fur_a', (.05, 4.4, -3.75), (5.5, 6.6, 3.75), fur(1.8), dens=4); C(A, 'fur_b', (.3, 3.7, -3.4), (5.1, 6.0, 3.4), fur(1.3), dens=4)
    g = V(2.8, 4.5, -3.7); C(A, 'gem', g - V(.5, .75, .25), g + V(.5, .75, .25), gemside(GL), dens=4)
    # 足首の銀の輪と石、かかとの翼
    M.put(A, 'anklet', (-.0, 2.6, -3.5), (5.2, 3.4, 3.4), sv, None, (-10, 0, 0), (X, 3.0, 0), dens=4); gem(M, A, 'ank', (X, 3.3, -4.75), 2.0, 2.5, .6, SV, GL, .5, 0); heelwing(M, SV, GL); M.mirror(s)

L = 6.
def floating(t):
    w = lambda k, ph=0: math.sin(2 * math.pi * (k * t / L + ph)); r = lambda x=0, y=0, z=0: (rot((x, y, z)), None, None)
    return dict(scarf_tail=r(x=2 + 2 * w(2), z=2 * w(1)), scarf_end=r(x=-3 + 3 * w(2, .2)), motes=(rot((0, 360 * t / L, 0)), V(0, .5 * w(2), 0), None), tabard=r(x=1.5 + 1.5 * w(2, .3)), cape=r(x=-3 + 3 * w(2, .1), z=1.5 * w(1)), sash=r(x=1.5 + 1.5 * w(2, .4)), right_drape=r(x=-2 + 2 * w(2), z=2 + 2 * w(2, .2)), left_drape=r(x=-2 + 2 * w(2, .5), z=-2 - 2 * w(2, .7)), right_wing=r(y=5 + 5 * w(4)), left_wing=r(y=-5 - 5 * w(4)))
def follow(right, left): return dict(tabard=max(0, right, left) * .9, sash=max(0, right, left) * .9, cape=min(0, right, left) * .5)
JAVA = dict(helmet=[('scarf_tail', 'body', dict(xRot='-rad(2 + 2 * w(s, 2, 0))', zRot='rad(2 * w(s, 1, 0))')), ('scarf_end', 'body', dict(xRot='rad(3 - 3 * w(s, 2, .2F))')), ('motes', 'head', dict(yRot='-rad(60 * s)', y='-.5F * w(s, 2, 0)'))],
    chestplate=[('tabard', 'body', dict(xRot='-rad(1.5F + 1.5F * w(s, 2, .3F))' + UP)), ('cape', 'body', dict(xRot='rad(3 - 3 * w(s, 2, .1F))' + BK('.5F'), zRot='rad(1.5F * w(s, 1, 0))'))],
    leggings=[('sash', 'body', dict(xRot='-rad(1.5F + 1.5F * w(s, 2, .4F))' + UP)), ('right_drape', 'right_leg', dict(xRot='rad(2 - 2 * w(s, 2, 0))', zRot='rad(2 + 2 * w(s, 2, .2F))')), ('left_drape', 'left_leg', dict(xRot='rad(2 - 2 * w(s, 2, .5F))', zRot='-rad(2 + 2 * w(s, 2, .7F))'))],
    boots=[('right_wing', 'right_leg', dict(yRot='-rad(5 + 5 * w(s, 4, 0))')), ('left_wing', 'left_leg', dict(yRot='rad(5 + 5 * w(s, 4, 0))'))])
K = Series('mist', '霧シリーズ', (helmet, chestplate, leggings, boots), floating, L, JAVA, keep=('motes',), follow=follow)
if __name__ == '__main__': K.main()
