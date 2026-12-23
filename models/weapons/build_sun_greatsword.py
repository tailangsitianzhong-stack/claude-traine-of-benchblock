"""陽鉄の大剣。高さ 47 (切っ先 47、柄頭の下のとげ 0)。"""
import math, os
from itemgen import Item, hexc, ramp, rnd
HERE = os.path.dirname(os.path.abspath(__file__))
SU = [hexc(h) for h in ('#4a1006', '#86240f', '#b83616', '#e0451c', '#f58a3e', '#ffe39a')]        # 陽鉄 (暗い色・主な色・明るい色は指定どおり)
LV = [hexc(h) for h in ('#b8330f', '#ec5a16', '#ff9422', '#ffc84a', '#fff3bd')]                   # 溶けた光
AU = [hexc(h) for h in ('#4f2f12', '#875018', '#c07f26', '#eeb040', '#ffdf84')]; BR = [hexc(h) for h in ('#170f0b', '#2a1c14', '#3f2b1e', '#5a4130')]
M = Item('sun_greatsword', tex=64, oy=-15.5)
n_ = lambda q, k=0: rnd(q.i, q.j, q.n, k) - .5
patch = lambda q, k=0: rnd(math.floor(q.x * 1.3 + 40), math.floor(q.y * .9 + 40), k) - .5         # 大きめのむら
front = lambda q: q.face == 'north'
side = lambda q: dict(up=.6, down=-1.0, west=-.4).get(q.face, 0)

def iron(q, v=2.55): return ramp(SU, v + patch(q) * .8 + n_(q) * .35 + side(q))
def panel(q):                                                                                    # 刃の平: 外側に溝、内側に金の線、下半分に太陽と雷文の紋様
    x, y = abs(q.x), q.y; v = 2.55 + patch(q, 1) * .7 + n_(q) * .3
    if not front(q): return ramp(SU, 1.9 + side(q))
    g = False; d = lambda cx, cy: (math.hypot(x - cx, y - cy), math.degrees(math.atan2(y - cy, x - cx)))
    if 22 < y < 30.4 and abs(x - 1.62) < .13: g = True
    for cx, cy, sgn in ((2.72, 30.9, -1), (1.62, 24.9, 1)):
        r, a = d(cx, cy)
        if (x - cx) * sgn > -.1: g |= abs(r - .72) < .15 or .85 < r < 1.35 and abs((a + 15) % 30 - 15) * r < 7.5 and rnd(round(a / 30)) >= 0
    if 26.6 < y < 28.8 and 1.62 < x < 2.4: g |= abs(y - 28.6) < .13 or abs(x - 2.3) < .13 and y > 27.7 or abs(y - 27.8) < .13 and x > 1.95 or abs(y - 26.9) < .13 or abs(x - 2.3) < .13 and y < 27.3
    if g: return ramp(AU, 3.3 + n_(q, 5) * .8)
    if x > 2.72: v = 1.1
    elif x < 1.12 and not 33.6 < y < 38.2: v = 3.9
    if y > 39 and rnd(math.floor(x * 2 + y * 1.3), math.floor(y * 1.7), 8) > .86: v -= 1.1
    return ramp(SU, v)
def edge(q):                                                                                     # 刃先: 上ほど赤熱して明るい
    h = min(1, max(0, (q.y - 27) / 9)) - .35 * min(1, max(0, (q.y - 42) / 4)); v = 2.7 + 1.15 * h + patch(q, 2) * .8 + n_(q) * .3
    if front(q): v += .5 if q.lx * (-1 if q.x < 0 else 1) > q.sx / 2 - .5 else -.35
    return ramp(SU, v + side(q) * .6)
def lava(q): return ramp(LV, 2.4 + patch(q, 3) * 2.2 + n_(q) * .9)
def orb(q): return ramp(LV, 4.3 - 1.25 * math.hypot(q.x, q.y - 35.9) ** 1.3 + n_(q) * .9) if front(q) else ramp(LV, 2.2 + n_(q))
def gem(q): return ramp(LV, 4.4 - 2.1 * math.hypot(q.x, q.y - 18.6) + n_(q) * .8) if front(q) else ramp(LV, 1.4)
def gold(q):
    v = 2.6 + n_(q) * .7 + side(q)
    if front(q) and min(q.w, q.h) >= 2: v += .7 if q.j == 0 or q.i == q.w - 1 else -.6 if q.j == q.h - 1 or q.i == 0 else 0
    return ramp(AU, v)
def goldlite(q): return ramp(AU, 3.15 + n_(q) * .8 + side(q))
def ray(q):                                                                                      # 光芒: 根元の芯が赤熱し、先は金
    r = math.hypot(q.x, q.y - 18.6); return ramp(LV, 1.7 + (r - 4) * .3 + n_(q) * .7) if front(q) and abs(q.lx) < q.sx * .26 and r < 6.3 else ramp(AU, 3.0 + (r - 5) * .25 + n_(q) * .6 + side(q) * .7)
def ember(q): return ramp(LV, 1.75 + n_(q) * 1.1 + side(q) * .6)
def wheel(q):                                                                                    # 輪: 外と内の縁が明るく、ところどころ金の目盛り
    if front(q) and '_tick' in q.name or front(q) and int(q.name.split('_')[1]) % 2 and q.i == q.w // 2 and q.j < 2 and q.name.startswith('wheel'): return ramp(AU, 3.2 + n_(q) * .5)
    return ramp(SU, 2.5 + (.8 if front(q) and q.j == 0 else -.9 if front(q) and q.j == q.h - 1 else 0) + n_(q) * .8 + side(q))
def leather(q): return ramp(BR, (1.9 if (math.floor(q.lx * 2 + 9) + math.floor(q.y * 2)) % 4 else .6) + n_(q) * .7 + side(q) * .5)
def dark(q): return ramp(SU, .9 + n_(q) * .8)

def B(name, x0, x1, y0, y1, d, paint, **kw): return M.box(name, (-(x0 + x1) / 2, (y0 + y1) / 2, 0), (x1 - x0, y1 - y0, d), paint, mirror=True, **kw)
# ---- 刃。中央は切っ先まで割れていて、割れ目の両側が溶けている
M.group = 'blade'
B('panel_low', .95, 2.98, 21.6, 33.95, 1.6, panel, D=4); B('panel_side', 2.1, 2.98, 33.95, 37.85, 1.56, panel, D=4); B('panel_up', .95, 2.98, 37.85, 41.6, 1.6, panel, D=4)
for k, (y0, y1, x0) in enumerate([(21.6, 24.3, .32), (24.3, 26.0, .2), (26.0, 28.6, .38), (28.6, 30.2, .22), (30.2, 32.0, .36), (32.0, 34.2, .28), (38.0, 39.7, .36), (39.7, 41.4, .22)]): B(f'melt_{k}', x0, 1.0, y0, y1, 1.24, lava, light=15)
for k, (y0, y1, x1) in enumerate([(25.4, 28.05, 3.72), (28.35, 29.5, 3.62), (29.8, 31.25, 3.74), (31.6, 34.8, 3.84), (35.05, 36.9, 3.8), (37.2, 41.5, 3.78)]): B(f'edge_{k}', 2.9, x1, y0, y1, .95, edge)
M.seg('flare_up', (-3.42, 25.9), (-4.0, 24.2), .9, 1.05, edge, mirror=True); M.seg('flare_low', (-4.0, 24.65), (-2.55, 21.9), .95, 1.05, edge, mirror=True); B('flare_fill', 2.8, 3.7, 23.3, 25.8, .9, iron)
# 切っ先: 左右それぞれ、内側が垂直で外側が斜めの三角
M.group = 'tip'; a, b = (-3.78, 41.3), (-.36, 47.0); u = [(q - p) / math.dist(a, b) for p, q in zip(a, b)]; nx, ny = u[1], -u[0]
g = lambda t, w: (a[0] + u[0] * t + nx * w, a[1] + u[1] * t + ny * w)
M.seg('tip_edge_a', g(-.2, .42), g(2.2, .42), .84, .95, edge, mirror=True); M.seg('tip_edge_b', g(2.55, .42), g(5.2, .42), .84, .95, edge, mirror=True); M.seg('tip_edge_c', g(5.1, .2), g(6.0, .2), .4, .85, edge, mirror=True)
M.seg('tip_in', g(.1, 1.2), g(3.8, 1.2), .95, 1.45, panel, mirror=True); B('tip_a', .95, 2.6, 41.5, 42.5, 1.4, iron); B('tip_b', .36, 1.5, 41.3, 43.9, 1.5, iron); B('tip_c', .36, 1.05, 43.8, 45.3, 1.2, iron); B('tip_d', .36, .72, 45.2, 46.0, 1.1, iron); B('tip_point', .36, .62, 45.7, 46.75, .7, edge)
# ---- 刃の中の太陽
M.group = 'sun'; C = (0, 35.9)
M.ring('sunrim', C, 2.95, 2.4, 12, 2.0, wheel, variants=2); M.ring('sunmelt', C, 2.42, 1.85, 8, 1.7, lava, start=0, light=15)
M.box('orb_a', (*C, 0), (2.7, 1.4, 1.7), orb, light=15); M.box('orb_b', (*C, 0), (1.4, 2.7, 1.8), orb, light=15); M.box('orb_c', (*C, 0), (2.1, 2.1, 2.3), orb, light=15); M.box('orb_d', (*C, 0), (1.2, 1.2, 2.8), orb, light=15)
P = lambda c, deg, r: (c[0] - math.cos(math.radians(deg)) * r, c[1] + math.sin(math.radians(deg)) * r)       # deg: 左向きの水平から上へ
M.spike('sunray_main', P(C, 0, 2.8), P(C, 0, 5.2), 1.0, 1.7, goldlite, tip=.3, mirror=True)
for k, (deg, r) in enumerate([(62, 4.4), (36, 4.2), (-36, 4.2), (-62, 4.4)]): M.nib(f'sunray_{k}', P(C, deg, 2.8), P(C, deg, r), .55, 2.0, goldlite, mirror=True)
# ---- 鍔の日輪
M.group = 'guard'; C = (0, 18.6)
M.box('spine', (0, 18.4, 0), (1.9, 8.4, 1.1), dark); M.ring('wheel', C, 4.1, 3.05, 12, 2.3, wheel, variants=2)
for k, deg in enumerate((45, 0, -45)): M.seg(f'spoke_{k}', P(C, deg, 1.6), P(C, deg, 3.75), .6, 2.7, goldlite, mirror=True); M.seg(f'spokebase_{k}', P(C, deg, 1.6), P(C, deg, 2.5), .95, 2.5, gold, mirror=True)
M.box('spoke_up', (0, 21.4, 0), (.75, 2.6, 2.8), gold); M.spike('arrow_up', (0, 22.3), (0, 24.6), 1.7, 2.6, goldlite, tip=.35)
M.box('spoke_down', (0, 15.9, 0), (.75, 2.6, 2.8), gold); M.spike('arrow_down', (0, 15.3), (0, 13.3), 1.5, 2.85, goldlite, tip=.35)
M.ring('hub', C, 1.85, 1.2, 8, 3.3, gold, start=22.5, variants=2); M.box('gem_a', (*C, 0), (2.1, 2.1, 2.9), gem, light=15); M.box('gem_b', (*C, 0), (2.1, 2.1, 2.8), gem, rot=45, light=15); M.box('gem_c', (*C, 0), (1.1, 1.1, 3.5), gem, light=15)
for k, (deg, r) in enumerate([(0, 7.95), (38, 7.4), (-38, 7.4), (19, 6.2), (-19, 6.2)]):
    big = r > 7; M.seg(f'ray_{k}_a', P(C, deg, 3.9), P(C, deg, 5.7 if big else 5.0), 1.15 if big else .8, 1.2, ray, mirror=True, light=8); M.seg(f'ray_{k}_b', P(C, deg, 5.5 if big else 4.9), P(C, deg, 6.8 if big else 5.6), .75 if big else .5, 1.0, ray, mirror=True, light=8); M.seg(f'ray_{k}_c', P(C, deg, 6.6 if big else 5.5), P(C, deg, r), .4 if big else .28, .8, ray, mirror=True, light=8)
# ---- 柄: 弓形の護拳と握り
M.group = 'grip'; A = (0, 11.0); V = lambda c, phi, r: (c[0] - math.sin(math.radians(phi)) * r, c[1] + math.cos(math.radians(phi)) * r)      # phi: 真上から左回り
for k, phi in enumerate((25, 44, 63, 82)): M.seg(f'arc_{k}', V(A, phi - 10.5, 3.2), V(A, phi + 10.5, 3.2), .85, 1.3 + .06 * (k % 2), gold, mirror=True)
M.box('arc_end', (-3.2, 10.65, 0), (.95, .7, 1.4), goldlite, mirror=True)
for k, (phi, r) in enumerate(((44, 4.9), (74, 4.9))): M.nib(f'thorn_{k}', V(A, phi, 3.5), V(A, phi, r), .75, 1.0, goldlite, mirror=True)
M.box('handle', (0, 9.6, 0), (1.75, 7.0, 1.6), leather)
for k in range(5): M.box(f'strap_{k}', (0, 12.05 - 1.25 * k, 0), (2.05, .32, 1.86), goldlite, rot=-20)
M.box('collar_top', (0, 13.2, 0), (2.3, .9, 2.1), gold); M.box('collar_low', (0, 6.0, 0), (2.3, .95, 2.1), gold); M.box('collar_neck', (0, 5.1, 0), (1.3, 1.1, 1.75), goldlite)
# ---- 柄頭の日輪
M.group = 'pommel'; C = (0, 3.35)
M.ring('pring', C, 2.1, 1.25, 8, 1.9, wheel, start=22.5, variants=2); M.ring('pmelt', C, 1.3, .95, 8, 1.6, lava, start=22.5, light=15)
for k, (phi, r) in enumerate(((42, 3.05), (90, 3.15), (138, 3.05))): M.nib(f'pthorn_{k}', V(C, phi, 1.9), V(C, phi, r), .8, 1.1, ember, mirror=True, light=8)
M.nib('pthorn_low', (0, 1.4), (0, 0), .9, 1.1, ember, light=8)
M.displays(y=11.2, tp=.88, fp=.44, ground=.45, fixed=.6)                                           # 握りは右手の中心 (左手はその 4.3 下)。3人称の大きさは動きのひな形 (前へ 33、後ろへ 9) に合わせた
if __name__ == '__main__': M.save(f'{HERE}/sun_greatsword')
