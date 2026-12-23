#!/usr/bin/env python3
"""支援 shiden_acolyte: 先の折れたとんがり頭巾の祭司。浮いていて、輪の中に宝石の浮く長杖を持つ。"""
from shiden import *
M = Model('shiden_acolyte', 128, 2, SHADE_, uvh=128); C, S, bone = M.C, M.S, M.bone; M.pad = 1
GO, LE, IR, RD, DK = ember.GO, ember.LE, ember.IR, ember.RD, ember.DK; VOID = ember.VOID
RB = [(34, 24, 50), (52, 36, 76), (74, 50, 104), (100, 68, 136)]                                        # 濃い紫の法衣
SHR, SHL = np.array([4.4, 19, 0]), np.array([-4.4, 19, 0]); RAm, LAm = turnm((0, -1, 0), (.66, -.68, -.34)), turnm((0, -1, 0), (-.5, -.62, -.62)); RA, LA = euler(RAm), euler(LAm)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 12, 0)); bone('head', 'body', (0, 20, 0)); bone('hood_tip', 'head', (0, 28, 1), (0, 0, 0)); bone('right_arm', 'body', SHR, RA); bone('left_arm', 'body', SHL, LA)
bone('robe_front', 'body', (0, 12.5, -2.5), (5, 0, 0)); bone('robe_back', 'body', (0, 12.5, 2.4), (-9, 0, 0)); bone('cape', 'body', (0, 19, 3), (-16, -10, 0))
for s, n in ((1, 'right'), (-1, 'left')): bone(f'robe_{n}', 'body', (3.4 * s, 12.5, 0), (0, 0, 10 * s))
robe, hood, pc, inner = cloth(RB, .1), cloth(RB, .5), cloth(RD, .7), cloth(DK, .2)
def dapple(p, dens=.14): return lambda q: ramp(PK, 1.2) if noise(q, 2.4, 6) < dens else p(q)

# ---- 頭巾
def halfw(y): return 0 if not 20.6 < y < 26 else 1 if y > 25.5 else 1.75 if y > 25 else 2.5 if y > 24.2 else 3 if y > 21.2 else 2.5
def face(q):
    if q.face != 'north' or abs(q.x) > 3.4: return hood(q)
    return VOID
C('head', 'hood', (-4, 19.75, -2.75), (4, 26.5, 4.25), face); C('head', 'hood_top', (-3.5, 26.5, -3.25), (3.5, 28.25, 3.75), hood); C('head', 'hood_tail', (-2.75, 21.5, 4.25), (2.75, 26.5, 5.25), hood)
rimp = opening(halfw, pink, hood, .5); C('head', 'rim_top', (-4.1, 24.75, -4), (4.1, 27, -2.75), rimp); S('head', 'rim_side', (2.75, 20.75, -4), (4.25, 24.75, -2.75), rimp); C('head', 'rim_chin', (-3.5, 19.75, -3.75), (3.5, 20.75, -2.75), rimp)
eye = lambda q: glowc(5) if q.face == 'north' else glowc(3)
S('head', 'eye', (.8, 23, -3.1), (2.4, 23.85, -2.6), eye, (0, 0, 8), (1.6, 23.4, -3)); S('head', 'cheek_bar', (1.2, 20.25, -3.3), (1.9, 22.6, -2.6), tone(PK, base=.7)); S('head', 'cheek_bar_b', (1.2, 22.25, -3.3), (2.75, 22.75, -2.6), tone(PK, base=.7))
BOLT = ['...##', '..##.', '.##..', '#####', '..##.', '.##..', '##...', '#....']
def sign(q): return glowc(4.8) if q.face == 'north' and 0 <= q.j - 2 < 8 and 0 <= q.i - 1 < 5 and BOLT[q.j - 2][q.i - 1] == '#' else hood(q)
C('head', 'sign', (-1.75, 25.5, -4.6), (1.75, 30, -3.4), sign, (-12, 0, 0), (0, 25.5, -4)); S('head', 'sign_bar', (1.75, 25.75, -4.8), (2.4, 29.5, -3.3), silver, (-12, 0, 0), (0, 25.5, -4))
C('head', 'cone_a', (-2.75, 28.25, -2.5), (2.75, 30, 3), hood); C('hood_tip', 'cone_b', (-2, 29.75, -1.5), (2, 31.75, 2.75), hood, (12, 0, 8), (0, 30, 1)); C('hood_tip', 'cone_c', (-1.75, 31.25, -.25), (1.25, 33, 2.5), hood, (28, 0, 22), (0, 31, 1)); C('hood_tip', 'cone_d', (-3.5, 32, 1.5), (-.5, 33.25, 3.25), hood, (28, 0, 40), (-1, 32, 2)); C('hood_tip', 'cone_e', (-4.75, 30.75, 2), (-3.5, 32.5, 3), hood, (28, 0, 30), (-3, 32, 2))
bone('spark_horn', 'head', (0, 25, 0))
for s, n in ((1, 'r'), (-1, 'l')):
    for k, (x0, x1, y0, y1) in enumerate([(3.9, 5.1, 24, 25.5), (4.6, 5.9, 25.2, 26.7), (4.4, 5.4, 26.4, 28), (5.1, 6.1, 27.6, 29), (5.5, 6.1, 28.8, 30.2)]): C('spark_horn', f'horn_{n}{k + 1}', (min(s * x0, s * x1), y0, -.6 + .02 * k), (max(s * x0, s * x1), y1, .4 - .02 * k), lambda q, k=k: glowc(2.2 + .65 * k + (rnd(q.i, q.j, q.n) - .5)))
# ---- 胴
C('body', 'torso', (-3.5, 12, -2.1), (3.5, 19.5, 2.1), lambda q: inner(q) if q.face == 'north' else robe(q)); C('body', 'chevron', (-1.5, 15.5, -2.4), (1.5, 17.25, -2), lambda q: pink(q) if 0 <= (q.y - 15.5) - (1 - abs(q.x) * .7) < .7 else None)
C('body', 'collar', (-4, 18.25, -2.9), (4, 20.25, 3), hood); C('body', 'belt', (-3.8, 12.25, -2.75), (3.8, 13.5, 2.75), leather); C('body', 'buckle', (-1.35, 11.7, -3.75), (1.35, 14.1, -2.7), gemp(SI)); C('body', 'brooch', (-1.4, 16.9, -3.9), (1.4, 19.4, -2.8), gemp(SI, 1)); S('body', 'clasp', (2, 17.9, -3.75), (3.75, 19.5, -2.8), gemp(SI))
def stole(q):
    e, t, b = edge(q); w = q.y - 8.75 - 1.6 * rnd(q.i, q.n, 7)
    if q.face in ('north', 'south') and w < 0 or q.face == 'down': return None
    if q.face in ('east', 'west') and q.y < 10: return None
    return pink(q) if e == 0 or w < .75 else pc(q)
S('body', 'stole', (1.5, 8.75, -3.35), (4, 18.25, -2.75), stole)
# 肩飾り: 縁のぎざぎざした布と、反り返った銀のとげ
S('body', 'mantle', (2.75, 18.25, -2.9), (7.25, 19.75, 2.9), lambda q: pink(q) if q.face not in ('up', 'down') and q.j >= 1 + (q.i // 2) % 2 or q.face == 'up' and min(edge(q)) == 0 else hood(q), (0, 0, -8), (3, 19, 0)); S('body', 'mantle_low', (4, 16.9, -2.6), (7.4, 18.4, 2.6), lambda q: pink(q) if q.face not in ('up', 'down') and q.j >= 1 + (q.i // 2) % 2 else pc(q), (0, 0, -8), (3, 19, 0))
S('body', 'spur_a', (6.75, 18.6, -1), (8.5, 20, 1), silver); S('body', 'spur_b', (7.75, 19.75, -.75), (8.75, 21.75, .75), silver); S('body', 'spur_c', (7, 21, -.5), (8.25, 22, .5), silver)
# ---- 裾
def tab(q):
    if q.face not in ('north', 'south'): return None if q.y < 7 else pink(q)
    w = 1.75 if q.y > 6.5 else 1.75 - (6.5 - q.y) * .75
    if abs(q.x) > w or w <= 0: return None
    return pink(q) if abs(q.x) > w - .6 else dapple(pc, .2)(q)
C('robe_front', 'tabard', (-1.75, 4.25, -3.5), (1.75, 12.5, -3), tab)
def skirt(q):
    if q.face == 'north' and abs(q.x) < 2.25: return inner(q)
    return pink(q) if q.face == 'north' and abs(q.x) < 2.9 else dapple(robe, .12 if q.y > 6 else .3)(q)
C('robe_front', 'robe_front', (-4.5, 3, -2.9), (4.5, 12.5, -2.4), torn(skirt, 3, 2.25, .5, 1, PK)); S('robe_right', 'robe_side', (3.4, 3, -3.5), (3.9, 12.5, 3.5), torn(dapple(robe, .2), 3, 2.5, .5, 2, PK)); C('robe_back', 'robe_back', (-4.5, 3, 2.4), (4.5, 12.5, 2.9), torn(dapple(robe), 3, 2.75, .5, 3, PK)); C('body', 'robe_inner', (-3.5, 3.5, -2.5), (3.5, 12, 2.5), torn(inner, 3.5, 2.5, .5, 8))
C('cape', 'cape', (-4.5, 4.5, 3), (3.5, 19, 3.5), torn(cloth(RB, .3), 4.5, 5, .5, 5, PK))
# ---- 腕: 広い袖
def sleeve(q):
    if q.face in ('up', 'down'): return VOID if q.face == 'down' else robe(q)
    k = q.y - (12.75 + .5 * (q.i // 2 % 2)); return None if k < 0 else pink(q) if k < .75 else dapple(robe, .3)(q) if k < 3 else robe(q)
S('right_arm', 'arm', (3, 14.5, -1.5), (5.9, 19.5, 1.5), robe); S('right_arm', 'sleeve', (2.6, 12.75, -2.4), (6.4, 16.5, 2.4), sleeve); glove = tone([(92, 74, 118), (128, 104, 156), (164, 136, 192), (198, 170, 220)], base=1.6)
HR, HL = np.array([4.5, 11.75, 0]), np.array([-4.5, 11.75, 0]); C('right_arm', 'hand_r', HR + (-1.3, -.75, -1.4), HR + (1.3, 1.5, 1.4), glove)
C('left_arm', 'palm', HL + (-1.4, -.5, -.5), HL + (1.4, 1.5, .75), glove)
for k, (x, r) in enumerate(((-1.4, -14), (-.45, 0), (.5, 14))): C('left_arm', f'finger_{k + 1}', HL + (x, -2.5, -.4), HL + (x + .9, -.25, .5), glove, (-34, 0, r), [float(v) for v in HL + (x + .45, -.4, 0)])
C('left_arm', 'thumb', HL + (1.2, -.9, -1.6), HL + (2, 1.1, -.4), glove, (20, 0, 24), [float(v) for v in HL + (1.4, .9, -.6)])
hl = SHL + LAm @ (HL + (0, -2, -1.5) - SHL); L_ = lambda p: SHL + LAm.T @ (np.array(p, float) - SHL); bone('spark_hand', 'left_arm', L_(hl))
bolt(M, 'spark_hand', 'arc_hand', [L_(hl + p) for p in ((1.6, -.8, 0), (1.9, 1, -.6), (.6, 1.8, .2), (1.2, 3.2, -.4), (-.2, 3.8, 0))]); bolt(M, 'spark_hand', 'arc_hand_b', [L_(hl + p) for p in ((-.8, -1.2, 0), (-2.3, -.6, .3), (-1.9, 1, -.4), (-2.8, 1.8, .2), (-1.8, 3, 0))])

# ---- 長杖: 握りが原点、+Y が上
hr = SHR + RAm @ (HR - SHR); H = HR; W = rot((3, 0, -4)); bone('staff', 'right_arm', H, euler(RAm.T @ W)); print('杖の手', hr.round(1), '左手', hl.round(1))
def T(name, hw, y0, y1, paint, b='staff', hz=None, **k): hz = hz or hw; C(b, name, H + (-hw, y0, -hz), H + (hw, y1, hz), paint, **k)
yb = -(math.floor((hr[1] - 1.5) * 2) / 2); wd = lambda q: tone(ember.WR, (1, 3), 1.8)(q)
def shaft(q): y = q.y - H[1]; return (ramp(PK, .8) if q.j % 3 == 0 else ramp(RD, 1.6)) if -4 < y < 4 else tone([(48, 32, 28), (72, 48, 38), (98, 68, 50)], (1, 3), 1.2)(q)
T('staff_shaft', .6, yb + 1, 8, shaft); T('staff_foot', 1, yb, yb + 2, silver); T('staff_ring_a', 1.1, 7.25, 8.5, silver); T('staff_cell', .8, 8.5, 10.5, lambda q: glowc(2.6 + 1.6 * (q.i / q.w) + (rnd(q.i, q.j) - .5))); T('staff_ring_b', 1.25, 10.5, 11.75, silver); T('staff_neck', .7, 11.5, 13, silver)
CY_, R0 = 17, 3.75; c = H + (0, CY_, 0)
for k in range(8):
    L = 2 * R0 * math.tan(math.pi / 8) + .1; C('staff', f'ring_{k + 1}', c + (-L / 2, R0 - .45, -.5), c + (L / 2, R0 + .45, .5), silver, (0, 0, 45 * k), [float(v) for v in c])
for k, a in enumerate((0, 50, 130, 230, 310)): C('staff', f'prong_{k + 1}', c + (-.5, R0 - (1.1 if a else .4), -.65), c + (.5, R0 + 1.4, .65), silver if a == 0 else tone(PK, base=2), (0, 0, a), [float(v) for v in c])
bone('spark_staff', 'staff', c)
for k, a in enumerate((50, 130, 230, 310)):
    r = rot((0, 0, a)); bolt(M, 'spark_staff', f'arc_staff{k}', [c + r @ np.array(p) for p in ((0, R0 + 1.2, 0), (.7, R0 + 2.1, .2), (-.3, R0 + 2.6, -.2), (.3, R0 + 4, 0))])
bone('spark_cell', 'staff', H + (0, 7, 0)); bolt(M, 'spark_cell', 'arc_cell', [H + p for p in ((-.8, 10, -.6), (-2.2, 8.6, -.8), (-1.6, 7.2, -.6), (-2.4, 6, -.2), (-.6, 5.2, -.8), (.9, 5.6, -.8), (1.8, 7, -.4))])
# ---- 六角の宝石
def hexgem(b, name, c, r, t):
    c = np.array(c, float)
    def p(q):
        u = (q.x - c[0]) / r; v = (q.y - c[1]) / r; e = min(edge(q))
        if q.face not in ('north', 'south'): return glowc(1.6 + 1.6 * (v + 1) / 2 + (rnd(q.i, q.j, q.n) - .5) * .5)
        return glowc(max(.8, min(5, 2.6 + 1.1 * v + (.9 if u < -.1 else -.3) + (1.6 if abs(u) + abs(v) < .35 else 0) - (.5 if abs(u + v * .5) < .12 else 0) + (rnd(q.i, q.j) - .5) * .5)))
    C(b, name + '_a', c + (-r * .33, -r, -t), c + (r * .33, r, t), p); C(b, name + '_b', c + (-r * .7, -r * .72, -t + .02), c + (r * .7, r * .72, t - .02), p); C(b, name + '_c', c + (-r, -r * .42, -t * .7), c + (r, r * .42, t * .7), p); C(b, name + '_d', c + (-r * .5, -r * .5, -t - .4), c + (r * .5, r * .5, t + .4), p)
bone('staff_light', 'staff', c); hexgem('staff_light', 'gem_staff', c, 1.9, .8)
bone('gem_a', 'body', (-7, 25.5, -.5)); hexgem('gem_a', 'gem_a', (-7, 25.5, -.5), 1.75, .8); bone('gem_b', 'body', (-9.75, 20.5, -1)); hexgem('gem_b', 'gem_b', (-9.75, 20.5, -1), 1.75, .8)
if __name__ == '__main__':
    import shiden_small
    settle(M).save(HERE + '/shiden_acolyte', shiden_small.acolyte(M) if '--rest' not in sys.argv else ())
