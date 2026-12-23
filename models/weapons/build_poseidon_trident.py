"""ポセイドンの三叉槍。高さ 47 (中央の穂先 47、石突の先 0)、幅は左右 7.9 ずつ。左右対称。
形は元の絵を 27.8 度起こした画面から写す: I(dx, y) は柄の中心から右へ dx、絵の上から y。"""
import math, os
from itemgen import Item, hexc, ramp, rnd
HERE = os.path.dirname(os.path.abspath(__file__)); R_ = lambda *h: [hexc(x) for x in h]
AQ = R_('#0c3350', '#17607f', '#2397ab', '#4fd0d0', '#94f2e6', '#e6fffb')                          # 水晶 (穂先・渦・ひれ)
BL = R_('#06152b', '#0b2649', '#134275', '#1f689f', '#3796c2', '#6accdf')                          # 深い青 (柄・渦の内側)
GO = R_('#4a290d', '#87501a', '#c07c2b', '#e6a748', '#ffd98a'); GL = R_('#1a9fe0', '#4fdcff', '#aaf6ff', '#ffffff'); WA = R_('#3a8fc0', '#6fc6e2', '#b4ecf6', '#f2ffff'); BA = R_('#2a211d', '#8c7f77', '#c4b7ab', '#e6dccf')
M = Item('poseidon_trident', tex=128, oy=-15.5, D=3); U = 47 / 1248
I = lambda dx, y: (dx * U, (1383 - y) * U); GEM = I(0, 550)
n_ = lambda q, k=0: rnd(q.i, q.j, q.n, k) - .5
patch = lambda q, k=0: rnd(math.floor(abs(q.x) * 1.5 + 40), math.floor(q.y * 1.1 + 40), k) - .5
side = lambda q: dict(up=.8, down=-.9, west=-.3, east=-.3).get(q.face, 0)
front = lambda q: q.face == 'north'
def dist(p, L):
    b = 99
    for (ax, ay), (bx, by) in zip(L, L[1:]): dx, dy = bx - ax, by - ay; t = max(0, min(1, ((p[0] - ax) * dx + (p[1] - ay) * dy) / (dx * dx + dy * dy))); b = min(b, math.hypot(p[0] - ax - dx * t, p[1] - ay - dy * t))
    return b
# ---- 塗り
def crys(v0, y0, y1, dv=1.5):                                                                     # y0 (下) から y1 (上) へ明るくなる水晶。左の縁に光、右の縁に影
    def f(q):
        h = min(1, max(0, (q.y - y0) / (y1 - y0))); v = v0 + .35 + dv * h + patch(q) * 1.1 + n_(q) * .5 + side(q)
        if front(q): v += .7 if q.i == 0 else -.5 if q.i == q.w - 1 and q.w > 1 else 0; v += .6 if q.j == 0 else 0
        return ramp(AQ, v)
    return f
def ridge(q): h = min(1, max(0, (q.y - 35) / 8)); return ramp(AQ, 4.2 + .8 * h + n_(q) * .5 + side(q) * .3)
def deep(q): return ramp(BL, 1.6 + 1.6 * min(1, max(0, (q.y - 35) / 5)) + n_(q) * .8 + side(q) * .6)
def curl(q):                                                                                      # 渦: 外側の縁 (lx が負) は明るい水晶、内側は深い青
    a = q.lx / q.sx + .5
    if q.face == 'west': return ramp(AQ, 4.1 + n_(q) * 1.1)
    if q.face == 'east' or a > .72: return ramp(BL, 1.2 + n_(q) * .9)
    return ramp(AQ, (4.2 if a < .2 else 3.1 if a < .42 else 1.9) + patch(q, 3) * 1.1 + n_(q) * .6 + side(q) * .4) if a < .55 else ramp(BL, 2.7 + n_(q) * .9)
def gold(q):
    v = 2.35 + n_(q) * .8 + side(q)
    if front(q): v += .9 if q.j == 0 or q.i == 0 else -.8 if q.j == q.h - 1 else 0
    return ramp(GO, v)
def band(q): return ramp(GO, 2.2 + n_(q) * .6 + side(q) * .8 + ((1.4 if .25 < q.lx / q.sx + .5 < .6 else 0) + (.4 if q.j == 0 else -.8 if q.j == q.h - 1 else 0) if front(q) else 0))
def eyed(q): return ramp(BL, .2) if front(q) and abs(q.lx) < .3 and abs(q.ly - .15) < .2 else gold(q)
VEIN = [[I(*p) for p in L] for L in (((0, 552), (4, 530), (10, 515), (4, 503)), ((0, 552), (-12, 532), (-22, 522)), ((0, 552), (-25, 555), (-45, 545)), ((0, 552), (20, 540), (30, 552), (48, 556)), ((0, 552), (-14, 565), (-20, 582), (-30, 588)), ((0, 552), (12, 562), (20, 582), (28, 592)), ((0, 552), (2, 572), (-2, 592)))]
def orb(q):
    d = math.hypot(q.x - GEM[0], q.y - GEM[1]); w = min(dist((q.x, q.y), L) for L in VEIN)
    if not front(q): return ramp(BL, 3 + n_(q))
    if w < .085 + .05 * (d < 1): return ramp(GL, 2.8 + n_(q) * .5)
    if d < .42: return ramp(GL, 3)
    if d < .85: return ramp(GL, 1.5 + n_(q) * .8)
    if d < 1.4: return ramp(GL, .5 + n_(q) * 1.3)
    return ramp(BL, (1.0 if d < 1.62 or d > 1.95 else 3.6) + patch(q, 8) * 1.4 + n_(q) * 1.2)
def jewel(q): return ramp(GL, 1.4 + (.9 if q.lx < 0 else -.3) + (.6 if q.ly > 0 else -.4) + n_(q) * .6) if front(q) else ramp(GL, .8)
def water(q): return ramp(WA, 1.6 + n_(q) * 1.7 + (.8 if front(q) and q.i == 0 else 0) + side(q) * .4)
def shaft(lite):                                                                                  # 柄: 縦の筋の入った深い青。lite の区間は青緑の斑 (沈船の銅のさび)
    def f(q):
        c = q.i if q.face in ('north', 'west') else 0; v = 1.5 + (.9 if c % 3 == 1 else -.3) + n_(q) * .5 + side(q) * .5; p = rnd(q.i, q.j // 2, q.n, 9)
        if lite and p > .56: return ramp(AQ, 1.5 + (p - .56) * 4 + n_(q) * .5)
        if lite and p < .07: return ramp(GO, .6 + n_(q))
        return ramp(BL, v)
    return f
def spark(q): return ramp(GL, 2.55 + n_(q) * .9)
def glow(q): return ramp(GL, 1.9 + n_(q) * .9)
def shell(q): return ramp(BA, 0) if front(q) and abs(q.lx) < .22 and abs(q.ly) < .22 else ramp(BA, 2.2 + n_(q) * .9 + side(q) * .6)
def web(q): return ramp(AQ, 2.3 + patch(q, 6) * 1.5 + n_(q) * .8 + side(q) * .5)
def ray(q): return ramp(AQ, 3.6 + n_(q) * .9 + side(q) * .5)
# ---- 部品の置き方 (絵の座標の四角・曲線)
def col(name, x0, x1, y0, y1, d, p, **k): (ax, ay), (bx, by) = I(x0, y1), I(x1, y0); return M.box(name, ((ax + bx) / 2, (ay + by) / 2, 0), (bx - ax, by - ay, d), p, **k)
def curve(P, n):                                                                                  # 点を通る滑らかな曲線を n 本の線分に分ける
    P = [(2 * P[0][0] - P[1][0], 2 * P[0][1] - P[1][1]), *P, (2 * P[-1][0] - P[-2][0], 2 * P[-1][1] - P[-2][1])]; D = []
    for a, b, c, d in zip(P, P[1:], P[2:], P[3:]):
        for k in range(20): t = k / 20; D.append(tuple(.5 * (2 * b[i] + (c[i] - a[i]) * t + (2 * a[i] - 5 * b[i] + 4 * c[i] - d[i]) * t * t + (3 * b[i] - a[i] - 3 * c[i] + d[i]) * t ** 3) for i in (0, 1)))
    D.append(P[-2]); S = [0]
    for a, b in zip(D, D[1:]): S.append(S[-1] + math.dist(a, b))
    o = []
    for k in range(n + 1): s = S[-1] * k / n; i = max(j for j in range(len(S)) if S[j] <= s + 1e-9); o.append(D[i])
    return o
def tube(name, P, n, w, d, paint, light=0, mirror=True, ov=.16):                                   # w, d は (始め, 終わり)
    C = [I(*p) for p in curve(P, n)]
    for k, (a, b) in enumerate(zip(C, C[1:])): t = k / max(1, n - 1); M.seg(f'{name}_{k}', a, b, w[0] + (w[1] - w[0]) * t, d[0] + (d[1] - d[0]) * t + .06 * (k % 2), paint, ext=(ov * w[0], ov * w[0]), mirror=mirror, light=light)

# ---- 中央の穂先
M.group = 'prong_mid'; T = crys(2.3, 40, 47, 1.9)
for k, (h, y0, y1, d) in enumerate(((16, 164, 300, 1.75), (24, 197, 296, 1.45), (32, 225, 292, 1.2), (41, 253, 287, .95))): col(f'mid_{k}', -h, h, y0, y1, d, T, light=8)
col('mid_barb', 40, 53, 280, 303, .8, crys(3, 38, 42), mirror=True, light=8); col('mid_notch', 17, 39, 286, 300, .7, deep, mirror=True)
col('mid_ridge', -5, 5, 135, 446, 2.15, ridge, light=13); col('mid_core', -15, 15, 296, 448, 1.15, deep); col('mid_edge', 14, 26, 298, 446, 1.5, crys(1.5, 35, 41, 2.0), mirror=True, light=6)
# ---- 左右の穂先
M.group = 'prong_side'; T = crys(1.5, 35, 44, 2.6)
for k, (x0, x1, y0, y1, d) in enumerate(((118, 130, 221, 372, 1.5), (110, 119, 247, 384, 1.75), (103, 111, 265, 386, 1.6), (97, 104, 285, 386, 1.4), (86, 96, 306, 380, 1.15))): col(f'side_{k}', x0, x1, y0, y1, d, T, mirror=True, light=8)
for k, (x0, x1, y0, y1) in enumerate(((129, 138, 310, 326), (137, 146, 318, 333), (145, 153, 326, 344))): col(f'hook_{k}', x0, x1, y0, y1, 1.1 - .12 * k, crys(3, 38, 41), mirror=True, light=8)
for k, (x0, x1, y0, y1, d) in enumerate(((106, 121, 370, 480, 1.5), (120, 131, 392, 480, 1.3), (130, 140, 413, 482, 1.1), (139, 149, 440, 482, .9))): col(f'base_{k}', x0, x1, y0, y1, d, T, mirror=True)
M.group = 'gold'
col('trim_0', 95, 107, 380, 414, 1.95, gold, mirror=True); col('trim_1', 100, 111, 408, 456, 2.0, gold, mirror=True); tube('trim_2', ((106, 450), (92, 468), (74, 483), (52, 495)), 3, (.62, .62), (2.0, 2.1), gold)
tube('trim_3', ((84, 480), (70, 474), (56, 482), (48, 494)), 3, (.42, .42), (1.5, 1.5), gold)
# ---- 渦巻く波 (上から大・中・小)
M.group = 'waves'
tube('wave_a', ((52, 556), (84, 522), (118, 489), (152, 470), (182, 478), (200, 502), (203, 532), (196, 552)), 10, (1.55, 1.15), (2.0, 1.5), curl)
tube('wave_b', ((32, 612), (66, 580), (98, 556), (124, 552), (140, 564), (143, 580), (133, 592)), 8, (1.25, .8), (1.8, 1.4), curl)
tube('wave_c', ((20, 640), (48, 616), (72, 612), (88, 622), (90, 638), (80, 645)), 6, (.95, .6), (1.6, 1.2), curl)
M.group = 'gold'
tube('vine_b', ((52, 604), (78, 584), (100, 571), (120, 569)), 4, (.5, .4), (1.5, 1.2), gold); tube('vine_c', ((14, 646), (42, 630), (72, 623)), 3, (.45, .38), (1.9, 1.5), gold)
tube('claw', ((10, 650), (34, 649), (50, 654), (60, 668)), 3, (.62, .5), (2.1, 1.7), gold); col('leaf', 62, 82, 598, 610, 1.3, gold, mirror=True)
# ---- 宝珠と、それを囲む2匹の海竜
M.group = 'core'
M.box('orb_a', (*GEM, 0), (3.9, 2.5, 1.9), orb, light=12, D=6); M.box('orb_b', (*GEM, 0), (2.5, 3.9, 1.95), orb, light=12, D=6); M.box('orb_c', (*GEM, 0), (3.3, 3.3, 2.0), orb, light=12, D=6)
M.box('orb_d', (*GEM, 0), (2.44, 1.44, 2.5), orb, light=15, D=6); M.box('orb_e', (*GEM, 0), (1.44, 2.44, 2.55), orb, light=15, D=6); M.box('orb_f', (*GEM, 0), (1.2, 1.2, 3.0), orb, light=15, D=6)
M.box('orb_low', (*I(0, 605), 0), (1.5, 1.6, 1.5), deep, rot=45)
M.group = 'gold'
tube('ring', ((58, 508), (71, 532), (68, 562), (48, 590), (24, 616), (2, 641)), 8, (.78, .72), (2.3, 2.2), gold)
M.seg('drake_head', I(64, 512), I(34, 500), .92, 2.75, eyed, mirror=True); M.seg('drake_snout', I(38, 502), I(22, 503), .6, 2.5, gold, mirror=True); M.seg('drake_jaw', I(60, 520), I(34, 526), .42, 2.4, gold, mirror=True); M.nib('drake_horn', I(58, 504), I(76, 488), .55, 2.2, gold, mirror=True)
M.seg('crown_leg', I(22, 494), I(4, 474), .6, 1.9, gold, mirror=True); M.box('crown', (*I(0, 456), 0), (1.35, 1.35, 2.35), gold, rot=45); M.seg('crown_top', I(0, 456), I(0, 430), .55, 2.45, gold); M.seg('crown_arm', I(10, 463), I(34, 463), .55, 1.8, gold, mirror=True); col('crown_drop', 26, 35, 462, 478, 1.6, gold, mirror=True); M.box('crown_gem', (*I(0, 457), 0), (.75, .85, 2.9), jewel, light=15)
M.box('knot', (*I(0, 655), 0), (1.45, 1.45, 2.55), gold, rot=45); M.box('knot_in', (*I(0, 655), 0), (1.3, 1.3, 2.4), gold); M.box('knot_gem', (*I(0, 655), 0), (.8, .8, 3.0), jewel, light=15)
# ---- 柄
M.group = 'shaft'; W = 1.75; b_ = lambda n, y0, y1, w, d, p, **k: M.box(n, (0, (I(0, y0)[1] + I(0, y1)[1]) / 2, 0), (w, (y1 - y0) * U, d), p, **k)
b_('neck', 640, 690, 1.6, 1.6, shaft(0)); b_('shaft_a', 685, 826, W, W, shaft(0)); b_('shaft_b', 825, 1056, W, W, shaft(1)); b_('shaft_c', 1055, 1234, W, W, shaft(0)); b_('shaft_d', 1225, 1300, 1.6, 1.6, shaft(0))
B = [b_('band_0', 681, 697, 2.3, 2.3, band)]
for k, y in enumerate((817, 1047, 1225)): b_(f'band_{k + 1}', y, y + 16, 2.3, 2.3, band, like=B[0])
b_('band_4', 1252, 1278, 2.35, 2.35, band); M.box('band_star', (*I(0, 1266), 0), (1.35, 1.35, 2.7), gold, rot=45); M.box('band_gem', (*I(0, 1266), 0), (.8, .8, 3.1), jewel, light=15)
w0 = M.seg('wrap_0', I(-26, 735), I(26, 706), .5, 2.05, gold)
for k, (a, b) in enumerate(((803, 768), (980, 945))): M.seg(f'wrap_{k + 1}', I(-26, a), I(26, b), .5, 2.05, gold, like=w0)
M.seg('wrap_3', I(-26, 1104), I(26, 1140), .5, 2.05, gold, like=w0); col('patina', -24, 24, 1070, 1078, 1.85, gold)
M.group = 'runes'
for k, (y, F) in enumerate(((742, (((-6, -10), (6, -10)), ((6, -10), (6, 0)), ((-6, 0), (6, 0)), ((-6, 0), (-6, 12)), ((-6, 12), (4, 12)))), (1094, (((-7, -8), (7, -8)), ((7, -8), (7, 10)), ((-7, -8), (-7, 0)))))):
    for j, (a, b) in enumerate(F): M.seg(f'rune_{k}_{j}', I(a[0], y + a[1]), I(b[0], y + b[1]), .2, 1.95, glow, ext=(.1, .1), light=15)
for k, (x, y) in enumerate(((8, 1172), (-9, 878), (9, 1012))): M.box(f'mote_{k}', (*I(x, y), 0), (.34, .34, 1.92), glow, light=15)
M.box('barnacle', (*I(-16, 1194), .75), (.85, .85, .8), shell); M.box('barnacle_b', (*I(15, 856), -.75), (.98, .98, .8), shell)
# ---- ひれ
M.group = 'fins'
for k, (a, b, w) in enumerate((((24, 716), (112, 685), .42), ((24, 733), (103, 731), .38), ((24, 746), (68, 768), .36))): M.seg(f'fin_ray_{k}', I(*a), I(*b), w, .75, ray, mirror=True)
for k, (a, b, w) in enumerate((((22, 726), (92, 706), .95), ((22, 742), (74, 746), .85), ((70, 716), (88, 726), .5), ((52, 742), (62, 756), .5))): M.seg(f'fin_web_{k}', I(*a), I(*b), w, .45 + .06 * k, web, mirror=True)
# ---- 柄と穂先に巻きつく水
M.group = 'water'
def ribbon(name, P, w=.34):                                                                       # P: (dx, y, 奥行き)
    for k, (a, b) in enumerate(zip(P, P[1:])): M.seg(f'{name}_{k}', I(*a[:2]), I(*b[:2]), w, w * 1.5, water, ext=(.1, .1), z=-(a[2] + b[2]) / 2, light=10)
ribbon('swirl_a', ((26, 786, .5), (48, 806, .5), (60, 836, .2), (58, 868, -.4), (36, 894, -1.3), (0, 908, -1.5), (-32, 926, -1.3), (-50, 952, -.3), (-52, 982, .2), (-40, 1010, .5), (-22, 1032, .6)))
ribbon('swirl_b', ((24, 1082, .4), (42, 1106, .2), (46, 1132, 0), (38, 1156, .2), (24, 1174, .4)), .3)
ribbon('swirl_c', ((28, 338, .3), (50, 350, 0), (46, 368, -.6), (18, 378, -1.25), (-18, 384, -1.25), (-42, 398, -.4), (-44, 422, 0), (-32, 440, .3)), .3)
C = [I(*p) for p in ((204, 548), (196, 572), (180, 588), (160, 594))]
for k, (a, b) in enumerate(zip(C, C[1:])): M.seg(f'spray_{k}', a, b, .5 - .1 * k, .7 - .1 * k, water, ext=(.08, .02), mirror=True, light=10)
# ---- 稲妻
M.group = 'bolts'
def bolt(name, P, w, d, **k):
    for j, (a, b) in enumerate(zip(P, P[1:])):                                                    # d: 刃の表と裏に貼る高さ (0 なら中央に1枚)
        for z in ((-d, d) if d else (0,)): M.seg(f'{name}_{j}', I(*a), I(*b), w, .16, spark, ext=(.05, .05), light=15, z=z, **k)
bolt('bolt', ((12, 184), (18, 206), (9, 224), (23, 246), (18, 272), (2, 302), (-26, 332), (-34, 350), (-20, 374), (-24, 392)), .2, 1.12); bolt('bolt_b', ((18, 272), (0, 252), (-14, 258), (-22, 268), (-36, 262), (-44, 244)), .17, 1.02); bolt('bolt_c', ((30, 390), (46, 408), (40, 426), (28, 442)), .17, 0)
bolt('spark', ((146, 512), (152, 530), (168, 536), (176, 560)), .18, 0, mirror=True)
# ---- 石突 (下向きの矢じり)
M.group = 'pommel'; T = crys(1.3, 0, 4, 1.6)
M.seg('foot_edge', I(52, 1306), I(4, 1364), .75, 1.35, T, mirror=True); col('foot_wing', 42, 58, 1290, 1316, 1.1, T, mirror=True); col('foot_tip', -8, 8, 1344, 1383, 1.45, T); col('foot_in', -34, 34, 1290, 1322, .8, deep); col('foot_in2', -20, 20, 1318, 1345, .85, deep)
M.box('foot_gem', (*I(0, 1308), 0), (1.0, 1.55, 1.9), jewel, light=15); M.box('foot_gem2', (*I(0, 1308), 0), (1.5, .85, 1.85), jewel, light=15)
M.displays(y=13.6, tp=.85, fp=.42, ground=.42, fixed=.58, shelf=.44, tprot=(0, -90, 0))            # 握りは下から2つ目と3つ目の帯の間。向きは動きのひな形の weapon ボーン (柄が前) に合わせた
G_ = list(dict.fromkeys(c['group'] for c in M.cubes)); M.cubes.sort(key=lambda c: G_.index(c['group']))           # 本体の保存順 (グループごと) にそろえる
if __name__ == '__main__': M.save(f'{HERE}/poseidon_trident')
