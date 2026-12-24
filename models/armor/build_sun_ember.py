"""陽鉄の熾火の防具4点と、全部着せた見本。使い方: python3 build_sun_ember.py [helmet chestplate leggings boots set ...]"""
from armorkit import *
IR = [(22, 17, 19), (47, 40, 43), (76, 68, 71), (104, 95, 97), (138, 128, 128), (186, 175, 170)]           # 煤けた鉄
FI = [(84, 20, 12), (150, 38, 12), (214, 76, 16), (250, 126, 20), (255, 190, 48), (255, 240, 140)]          # 溶岩
BR = [(128, 50, 16), (190, 94, 24), (236, 144, 42), (255, 194, 88), (255, 230, 156)]                        # 焼けた金
SIDES = ('north', 'south', 'east', 'west')
def fire(v): return lit(ramp(FI, v))
def pos(q): return (q.i + .5 - q.w / 2) / 2, (q.j + .5 - q.h / 2) / 2                                       # 面のまん中からの位置 (右, 下)。1 = 1ユニット
def window(q, x, y, w, h, kind='r'):
    """光る窓。None: 窓の外, -1: 暗いふち, 0〜5: 火の明るさ"""
    a, b = pos(q); a, b = abs(a - x), abs(b - y)
    if kind == 'h': w = w * min(1, max(0, (h / 2 - b) / (h * .3) + .25)) if b < h / 2 else 0
    m = max(a - w / 2, b - h / 2); return None if m > .5 or w <= 0 and b > h / 2 + .5 else -1 if m > 0 else 3.0 + min(1.3, m * -2.2) + (rnd(q.i, q.j, q.n) - .5) * .9
def iron(base=2.0, heat=0., wins=None, inner=None, crack=0, seam=None):
    """煤けた鉄: 四角いまだら、明るい上と左の縁。heat: 下から焼けて光る高さの割合, wins: {面: [(右, 下, 幅, 高さ, 形)]}, seam(q): 光る筋の明るさか None"""
    def f(q):
        if seam:
            v = seam(q)
            if v is not None: return fire(v) if v >= 0 else mix(ramp(IR, .9 + .5 * rnd(q.i, q.j)), FI[1], .3)
        for w in (wins or {}).get(q.face, ()):
            v = window(q, *w)
            if v is not None: return fire(v) if v >= 0 else mix(ramp(IR, .8 + .5 * rnd(q.i, q.j)), FI[1], .3)
        if q.face == inner: return ramp(IR, .7 + rnd(q.i // 2, q.j // 2, q.n) * .5)
        n2, n1 = rnd(q.i // 2, q.j // 2, q.n), rnd(q.i, q.j, q.n, 3); v = base + (n2 - .5) * 1.25 + (n1 - .5) * .35 + side(q) * .95; e = min(q.w, q.h) > 2 and border(q) == 0
        if heat and q.face == 'down': return fire(1.6 + n2 * 1.6)
        if heat and q.face in SIDES:
            g = (q.j / max(1, q.h - 1) - 1 + heat) / heat + (rnd(q.i // 2, q.n, 5) - .5) * .7
            if g > .12: g += (n2 - .5) * .5; return fire(max(1.2, .4 + 3.1 * g)) if g > .5 else mix(ramp(IR, v), ramp(FI, 1.0 + g), min(1, .25 + g))
        if crack and rnd(q.i // 2, q.j // 2, q.n, 9) < .07 * crack: return ramp(FI, .5 + 1.4 * n1)
        if e: v += .95 if q.j == 0 or q.i == 0 else -.75
        return ramp(IR, v)
    return f
def brick(q):
    if q.face in ('up', 'down'): return iron(1.7)(q)
    r = q.j // 3; e = q.j % 3 == 2 or (q.i + 3 * (r % 2)) % 6 == 5; return ramp(IR, .5 if e else 1.8 + (rnd((q.i + 3 * (r % 2)) // 6, r, q.n) - .5) * 1.1 + (.6 if q.j % 3 == 0 else 0) + side(q) * .6)
def magma(base=2.4, edge=4.3, k=1.9):
    """溶岩のかたまり: 赤と橙と黄のまだら、縁の稜線が黄色く光る"""
    def f(q):
        v = base + (rnd(q.i // 2, q.j // 2, q.n) - .5) * k + (rnd(q.i, q.j, q.n, 2) - .5) * .7 + side(q) * .4
        if min(q.w, q.h) > 2 and border(q) == 0: v = max(v, edge - .5 * rnd(q.i, q.j, 4))
        return fire(v) if v > .9 else ramp(FI, v)
    return f
def horn(k):
    """角: 根元は赤黒く、先ほど黄色い。節と稜線が光る"""
    def f(q):
        v = .8 + .5 * k + (rnd(q.i // 2, q.j // 2, q.n) - .5) * 1.9 - .5 * q.j / max(1, q.h) + side(q) * .3; m = abs(q.i - (q.w - 1) / 2)
        if q.i == 0 or q.i == q.w - 1 or q.j == 0: v = max(v, 3.6 + .13 * k - .7 * rnd(q.i, q.j, q.n))
        elif rnd(q.i, q.j // 2, q.n, 6) > .86: v += 1.5
        return fire(v) if v > 1.0 else ramp(FI, v)
    return f
def brass(q):
    e = min(q.w, q.h) > 1 and border(q) == 0; v = 2.1 + side(q) * .9 + (rnd(q.i // 2, q.j // 2, q.n) - .5) * 1.1 + ((.8 if q.i == 0 or q.j == 0 else -.5) if e else 0); c = ramp(BR, v); return lit(c) if v > 2.9 else c
def lava(q): return fire(3.3 + (rnd(q.i // 2, q.j // 2, q.n) - .5) * 1.8 + (rnd(q.i, q.j, q.n) - .5) * .8)
def facet(q):
    """浮く宝石 (45度回した段を重ねた八面体): 左右の面と上下で明るさを変えて、切子に見せる"""
    v = dict(north=3.9, south=3.9, east=2.9, west=2.9, up=4.6, down=1.9)[q.face]
    if q.face in SIDES: v += .7 if q.y > 7.7 else -.7
    return fire(v + (rnd(q.i, q.j, q.n) - .5) * .3)
def under(q): return ramp(IR, .8 + (rnd(q.i // 2, q.j // 2, q.n, q.face == 'north') - .5) * .9) if rnd(q.i // 2, q.j // 2, q.n, 11) > .05 else ramp(FI, .7)

def helmet(M):
    M.snap = True; H = 'head'; C = M.C; s = len(M.cubes); O = (1.2, 28, -5.6); P = lambda n, a, z, p, t=0, r=-17: M.put(H, n, a, z, p, None, (0, r, t), O)
    # 顔: 船首のように左右へ流れる板 (右半分を作って写す)
    P('brow', (1.1, 28.8, -6.8), (6.1, 31.2, -5.2), iron(2.3, wins=dict(north=[(-.05, 0, 1.0, 1.5), (-1.55, 0, 1.0, 1.5)])), 6); P('eye', (.4, 27.4, -5.3), (5.0, 29.0, -4.6), lambda q: fire(4.3 - abs(q.x - 2.6) * .8 + (rnd(q.i, q.j, q.n) - .5) * .9))
    P('eyebar', (2.1, 26.6, -6.2), (5.7, 27.6, -5.0), iron(2.3), 4); P('cheek', (1.6, 24.0, -5.5), (5.6, 26.8, -4.7), iron(1.7, .62)); P('jawbar', (1.2, 23.1, -6.4), (2.4, 27.6, -5.1), iron(2.4, .34))
    C(H, 'side', (4.5, 23.9, -3.9), (5.5, 29.6, 4.6), iron(1.8, .5, inner='west')); C(H, 'temple', (4.9, 28.8, -4.2), (6.2, 31.2, 4.4), iron(2.1))
    # てっぺんの斜めの板と光る溝、城壁の歯
    M.put(H, 'roof', (1.3, 32.3, -5.0), (5.2, 33.5, 5.0), iron(2.0, seam=lambda q: 3.6 + (rnd(q.i, q.j) - .5) if q.face in ('up', 'north', 'south') and abs(q.x - 2.75) < .5 else None), None, (0, 0, -17), (1.4, 33.3, 0))
    C(H, 'merlon_f', (4.2, 31.0, -5.6), (5.6, 33.8, -4.2), iron(2.4)); C(H, 'merlon_m', (4.5, 31.0, -2.7), (5.7, 33.9, 1.6), iron(2.2)); C(H, 'merlon_b', (4.1, 31.0, 3.3), (5.4, 34.6, 4.7), iron(2.3))
    # 角: 横へ出て、上へ曲がり、内へ寄って先が外へ反る
    C(H, 'socket', (5.4, 28.2, -2.3), (7.0, 32.2, 2.3), iron(1.9)); HP = [V(6.0, 30.0, 0), V(8.9, 30.2, 0), V(10.9, 32.4, 0), V(11.2, 35.6, .1), V(9.8, 38.6, .2), V(8.2, 40.8, .2), V(8.0, 43.0, .1), V(9.0, 45.6, 0)]
    for k, (p, q, w, e) in enumerate(zip(HP, HP[1:], (3.5, 3.5, 3.25, 2.75, 2.25, 1.75, 1.0), (.7, .75, .5, .45, .35, .25, 0))): M.bar(H, f'horn_{k}', p, q, w, w, horn(k), (.7, 0, 1), None, ext=e)
    # 後ろへ開く垂れ
    a, b = V(4.4, 28.6, 4.4), V(6.3, 23.4, 6.6); o = (.75, .5, .9); M.bar(H, 'flap', b, a, 3.4, 1.0, iron(2.0, .35), o); M.bar(H, 'flap_e', b + (b - a) * .1, b - (b - a) * .07, 3.7, 1.6, iron(2.4), o)
    M.mirror(s)
    C(H, 'mouth', (-2.0, 23.8, -5.4), (2.0, 27.8, -4.4), lambda q: fire(3.0 + (24.8 - q.y) * -.2 + (rnd(q.i // 2, q.j // 2, q.n) - .5) * 2.0)); C(H, 'dome', (-4.7, 29.4, -4.8), (4.7, 32.8, 4.8), iron(1.5, seam=lambda q: 3.6 if q.face in ('north', 'south') and abs(abs(q.x) - 2.75) < .5 else None)); C(H, 'back', (-4.6, 24.1, 4.5), (4.6, 30.2, 5.5), iron(1.8, .45, inner='north'))
    # 中央の峰と鼻当て
    C(H, 'crest_f', (-1.5, 28.0, -7.3), (1.5, 33.4, -5.4), iron(2.5, wins=dict(north=[(0, .1, 1.5, 3.6, 'h')]))); C(H, 'nose', (-1.0, 26.4, -7.1), (1.0, 28.1, -5.6), iron(2.3)); C(H, 'nose_t', (-.5, 25.6, -6.9), (.5, 26.6, -5.8), iron(2.1))
    M.bar(H, 'crest_s', (0, 32.7, -6.3), (0, 34.3, -3.2), 3.0, 1.7, iron(2.6), (0, 1, 0)); C(H, 'crest_t', (-1.5, 33.0, -3.6), (1.5, 35.1, 3.4), iron(2.5)); M.bar(H, 'crest_r', (0, 34.1, 3.0), (0, 32.0, 5.0), 3.0, 1.7, iron(2.3), (0, 1, 0)); C(H, 'crest_b', (-1.5, 25.6, 4.9), (1.5, 32.6, 6.3), iron(2.2, wins=dict(south=[(0, -.6, 1.5, 3.4, 'h')])))
    # 角のまわりを舞う火の粉
    for n, sx in (('right', 1), ('left', -1)):
        b = n + '_embers'; M.bone(b, H, (9.4 * sx, 37, 0))
        for k, (x, y, z, w) in enumerate(((2.7, -2.6, -1.2, .75), (-2.4, .6, -1.9, .5), (.9, 3.6, 2.3, .5), (-1.9, 5.6, 1.0, .75))): p = V((9.4 + x) * sx, 37 + y, z); M.put(b, f'{b}_{k}', p - w / 2, p + w / 2, lambda q: fire(3.9), 'em', (45, 0, 35), p.tolist())

def chestplate(M):
    M.snap = True; B = 'body'; C = M.C; s = len(M.cubes)
    # 襟の城壁 (右半分)
    C(B, 'wall_o', (3.7, 22.2, -3.4), (4.9, 24.7, 3.4), iron(2.0, inner='west')); [C(B, f'mer_{n}', a, z, iron(2.4)) for n, a, z in (('f1', (3.5, 24.4, -4.9), (4.9, 26.2, -3.5)), ('f2', (1.2, 24.4, -4.9), (2.5, 25.9, -3.7)), ('s', (3.7, 24.4, -.8), (4.9, 25.9, .8)), ('b1', (3.5, 24.4, 3.4), (4.9, 26.4, 4.8)), ('b2', (.9, 24.4, 3.5), (2.2, 26.0, 4.7)))]
    for k, (x, w, L) in enumerate(((.75, 1.3, 2.3), (2.4, 1.1, 1.5), (3.95, 1.3, 2.5))): C(B, f'tooth_{k}', (x - w / 2, 22.5 - L, -4.5), (x + w / 2, 22.6, -3.5), iron(2.1 - .1 * k))
    # 横の壁と、前へ回りこむ肋骨、下の柱
    C(B, 'wall_s', (3.8, 13.4, -2.9), (4.8, 22.4, 2.9), iron(1.7, inner='west', crack=1))
    for k, y in enumerate((18.9, 17.1, 15.3)):
        C(B, f'rib_{k}', (2.3 + .15 * k, y, -4.9), (5.3, y + 1.0, -3.4), lambda q, f=iron(2.3): fire(3.1 + rnd(q.i, q.j) * .8) if q.face == 'west' else f(q)); C(B, f'ribs_{k}', (4.3, y, -3.5), (5.3, y + 1.0, 1.6 - .4 * k), iron(2.0))
    C(B, 'post', (1.0, 12.6, -5.0), (2.1, 15.6, -3.7), iron(2.4, .25)); C(B, 'buttress', (1.9, 13.2, 3.0), (3.2, 22.6, 4.6), iron(2.1)); C(B, 'butt_f', (1.7, 12.9, 3.0), (3.4, 14.8, 5.2), iron(2.3))
    # 腰の輪と、船首の形のバックル
    C(B, 'belt_s', (4.7, 12.5, -2.3), (5.8, 14.7, 2.5), iron(2.0, crack=1)); M.bar(B, 'belt_f', (5.4, 13.6, -2.0), (2.0, 13.6, -5.0), 2.3, 1.1, iron(2.2, seam=lambda q: 3.6 if q.face in SIDES and q.j in (q.h // 2,) else None), (.65, 0, -.75)); M.bar(B, 'belt_b', (5.4, 13.6, 2.1), (1.9, 13.6, 4.6), 2.3, 1.1, iron(1.9), (.6, 0, .8))
    M.put(B, 'buckle', (-.1, 11.6, -6.9), (2.9, 15.8, -5.6), iron(2.5, wins=dict(north=[(-.1, 0, .9, 2.8)])), None, (0, -36, 0), (0, 13, -6.9))
    # 肩: 金の縁、城壁、れんが
    A = 'right_arm'; C(A, 'under', (4, 12, -2), (8, 24, 2), under, inflate=.25); Z = (0, 0, -1)
    def seam(q):
        if q.face not in ('north', 'south'): return None
        x, y = q.x - 5.4, q.y - 20.6; t = 2.0 if y > 2.6 else 2.0 - (2.6 - y) * .75; return 3.5 + (rnd(q.i, q.j) - .5) if abs(x - t) < .3 else None
    C(A, 'gold_v', (4.4, 21.2, -4.3), (5.5, 27.6, 4.3), brass); M.bar(A, 'gold_d', (5.0, 21.6, 0), (7.5, 18.2, 0), 1.0, 8.2, brass, Z); C(A, 'gold_h', (7.2, 17.5, -4.2), (10.6, 18.6, 4.2), brass)
    C(A, 'block', (5.4, 20.6, -3.7), (10.3, 25.4, 3.7), iron(2.0, seam=seam, crack=.6)); M.bar(A, 'strap', (7.0, 20.0, 0), (5.7, 21.8, 0), 1.0, 7.8, iron(2.3), Z); C(A, 'strap_h', (7.0, 20.0, -4.0), (10.7, 21.3, 4.0), iron(2.3)); C(A, 'bricks', (6.4, 18.4, -3.4), (10.1, 20.2, 3.4), brick)
    [C(A, f'pm_{n}', a, z, iron(2.5)) for n, a, z in (('f', (9.1, 25.2, -4.0), (10.7, 28.0, -2.4)), ('b', (9.1, 25.2, 2.4), (10.7, 27.8, 4.0)), ('m', (6.7, 25.2, -4.0), (8.0, 27.0, -2.7)), ('p', (9.4, 25.2, -2.6), (10.5, 26.2, 2.6)))]
    C(A, 'cuff', (4, 12, -2), (8, 15.6, 2), iron(1.9, .5, wins=dict(east=[(0, -.6, 1.6, 1.0)])), inflate=.5); C(A, 'cuff_r', (3.4, 15.2, -2.7), (8.7, 16.4, 2.7), iron(2.3))
    M.mirror(s)
    # まん中: 太陽の炉
    def furnace(q):
        if q.face != 'north': return ramp(IR, .8)
        a, b = q.x, q.y - 17.9; r = math.hypot(a, b); n = (rnd(q.i // 2, q.j // 2, q.n) - .5)
        if abs(a) > 3.75: return ramp(IR, .6)
        v = 4.7 - r * .72 + n * .8
        if abs(r - 3.3) < .16: v = 4.4
        return fire(max(1.5 + n, v))
    C(B, 'under', (-4, 12, -2), (4, 24, 2), lambda q: lava(q) if q.face == 'up' else under(q), inflate=.27); C(B, 'furnace', (-4.2, 13.2, -3.4), (4.2, 22.4, -2.4), furnace, dens=4); C(B, 'back', (-4.3, 13.2, 2.3), (4.3, 22.6, 3.4), iron(1.7, inner='north', wins=dict(south=[(0, y, 2.2, .7) for y in (-2.7, -1.0, .7)])))
    C(B, 'wall_f', (-4.6, 22.2, -4.7), (4.6, 24.7, -3.4), iron(2.2, crack=.8)); C(B, 'wall_b', (-4.6, 22.2, 3.3), (4.6, 24.7, 4.6), iron(2.0, crack=.8)); C(B, 'belt_c', (-2.0, 12.5, 4.2), (2.0, 14.6, 5.3), iron(2.1, wins=dict(south=[(0, 0, 2.0, .8)])))
    # 炉の前で回る日輪と、脈打つ芯
    def wheel(q):
        if q.face not in ('north', 'south'): return None
        a, b = q.x, q.y - 17.9; r = math.hypot(a, b); t = math.degrees(math.atan2(b, a)) % 60; w = min(t, 60 - t) * math.pi / 180 * r
        return fire(4.6) if abs(r - 2.75) < .19 else fire(4.9) if abs(r - 1.75) < .15 else fire(4.3) if 1.7 < r < 3.1 and w < .17 else None
    wheel.holes = True; M.bone('sun', B, (0, 17.9, -3.7)); C('sun', 'wheel', (-3.25, 14.65, -3.75), (3.25, 21.15, -3.5), wheel, dens=4)
    M.bone('core', B, (0, 17.9, -4.0)); 
    def disc(R):
        def f(q):
            r = math.hypot(q.x, q.y - 17.9); return fire(5.0 - 1.1 * max(0, r - .5)) if q.face in ('north', 'south') and r < R else None
        f.holes = True; return f
    for k, (R, z) in enumerate(((1.25, -4.05), (.75, -4.35))): C('core', f'core_{k}', (-R, 17.9 - R, z), (R, 17.9 + R, z + .25), disc(R + .02), dens=4)

def leggings(M):
    M.snap = True; B = 'body'; C = M.C; s = len(M.cubes); A = 'right_leg'
    # 腿: 高い外の壁と背の壁、低い内の柱、その間を流れる溶岩
    C(A, 'under', (-.1, 0, -2), (3.9, 12, 2), under, inflate=.25); C(A, 'lava', (.1, 7.3, -2.9), (4.0, 11.0, -2.3), magma(3.2, 3.2))
    vein = lambda q: (3.4 + (rnd(q.i, q.j) - .5)) if q.face == 'east' and abs(q.z + .4 - (.9 if q.y > 9.6 else -.2) - .5 * (rnd(q.j // 2, 3) > .5)) < .3 and q.y < 11 else None
    C(A, 'wall_o', (3.9, 7.0, -2.6), (4.9, 12.4, 3.2), iron(1.9, .45, inner='west', seam=vein)); C(A, 'wall_b', (.1, 7.2, 2.3), (4.2, 11.8, 3.3), iron(1.8, .45, inner='north'))
    C(A, 'front_o', (3.0, 8.9, -3.7), (4.9, 11.9, -2.5), iron(2.3)); C(A, 'front_ol', (3.6, 7.0, -3.7), (4.9, 9.1, -2.5), iron(2.0, .8)); C(A, 'front_i', (.1, 8.7, -3.9), (2.0, 10.9, -2.5), iron(2.4)); C(A, 'front_il', (.1, 7.0, -3.9), (1.4, 8.9, -2.5), iron(2.0, .8))
    # 膝: 船首の形の城壁。まん中が低い
    X = 2.2
    M.put(A, 'prow_o', (X, 4.6, -4.9), (X + 2.9, 7.0, -3.9), iron(2.3, crack=.8), None, (0, -28, 13), (X, 5.2, -4.9)); M.put(A, 'prow_i', (X - 2.3, 4.6, -4.9), (X, 7.0, -3.9), iron(2.4, crack=.8), None, (0, 28, -13), (X, 5.2, -4.9))
    M.put(A, 'prow_c', (X - .55, 4.3, -5.3), (X + .55, 6.7, -4.2), iron(2.6), None, (0, 45, 0), (X, 5.5, -4.75))
    C(A, 'kmer_o', (4.0, 6.4, -4.1), (5.0, 8.7, -3.0), iron(2.4)); C(A, 'kmer_i', (.05, 6.4, -4.4), (.95, 8.5, -3.4), iron(2.4)); C(A, 'knee_s', (4.0, 4.9, -3.2), (5.0, 6.9, 3.2), iron(2.1, inner='west')); C(A, 'knee_b', (.1, 4.9, 2.4), (4.6, 6.9, 3.3), iron(2.0, inner='north'))
    # すね: 段のある塔と溶岩の筋、台座
    C(A, 'tier', (.05, 3.6, -3.1), (4.6, 5.2, 2.9), iron(2.0, crack=.6))
    def flow(q):
        if q.face != 'north': return None
        w = 1.15 if q.y > 3.4 else .75; d = abs(q.x - X); return lava(q)[0] and 3.3 + (rnd(q.i // 2, q.j // 2, q.n) - .5) * 2 if d < w else -1 if d < w + .4 else None
    C(A, 'shin', (.17, 1.5, -2.8), (4.3, 4.2, 2.6), iron(1.9, seam=flow)); C(A, 'shin_f', (1.0, 3.4, -3.3), (3.4, 4.9, -2.9), magma(3.3, 3.6)); C(A, 'plinth', (.1, .85, -3.3), (4.55, 1.85, 3.2), iron(2.2, crack=.8))
    M.bone('right_knee', A, (X, 7.7, -4.9)); c = V(X, 7.7, -4.9); [M.put('right_knee', f'gem_{k}', c - V(w, h, w) / 2, c + V(w, h, w) / 2, facet, None, (0, 45, 0), c.tolist()) for k, (w, h) in enumerate(((2.0, .5), (1.5, 1.5), (1.0, 2.5), (.5, 3.5)))]
    M.mirror(s)
    # 腰に浮く、窓のついた板の輪
    M.bone('belt_ring', B, (0, 11.0, 0)); K = 'belt_ring'
    for k in range(8): a = 22.5 + 45 * k; p = polar(a, 5.75, 11.0); M.put(K, f'plate_{k}', p - V(2, 1.25, .5), p + V(2, 1.25, .5), iron(2.2, wins=dict(north=[(0, 0, 2.5, 1.5)])), 'bp', (0, -a, 0), p.tolist(), inflate=.01)
    M.hoop(K, 'links', (0, 11.0, 0), 5.9, 5.9, 1.0, lambda a, y, kind, q: fire((3.9 if abs(y) < .3 else 2.9) + (rnd(int(a) // 5, q.j // 2) - .5) * 1.2), 8, .5, R=rot((0, 22.5, 0)))

def boots(M):
    M.snap = True; C = M.C; s = len(M.cubes); A = 'right_leg'; X = 2.4
    # 溶岩をたたえた四角い筒
    def shaft(q):
        if q.face == 'up': return lava(q)
        x, y = pos(q)
        if q.face == 'north':
            e = [w for w in ((0 if not -1.5 < y + d < .5 else 1.25 if y + d < -.5 else .75 if y + d < 0 else .25) for d in (0, .5, -.5))]; b = abs(x)      # 下がとがった盾の形の窓と、明るいふち
            if b < e[0]: return fire(4.2 - b * .9 + (rnd(q.i, q.j) - .5) * .7)
            if b < e[0] + .5 and e[0] or b < max(e): return ramp(IR, 3.5)
            if abs(x) < .3 and y > .5: return ramp(FI, 1.2)
        if q.face == 'east' and (abs(x) < .8 and -1.6 < y < -.9 or abs(x) < .3 and -1.6 < y < 1.4): return fire(3.7 - .4 * (y + 1.6) + rnd(q.i, q.j) * .5)
        return iron(1.8, crack=.8)(q)
    C(A, 'shaft', (.1, 1.6, -2.7), (4.7, 6.7, 2.9), shaft); C(A, 'rim_f', (.4, 5.6, -3.7), (4.4, 7.4, -2.6), iron(2.4, wins=dict(north=[(-.3, 0, 1.9, .9)]))); C(A, 'rim_b', (.4, 5.6, 2.8), (4.4, 7.4, 3.8), iron(2.1)); C(A, 'rim_o', (4.6, 5.6, -2.2), (5.6, 7.4, 2.4), iron(2.2, crack=.8)); C(A, 'rim_i', (.04, 5.6, -2.2), (.54, 7.4, 2.4), iron(2.0))
    [C(A, f'post_{n}', (x, 5.3, z), (x + .8, 7.1, z + .8), iron(2.0)) for n, x, z in (('fo', 4.05, -3.0), ('bo', 4.05, 2.3))]
    # 甲の帯と、横の V 字の板
    C(A, 'band', (.05, 2.6, -3.7), (5.0, 3.6, -2.5), iron(2.5)); M.bar(A, 'brace_f', (5.0, 3.8, -3.1), (5.0, 1.2, -.9), 1.1, .8, iron(2.3), (1, 0, 0)); M.bar(A, 'brace_b', (5.0, 3.3, 2.2), (5.0, 1.0, .2), 1.5, .7, iron(2.1), (1, 0, 0)); C(A, 'heel', (.05, 0, .6), (5.2, 1.4, 3.6), iron(2.0, .55))
    M.bar(A, 'instep', (X, 3.1, -2.9), (X, 2.1, -5.0), 4.2, 1.2, iron(2.1, seam=lambda q: 2.6 if q.face == 'south' and abs(abs(q.x - X) - 1.0) < .25 else None), (0, 1, 0)); C(A, 'foot', (.4, .5, -4.85), (4.4, 2.5, .65), iron(1.8, .5))
    # 溶岩のつま先と、鋲のある底の枠
    C(A, 'toe', (.3, .8, -7.0), (4.5, 3.1, -4.6), magma(2.9, 4.5, 2.2))
    C(A, 'sole', (.05, 0, -7.5), (4.9, 1.2, -.6), iron(2.3, crack=.8)); M.mirror(s)
    # 足元で回る炎の輪 (平たい板)
    def swirl(q):
        if q.face != 'up': return None
        a, b = (q.i + .5) / q.w - .5, (q.j + .5) / q.h - .5; r = math.hypot(a, b) * 2; t = math.degrees(math.atan2(b, a)) % 360 / 360; w = .5 + .5 * math.sin(2 * math.pi * (2 * t))
        for R0, W, k in ((.70, .045 + .05 * w, 4.7), (.86 - .1 * t, .05 * w, 3.4), (.54 + .08 * ((t + .5) % 1), .035 * (1 - w), 3.6)):
            if abs(r - R0) < W: return fire(k + (rnd(q.i, q.j) - .5) * .6)
        return fire(2.3 + rnd(q.i, q.j)) if .45 < r < .97 and rnd(q.i // 2, q.j // 2, 5) < .10 else None
    swirl.holes = True
    for n, sx, y in (('right', 1, .06), ('left', -1, .14)): b = f'{n}_swirl'; M.bone(b, f'{n}_leg', (2.5 * sx, y, -2.5)); M.put(b, b, V(2.5 * sx - 7.5, y - .03, -10), V(2.5 * sx + 7.5, y + .03, 5), swirl)

L = 6.
def floating(t):
    w = lambda k, ph=0: math.sin(2 * math.pi * (k * t / L + ph)); up = lambda v: np.array([0, v, 0.]); r = lambda x=0, y=0, z=0: rot((x, y, z)); u = 360 * t / L
    return dict(right_embers=(r(y=u), up(.6 * w(2)), None), left_embers=(r(y=-u), up(.6 * w(2, .5)), None), sun=(r(z=u), None, None), core=(None, None, np.ones(3) * (1 + .09 * w(4))), belt_ring=(r(y=u / 8), up(.25 * w(1)), None),
        right_knee=(r(y=u), up(.3 * w(2)), None), left_knee=(r(y=-u), up(.3 * w(2, .3)), None), right_swirl=(r(y=-2 * u), None, None), left_swirl=(r(y=2 * u), None, None))
# 同じ動きの Java の式
JAVA = dict(helmet=[('right_embers', 'head', dict(yRot='-rad(60 * s)', y='-.6F * w(s, 2, 0)')), ('left_embers', 'head', dict(yRot='rad(60 * s)', y='-.6F * w(s, 2, .5F)'))],
    chestplate=[('sun', 'body', dict(zRot='rad(60 * s)')), ('core', 'body', dict(scale='1 + .09F * w(s, 4, 0)'))],
    leggings=[('belt_ring', 'body', dict(yRot='-rad(7.5F * s)', y='-.25F * w(s, 1, 0)')), ('right_knee', 'right_leg', dict(yRot='-rad(60 * s)', y='-.3F * w(s, 2, 0)')), ('left_knee', 'left_leg', dict(yRot='rad(60 * s)', y='-.3F * w(s, 2, .3F)'))],
    boots=[('right_swirl', 'right_leg', dict(yRot='rad(120 * s)')), ('left_swirl', 'left_leg', dict(yRot='-rad(120 * s)'))])
K = Series('sun_ember', '陽鉄の熾火シリーズ', (helmet, chestplate, leggings, boots), floating, L, JAVA, keep=('core',))
if __name__ == '__main__': K.main()
