"""霧幻の回廊 (mist_corridor) の敵と置物に共通の色・塗り・部品。金具・紋章・布は時計塔 (clock.py) と王の試練回廊 (trial.py) と同じで、灯籠・樹脂・枝角・霧の帯を足す。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(HERE); sys.path[:0] = [HERE, TOP, TOP + '/trial_corridor']
from trial import *
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE]
RS = [(84, 36, 14), (134, 64, 20), (190, 104, 30), (232, 152, 54), (255, 206, 116)]                                # 樹脂
FX_ = [(98, 94, 92), (142, 137, 133), (182, 176, 170), (214, 209, 202), (242, 238, 232)]                          # 狐の面の銀白
MC = [(48, 36, 28), (76, 58, 42), (106, 84, 58), (138, 112, 78), (174, 146, 106)]                                 # 金茶の上着
SL = [(128, 120, 116), (172, 165, 159), (207, 202, 195), (233, 229, 223), (250, 248, 244)]                        # 白い袖
RB = [(110, 46, 34), (156, 70, 50), (196, 102, 72), (228, 146, 108)]                                              # 赤橙の帯
FG = [(36, 37, 30), (55, 56, 44), (77, 76, 59), (102, 98, 77), (130, 124, 100)]                                   # 灰緑のぼろ布
SW = [(84, 64, 34), (122, 96, 54), (158, 128, 76), (190, 160, 102), (218, 190, 134)]                              # 麦わら
HT = [(108, 92, 64), (150, 132, 94), (188, 170, 128), (218, 202, 162), (240, 230, 200)]                           # 生成りの頭巾
HK = [(32, 23, 19), (50, 36, 30), (72, 52, 42), (96, 71, 57), (124, 96, 78)]                                      # 焦げ茶の体
AN = [(62, 46, 35), (94, 71, 53), (126, 98, 74), (160, 130, 100), (192, 164, 132)]                                # 枝角
FU = [(38, 27, 21), (58, 41, 31), (82, 59, 43), (108, 80, 59)]                                                    # 毛皮・樹皮
RG = [(48, 45, 49), (70, 65, 69), (98, 91, 94), (130, 122, 124), (166, 158, 160)]                                 # 灰の深衣
VL = [(168, 104, 70), (206, 144, 104), (234, 182, 140), (248, 214, 180), (255, 238, 216)]                         # 橙の薄衣・霧
VG = [(98, 82, 78), (134, 113, 105), (168, 144, 130), (200, 175, 156), (230, 208, 186)]                              # 灰みの薄衣
BG = [(60, 46, 31), (97, 75, 47), (140, 111, 69), (184, 151, 96), (222, 194, 138)]                                # 古い青銅色の金
SI = [(60, 62, 70), (100, 103, 113), (146, 150, 161), (194, 198, 208), (238, 240, 246)]                           # 細剣の鋼
CY = [(34, 92, 132), (60, 150, 196), (128, 210, 236), (214, 246, 255)]                                            # 火の芯の青
SUN13 = ['......#......', '.#....#....#.', '..#.......#..', '....#####....', '...##...##...', '...#.....#...', '##.#.....#.##', '...#.....#...', '...##...##...', '....#...#....', '..#.......#..', '.#.........#.', '.............']   # 欠けた太陽: 下が欠けた輪と光条
brz = lambda l=0., w=1.: met(BG, l, w); stw = lambda l=0.: grain(SW, l)
def res(l=0., g=.14, cs=RS):
    """樹脂: 飴のようなむら。明るい所は光る"""
    def f(q):
        e, t, b = edge(q); n = noise(q, 3, 4); v = 1.9 + l + (n - .5) * 1.7 + (rnd(q.i, q.j, q.n) - .5) * .4 + (.7 if t == 0 or q.face == 'up' else -.7 if b == 0 or q.face == 'down' else 0)
        return glowc(3.4 + 1.2 * rnd(q.i, q.j)) if n > 1 - g - .1 and min(q.w, q.h) > 2 else ramp(cs, v)
    return f
def hem_(p, cs=BG, w=1, sides='sb', v=2.7):
    """縁に金の線"""
    def f(q):
        if q.face in ('up', 'down'): return p(q)
        e, t, b = edge(q); m = min(e if 's' in sides and q.w > 2 * w else 99, b if 'b' in sides else 99, t if 't' in sides else 99); return ramp(cs, v + (rnd(q.i, q.j) - .5) * .7) if m < w else p(q)
    return f
def fili(p, cs=BG, v=2.6, k=.2, seed=0):
    """布の彫り模様: 小さな渦と点"""
    G = ['.##..', '#..#.', '#.#..', '#....', '.##.#']
    def f(q):
        if q.face in ('up', 'down'): return p(q)
        i, j = q.i % 6, q.j % 6; return ramp(cs, v + (rnd(q.i, q.j) - .5) * .5) if i < 5 and j < 5 and G[j][i if (q.i // 6 + q.j // 6 + seed) % 2 else 4 - i] == '#' and rnd(q.i // 6, q.j // 6, seed, 5) > k else p(q)
    return f
def taper(p, y0, y1, cx=0., half=None, hem=None):
    """先のとがった布: y0 が先"""
    def f(q):
        if q.face not in ('north', 'south'): return None if q.face == 'down' or q.y < y1 else p(q)
        h = half if half is not None else q.w / 4; a = abs(q.x - cx) - h * min(1, max(0, (q.y - y0) / max(.01, y1 - y0))); return None if a > 0 else ramp(hem, 2.8) if hem and a > -.5 else p(q)
    return cut(f)
def veil(y0, y1, l=0., seed=0, hem=True, k=.45):
    """薄衣: 上は灰み、裾 (y0) へ行くほど橙に染まる。縦のひだ"""
    def f(q):
        u = (q.y - y0) / (y1 - y0) + (noise(q, 4, 7) - .5) * .35; v = 1.9 + l + (rnd(q.i // 2, q.n, seed) - .5) * 1.5 + (rnd(q.i // 2, q.j // 6, seed) - .5) * .6
        if hem and q.face not in ('up', 'down') and edge(q)[0] == 0 and q.w > 4: return ramp(HT, 3)
        return mix(ramp(VL, v), ramp(VG, v), min(1, max(0, (u - .12) / k)))
    return f
def haze(cs=VL, thin=.4, lo=1.):
    """薄い霧の帯: 端ほど抜ける"""
    def f(q):
        if q.face not in ('north', 'south'): return None
        u = abs((q.j + .5) / q.h - .5) * 2 if q.h <= q.w else abs((q.i + .5) / q.w - .5) * 2; n = noise(q, 3.2, 5)
        return None if n < thin * (.35 + u) or (u > .6 and rnd(q.i // 2, q.j, q.n) > .6) else ramp(cs, lo + 2.6 * n - .5 * u)
    return cut(f)
def swirl(M, b, name, c, R, Y, A, n, h, cs=VL, t=.5, dens=None, thin=.4):
    """体や足元を巻く霧の帯。R, Y, A: 半径・高さ・角度の (始め, 終わり)"""
    P = [np.array([c[0] + (R[0] + (R[1] - R[0]) * k / n) * math.sin(math.radians(A[0] + (A[1] - A[0]) * k / n)), Y[0] + (Y[1] - Y[0]) * k / n, c[2] - (R[0] + (R[1] - R[0]) * k / n) * math.cos(math.radians(A[0] + (A[1] - A[0]) * k / n))]) for k in range(n + 1)]; g = 1 / (dens or M.D)
    for k, (p, q) in enumerate(zip(P, P[1:])):
        m = (p + q) / 2; w = max(2 * g, round(h * (.45 + .55 * math.sin(math.pi * (k + .7) / (n + .4))) / g) * g); L = round(float(np.linalg.norm(q - p)) / g + 1) * g; o = fl(m); nr = np.array([m[0] - c[0], 0, m[2] - c[2]]); d = unitv(q - p)
        side = np.cross(d, nr); side = unitv(side if side[1] > 0 else -side); M.C(b, f'{name}_{k + 1}', (o[0] - L / 2, o[1] - w / 2, o[2] - t / 2), (o[0] + L / 2, o[1] + w / 2, o[2] + t / 2), haze(cs, thin), euler(basis(side, nr)), o, dens=dens)
def sseg(M, b, n, p, q, w, t, paint, over=.4, nrm=(0, 0, 1), dens=None):
    """左右対称の seg"""
    p, q = np.array(p, float), np.array(q, float); L = float(np.linalg.norm(q - p)); o = fl(p); M.S(b, n, (o[0] - w / 2, o[1] - over, o[2] - t / 2), (o[0] + w / 2, o[1] + L + over, o[2] + t / 2), paint, euler(basis(q - p, nrm)), o, **({} if dens is None else dict(dens=dens)))
def antlers(M, b, name, P, W, paint=None, over=None):
    """左右の枝角。P: 枝ごとの点の列、W: 枝ごとの太さの列"""
    for i, (pts, ws) in enumerate(zip(P, W)):
        for k, (p, q) in enumerate(zip(pts, pts[1:])): sseg(M, b, f'{name}_{i + 1}{"abcdef"[k]}', p, q, ws[k], ws[k], paint(k / max(1, len(pts) - 2)) if paint else grain(AN, .1 + .3 * k), ws[k] * .3 if over is None else over)
def lamp(M, b, name, c, s=1., cs=BG, dens=None):
    """吊り灯籠 (輪・屋根・火袋・底)。c: 吊り元。火袋の角に柱"""
    x, y, z = c; g = 1 / (dens or M.D); R = lambda v: max(g, round(v * s / g) * g); m = met(cs, .1); w, h = R(2.5), R(2.75); y2 = y - R(1.); n0 = len(M.cubes)
    ring = cut(lambda q: None if q.face not in ('north', 'south') or min(edge(q)[0], edge(q)[1]) else ramp(cs, 2.8))
    M.C(b, name + '_ring', (x - R(.75), y2, z - g / 2), (x + R(.75), y, z + g / 2), ring, dens=dens); r = R(1.75); y3 = y2 - R(.75); M.C(b, name + '_roof', (x - r, y3, z - r), (x + r, y2, z + r), m, dens=dens)
    def pane(q):
        if q.face in ('up', 'down'): return ramp(cs, 1)
        return ramp(cs, 1.5) if edge(q)[0] == 0 or q.w >= 7 and q.i in ((q.w - 1) // 2, q.w // 2) and q.j % 4 != 1 else glowc(4.9 - 2 * abs((q.j + .5) / q.h - .55) - .5 * rnd(q.i, q.j))
    M.C(b, name + '_fire', (x - w / 2, y3 - h, z - w / 2), (x + w / 2, y3, z + w / 2), pane, dens=dens); r = R(1.5); M.C(b, name + '_base', (x - r, y3 - h - R(.5), z - r), (x + r, y3 - h, z + r), m, dens=dens)
    M.lamps = getattr(M, 'lamps', {}); k = (s, cs[0], dens)
    if k in M.lamps:
        for i in range(4): M.cubes[n0 + i]['mirror_of'] = M.lamps[k] + i; M.cubes[n0 + i]['same'] = True
    else: M.lamps[k] = n0
def hexa(M, b, name, c, a, h, paint, dens=None, rot0=0.):
    """六角の柱: 60 度ずつ回した箱3つ。a: 中心から面まで  c: 底の中心"""
    c = fl(c); g = 1 / (dens or M.D); w = round(2 * a * math.tan(math.pi / 6) / g + .49) * g
    for k in range(3): d = .03 * k; M.C(b, f'{name}_{"abc"[k]}', (c[0] - w / 2, c[1] + d, c[2] - a), (c[0] + w / 2, c[1] + h - d, c[2] + a), paint, (0, rot0 + 60 * k, 0), c, dens=dens); share(M, (name, a, h))
def sidep(p):
    """横倒しに持つ武器用: 下の面も暗くしない"""
    def f(q):
        if q.face == 'down': q.face = 'south'; c = p(q); q.face = 'down'; return c
        return p(q)
    return f
def blob(M, b, name, c, w, h, r=(0, 0, 0), l=.6, n=(0, 0, -1)):
    """垂れて固まった樹脂の粒: 大小2段"""
    c = np.array(c, float); M.C(b, name + '_a', c - [w / 2, h / 2, .75], c + [w / 2, h / 2, .75], res(l, .4), r, fl(c)); v = max(.5, round(w * M.D * .5) / M.D); M.C(b, name + '_b', c + [-v / 2, -h / 2 - round(h * .5 * M.D) / M.D, -.5], c + [v / 2, -h / 2 + .25, .5], res(l - .3, .3), r, fl(c))
def snap(M):
    """切り抜きのある部品の大きさを、ドットの倍数にそろえる"""
    for c in M.cubes:
        D = c.get('dens') or M.D
        if not getattr(c['paint'], 'cut', 0): continue
        for i in range(3):
            v = c['z'][i] - c['a'][i]; w = max(1, round(v * D + 1e-6)) / D
            if abs(v - w) > 1e-3:
                if i == 1: c['z'][1] = round(c['a'][1] + w, 4)
                else: m = (c['a'][i] + c['z'][i]) / 2; c['a'][i], c['z'][i] = round(m - w / 2, 4), round(m + w / 2, 4)
def finish(M, fn=None):
    snap(M); os.makedirs(f'{HERE}/{M.name}', exist_ok=True); settle(M); M.save(f'{HERE}/{M.name}', fn(M) if fn and '--rest' not in sys.argv else ()); print('部品', len(M.cubes))
