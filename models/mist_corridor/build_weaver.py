#!/usr/bin/env python3
"""樹脂の織り手 resin_weaver: 生成りの四角い頭巾、琥珀の筋の走る暗い顔。背から樹脂の蜘蛛の脚が4本。右手に大きな糸巻き、左手から金の糸。胸に欠けた太陽。"""
from mist import *
M = Model('resin_weaver', 128, 2, SH, uvh=96); C, S, bone = M.C, M.S, M.bone; bk = lambda l=0.: clothp(HK, l); ht = lambda l=0.: clothp(HT, l + .4); sk = tone(HK, (2, 3), 1.4); gt = lambda l=0.: lambda q: ramp(RS, (3.7 if (q.j if q.face not in ('up', 'down') else q.i) % 2 else 2.2) + l + (rnd(q.i // 3, q.j, q.n) - .5) * .8)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 11.5, 0)); bone('chest', 'body', (0, 13.25, 0)); bone('head', 'chest', (0, 19.25, 0)); bone('cloth_front', 'body', (0, 11.5, -2.25)); bone('cloth_back', 'body', (0, 11.5, 2.25), (-5, 0, 0))
for s, n in side2():
    bone(f'{n}_arm', 'chest', (4.75 * s, 18, 0)); bone(f'{n}_pauldron', 'chest', (3.75 * s, 18.75, 0)); bone(f'{n}_forearm', f'{n}_arm', (4.9 * s, 13.75, 0)); bone(f'{n}_leg', 'root', (2 * s, 11.5, 0)); bone(f'{n}_shin', f'{n}_leg', (2 * s, 6.5, -.25)); bone(f'{n}_foot', f'{n}_shin', (2 * s, 2, 0)); bone(f'cloth_{n}', 'body', (2.75 * s, 11.5, 0), (0, 0, 8 * s))
RH, LH = np.array([8, 10.75, -5.25]), np.array([-9.5, 14.5, -5.5]); limb(M, 'right_arm', 'right_forearm', (4.9, 9, 0), RH, (1, -.2, .8)); limb(M, 'left_arm', 'left_forearm', (-4.9, 9, 0), LH, (-.6, -1, .3)); feet(M, 2, 2, lambda s: (2.75 * s, 2, -.5 * s), 8)
# ---- 頭: 段々に欠けた頭巾、暗い顔に樹脂の筋
OPEN = ['................', '................', '.....######.....', '....########....', '...##########...', '...##########...', '...##########...', '...##########...', '...##########...', '...##########...', '...##########...', '....########....', '....########....', '....########....', '....########....']
def face(q):
    if q.face == 'north' and 18.75 <= q.y:
        i, j = math.floor(8 - q.x * 2), math.floor((26.25 - q.y) * 2)
        if 0 <= j < 15 and 0 <= i < 16 and OPEN[j][i] == '#':
            u = abs(q.x)
            if .75 <= u < 2 and 22.25 <= q.y < 23.25: return glowc(4.9 - .8 * (q.y < 22.75))
            if abs((q.y - 23) - (q.x - .0) * -.9 - .6) < .55 and q.y > 23.2 or .25 < q.x < 1 and 21 <= q.y < 22 or -2 < q.x < -1.4 and q.y < 22: return glowc(3.6 + .8 * rnd(q.i, q.j))
            return ramp(HK, .2 + .9 * rnd(q.i // 2, q.j // 2, 3)) if q.y < 24.5 else VOID
        if noise(q, 3, 6) > .74: return res(0, 0)(q)
    if q.face != 'north' and noise(q, 3.4, 6) > .78: return res(0, 0)(q)
    return ht(.1)(q)
C('head', 'hood', (-3.75, 18.75, -3.5), (3.75, 26.25, 3.75), face); C('head', 'hood_t', (-4, 24.5, -4), (4, 26.5, 4), ht(.4)); S('head', 'hood_f', (2.75, 13.5, -4.5), (4.25, 25, -3.75), torn(ht(.3), 13.5, 3, .5, 2)); S('head', 'hood_s', (3.75, 15.5, -3.75), (4.25, 25, 3.5), torn(ht(0), 15.5, 3, .5, 3)); C('head', 'hood_b', (-4, 14.5, 3.75), (4, 25, 4.25), torn(ht(-.1), 14.5, 3, .5, 4)); C('head', 'chin', (-1.5, 18, -3.6), (1.5, 19.75, -2.5), tone(BK, (1, 2), 2))
# ---- 胴
C('chest', 'chest_box', (-3.5, 14.5, -2.25), (3.5, 19, 2.25), bk(.1)); C('chest', 'ribs', (-2.75, 12, -1.8), (2.75, 14.75, 1.8), bk(-.3)); C('chest', 'plate', (-2.75, 13.25, -3), (2.75, 18.75, -2.4), cut(lambda q: (lambda a, y: None if a > 2.75 - max(0, 15.5 - y) * 1.1 else sun(res(-.7, 0), 0, 16.25, v=4.9)(q))(abs(q.x), q.y) if q.face in ('north', 'south') else None))
C('body', 'waist', (-3, 10.25, -2), (3, 12.75, 2), bk(-.2)); C('body', 'rope_a', (-3.25, 11, -2.3), (3.25, 12, 2.3), wrapp(LR, -.3, 2, .3)); C('body', 'rope_b', (-3.4, 10.25, -2.45), (3.4, 11, 2.45), wrapp(LB, 0, 2, .3), (0, 0, -6), (0, 10.5, 0))
rg = lambda y, a, s, l=0., g=.05: torn(lambda q, p=bk(l): glowc(3 + rnd(q.i, q.j)) if noise(q, 2.5, 8) > 1 - g * 3 else p(q), y, a, .5, s)
C('cloth_front', 'robe_f', (-2.75, 2, -2.9), (2.75, 11.5, -2.4), rg(2, 4, 1, .4)); S('cloth_right', 'robe_r', (.75, 1.5, -2.8), (4, 11.5, -2.3), rg(1.5, 3, 2, .1)); S('cloth_right', 'robe_s', (3.5, 1.25, -2.3), (4, 11.5, 2.75), rg(1.25, 3, 3, .0)); C('cloth_back', 'robe_b', (-3.75, 1.5, 2.4), (3.75, 11.75, 2.9), rg(1.5, 3, 4, .0, .08))
# ---- 腕
for k, (x0, x1, y0, y1, w, l) in enumerate(((2.75, 6.25, 17.5, 20, 2.75, .3), (4.75, 7.5, 16, 18.75, 2.5, 0))): S('right_pauldron', f'pad_{k + 1}', (x0, y0, -w), (x1, y1, w), res(l, .16), (0, 0, -16), (3.75, 18.75, 0))
S('right_pauldron', 'pad_e', (4, 14.5, -2.9), (7.75, 17, 2.9), torn(res(-.4, .05), 14.5, 2, .5, 6), (0, 0, -16), (3.75, 18.75, 0)); S('right_pauldron', 'pad_s', (6.25, 19, -.75), (8.25, 20, .75), res(.5, 0), (0, 0, 24), (6.25, 19, 0))
S('right_arm', 'arm', (3.7, 13.25, -1.4), (6.1, 18, 1.4), sk); S('right_forearm', 'fore', (3.65, 9.75, -1.5), (6.15, 14.25, 1.5), lambda q: gt()(q) if q.j in (2, 3, 6, 7) and q.face not in ('up', 'down') else sk(q)); S('right_forearm', 'hand', (3.75, 7.75, -1.4), (6.05, 10, 1.4), tone(BK, (2, 2), 1.5))
S('right_leg', 'thigh', (.75, 6, -1.4), (3.25, 11.5, 1.4), sk); S('right_shin', 'shin', (.8, 1.75, -1.4), (3.2, 6.75, 1.3), sk); S('right_foot', 'foot', (.6, 0, -2.75), (3.4, 2, 1.5), tone(HK, (2, 2), 1.7))
# ---- 背の蜘蛛の脚: 上は高く大きく、下は小さく外へ
for m, (P, W) in enumerate(((((1.75, 17, 3), (5.25, 32.5, 6), (13, 31, 3.5), (15.75, 22, 1)), (2, 1.75, 1.25)), (((2, 15, 3), (8, 24.5, 5.5), (12.5, 19.5, 3), (13.75, 11.5, 1)), (1.5, 1.5, 1)))):
    b = ['spider_up', 'spider_low'][m]
    for k in range(3):
        for s, n in side2(): bone(f'{n}_{b}_{k + 1}', f'{n}_{b}_{k}' if k else 'chest', fl(np.array(P[k], float) * [s, 1, 1]))
        sseg(M, f'right_{b}_{k + 1}', f'{"ul"[m]}leg_{k + 1}', P[k], P[k + 1], W[k], W[k], res((-.9, 0, .5)[k], (.04, .1, .16)[k]), .2, (0, 0, 1))
        if k: w = round(W[k - 1] + .5) / 2 + .25; c = np.array(P[k]); S(f'right_{b}_{k + 1}', f'{"ul"[m]}knot_{k + 1}', c - w, c + w, res(.6, .3), (0, 0, (-10, -42)[k - 1]), fl(c))
    d = unitv(np.array(P[3]) - P[2]); sseg(M, f'right_{b}_3', f'{"ul"[m]}claw', P[3], np.array(P[3]) + d * 2, .5, .5, lambda q: glowc(4.4), .1); c = (np.array(P[1]) + P[2]) / 2; L = (5, 4)[m]; S(f'right_{b}_2', f'{"ul"[m]}silk', c + [-2, -L, -.25], c + [2, 0, .25], cut(lambda q, L=L: ramp(RS, 4) if q.face in ('north', 'south') and (abs((q.j + .5) / q.h - (1 - (2 * (q.i + .5) / q.w - 1) ** 2) * .55) < .8 / L / 2 + .02 or q.i == q.w // 2 and q.j > q.h * .5 or q.i == 1 and q.j < q.h * .4 + 1) else None))
# ---- 糸巻き: 右手の下、軸は横
H = np.array(RH) + [-.5, -4.75, -1.5]; bone('spool', 'right_forearm', fl(at_world(M, 'right_forearm', H))); upright(M, 'spool'); H = np.array(M.bones['spool']['origin']); bone('reel', 'spool', fl(H)); r = lambda n, a, z, p: C('spool' if n == 'spool_h' else 'reel', n, H + a, H + z, p)
disc = lambda q: ramp(WD_, 2.2 + (rnd(q.i, q.j // 3, q.n) - .5) * 1.2 - (1.2 if min(edge(q)) == 0 else 0)) if q.face in ('east', 'west') else ramp(WD_, 2.6 + .6 * rnd(q.i, q.j))
for s, n in ((1, 'a'), (-1, 'b')): x = 3.25 * s; r(f'disc_{n}1', (min(x, x + s), -2, -3), (max(x, x + s), 2, 3), disc); r(f'disc_{n}2', (min(x, x + s) + .02, -3, -2), (max(x, x + s) - .02, 3, 2), disc); r(f'axle_{n}', (min(x + s, x + 1.75 * s), -.75, -.75), (max(x + s, x + 1.75 * s), .75, .75), tone(BK, (2, 2), 2.4))
def coil_(q): k = q.i if q.face in ('north', 'south', 'up', 'down') else q.j; return ramp(RS, (4.1 if k % 2 else 2.7) + (rnd(k, q.j // 2, q.n) - .5) * .7) if rnd(k, 5) < .82 else glowc(4)
r('coil_a', (-3.25, -1.5, -2.25), (3.25, 1.5, 2.25), coil_); r('coil_b', (-3.25, -2.25, -1.5), (3.25, 2.25, 1.5), coil_); r('spool_h', (-.5, 2, -.5), (.5, 4.5, .5), gt())
# ---- 左手の糸車の木片と、垂れる金の糸。糸巻きへ渡る糸は 2 本の骨
hand = np.array(LH, float); bone('distaff', 'left_forearm', fl(at_world(M, 'left_forearm', hand))); upright(M, 'distaff'); G = np.array(M.bones['distaff']['origin']); C('distaff', 'block', G + [-1.25, .25, -1.25], G + [1.25, 2.25, 1.25], tone(BK, (2, 2), 1.7)); C('distaff', 'block_b', G + [-1.5, .75, -1.5], G + [1.5, 1.5, 1.5], gt())
bone('threads', 'distaff', fl(G + [0, .75, -1.5])); T_ = G + [0, .75, -1.6]
for k, (x, L) in enumerate(((-1, 8), (0, 4.5), (1, 6.5))): C('threads', f'thr_{k + 1}', T_ + [x - .15, -L, -.15], T_ + [x + .15, 0, .15], gt(.3))
C('threads', 'drop_a', T_ + [-1.5, -9, -.5], T_ + [-.5, -8, .5], lambda q: glowc(4.4)); C('threads', 'drop_b', T_ + [-1.25, -9.75, -.25], T_ + [-.75, -9, .25], lambda q: glowc(4))
A0, B0 = np.array(H_ := RH + [-.5, -2.5, -1.6]), hand + [1.25, .75, -1.25]; Mi = (A0 + B0) / 2 + [0, -4.5, -1.5]
for k, (p, q) in enumerate(((A0, Mi), (B0, Mi))): bone(f'line_{k + 1}', 'root', fl(p), euler(basis(Mi - p, (0, 0, 1)))); L = round(float(np.linalg.norm(Mi - p)) * 2) / 2; C(f'line_{k + 1}', f'line_{k + 1}', np.array(p) + [-.2, 0, -.2], np.array(p) + [.2, L, .2], gt(.4))
M.att = (np.array(A0, float), np.array(B0, float), np.array(Mi, float))
# ---- 足元の糸の網
FAN = [(3.25, 0), (6.25, 0), (9.75, 0)]; WL = [[(3, 9), p] for p in FAN] + [[(3 + (x - 3) * k, 9 - 9 * k + (.35 if i % 2 else 0)) for i, x in enumerate((3.25, 4.25, 5.25, 6.4, 7.5, 8.6, 9.75))] for k in (.45, .78)]
def web(q):
    if q.face not in ('north', 'south'): return None
    return ramp(RS, 3.9 + .6 * rnd(q.i, q.j)) if any(near(L, abs(q.x), q.y) < .27 for L in WL) else None
for s, n in side2(): bone(f'{n}_web', 'root', (3 * s, 9, -1.5), (0, 0, 0))
S('right_web', 'web_f', (3, 0, -2), (10, 9, -1.5), cut(web), (8, 24, 0), (3, 9, -1.5)); S('right_web', 'web_b', (3, 0, 1), (9, 9, 1.5), cut(web), (-8, -20, 0), (3, 9, 1.5))
import mist_small as Z; Z.weaver_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'weaver', None))
