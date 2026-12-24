"""魂火シリーズの防具4点 (炎の冠の頭巾・法衣・脚・靴) と、全部着せた見本。使い方: python3 build_soulfire.py [helmet chestplate leggings boots set ...]"""
from clothkit import *
CL = [(16, 14, 22), (29, 26, 38), (43, 38, 54), (59, 52, 72), (78, 70, 92), (102, 93, 116)]                 # 黒紫の布
WN = [(20, 14, 18), (36, 27, 32), (54, 41, 47), (74, 58, 62), (96, 77, 80)]                                 # 赤みの裏布
SV = [(28, 29, 38), (56, 58, 69), (90, 92, 104), (127, 130, 142), (168, 171, 181), (214, 216, 222)]         # いぶし銀
LT = [(20, 14, 18), (38, 27, 31), (59, 43, 46), (82, 61, 62), (106, 82, 80), (132, 105, 100)]               # 赤茶の革
GL = [(6, 62, 76), (12, 122, 136), (34, 186, 190), (116, 242, 226), (222, 255, 248)]                        # 魂の火
cl = lambda k, bow=0, base=3.0, amp=1., warp=.35: cloth(CL, k, bow, base, amp, warp, WN, lambda q: .25)
sv, lt = metal(SV, 2.7), lambda b=2.2, s=True: leather(LT, b, s)
edge = lambda q: ramp(SV, 2.9 + n2(q) * .9 + side(q) * .3)
teal = lambda q: glow(GL, 1.1 + n2(q) * .8)
def rune(p, u, W=1.0, H=1.5, y0=-99, y1=99, seed=0):
    """布 p の上に、光る文字の列を描く。u(q): 列の中心からの横の位置"""
    def f(q):
        c = p(q)
        if c is None or not y0 < q.y < y1 or q.face in ('up', 'down'): return c
        return runes(GL, u(q), q.y - (y0 if y0 > -99 else 0), W, H, seed + F_(q)) or c
    f.holes = getattr(p, 'holes', False); return f
def trimmed(p, lo, d=.35, e=edge):
    """縁取りのある切り抜き。lo(q): 下の縁の高さ"""
    def f(q):
        if q.face not in NS: return None
        a = q.y - lo(q); return None if a < 0 else e(q) if a < d or ed(q) == 0 else p(q)
    f.holes = True; return f
def spiral(p):
    """板の中に銀のうず巻き"""
    def f(q):
        x, y = (q.i + .5 - q.w / 2) / 4, (q.j + .5 - q.h / 2) / 4; r = math.hypot(x, y); return ramp(SV, 3.9 + n1(q) * .5) if q.face != 'down' and border(q) > 1 and .25 < r < 1.5 and (r * 1.5 - math.atan2(y, x) / 6.283) % 1 < .36 else p(q)
    return f

def helmet(M):
    M.snap = True; H = 'head'; C = M.C; hood(M, cl, edge); scarf(M, cl, (8, 7, 12)); gem(M, 'scarf_tail', 'pin', (4.0, 20.6, -6.6), 1.5, 2.0, .5, SV, GL, .5, 0)
    # 冠: 銀の帯に四角い石が並び、上に角
    def band(q):
        if q.face in ('up', 'down'): return sv(q)
        u = q.x if q.face in NS else q.z; a = abs((u + 1.1) % 2.2 - 1.1); y = abs(q.y - 30.5); return glow(GL, 2.6 + (q.y > 30.5) * .8 + n1(q) * .6) if a < .4 and y < .4 else ramp(SV, .8) if a < .65 and y < .65 else ramp(SV, 3.9 if q.j == 0 else 1.6 if up(q) == 0 else 2.7 + n2(q) * .8)
    C(H, 'band', (-5.75, 29.5, -5.95), (5.75, 31.5, 5.85), band, dens=4)
    def teeth(ax, P):
        def f(q):
            if q.face not in (NS if ax == 0 else ('east', 'west')): return None
            u, y = q.x if ax == 0 else q.z, q.y - 31.2
            for p, h, w in P:
                d = w * (1 - y / h) ** .8 - abs(u - p) if y < h else -1
                if d > 0: return ramp(SV, (4.2 if d < .28 else 2.3) + (.5 if u > p else -.4) + n1(q) * .4)
        f.holes = True; return f
    a = [(5.1, 2.6, .7), (3.4, 2.0, .65), (1.8, 2.8, .7)]; C(H, 'teeth_f', (-5.75, 31.2, -6.0), (5.75, 34.2, -5.5), teeth(0, a + [(-p, h, w) for p, h, w in a]), dens=4); C(H, 'teeth_b', (-5.75, 31.2, 5.4), (5.75, 34.2, 5.9), teeth(0, a + [(-p, h, w) for p, h, w in a] + [(0, 2.2, .7)]), dens=4); s = len(M.cubes)
    C(H, 'teeth_s', (5.3, 31.2, -5.6), (5.8, 34.2, 5.6), teeth(2, [(-4.9, 2.6, .7), (-2.9, 2.0, .7), (-.6, 3.0, .8), (1.7, 2.0, .7), (4.2, 2.6, .75)]), dens=4); M.bar(H, 'corner', (5.65, 29.9, -5.85), (5.9, 33.0, -6.1), 1.0, 1.0, sv, Z, dens=4); M.bar(H, 'corner_t', (5.85, 32.6, -6.05), (6.0, 34.4, -6.2), .5, .5, sv, Z, dens=4); M.mirror(s)
    c = V(0, 31.6, -6.3)
    def front(x, y, d, q): return ramp(SV, 3.0 + (1.0 if d < .28 else -1.8 if d < .5 else (.5 if x > 0 else -.4)) + n2(q) * .5)
    C(H, 'front', c - V(1.75, 3.25, .25), c + V(1.75, 3.75, .25), hexa(c + V(0, .25, 0), 3.5, 7.0, 2.6, front), dens=4); g = c + V(0, -.4, -.35); C(H, 'front_g', g - V(1, 1.75, .25), g + V(1, 1.75, .25), hexa(g, 2.0, 3.5, 1.1, stone(GL, 2, 3.5)), dens=4); C(H, 'front_b', (-1.0, 30.6, -6.2), (1.0, 33.4, -5.4), metal(SV, 1.7), dens=4)
    # 冠の中で燃える魂の火: 2組が交互にのび縮みする
    b = 'flame'; M.bone(b, H, (0, 31.4, 0)); fire(M, b, 'fl_f', (0, 31.6, -3.9), 11.0, 7.5, GL, 1, 5); fire(M, b, 'fl_b', (0, 31.6, 4.0), 11.0, 8.0, GL, 2, 5); fire(M, b, 'fl_m', (0, 32.6, -.2), 10.0, 10.5, GL, 3, 3)
    b = 'flame_b'; M.bone(b, H, (0, 31.4, 0)); fire(M, b, 'fl_r', (4.3, 31.6, 0), 10.5, 7.5, GL, 4, 5, 2); fire(M, b, 'fl_l', (-4.3, 31.6, 0), 10.5, 7.0, GL, 5, 5, 2); fire(M, b, 'fl_s', (.2, 32.6, 0), 10.0, 9.5, GL, 6, 3, 2)
    M.bone('motes', H, (0, 38, 0)); motes(M, 'motes', 'mote', ((3.6, 38.6, -2.4), (-4.4, 37.0, -3.0), (-1.4, 42.4, 1.6), (4.8, 35.8, 3.6), (-5.4, 39.6, 2.6)), GL)

def chestplate(M):
    M.snap = True; B = 'body'; C = M.C; s = len(M.cubes); A = 'right_arm'; G = 'right_leg'; pt = plate(SV, SV, base=1.4)
    C(A, 'sleeve', (4, 15.6, -2), (8, 24, 2), cl((.15, .45, .25), 0, 2.7), inflate=.35, dens=4)
    # 広がる袖: 後ろほど長く垂れ、口に銀と光る文字
    lo = lambda q: 11.2 - .32 * (q.z + 3.8) - .28 * (q.x - 4)
    def wide(q):
        if q.face == 'down': return None
        if q.face == 'up': return cl((.3, .2, .3), 0, 2.9)(q)
        e = q.y - lo(q) - (.9 * rnd(q.i // 2, q.n, F_(q)) if q.z > 1.5 else 0)
        if e < 0: return None
        if e < .3 or 1.75 < e < 2.0: return edge(q)
        u = (q.x if q.face in NS else q.z)
        if e < 1.75: return (glow(GL, 1.8 + rnd(q.i, q.j) * 1.6) if rnd(math.floor(u * 4) // 1, int(e * 4), 5) > .42 and math.floor(u * 4) % 6 not in (0, 5) and .5 < e < 1.5 else ramp(CL, 1.2 + n1(q) * .5))
        return edge(q) if q.face == 'north' and q.i == 0 else cl((.25, .3, .25), 0, 3.3)(q)
    wide.holes = True; M.put(A, 'wide', (3.5, 7.0, -3.4), (9.3, 16.6, 3.9), wide, None, (0, 0, 5), (6, 16.4, 0), dens=4); C(A, 'flare', (3.6, 14.8, -2.9), (8.9, 18.0, 3.1), cl((.25, .3, .25), 0, 3.4), dens=4)
    b = 'right_wisp'; M.bone(b, A, (9.6, 12.4, -1.0)); fire(M, b, 'wisp', (9.9, 11.8, -1.6), 2.5, 4.5, GL, 11, 2); fire(M, b, 'wisp_s', (9.9, 11.8, -1.6), 2.5, 4.0, GL, 12, 2, 2)
    # 肩: 銀の縁の板2枚、立つ板、うず巻き、ひし形の石、燃える火
    pads(M, pt, metal(SV, 2.9), 'bc'); turn(M, A, 'pad_a', (7.3, 23.6, 0), (4.0, 2.6, 7.5), spiral(pt), -18); turn(M, A, 'pad_ae', V(7.3, 23.6, 0) + rot((0, 0, -18)) @ V(.2, -1.3, 0), (3.5, .75, 8.0), metal(SV, 2.9), -18); turn(M, A, 'pad_r', (5.6, 24.3, -.2), (.9, 5.0, 7.6), metal(SV, 2.8), -10); gem(M, A, 'rh', (5.6, 21.6, -4.7), 3.0, 3.5, 1.7, SV, GL)
    b = 'right_flame'; M.bone(b, A, (8.0, 24.4, 0)); fire(M, b, 'fl', (8.2, 23.8, -1.8), 4.0, 6.5, GL, 21, 2); fire(M, b, 'fl_b', (8.2, 23.8, 1.6), 4.0, 5.5, GL, 22, 2); fire(M, b, 'fl_s', (8.2, 23.8, 0), 5.5, 6.0, GL, 23, 3, 2)
    C(B, 'neck_s', (3.9, 21.7, -3.55), (5.3, 24.7, 3.65), cl((0, .55, .1), 0, 2.9), dens=4)
    # 胸の左右に下がる帯: 光る文字、裾はほつれる
    st = trimmed(rune(cl((.0, .2, 0), 0, 2.5, .7), lambda q: q.x - 3.65, 1.0, 1.5, 14.6, 20.8, 3), lambda q: 13.4 + 1.2 * rnd(q.i // 2, 9), .0); C(B, 'stole', (2.65, 13.4, -4.35), (4.65, 22.6, -3.85), st, dens=4)
    # 法衣の裾: 前の縁に銀と文字
    r = cl((.45, .05, .45), 0, 2.8); INS = lambda u, y, q: (runes(GL, q.x - 2.5, y - 4.0, 1.0, 1.5, 5) if q.face == 'north' and 4.0 < y < 8.4 else None) or (edge(q) if q.face == 'north' and 3.2 < q.x < 3.5 else r(q))
    tasset(M, INS, edge, lambda q: ramp(WN, 2.0 + n2(q) - (1. if q.i % 5 == 0 else 0)), x=1.5, y0=2.4, z=4.5, a=6, d=1.8, nm='robe', x1=5.4); chain(M, B, 'chain_a', (1.4, 12.0, -4.9), (3.4, 10.2, -5.25), [*SV[1:], SV[-1]]); chain(M, B, 'chain_b', (3.2, 10.2, -5.3), (5.5, 11.6, -4.7), [*SV[1:], SV[-1]]); M.mirror(s)
    C(B, 'torso', (-5.0, 12.4, -3.2), (5.0, 23.0, 3.2), cl((.3, .3, .3), 0, 1.9), dens=4)
    # 帯: 革に四角い石、まん中に六角の石
    def belt(q):
        if q.face == 'north': a, y = abs((abs(q.x) - 3.2) % 1.5 - .75) if abs(q.x) > 2.3 else 9, abs(q.y - 12.2)
        else: a = y = 9
        return glow(GL, 2.6 + n1(q)) if a < .3 and y < .3 else ramp(SV, 3.0 if q.y > 12.2 else 2.0) if a < .55 and y < .55 else lt(2.5)(q)
    C(B, 'belt_u', (-5.1, 13.0, -3.5), (5.1, 14.5, 3.5), cl((.2, .7, .2), 0, 2.8), dens=4); C(B, 'belt', (-5.3, 11.3, -3.95), (5.3, 13.1, 3.95), belt, dens=4); gem(M, B, 'clasp', (0, 12.2, -4.9), 3.5, 4.0, 1.0, SV, GL)
    # 首布
    N = lambda b: cl((.06, .55, 0), .05, b, 1.15); C(B, 'neck_b', (-5.1, 21.4, 2.8), (5.1, 24.9, 4.6), cl((.04, .5, .1), .02, 2.7), dens=4)
    C(B, 'neck_f', (-5.0, 21.0, -4.4), (5.0, 24.4, -3.3), drape(5.0, lambda x: 21.4 + .06 * x * x, None, under(N(2.7), lambda x: 22.4 + .055 * x * x, 1.2, 1.7, (8, 7, 12))), dens=4); C(B, 'neck_g', (-5.3, 19.8, -4.85), (5.3, 24.0, -3.5), drape(5.3, lambda x: 20.0 + .1 * x * x, lambda x: 22.4 + .055 * x * x, N(3.3)), dens=4)
    # 胸の灯籠と、そのまわりの火
    c = V(0, 18.0, -5.0); C(B, 'crest', (-2.25, 14.2, -4.55), (2.25, 17.2, -4.05), lambda q: None if q.face not in NS or q.y < 14.2 + 1.2 * abs(q.x) else edge(q) if q.y < 14.7 + 1.2 * abs(q.x) or ed(q) == 0 else ramp(SV, 1.2 + n2(q)), dens=4); M.cubes[-1]['paint'].holes = True
    def lamp(q):
        if q.face in ('up', 'down'): return sv(q)
        k = min(q.i, q.w - 1 - q.i); return sv(q) if k == 0 or q.face in NS and q.i in (q.w // 2 - 3, q.w // 2 + 2) else glow(GL, 4.4 - 2.2 * abs((q.j + .5) / q.h - .6) - 1.2 * abs((q.i + .5) / q.w - .5) + n1(q) * .4)
    C(B, 'lamp', c - V(1.5, 1.75, 1.0), c + V(1.5, 1.75, 1.0), lamp, dens=4); C(B, 'lamp_d', c + V(-2, -2.4, -1.4), c + V(2, -1.6, 1.0), sv, dens=4); C(B, 'lamp_u', c + V(-2, 1.6, -1.4), c + V(2, 2.4, 1.0), sv, dens=4); C(B, 'lamp_v', c + V(-1.25, 2.3, -1.0), c + V(1.25, 3.1, .8), sv, dens=4); C(B, 'lamp_w', c + V(-.5, 3.0, -.8), c + V(.5, 3.9, .2), sv, dens=4)
    b = 'heart'; M.bone(b, B, (0, 17.2, -4.4)); fire(M, b, 'aura', (0, 15.6, -4.75), 6.5, 7.0, GL, 31, 5, 0, .8); fire(M, b, 'aura_f', (0, 19.9, -6.1), 2.0, 2.5, GL, 32, 2)
    # 前の小さな垂れと裏布、後ろの裾
    b = 'tabard'; M.bone(b, B, (0, 11.4, -4.2)); C(b, 'tabard', (-1.25, 7.2, -5.25), (1.25, 11.4, -4.75), trimmed(cl((0, .3, 0), 0, 3.0), lambda q: 7.3 + 1.5 * abs(q.x), .4), dens=4); W = cloth(WN, (.6, .05, 0), 0, 2.6, 1.); C(b, 'lining', (-2.5, 2.8, -4.4), (2.5, 11.4, -3.9), fray(W, 2.2, NS), dens=4)
    b = 'rear'; M.bone(b, B, (0, 11.6, 4.2)); C(b, 'rear', (-3.0, 1.8, 4.1), (3.0, 11.8, 4.6), fray(cl((.4, .05, 0), 0, 2.7), 2.2, NS, 3), dens=4)
    # 絵で右の腰に下がる小さな灯籠2つ
    b = 'charm'; M.bone(b, 'left_leg', (-5.4, 10.6, -4.6)); chain(M, b, 'charm_c', (-4.6, 8.0, -5.4), (-4.6, 10.4, -5.0), SV); lantern(M, b, 'charm_a', (-4.6, 6.8, -5.7), 1.0, 1.5, SV, GL); chain(M, b, 'charm_d', (-6.4, 7.4, -4.6), (-6.2, 10.2, -4.4), SV); lantern(M, b, 'charm_b', (-6.6, 6.2, -4.7), 1.0, 1.5, SV, GL)

def leggings(M):
    M.snap = True; B = 'body'; C = M.C; s = len(M.cubes); A = 'right_leg'; T = lambda b: cloth(CL, (.22, .26, .2), 0, b, .7, .6)
    C(A, 'thigh', (.02, 5.8, -2.7), (4.5, 11.4, 2.7), T(1.7), dens=4); C(A, 'calf', (.1, 1.3, -2.5), (4.35, 6.2, 2.5), legwrap(LT, 1.9), dens=4); C(A, 'shoe', (.05, 0, -2.75), (4.4, 1.6, 2.75), lt(1.7), dens=4)
    # 長い裾: 銀の縁、下は青緑に染まり文字が光る
    r = cl((.5, .06, .4), 0, 2.9)
    def skirt(q):
        if q.face in ('west', 'down'): return None
        if q.face == 'up': return ramp(CL, 1.5)
        u = q.x if q.face in NS else q.z; lo = 2.2 + 1.3 * rnd(q.i // 3, q.n, F_(q)) + (.5 * abs(u - 3.3) if q.face in NS else 0); e = q.y - lo
        if e < 0: return None
        if e < .4: return teal(q)
        if ed(q) == 0 or q.face == 'north' and q.x < 1.95: return mix(edge(q), ramp(GL, 1.4), clip((6 - q.y) / 4))
        k = runes(GL, u - (3.6 if q.face in NS else 0), q.y - 3.6, 1.25, 1.5, 8 + F_(q)) if 3.6 < q.y < 6.6 else None; return k or mix(r(q), ramp(GL, .4 + n2(q) * .5), clip((6.5 - q.y) / 7))
    skirt.holes = True; M.put(A, 'skirt', (1.4, 2.0, -3.9), (5.2, 11.0, 3.9), skirt, None, (0, 0, 9), (2, 11, 0), dens=4)
    def over(q):
        if q.face in ('west', 'down'): return None
        lo = 6.6 + .9 * rnd(q.i // 3, q.n, F_(q)) - (.5 * (q.x - 2) if q.face in NS else 1.2); e = q.y - lo; return None if e < 0 else edge(q) if e < .4 else cl((.45, .1, .4), 0, 3.3)(q)
    over.holes = True; M.put(A, 'over', (1.9, 4.6, -4.2), (5.5, 11.2, 4.2), over, None, (0, 0, 7), (2, 11, 0), dens=4); M.mirror(s)
    C(B, 'waist', (-4.5, 11.8, -2.75), (4.5, 13.8, 2.75), cl((.1, .6, .1), 0, 3.1), dens=4); C(B, 'belt', (-5.0, 11.0, -3.35), (5.0, 12.5, 3.35), lt(2.5), dens=4); C(B, 'hips', (-4.7, 8.6, -3.1), (4.7, 11.1, 3.1), cl((.3, .3, .3), 0, 2.4), dens=4)
    # 斜めの革帯と、光る文字の帯
    M.bar(B, 'belt_x', (5.2, 11.9, -3.75), (-5.2, 10.6, -3.75), 1.25, .5, lt(3.0), Z, ext=.1, dens=4)
    def rb(q): u, v = (q.j + .5) / 4, (q.i + .5) / 4 - q.w / 8; return edge(q) if q.i in (0, q.w - 1) else runes(GL, v, u, 1.0, 1.25, 4) or ramp(CL, 1.3 + n1(q) * .5) if q.face in NS else edge(q)
    M.bar(B, 'runeband', (5.9, 8.7, -4.55), (-1.6, 10.9, -4.35), 1.5, .5, rb, Z, dens=4); M.bar(B, 'runeband_b', (-1.4, 10.9, -4.3), (-5.9, 9.0, -4.5), 1.5, .5, rb, Z, dens=4)
    def fr(q): return sv(q) if q.face not in NS or border(q) == 0 else ramp(SV, 3.2) if q.i == q.w // 2 else None
    fr.holes = True; C(B, 'buckle', (1.7, 10.7, -4.3), (3.7, 12.9, -3.8), fr, dens=4); C(B, 'loop', (-3.5, 10.6, -4.15), (-2.9, 12.8, -3.65), sv, dens=4)
    # 前の長い布と、後ろの布
    b = 'apron'; M.bone(b, B, (0, 11.0, -3.6)); p = rune(cl((.45, .05, 0), 0, 3.1), lambda q: abs(q.x) - 1.2, .75, 1.5, 4.2, 7.2, 6); C(b, 'apron', (-2.25, 1.8, -4.2), (2.25, 11.0, -3.7), trimmed(p, lambda q: 2.0 + .4 * abs(q.x) + 1.5 * rnd(q.i // 2, 31), .0), dens=4)
    b = 'apron_b'; M.bone(b, B, (0, 11.0, 3.6)); C(b, 'apron_b', (-3.2, 1.8, 3.6), (3.2, 11.0, 4.1), trimmed(cl((.4, .05, 0), 0, 2.8), lambda q: 2.0 + 1.8 * rnd(q.i // 3, 33), .0), dens=4)
    # 鎖と革帯に下がる灯籠
    b = 'lamp_r'; M.bone(b, B, (2.9, 10.6, -4.6)); chain(M, b, 'lr_c', (2.9, 7.9, -5.2), (2.9, 10.8, -4.85), SV); lantern(M, b, 'lr', (2.9, 6.4, -5.4), 1.5, 2.0, SV, GL)
    b = 'lamp_l'; M.bone(b, B, (-2.6, 11.6, -4.4)); C(b, 'strap', (-3.2, 8.4, -5.0), (-2.0, 12.4, -4.5), lt(2.9), dens=4); C(b, 'strap_t', (-3.3, 7.8, -5.1), (-1.9, 8.8, -4.4), sv, dens=4); lantern(M, b, 'll', (-2.6, 6.2, -5.1), 1.5, 2.0, SV, GL)
    b = 'lamp_s'; M.bone(b, 'left_leg', (-5.9, 9.4, -1.6)); chain(M, b, 'ls_c', (-7.1, 8.2, -1.6), (-5.7, 9.8, -1.6), SV); lantern(M, b, 'ls', (-7.4, 6.8, -1.6), 1.5, 2.0, SV, GL); fire(M, b, 'ls_f', (-7.4, 8.3, -1.6), 2.0, 3.0, GL, 41, 2)

def boots(M):
    M.snap = True; C = M.C; s = len(M.cubes); A = 'right_leg'; X = 2.45
    bootbase(M, cl((.1, .35, .1), 0, 2.4, .9), LT, SV, lambda q: ramp(SV, .7 + n2(q) * .6 + (.9 if q.j == 0 else 0)), leather(LT, 1.6)); bootcuff(M, cl((.2, .3, .2), 0, 3.0, .8), edge); g = V(2.8, 4.7, -3.6); C(A, 'gem', g - V(.5, .75, .25), g + V(.5, .75, .25), gemside(GL), dens=4)
    b = 'right_fire'; M.bone(b, A, (X, 1.4, -1.0)); fire(M, b, 'bf_s', (5.5, 1.0, -.6), 6.0, 5.5, GL, 51, 3, 2); fire(M, b, 'bf_f', (X + .3, 2.0, -5.0), 4.5, 3.0, GL, 52, 4); fire(M, b, 'bf_b', (X + .4, .9, 3.7), 4.5, 4.0, GL, 53, 3); fire(M, b, 'bf_c', (5.3, 1.0, -3.4), 2.5, 5.0, GL, 54, 2, 0, 1., 35); motes(M, b, 'mote', ((6.4, 7.2, -1.8), (3.6, 7.6, -4.6)), GL); M.mirror(s)

L = 6.
def floating(t):
    w = lambda k, ph=0: math.sin(2 * math.pi * (k * t / L + ph)); r = lambda x=0, y=0, z=0: (rot((x, y, z)), None, None); f = lambda z, k, ph, a=.07: (rot((0, 0, z * w(k / 2, ph))), None, V(1, 1, 1) * (1 + a * w(k, ph) + .04 * w(2 * k, .1)))
    return dict(flame=f(3, 6, 0), flame_b=f(0, 6, .5), motes=(rot((0, 360 * t / L, 0)), V(0, .8 * w(2), 0), None), scarf_tail=r(x=2 + 2 * w(2), z=2 * w(1)), scarf_end=r(x=-3 + 3 * w(2, .2)), right_flame=f(3, 6, .2, .1), left_flame=f(3, 6, .7, .1), right_wisp=f(4, 6, .4, .12), left_wisp=f(4, 6, .9, .12), heart=f(0, 4, 0, .06),
        tabard=r(x=1.5 + 1.5 * w(2, .3)), rear=r(x=-1.5 + 1.5 * w(2)), charm=r(z=4 * w(2, .1)), apron=r(x=1.5 + 1.5 * w(2, .1)), apron_b=r(x=-1.5 + 1.5 * w(2, .6)), lamp_r=r(x=2 + 2 * w(2, .2), z=4 * w(2)), lamp_l=r(x=2 + 2 * w(2, .5), z=4 * w(2, .3)), lamp_s=r(z=-3 - 3 * w(2, .6)), right_fire=f(0, 6, .1, .08), left_fire=f(0, 6, .6, .08))
def follow(right, left): return dict(**{k: max(0, right, left) * .9 for k in ('tabard', 'apron', 'lamp_r', 'lamp_l')}, rear=min(0, right, left) * .8, apron_b=min(0, right, left) * .8)
def J(z, k, ph, a='.07F'): d = dict(scale=f'1 + {a} * w(s, {k}, {ph}) + .04F * w(s, {2 * k}, .1F)'); return dict(zRot=f'rad({z} * w(s, {k // 2}, {ph}))', **d) if z else d
SW = lambda ph, a='1.5F': f'-rad({a} + {a} * w(s, 2, {ph}))' + UP
JAVA = dict(helmet=[('flame', 'head', J(3, 6, 0)), ('flame_b', 'head', J(0, 6, '.5F')), ('motes', 'head', dict(yRot='-rad(60 * s)', y='-.8F * w(s, 2, 0)')), ('scarf_tail', 'body', dict(xRot='-rad(2 + 2 * w(s, 2, 0))', zRot='rad(2 * w(s, 1, 0))')), ('scarf_end', 'body', dict(xRot='rad(3 - 3 * w(s, 2, .2F))'))],
    chestplate=[('right_flame', 'right_arm', J(3, 6, '.2F', '.1F')), ('left_flame', 'left_arm', J(3, 6, '.7F', '.1F')), ('right_wisp', 'right_arm', J(4, 6, '.4F', '.12F')), ('left_wisp', 'left_arm', J(4, 6, '.9F', '.12F')), ('heart', 'body', J(0, 4, 0, '.06F')), ('tabard', 'body', dict(xRot=SW('.3F'))), ('rear', 'body', dict(xRot='rad(1.5F - 1.5F * w(s, 2, 0))' + BK())), ('charm', 'left_leg', dict(zRot='rad(4 * w(s, 2, .1F))'))],
    leggings=[('apron', 'body', dict(xRot=SW('.1F'))), ('apron_b', 'body', dict(xRot='rad(1.5F - 1.5F * w(s, 2, .6F))' + BK())), ('lamp_r', 'body', dict(xRot=SW('.2F', '2'), zRot='rad(4 * w(s, 2, 0))')), ('lamp_l', 'body', dict(xRot=SW('.5F', '2'), zRot='rad(4 * w(s, 2, .3F))')), ('lamp_s', 'left_leg', dict(zRot='-rad(3 + 3 * w(s, 2, .6F))'))],
    boots=[('right_fire', 'right_leg', J(0, 6, '.1F', '.08F')), ('left_fire', 'left_leg', J(0, 6, '.6F', '.08F'))])
K = Series('soulfire', '魂火シリーズ', (helmet, chestplate, leggings, boots), floating, L, JAVA, keep=('flame', 'flame_b', 'motes', 'heart', 'right_flame', 'left_flame', 'right_wisp', 'left_wisp', 'right_fire', 'left_fire'), follow=follow)
if __name__ == '__main__': K.main()
