"""砂王シリーズの防具4点 (砂漠の頭巾・胸・脚・靴) と、全部着せた見本。使い方: python3 build_sand_king.py [helmet chestplate leggings boots set ...]"""
from armorkit import *
CL = [(84, 66, 52), (126, 103, 80), (168, 143, 113), (202, 178, 143), (226, 207, 172), (243, 232, 205)]      # 砂色の布
LT = [(40, 21, 14), (66, 38, 26), (98, 60, 41), (128, 83, 57), (162, 111, 78), (194, 143, 104)]            # 革
AU = [(84, 44, 16), (134, 84, 28), (184, 130, 48), (222, 176, 80), (247, 218, 130), (255, 243, 190)]        # 金
BL = [(18, 27, 66), (28, 50, 114), (44, 82, 168), (78, 130, 218), (150, 200, 248), (224, 242, 255)]         # 青い石と布
AG = [(50, 47, 50), (92, 88, 92), (138, 134, 137), (180, 177, 178), (216, 213, 210)]                        # 銀
SL = [(24, 18, 15), (38, 29, 24), (56, 44, 36), (78, 62, 50), (100, 82, 66)]                                # 黒っぽい袖
NS, Z = ('north', 'south'), (0, 0, -1)
clip = lambda v, a=0., b=1.: max(a, min(b, v))
n2 = lambda q, s=0: rnd(q.i // 2, q.j // 2, q.n, s) - .5
n1 = lambda q: rnd(q.i, q.j, q.n, 9) - .5
def cloth(k=(0, .5, 0), bow=0., base=3.1, amp=1., warp=.35, cs=CL):
    """布のひだ: 明るい背からなだらかに陰へ落ち、次のひだとの境がはっきりする。k: ひだが並ぶ向きと細かさ (場所で決まるので、隣の部品とつながって見える), bow: 弓なり (U字)"""
    def f(q):
        s = q.x * k[0] + q.y * k[1] + q.z * k[2] - bow * q.x * q.x + warp * math.sin(q.x * .55 + q.z * .6 + q.y * .4); t = s % 1; r = rnd(math.floor(s), 3)
        return ramp(cs, base + amp * (.75 - (1.2 + 1.0 * r) * t ** 1.4 + (.35 if .12 < t < .3 else 0)) + side(q) * .35 + (rnd(q.i // 3, q.j // 2, q.n) - .5) * .35)
    return f
def under(p, hi, d=1.0, k=1.7):
    """手前に重なる布の上の縁 hi のすぐ上を、陰で暗くする"""
    def f(q):
        c, e = p(q), q.y - hi(q.x); return c if c is None or not 0 <= e < d or q.face != 'north' else mix((64, 44, 32), c, clip(.25 + e / d * .75) ** (1 / k))
    f.holes = getattr(p, 'holes', False); return f
def drape(W, lo, hi, p):
    """U字に垂れる布の切り抜き。lo, hi: x から下と上の縁の高さ (hi が None なら上は平ら)"""
    def f(q):
        x = q.x if q.face in NS else math.copysign(W, q.x)
        if q.face == 'down' or q.face == 'up' and hi: return None
        if q.face != 'up' and (q.y < lo(x) + .25 * (q.i % 2) or hi and q.y > hi(x)): return None
        return p(q)
    f.holes = True; return f
def fray(p, d=1.2, only=None, step=2):
    """下の縁をほつれさせる。d: 切れこみの深さ"""
    def f(q):
        if q.face == 'down' or only and q.face not in only: return None
        if q.face != 'up' and (q.h - 1 - q.j) / 4 < d * rnd(q.i // step, q.n, F_(q), 21): return None
        return p(q)
    f.holes = True; return f
def leather(base=2.1, stitch=True):
    def f(q):
        e = border(q); v = base + n2(q) * .8 + n1(q) * .25 + side(q) * .7 + (rnd(q.i // 5, q.j // 3, q.n) - .5) * .5
        if min(q.w, q.h) > 3 and e == 0: v += .55 if q.j == 0 else -1.0
        elif stitch and min(q.w, q.h) > 4 and e == 1 and (q.i + q.j) % 3: v += .45
        return ramp(LT, v)
    return f
def gold(base=2.5):
    def f(q):
        e = min(q.w, q.h) > 1 and border(q) == 0; return ramp(AU, base + side(q) * .8 + n2(q) * .7 + n1(q) * .25 + ((.85 if q.i == 0 or q.j == 0 else -.7) if e else 0))
    return f
def pad(q):
    """肩当ての板: 斜めの光の筋と、明るい縁の内側の暗い線"""
    e = border(q); v = 2.5 + side(q) * .7 + (1.0 if 4 < (q.i * 1.0 + q.j * .6 + rnd(q.n) * 9) % 13 < 6.5 else 0) - .7 * q.j / q.h + n2(q) * .6 + n1(q) * .2; return ramp(AU, 3.7 + n2(q) * .5 if e == 0 else 1.0 if e == 1 else v)
def silver(q): return ramp(AG, 2.3 + side(q) * .8 + n2(q) * .8 + (.8 if min(q.w, q.h) > 2 and (q.i == 0 or q.j == 0) else 0))
def sleeve(q): return ramp(SL, 1.5 + side(q) * .5 + n2(q) * 1.1 + (.5 if (q.x * .8 + q.y) % 2.4 < .5 else 0))
def tile(x, y, q, P=1.5):
    """革に留めた四角い金の板 (P ごと)"""
    a, b = (x + P / 2 + .125) % P, y % P; r = rnd(math.floor((x + P / 2 + .125) / P), math.floor(y / P), 5)
    if a < .25 or b < .25: return ramp(LT, 1.0 + n1(q) * .6)
    return ramp(AU, 2.35 + (r - .5) * 1.1 + (.85 if b > P - .25 or a < .5 else -.7 if b < .5 or a > P - .25 else .35 if .6 < a < 1.1 and .6 < b < 1.1 else 0) + n1(q) * .4 - side(q) * .3)
def bluecloth(q): return ramp(BL, 1.75 + side(q) * .5 + n2(q) * .8 + n1(q) * .3 + (.5 if (q.i + q.j // 5) % 7 < 2 else 0))
def trimmed(p, w=1, tip=0, holes=0., sides=True):
    """金の縁の布。tip: 下の端がとがる長さ, holes: 下の方のすり切れ (金の糸)"""
    def f(q):
        if q.face not in NS: return None if q.face != 'up' else gold(2.6)(q)
        x, y = min(q.i, q.w - 1 - q.i) / 4, (q.h - 1 - q.j) / 4; o = y - tip * (1 - 2 * x / (q.w / 4)) if tip else y
        if o < 0: return None
        if x < w / 4 or o < (w + 1) / 4 or q.j < w: return ramp(AU, 2.7 + n2(q) * .9 + (.6 if q.i == 0 else 0))
        return ramp(AU, 2.2 + n1(q)) if holes and rnd(q.i // 2, q.j // 2, q.n, 6) > 1 - holes * (1 - y / (q.h / 4)) ** 3 else p(q)
    f.holes = True; return f
def jewel(q, x, y, W, H):
    """青い石。x, y: 中心からの位置。左上に明るい四角"""
    a, b = x / (W / 2), y / (H / 2); v = 2.1 + (.8 if b > 0 else -.6) + (.4 if a < 0 else -.3) + n2(q) * .5; return lit(ramp(BL, 4.2 + n1(q) * .5)) if -.75 < a < .05 and .05 < b < .8 else ramp(BL, v)
def hexa(c, W, H, s, col):
    """上下がとがった六角の切り抜き板。s: とがった所の高さ, col(x, y, 縁までの距離, q)"""
    def f(q):
        if q.face not in NS: return None
        x, y = (q.x - c[0]) * (1 if q.face == 'north' else -1), q.y - c[1]; d = min(W / 2 - abs(x), (H / 2 - abs(y) - s * abs(x) / (W / 2)) * .8); return None if d < 0 else col(x, y, d, q)
    f.holes = True; return f
rim = lambda x, y, d, q: ramp(AU, 3.0 + (.9 if d < .3 else -1.7 if d < .55 else 0) + (.4 if y > 0 else -.4) + n2(q) * .5)
stone = lambda W, H: lambda x, y, d, q: jewel(q, x, y, W, H) if d > .2 else ramp(BL, 1.0 + (.9 if y > 0 else 0))
def turn(M, b, n, c, s, paint, rz, **k): c, s = V(*c), V(*s) / 2; M.put(b, n, c - s, c + s, paint, None, (0, 0, rz), c.tolist(), **k)

def helmet(M):
    M.snap = True; H = 'head'; B = 'body'; C = M.C; s = len(M.cubes); G1, G2 = lambda x: 21.9 + .06 * x * x, lambda x: 20.6 + .07 * x * x
    # 頬の横へ垂れる布。下は内側へ入って襟巻きへつながる
    M.put(H, 'side', (4.2, 21.6, -4.7), (5.3, 29.1, 5.2), cloth((.0, .3, .13), base=3.1, amp=.8), None, (0, 0, 4), (4.8, 29.0, 0), dens=4)
    M.bar(H, 'edge_u', (4.75, 25.0, -5.1), (4.6, 28.9, -4.9), 1.25, 1.0, cloth((.5, .05, 0), base=3.3), Z, dens=4); M.bar(H, 'edge_d', (3.8, 21.4, -4.75), (4.95, 25.4, -5.05), 1.75, 1.0, cloth((.45, .1, 0), base=3.0), Z, None, ext=.1, dens=4)
    # 帯の金の翼
    for k, (y, L, z) in enumerate(((30.15, 2.5, -6.35), (29.6, 2.0, -6.3), (29.05, 1.5, -6.25))): C(H, f'wing_{k}', (.95, y - .25, z), (.95 + L, y + .25, z + .6), lambda q: ramp(AU, 3.2 - .8 * (q.j > 0) + n2(q) * .7 + side(q) * .5), dens=4)
    # 首の襟巻き (体のボーン)
    C(B, 'neck_s', (4.3, 21.0, -4.5), (5.7, 24.4, 4.6), cloth((.0, .55, .1), base=3.0), dens=4)
    M.mirror(s)
    # 頭の布: 段で丸め、斜めのひだと、たくし込んだふくらみ
    D = cloth((.27, .2, .2), base=3.2, warp=.5); C(H, 'dome_a', (-5.3, 30.2, -5.3), (5.3, 32.0, 5.5), D, dens=4); C(H, 'dome_b', (-4.9, 31.8, -4.8), (4.9, 33.0, 5.1), D, dens=4); C(H, 'dome_c', (-4.1, 32.8, -3.9), (4.1, 33.8, 4.3), D, dens=4); C(H, 'dome_d', (-2.8, 33.6, -2.6), (2.8, 34.3, 3.2), D, dens=4)
    turn(M, H, 'fold_a', (1.2, 33.0, -.3), (7.0, 2.0, 9.2), cloth((.32, .1, .2), base=3.4), -16, dens=4); turn(M, H, 'fold_b', (-3.78, 33.17, .3), (3.75, 1.5, 9.6), cloth((.3, .1, .22), base=3.4), 40, dens=4)
    M.put(H, 'tuck', (-5.75, 30.4, -3.4), (-3.6, 32.0, 2.6), cloth((.1, .35, .45), base=3.4), None, (14, 0, 0), (-4.6, 31.4, 0), dens=4)
    # 後ろの垂れ
    C(H, 'back', (-4.6, 22.6, 4.5), (4.6, 29.0, 5.6), cloth((.05, .3, 0), .03, 2.8), dens=4)
    # 青い石の帯
    def band(q):
        if q.face in ('up', 'down'): return ramp(AU, 1.2 + n2(q))
        u = q.x if q.face in NS else q.z; a = (u + 1.0) % 2.0 - 1.0; y = q.y - 29.5
        if abs(a) > .7 or abs(y) > .6: return ramp(AU, 2.3 + (.7 if .7 < abs(a) < .95 and a < 0 else 0) + n2(q) * .7)
        return jewel(q, a * (1 if q.face in ('north', 'east') else -1), y, 1.4, 1.2)
    C(H, 'band', (-5.5, 28.8, -5.5), (5.5, 30.2, 5.7), band, dens=4)
    for n, y in (('u', 30.0), ('d', 28.5)): C(H, 'band_' + n, (-5.8, y, -5.8), (5.8, y + .5, 6.0), lambda q: ramp(AU, 3.0 + side(q) * .6 + (rnd(q.i // 4, q.j, q.n) - .5) * 1.1), dens=4)
    # 額の飾り
    c = V(0, 29.7, -6.6); C(H, 'crest_b', c - V(.9, 1.35, .1), c + V(.9, 1.35, .75), gold(2.0)); C(H, 'crest', c - V(1.25, 2.25, .25), c + V(1.25, 2.25, .25), hexa(c, 2.5, 4.5, 1.1, rim), dens=4); g = c - V(0, .05, .35); C(H, 'crest_g', g - V(.75, 1.25, .25), g + V(.75, 1.25, .25), hexa(g, 1.5, 2.5, .6, stone(1.5, 2.5)), dens=4, inflate=0)
    # 口元の布
    U = under(cloth((.03, .42, 0), .03, 3.9, .75, .1), lambda x: 22.0 + .06 * x * x if abs(x) < 3 else 22.4 + .4 * (abs(x) - 3), 1.2); T = lambda x: 26.95 if abs(x) < 1.25 else 26.7 if abs(x) < 2.25 else 26.45 if abs(x) < 3.25 else 26.2
    C(H, 'mask', (-4.6, 23.0, -5.25), (4.6, 27.0, -4.5), drape(4.6, lambda x: 0, T, U), dens=4); C(H, 'mask_c', (-3.4, 21.8, -5.6), (3.4, 25.2, -4.6), drape(3.4, lambda x: 21.8 + .12 * x * x, lambda x: 25.2 - .12 * x * x, U), dens=4)
    # 襟巻きの後ろと、垂れる端
    C(B, 'neck_b', (-5.5, 21.0, 3.4), (5.5, 24.5, 5.3), cloth((.04, .5, .1), .02, 2.8), dens=4); N = lambda y, b=3.3: cloth((.06, .55, 0), .045, b, 1.1, .15)
    C(B, 'neck_f', (-5.4, 20.6, -5.2), (5.4, 24.4, -4.1), drape(5.4, lambda x: 20.9 + .07 * x * x, None, under(N(0, 2.6), G1, 1.2)), dens=4); C(B, 'neck_g', (-5.6, 19.8, -5.75), (5.6, 23.8, -4.3), drape(5.6, lambda x: 19.9 + .085 * x * x, G1, under(N(0, 3.5), G2, .8)), dens=4); C(B, 'neck_h', (-5.2, 18.6, -5.45), (5.2, 22.4, -4.3), drape(5.2, lambda x: 18.7 + .1 * x * x, G2, N(0, 3.3)), dens=4)
    b = 'scarf_tail'; M.bone(b, B, (4.0, 21.8, -5.0)); F = lambda v: fray(cloth((.55, .06, 0), base=v, warp=.2), .9, NS); C(b, 'tail_a', (2.7, 16.4, -6.1), (5.5, 22.2, -5.6), F(3.4), dens=4); C(b, 'tail_b', (1.8, 15.2, -5.7), (3.5, 21.0, -5.2), F(2.9), dens=4)
    b = 'scarf_end'; M.bone(b, B, (0, 22.4, 5.0)); F = lambda v, d: fray(cloth((.3, .16, 0), base=v, warp=.3), d, NS, 3); C(b, 'end_a', (-5.6, 15.4, 5.2), (2.4, 22.8, 5.7), F(2.2, 1.8), dens=4); C(b, 'end_b', (-3.0, 17.0, 5.7), (4.6, 23.0, 6.2), F(2.7, 1.5), dens=4)

BUG = '''HHG.....|HHGG....|HGGG..H.|GGGD.HH.|DD...HHG|....HHGG|GGG.HHGD|HGGDHGDH|DDDDDDHH|DHHDHHHG|DHGDGGGD|DHGDDDDG|DGGDHHHG|DGGDGGGD|DGGDDDG.|.DD.HG..|...HG...|..GG....'''.split('|')
def scarab(c):
    def f(q):
        if q.face not in NS: return None
        x, y = int(abs(q.x - c[0]) * 4), int((c[1] + 2.25 - q.y) * 4); k = BUG[min(y, 17)][min(x, 7)]; return None if k == '.' else ramp(AU, dict(H=4.3, G=3.2, D=.9)[k] + n1(q) * .5)
    f.holes = True; return f
def chestplate(M):
    M.snap = True; B = 'body'; C = M.C; s = len(M.cubes); A = 'right_arm'; G = 'right_leg'
    # 肩: 3段の金の板。内側に立つ縁
    C(A, 'sleeve', (4, 15.6, -2), (8, 24, 2), sleeve, inflate=.35, dens=4); C(A, 'cuff', (3.7, 14.8, -2.6), (8.8, 17.4, 2.6), fray(sleeve, .8), dens=4); C(A, 'armband', (3.6, 17.2, -2.7), (8.7, 18.5, 2.7), leather(2.2), dens=4)
    for n, c, z, a, lip in (('a', (7.3, 23.6, 0), (4.0, 2.6, 7.0), -18, 0), ('b', (9.4, 21.7, 0), (3.2, 2.6, 6.75), -50, 1), ('c', (9.5, 19.3, 0), (2.8, 1.75, 6.0), -68, 1)):
        turn(M, A, 'pad_' + n, c, z, pad, a, dens=4); r = rot((0, 0, a)); lip and turn(M, A, f'pad_{n}e', V(*c) + r @ V(z[0] / 2, .1, 0), (.75, z[1] + .5, z[2] + .5), gold(3.1), a, dens=4)
    turn(M, A, 'pad_ae', V(7.3, 23.6, 0) + rot((0, 0, -18)) @ V(.2, -1.3, 0), (3.5, .75, 7.5), gold(3.1), -18, dens=4); turn(M, A, 'pad_r', (5.8, 23.8, 0), (.9, 4.4, 8.2), gold(3.1), -10, dens=4)
    # 首の布
    C(B, 'neck_s', (3.9, 21.7, -3.55), (5.15, 24.5, 3.65), cloth((0, .55, .1), base=2.9), dens=4)
    # 帯の脇: 銀の輪、青い帯、銀の口の入れ物と鞘
    C(B, 'loop', (2.6, 11.0, -4.15), (3.1, 13.5, -3.65), silver, dens=4); C(B, 'strap_s', (4.4, 14.5, -3.6), (5.2, 15.9, 3.6), leather(2.2), dens=4)
    sash = lambda q: ramp(AU, 3.1 + n2(q) * .8) if min(q.i, q.w - 1 - q.i) == 0 else bluecloth(q)
    M.bar(B, 'sash', (5.3, 9.0, -4.7), (.8, 11.0, -4.5), 1.5, .5, sash, Z, None, ext=.2, dens=4); M.bar(B, 'sash_s', (5.6, 8.9, -4.8), (5.6, 8.9, 4.4), 1.5, .5, sash, (1, 0, 0), dens=4)
    def mouth(q):
        if q.face in ('north', 'up'): return silver(q) if border(q) == 0 else (14, 11, 12) if border(q) > 1 or q.w < 5 else ramp(AG, .6)
        return leather(1.9)(q)
    turn(M, G, 'pouch', (6.6, 10.0, -2.3), (1.5, 3.0, 2.4), mouth, 8, dens=4)
    # 草摺: 革の縁に金の板。脚について動く
    def tasset(q):
        if q.face in ('west', 'down'): return None
        if q.face == 'up': return ramp(LT, .8)
        u = q.x if q.face in NS else q.z; y = q.y; i = q.i // 2
        if y < 5.9 + 1.1 * rnd(i, q.n, F_(q)): return None
        inn = q.face in NS and u < 2.7; edge = inn or q.i in (0, q.w - 1) or y < 7.4
        return ramp(LT, 2.1 + n2(q) * .8 + (-.9 if abs(y - 7.3) < .15 or inn and 2.45 < u else .5 if abs(y - 7.6) < .2 else 0) - (.7 if y < 6.9 else 0)) if edge else tile(u if q.face in NS else q.z, y - .1, q, 1.25)
    tasset.holes = True; o = (2.0, 11.5, 0); M.put(G, 'tasset', (1.4, 5.6, -4.4), (5.5, 11.6, 4.4), tasset, None, (0, 0, 7), o, dens=4)
    M.put(G, 'tasset_e', (1.2, 5.4, -4.8), (2.2, 11.4, -4.2), fray(leather(2.4), .7), None, (0, 0, 7), o, dens=4)
    M.mirror(s)
    # 胴
    def torso(q):
        if q.face in ('up', 'down'): return ramp(LT, .8)
        if q.face not in NS: return ramp(LT, 1.7 + n2(q) * .7 + (-.9 if abs(q.z) < .2 else .4 if abs(abs(q.z) - .5) < .2 else 0))
        x, y = abs(q.x), q.y; w = 3.4 + .8 * clip((21.4 - y) / 1.5) - .9 * clip((16.4 - y) / 2.4); return tile(q.x, y - .4, q) if x < w else ramp(LT, .7 if x < w + .25 else 2.3 + n2(q) * .7 + (.4 if x < w + .5 else 0) - (.8 if x > 4.6 else 0))
    C(B, 'torso', (-5.0, 12.4, -3.2), (5.0, 23.0, 3.2), torso, dens=4)
    ST = leather(2.35)
    for n, z in (('f', -1), ('b', 1)):
        M.bar(B, f'strap_{n}2', (5.0, 15.3, 3.5 * z), (-4.4, 21.7, 3.5 * z), 1.5, .75, ST, (0, 0, z), dens=4); M.bar(B, f'strap_{n}1', (-5.0, 15.3, 3.75 * z), (4.4, 21.7, 3.75 * z), 1.5, .75, ST, (0, 0, z), dens=4)
    at = lambda t, sg: V(sg * (-5.0 + 9.4 * t), 15.3 + 6.4 * t, -4.2); d = lambda sg: V(sg * 9.4, 6.4, 0)
    def frame(q): return silver(q) if q.face not in NS else silver(q) if border(q) < 2 or q.w // 2 <= q.i <= q.w // 2 + 1 and q.j < q.h * .6 else None
    frame.holes = True; e = unit(d(1)); M.bar(B, 'buckle', at(.71, 1) - e * 1.1, at(.71, 1) + e * 1.1, 2.25, .5, frame, Z, dens=4)
    for k, (t, sg, w) in enumerate(((.30, 1, .5), (.19, 1, .5), (.72, -1, .5))): p = at(t, sg) + V(0, 0, .1 + .25 * (sg < 0)); u = unit(d(sg)); M.bar(B, f'keeper_{k}', p - u * w / 2, p + u * w / 2, 2.0, .5, silver, Z, dens=4)
    turn(M, B, 'rivet', at(.25, -1) + V(0, 0, .2), (.5, .5, .5), silver, 45)
    # ベルトとスカラベ
    C(B, 'belt_u', (-5.1, 12.9, -3.5), (5.1, 14.3, 3.5), leather(1.9), dens=4); C(B, 'belt', (-5.3, 11.3, -3.85), (5.3, 13.1, 3.85), leather(2.4), dens=4)
    c = V(0, 12.3, -4.8); C(B, 'bug_b', c - V(1.0, 1.25, -.1), c + V(1.0, 1.25, .8), gold(1.6)); C(B, 'bug', c - V(2, 2.25, .25), c + V(2, 2.25, .25), scarab(c), dens=4)
    shell = lambda q: ramp(AU, (.8 if abs(q.x) < .25 and q.face == 'north' or q.j == 0 else 3.6 - .25 * q.j + (.5 if q.x > 0 else 0)) + n1(q) * .4 + side(q) * .3)
    C(B, 'bug_s', c + V(-.75, -1.5, -.75), c + V(.75, .25, .1), shell, dens=4); C(B, 'bug_h', c + V(-.75, .2, -.6), c + V(.75, .85, .1), gold(3.0), dens=4)
    for k, (w, h) in enumerate(((1.5, 1.0), (1.0, 1.5))): C(B, f'bug_d{k}', c + V(-w / 2, 1.7 - h / 2, -.65), c + V(w / 2, 1.7 + h / 2, .1), lambda q: ramp(AU, 3.4 + .5 * (q.x > 0) - .8 * (q.y < 13.6) + n1(q) * .4), dens=4)
    C(B, 'neck_b', (-4.9, 21.6, 2.8), (4.9, 24.7, 4.5), cloth((.04, .5, .1), .02, 2.7), dens=4); N = lambda b: cloth((.06, .55, 0), .05, b, 1.1, .15)
    C(B, 'neck_f', (-4.9, 21.2, -4.4), (4.9, 24.3, -3.3), drape(4.9, lambda x: 21.6 + .07 * x * x, None, under(N(2.7), lambda x: 22.4 + .055 * x * x, 1.2)), dens=4); C(B, 'neck_g', (-5.1, 20.2, -4.85), (5.1, 24.0, -3.5), drape(5.1, lambda x: 20.3 + .1 * x * x, lambda x: 22.4 + .055 * x * x, N(3.3)), dens=4)
    # 前垂れ
    b = 'tabard'; M.bone(b, B, (0, 11.4, -4.2))
    def tab(q):
        if q.face not in NS: return None
        x, y = abs(q.x), q.y; lo = 2.6 + 1.0 * x + 1.3 * rnd(q.i // 2, 31) - 1.2 * (x > 1.7)
        if y < lo or 1.2 < x < 1.55 and 5.3 < y < 6.1: return None
        s = (y * .3 - x * .62 + .12 * math.sin(y * 1.3) + .2) % 1; return ramp(CL, 3.5 + .7 - 1.9 * s ** 1.3 + n2(q) * .35 + (.5 if x > 1.9 else 0) - .6 * (y > 10.2))
    tab.holes = True; C(b, 'tabard', (-2.25, 2.4, -4.8), (2.25, 11.6, -4.3), tab, dens=4)
    # 絵で右 (キャラの左) の長い鞘と、肩の後ろへ流れる布
    G = 'left_leg'; M.bar(G, 'scab', (-7.4, 3.6, -1.7), (-6.6, 9.0, -2.1), 1.5, 1.0, leather(1.9), (-1, 0, 0), dens=4); M.bar(G, 'scab_t', (-7.55, 2.6, -1.63), (-7.4, 3.8, -1.7), 1.75, 1.25, silver, (-1, 0, 0), dens=4); C('right_leg', 'scab_r', (5.9, 5.6, -2.8), (6.9, 9.0, -1.4), leather(1.8), dens=4)
    b = 'stream'; p0 = V(-3.6, 22.0, 4.7); M.bone(b, B, p0.tolist()); O = (-.2, .35, 1); K_ = lambda v: cloth((.55, .05, 0), base=v, warp=.2)
    p1, p2, p3 = V(-8.0, 17.0, 6.8), V(-12.0, 13.6, 8.2), V(-10.2, 11.6, 8.4); M.bar(b, 'stream_a', p1, p0, 3.0, .5, K_(2.8), O, None, ext=.2, dens=4); M.bar(b, 'stream_b', p2, p1 + V(-.3, .4, 0), 1.75, .5, fray(K_(3.2), 2.2, (*NS, 'up')), O, dens=4); M.bar(b, 'stream_c', p3, p1 + V(.4, .2, .1), 1.75, .5, fray(K_(2.7), 1.8, (*NS, 'up')), O, dens=4)

def leggings(M):
    M.snap = True; B = 'body'; C = M.C; s = len(M.cubes); A = 'right_leg'; X = 2.4
    T = lambda b, k=(.22, .26, .2): cloth(k, base=b, amp=.7, warp=.6)
    C(A, 'thigh', (.02, 6.6, -2.7), (4.5, 11.4, 2.7), T(1.6), dens=4); C(A, 'puff', (.04, 6.6, -3.05), (4.8, 9.6, 3.05), T(1.7), dens=4); C(A, 'calf', (.15, 3.6, -2.8), (4.45, 5.9, 2.8), T(1.7), dens=4); C(A, 'band', (.05, 5.3, -3.15), (4.85, 6.5, 3.15), leather(1.7), dens=4)
    def wrap(q):
        if q.face in ('up', 'down'): return ramp(CL, 1.2)
        u = (q.x if q.face in NS else q.z) * (1 if q.face in ('north', 'east') else -1); y = q.y - 1.0 + .12 * u; k = math.floor(y / .75); e = y - k * .75 - .37 - (.24 * u if k % 2 else 0); return ramp(CL, 1.0 if abs(e + .3) < .13 else 2.7 + e + n2(q) * .5 + side(q) * .4)
    C(A, 'wrap', (.1, 1.1, -2.5), (4.3, 3.8, 2.5), wrap, dens=4); C(A, 'shoe', (.05, 0, -2.75), (4.4, 1.3, 2.75), leather(1.7), dens=4)
    # 膝: 段で八角にした金の板
    k = lambda z, w, h, t: ((X - w / 2, 5.9 - h / 2, z), (X + w / 2, 5.9 + h / 2, z + t))
    for n, w, h, z in (('a', 3.0, 2.0, -4.1), ('b', 2.5, 2.5, -4.17), ('c', 2.0, 3.0, -4.03)): C(A, 'knee_' + n, *k(z, w, h, 1.1), lambda q: ramp(AU, (3.7 if q.i == 0 or q.j == 0 else 2.3 if border(q) == 0 else .7) + n2(q) * .5 + side(q) * .3), dens=4)
    C(A, 'knee_d', *k(-4.45, 1.5, 2.0, .7), gold(3.0), dens=4); C(A, 'knee_e', *k(-4.47, 2.0, 1.5, .7), gold(2.8), dens=4)
    # 腰の短剣と、それを吊る革帯
    p = lambda u: V(6.25, 3.9, -.5) + V(-.09, 1, 0) * u; O = (1, .09, 0)
    M.bar(A, 'sheath', p(0), p(4.6), 1.5, 1.0, leather(2.0), O, dens=4); M.bar(A, 'sheath_b', p(3.2), p(4.2), 1.75, 1.25, leather(2.6), O, dens=4); M.bar(A, 'guard', p(4.5), p(5.2), 1.75, 1.25, silver, O, dens=4); M.bar(A, 'grip', p(5.1), p(7.4), 1.0, .75, lambda q: ramp(LT, 2.6 - 1.2 * (q.j % 3 == 0) + side(q) * .5 + n1(q) * .4), O, dens=4); M.bar(A, 'pommel', p(7.2), p(8.0), 1.25, 1.0, silver, O, dens=4)
    M.bar(B, 'sling', (5.2, 7.6, -4.05), (1.9, 10.4, -4.05), 1.0, .5, leather(2.3), Z, None, ext=.2, dens=4); M.bar(B, 'sling_k', (3.45, 9.0, -4.1), (3.85, 8.7, -4.1), 1.5, .5, silver, Z, dens=4)
    b = 'right_drape'; M.bone(b, A, (5.0, 10.0, 2.4)); M.bar(b, 'drape', (6.1, 2.4, 3.3), (4.9, 10.0, 2.2), 2.5, .5, trimmed(bluecloth, 2, .8, .35), (1, .15, .1), dens=4)
    M.mirror(s)
    # 腰: 布、革帯2本、青い帯
    C(B, 'waist', (-4.6, 12.2, -2.6), (4.6, 13.4, 2.6), cloth((.12, .5, .1), base=3.3), dens=4); C(B, 'belt', (-4.9, 11.2, -3.05), (4.9, 12.5, 3.05), leather(2.0), dens=4); C(B, 'belt_d', (-5.0, 10.0, -3.2), (5.0, 11.4, 3.2), leather(2.3), dens=4); M.bar(B, 'belt_x', (5.1, 10.4, -3.45), (-4.9, 11.9, -3.45), 1.25, .5, leather(2.6), Z, dens=4)
    sash = lambda q: ramp(AU, 3.0 + n2(q) * .8) if min(q.i, q.w - 1 - q.i) == 0 else bluecloth(q)
    M.bar(B, 'blue', (1.6, 10.2, -3.9), (-5.2, 9.5, -3.9), 1.25, .5, sash, Z, dens=4); C(B, 'blue_s', (-5.4, 8.9, -4.1), (-4.8, 10.1, 3.5), lambda q: ramp(AU, 3.0 + n2(q) * .8) if q.j in (0, q.h - 1) else bluecloth(q), dens=4)
    # 破れた腰布 (横は体に、前と後ろは脚に合わせて持ち上がる)
    C(B, 'hips', (-5.2, 7.0, -3.45), (5.2, 10.2, 3.45), fray(cloth((.1, .4, .22), base=3.1), 1.8, ('east', 'west')), dens=4)
    def torn(low, k, bow=0., base=3.0):
        p = cloth(k, bow, base, 1.0, .25)
        def f(q):
            if q.face not in NS: return None
            e = q.y - low(q.x) - 1.0 * rnd(q.i // 3, 41); return None if e < 0 else ramp(CL, 4.4) if e < .25 else p(q)
        f.holes = True; return f
    b = 'apron'; M.bone(b, B, (0, 10.4, -3.4)); C(b, 'apron_c', (-2.5, 4.4, -3.75), (2.0, 10.4, -3.25), torn(lambda x: 5.0 + 1.3 * abs(math.sin(1.7 * x + .4)), (.5, .08, 0), 0, 2.7), dens=4)
    C(b, 'apron', (-4.9, 6.6, -3.95), (4.9, 10.4, -3.45), torn(lambda x: 9.9 - .55 * (x + 1.6) if x > -1.6 else 9.9 - 1.0 * (-x - 1.6), (-.22, .48, 0), 0, 3.7), dens=4)
    b = 'apron_b'; M.bone(b, B, (0, 10.4, 3.4)); C(b, 'apron_b', (-4.9, 5.0, 3.35), (4.9, 10.6, 3.85), torn(lambda x: 5.2 + .25 * abs(x), (.05, .35, 0), .03, 3.0), dens=4)
    # 正面に垂れる青い帯と、ベルトにかけた輪
    b = 'sash'; M.bone(b, B, (-3.1, 10.4, -4.3)); C(b, 'sash', (-3.85, 6.6, -4.75), (-2.35, 11.0, -4.45), trimmed(bluecloth, 1, .8, .7), dens=4, inflate=0)
    C(B, 'sash_k', (-4.0, 10.4, -4.8), (-2.2, 12.8, -3.2), lambda q: ramp(AU, 3.1 + n2(q) * .8 + side(q) * .4) if q.i < 2 or q.i > q.w - 3 or q.j == q.h - 1 else bluecloth(q), dens=4)

def boots(M):
    M.snap = True; C = M.C; s = len(M.cubes); A = 'right_leg'; X = 2.45
    def shaft(q):
        v = 1.9 + n2(q) * .9 + side(q) * .5 - (.8 if (q.y + .12 * q.x + .3 * math.sin(q.z)) % 1.4 < .25 and q.y < 3 else 0); return ramp(LT, v) if q.face != 'up' else ramp(LT, .4)
    C(A, 'shaft', (.05, .9, -3.0), (4.7, 4.4, 3.0), shaft, dens=4)
    # 交差する包帯
    def wrap(q):
        if q.face in ('up', 'down'): return None
        if q.face in NS: u = (q.x - X) * (1 if q.face == 'north' else -1); a, b = 3.3 - .28 * u, 3.3 + .28 * u
        else: a, b = 3.95 - .05 * q.z, 2.65 + .05 * q.z
        for c in (a, b):
            if abs(q.y - c) < .5: return ramp(CL, 2.7 + .9 * (q.y - c) - (.9 if q.y < c - .3 else 0) + n2(q) * .7)
        return None
    wrap.holes = True; C(A, 'wrap', (.03, 1.6, -3.2), (4.9, 5.0, 3.2), wrap, dens=4, inflate=.02)
    # 折り返した口: 前に切れこみ、金の縁
    def cuff(q):
        if q.face == 'down': return ramp(LT, .6)
        if q.face == 'up': return ramp(LT, .5 + n2(q) * .5) if border(q) > 1 else ramp(LT, 2.9)
        y = q.y - 4.1; g = ramp(AU, 2.9 + n2(q) * .8)
        if q.face == 'north':
            d = abs(q.x - 2.8) - (.5 + .12 * (2.5 - y))
            if d < 0: return g if abs(q.y - 5.6) < .2 else None
            if d < .4: return g
        return g if y < .5 else ramp(LT, 2.3 + n2(q) * .9 + side(q) * .4 + .15 * y)
    cuff.holes = True; C(A, 'cuff', (.05, 4.1, -3.75), (5.55, 6.5, 3.75), cuff, dens=4, inflate=0); C(A, 'cuff_i', (.3, 4.5, -3.3), (5.1, 6.0, 3.3), leather(1.5, False), dens=4, inflate=.08)
    g = V(2.8, 4.7, -3.4); C(A, 'gem', g - V(.5, .6, .25), g + V(.5, .6, .25), lambda q: jewel(q, q.x - g[0], q.y - g[1], 1, 1.0) if q.face == 'north' else ramp(BL, 1.5), dens=4)
    # 靴底、つま先の金の板2枚
    so = lambda q: ramp(LT, .7 + n2(q) * .6 + side(q) * .4); C(A, 'sole', (.05, 0, -6.6), (5.1, .9, 3.5), so); C(A, 'sole_t', (.6, .1, -7.1), (4.6, .6, -6.1), so)
    toe = lambda q: ramp(AU, (3.6 if q.face == 'north' and q.j < 2 or q.face == 'up' and q.j > q.h - 3 else 2.6) + (.6 if .35 < (q.i + .5) / q.w < .6 else 0) + side(q) * .4 + n2(q) * .7 - (1.0 if q.face != 'up' and q.j == q.h - 1 else 0))
    C(A, 'toe', (.3, .8, -6.4), (4.8, 2.3, -3.2), toe, dens=4); C(A, 'toe_f', (.9, .8, -6.9), (4.2, 1.9, -5.8), toe, dens=4); C(A, 'toe_u', (.7, 2.1, -5.9), (4.4, 2.8, -3.0), leather(2.2, False), dens=4)
    M.put(A, 'instep', (.08, 1.6, -4.7), (5.2, 3.3, -2.4), toe, None, (-16, 0, 0), (X, 2.4, -3.5), dens=4); M.put(A, 'instep_s', (4.4, .7, -4.4), (5.3, 2.4, -2.6), gold(2.3), None, (-16, 0, 0), (X, 2.4, -3.5), dens=4); C(A, 'heel', (.35, .6, 1.3), (4.85, 2.1, 3.3), leather(1.8), dens=4)
    # かかとの翼
    b = 'right_wing'; m = V(5.35, 2.2, 1.7); M.bone(b, A, m.tolist())
    for k, a in enumerate((0, 45)): M.put(b, f'medal_{k}', m - V(.4 + .03 * k, .9, .9), m + V(.4 + .03 * k, .9, .9), gold(2.9), None, (a, 0, 0), m.tolist(), dens=4)
    o = m + V(.3, 0, 0); M.put(b, 'medal_g', o - V(.25, .4, .4), o + V(.25, .4, .4), lambda q: jewel(q, q.z - o[2], q.y - o[1], .8, .8) if q.face == 'east' else ramp(BL, 1.6), None, (0, 0, 0), o.tolist(), dens=4)
    fe = lambda q: ramp(AU, 3.0 + (.8 if q.i == 0 else -.9 if q.i == q.w - 1 else 0) + side(q) * .4 + n2(q) * .5 + .5 * (1 - q.j / q.h))
    for k, (d, L, w) in enumerate((((.12, 1, .42), 4.4, 1.0), ((.1, .85, .72), 3.6, 1.0), ((.08, .6, 1), 2.7, .75))): u = unit(d); M.bar(b, f'plume_{k}', m + V(.05 * k, 0, 0) + u * .5, m + V(.05 * k, 0, 0) + u * L, w, .5, fe, (1, 0, 0), dens=4)
    M.mirror(s)

L = 6.
def floating(t):
    w = lambda k, ph=0: math.sin(2 * math.pi * (k * t / L + ph)); r = lambda x=0, y=0, z=0: (rot((x, y, z)), None, None)
    return dict(scarf_tail=r(x=2 + 2 * w(2), z=2 * w(1)), scarf_end=r(x=-3 + 3 * w(2, .2)), stream=r(x=-4 + 4 * w(2, .1), y=6 * w(1), z=4 * w(2)), tabard=r(x=1.5 + 1.5 * w(2, .3)), apron=r(x=1 + 1 * w(2, .1)), apron_b=r(x=-1.5 + 1.5 * w(2)), sash=r(x=2.5 + 1.5 * w(2, .4)),
        right_drape=r(x=-2 + 2 * w(2), z=2 + 2 * w(2, .2)), left_drape=r(x=-2 + 2 * w(2, .5), z=-2 - 2 * w(2, .7)), right_wing=r(y=5 + 5 * w(4)), left_wing=r(y=-5 - 5 * w(4)))
def follow(right, left): return dict(tabard=max(0, right, left) * .9, apron=max(0, right, left) * .9, sash=max(0, right, left) * .9, apron_b=min(0, right, left) * .8)       # 脚の角度 (前へ振ると +) に合わせて、前と後ろの布を持ち上げる
RL = 'root.getChild("right_leg").xRot, root.getChild("left_leg").xRot'; UP, BK = f' + .9F * Math.min(0, Math.min({RL}))', f' + .8F * Math.max(0, Math.max({RL}))'
JAVA = dict(helmet=[('scarf_tail', 'body', dict(xRot='-rad(2 + 2 * w(s, 2, 0))', zRot='rad(2 * w(s, 1, 0))')), ('scarf_end', 'body', dict(xRot='rad(3 - 3 * w(s, 2, .2F))'))],
    chestplate=[('stream', 'body', dict(xRot='rad(4 - 4 * w(s, 2, .1F))', yRot='-rad(6 * w(s, 1, 0))', zRot='rad(4 * w(s, 2, 0))')), ('tabard', 'body', dict(xRot='-rad(1.5F + 1.5F * w(s, 2, .3F))' + UP))],
    leggings=[('apron', 'body', dict(xRot='-rad(1 + w(s, 2, .1F))' + UP)), ('apron_b', 'body', dict(xRot='rad(1.5F - 1.5F * w(s, 2, 0))' + BK)), ('sash', 'body', dict(xRot='-rad(2.5F + 1.5F * w(s, 2, .4F))' + UP)), ('right_drape', 'right_leg', dict(xRot='rad(2 - 2 * w(s, 2, 0))', zRot='rad(2 + 2 * w(s, 2, .2F))')), ('left_drape', 'left_leg', dict(xRot='rad(2 - 2 * w(s, 2, .5F))', zRot='-rad(2 + 2 * w(s, 2, .7F))'))],
    boots=[('right_wing', 'right_leg', dict(yRot='-rad(5 + 5 * w(s, 4, 0))')), ('left_wing', 'left_leg', dict(yRot='rad(5 + 5 * w(s, 4, 0))'))])
K = Series('sand_king', '砂王シリーズ', (helmet, chestplate, leggings, boots), floating, L, JAVA, follow=follow)
if __name__ == '__main__': K.main()
