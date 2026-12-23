"""冥晶の大鎌。高さ 47 (頭の結晶の先 47、石突の先 0)。刃は -X 側へ 20、うしろの小さな刃は +X 側へ 10。
形は元の絵の座標からそのまま写す: I(x, y) は絵の左上 (80, 60) から 1600/740 倍に拡大した画面での位置。"""
import math, os
from itemgen import Item, hexc, ramp, rnd
HERE = os.path.dirname(os.path.abspath(__file__))
CR = [hexc(h) for h in ('#2a040e', '#66091f', '#a01433', '#d81f45', '#f35f78', '#ff9cac')]        # 冥晶 (暗い色・主な色・明るい色は指定どおり)
GL = [hexc(h) for h in ('#d81f45', '#ff4660', '#ff7f90', '#ffb9c3')]                              # 光る紋様と宝石
ME = [hexc(h) for h in ('#0d0b10', '#1c1a21', '#2f2c36', '#4a4653', '#6d6877', '#8d8896')]        # 黒い金属
GO = [hexc(h) for h in ('#33260f', '#665026', '#94783d', '#bfa261', '#e0ca8c')]; CL = [hexc(h) for h in ('#2b0810', '#561220', '#822130', '#a63a47')]
M = Item('umbral_scythe', tex=64, oy=-15.5); HUB = 39.6; U = .0443
def I(cx, cy): dx, dy = 80 + cx * .4625 - 645, 60 + cy * .4625 - 322; return ((dx * .773 + dy * .635) * U, HUB + (dx * .635 - dy * .773) * U)
n_ = lambda q, k=0: rnd(q.i, q.j, q.n, k) - .5
patch = lambda q, k=0: rnd(math.floor(q.x * .9 + 40), math.floor(q.y * .9 + 40), k) - .5
side = lambda q: dict(up=.7, down=-.9, west=-.35).get(q.face, 0)
front = lambda q: q.face == 'north'
def dist(p, L):
    b = 99
    for (ax, ay), (bx, by) in zip(L, L[1:]): dx, dy = bx - ax, by - ay; t = max(0, min(1, ((p[0] - ax) * dx + (p[1] - ay) * dy) / (dx * dx + dy * dy))); b = min(b, math.hypot(p[0] - ax - dx * t, p[1] - ay - dy * t))
    return b
# ---- 刃の輪郭 (付け根 → 切っ先)
SP = [I(*p) for p in ((1100, 400), (1050, 315), (930, 250), (850, 210), (720, 150), (600, 138), (505, 140), (400, 165), (315, 190), (220, 255), (130, 315))]; TIP = I(22, 446)
ED = [I(*p) for p in ((960, 500), (893, 480), (800, 405), (700, 355), (600, 330), (500, 315), (420, 318), (340, 325), (250, 350), (180, 380), (130, 400))]
SL, EL = SP + [TIP], ED + [TIP]
def blade(q):                                                                                    # 絵と同じ帯: 刃先は明るく、その内側に暗い帯、背は面取り
    p = (q.x, q.y); e, s = dist(p, EL), dist(p, SL); far = min(1, max(0, -q.x / 18)); f = rnd(math.floor((q.x * .8 + q.y * .5) * .7 + 60), math.floor((q.y - q.x * .3) * .35 + 60), 3) - .5
    v = 1.6 + 1.0 * far + f * .7 + patch(q) * .35 + n_(q) * .3
    if e < 1.15: v = 3.35 + f * .8 + n_(q) * .4 + (1.2 if e < .3 else 0)
    elif e < 1.75: v = 1.05 + .5 * far + n_(q) * .4
    elif s < 1.0: v = 2.75 + .7 * far + f * .9 + n_(q) * .3 + (1.1 if s < .3 else 0)
    return ramp(CR, v + side(q) * .5)
def cryst(c, r0=0, r1=8, k=0):                                                                    # 結晶のとげ: c に近い根元は暗く、先は明るい
    def f(q): d = math.hypot(q.x - c[0], q.y - c[1]); h = min(1, max(0, (d - r0) / (r1 - r0))); return ramp(CR, 1.7 + 1.9 * h + (1.0 if front(q) and abs(q.lx) > q.sx / 2 - .42 and q.sx > 1 else 0) + patch(q, 5) * .7 + n_(q) * .5 + side(q) * .5)
    return f
def bone(q):                                                                                     # 背骨: 上の縁が明るい暗い結晶
    v = 1.9 + n_(q) * .5 + side(q)
    if front(q): v += 1.5 if q.lx > q.sx / 2 - .4 else .8 if abs(q.ly) > q.sy / 2 - .3 else -.7 if q.lx < -q.sx / 2 + .4 else 0
    return ramp(CR, v)
def glow(q): return ramp(GL, 2.3 + n_(q) * .9 + side(q) * .5)
def gem(q): d = math.hypot(q.x, q.y - HUB); return ramp(GL, 3.0 - 1.35 * d + n_(q) * .7 + (.4 if q.x + q.y - HUB > 0 else -.3)) if front(q) else ramp(GL, .5)
def metal(q):
    v = 2.35 + n_(q) * .55 + patch(q, 7) * .5 + side(q)
    if front(q) and min(q.w, q.h) >= 3: v += 1.3 if q.i in (0, q.w - 1) or q.j == 0 else -.8 if q.j == q.h - 1 else 0
    return ramp(ME, v)
def horn(q): return ramp(ME, 2.4 + (1.1 if front(q) and q.lx > q.sx * .2 else -.4) + (-1.2 if front(q) and q.j % 4 == 3 else 0) + n_(q) * .5 + side(q))
def lite(q): return ramp(ME, 3.7 + n_(q) * .8 + side(q) + (.7 if q.lx < 0 else -.6))
def fret(q):                                                                                     # 雷文 (四角い渦) を彫った金属
    if not front(q): return metal(q)
    a, b = abs(q.lx) / (q.sx / 2), abs(q.ly) / (q.sy / 2); m = max(a, b); return ramp(ME, (4.0 if m > .8 else 1.0 if m > .6 else 3.4 if m > .34 else .9) + n_(q) * .5)
def jaw(q):
    if not front(q): return metal(q)
    if abs(q.lx) > q.sx / 2 - .32: return ramp(ME, 3.9 + n_(q) * .6)
    a = math.floor((q.ly + 20) * 2.6); b = math.floor((q.lx + 20) * 2.6); return ramp(ME, (3.3 if a % 4 == 0 or b % 3 == 0 and a % 4 != 2 else 1.7) + n_(q) * .5)
def gold(q):
    v = 2.2 + n_(q) * .7 + side(q)
    if front(q): v += .8 if q.j == 0 else -.7 if q.j == q.h - 1 else 0; v -= 1.3 if q.sx > 2 and abs(q.lx) < .3 and abs(q.ly) < .3 else 0
    return ramp(GO, v)
def tooth(q): return ramp(GO, 3.2 + n_(q) * .7 + side(q))
def cloth(q): return ramp(CL, 2.0 + (.8 if front(q) and q.j == 0 else -.5) + n_(q) * .9 + side(q) * .6)         # 赤い布の帯
def under(q): return ramp(CL, .45 + n_(q) * .6)
def cord(q): return ramp(ME, 3.1 + (.7 if front(q) and q.j == 0 else -.7) + n_(q) * .6 + side(q) * .6)       # 撚った金属
def core(q): return ramp(ME, .7 + n_(q) * .6)

# ---- 刃
M.group = 'blade'; LT = 9
def inset(L, w, sgn):                                                                            # 輪郭の内側へ半幅だけ寄せた線分。sgn: 外側が進む向きの右なら 1
    for (a, b), (c, d) in zip(L, L[1:]): l = math.hypot(c - a, d - b); nx, ny = (d - b) / l * sgn, -(c - a) / l * sgn; yield (a - nx * w / 2, b - ny * w / 2), (c - nx * w / 2, d - ny * w / 2)
for k, (p, q) in enumerate(inset(SP, 1.1, 1)): M.seg(f'back_{k}', p, q, 1.1, 1.1, blade, light=LT)
NT = (2, 3, 5, 7)                                                                                 # 刃こぼれのある所
for k, (p, q) in enumerate(inset(ED, 1.2, -1)): M.seg(f'edge_{k}', p, q, 1.2, .7, blade, light=LT + 3, ext=(-.22 if k in NT else 0, -.12 if k + 1 in NT else 0))
MID = [((a + c) / 2, (b + d) / 2) for (a, b), (c, d) in zip(SP, ED)]; WD = [math.dist(a, b) for a, b in zip(SP, ED)]
for k in range(10): M.seg(f'body_{k}', MID[k], MID[k + 1], max(.8, min(WD[k], WD[k + 1]) - .75), 1.5, blade, light=LT, ext=(.2, .2), D=2.5)
M.spike('tip', I(136, 356), TIP, 2.0, 1.0, blade, tip=.4, light=LT + 3)
M.spike('barb', I(925, 405), I(893, 540), 3.1, 1.12, blade, tip=.4, light=LT + 3)
M.seg('root_a', I(975, 430), I(1110, 505), 2.7, 1.45, blade, light=5); M.seg('root_b', I(1090, 400), I(1120, 470), 1.4, 1.3, blade, light=5); M.seg('root_edge', I(950, 497), I(1075, 545), .9, .8, blade, light=LT)
RU = [((545, 235), (570, 205)), ((570, 205), (610, 215)), ((610, 215), (620, 240)), ((573, 240), (592, 236)), ((643, 245), (672, 229)), ((672, 229), (700, 256)), ((700, 256), (720, 230)), ((712, 272), (732, 262)), ((757, 266), (802, 253)), ((802, 253), (817, 285)), ((797, 272), (789, 300)),
      ((836, 292), (882, 279)), ((836, 292), (850, 326)), ((850, 326), (892, 314)), ((892, 314), (880, 298)), ((862, 340), (888, 334)), ((900, 362), (972, 320)), ((903, 283), (938, 338)), ((938, 338), (926, 396))]
M.group = 'runes'
for k, (a, b) in enumerate(RU): M.seg(f'rune_{k}', I(*a), I(*b), .27, 1.8, glow, ext=(.1, .1), light=15)
# ---- 背骨と、そこから伸びるとげ
M.group = 'spine'; VB = [(668, 163, 700, 163), (752, 160, 785, 172), (832, 188, 862, 203), (902, 218, 932, 236), (962, 250, 990, 268), (1018, 288, 1044, 310), (1070, 328, 1092, 356)]
for k, (x0, y0, x1, y1) in enumerate(VB):
    a, b = I(x0 - 42, y0 - 6), I(x1 + 8, y1 + 6); M.seg(f'bone_{k}', b, a, 1.5 - .04 * k, 2.1 + .05 * (k % 2), bone, light=4)
    M.seg(f'horn_{k}', I(x0 + 5, y0 + 5), I(x0 + 32, y0 - 52), .6, 1.7, bone, light=4) if k else None
M.seg('bone_tail', I(1100, 350), I(1122, 420), 1.0, 1.9, bone, light=4)
for k, (a, b, c) in enumerate((((862, 170), (938, 104), (1052, 81)), ((985, 240), (1070, 170), (1198, 161)), ((1070, 310), (1150, 262), (1252, 268)))):
    f = cryst(I(*a), 0, 4.6); M.seg(f'quill_{k}', I(*a), I(*b), 1.35 - .12 * k, 1.4, f, ext=(0, .35), light=LT); M.spike(f'quilltip_{k}', I(b[0] - 14, b[1] + 6), I(*c), 1.35 - .12 * k, 1.2, f, tip=.3, light=LT + 3)
# ---- 竜の頭: 八角の宝石、あご、角
M.group = 'head'; C = (0, HUB)
M.ring('hub', C, 2.45, 1.55, 8, 3.0, metal, start=22.5, variants=2, D=3); M.box('hub_in', (*C, 0), (3.24, 3.24, 2.3), metal)
M.box('gem_a', (*C, 0), (1.3, 2.7, 3.0), gem, light=15, rot=45); M.box('gem_b', (*C, 0), (2.7, 1.3, 3.05), gem, light=15, rot=45); M.box('gem_c', (*C, 0), (1.7, 1.7, 3.5), gem, light=15)
for k, (x, y) in enumerate(((0, 1), (1, 0), (0, -1), (-1, 0))): M.nib(f'claw_{k}', (x * 2.35, HUB + y * 2.35), (x * .95, HUB + y * .95), 1.0, 3.4, lite)
M.seg('jaw_up', I(1165, 505), I(1010, 392), 2.05, 2.5, jaw, D=2.5); M.box('jaw_nose', (*I(990, 385), 0), (2.1, 1.9, 2.7), fret, rot=-39 + 90, D=2.5); M.seg('jaw_lip', I(962, 352), I(978, 420), .6, 2.3, lite)
M.nib('tooth_0', I(1000, 420), I(975, 470), .85, 2.1, tooth); M.nib('tooth_1', I(1050, 455), I(1018, 502), .85, 2.1, tooth)
M.seg('jaw_low_a', I(1135, 595), I(1040, 605), 1.6, 2.4, jaw, D=2.5); M.seg('jaw_low_b', I(1050, 600), I(968, 645), 1.35, 2.2, metal); M.spike('jaw_low_c', I(985, 655), I(910, 586), 1.25, 1.8, lite, tip=.3)
M.nib('tooth_2', I(1015, 600), I(1003, 552), .8, 1.7, tooth); M.nib('tooth_3', I(975, 620), I(963, 566), .8, 1.7, tooth)
for n, L, w in (('horn_up', ((1200, 465), (1185, 385), (1235, 340), (1307, 296)), 1.45), ('horn_right', ((1330, 572), (1425, 580), (1455, 525), (1482, 444)), 1.45), ('hook', ((1245, 670), (1228, 785), (1286, 862)), 1.4)):
    P = [I(*p) for p in L]
    for k, (a, b) in enumerate(zip(P[:-2], P[1:])): M.seg(f'{n}_{k}', a, b, w - .28 * k, 2.0 - .2 * k, fret if n == 'hook' else horn, ext=(0, .3))
    M.spike(f'{n}_tip', P[-2], P[-1], w - .24 * (len(P) - 2), 1.5, lite, tip=.28, ext=(.15, 0))
# ---- 頭の先とうしろの結晶
M.group = 'crystal'; f = cryst(C, 2.5, 8)
M.seg('top_a', I(1298, 489), I(1375, 405), 2.1, 1.6, f, light=LT); M.nib('top_chip', I(1330, 440), I(1318, 392), 1.0, 1.4, f, light=LT); M.spike('top_b', I(1362, 418), I(1464, 294), 2.0, 1.4, f, tip=.45, light=LT + 3)
B1, B2 = [I(*p) for p in ((1335, 640), (1440, 655), (1525, 790))], [I(*p) for p in ((1300, 700), (1335, 775), (1420, 775), (1490, 830))]; f = cryst(C, 2.5, 10)
M.seg('rear_a', I(1310, 660), I(1400, 712), 2.4, 1.5, f, light=LT); M.seg('rear_b', I(1385, 700), I(1475, 780), 2.3, 1.4, f, ext=(0, .3), light=LT); M.seg('rear_back_0', I(1345, 652), I(1440, 668), .8, 1.1, f, light=LT); M.seg('rear_back_1', I(1430, 668), I(1514, 792), .8, 1.1, f, light=LT)
M.nib('rear_chip', I(1345, 720), I(1326, 782), 1.2, 1.2, f, light=LT); M.spike('rear_tip', I(1482, 780), I(1551, 926), 2.0, 1.15, f, tip=.4, light=LT + 3)
M.seg('rear_pin', I(1300, 630), I(1372, 690), .7, 2.2, metal); M.nib('rear_pinhead', I(1348, 668), I(1396, 716), 1.3, 2.0, lite)
# ---- 柄 (下から)
M.group = 'shaft'; b_ = lambda n, y0, y1, w, d, p, **k: M.box(n, (0, (y0 + y1) / 2, 0), (w, y1 - y0, d), p, **k)
b_('socket_neck', 36.2, 38.2, 2.1, 2.1, metal); b_('socket', 34.8, 36.6, 2.6, 2.5, fret, D=3); g0 = b_('band_0', 34.1, 34.9, 2.0, 2.0, gold)
b_('guard_a', 32.0, 34.2, 2.05, 2.05, metal); b_('guard_b', 29.6, 32.1, 1.6, 1.65, metal); M.nib('guard_drop', (0, 32.5), (0, 31.2), .75, 2.35, tooth)
for k, y in enumerate((33.1, 30.7)):
    M.box(f'stud_{k}', (0, y, 0), (.62, .62, 2.3 - .35 * k), lite, rot=45); M.spike(f'thorn_{k}', (-.85 + .15 * k, y), (-2.6 + .25 * k, y + .5), 1.25, .9, lite, tip=.28, mirror=True)
bd = [M.box(f'band_{k + 1}', (0, y, 0), (2.25, .95, 2.15), gold) for k, y in enumerate((29.1,))]
for k, y in enumerate((24.2, 18.1, 13.0, 8.2)): M.box(f'band_{k + 2}', (0, y, 0), (2.25, .95, 2.15), gold, like=bd[0])
first = {}
def wind(name, y0, y1, n, base, paint, w, h, deg):                                                # 斜めの帯を巻く。deg が 2 つなら交互に傾ける
    b_(name, y0, y1, 1.4, 1.35, base, D=1)
    for k in range(n): b = M.box(f'{name}_{k}', (0, y0 + (y1 - y0) * (k + .5) / n, 0), (w, h, 1.62 + .04 * (k % 2)), paint, rot=deg[k % len(deg)], like=first.get(paint)); first.setdefault(paint, b)
wind('wrap_0', 24.5, 28.8, 5, under, cloth, 1.85, .62, (24, -24)); wind('wrap_1', 13.3, 17.8, 5, under, cloth, 1.85, .62, (24, -24)); wind('twist_0', 18.4, 23.9, 5, core, cord, 1.95, .66, (-40,)); wind('twist_1', 8.5, 12.7, 4, core, cord, 1.95, .66, (-40,))
# ---- 石突
M.group = 'pommel'
b_('knob', 5.4, 7.8, 2.6, 2.6, metal); M.box('knob_stud', (0, 6.6, 0), (.95, .95, 3.1), lite, rot=45); M.nib('knob_pin', (0, 5.6), (0, 3.7), .9, 1.9, lite)
M.spike('knob_thorn', (-1.2, 6.8), (-3.2, 7.8), 1.4, 1.0, lite, tip=.3, mirror=True); f = cryst((0, 6), 0, 6)
M.seg('foot_a', (-.1, 5.5), (-.1, 3.4), 2.3, 1.3, f, light=LT); M.nib('foot_chip_a', (-.9, 4.6), (-1.75, 3.6), 1.1, 1.1, f, light=LT); M.nib('foot_chip_b', (.8, 4.3), (1.5, 3.0), 1.1, 1.1, f, light=LT); M.spike('foot_tip', (0, 3.6), (0, 0), 1.9, 1.15, f, tip=.45, light=LT + 3)
M.displays(y=15.5, tp=.9, fp=.4, ground=.42, fixed=.55, shelf=.42, tprot=(0, -90, 0))          # 握りは下の赤い布の中心。大きさは動きのひな形 (前へ 24、後ろへ 14) に、向きは weapon ボーン (柄が前、斬る側が下) に合わせた
if __name__ == '__main__': M.save(f'{HERE}/umbral_scythe')
