#!/usr/bin/env python3
"""彩光の歌い手 prism_cantor: 白い頭巾と大きなひだ襟、口を開けた白磁の仮面は片側が割れ、奥は紫の光だけ。右手に光る楽譜の板、頭のまわりを3枚の色ガラスの片が回る。"""
from cathedral import *
M = Model('prism_cantor', 128, 2, SH, uvh=96); C, S, bone = M.C, M.S, M.bone; rb = lambda l=0., k=4., **kw: robe(l, k, **kw)
base(M, (0, 9, 0), (0, 12, 0), (0, 18.25, -.25), (3.75, 16.5, 0), (4.25, 12.75, 0), (1.8, 9, 0), (1.8, 5.25, -.2), (1.8, 1.5, 0), (4, 17, 0))
for n, z, r in (('front', -2.5, 6), ('back', 2.5, -8)): bone(f'cloth_{n}', 'body', (0, 10.25, z), (r, 0, 0))
for s, n in side2(): bone(f'cloth_{n}', 'body', (2.9 * s, 10.25, 0), (0, 0, 11 * s))
RH, LH = np.array([4.25, 12, -6.5]), np.array([-7.5, 15.5, -5]); limb(M, 'right_arm', 'right_forearm', (4.25, 8.5, 0), RH, (1, -.7, .3)); limb(M, 'left_arm', 'left_forearm', (-4.25, 8.5, 0), LH, (-1, -.8, .3)); feet(M, 1.8, 1.5, lambda s: (1.9 * s, 1.5, -.5 * s), 9)
# ---- 頭: 空洞の上に白磁の仮面 (右上が割れている)、下あごは別の骨で歌う
def inside(q):
    if q.face != 'north': return VOID
    d = math.hypot((q.x - 1.55) * 1., (q.y - 22.6) * 1.1); m = math.hypot(q.x * .8, (q.y - 19.4) * .7); return gc('v', 6.9 - 2.6 * d) if d < 1.15 else gc('v', 4.6 - 1.6 * m) if m < 1.6 else VOID
C('head', 'dark', (-2.75, 18.25, -3), (2.75, 25, 2.25), inside)
def mask(q):
    if q.face not in ('north', 'south'): return None
    x, y = q.x, q.y; e = .1 + .3 * (y - 21) - .5 * (int(y * 2) % 3 == 1); ed = 3.25 - max(0, abs(y - 22.4) - 2.2) * .6
    if abs(x) > ed or (y > 21 and x > e): return None                                                          # 右上が割れて空洞が見える
    if (y > 20.5 and x > e - .5) or (20.5 < y < 21 and x > e): return ramp(AU, 4.8)                                # 割れ口は金で継いである
    r = math.hypot(x * 1.1, (y - 19.5) * .85)
    if r < 1.: return None                                                                                     # 開いた口
    if r < 1.45: return ramp(WH, 2.6 if y < 19.6 else 3.6)
    if abs(x + 1.6) < .9 and 22.4 < y < 22.95 + .1: return gc('v', 5.2)
    if abs(x + 1.6) < .9 and 22.9 < y < 23.5: return ramp(LD, 2.4)
    if abs(x + 1.75) < .3 and 20.9 < y < 22.4: return gc('v', 3.)                                                # 頬を伝う紫の筋
    return ramp(WH, 7. - .3 * abs(x + .8) - .12 * (24.5 - y))
C('head', 'mask', (-3.25, 18.5, -3.75), (3.25, 25, -3.25), cut(mask)); bone('jaw', 'head', (0, 19, -1.5)); C('jaw', 'chin', (-1.75, 17.75, -3.65), (1.75, 18.9, -2.5), lambda q: ramp(AU, 4) if q.j == 0 else mbl(.2, 0)(q))
cf = lambda l=0.: robe(l - .8, 3.5)
C('head', 'coif_t', (-3.5, 24.5, -3.5), (3.5, 26.25, 2.75), cf(.4)); C('head', 'coif_p', (-2.25, 25.75, -2.5), (2.25, 27.25, 1.75), cf(.7)); S('head', 'coif_s', (2.75, 18.5, -3.4), (3.9, 25, 2.75), lambda q: ramp(AU, 4.2) if q.face == 'north' and q.i == q.w - 1 else cf(0)(q)); C('head', 'coif_b', (-3.25, 18.25, 2.), (3.25, 25.5, 3.4), cf(-.2))

for s, m in side2(): C('head', f'peak_{m[0]}', *mm(s, (-.35, 25.25, -4.5 - .06 * (s < 0)), (4.25, 26.5, -2 - .06 * (s < 0))), lambda q: ramp(AU, 4.2) if q.face in ('north', 'down') and (q.j == q.h - 1 or q.face == 'down') else cf(.9)(q), (0, 0, -34 * s), (0, 26.6, 0))
twin(M, 'peak_r', 'peak_l'); C('head', 'peak_g', (-.6, 26.1, -4.75), (.6, 27.6, -3.5), au(.4, 0))
bone('veil_1', 'head', (0, 25.25, 3), (7, 0, 0)); C('veil_1', 'vl_1', (-3.75, 16.5, 3.15), (3.75, 25.5, 3.65), cut(lambda q: None if q.face == 'down' else robe(.3, 4)(q))); bone('veil_2', 'veil_1', (0, 16.75, 3.4), (4, 0, 0)); C('veil_2', 'vl_2', (-4.25, 8, 3.1), (4.25, 16.75, 3.6), rags(lancet(0, 10.25, 3.5, 5.5, 'v', 'bar', under=robe(.1, 4), faces=('south',), v=3.3), 8, 2, 4, .6, AU))
# ---- ひだ襟: 八角の円盤を3段。側面は8の字のひだ
def ruff(l=0.):
    def f(q):
        if q.face in ('up', 'down'): r = math.hypot(q.x, q.z); a = math.atan2(q.x, q.z); return ramp(WH, 5.4 + l + 1.1 * math.sin(a * 16) - (r < 2.5) * 2)
        return ramp(WH, [6.8, 5.6, 2.2, 5.][(q.i + 2 * (q.j >= q.h / 2)) % 4] + l)
    return f
for k, (w, y0, y1, l) in enumerate(((10.5, 17., 18.25, .2), (7.5, 16.25, 17.25, -.4))):
    for a in (0, 45): C('chest', f'ruff_{k + 1}{"ab"[a > 0]}', (-w / 2, y0, -w * .42), (w / 2, y1, w * .42), ruff(l), (4 if a == 0 else 0, a, 0), (0, y0, 0)); share(M, ('rf', k))
# ---- 胴と裾: 細い胴、前に紫のガラスの帯
C('chest', 'robe', (-3, 11.5, -2), (3, 17, 2), rb(-.3)); C('body', 'waist', (-2.6, 9.5, -1.8), (2.6, 12, 1.8), rb(-.7)); C('body', 'cord', (-3, 10.5, -2.2), (3, 11.4, 2.2), au(.2)); C('chest', 'stole', (-1.25, 10.75, -2.75), (1.25, 16.5, -2), lancet(0, 10.75, 2.5, 5.75, 'v', 'bar', under=au(0, 0), faces=('north',), v=3.4)); C('body', 'skirt', (-3.1, 4.5, -2.4), (3.1, 10, 2.4), rb(-.8))
def lace(paint, cx=0): 
    w_ = lancet(cx, 2, 3.5, 5.75, 'vvb', 'bar', under=paint, faces=('north',), v=3.3); return w_
C('cloth_front', 'sk_f', (-3.25, 1, -3), (3.25, 10.5, -2.5), rags(lace(rb(.4)), 1, 1., 4, .7, AU)); C('cloth_back', 'sk_b', (-3.75, .75, 2.75), (3.75, 10.5, 3.25), rags(rb(.1), .75, 1.5, 9, .7, AU)); S('cloth_right', 'sk_s', (3., 1, -3), (3.5, 10.5, 3), rags(rb(0), 1, 1.25, 11, .7, AU))
S('right_leg', 'thigh', (.5, 4.75, -1.3), (3.1, 8.75, 1.3), rb(-1.6)); S('right_shin', 'shin', (.6, 1.25, -1.2), (3, 5.5, 1.2), rb(-1.6)); S('right_foot', 'shoe', (.6, 0, -2.75), (3, 1.5, 1.5), ld(.4))
# ---- 腕: 喇叭のように開いた袖。裏は紫
S('right_arm', 'arm', (2.7, 12, -1.5), (5.2, 17, 1.5), rb(.1, 3.5)); trum = lambda q: (ramp(AU, 4.2) if q.h - 1 - q.j == 0 else gc('v', 3.4) if q.h - 1 - q.j in (1, 2) and q.i % 4 else ramp(LD, 1.5) if q.h - 1 - q.j in (1, 2) else rb(.3)(q)) if not flat_(q) else (VOID if q.face == 'down' and min(edge(q)) > 0 else ramp(WH, 4))
S('right_forearm', 'sleeve', (2.9, 10.25, -1.7), (5.6, 13.75, 1.7), rb(.2, 3.5)); S('right_forearm', 'cuff', (2.4, 9, -2.2), (6.1, 11.25, 2.2), trum); S('right_forearm', 'hand', (3.4, 7, -1.1), (5.1, 9.25, 1.1), mbl(.4, 0))
# ---- 楽譜の板: 鉛の枠。手前の面 (歌い手の側) に四角い音符が光る。表は紫の薔薇窓
H = hold(M, 'score', 'right_forearm', RH, (-.05, .72, -.7), (.12, .7, .72)); A = lambda n, a, z, p, *r: C('score', n, H + a, H + z, p, *r)
NOTE = ['.............', 'LLLLLLLLLLLLL', '..##.........', 'LL##LLLL##LLL', '....##..##...', 'LLLL##LLLL##L', '......##..##.', 'LLLLLL##LLLLL', '.............', 'LLLLLLLLLLLLL', '.##......##..', 'L##L##LLL##LL', '....##.......', 'LLLLLL##LL##L', '......##..##.', 'LLLLLLLLLLLLL', '.............']
def page(q):
    if min(edge(q)) == 0: return ramp(LD, 3)
    i, j = q.i - 1, q.j - 1; c = NOTE[j][i] if 0 <= j < len(NOTE) and 0 <= i < 13 else '.'; return gc('v', 4.6) if c == '#' else ramp(WH, 3.) if c == 'L' else ramp(WAX, 4.6 - .1 * q.j)
A('sc_plate', (-3.75, -1.5, -.4), (3.75, 7.5, .1), lambda q: page(q) if q.face == 'south' else rosep(H[0], H[1] + 3.1, 3.1, 'v', 6, rings=(.36, 1.2), faces=('north',), under=gi(ld(.5), 1, 'tbs', gap=.05))(q)); [A(f'sc_{m}', *mm(g, (3.4, -1.75, -.7), (4.25, 7.75, .4)), gi(ld(1.2), 1, 'tb', gap=0)) for g, m in side2()]; A('sc_low', (-4.5, -2.25, -.9), (4.5, -1.25, 1.1), au(.2)); A('sc_top', (-4, 7.25, -.6), (4, 8.1, .3), au(.1)); A('sc_fin', (-1, 7.9, -.65), (1, 9.25, .35), glassbox('v', 4))
# ---- 頭のまわりの3枚のガラス
for k in range(3):
    a = math.radians(120 * k + 40); p = fl((7.75 * math.sin(a), 23. + (.9, -.8, .2)[k], -7.75 * math.cos(a))); n = f'shard_{k + 1}'; bone(n, 'body', p, (0, -math.degrees(a), 0)); f = shardp('v', p[1] - 4, p[1] + 4, p[0], 3.5, k); C(n, n + '_p', np.array(p) - [1.75, 4, .25], np.array(p) + [1.75, 4, .25], f); C(n, n + '_c', np.array(p) + [-.5, -2., -.5], np.array(p) + [.5, 1.25, .5], glassbox('v', 4.2, k)); C(n, n + '_d', np.array(p) + [-1.25, -.5 - 1.1, -.45], np.array(p) + [1.25, .1 - 1.1, .45], ld(1.6))
import cath_small as Z; Z.cantor_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'cantor', None))
