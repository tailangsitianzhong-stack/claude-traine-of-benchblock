"""雷晶の剣。高さ 46 (y は剣の先端 46、柄の結晶の先 0)。"""
import math, os
from itemgen import Item, hexc, ramp, rnd
HERE = os.path.dirname(os.path.abspath(__file__))
CR = [hexc(h) for h in ('#122a66', '#2a62b8', '#4fa8ff', '#8fd2ff', '#c4edff', '#f2fdff')]        # 雷晶 (暗い色・主な色・明るい色は指定どおり)
AU = [hexc(h) for h in ('#4a2c14', '#7d5122', '#b07c34', '#d9a850', '#f6dc92')]                   # 金
LE = [hexc(h) for h in ('#25140d', '#43281a', '#6b4427')]; NV = [hexc(h) for h in ('#0e1222', '#1a2140', '#2b3560', '#44527f')]
M = Item('thunder_sword', oy=-15)

def facet(q, k): return rnd(math.floor(q.ly / 1.6 + (q.lx if q.face in ('north', 'south') else 0) * .8 + 50), q.n, k) - .5      # 結晶の面 (斜めの帯)
def edge(q):                                                                                     # 刃: 外側の縁が明るく、内へ向かって青い
    if q.face in ('up', 'down'): return ramp(CR, 3.6)
    if q.face in ('east', 'west'): return ramp(CR, 4.1 + facet(q, 1) * .8)
    e = q.sx / 2 - abs(q.lx); return ramp(CR, (3.9 if e < .5 else 2.0) + facet(q, 2) * .9)
def mid(q):
    if q.face in ('up', 'down', 'east', 'west'): return ramp(CR, 2.1 + facet(q, 3) * .5)
    e = q.sx / 2 - abs(q.lx); return ramp(CR, (2.7 if e < .5 else 3.45) + (.35 if q.lx > 0 else 0) + facet(q, 4) * .9)
def core(q): return ramp(CR, 5 if rnd(q.j // 2, q.n) > .25 else 4.5)
def shard(q):
    v = 3.2 + facet(q, 5) * 1.6 + (.9 if q.lx < -q.sx * .2 else -.7 if q.lx > q.sx * .2 else 0)
    return ramp(CR, v - (.8 if q.face in ('east', 'west', 'down') else 0))
def gem(q):
    if q.face not in ('north', 'south'): return ramp(CR, 1.6)
    return ramp(CR, 3.2 + (.9 if q.lx + q.ly > .35 else -.7 if q.lx + q.ly < -.5 else .2) + (rnd(q.i, q.j, q.n) - .5) * .8)
def gold(q):
    v = 2.6 + (rnd(q.i, q.j, q.n) - .5) * .8
    if q.face in ('north', 'south'):
        if min(q.w, q.h) >= 2: v += .7 if q.j == 0 or q.i == (q.w - 1 if q.face == 'north' else 0) else -.7 if q.j == q.h - 1 or q.i == (0 if q.face == 'north' else q.w - 1) else 0
    else: v += {'up': .8, 'down': -1.2}.get(q.face, -.5)
    return ramp(AU, v)
def goldgroove(q):                                                                               # 中央に溝のある金具
    return ramp(AU, .7) if q.face in ('north', 'south') and abs(q.lx) < .26 and 0 < q.j < q.h - 1 and q.j > 1 else gold(q)
def goldlite(q): return ramp(AU, 3.4 + (rnd(q.i, q.j, q.n) - .5) * .7 - (1 if q.face in ('down', 'east', 'west') else 0))
def leather(q): return ramp(LE, 1.1 + (rnd(q.i, q.j, q.n) - .5) * 1.2 + (.3 if q.face == 'up' else 0))
def navy(q): return ramp(NV, 1.2 + (rnd(math.floor(q.y * 1.1 + q.lx * .6 + 40), q.n) - .5) * 1.5 + (rnd(q.i, q.j, q.n) - .5) * .5 + (.5 if q.face in ('north', 'south') and abs(q.lx) < .5 else 0))
def hollow(q): return ramp(NV, .3 + .6 * rnd(q.i, q.j, 3))

# ---- 刃: 稲妻の折れ線。折れ目の外の角がぴったり出る長さに伸ばし、厚みを交互に変えて面の重なりを避ける
M.group = 'blade'
P = [(-1.05, 15.9), (.95, 21.6), (-1.2, 23.9), (.75, 27.4), (-.9, 29.8), (1.0, 33.1), (-.95, 35.4), (.3, 38.6)]
ang = [math.atan2(b[0] - a[0], b[1] - a[1]) for a, b in zip(P, P[1:])]
for i, (a, b) in enumerate(zip(P, P[1:])):
    t = [abs(math.tan((ang[i] - ang[j]) / 2)) if 0 <= j < len(ang) else 0 for j in (i - 1, i + 1)]; s = .1 * (i % 2)
    for nm, w, d, pt, e in (('edge', 4.3, .9, edge, 0), ('mid', 2.7, 1.6, mid, .1), ('core', .9, 2.1, core, .2)): M.seg(f'blade_{nm}_{i}', a, b, w, d + s, pt, ext=[(-.95 if nm == 'edge' and i == 0 and n == 0 else w / 2 * k + e * (k == 0)) for n, k in enumerate(t)], light=15 if nm == 'core' else 12)
# 刃の途中のとげ
for k, (p, q) in enumerate([((-1.7, 27.6), (-4.4, 31.6)), ((1.75, 25.2), (4.2, 29.7))]): M.spike(f'barb_{k}', p, q, 2.2, .8, shard, light=12)
# ---- 切っ先
M.group = 'tip'; rim = lambda q: ramp(CR, 4.2 + facet(q, 6))
M.point('tip', (0, 46), 18.5, [(0, .75, .95, 9.6, 0, rim, 12), (.75, 1.5, 2.1, 8.8, .15, shard, 12), (1.5, 2.3, 3.6, 7.9, .3, shard, 12)], .9)
M.box('tip_mid', (0, 40.1, 0), (1.7, 5.4, 1.62), mid, light=12); M.box('tip_ridge', (0, 41.0, 0), (.8, 8.0, 2.06), core, light=15); M.box('tip_point', (0, 45.0, 0), (.5, 1.3, .8), core, light=15)
# ---- 鍔
M.group = 'guard'; C = (0, 15.1)
M.point('crest', (0, 22), 19, [(0, .75, .8, 5.6, 0, gold, 0), (.75, 1.5, 2.2, 5.2, .15, gold, 0)], 2.5); M.box('crest_tip', (0, 21.3, 0), (.5, .9, 2.2), goldlite); M.box('crest_mid', (0, 18.6, 0), (.7, 3.0, 2.84), goldlite)
M.box('hub_back', (*C, 0), (3.6, 3.6, 2.0), hollow, rot=45)
for k, a in enumerate((45, 135, 225, 315)):                                                      # 菱形の枠
    r = math.radians(a); o = (C[0] - math.sin(r) * 1.75, C[1] + math.cos(r) * 1.75); M.box(f'frame_{k}', (*o, 0), (4.4 if k % 2 == 0 else 2.6, .9, 3.0), gold, rot=a)
M.box('gem_body', (*C, 0), (1.7, 1.7, 2.7), gem, light=15); M.box('gem_top', (0, C[1] + .85, 0), (1.2, 1.2, 2.5), gem, rot=45, light=15); M.box('gem_bottom', (0, C[1] - .85, 0), (1.2, 1.2, 2.5), gem, rot=45, light=15)
M.seg('prong', (-1.6, 16.7), (-3.4, 18.6), 1.2, 1.9, goldgroove, mirror=True)                    # 斜め上の短い角
M.seg('arm', (-2.2, 15.3), (-5.3, 16.3), 1.15, 1.3, leather, mirror=True)
for k, t in enumerate((.36, .52, .68)): c = (-2.2 - 3.4 * t, 15.3 + 1.1 * t); M.box(f'ring_{k}', (*c, 0), (.36, 1.65, 1.75), goldlite, rot=-17.9, mirror=True)
M.seg('rail', (-1.9, 14.1), (-6.3, 15.5), .75, 1.6, gold, mirror=True)
M.box('wing_pole', (-6.35, 16.9, 0), (.8, 3.6, 1.1), gold, mirror=True)                           # 上向きの矢じり
M.box('wing_pole_top', (-6.5, 19.1, 0), (.5, .9, .9), goldlite, mirror=True)
M.seg('wing_blade', (-4.75, 16.9), (-6.35, 19.2), .8, 1.0, gold, mirror=True); M.box('wing_fill', (-5.65, 17.1, 0), (.8, 2.4, .9), gold, mirror=True)
M.spike('wing_barb', (-5.6, 15.6), (-5.0, 13.0), 1.4, 1.2, gold, mirror=True)
M.seg('bolt_a', (-1.9, 14.0), (-3.75, 12.75), 1.0, 1.4, goldgroove, ext=(0, .2), mirror=True)     # 斜め下の稲妻
M.seg('bolt_b', (-3.75, 12.75), (-3.0, 12.0), .8, 1.25, gold, ext=(.2, .25), mirror=True)
M.spike('bolt_c', (-2.7, 12.5), (-5.0, 9.9), 1.25, 1.15, gold, mirror=True)
# ---- 握り
M.group = 'grip'
M.box('collar', (0, 12.3, 0), (2.8, 1.2, 2.5), gold); M.box('handle', (0, 9.2, 0), (2.0, 5.4, 1.8), navy)
for k, y in enumerate((10.7, 7.9)):
    for a in (28, -28): M.box(f'strap_{k}{"ab"[a < 0]}', (0, y, 0), (2.42, .36, 2.06 + .06 * (a < 0)), goldlite, rot=a)
# ---- 柄頭
M.group = 'pommel'
M.box('pommel', (0, 5.95, 0), (3.0, 1.3, 2.7), gold); M.box('pommel_low', (0, 5.05, 0), (1.9, .7, 2.0), gold); M.box('pommel_point', (0, 4.4, 0), (1.0, .8, 1.95), gold)
M.spike('shard_main', (0, 5.0), (0, 0), 2.3, 1.5, shard, light=12)
M.spike('shard_side', (-.75, 5.4), (-1.75, 1.9), 1.7, 1.15, shard, light=12, mirror=True)

# ---- 持ち方。握りの中心 (y 9.2) が手の中に来る移動量を計算して入れる
def rot(x, y, z):
    import numpy as np; f = lambda a: (math.cos(math.radians(a)), math.sin(math.radians(a))); (a, b), (c, d), (e, g) = f(x), f(y), f(z)
    return np.array([[1, 0, 0], [0, a, -b], [0, b, a]]) @ np.array([[c, 0, d], [0, 1, 0], [-d, 0, c]]) @ np.array([[e, -g, 0], [g, e, 0], [0, 0, 1]])
def hold(r, s, hand, y=9.2): v = rot(*r) @ [0, (y + M.oy - 8) * s, 0]; return dict(rotation=list(r), translation=[round(float(a - b), 2) for a, b in zip(hand, v)], scale=[s] * 3)
def fit(r, half=7.6):
    """持ち物欄の枠 (中心から half) いっぱいに収まる拡大率と移動量"""
    P = (M.corners().reshape(-1, 3) - 8) @ rot(*r).T; a, b = P.min(0)[:2], P.max(0)[:2]; s = round(2 * half / max(b - a) - .005, 2); return dict(rotation=list(r), translation=[round(float(v), 2) for v in -(a + b) / 2 * s] + [0], scale=[s] * 3)
tp, fp = hold((0, -90, 10), .56, (0, -1.3, 1.4)), hold((0, -62, 18), .38, (.6, -.6, -.35))       # 左手はゲームが左右を反転するので同じ値
M.display = dict(thirdperson_righthand=tp, thirdperson_lefthand=tp, firstperson_righthand=fp, firstperson_lefthand=fp, gui=fit((12, -22, -45)),
                 ground=dict(rotation=[0, 0, -45], translation=[0, 3, 0], scale=[.4] * 3), fixed=dict(rotation=[0, 180, -45], translation=[0, 0, 0], scale=[.6] * 3), on_shelf=dict(rotation=[0, 180, -45], translation=[0, 0, 0], scale=[.45] * 3))
if __name__ == '__main__': M.save(f'{HERE}/thunder_sword')
