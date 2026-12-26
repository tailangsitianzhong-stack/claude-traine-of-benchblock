#!/usr/bin/env python3
"""裁きの大司教 judgment_archbishop (ボス): 宙に浮く白い法衣の下は、四方が色ガラスの窓でできた聖堂のような裾。背に4色の翼 (羽の1枚1枚が細長い窓)、半分割れた白磁の面、高い三重の冠、手に薔薇窓を抱く司教杖。"""
from cathedral import *
M = Model('judgment_archbishop', 512, 2, SH, uvh=160); C, S, bone = M.C, M.S, M.bone; rb = lambda l=0., k=7., **kw: robe(l, k, **kw); st = lambda l=0., g=.5, c=8., **k: mbl(l, g, c, **k)
base(M, (0, 27, 0), (0, 34, 0), (0, 46.5, -1), (8.5, 43.5, 0), (10, 34.5, 0), (3, 27, 0), (3, 14, 0), (3, 4, 0), (8, 45, 0)); nolegs(M)
RH, LH = np.array([15.5, 34, -11]), np.array([-13.5, 35.5, -10.5]); limb(M, 'right_arm', 'right_forearm', (10, 24.5, 0), RH, (1, -.7, .4)); limb(M, 'left_arm', 'left_forearm', (-10, 24.5, 0), LH, (-1, -.7, .4))
C4 = 'rbvy'
# ---- 面: 左半分だけの白磁。右は空洞で、4色の小さな光が菱形に並ぶ
EY = ((1.9, 52.1, 'r'), (1.15, 50.9, 'b'), (2.65, 50.9, 'v'), (1.9, 49.7, 'y'))
def inner(q):
    if q.face != 'north': return VOID
    d, c = min((math.hypot(q.x - x, q.y - y), c) for x, y, c in EY); return gc(c, 6.2 - 3.6 * d) if d < .62 else gc(c, 1.7 - .8 * d) if d < 1.7 else VOID
C('head', 'void', (-3.75, 46.5, -4), (3.75, 54.5, 3.25), inner)
def mask(q):
    if q.face not in ('north', 'south'): return None
    x, y = q.x, q.y; e = .1 + .5 * (int(y * 2) % 6 in (1, 2, 3)) + .45 * math.sin(y * 1.3) - .5 * (y < 48.2) * (48.4 - y); ed = 4.2 - max(0, 49.5 - y) * .55
    if abs(x) > ed or x > e: return None
    if x > e - .55: return ramp(AU, 4.9)
    c = cracks(q, 3.5, 7)
    if abs(x + 2.1) < 1.3 and abs(y - 51 - .12 * (x + 2.1)) < .6: return gc('w', 5.) if y < 51.1 else ramp(LD, .8)
    if abs(x + 2.1) < .3 and 47.9 < y < 50.4: return ramp(AU, 4.4)                                               # 頬の金の涙
    if -2 < x < .3 and abs(y - 47.9) < .26: return ramp(LD, 1.)
    if c < .2 and x < -2.5: return ramp(WH, 4.2)
    return ramp(WH, 6.9 - .24 * abs(x + 1.2) - .1 * (54 - y))
C('head', 'mask', (-4.25, 46, -5), (4.25, 54.5, -4.5), cut(mask)); C('head', 'nape', (-4.25, 45.5, 1.5), (4.25, 54, 4.25), rb(-.6, 5)); S('head', 'cheek', (3.4, 45.75, -4.4), (4.6, 54, 2.5), lambda q: ramp(AU, 4.2) if q.face == 'north' and q.i == q.w - 1 else rb(-.4, 5)(q))
# ---- 冠: 三重の金の帯、四面に4色の尖頭窓、頂に小さな薔薇
C('head', 'cr_1', (-5, 53.75, -5.25), (5, 55.75, 4.25), panes('rbvy', 5, 3.5)); C('head', 'cr_core', (-4, 55.5, -4.1), (4, 61, 3.1), rb(-.3, 4)); C('head', 'cr_2', (-4.4, 58.4, -4.5), (4.4, 59.6, 3.5), au(.2)); C('head', 'cr_top', (-3, 60.75, -3.1), (3, 63.5, 2.1), st(.2, 0)); C('head', 'cr_3', (-3.4, 62.75, -3.5), (3.4, 63.9, 2.5), au(.3)); C('head', 'cr_t2', (-1.75, 63.75, -1.9), (1.75, 65.5, .9), st(.5, 0)); C('head', 'cr_t3', (-.75, 65.25, -1.), (.75, 66.75, 0), au(.5, 0))
for n, a, z, c, ax in (('f', (-3.5, 55.25, -5.1), (3.5, 63.5, -4.6), 'ry', 'x'), ('b', (-3.5, 55.25, 3.6), (3.5, 63.5, 4.1), 'bv', 'x')): C('head', f'cw_{n}', a, z, lancet(0, 55.25, 7, 8.25, c, 'two', v=3.4, seed=2))
for s, m in side2(): C('head', f'cw_{m[0]}', *mm(s, (4.35, 55.25, -3.75), (4.85, 62, 2.75)), lancet(-.5, 55.25, 6.5, 6.75, 'by' if s > 0 else 'vr', 'bar', faces=('east', 'west'), axis='z', v=3.4)); 
for k, (x, z) in enumerate(((4.4, -4.6), (4.4, 3.6))): S('head', f'cp_{k + 1}', (x - .6, 55.5, z - .6), (x + .6, 61.5, z + .6), au(.3)); S('head', f'cq_{k + 1}', (x - .35, 61.25, z - .35), (x + .35, 63.25, z + .35), glassbox('y' if k else 'r', 4.4))
C('head', 'orb', (-1.25, 66.5, -1.75), (1.25, 68.5, .75), glassbox('w', 4.)); C('head', 'cr_gem', (-1.25, 53.5, -5.9), (1.25, 56, -5), glassbox('w', 4.4), (0, 0, 45), (0, 54.75, -5.4))
for s, m in side2(): bone(f'lappet_{m[0]}', 'head', (2.4 * s, 54, 4.6), (7, 0, 3 * s)); C(f'lappet_{m[0]}', f'lap_{m[0]}', *mm(s, (1.1, 36, 4.4), (3.9, 54.25, 4.9)), rags(panes('rbvy' if 1 else '', 7, 3.1), 36, 1, 3, .5, AU))
twin(M, 'lap_r', 'lap_l')
# ---- 光背: 鉛の輪に4色のガラス、外へ金の光条。頭のうしろ
bone('halo', 'chest', (0, 52, 5.5)); hc = (0, 52, 5.5); HR = 9.25
def halop(q):
    if q.face not in ('north', 'south'): return None
    x, y = q.x, q.y - 52; r = math.hypot(x, y); a = math.degrees(math.atan2(x, y)) % 360
    if r > HR or r < 5.6: return None
    if r > HR - .55 or r < 6.1: return ramp(AU, 4.4 + .6 * (y - x) / HR)
    k = int(a / 15); t = a / 15 % 1
    if min(t, 1 - t) * 15 * math.pi / 180 * r < .27 or abs(r - 7.6) < .26: return ramp(LD, 1.6)
    return gc(C4[int(a / 90 + .5) % 4 if 0 else (0 if a < 90 else 2 if a < 180 else 3 if a < 270 else 1)], 3.5 + (rnd(k, r > 7.6, 3) - .5) * 1.8)
C('halo', 'hl', (-HR, 52 - HR, 5.25), (HR, 52 + HR, 5.75), cut(halop))
for k in range(12):
    a = 30 * k; L = 3.5 if k % 3 == 0 else 2.; C('halo', f'hr_{k + 1}', (-.5 if k % 3 == 0 else -.35, 52 + HR - .25, 5.1), (.5 if k % 3 == 0 else .35, 52 + HR + L, 5.9), au(.4, 0), (0, 0, a), hc); share(M, ('hr', L))
# ---- 胴: 石の胸当てと十字のパリウム
C('chest', 'torso', (-6, 34, -3.75), (6, 45, 3.75), rb(-.4)); C('chest', 'breast', (-5.5, 36.5, -5), (5.5, 44.5, -3.5), gi(st(.2, .6, 6), 1, 'tbs')); C('chest', 'back', (-5.5, 35.5, 3.5), (5.5, 44.5, 5), gi(st(0, .6, 6), 1, 'tbs')); C('chest', 'neck', (-3.75, 44.5, -3.25), (3.75, 46.5, 3.25), rb(-1.6)); C('body', 'waist', (-5, 27, -3.25), (5, 34.5, 3.25), rb(-.7)); C('body', 'belt', (-5.75, 30.5, -4.1), (5.75, 33, 4.1), gi(panes('rbvy', 6, 3.4), 1, 'tb', gap=.05)); C('body', 'belt_g', (-1.75, 30, -5.1), (1.75, 33.5, -4), lancet(0, 30, 3.5, 3.5, 'w', 'plain', under=au(.3, 0), faces=('north',), v=4.4))

def capep(face):
    ro = rosep(0, 41.2, 3.6, C4, 8, faces=(face,), under=rb(.5, 6), v=3.4, hub='w', rings=(.3, 1.2))
    def f(q):
        if flat_(q) or q.w < 3: return rb(.5, 6)(q) if q.y > 44 else None
        x = abs(q.x); d = q.y - (36. + .06 * x * x + .5 * abs(math.sin(x * .9)))                                       # 胸の前で一番深く垂れる、波形の裾
        return None if d < 0 else ramp(AU, 4.4 - d) if d < .8 else ramp(LD, 1.5) if d < 1.2 else ro(q) if q.face == face else rb(.4, 6)(q)
    return cut(f)
C('chest', 'mant_1', (-8, 42.5, -5), (8, 45.25, 5), rb(.3, 6)); C('chest', 'cape_f', (-8.5, 35.5, -5.9), (8.5, 45.5, -5.3), capep('north')); C('chest', 'cape_b', (-8.5, 35.5, 5.2), (8.5, 45.5, 5.8), capep('south')); C('chest', 'mant_2', (-7.25, 44.5, -4.25), (7.25, 46.75, 4.25), rb(.6, 6))
for s, m in side2(): C('chest', f'col_{m[0]}', *mm(s, (4.5, 45.5, -4.6), (6, 53, 4.25)), lambda q: ramp(AU, 4.4) if q.j < 1 and not flat_(q) or q.face == 'north' and q.i in (0, q.w - 1) else latt(C4, 7, 2.9, rim=au(0), seed=3)(q) if q.face in ('east', 'west') else rb(.4, 4)(q), (0, 0, -20 * s), (5 * s, 45.5, 0))
twin(M, 'col_r', 'col_l')
# ---- 肩: 丸屋根の形の肩当て
for k, (a, z, l) in enumerate((((6.25, 41.5, -4.5), (14, 45.5, 4.5), .1), ((7, 45.25, -3.5), (13, 47.5, 3.5), .3), ((8.25, 47.25, -2.25), (11.75, 49, 2.25), .5))): S('right_pauldron', f'dome_{k + 1}', a, z, gi(st(l, .5 if k == 0 else 0), 1, 'b'), (0, 0, -7), (8, 45, 0))
S('right_pauldron', 'dome_f', (9.5, 48.75, -.5), (10.5, 51.5, .5), au(.5, 0), (0, 0, -7), (8, 45, 0)); 
for s, n in side2(): c = 'rb' if s > 0 else 'vy'; C(f'{n}_pauldron', f'dw_{n[0]}', *mm(s, (13.9, 41.75, -2.75), (14.4, 45.75, 2.75)), lancet(0, 41.75, 5.5, 4, c, 'two', axis='z', faces=('east', 'west'), v=3.6, k=.6), (0, 0, -7 * s), (8 * s, 45, 0))
# ---- 腕: 三段に広がる袖。先は石の手甲
S('right_arm', 'arm', (6, 33, -3), (12, 43.5, 3), rb(.2, 6)); S('right_arm', 'elbow', (5.75, 32.25, -3.4), (12.4, 35, 3.25), gi(st(.2, 0), 1, 'tb')); S('right_forearm', 'sleeve', (6.25, 27.75, -3.5), (13, 35.5, 3.5), rb(.3, 6)); 
for s, n in side2(): C(f'{n}_forearm', f'cuff_{n[0]}', *mm(s, (5.6, 25, -4.25), (13.75, 29, 4.25)), lambda q, c='rbr' if s > 0 else 'vyv': VOID if q.face == 'down' and min(edge(q)) > 0 else ramp(WH, 5.4) if q.face == 'up' else gi(panes(c, 6, 3.4), 1, 'tb', gap=.04)(q) if q.j > 1 else rb(.3, 6)(q)); w0 = world(M, f'{n}_forearm'); wp = w0[1] + w0[0] @ (np.array([9.7 * s, 29.5, 0]) - M.bones[f'{n}_forearm']['origin']); p = hang(M, f'slv_{n[0]}', f'{n}_forearm', wp); C(f'slv_{n[0]}', f'sl_{n[0]}', p + [-2.25, -13, -3.75], p + [2.25, 1, 3.75], rags(rb(.2, 5), p[1] - 13, 4, 4 + s, .7, AU))
S('right_forearm', 'hand', (7.6, 22.75, -2), (11.9, 25.5, 2), st(.3, 0)); S('right_forearm', 'knuck', (7.9, 23.25, -2.75), (11.6, 24.5, -1.75), au(.2)); S('right_forearm', 'wrist', (7.2, 25, -2.6), (12.3, 26.1, 2.6), au(0))
# ---- 裾: 白い法衣が前で割れ、内に四方の窓。下へ行くほど広がり、先は裂けて浮く
def win4(cs, y0, w, h, axis='x', p=None, style='two', cx=None):
    cx = cx or [0]; W = [lancet(c, y0, w, h, cs[k % len(cs)] * 2, style, under=p, faces=('north', 'south', 'east', 'west'), axis=axis, v=3.5, seed=k + 3) for k, c in enumerate(cx)]
    def f(q): t = q.x if axis == 'x' else q.z; return W[min(range(len(cx)), key=lambda i: abs(cx[i] - t))](q) if (q.face in ('north', 'south')) == (axis == 'x') else p(q)
    return f
stone_ = gi(st(-.1, .4), 1, 'tb', gap=.04)
C('body', 'hip', (-6, 24, -4.5), (6, 28.5, 4.5), rb(-.2)); bone('skirt', 'body', (0, 25, 0))
box = lambda a, z, fx, fz: (lambda q: fx(q) if q.face in ('north', 'south') else fz(q) if q.face in ('east', 'west') else ld(.2)(q))
C('skirt', 'nave', (-6, 9.5, -5), (6, 25, 5), box(0, 0, win4('rb', 10, 5, 14, 'x', stone_, cx=(2.75, -2.75)), win4('vy', 10, 4, 13, 'z', stone_, cx=(-2.25, 2.25)))); C('skirt', 'nave_b', (-7, 8, -6), (7, 10, 6), gi(ld(.7), 1, 'tb')); 
for k, (x, z) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1))): C('skirt', f'butt_{k + 1}', (6.4 * x - 1, 8, 5.4 * z - 1), (6.4 * x + 1, 21, 5.4 * z + 1), st(.2, 0)); share(M, 'bt'); C('skirt', f'buttg_{k + 1}', (6.4 * x - .5, 20.75, 5.4 * z - .5), (6.4 * x + .5, 23, 5.4 * z + .5), au(.4, 0)); share(M, 'btg')
C('skirt', 'drop_1', (-4.5, 4.75, -3.75), (4.5, 8.25, 3.75), gi(latt(C4, 6, 3.2, seed=5), 1, 'tb', gap=.04)); C('skirt', 'drop_2', (-2.5, 2.25, -2), (2.5, 5, 2), gi(latt(C4, 6, 3.6, seed=8), 1, 'tb', gap=.04)); C('skirt', 'drop_3', (-1, 0, -1), (1, 2.5, 1), au(.4))
edgeg = lambda p: (lambda q: ramp(AU, 4.2 - (rnd(q.i, q.j // 3) < .1) * 3) if not flat_(q) and edge(q)[0] < 1 else p(q))
for s, n in side2():                                                                                                # 前は左右の布が割れて窓が見える
    bone(f'cloth_{n[0]}f', 'body', (4 * s, 27, -4.5), (7, 0, 5 * s)); C(f'cloth_{n[0]}f', f'cf_{n[0]}', *mm(s, (2.5, 3, -5.35), (8.25, 27.5, -4.75)), rags(edgeg(rb(.5, 7)), 3, 4, 6, .8, AU)); bone(f'cloth_{n}', 'body', (6 * s, 27, 0), (0, 0, 9 * s)); C(f'cloth_{n}', f'cs_{n[0]}', *mm(s, (5.85, 2.5, -5), (6.45, 27.5, 5)), rags(edgeg(rb(.2, 7)), 2.5, 4, 9, .8, AU))
twin(M, 'cf_r', 'cf_l'); twin(M, 'cs_r', 'cs_l')
bone('cloth_front', 'body', (0, 30.5, -4.75), (4, 0, 0)); C('cloth_front', 'pall', (-1.75, 9.5, -5.9), (1.75, 31, -5.4), rags(panes('rbvy', 8, 3.5), 9.5, 1, 3, .5, AU))
bone('train_1', 'body', (0, 28, 4.75), (-9, 0, 0)); C('train_1', 'tr_1', (-7, 13.5, 4.5), (7, 28.5, 5.1), cut(lambda q: None if q.face == 'down' else rosep(0, 20.5, 5, C4, 8, faces=('south',), under=edgeg(rb(.2, 7)), v=3.4, hub='w')(q))); bone('train_2', 'train_1', (0, 13.75, 4.8), (-10, 0, 0)); C('train_2', 'tr_2', (-8.5, 1.5, 4.4), (8.5, 14, 5), rags(edgeg(rb(0, 7)), 1.5, 4.5, 8, .9, AU))
# ---- 裾のまわりに浮くガラスの片
bone('orbit', 'body', (0, 5, 0))
for k in range(8):
    a = 45 * k + 22.5; t = math.radians(a); p = fl((9.5 * math.sin(t), 4.5 + 1.5 * (k % 2), -9.5 * math.cos(t))); c = C4[k % 4]; L = 5 if k % 2 else 4; C('orbit', f'or_{k + 1}', np.array(p) - [1, L / 2, .25], np.array(p) + [1, L / 2, .25], shardp(c, p[1] - L / 2, p[1] + L / 2, p[0], 2, k), (0, -a, 12), p)
# ---- 翼: 色ごとに1枚。金と鉛の弧の骨に、細長い尖頭窓の羽が5枚 (羽も骨で、扇のように開く)
WG = dict(red=('r', 1, 1), blue=('b', -1, 1), violet=('v', 1, -1), yellow=('y', -1, -1)); FAN = {1: ((8, 14), (24, 21), (41, 28), (59, 30), (77, 24)), -1: ((107, 17), (124, 24), (141, 23), (158, 16))}
def feather(col, cx, y0, L, w, k):
    w_ = lancet(cx, y0, w, L, col, 'bar', rim='L', rw=.5, v=3.6, seed=k, k=1.2); n = L
    def f(q):
        c = w_(q)
        if c is None: return None
        u = (q.y - y0) / n
        if u < .12: return ramp(AU, 4.2 if abs(q.x - cx) < w * .3 else 3.)
        return c
    return cut(f)
for n, (c, s, v) in WG.items():
    o = np.array([4.5 * s, 41.5 if v > 0 else 37.5, 5.5]); b = f'wing_{n}'; bone(b, 'chest', fl(o), (0, -14 * s, 0))
    C(b, f'{b}_hub', o - [1.75, 1.75, .9 + .1 * v], o + [1.75, 1.75, 1.1 - .1 * v], au(.2), (0, 0, 45), fl(o)); C(b, f'{b}_eye', o - [1.1, 1.1, 1.4 + .1 * v], o + [1.1, 1.1, -.5], glassbox(c, 4.4), (0, 0, 45), fl(o))
    for k, (a, L) in enumerate(FAN[v]):
        r0 = 5.5 if v > 0 else 4.5; t = math.radians(a); d = np.array([math.sin(t) * s, math.cos(t), 0]); w = {14: 4.5, 21: 5.5, 28: 6.5, 30: 6.5, 24: 6., 17: 4.5, 23: 5.5, 16: 4.5}[L]; z = .45 * k * (1 if v > 0 else 1) + 1.3 * (v < 0); p = o + [0, 0, z]; bn = f'{b}_{k + 1}'; bone(bn, b, fl(p), (0, 0, -a * s)); q0 = np.array(fl(p))
        C(bn, f'{b}_g{k + 1}', q0 + [-w / 2, r0, -.25], q0 + [w / 2, r0 + L, .25], feather(c, q0[0], q0[1] + r0, L, w, k)); C(bn, f'{b}_r{k + 1}', q0 + [-.5, 0, -.45], q0 + [.5, r0 + 3.5 if 0 else r0 + 1, .45], ld(1.6) if k % 2 else au(.1)); C(bn, f'{b}_n{k + 1}', q0 + [-.3, r0 + .5, -.4], q0 + [.3, r0 + round(L * .8 * 2) / 2, .4], ld(1.5)); C(bn, f'{b}_t{k + 1}', q0 + [-.9, r0 - .75, -.6], q0 + [.9, r0 + 1, .6], au(.4, 0)); share(M, (b, 'tip'))
# ---- 4枚の翼の付け根を留める円い金具 (背の真ん中)
bone('clasp', 'chest', (0, 39.5, 9.5)); C('clasp', 'clasp_p', (-5.5, 34, 9), (5.5, 45, 9.5), rosep(0, 39.5, 5.5, C4, 8, faces=('south', 'north'), v=3.5, hub='w')); ringz(M, 'clasp', 'clasp_o', np.array([0, 39.5, 9]), 6, 1.25, 1.5, 12, au(.3)); C('clasp', 'clasp_e', (-1, 38.5, 8.9), (1, 40.5, 10.4), glassbox('w', 4.6), (0, 0, 45), (0, 39.5, 9.5))
# ---- 司教杖: 渦の中に4色の薔薇窓
H = hold(M, 'crosier', 'right_forearm', RH, (.04, 1, .02), (0, 0, 1)); A = lambda n, a, z, p, *r: C('crosier', n, H + a, H + z, p, *r)
A('cz_shaft', (-.75, -30, -.75), (.75, 17, .75), lambda q: ramp(AU, 3.8) if q.j % 24 in (0, 1) and not flat_(q) else flute(0, 3)(q)); A('cz_butt', (-1.25, -32, -1.25), (1.25, -29.5, 1.25), au(.2)); A('cz_tip', (-.5, -33.25, -.5), (.5, -31.75, .5), ld(1.4)); A('cz_grip', (-1.1, -4, -1.1), (1.1, 4, 1.1), strap(.4, stud=5)); A('cz_kn1', (-1.75, 11.5, -1.75), (1.75, 14, 1.75), gi(glassbox('w', 3.8), 1, 'tb', gap=0)); A('cz_kn2', (-1.4, 16, -1.4), (1.4, 18, 1.4), au(.3)); A('cz_sp', (-1.1, 13.75, -1.1), (1.1, 16.25, 1.1), st(.3, 0))
cc = H + [5, 24.5, 0]; ringz(M, 'crosier', 'cz_o', cc, 5.5, 1.75, 1.75, 14, gi(st(.3, 0), 1, 't', gap=.06), a0=0, skip=(9,)); C('crosier', 'cz_rose', cc - [4.5, 4.5, .25], cc + [4.5, 4.5, .25], rosep(cc[0], cc[1], 4.5, 'rbvy', 8, v=3.7, hub='w', rings=(.32, 1.2))); C('crosier', 'cz_eye', cc - [1, 1, .9], cc + [1, 1, .9], glassbox('w', 4.6), (0, 0, 45), fl(cc)); A('cz_stem', (-1, 17.75, -.9), (1, 24.5, .9), st(.3, 0)); A('cz_arm', (-.75, 18, -.7), (3.5, 19.25, .7), au(.3))
for k in range(8):                                                                                                   # 渦の外の葉飾り
    a = -76 + 29 * k; h = 2.6 if k in (2, 5) else 1.6; C('crosier', f'cz_l{k + 1}', cc + [-.6, 6.2, -.6], cc + [.6, 6.2 + h, .6], au(.5, 0), (0, 0, a), fl(cc)); share(M, ('czl', h))
C('crosier', 'cz_leaf', cc + [-1.25, 6, -.9], cc + [1.25, 8.5, .9], glassbox('y', 4.2), (0, 0, 40), fl(cc))
import cath_boss as Z; Z.archbishop_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'archbishop', None))
