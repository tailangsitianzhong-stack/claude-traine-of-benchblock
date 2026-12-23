"""虹晶の大槌。高さ 40 (石突の先 0、頭の上の結晶の先 40)。柄は +Y、打つ面は -X、うしろの結晶は +X。
寸法は元の絵を 55.8 度起こした画面 (柄が縦、打つ面が左) から写す: I(px, py)。表と裏は同じ形 (部品を頭ごと貫いて両面に出す)。"""
import math, os
from itemgen import Item, hexc, ramp, rnd
HERE = os.path.dirname(os.path.abspath(__file__)); R_ = lambda *h: [hexc(x) for x in h]
IC = R_('#1c2f86', '#2b5fc6', '#3a97e2', '#66cbf3', '#a9effc', '#effeff')                          # 打つ面の水晶
VI = R_('#2e1566', '#5427a4', '#8040d0', '#ac66ea', '#d79bfa', '#fbe6ff')                          # 紫の水晶
MX = R_('#2b2a80', '#3f55c0', '#6a5fd8', '#5fb4ee', '#a8e6fb', '#f0fcff')                          # 頭の芯 (青と紫がまざる)
IR = R_('#121117', '#25242c', '#3a383f', '#545157', '#746e6c', '#9a918b')                          # 鉄の帯
GO = R_('#3d230d', '#74461a', '#ab742b', '#d9a043', '#f6d07a', '#fff0b8')                          # 金具
WO = R_('#1d110c', '#33201a', '#4c3122', '#68452b', '#866038')                                     # 木
GV = R_('#6a2fd0', '#a45cf0', '#d79cff', '#f7e2ff'); GC = R_('#2f8fe6', '#5fd0ff', '#b4f4ff', '#ffffff')         # 光る線
class Hammer(Item):
    def box(self, name, c, size, paint, **k):
        if 'thru' not in k and size[2] > 9 and max(size[:2]) < 7 and not name.startswith(('ice', 'core', 'band', 'mid')): k['thru'] = 'z'
        if name.startswith(('ice_a', 'ice_b_', 'ice_c', 'ice_d', 'ice_back', 'core', 'band', 'mid', 'bed')) or name == 'ice_b': k['thru'] = 'ends'
        return super().box(name, c, size, paint, **k)
    def settle(self): a = self.cubes; self.cubes = [c for c in a if c['axis'] == 'z']; super().settle(); self.cubes = a
M = Hammer('prism_hammer', tex=128, oy=-12.5, D=3); U = 40 / 977; I = lambda px, py: ((px - 662) * U, (1320 - py) * U); CY = 31.1; S2 = math.sqrt(2)
n_ = lambda q, k=0: rnd(q.i, q.j, q.n, k) - .5
side = lambda q: dict(up=.7, down=-.8, west=-.25, east=-.25).get(q.face, 0)
edge = lambda q: q.i in (0, q.w - 1) or q.j in (0, q.h - 1)
lit = lambda q: (.8 if q.j == 0 else -.7 if q.j == q.h - 1 else .5 if q.i == 0 else -.4 if q.i == q.w - 1 else 0)
def uv(q): return {'north': (q.x, q.y), 'south': (q.x, q.y), 'up': (q.x, q.lz + 40), 'down': (q.x, q.lz + 70)}.get(q.face, (q.lz + 20, q.y))
# ---- 塗り
def facet(q):                                                                                     # 斜めの線で区切った切子の面。面ごとに明るさが変わる
    u, v = uv(q); a, b, c = math.floor((u * .82 + v * .57) / 3.4 + .3), math.floor((u * .5 - v * .87) / 2.9 + .55), math.floor((u + v * .12) / 4.3 + .4); return (rnd(a + 50, b + 50, 3) - .5) * 1.7 + (rnd(c + 50, a + 50, 5) - .5) * 1.1
def ice(v0, rim=True):
    def f(q):
        u, v = uv(q); k = facet(q); h = (v - CY) / 12 if q.face in ('north', 'south', 'east', 'west') else 0
        if rim and edge(q): return ramp(IC, 4.35 + n_(q) * .9)
        if rim and (q.i == 1 or q.j == 1) and rnd(q.i, q.j, q.n, 4) > .45: return ramp(IC, 3.9)
        if k < -.5 and h < .22: return ramp(VI, 2.2 + k * .5 + n_(q) * .5 + side(q) * .3)         # 奥に透ける紫
        return ramp(IC, v0 + k * 1.75 + h * 1.6 + n_(q) * .35 + side(q) * .5)
    return f
def core(q):
    if q.face in ('north', 'south') and (q.j == 0 or q.j == q.h - 1): return ramp(MX, 3.7 + n_(q))
    k = rnd(math.floor(q.x * 1.6 + 60), math.floor(uv(q)[1] * .8 + 60), 2); return ramp(MX, 1.0 + 1.9 * k + n_(q) * .7 + side(q))
def corelit(q): return ramp(MX, (3.6 if rnd(math.floor(q.x * 1.3 + 60), 7) > .35 else 2.6) + n_(q) * .9)
def vio(v0=2.4):                                                                                  # 先へ明るい紫の水晶。縁は白く光る
    def f(q):
        t = min(1, max(0, (q.x - 6) / 6)) if q.y > 20 else min(1, max(0, (5 - q.y) / 5)); p = rnd(math.floor((q.lx + 9) * 1.7), math.floor((q.ly + 9) * 1.5), q.n) - .5
        v = v0 + .9 * t + p * 1.5 + n_(q) * .5 + side(q) * .6
        if q.i == 0 and q.w > 2: v += 1.5
        elif q.i == q.w - 1 and q.w > 2: v -= .7
        return ramp(VI, v)
    return f
def tipv(q): return ramp(VI, (4.7 if edge(q) else 3.1) + n_(q) * .8 + side(q) * .4)
def cyc(q): return ramp(IC, (4.5 if q.i == 0 else 2.2) + n_(q) * 1.2 + min(1, max(0, (4 - q.y) / 4)) * 1.2 + side(q) * .6)
def cyt(q): return ramp(IC, (4.8 if edge(q) else 3.6) + n_(q) * .7)
def iron(q): return ramp(IR, 2.85 + n_(q) * .8 + (rnd(math.floor(q.lx * 1.2 + 30), math.floor(q.ly * 1.2 + 30), q.n, 6) - .5) * 1.1 + side(q) * .6 + lit(q))
def ironl(q): return ramp(IR, 3.6 + n_(q) * .8 + (rnd(math.floor(q.lx * 1.2 + 30), math.floor(q.lz * 1.2 + 30), q.n, 6) - .5) * 1.1 + lit(q) * .6)
GL = ('11110', '10000', '10110', '00010', '11010', '10010', '10111', '00000'), ('01101', '01001', '11011', '00010', '10110', '10000', '11101', '00000')
def band(q):                                                                                      # 帯: へこんだ枠の中に金の刻み
    if q.face in ('east', 'west'): return iron(q)
    v = (q.y - CY) if q.face in ('north', 'south') else q.lz; a = (abs(v) - 1.55) * 4; b = q.i; w = q.w
    if a < 0 or b in (0, w - 1) or a >= 8.6: return iron(q)
    if b in (1, w - 2) or a < 1 or a >= 7.6: return ramp(IR, .5 + n_(q) * .5)
    g = GL[int(v > 0)]; r = g[min(7, int(a - 1))]; return ramp(GO, 2.5 + n_(q)) if r[min(4, b - 2)] == '1' else ramp(IR, .9 + n_(q) * .5)
def gold(q): return ramp(GO, 2.45 + n_(q) * .8 + side(q) * .7 + lit(q))
def goldin(q): return ramp(GO, 1.35 + n_(q) * .7 + side(q) * .4)
def gem(q):                                                                                       # 左上が水色、右下が紫の宝石
    a = q.i / max(1, q.w - 1) + q.j / max(1, q.h - 1); return ramp(GC, 3 - a * 1.6 + n_(q) * .4) if a < .95 else ramp(GV, 2.6 - (a - 1) * 2.2 + n_(q) * .5)
def gemd(q): return ramp(GC, .6 + n_(q)) if (q.i + q.j) % 2 else ramp(GV, .4 + n_(q))
def gv(q): return ramp(GV, 1.6 + n_(q) * 1.4)
def gc(q): return ramp(GC, 1.7 + n_(q) * 1.4)
def wood(q):
    c = rnd(q.i, q.n % 2, 11); return ramp(WO, 1.2 + 2.2 * c + (rnd(q.i, q.j // 5, 3) - .5) * 1.3 + n_(q) * .4 + side(q) * .3)
def cordc(q): return ramp(IC, (3.5 if q.j % 2 else 2.4) + n_(q) * .8)
def cordv(q): return ramp(VI, (3.7 if q.j % 2 else 2.6) + n_(q) * .8)
# ---- 部品の置き方
def octx(name, x0, x1, W, c, p, pd=None, **k):                                                    # 角を落とした四角柱 (X 方向)。中心は頭の芯
    m = ((x0 + x1) / 2, CY, 0); L = x1 - x0; M.box(name + '_a', m, (L, W, W - 2 * c), p, **k); M.box(name + '_b', m, (L - .05, W - 2 * c, W), p, **k)
    a = M.box(name + '_c', m, (L - .1, S2 * (W - c), c * S2), pd or p, rot=45, axis='x', **k); M.box(name + '_d', m, (L - .1, S2 * (W - c), c * S2), pd or p, rot=-45, axis='x', like=a, **k)
def octy(name, y0, y1, W, c, p, pd=None, **k):
    m = (0, (y0 + y1) / 2, 0); L = y1 - y0; M.box(name + '_a', m, (W, L, W - 2 * c), p, **k); M.box(name + '_b', m, (W - 2 * c, L - .05, W), p, **k)
    a = M.box(name + '_c', m, (S2 * (W - c), L - .1, c * S2), pd or p, rot=45, axis='y', **k); M.box(name + '_d', m, (S2 * (W - c), L - .1, c * S2), pd or p, rot=-45, axis='y', like=a, **k)
def segx(name, p, q, w, t, paint, **k):                                                           # (z, y) の p から q へ。x 軸で回す角材
    (z0, y0), (z1, y1) = p, q; return M.box(name, (k.pop('x', 0), (y0 + y1) / 2, (z0 + z1) / 2), (w, math.hypot(z1 - z0, y1 - y0) + .3, t), paint, rot=(math.degrees(math.atan2(z1 - z0, y1 - y0)) + 180) % 360 - 180, axis='x', **k)
def shard(name, p, ang, L, w, z=0, shaft=None, tip=None, light=9, like=(None, None, None)):                                # 結晶1本: 胴・とがった先・稜線。ang は +X から上へ測った向き
    a = math.radians(ang); u = (math.cos(a), math.sin(a)); at = lambda t: (p[0] + u[0] * t, p[1] + u[1] * t); s = L - w * .5; shaft, tip = shaft or vio(), tip or tipv
    return (M.seg(name, p, at(s), w, w * .86, shaft, z=z, light=light, like=like[0]), M.box(name + '_t', (*at(s), z), (w / S2, w / S2, w * .74), tip, rot=(ang - 45 + 180) % 360 - 180, light=light + 3, like=like[1]), M.seg(name + '_r', at(.3), at(L - w * .3), w * .46, w * 1.04, shaft, z=z, light=light, like=like[2]))
def shardz(name, p, ang, L, w, light=9):                                                          # 奥行き方向へ傾く結晶。p は (x, y, z)、ang は +X から -Z 側へ
    r = math.radians(ang); at = lambda t: (p[0] + math.cos(r) * t, p[1], p[2] - math.sin(r) * t); s = L - w * .5
    M.box(name, at(s / 2), (s, w * .9, w), vio(), rot=ang, axis='y', light=light); M.box(name + '_t', at(s), (w / S2, w * .78, w / S2), tipv, rot=(ang + 45 + 180) % 360 - 180, axis='y', light=light + 3); M.box(name + '_r', at(L / 2), (L - w * .3, w * 1.04, w * .46), vio(), rot=ang, axis='y', light=light)
# ---- 打つ面の大きな水晶
M.group = 'strike'; X0, X1 = -6.5, -12.9
octx('ice', -11.5, -7.2, 12.3, 2.7, ice(2.1), ice(2.6), light=9); octx('ice_back', -7.4, X0, 11.0, 2.5, ice(3.4), light=9, D=2); octx('ice_mid', -12.2, -11.4, 11.0, 2.4, ice(3.0, False), light=9, D=2); octx('ice_face', X1, -12, 9.7, 2.1, ice(1.7), light=9, full=True)
h = math.hypot(1.4, 1.3); a = math.degrees(math.atan2(1.4, 1.3))
for s, n in ((1, 'u'), (-1, 'd')): M.box(f'ice_bev_{n}', (-12.2 + .25, CY + s * (5.5 - .3), 0), (.8, h + .1, 6.9), ice(3.9, False), rot=-s * a, light=11)
for s, n in ((1, 'n'), (-1, 's')): M.box(f'ice_bevz_{n}', (-12.2 + .25, CY, -s * (5.5 - .3)), (.8, 6.9, h + .1), ice(3.9, False), rot=-s * a, axis='y', light=11)
# ---- 頭の芯と鉄の帯
M.group = 'head'
octx('core', -6.9, 6.0, 9.9, 2.2, core, corelit, light=7, D=2)
BX = (-4.15, 4.25)
for k, x in enumerate(BX):
    m = (x, CY, 0); W, c = 11.3, 1.75; a = M.box(f'band{k}_a', m, (2.1, W, W - 2 * c), band, D=4) if k == 0 else M.box(f'band{k}_a', m, (2.1, W, W - 2 * c), band, like=A0[0]); b = M.box(f'band{k}_b', m, (2.05, W - 2 * c, W), band, D=4) if k == 0 else M.box(f'band{k}_b', m, (2.05, W - 2 * c, W), band, like=A0[1])
    d = M.box(f'band{k}_c', m, (2.0, S2 * (W - c), c * S2), ironl, rot=45, axis='x', like=A0[2] if k else None); M.box(f'band{k}_d', m, (2.0, S2 * (W - c), c * S2), ironl, rot=-45, axis='x', like=A0[2] if k else d)
    if k == 0: A0 = (a, b, d)
octx('mid', -1.65, 1.65, 11.2, 1.8, iron, ironl, D=2)
M.box('plate', (0, CY, 0), (6.4, 3.1, 11.1), iron, D=2)
for i, (x, y) in enumerate(((-1, 1), (1, 1), (-1, -1), (1, -1))): M.box(f'fillet_{i}', (x * 1.7, CY + y * 1.6, 0), (1.15, 1.15, 11.0 + .1 * (i % 2)), iron, rot=45); M.box(f'rivet_{i}', (x * 1.15, CY + y * 1.2, 0), (.36, .36, 11.6), ironl)
# ---- 十字の光る紋
M.group = 'emblem'
M.box('line_h', (0, CY, 0), (6.3, .62, 11.42), gv, light=15); M.box('line_v', (0, CY - .35, 0), (.62, 6.6, 11.5), gv, light=15); M.box('ring', (0, CY, 0), (1.95, 1.95, 11.62), gc, rot=45, light=15); M.box('ring_in', (0, CY, 0), (1.3, 1.3, 11.72), cyt, rot=45, light=13)
M.box('tick', (0, CY - 2.1, 0), (1.3, .34, 11.56), gc, light=15); M.box('drop', (0, I(0, 643)[1], 0), (.95, .95, 11.75), gem, rot=45, light=15)
Zg = ((-3.0, 1.9), (-2.4, 2.5), (-2.75, 3.1), (-2.05, 3.9))
for j, (sx, sy) in enumerate(((1, 1), (-1, 1), (1, -1), (-1, -1))):
    for k, (p, q) in enumerate(zip(Zg, Zg[1:])): M.seg(f'zig_{j}_{k}', (p[0] * sx, CY + p[1] * sy), (q[0] * sx, CY + q[1] * sy), .34, 10.05 + .06 * k, gv, ext=(.08, .08), light=15)
# ---- 金の留め具
M.group = 'gold'; f0 = {}
def one(key, *a, **k): b = M.box(*a, like=f0.get(key), **k); f0.setdefault(key, b); return b
for k, x in enumerate(BX):
    s = -1 if k == 0 else 1                                                                       # 尾は外側へ伸びる
    for v, y, z in (('f', 0, 1), ('t', 1, 0)):                                                    # f: 表と裏を貫く, t: 上と下を貫く
        def put(key, name, dx, along, across, deep, p, dy=0, **kw):
            size = (along, across, deep) if z else (along, deep, across); one(key + v, f'{name}{k}_{v}', (x + s * dx, CY + (dy if z else 0), 0 if z else dy), size, p, thru='z' if z else 'y', **kw)
        put('pl', 'clasp', 0, 2.7, 2.75, 11.95, gold); put('in', 'clasp_in', 0, 1.7, 1.7, 12.15, goldin); put('gm', 'clasp_gem', 0, 1.2, 1.2, 12.8, gem, light=14); put('gm2', 'clasp_gem2', 0, .7, .7, 13.2, gem, light=15)
        if z or k: put('kn', 'clasp_knob', -1.6, .8, 1.2, 11.8, gold)
        for key, dx, al, ac, r, p, dy in (('t0', 1.75, 1.0, 1.9, 6.35, gold, 0), ('t1', 2.8, 1.5, 1.25, 6.75, gold, 0), ('t2', 3.8, 1.0, .75, 6.6, goldin, -.21)):
            for n, e in (('n', -1), ('s', 1)): T_ = 1.3; o = e * (r - T_ / 2); one(key + v, f'tail_{key}{k}_{v}{n}', (x + s * dx, CY + (dy if z else o), o if z else dy), (al, ac, T_) if z else (al, T_, ac), p)
b_ = lambda n, y0, y1, w, d, p, **k: M.box(n, (0, (y0 + y1) / 2, 0), (w, y1 - y0, d), p, **k)
b_('knob_top', 33.35, 34.4, 1.3, 11.65, gold); b_('knob_cap', 34.3, 34.85, .7, 11.6, gold); b_('knob_eye', 33.65, 34.0, .5, 11.8, goldin)
b_('claw_plate', 26.25, 28.9, 3.37, 11.3, iron)
for n, x, y0, y1, w in (('a', 1.75, 26.3, 29.0, .62), ('b', 1.3, 28.5, 28.95, 1.0), ('c', 1.15, 26.35, 26.95, 1.5), ('d', 1.15, 27.34, 27.7, .7)): M.box('brk_' + n, (x, (y0 + y1) / 2, 0), (w, y1 - y0, 11.7 + dict(a=.1, b=0, c=.05, d=-.05)[n]), gold, mirror=True)
# ---- 頭の上の紫の結晶
M.group = 'crown'
M.box('seat', (0, 36.95, 0), (3.9, .75, 3.9), gold); M.box('seat_b', (0, 36.9, 0), (3.7, .7, 3.7), gold, rot=45, axis='y'); M.box('seat_f', (0, 36.55, 0), (1.0, 1.1, 5.4), gold)
for k, (w, y0, y1, p) in enumerate(((2.7, 37.1, 38.1, vio(2.6)), (2.25, 38.0, 38.6, vio(3.0)), (1.7, 38.5, 39.1, vio(3.4)), (1.1, 39.0, 39.6, tipv), (.5, 39.5, 40.0, tipv))): b_(f'top_{k}', y0, y1, w, w, p, light=10); M.box(f'top_r{k}', (0, (y0 + y1) / 2 - .03, 0), (w * .82, y1 - y0, w * .82), p, rot=45, axis='y', light=10)
# ---- うしろの紫の結晶の束
M.group = 'cluster'
octx('bed', 5.8, 6.6, 8.6, 2.0, vio(.8), light=6, D=2)
for k, (a, y, z, L, w) in enumerate(((8, .3, -1.3, 7.3, 2.1), (-9, -1.3, 1.3, 6.6, 1.9), (27, 2.1, .9, 6.7, 2.0), (-27, -2.5, -1.0, 5.6, 1.8), (43, 3.2, -1.7, 4.9, 1.5), (-44, -3.3, 1.5, 4.2, 1.3), (17, 1.7, -3.4, 4.7, 1.3), (-15, -1.7, -3.5, 4.3, 1.3), (12, 1.3, 3.5, 4.9, 1.4), (-22, -2.1, 3.3, 4.2, 1.2), (34, 3.3, 2.9, 3.4, 1.0), (-36, -3.4, -2.9, 3.0, 1.0))): b = shard(f'cl_{k}', (5.6, CY + y), a, L, w, z, like=C0 if k > 7 else (None,) * 3); C0 = b if k in (6, 7) else () if k < 6 else C0      # 小さい物は同じ絵を使い回す
for k, (a, y, z, L, w) in enumerate(((27, .5, -2.6, 5.3, 1.5), (-27, -.4, 2.6, 5.6, 1.6), (38, 2.7, -3.0, 3.6, 1.1), (-38, 2.5, 3.1, 3.5, 1.1), (38, -2.7, -3.1, 3.2, 1.0))): shardz(f'cz_{k}', (5.8, CY + y, z), a, L, w)
# ---- 柄のつけ根
M.group = 'collar'
b_('neck', 24.8, 26.5, 3.5, 3.5, iron); b_('neck_gold', 25.1, 26.6, 1.75, 4.15, gold); b_('neck_gem', 25.3, 26.35, .8, 4.6, gem, light=15); M.box('neck_goldx', (0, 25.85, 0), (4.15, 1.45, 1.75), gold)
M.box('brace_a', (2.35, 25.9, 0), (1.1, 1.2, 1.9), gold, mirror=True); M.box('brace_b', (2.9, 26.3, 0), (1.0, .7, 1.5), gold, mirror=True)
octy('coll', 23.5, 25.3, 4.6, 1.15, iron, ironl); octy('coll_g', 22.9, 23.6, 3.8, .95, gold)
# ---- 木の柄と、金の輪・宝石・編みひも
M.group = 'handle'
octy('wood', 6.6, 23.1, 3.1, .8, wood)
for k, (y0, y1) in enumerate(((19.25, 21.3), (8.75, 10.8))):
    m = (y0 + y1) / 2; W, c = 3.95, .95
    if k == 0: octy('ring0', y0, y1, W, c, gold); g0 = M.cubes[-4:]
    else:
        for j, n in enumerate('abcd'): o = g0[j]; M.box('ring1_' + n, (0, m, 0), o['z'] - o['a'], gold, rot=o['rot'], axis=o['axis'], like=g0[2] if j == 3 else o)
    one('rgz', f'rgem{k}_z', (0, m, 0), (1.05, 1.05, 4.4), gem, thru='z', light=14); one('rgx', f'rgem{k}_x', (0, m, 0), (4.4, .99, .99), gem, thru='x', light=14)
for k, y in enumerate((22.05, 7.9)): one('sdz', f'stud{k}_z', (0, y, 0), (.8, .8, 3.45), gem, rot=45, light=14); one('sdx', f'stud{k}_x', (0, y, 0), (3.45, .8, .8), gem, rot=45, axis='x', light=14)
YS = [19.2 - 2.1 * k for k in range(5)]
for c, (p, s0) in enumerate(((cordc, -1), (cordv, 1))):
    for k, (a, b) in enumerate(zip(YS, YS[1:])):
        s = s0 * (-1) ** k; M.seg(f'cord{c}_{k}', (-1.25 * s, a - .15), (1.25 * s, b + .15), .42, 3.36 + .1 * c, p, light=6, like=f0.get(('z', c))); f0.setdefault(('z', c), M.cubes[-1]); t = segx(f'cordx{c}_{k}', (-1.25 * s, a - .15), (1.25 * s, b + .15), 3.36 + .1 * c, .42, p, light=6, like=f0.get(('x', c))); f0.setdefault(('x', c), t)
# ---- 石突
M.group = 'pommel'
octy('end_g', 6.75, 7.3, 3.75, .95, gold); octy('end', 4.95, 6.8, 4.35, 1.1, iron, ironl); octy('end_g2', 4.5, 5.0, 3.7, .9, gold)
C = ((1.9, 5.5), (2.85, 5.15), (3.05, 4.1), (2.45, 3.0))
for k, (p, q) in enumerate(zip(C, C[1:])): M.seg(f'claw_{k}', p, q, .85 - .12 * k, 1.15 - .1 * k, gold, ext=(.15, .15), mirror=True); [segx(f'clawz_{k}_{n}', (p[0] * s, p[1]), (q[0] * s, q[1]), 1.15 - .1 * k, .85 - .12 * k, gold) for s, n in ((1, 's'), (-1, 'n'))]
shard('foot_c', (.15, 4.7), -88, 4.7, 2.1, 0, cyc, cyt)
for k, (x, a, L, w, z) in enumerate(((-.7, -108, 3.8, 1.4, -.8), (.9, -57, 3.7, 1.4, .4), (-.9, -118, 3.3, 1.2, .9), (.7, -72, 3.5, 1.2, -1.1), (-1.2, -135, 2.7, .9, -.1))): shard(f'foot_{k}', (x, 4.6), a, L, w, z)
# ---- まわりに浮く小さな結晶
M.group = 'motes'
for k, (px, py, z, s, p) in enumerate(((392, 343, -2, .75, cyt), (565, 330, 2.5, .7, tipv), (722, 335, -1.5, .75, cyt), (320, 745, 2, .65, cyt), (479, 754, -3, .8, tipv), (758, 697, 2.5, .85, cyt), (540, 736, 3, .4, tipv), (820, 700, -2, .45, tipv), (350, 330, 3, .4, cyt))): M.box(f'mote_{k}', (*I(px, py), z), (s, s, s), p, rot=(20, -25, 35)[k % 3], light=15)
M.displays(y=14.6, tp=.85, fp=.4, ground=.42, fixed=.6, shelf=.45, gui=(12, 158, 45), tprot=(0, -90, 0))      # 握りは編みひもの中心。向きは大鎌と同じ (柄が前、打つ面が下)
M.display['fixed']['rotation'] = [0, 0, 45]; M.display['on_shelf']['rotation'] = [0, 0, 45]
G_ = list(dict.fromkeys(c['group'] for c in M.cubes)); M.cubes.sort(key=lambda c: G_.index(c['group']))
if __name__ == '__main__': M.save(f'{HERE}/prism_hammer')
