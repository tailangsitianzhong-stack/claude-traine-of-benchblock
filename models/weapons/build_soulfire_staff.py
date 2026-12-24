"""魂火の杖 (本体 + 重ねる炎)。使い方: python3 build_soulfire_staff.py  (あと finish_item.cjs)
座標: 杖の頭が +Y、輪の口が開く側が +X、灯籠の下がる側が -X。火の玉のまんなかが ORB。形は元の絵からそのまま写す:
A(x, y) は絵の (220, 60) から 3 倍に拡大した画面、B(x, y) は (540, 250) から 3 倍の画面での位置。絵の杖の傾き (30.9 度) を戻してある。頭を 31 度上へ向けて構えると、絵と同じように炎が真上へ昇り、灯籠が真下へ下がる"""
import math, os
from itemgen import *
HERE = os.path.dirname(os.path.abspath(__file__)); U = .048; ORB = 38.; T = math.radians(30.9); OY = -15.2; TPS, FPS = .80, .42
def I(x, y): dx, dy = x - 415., y - 235.; return np.array([(dx * math.sin(T) - dy * math.cos(T)) * U, ORB - (dx * math.cos(T) + dy * math.sin(T)) * U])
A = lambda x, y: I(220 + x / 3, 60 + y / 3); B = lambda x, y: I(540 + x / 3, 250 + y / 3); PX = U / 3; UPR = -59.1                # UPR: 絵の真上を向く部品の回転
GRIP = B(925, 721)[1]                                                                                # 革巻きのまんなか
R = lambda s: [hexc(h) for h in s.split()]
BONE = R('#221f29 #38333f #524c59 #706976 #918a95 #b6b0ba'); PURB = R('#181122 #291d36 #3d2a4b #553e63 #6f587b'); SCULK = R('#040c12 #08171f #0c2530 #123742 #1c5260'); CY = R('#1b8796 #36c3cd #7df3f0 #d6fffb'); SOUL = R('#085a70 #0c90a4 #14c0d0 #3cecee #a0fffa #f4ffff')
TEAL = R('#06222b #0b3a45 #125a66 #1d8591 #3fc4ca'); VINE = R('#110a1a #20122c #321d43 #48295c #653f7c'); WRAP = R('#2e1b13 #472b1f #633e29 #805537 #9f7148'); CRYS = R('#14507c #1f86ba #43c2ea #8deafb #e0feff'); IRON = R('#1d2028 #343842 #535863 #787d88 #a0a5ae'); SHAFT = R('#0b0c18 #161628 #25213b #393150 #4e4468')
nz = lambda q, k=0: rnd(q.i, q.j, q.n, k) - .5
wn = lambda q, s=1., k=0: rnd(math.floor(q.x * s + 50), math.floor(q.y * s + 50), k) - .5
SD = dict(up=.5, down=-.7, west=-.35, east=-.35, north=0, south=0); front = lambda q: q.face == 'north'
def mat(P, v, a=.9, streak=0, edge=0):
    def f(q):
        e = edge * ((q.i == 0 or q.j == 0) - .8 * (q.i == q.w - 1 or q.j == q.h - 1)) if front(q) and min(q.w, q.h) >= 3 else 0
        return ramp(P, v + nz(q) * a + SD[q.face] + e + streak * (rnd(q.i if q.h > q.w else q.j, 7, q.n) - .5))
    return f
def sculk(q):                                                                                        # 濃い青緑に、光る粒が散る
    r = rnd(q.i, q.j, q.n, 5); return ramp(CY, 1.2 + r * 9 % 1.5) if r > .95 else ramp(TEAL, 1.2 + nz(q)) if r > .74 else ramp(SCULK, 1.9 + nz(q) * 2.0 + SD[q.face])
def ribp(q):                                                                                         # 骨の板: 内側 (炎の側) は照らされて明るく、外側は紫へ沈む
    t = q.ly / q.sy + .5; n = nz(q) * 1.0 + wn(q, 1.6, 3) * .9
    if q.face == 'down' or t < .1: return ramp(R('#4f7f88 #79aeb2 #a9d9d8 #d3f3ef'), 1.6 + n)
    c = np.array(ramp(BONE, 3.7 - 1.5 * t + n + SD[q.face])); return tuple(c * (1 - f) + np.array(ramp(PURB, 1.9 + n)) * f) if (f := min(1, max(0, (t - .5) * 1.9))) > 0 else tuple(c)
bone = lambda v=3.0: (lambda q: ramp(BONE, v + nz(q) * 1.0 + wn(q, 1.6, 3) * .8 + SD[q.face])); pbone = lambda q: ramp(PURB, 2.6 + nz(q) * 1.1 + SD[q.face])
glow = lambda P, v=1.9: (lambda q: ramp(P, v + nz(q) * 1.2)); vine = mat(VINE, 2.0, 1.6); teal = lambda q: ramp(CY, 1.7 + nz(q)) if rnd(q.i, q.j, q.n, 9) > .9 else ramp(TEAL, 1.7 + nz(q) * 1.9 + SD[q.face]); shaft = mat(SHAFT, 1.6, .8, 1.0, .5); tealshaft = mat(SCULK, 1.9, .9, .9, .5)
O = np.array([0, ORB]); up_ = lambda q: ((q.x) * math.cos(T) + (q.y - ORB) * math.sin(T), (q.x) * math.sin(T) - (q.y - ORB) * math.cos(T))   # 絵の上・右への距離
def orb(q):                                                                                          # 真っ黒な芯、藍の縁、白く光る輪、外は青緑の炎
    if not front(q): return ramp(SOUL, 2.6 + nz(q) * 1.4)
    h, s = up_(q); r = math.hypot(s, h * (.92 if h > 0 else 1.03)); n = nz(q)
    if r < .78 + .3 * n: return (2, 5, 10)
    if r < 1.24 + .3 * n: return ramp(R('#04101a #0a2438 #17466a'), 1 + 2 * n)
    if r < 2.15: return ramp(SOUL, 4.4 + n * 1.5)
    return ramp(SOUL, 3.5 - (r - 2.1) * 1.3 + n * 1.5)
M = Item('soulfire_staff', tex=128, D=3, oy=OY)
def poly(n, L, w0, w1, d, paint, F=A, ext=(.18, .18), **kw):
    """折れ線の角材。幅を w0 から w1 へ細くする"""
    P = [F(*p) for p in L]; m = len(P) - 1
    for k in range(m): f = k / max(1, m - 1); M.seg(f'{n}_{k}', P[k], P[k + 1], w0 + (w1 - w0) * f, (d(f) if callable(d) else d) + .07 * (k % 2), paint, ext=ext, **kw)
# ---- 三日月の輪: スカルクの管に骨の板が巻く
M.group = 'crescent'
poly('tube_l', ((252, 505), (232, 600), (290, 745), (390, 850), (495, 893), (600, 905), (720, 895), (825, 850), (900, 770)), 2.0, 2.2, 2.3, sculk, ext=(.35, .35), light=3); poly('tube_r', ((985, 640), (985, 555), (978, 465), (955, 385), (925, 325)), 2.3, 1.7, 2.2, sculk, ext=(.3, .3), light=3)
for k, (a, b, w) in enumerate((((312, 508), (198, 516), 142), ((338, 612), (212, 668), 128), ((385, 700), (272, 805), 112), ((490, 725), (390, 892), 140), ((600, 752), (588, 946), 112), ((716, 742), (782, 908), 112), ((864, 510), (1042, 510), 104), ((872, 420), (1008, 382), 112))): M.seg(f'rib_{k}', A(*a), A(*b), w * PX, 3.3 + .12 * (k % 3), ribp)
for n, L in (('hl', (((288, 455), (185, 388), 88, 2.7), ((205, 400), (105, 372), 58, 2.1), ((125, 368), (42, 398), 34, 1.4))), ('hr', (((965, 355), (880, 262), 98, 2.7), ((905, 280), (815, 243), 68, 2.1), ((835, 262), (738, 226), 40, 1.4)))):
    for k, (a, b, w, d) in enumerate(L): M.seg(f'{n}_{k}', A(*a), A(*b), w * PX, d, bone(2.9 + .4 * k)); 
    for k, (a, b, w, d) in enumerate(L[:2]): p, q = A(*a), A(*b); u = (q - p) / np.linalg.norm(q - p); v = np.array([-u[1], u[0]]) * (1 if n == 'hl' else -1); v = v * (1 if v @ (O - (p + q) / 2) > 0 else -1); M.seg(f'{n}_lit{k}', p + v * w * PX * .46, q + v * w * PX * .46, .34, d - .3, glow(R('#3f8d98 #6cc0c6 #a6ece9'), 1.0), ext=(-.15, -.3), light=6)
# 触手: 根元はスカルク、先は骨の鉤
def tent(n, L, H, w, d=1.7): poly(n, L, w, w * .72, lambda f: d - .3 * f, sculk, light=3); poly(n + 'h', H, w * .55, w * .34, .8, bone(2.6), ext=(.1, .1))
M.group = 'tentacles'
tent('t0', ((225, 720), (165, 712), (118, 728)), ((122, 735), (98, 778), (112, 822)), 1.15); tent('t1', ((385, 905), (310, 925), (278, 990)), ((272, 1000), (300, 1058), (342, 1092), (356, 1068)), 1.5); tent('t2', ((602, 960), (562, 1040), (580, 1130)), ((590, 1148), (655, 1162), (690, 1118)), 1.5); tent('t3', ((980, 360), (1030, 308)), ((1040, 300), (1085, 305), (1112, 350)), 1.2)
poly('hook', ((795, 905), (800, 985), (850, 1045), (935, 1048), (948, 990), (915, 985)), 1.15, .5, 1.2, pbone); poly('claw_a', ((1040, 700), (1085, 680), (1112, 645), (1082, 624)), .75, .5, .9, bone(2.4)); poly('claw_b', ((905, 850), (928, 895), (895, 912)), .8, .5, .9, bone(2.3)); poly('claw_c', ((915, 900), (945, 942)), .55, .5, .8, bone(2.7))
# ---- 灯籠 (絵で真下へ)
M.group = 'lantern'; La = lambda x0, x1, y0, y1, d, p, n, **k: M.seg(n, A((x0 + x1) / 2, y0), A((x0 + x1) / 2, y1), (x1 - x0) * PX, d, p, **k); iron = mat(IRON, 2.3, 1.1, 0, .8)
for k in range(3): La(885 - (24 if k % 2 else 9), 885 + (24 if k % 2 else 9), 1030 + 38 * k, 1072 + 38 * k, .3 if k % 2 else .78, iron, f'chain_{k}')
La(840, 930, 1140, 1172, 1.4, iron, 'lamp_top'); La(812, 958, 1168, 1200, 2.4, iron, 'lamp_cap'); La(812, 958, 1295, 1320, 2.4, iron, 'lamp_foot')
La(830, 940, 1190, 1300, 1.75, lambda q: ramp(SOUL, 5.6 - math.hypot(q.lx * .9, q.ly - .1 * q.sy) * 1.6 + nz(q) * .8), 'lamp_glass', light=15, D=4)
for k, x in enumerate((822, 885, 948)):
    for z in ((-.98, .98) if k != 1 else (-.915, .915)): La(x - (9.5 if k == 1 else 9), x + (9.5 if k == 1 else 9), 1195 if k == 1 else 1196, 1301 if k == 1 else 1300, .36, iron, f'lamp_post{k}{z}', z=z)
# ---- 火の玉。絵の向きに横の段を重ねる (上の長い炎は重ねる方のモデル)
M.group = 'orb'
def rows(G, n, L, paint, **kw):
    for k, (y0, y1, x0, x1, d) in enumerate(L): G.seg(f'{n}_{k}', A((x0 + x1) / 2, y1), A((x0 + x1) / 2, y0), (x1 - x0) * PX, d, paint, **kw)
rows(M, 'orb', ((330, 372, 545, 640, 1.0), (366, 420, 480, 690, 1.5), (414, 470, 450, 722, 2.1), (464, 580, 428, 762, 2.6), (574, 630, 448, 742, 2.1), (624, 662, 490, 702, 1.5), (656, 684, 540, 646, .9)), orb, light=15, D=3)
rows(M, 'orbx', ((436, 612, 500, 676, 3.0),), orb, light=15, D=3)                                    # 芯の黒が厚みのまんなかで一番出る
rows(M, 'lick', ((320, 380, 455, 482, .7), (333, 373, 666, 693, .76), (434, 505, 398, 420, .6), (556, 588, 384, 402, .5)), glow(SOUL, 2.6), light=15)
# ---- 杖の首 (目の印の石)
M.group = 'neck'; Y = lambda x, y: B(x, y)[1]; ye = A(893, 697)[1]
def eye(q):
    if not front(q): return bone(2.7)(q)
    return ramp(BONE, 3.2 + wn(q, 1.6, 3) * 1.8 + nz(q) * .7 + (-1 if q.i in (0, q.w - 1) or q.j == q.h - 1 else .4 if q.j == 0 else 0))
M.box('eye_block', (0, ye, 0), (2.75, 3.15, 3.3), eye); M.box('eye_top', (0, ye + 1.78, 0), (2.1, .6, 2.7), glow(R('#4f7f88 #79aeb2 #a9d9d8 #d3f3ef'), 1.6), light=5)
for k, (x, y, w, h) in enumerate(((0, .62, .95, .42), (0, -.62, .95, .42), (.66, 0, .42, .95), (-.66, 0, .42, .95), (.42, .42, .4, .4), (-.42, -.42, .4, .4))): M.box(f'eye_{k}', (x, ye + y, 0), (w, h, 3.55 + .03 * (k > 3)), glow(CY, 2.0), light=15)
M.box('eye_pit', (0, ye, 0), (.9, .85, 3.42), lambda q: (8, 14, 24))
y1, y2, y3 = Y(70, 212), Y(190, 285), Y(255, 330)
M.box('neck_1', (0, y1, 0), (2.25, 2.0, 2.5), mat(BONE, 2.2, 1.5, 0, .6)); M.box('neck_2', (0, y2 + .1, 0), (2.0, 2.7, 2.0), mat(BONE, 2.5, 1.0, 0, .5)); M.box('neck_col', (0, y3 + .1, 0), (2.6, .75, 2.6), mat(BONE, 3.0, 1.0, 0, .6)); M.box('neck_rim', (0, y1 + 1.0, 0), (2.5, .5, 2.8), mat(BONE, 1.5, .9))
# ---- 柄
M.group = 'shaft'; w0, w1 = Y(752, 605), Y(1092, 818); yb = Y(1222, 890)
M.box('core', (0, (y3 + w0) / 2, 0), (1.35, y3 - w0 + .4, 1.35), vine); M.box('dark', (0, (Y(545, 480) + w0) / 2, 0), (1.75, Y(545, 480) - w0 + .3, 1.75), shaft); M.box('low', (0, (w1 + yb) / 2, 0), (1.65, w1 - yb + .5, 1.65), tealshaft)
m = 6
for k in range(m): h = (w0 - w1) / m; M.box(f'wrap_{k}', (0, w0 - h * (k + .5), 0), ((2.3, 1.95, 2.05, 1.98, 2.08, 2.2)[k],) * 1 + (h + .06, (2.3, 1.95, 2.05, 1.98, 2.08, 2.2)[k]), mat(WRAP, 2.2 + .4 * (k % 2), 1.3, .8, .4))
def strokes(n, L, F=B, d=2.2, w=.3, P=CY):
    for k, (a, b) in enumerate(L): M.seg(f'{n}_{k}', F(*a), F(*b), w, d, glow(P, 1.8), ext=(.08, .08), light=14, D=2.5)
M.group = 'runes'
strokes('ra', (((168, 240), (140, 246)), ((140, 246), (128, 262)), ((140, 262), (158, 282))), d=2.12); strokes('rb', (((190, 290), (212, 268)), ((205, 268), (228, 278)), ((200, 300), (222, 318)), ((222, 318), (240, 298))), d=2.12)
strokes('rc', (((586, 520), (606, 506)), ((606, 506), (622, 520)), ((620, 522), (606, 552)), ((606, 552), (622, 562))), d=1.9); strokes('rd', (((645, 556), (668, 566)), ((688, 554), (676, 582)), ((652, 584), (676, 594))), d=1.9); strokes('re', (((722, 572), (738, 580)), ((706, 592), (736, 606)), ((706, 594), (704, 614))), d=1.9)
strokes('rf', (((1130, 816), (1116, 832)), ((1116, 832), (1146, 846)), ((1146, 846), (1132, 864)), ((1132, 864), (1100, 848))), d=1.8); strokes('rg', (((1156, 860), (1176, 864)), ((1176, 864), (1164, 886)), ((1186, 890), (1202, 856)), ((1200, 870), (1216, 876))), d=1.8)
strokes('wa', (((832, 610), (822, 640)), ((834, 652), (822, 684)), ((828, 700), (848, 700)), ((858, 696), (876, 672)), ((880, 668), (898, 646))), d=2.24, w=.34); strokes('wb', (((946, 678), (936, 706)), ((990, 700), (974, 724)), ((966, 726), (946, 744)), ((936, 744), (922, 768))), d=2.24, w=.34); strokes('wc', (((1040, 728), (1024, 754)), ((1002, 762), (990, 786)), ((990, 786), (976, 806))), d=2.3, w=.34)
# ---- 絡みつく触手 (青緑) と蔓 (紫)。柄の表と裏を交互に通る
M.group = 'vines'
poly('va', ((95, 170), (165, 172), (232, 158), (300, 162), (350, 208), (382, 272), (400, 335)), 1.2, .8, 1.5, teal, B, light=2); poly('vb', ((400, 335), (398, 400), (392, 470), (420, 545), (485, 562)), .95, .75, 2.5, teal, B, light=2); poly('vc', ((560, 470), (585, 430), (640, 425), (678, 462), (694, 505)), .7, .55, 2.2, teal, B)
for k, (p, q) in enumerate((((300, 160), (350, 192)), ((368, 248), (392, 292)), ((398, 318), (404, 334)), ((392, 540), (445, 575)))): M.seg(f'vlit_{k}', B(*p), B(*q), .42, 1.75 if k < 3 else 2.7, glow(CY, 1.2), light=10)
poly('pa', ((285, 320), (330, 360), (395, 425), (470, 470)), .85, .8, 1.9, vine, B); poly('pb', ((310, 420), (380, 400), (440, 395), (500, 425), (565, 420)), .7, .75, 2.05, vine, B); poly('pc', ((440, 500), (500, 520), (560, 555), (640, 610)), .75, .6, 1.95, vine, B)
poly('lit', ((335, 370), (352, 392), (362, 410)), .55, .5, 2.25, glow(CY, 2.2), B, light=13); M.box('drop', (*B(306, 448), 0), (.75, .75, 1.6), glow(CY, 2.2), rot=20, light=13); M.box('drop2', (*B(346, 446), 0), (.5, .5, 1.9), glow(CY, 1.4), rot=20, light=11)
poly('pd', ((80, 330), (102, 395), (150, 432), (188, 470), (152, 522)), .75, .42, lambda f: 1.0 - .4 * f, vine, B); poly('pe', ((690, 668), (640, 672), (585, 640), (545, 668), (572, 722)), .7, .4, lambda f: 1.1 - .5 * f, vine, B)
# 革ひもの房 (絵で真下へ)
M.group = 'tassel'
for k, (x, a, b, z) in enumerate(((938, 812, 935, .25), (956, 818, 958, -.2), (992, 850, 995, .3), (1008, 846, 1055, -.05), (1024, 855, 1028, -.3))): M.seg(f'tassel_{k}', B(x, a), B(x, b), .32, .34, mat(WRAP, 1.9 + .4 * (k % 2), 1.4), z=z)
# ---- 石突: 骨の座、鉤爪、光る結晶
M.group = 'butt'
M.box('base_0', (0, Y(1272, 915), 0), (2.55, 1.55, 2.55), mat(BONE, 2.5, 1.3, 0, .6)); M.box('base_1', (0, Y(1225, 890), 0), (2.8, .5, 2.8), mat(BONE, 3.2, .9)); M.box('base_2', (0, Y(1350, 965), 0), (2.0, 2.0, 2.0), pbone)
poly('ba', ((1330, 880), (1400, 862), (1455, 838), (1520, 880), (1540, 950)), 1.6, .6, lambda f: 1.9 - 1.1 * f, bone(2.5), B); poly('bb', ((1265, 1010), (1300, 1080), (1355, 1125), (1430, 1172)), 1.6, .6, lambda f: 1.9 - 1.1 * f, bone(2.2), B); poly('bc', ((1275, 1100), (1265, 1140), (1300, 1165)), .5, .4, .7, bone(2.6), B, ext=(.1, .1))
for s in (1, -1): M.seg(f'bz{s}_0', (0, Y(1310, 940)), (0, Y(1440, 1015)), .8, .75, bone(2.3), z=s * 1.35); M.seg(f'bz{s}_1', (0, Y(1430, 1010)), (0, Y(1520, 1065)), .5, .5, bone(2.9), z=s * 1.3)
crys = lambda q: ramp(CRYS, (3.4 if q.lx > 0 else 2.2) + nz(q) * 1.2 + (.8 if front(q) and q.i == q.w // 2 else 0) - .8 * q.ly / q.sy + SD[q.face] * .5)
yt = Y(1632, 1150)
for k, (a, b, w) in enumerate(((Y(1395, 990), Y(1500, 1052), 2.1), (Y(1480, 1040), Y(1562, 1090), 1.5), (Y(1545, 1080), yt, .8))): M.seg(f'crystal_{k}', (0, a), (0, b), w, w, crys, light=13, D=2.5)
for k, (p, q, w) in enumerate((((1420, 950), (1560, 1040), .75), ((1370, 1060), (1500, 1135), .75))): M.seg(f'shard_{k}', B(*p), B(*q), w, 1.0, crys, light=12, D=2.5)
M.seg('gem', B(1330, 945), B(1420, 1005), .85, 2.45, glow(CRYS, 2.6), light=14, D=2.5)
def flame():
    """火の玉から昇る長い炎と、まわりに浮く粒・泡・渦。8 コマの動くテクスチャで揺れる (持ち物欄・額縁などで重ねる)"""
    G = Item('soulfire_staff_flame', tex=64, D=2, oy=OY, frames=8, frametime=3)
    def fp(q): h, s = up_(q); w = math.sin(2 * math.pi * (q.f / 8 - h * .22) + s * 1.3); return ramp(SOUL, 3.7 - (h - 2) * .32 + w * .75 + (rnd(q.i, q.j + q.f * 3 % 7, q.n) - .5) * .9 - abs(s) * .25)
    rows(G, 'tongue', ((78, 98, 562, 604, .5), (94, 126, 535, 588, .6), (120, 168, 520, 566, .7), (162, 212, 542, 610, .8), (206, 262, 562, 640, 1.0), (256, 318, 556, 662, 1.2), (312, 376, 520, 668, 1.35)), fp, light=15); rows(G, 'side', ((248, 292, 470, 496, .5), (286, 350, 440, 484, .7), (142, 180, 664, 682, .4), (172, 218, 682, 704, .4), (330, 362, 728, 750, .4), (358, 402, 746, 766, .4)), fp, light=15)
    def bit(n, p, s, P=SOUL, z=0, v=3.2): G.box(n, (*p, z), (s, s, s), lambda q: ramp(P, v + math.sin(2 * math.pi * (q.f / 8 + rnd(q.n, 3)))), rot=UPR, light=14)
    for k, (x, y, s) in enumerate(((455, 36, .62), (628, 32, .42), (215, 118, .42), (150, 240, .28), (372, 386, .42), (796, 447, .38), (466, 194, .26), (456, 143, .22), (716, 303, .32))): bit(f'bit_{k}', A(x, y), s, z=(k % 3 - 1) * 1.2)
    for k, (x, y, s) in enumerate(((1500, 732, .42), (1620, 976, .6), (1340, 1224, .4), (1472, 1224, .4), (1392, 766, .24), (1610, 820, .26))):
        bit(f'ember_{k}', B(x, y), s, z=(k % 3 - 1) * .9)
        if k < 4: G.seg(f'ember_{k}t', B(x, y - 14), B(x, y - 14 - 60 * s), s * .5, s * .5, glow(SOUL, 2.4), light=14)
    for j, (x, y) in enumerate(((1015, 150), (1257, 373))):                                          # 泡の輪
        for k, (dx, dy, w, h) in enumerate(((0, -24, 34, 12), (0, 24, 34, 12), (-24, 0, 12, 38), (24, 0, 12, 38))): G.seg(f'bubble{j}_{k}', A(x + dx, y + dy + h / 2), A(x + dx, y + dy - h / 2), w * PX, .3, glow(R('#3d7f8a #62a9b1 #93d3d6'), 1.0), light=8)
    PV = R('#2a2146 #453670 #66539c')
    for j, (x, y, L) in enumerate(((775, 60, ((0, -14, 24, 12), (18, 2, 12, 28), (-6, 16, 40, 12), (-34, -6, 12, 44), (-8, -42, 48, 12), (40, -18, 12, 42), (22, 46, 40, 12))), (345, 240, ((0, 10, 26, 12), (20, -8, 12, 26), (-40, 18, 12, 46), (-6, 56, 50, 12), (48, 22, 12, 46), (28, -58, 34, 12))))):    # 紫の渦
        for k, (dx, dy, w, h) in enumerate(L): G.seg(f'curl{j}_{k}', A(x + dx, y + dy + h / 2), A(x + dx, y + dy - h / 2), w * PX, .32, glow(PV, .9), light=4)
    return G
def holds():
    M.displays(GRIP, tp=TPS, fp=FPS, tprot=(28, -90, 0), fprot=(0, -62, 18), fphand=(.6, -.6, -.35), gui=(0, 180, 59.1))
    for s in ('thirdperson', 'firstperson'): d = M.display[s + '_righthand']; x, y, z = d['rotation']; M.display[s + '_lefthand'] = dict(M.hold((x, y + 180, -z), TPS if s[0] == 't' else FPS, (0, -1.3, 1.4) if s[0] == 't' else (.6, -.6, -.35), GRIP))      # 左手でも、輪の口が上・灯籠が下
    for s, v in (('fixed', .5), ('on_shelf', .4), ('ground', .45)): f = M.fit((0, 0, 59.1)); k = v / f['scale'][0]; M.display[s] = dict(rotation=[0, 0, 59.1], translation=[round(f['translation'][0] * k, 2), round(f['translation'][1] * k, 2) + (3 if s == 'ground' else 0), 0], scale=[v] * 3)
if __name__ == '__main__':
    F = HERE + '/soulfire_staff'; os.makedirs(F, exist_ok=True); holds(); M.save(F); G = flame(); G.display = M.display; G.save(F); C = M.corners(); print('握り', round(GRIP, 2), 'BB', round(GRIP + OY, 2), '握りから 火の玉', round((ORB - GRIP) * TPS, 1), '頭の先', round((C[..., 1].max() - (GRIP + OY)) * TPS, 1), '石突', round((GRIP + OY - C[..., 1].min()) * TPS, 1), '左右', ((C[..., 0].min() - 8) * TPS).round(1), ((C[..., 0].max() - 8) * TPS).round(1))
