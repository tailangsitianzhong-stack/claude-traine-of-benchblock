"""枯王の大斧 (本体 + まわりに浮く魂の火)。使い方: python3 build_withered_king_axe.py  (あと finish_item.cjs)
座標: 柄の上 (冠) が +Y、大きい刃が -X、小さい刃が +X。渦の芯が HUB。形は元の絵からそのまま写す:
A(x, y) は絵の (150, 40) から 3 倍に拡大した画面、B(x, y) は (560, 320) から 3 倍の画面での位置。絵の柄の傾き (28.6 度) を戻してある。絵で真下に垂れる物は、モデルでは -X の少し下へ向く (構えた時に垂れて見える)"""
import math, os
from itemgen import *
HERE = os.path.dirname(os.path.abspath(__file__)); U = .0415; HUB = 33.; T = math.radians(28.61); C = (0., HUB); GRIP = 14.9; TPS, FPS = .85, .42
def I(x, y): dx, dy = x - 503.3, y - 273.3; return np.array([(dx * math.sin(T) - dy * math.cos(T)) * U, HUB - (dx * math.cos(T) + dy * math.sin(T)) * U])
A = lambda x, y: I(150 + x / 3, 40 + y / 3); B = lambda x, y: I(560 + x / 3, 320 + y / 3); PX = U / 3                # PX: 拡大画面の 1 ドット
R = lambda s: [hexc(h) for h in s.split()]
STONE = R('#2c2830 #4a464e #6a666d #8b878e #aeaab1 #d2cfd6'); BODY = R('#17131f #262130 #37303f #4a4352 #5f5866'); ROOT = R('#1f1713 #3a2c22 #594737 #78634c #978067 #b39d82'); IRON = R('#1f1a21 #3d3539 #5f555a #82787c #a69c9f #c8c1c4'); RUST = R('#241614 #46302a #67473c #87614f #a58270')
GEM = R('#090817 #14112f #221d52 #3a3480 #6c67bd #bdb9f5'); CYAN = R('#1a7d92 #35b8cf #62e4f2 #b4fbff'); PURP = R('#6f28b4 #9d48e4 #c57cff #ecc4ff'); CLOTH = R('#170f22 #2a1b3a #412a55 #5a3b70 #765189'); SOUL = R('#0f7f86 #24bdb8 #5cf0e0 #c6fff4'); WRAP = R('#321b16 #5b3427 #7b4937 #96634d'); PALE = R('#38372c #5d5b48 #7f7c64 #9c997f'); MOSS = R('#29251a #4a4229 #6b6040 #867a55')
nz = lambda q, k=0: rnd(q.i, q.j, q.n, k) - .5
wn = lambda q, s=1., k=0: rnd(math.floor(q.x * s + 50), math.floor(q.y * s + 50), k) - .5
SD = dict(up=.6, down=-.8, west=-.35, east=-.35, north=0, south=0); front = lambda q: q.face == 'north'
def mat(P, v, a=.9, streak=0, edge=0):
    def f(q):
        e = edge * ((q.i == 0 or q.j == 0) - .8 * (q.i == q.w - 1 or q.j == q.h - 1)) if front(q) and min(q.w, q.h) >= 3 else 0
        return ramp(P, v + nz(q) * a + SD[q.face] + e + streak * (rnd(q.i if q.h > q.w else q.j, 7, q.n) - .5))
    return f
def rim(out, v=3.0):                                                                                 # 縁の石: 外側は明るい面取り、ひびと欠け
    def f(q):
        o = q.lx * out; h = q.sx / 2; w = wn(q, 1.3, 3) * 1.1 + nz(q) * .6
        if not front(q): return ramp(STONE, v - .4 + w + SD[q.face])
        return ramp(STONE, v + 1.0 + w * .8 if o > h - .42 else v - 1.9 + w * .4 if o < -h + .4 else v - 1.6 + w * .4 if q.ly > q.sy / 2 - .3 else v + .7 + w * .5 if q.ly < -q.sy / 2 + .4 else v - .35 + w * 1.25)
    return f
def point(out, v): return lambda q: ramp(STONE, v + wn(q, 1.3, 3) * 1.2 + nz(q) * .5 + SD[q.face] + (.9 if q.lx * out > q.sx / 2 - .4 else -.9 if q.lx * out < -q.sx / 2 + .4 else 0 if front(q) else -.4))
def slab(q): k = wn(q, .8, 5) * 1.3 + nz(q) * .5 + (rnd(q.n, 9) - .5) * .5; return ramp(BODY, (1.9 if front(q) else 1.2) + k + (-1.1 if front(q) and abs(q.lx) > q.sx / 2 - .28 else 0))
def swirl(q):                                                                                        # 渦: 中心は真っ黒、紫、外は青緑の光
    if not front(q): return ramp(CYAN, .4 + nz(q))
    x, y = q.x, q.y - HUB; r = math.hypot(x, y); a = math.atan2(y, x); s = math.sin(2 * a + r * 2.1) * .5 + .5; t = math.sin(3 * a + r * 2.6 + 1) * .5 + .5; n = nz(q)
    if r < .75 + .3 * s: return (3, 2, 8)
    if r < 1.55 + .5 * s: return ramp(R('#120a2c #3a2272 #6a42b8 #a07be8'), (r - .75) * 1.3 + s * 1.3 + n * .4)
    if r < 2.75: return ramp(R('#1c1c56 #234f9c #2fb3c8 #86f7f4'), -.1 + 3.4 * t + n * .5)
    return ramp(R('#0c1034 #14225a #1c477a #3bc9d2'), .3 + 1.9 * t + n * .7 + (1.4 if r > 3.25 else 0))
def crystal(q):                                                                                      # 菱形の宝石: 稜線が明るい
    if not front(q): return ramp(GEM, 1.6 + nz(q))
    c = q.i == q.w // 2; return ramp(GEM, 3.9 + nz(q) if c and q.sx > .55 else (2.6 if q.lx < 0 else 1.5) + (.5 if q.ly > 0 else -.4) + nz(q) * .7)
def bark(v=2.3): return lambda q: ramp(ROOT, v + nz(q) * .7 + (rnd(q.i if q.sy > q.sx else q.j, 7, q.n) - .5) * 1.5 + (.9 if front(q) and q.lx < -q.sx / 2 + .28 else -.8 if front(q) and q.lx > q.sx / 2 - .28 else 0) + SD[q.face])
wood = mat(ROOT, 2.0, .7, 1.7); iron = mat(IRON, 2.3, 1.0, 0, 1.2); lite = mat(IRON, 3.7, .8); dark = mat(BODY, .5, .6); link = lambda q: ramp(RUST, .2 + nz(q) * .4) if front(q) and 0 < q.i < q.w - 1 and 0 < q.j < q.h - 1 else ramp(RUST, 2.4 + nz(q) * 1.3 + SD[q.face])
def rust(q): return ramp(RUST, 1.7 + nz(q)) if wn(q, 1.1, 8) > .22 else iron(q)
def cloth(v=2.2): return lambda q: ramp(CLOTH, v + nz(q) * .6 + (rnd(q.i, 3, q.n) - .5) * 1.7 + .13 * q.ly + SD[q.face] * .5)
glow = lambda P: (lambda q: ramp(P, 2.1 + nz(q) * 1.3)); flame = lambda q: ramp(SOUL, 2.6 - abs(q.lx) * 1.6 - q.ly * .5 + nz(q) * .7)
M = Item('withered_king_axe', tex=128, D=2, oy=-15.6)
BIG = [((110, 640), (58, 700)), ((165, 720), (78, 850)), ((240, 800), (125, 960)), ((370, 880), (200, 1080)), ((480, 910), (290, 1195)), ((640, 900), (420, 1310)), ((800, 900), (580, 1420)), ((920, 940), (720, 1480)), ((1000, 960), (880, 1520)), ((1080, 960), (1010, 1540)), ((1140, 1070), (1130, 1545)), ((1200, 1240), (1240, 1530)), ((1290, 1335), (1340, 1500)), ((1400, 1378), (1440, 1460))]
SML = [((900, 143), (930, 82)), ((985, 200), (1040, 66)), ((1040, 290), (1135, 75)), ((1060, 420), (1230, 105)), ((1110, 480), (1330, 140)), ((1180, 520), (1440, 205)), ((1250, 560), (1520, 275)), ((1330, 575), (1600, 360)), ((1400, 588), (1655, 455)), ((1490, 575), (1690, 550)), ((1600, 622), (1702, 640))]
def blade(n, L, t0, t1, s, inner):
    """放射状の石板 (暗い胴) + 外と内の縁石 + 両端の切っ先。s: 外側が進む向きの左なら 1"""
    N, O = [A(*a) for a, _ in L], [A(*b) for _, b in L]; M.group = n
    for k in range(len(L) - 1):
        a, b, c, d = N[k], N[k + 1], O[k], O[k + 1]; end = k in (0, len(L) - 2); w = max(np.linalg.norm(d - c), np.linalg.norm(b - a)) * (.8 if end else 1); M.seg(f'{n}_slab_{k}', (a + b) / 2, (c + d) / 2, w + (0 if end else .25), 1.5 + .06 * (k % 3), slab, ext=(-.25, -.35))
    P = [A(*t0)] + O + [A(*t1)]
    def edge(nm, p, q, w, d, v, sg, ext, **kw): u = (q - p) / np.linalg.norm(q - p); m = np.array([-u[1], u[0]]) * sg * (-w / 2); M.seg(nm, p + m, q + m, w, d, rim(-sg, v), ext=ext, **kw)
    for k, (p, q) in enumerate(zip(P[1:-1], P[2:-1])): j = rnd(k, 5, len(L)); o = (.0, .22, -.12, .12, -.05)[k % 5]; u = (q - p) / np.linalg.norm(q - p); g = np.array([-u[1], u[0]]) * s * o; edge(f'{n}_edge_{k}', p + g, q + g, 1.75 + .35 * j + o, (1.95, 2.2, 2.05)[k % 3], 2.8 + .8 * (j - .5), s, (-.16 if k % 2 else .1, -.14 if k % 3 == 0 else .12))
    for k in inner: edge(f'{n}_in_{k}', N[k], N[k + 1], 1.05 + .3 * (k % 2), (1.9, 2.1)[k % 2], 2.2, -s, (-.12, .1))
    for m, a, b, c in ((0, P[0], P[1], N[0]), (1, P[-1], P[-2], N[-1])): 
        w = np.linalg.norm(b - c); e = (b + c) / 2
        for j, (f0, f1, f) in enumerate(((-.12, .42, .96), (.3, .72, .62), (.6, 1.0, .3))): M.seg(f'{n}_tip{m}_{j}', e + (a - e) * f0 + (b - c) * (1 - f) * .22, e + (a - e) * f1 + (b - c) * (1 - f) * (.22 if j < 2 else .05), w * f, 2.24 - .22 * j, point(s if m else -s, 2.9 + .35 * j))
blade('big', BIG, (65, 505), (1535, 1400), -1, (0, 1, 2, 3, 4, 10, 11, 12)); blade('small', SML, (805, 120), (1710, 725), 1, (0, 1, 2, 7, 8, 9))
def strokes(n, P, L, F=A, d=2.5, w=.3):
    for k, (a, b) in enumerate(L): M.seg(f'{n}_{k}', F(*a), F(*b), w, d, glow(P), ext=(.1, .1), light=15, D=2.5)
M.group = 'runes'
strokes('ra', PURP, (((288, 925), (320, 965)), ((285, 950), (340, 938)))); strokes('rb', CYAN, (((350, 1025), (398, 1060)), ((398, 1060), (440, 1040)), ((440, 1040), (400, 1000)), ((400, 1000), (385, 1035)), ((370, 1060), (398, 1032))))
strokes('rc', PURP, (((445, 1130), (480, 1098)), ((500, 1100), (530, 1130)), ((530, 1135), (495, 1168)), ((478, 1165), (447, 1137)))); strokes('rd', CYAN, (((575, 1190), (598, 1235)), ((598, 1235), (632, 1210)), ((598, 1235), (578, 1262)), ((612, 1195), (598, 1215))))
strokes('re', CYAN, (((715, 1325), (778, 1345)), ((728, 1285), (738, 1325)), ((752, 1290), (765, 1335)))); strokes('rf', PURP, (((852, 1308), (845, 1360)), ((845, 1360), (868, 1368)))); strokes('rg', PURP, (((1097, 1350), (1097, 1405)), ((1097, 1405), (1125, 1405)), ((1135, 1355), (1135, 1385)), ((1155, 1385), (1172, 1385))))
strokes('rh', CYAN, (((1085, 185), (1140, 185)), ((1118, 155), (1118, 220)), ((1140, 185), (1146, 215)))); strokes('ri', PURP, (((1240, 215), (1240, 260)), ((1240, 220), (1270, 235)))); strokes('rj', PURP, (((1335, 285), (1370, 285)), ((1360, 262), (1345, 325)))); strokes('rk', PURP, (((1392, 322), (1445, 345)), ((1405, 330), (1395, 352)), ((1425, 340), (1412, 360)))); strokes('rl', CYAN, (((1485, 455), (1510, 435)), ((1510, 435), (1540, 455)), ((1520, 462), (1538, 478))))
M.box('dust', (*A(585, 1035), 0), (1.7, 1.0, 1.7), lambda q: ramp(PURP, 1.6 + nz(q)) if rnd(q.i, q.j, 77) > .72 else ramp(BODY, .2), rot=60, light=6, D=3)
# ---- 宝石 (絵の菱形。長い向きに3段)
def gem(n, c, tip, w, d=2.7, F=A, light=5):
    c, t = F(*c), F(*tip); u = t - c; h = np.linalg.norm(u); u = u / h
    for k, (a, b) in enumerate(((w * .5, h * 2), (w, h * 1.15))): M.seg(f'{n}_{k}', c - u * b / 2, c + u * b / 2, a, d + .16 * k, crystal, light=light, D=2.5)
M.group = 'gems'; gem('ga', (1182, 275), (1190, 210), 1.0); gem('gb', (1265, 330), (1295, 280), 1.0); gem('gc', (1310, 410), (1350, 368), 1.0); gem('gd', (1435, 415), (1495, 385), 1.05); gem('ge', (963, 1165), (968, 1075), 1.25)
# ---- 渦をはめた輪
M.group = 'hub'
for k, a in enumerate((0, 45, 22.5, -22.5)): M.box(f'portal_{k}', (*C, 0), (6.5, 2.75, .9 + .05 * k) if k > 1 else (6.6, 2.75, 1.0 + .05 * k), swirl, rot=a, light=15, D=3); M.box(f'portal_{k}b', (*C, 0), (2.75, 6.5, 1.1 + .05 * k), swirl, rot=a, light=15, D=3)
M.ring('hub', C, 4.45, 3.15, 12, 2.5, mat(STONE, 1.7, 1.2, 0, .7), variants=4, dz=.1);
for k, (a, b, m) in enumerate((((1005, 480), (1015, 590), (985, 530)), ((1170, 480), (1095, 605), (1110, 520)), ((1275, 535), (1155, 635), (1200, 565)), ((1320, 680), (1180, 685), (1250, 655)), ((1330, 870), (1145, 755), (1240, 800)), ((1150, 965), (1078, 825), (1105, 900)), ((975, 995), (1020, 835), (985, 910)), ((880, 925), (972, 795), (910, 860)), ((830, 820), (915, 770), (868, 780)), ((800, 690), (930, 725), (870, 722)), ((840, 575), (972, 668), (910, 610)))):
    a, m, b = A(*a), A(*m), A(*b); e = m + (b - m) * .72; M.seg(f'claw_{k}', a, m, .82, 2.9, rust, ext=(0, .15)); M.seg(f'claw_{k}t', m, e, .5, 2.75, lite)
# ---- 枯れた冠
M.group = 'crown'; V = lambda x, y: (x, HUB + y)
M.box('crown_in', (0, HUB + 5.6, 0), (5.4, 1.2, 3.4), dark); M.box('crown_a', (0, HUB + 4.9, 0), (6.9, 1.75, 2.9), rust); M.box('crown_b', (0, HUB + 4.9, 0), (5.3, 1.75, 4.3), rust)
for y in (4.05, 5.85): M.box(f'crown_rim{y}a', (0, HUB + y, 0), (7.4, .5, 3.2), lite); M.box(f'crown_rim{y}b', (0, HUB + y, 0), (5.7, .5, 4.7), lite)
M.box('gem_frame', (0, HUB + 4.95, 0), (2.3, 2.3, 5.0), lite, rot=45); M.box('gem_in', (0, HUB + 4.95, 0), (1.55, 1.55, 5.3), lambda q: ramp(GEM, 4.3 if front(q) and (q.i == q.w // 2 or q.j == q.h // 2) else (2.7 if q.lx + q.ly > 0 else 1.5) + nz(q) * .5), rot=45, light=6, D=4)
for k, x in enumerate((-2.55, 2.55)): M.box(f'crown_stud{k}', (x, HUB + 4.95, 0), (.6, .6, 4.55), lite)
def splint(n, x, y, h, w, z, d, lean=0):
    """割れた木の冠のとげ (3段に細くなる)"""
    b = np.array(V(x, y)); u = np.array([math.sin(math.radians(lean)), math.cos(math.radians(lean))])
    for k, (a, c, f, o) in enumerate(((-.3, .5, 1, 0), (.42, .8, .66, .14), (.74, 1, .36, -.1))): M.seg(f'{n}_{k}', b + u * h * a + [o * w, 0], b + u * h * c + [o * w, 0], w * f, d * (1, .85, .7)[k], bark(2.7 + .3 * k), z=z)
for k, (x, h, w, le) in enumerate(((-2.9, 3.9, 1.05, -12), (-1.5, 2.9, 1.3, -5), (.35, 5.2, 1.5, 3), (1.75, 3.1, 1.1, 5), (2.9, 4.3, 1.0, 13))):
    if k in (0, 4): splint(f'spl{k}', x, 6.0, h, w, 0, 1.9, le)
    else: splint(f'spl{k}f', x, 6.0, h, w, 1.75, .75, le); splint(f'spl{k}b', -x, 6.0, h * .93, w, -1.75, .75, -le)
for k, (x, h) in enumerate(((-1.7, 2.2), (1.5, 2.6), (0, 1.6))): M.seg(f'crown_gem{k}', V(x * .8, 5.8), V(x, 5.8 + h), .85, .85, crystal, z=.3 * (k - 1), light=4)
gem('crown_side0', (560, 728), (545, 705), .9, 1.6); gem('crown_side1', (865, 330), (850, 305), .9, 1.6)
# ---- 絡みつく根。刃と輪の上では表裏に貫き、外へ出た先は細くする
M.group = 'roots'
def root(n, L, w0, w1, d=2.75, F=A):
    P = [F(*p) for p in L]; m = len(P) - 1
    for k in range(m): f = k / max(1, m - 1); M.seg(f'{n}_{k}', P[k], P[k + 1], (w0 + (w1 - w0) * f) * .88, (d(f) if callable(d) else d) + .07 * (k % 2), bark(2.4 + .2 * (k % 2)), ext=(.16, .16))
free = lambda f: 2.7 - 1.8 * f
root('r0', ((900, 480), (965, 462), (1060, 455), (1128, 405), (1115, 345), (1130, 290)), 1.15, .42); root('r1', ((1128, 405), (1195, 432), (1240, 412)), .7, .4); root('r2', ((1180, 425), (1210, 352)), .45, .4)
root('r3', ((1350, 760), (1325, 640), (1318, 555), (1285, 490), (1252, 450)), 1.2, .45, 2.95); root('r4', ((1322, 565), (1356, 505), (1360, 440)), .6, .4); root('r5', ((1352, 508), (1400, 485), (1448, 492)), .5, .36)
root('r6', ((1318, 680), (1345, 750), (1420, 805), (1475, 880), (1560, 960)), 1.35, .9, 2.85); root('r7', ((1400, 785), (1485, 745), (1540, 765), (1562, 805)), .8, .4, free); root('r8', ((1450, 810), (1535, 850), (1600, 845), (1648, 868)), .8, .36, free)
root('r9', ((765, 640), (800, 760), (822, 890), (850, 990), (882, 1070), (880, 1165)), 1.3, .5, 2.9); root('r10', ((850, 990), (812, 1050), (785, 1112)), .7, .42); root('r11', ((790, 770), (745, 840), (712, 888)), .7, .4); root('r12', ((822, 900), (770, 935), (700, 930)), .6, .38); root('r13', ((790, 950), (765, 1010), (728, 1030)), .5, .36)
root('r14', ((1150, 915), (1250, 895), (1330, 935), (1440, 1000), (1520, 1010)), 1.15, .9, 2.95); root('r15', ((1200, 930), (1100, 1000), (1060, 1070), (1075, 1155)), .9, .45, 2.85); root('r16', ((1105, 1000), (1040, 1030), (965, 1020)), .6, .38); root('r17', ((1240, 930), (1295, 1040), (1350, 1090), (1390, 1125), (1372, 1165)), .95, .4, free)
# ---- 柄 (上から)。b(t): 絵の柄の中心線
M.group = 'shaft'; Y = lambda bx, by: B(bx, by)[1]; W = lambda q: wood(q)
yt, y0, y1, y2 = HUB - 3.2, B(290, 130)[1], B(630, 310)[1], B(905, 470)[1]; yb = B(1420, 760)[1]
M.box('haft', (0, (yt + y2) / 2, 0), (1.9, yt - y2, 1.9), wood); M.box('haft_low', (0, (y2 + yb) / 2, 0), (1.65, y2 - yb, 1.65), mat(WRAP, .8, .7))
M.box('neck_plate', (0, HUB - 5.0, 0), (2.3, 2.3, 2.5), rust, rot=45); M.box('neck_plate2', (0, HUB - 6.7, 0), (1.5, 1.5, 2.35), iron, rot=45)
for k, y in enumerate((HUB - 5.0, HUB - 6.8)): M.box(f'neck_stud{k}', (0, y, 0), (.5, .5, 2.85 - .15 * k), lite)
b0 = M.box('band_0', (0, y0, 0), (2.7, 1.45, 2.7), rust); M.box('band_1', (0, y1, 0), (2.4, 1.0, 2.4), rust); M.box('band_2', (0, y2, 0), (2.5, 1.15, 2.5), rust)
M.box('band_stud', (0, y0, 0), (.55, .55, 3.1), lite)
n = 9; first = {}
for k in range(n):
    P = (WRAP, WRAP, PALE, WRAP, WRAP, PALE, WRAP, PALE, PALE)[k]; r = (12, -9, 15, 20, -16, 8, 14, -6, 5)[k]; M.box(f'wrap_{k}', (0, y2 - .7 + (yb - y2 + .9) * (k + .5) / n, 0), (2.12 + .08 * (k % 2), .82, 2.12 + .08 * (k % 2)), mat(P, 2.0 + .3 * (k % 2), 1.1, 0, .5), rot=r)
# 石突: 鉄の箍が太くなり、割れた木と宝石で終わる
M.group = 'pommel'; yb -= .0
M.box('pom_0', (0, yb, 0), (2.6, 1.25, 2.6), rust); M.box('pom_1n', (0, yb - 1.1, 0), (2.1, 1.0, 2.1), dark); M.box('pom_1', (0, yb - 2.25, 0), (3.2, 1.6, 3.2), rust); M.box('pom_2a', (0, yb - 4.0, 0), (4.0, 1.9, 3.0), rust); M.box('pom_2b', (0, yb - 4.0, 0), (3.0, 1.9, 4.0), rust); M.box('pom_rim', (0, yb - 3.2, 0), (4.3, .45, 4.3), lite)
M.box('pom_stud0', (0, yb, 0), (.5, .5, 2.95), lite); M.box('pom_stud1', (0, yb - 2.25, 0), (.6, .6, 3.55), lite); M.box('pom_frame', (0, yb - 5.0, 0), (1.75, 1.75, 4.5), bark(3.2), rot=45); M.box('pom_gem', (0, yb - 5.0, 0), (1.05, 1.05, 4.8), crystal, rot=45, light=6, D=3)
E0 = -(794 * U) + HUB; yp = yb - 4.7
for k, (x, h, le) in enumerate(((-1.55, 3.0, 12), (1.6, 3.3, -13), (-.65, 2.1, 5), (.75, 1.9, -4))):
    a = np.array([x, yp + .4]); u = np.array([-math.sin(math.radians(le)), -math.cos(math.radians(le))]); z = (0, 0, 1.45, -1.45)[k]; M.seg(f'pom_spl{k}a', a, a + u * h * .62, .95, (2.4, 2.2, .8, .8)[k], bark(2.7), z=z); M.seg(f'pom_spl{k}b', a + u * h * .5, a + u * h, .5, (1.3, 1.2, .6, .6)[k], bark(3.0), z=z)
M.seg('end_gem_a', (0, yp + .2), (0, E0 + 2.0), 2.1, 2.1, crystal, light=5); M.seg('end_gem_b', (0, E0 + 2.4), (0, E0 + .9), 1.35, 1.35, crystal, light=6); M.seg('end_gem_c', (0, E0 + 1.2), (0, E0), .55, .55, crystal, light=7)
for k, (p, q, w) in enumerate((((1640, 740), (1660, 685), .7), ((1700, 755), (1785, 712), .95), ((1590, 1040), (1605, 1130), .95), ((1520, 1000), (1498, 1052), .7))): M.nib(f'side_gem{k}', B(*p) + (B(*p) - B(*q)) * .3, B(*q), w, w, crystal, light=5)
# ---- 錆びた鎖。輪は向きを交互に変える
M.group = 'chains'
def chain(n, L, F, pitch=1.2, d=.5, flat=None, z=0):
    P = np.array([F(*p) for p in L]); S = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; m = max(1, round(S[-1] / pitch)); at = lambda s: np.array([np.interp(s, S, P[:, c]) for c in (0, 1)])
    for k in range(m): e = k % 2; M.seg(f'{n}_{k}', at(S[-1] * k / m), at(S[-1] * (k + 1) / m), .4 if e else .98, flat[e] if flat else (.98 if e else .4), link, ext=(.14, .14), z=z, D=3)
chain('ch_big', ((655, 850), (672, 960), (710, 1060), (770, 1150), (850, 1228), (960, 1288), (1080, 1272), (1185, 1215)), A, flat=(3.0, 3.35))
chain('ch_low', ((660, 1440), (662, 1700)), A); chain('ch_lamp0', ((1230, 1030), (1230, 1290)), A); chain('ch_lamp1', ((1230, 1540), (1230, 1690)), A, 1.1)
chain('ch_haft0', ((195, 190), (232, 300), (330, 382), (440, 392), (560, 340), (645, 292)), B, flat=(.4, .98)); chain('ch_haft1', ((640, 295), (700, 270), (752, 300)), B, flat=(3.0, 3.3)); chain('ch_haft2', ((752, 300), (762, 420), (772, 520), (850, 602), (960, 602), (1055, 535)), B); chain('ch_haft3', ((1050, 538), (1150, 500), (1200, 555)), B, flat=(2.8, 3.1)); chain('ch_pom', ((1385, 850), (1385, 1155)), B)
# ---- 魂の灯籠
M.group = 'lantern'; La = lambda x0, x1, y0, y1, d, p, n, **k: M.seg(n, A((x0 + x1) / 2, y0), A((x0 + x1) / 2, y1), (x1 - x0) * PX, d, p, **k)
La(1180, 1282, 1690, 1722, 1.4, rust, 'lamp_top'); La(1150, 1305, 1715, 1745, 2.15, rust, 'lamp_cap'); La(1150, 1305, 1850, 1880, 2.15, rust, 'lamp_foot'); La(1175, 1282, 1874, 1900, 1.4, rust, 'lamp_base')
La(1172, 1284, 1735, 1860, 1.55, lambda q: ramp(SOUL, 3.0 - math.hypot(q.lx, q.ly - (-.35) * q.sy) * 1.5 + nz(q) * .6) if front(q) and abs(q.lx) < q.sx / 2 - .25 else ramp(R('#123c46 #1f6a72 #35a7a6'), 1 + nz(q)), 'lamp_glass', light=15, D=4)
for k, x in enumerate((1168, 1288)):
    for z in (-.8, .8): La(x - 9, x + 9, 1735, 1860, .28, mat(RUST, 1.8, 1), f'lamp_post{k}{z}', z=z)
# ---- ぼろ布。表と裏に下げ、縦の筋ごとに長さを変える
M.group = 'cloth'
def rag(n, x0, x1, y, ends, z, F=A, v=2.2, d=.22, P=None):
    m = len(ends); w = (x1 - x0) / m
    for k, e in enumerate(ends): x = x0 + w * (k + .5); M.seg(f'{n}_{k}', F(x, y), F(x, e), w * PX + .02, d + .03 * (k % 2), cloth(v - .25 * (k % 2)) if P is None else mat(P, v, .8, 1.2), z=z)
B1 = (1870, 1760, 1980, 1790, 1865)
for s, n in ((1, 'f'), (-1, 'b')):
    rag('flag' + n, 890, 1056, 1292, B1 if s > 0 else B1[::-1], s * 1.42)
    for k, x in enumerate((884, 1060)): M.seg(f'hem{n}{k}', A(x, 1296), A(x, 1690 - 50 * k), .2, .3, mat(R('#4a2f22 #7a5236 #a5764c'), 1.3, .9), z=s * 1.42)
rag('tail0', 792, 872, 1510, (1700, 1800), .0, v=1.2, d=.4); rag('tail1', 1072, 1116, 1535, (1770,), 0, v=1.6, d=.4)
strokes('fr', CYAN, (((945, 1390), (970, 1420)), ((970, 1420), (997, 1390)), ((972, 1448), (998, 1480)), ((998, 1480), (972, 1512)), ((972, 1512), (945, 1480)), ((945, 1480), (972, 1448)), ((985, 1520), (945, 1570)), ((945, 1570), (990, 1615)), ((990, 1615), (962, 1665)), ((966, 1680), (966, 1730))), d=3.3, w=.24)
rag('drape', 378, 545, 120, (300, 330, 345, 325, 270), 0, B, 2.7, 2.35); rag('strip', 378, 512, 300, (670, 560, 775, 600, 700), 0, B, 2.1, .5); strokes('sr', CYAN, (((420, 455), (452, 435)), ((452, 435), (475, 485)), ((475, 485), (425, 525)), ((425, 545), (465, 555)), ((448, 570), (448, 620))), B, .9, .24)
rag('patch', 1115, 1190, 700, (960, 880, 925), 0, B, 1.8, .35, MOSS)
def aura():
    """持ち物欄・額縁で重ねる、浮いている魂の火と深淵のかけら"""
    G = Item('withered_king_axe_aura', tex=32, D=2, oy=-15.6)
    def fire(n, x, y, s):
        for k, (dy, w, h) in enumerate(((0, 1.1, .8), (.55, .8, .7), (1.1, .42, .7))): p, q = B(x, y - 25 * dy * s), B(x, y - (25 * dy + 40 * h) * s); G.seg(f'{n}_{k}', p, q, w * s, w * s, flame, light=15)
    fire('fire0', 598, 130, 1.1); fire('fire1', 595, 610, .9)
    for k, (x, y, s, P) in enumerate(((325, 1415, .5, SOUL), (458, 1435, .55, SOUL), (433, 812, .45, SOUL), (412, 762, .3, SOUL), (438, 1560, .8, PURP), (300, 640, .5, PURP), (277, 618, .3, PURP), (255, 1303, .35, PURP), (1560, 135, .8, PURP), (1385, 62, .35, PURP), (1537, 645, .35, PURP), (1302, 1185, .3, PURP))): G.box(f'bit_{k}', (*A(x, y), (k % 3 - 1) * 1.5), (s, s, s), glow(P), rot=-61, light=13)
    p = B(1545, 600); G.box('bit_e', (*p, .5), (.9, .9, .9), glow(PURP), rot=-61, light=13); return G
def holds():
    M.displays(GRIP, tp=TPS, fp=FPS, ground=.4, tprot=(0, -90, 0), fprot=(0, -62, 18), fphand=(.6, -.6, -.35), gui=(12, 202, 50))
    for s in ('thirdperson', 'firstperson'): d = M.display[s + '_righthand']; x, y, z = d['rotation']; M.display[s + '_lefthand'] = dict(d, rotation=[x, y + 180, -z])      # ゲームが左手で左右を反転しても、大きい刃が下を向くように
    for s, v in (('fixed', .5), ('on_shelf', .4), ('ground', .4)): M.display[s] = dict(M.fit((0, 0, 50)), scale=[v] * 3); f = M.fit((0, 0, 50)); M.display[s]['translation'] = [round(t * v / f['scale'][0], 2) for t in f['translation']] if s != 'ground' else [round(f['translation'][0] * v / f['scale'][0], 2), 3 + round(f['translation'][1] * v / f['scale'][0], 2), 0]
if __name__ == '__main__':
    F = HERE + '/withered_king_axe'; os.makedirs(F, exist_ok=True); holds(); M.save(F); G = aura(); G.display = M.display; G.save(F); print('握りから 渦の芯', round((HUB - GRIP) * TPS, 1), '冠の先', round((M.corners()[..., 1].max() - 8 - (GRIP - 15.6 - 8)) * TPS, 1), '石突', round((GRIP - E0) * TPS, 1), '刃', M.corners()[..., 0].min().round(1) - 8, M.corners()[..., 0].max().round(1) - 8)
