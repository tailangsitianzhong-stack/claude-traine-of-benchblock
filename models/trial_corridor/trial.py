"""王の試練回廊 (trial_corridor) の敵に共通の色・塗り・部品。金具・紋章・鎖は時計塔 (clock.py) と同じで、包帯・縞の頭巾・象形文字・鎌形の曲刀・翼を足す。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(HERE); sys.path[:0] = [HERE, TOP, TOP + '/clock_tower']
from clock import *
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE]
BZ = [(58, 44, 36), (92, 74, 60), (122, 101, 82), (152, 129, 104), (188, 164, 132)]                               # くすんだ青銅の鎧
WR = [(104, 90, 68), (150, 134, 104), (190, 174, 140), (217, 203, 170), (238, 227, 200)]                          # 包帯・布
GS = [(84, 82, 62), (118, 116, 90), (148, 146, 116), (176, 174, 144), (200, 198, 170)]                            # 刃兵の乾いた肌
SN = [(120, 88, 62), (166, 128, 94), (200, 162, 122), (222, 188, 148), (240, 214, 180)]                           # 肌
LP = [(20, 34, 66), (32, 56, 104), (44, 82, 142), (66, 114, 176), (112, 160, 208)]                                # 瑠璃
TQ = [(20, 78, 76), (34, 122, 114), (58, 168, 152), (118, 212, 192), (196, 242, 226)]                             # 緑松石
OB = [(24, 24, 29), (40, 40, 47), (58, 58, 68), (82, 82, 94), (118, 118, 132)]                                    # 黒曜・黒い革
BN = [(92, 76, 54), (142, 122, 90), (188, 168, 130), (220, 204, 168), (244, 234, 206)]                            # 骨
RD_ = [(86, 30, 28), (138, 48, 40), (184, 78, 58), (216, 124, 92)]                                                # 赤い石
SX = [(116, 90, 58), (156, 126, 84), (196, 166, 118), (222, 198, 150), (242, 226, 186)]                           # 砂岩
GR = [(40, 90, 16), (86, 150, 28), (150, 214, 52), (206, 246, 116), (244, 255, 206)]                              # 甲虫のひびの光
gold = lambda l=0., w=1.1: met(GD, l + .1, w); bronze = lambda l=0.: met(BZ, l)
def skin(cs=SN, l=0., k=3.4):
    """肌: 大きめのゆるい陰"""
    def f(q):
        e, t, b = edge(q); v = 2.1 + l + (noise(q, k, 6) - .5) * 1.1 + (rnd(q.i // 2, q.j // 2, q.n, F(q)) - .5) * .45
        if q.face == 'up': v += .6
        elif q.face == 'down': v -= .9
        elif min(q.w, q.h) > 3: v += .35 if t == 0 else -.55 if b == 0 else -.3 if e == 0 else 0
        return ramp(cs, v)
    return f
def shape(paint, lines, cs, v=.9, faces=('north',)):
    """面に陰の線を描く。lines: 折れ線 [(x, y), ...] の列 (モデルの座標、|x| で左右対称)"""
    def f(q):
        if q.face in faces and any(near(L, abs(q.x), q.y) < .28 for L in lines): return ramp(cs, v + (rnd(q.i, q.j) - .5) * .4)
        return paint(q)
    return f
def wrapp(cs=WR, l=0., h=3, sl=.28, seed=0):
    """包帯: 少し斜めの帯の重なり"""
    def f(q):
        if q.face in ('up', 'down'): r = (q.i + int(q.j * .3)) // h; return ramp(cs, 2.5 + l + (rnd(r, q.n, seed) - .5) * .8 - (1. if (q.i + int(q.j * .3)) % h == 0 else 0) - (1.2 if q.face == 'down' else 0))
        k = q.j + int(q.i * sl * (1 if rnd(q.n, F(q), seed) > .4 else -1)) + 60; r, m = k // h, k % h; return ramp(cs, 2.5 + l + (rnd(r, q.n, F(q), seed) - .5) * 1.1 + (.35 if m == 1 else 0) - (1.2 if m == 0 else 0) + (rnd(q.i // 2, r, q.n) - .5) * .4)
    return f
def nemes(a=GD, b=LP, h=2, rim=None, l=0.):
    """縞の頭巾"""
    def f(q):
        if rim and q.face not in ('up', 'down') and min(edge(q)[0], edge(q)[2]) == 0: return ramp(rim, 2.9 + (rnd(q.i, q.j) - .5) * .5)
        k = q.j // h if q.face != 'down' else 1; s = k % 2 == 0; return ramp(a if s else b, (2.7 if s else 1.7) + l + (rnd(q.i // 2, k, q.n) - .5) * .7 + (.3 if q.face == 'up' else 0))
    return f
def collar(rows_, rim=GD, w=3):
    """幅広の首飾り: 色の段。rows_: 上からの色の列"""
    def f(q):
        if q.face == 'up' or min(edge(q)) == 0: return ramp(rim, 2.8 + (rnd(q.i, q.j) - .5) * .6)
        if q.face == 'down': return ramp(rim, 1)
        k = min(len(rows_) - 1, (q.j - 1) * len(rows_) // max(1, q.h - 2)); cs = rows_[k]; cs = cs[(q.i // w) % len(cs)] if isinstance(cs[0], list) else cs
        return ramp(cs, 2.2 + (rnd(q.i // w, k, q.n) - .5) * .8 - (1. if q.i % w == 0 else 0))
    return f
GLY = [['.##..', '#..#.', '.##..', '####.', '.#...'], ['####.', '#....', '###..', '#..#.', '#..#.'], ['.....', '####.', '.....', '#.##.', '.....'], ['.##..', '.##..', '####.', '.#...', '##...'], ['#..#.', '#..#.', '####.', '...#.', '.###.'], ['.#...', '###..', '.#...', '.#.#.', '.###.'], ['####.', '...#.', '.##..', '#....', '####.']]
def glyphs(paint, ink, faces=('north', 'south'), m=2, seed=0, glow=False, v=1.):
    """象形文字: 4x5 ドットの字を並べる。m: 余白"""
    def f(q):
        i, j = q.i - m, q.j - m
        if q.face in faces and 0 <= i and q.i < q.w - m + 1 and 0 <= j and q.j < q.h - m:
            gi, gj = i // 5, j // 6
            if (gi + 1) * 5 - 1 <= q.w - 2 * m + 1 and (gj + 1) * 6 - 1 <= q.h - 2 * m + 1 and j % 6 < 5 and GLY[int(rnd(gi, gj, seed, 7) * 7) % 7][j % 6][i % 5] == '#': return glowc(v + rnd(q.i, q.j) * .4) if glow else ramp(ink, v + (rnd(q.i, q.j) - .5) * .5)
        return paint(q)
    return f
def cracks(q, cell=4., seed=0):
    """ひび: 点のなわばりの境目までの近さ (0 が境目)"""
    u, v = {'n': (q.x, q.y), 's': (q.x, q.y), 'u': (q.x, q.z), 'd': (q.x, q.z)}.get(q.face[0], (q.z, q.y)); u, v = u / cell, v / cell; a, b = math.floor(u), math.floor(v); D = sorted(math.hypot(u - i - .15 - .7 * rnd(i, j, seed, 3), v - j - .15 - .7 * rnd(i, j, seed, 4)) for i in range(a - 1, a + 2) for j in range(b - 1, b + 2)); return (D[1] - D[0]) * cell
def engrave(paint, ink=GD, step=4, faces=('north',), v=3.4):
    """金の山形の彫り"""
    def f(q):
        c = (q.w - 1) / 2
        return ramp(ink, v) if q.face in faces and 1 < q.j < q.h - 2 and 1 < q.i < q.w - 2 and (q.j + int(abs(q.i - c))) % step == 0 else paint(q)
    return f
def medal(M, b, name, c, back=BZ, art=SUN9, v=3.9):
    """丸い紋章: 欠けた太陽の外を切り抜く"""
    n = len(art); w = n / M.D; c = np.array(c, float)
    def f(q):
        if q.face not in ('north', 'south'): return None
        i, j = q.i if q.face == 'north' else q.w - 1 - q.i, q.j; r = math.hypot(i - (n - 1) / 2, j - (n - 1) / 2)
        return glowc(v) if q.face == 'north' and art[j][i] == '#' else ramp(back, .2) if r < n * .36 else ramp(GD, 2.2) if art[j][i] == '#' else None
    M.C(b, name, c - [w / 2, w / 2, 1 / M.D / 2], c + [w / 2, w / 2, 1 / M.D / 2], cut(f))
def arccollar(cx, cy, R=(3, 7.4), cols=(LP, TQ, LP), n=15, faces=('north', 'south'), rim=GD):
    """首のまわりの丸い幅広の首飾り (切り抜き)。R: 首の穴と外の半径  cols: 内からの色の帯 (間は金の線)"""
    def f(q):
        if q.face not in faces: return None
        dx, dy = q.x - cx, cy - q.y; r = math.hypot(dx, dy); g = .55; w = (R[1] - R[0] - g) / len(cols)
        if r < R[0] or r > R[1]: return None
        k, m = divmod(r - R[0], w)
        if m < g or k >= len(cols): return ramp(rim, 3 - .8 * (dy < 2) * 0 + (rnd(q.i, q.j) - .5) * .5)
        a = math.degrees(math.atan2(dx, dy)); return ramp(cols[int(k)], 1.5 + 1.1 * (math.floor(a / n + .5) % 2) + (rnd(q.i, q.j) - .5) * .3)
    return cut(f)
def sun(paint, cx, cy, art=SUN9, faces=('north',), v=4.3, **k): return stamp(paint, art, cx, cy, faces, v=v, halo=False, **k)
def bladep(cs=GD, edge_=1, l=0.):
    """曲刀の刃: +X の縁が明るい"""
    def f(q):
        if q.face in ('east', 'west'): return ramp(cs, 3.8 + l if q.face == 'east' else 1.2)
        if q.face not in ('north', 'south'): return ramp(cs, 2)
        u = q.x if q.w > 2 else 0; i = q.i if q.face == 'north' else q.w - 1 - q.i; r = i                    # i=0 が +X 側
        return ramp(cs, (3.7 if r < edge_ else 1.2 if r == q.w - 1 and q.w > 2 else 2.2) + l + (rnd(q.i, q.j // 2, q.n) - .5) * .6)
    return f
KP = [((-.2, 2.4), (-.2, 4.2), 1.5), ((-.3, 3.9), (1.9, 5.3), 1.5), ((1.8, 5), (3, 7.6), 2), ((3, 7.4), (2.9, 10), 2.5), ((2.9, 9.8), (1.3, 12.4), 2.5), ((1.3, 12.2), (-.9, 13.9), 1.75), ((-.9, 13.8), (-2.1, 14.4), .75)]
def khopesh(M, nm, t, H, s=1., cs=GD, grip=LB, dens=None, lift=0., pts=KP, th=.75):
    """鎌形の曲刀: +Y が先、+X が刃。t: 部品名の頭"""
    H = np.array(H, float); g = 1 / (dens or M.D); r = lambda v: max(g, round(v * s / g) * g); A = lambda n, a, z, p, *q: M.C(nm, f'{t}_{n}', H + np.array(a) * s, H + np.array(z) * s, p, *q, dens=dens)
    A('grip', (-.5, -2, -.5), (.5, 1.75, .5), lambda q: ramp(grip, .8 if (q.i + q.j) % 3 == 0 else 1.8)); A('pom', (-.75, -3, -.75), (.75, -1.75, .75), met(cs, .3)); A('guard', (-1.5, 1.5, -.75), (1.5, 2.5, .75), met(cs, .5))
    for k, (p, q, w) in enumerate(pts): seg(M, nm, f'{t}_bl{k + 1}', H + np.array([*p, .02 * (k % 2)]) * s, H + np.array([*q, .02 * (k % 2)]) * s, r(w), r(th) - .03 * (k % 2), bladep(cs, max(1, round(s)), lift), over=.2 * s, dens=dens)
def ribbon(M, name, parent, p, d, L, w=1.25, n=(0, 0, 1), cs=WR, sway=(0, -1, 0), l=0.):
    """漂う布: 2節の骨 name_1, name_2。根元 p から d へ、先は sway へ曲がり、端は切れこみ"""
    P = at_world(M, parent, p); R, _ = world(M, parent); D = basis(d, n); M.bone(name + '_1', parent, fl(P), euler(R.T @ D)); g = 1 / M.D; L1 = round(L * .5 * M.D) / M.D; t = g
    pc = lambda tail: cut(lambda q: None if tail and q.face not in ('up', 'down') and q.y > P[1] + 2 * L1 - 1 and abs(q.x - P[0]) < g * .9 or q.face == 'up' and tail else ramp(cs, 2.6 + l + (rnd(q.j // 3, q.n, 5) - .5) * .9 - (.9 if q.i == q.w - 1 else 0)))
    M.C(name + '_1', name + '_a', P + [-w / 2, 0, -t / 2], P + [w / 2, L1, t / 2], pc(0)); q = P + [0, L1, 0]; e = basis(unitv(np.array(d, float) * .75 + np.array(sway, float) * .6), n); M.bone(name + '_2', name + '_1', fl(q), euler(D.T @ e)); M.C(name + '_2', name + '_b', q + [-w / 2, 0, -t / 2], q + [w / 2, L1, t / 2], pc(1))
def finish(M, fn=None):
    os.makedirs(f'{HERE}/{M.name}', exist_ok=True); settle(M); M.save(f'{HERE}/{M.name}', fn(M) if fn and '--rest' not in sys.argv else ())
    g = f'{HERE}/{M.name}/{M.name}_glow.png'
    if not M.lit: Image.new('RGBA', (M.uv * M.D, M.uvh * M.D)).save(g, optimize=True)
