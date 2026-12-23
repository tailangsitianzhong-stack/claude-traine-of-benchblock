"""翠冠の茨鞭 (いばらむち)。王冠の鍔、葉・翠玉・金冠の節が連なる鞭、水晶の穂先。使い方: python3 build_verdant_whip.py
verdant_whip: 元の絵と同じ S 字 (持ち物欄・地面・額縁)、verdant_whip_hand: 手に持ったときの垂れた形。部品は同じで、節を並べる曲線だけが違う。"""
import math, os, sys
from itemgen import Item, hexc, ramp, rnd
HERE = os.path.dirname(os.path.abspath(__file__)); R_ = lambda *h: [hexc(x) for x in h]; U = 46.0 / 967
EM = R_('#043a22', '#067a40', '#0fb35c', '#36dd80', '#8bf8b4', '#eafff0')                          # 翠玉
LF = R_('#12300f', '#2a5016', '#44761c', '#639a26', '#86bb35', '#abd94c')                          # 葉
DG = R_('#04190f', '#0b3322', '#15502f', '#246b40', '#3c8a55')                                    # 深い緑 (柄・節の芯)
GO = R_('#5a2a08', '#9a5312', '#d08a1e', '#f5b431', '#ffdb68', '#fff2b0')                          # 金
n_ = lambda q, k=0: rnd(q.i, q.j, q.n, k) - .5
side = lambda q: dict(up=.5, down=-.8, west=-.35, east=-.35).get(q.face, 0)
front = lambda q: q.face in ('north', 'south')
edge = lambda q: min(q.i, q.j, q.w - 1 - q.i, q.h - 1 - q.j)                                       # 面の縁から何ドット目か
# ---- 塗り
def leafy(q):                                                                                     # 葉の節: まだらな葉。縁は暗い
    a = rnd(q.i // 2, (q.j + q.i // 3) // 2, q.n, 5); v = 1.5 + 2.4 * a + n_(q) * 1.5 + side(q) * .6
    return ramp(LF, v - (.9 if edge(q) == 0 else 0) + (.5 if q.j <= 1 and edge(q) else 0))
def emblock(q):                                                                                   # 翠玉の節: 四角い枠が重なる面
    e = edge(q); c = (q.i in (0, q.w - 1)) and (q.j in (0, q.h - 1)); lit = (q.i + q.j) < (q.w + q.h) / 2 - 1
    v = (2.6 if lit else 1.9) if e == 0 else (1.0 if not lit else 1.5) if e == 1 else (3.7 if lit else 2.7) if e == 2 else (3.0 + (1.1 if abs((q.i + q.j) - (q.w + q.h) / 2 + 2) < 1.3 else 0) - (.6 if not lit else 0))
    if c or (e == 1 and q.i in (1, q.w - 2) and q.j in (1, q.h - 2)): v = 4.0 if c else 3.6
    return ramp(EM, v + n_(q) * .45 + side(q) * .5)
def dark(q): return ramp(DG, 1.7 + n_(q) * 1.4 + side(q) * .7 + (.8 if (q.j // 2 + q.i // 3) % 2 else 0) - (.8 if edge(q) == 0 else 0))
def gold(q):
    v = 2.7 + n_(q) * .8 + side(q) * 1.1
    if front(q): v += 1.1 if q.j == 0 or q.i == q.w - 1 else -1.2 if q.j == q.h - 1 and q.h > 1 else 0
    return ramp(GO, v)
def panel(q): return ramp(GO, 2.55 + n_(q) * .8 + side(q) * 1.1 + (1.2 if q.j == 0 else 0) + (rnd(q.i // 2, q.j // 2, q.n, 4) - .5) * .9)
def inner(q): return ramp(GO, .9 + n_(q) * .7 + side(q) * .4)                                     # 王冠の奥の暗い金
def joint(q): return ramp(GO, 1.55 + n_(q) * .9 + side(q) * .8 + (.7 if q.i % 3 == 1 else 0))     # 節をつなぐ輪
def gem(q): e = edge(q); return ramp(EM, (1.6 if e == 0 and min(q.w, q.h) > 3 else 3.1) + (.9 if q.lx - q.ly * 0 < 0 and q.ly > 0 else -.3) + n_(q) * .7) if front(q) else ramp(EM, 1.6 + n_(q) * .8)
def thorn(q): return ramp(EM, 1.7 + 2.1 * (q.ly / q.sy + .5) + n_(q) * .7 + side(q) * .5 + (.4 if q.i == 0 else 0))
def thorn_t(q): return ramp(EM, 3.3 + 1.0 * (q.ly / q.sy + .5) + n_(q) * .6 + side(q) * .4)
def leaf(q):                                                                                      # 1枚の葉: 中央に葉脈
    if front(q) and abs(q.lx) < .17: return ramp(LF, 1.0 + n_(q) * .5)
    return ramp(LF, 3.3 + n_(q) * 1.7 + side(q) * .6 + (.6 if q.lx < 0 else -.5) - (.9 if front(q) and q.w > 3 and q.i in (0, q.w - 1) else 0))
def vine(q): return ramp(LF, 2.4 + n_(q) * 1.9 + side(q) * .6 + (.6 if q.i == 0 else 0))
def stem(q): return ramp(LF, .9 + n_(q) * .8)
def wing(q): return ramp(EM, 1.0 + 1.0 * (q.ly / q.sy + .5) + n_(q) * 1.0 + side(q) * .4)
def grip(q):                                                                                      # 柄: 金の点線が斜めに巻く
    c = math.floor((q.lx if front(q) else q.lz) * 2 + 60) + (3 if q.face in ('west', 'east') else 0); m = (c - q.j) % 6
    if m == 0: return ramp(GO, 3.1 + n_(q) * 1.0)
    return ramp(DG, 2.0 + n_(q) * 1.3 + side(q) * .5 - (.9 if m == 1 else 0) + (.5 if front(q) and q.i < q.w * .45 else -.4))
def crystal(q):                                                                                   # 穂先: 左が明るく、割れ目が光る
    t = q.ly / q.sy + .5; a = q.lx / q.sx + .5; v = 2.0 + 1.1 * (a < .5) + 1.0 * t + n_(q) * .9 + side(q) * .4 + (.5 if q.j == 0 else 0)
    if front(q) and rnd(q.i // 2, q.j // 2, q.n, 3) > .72: v -= 1.1
    if front(q) and (q.i == 0 or q.i == q.w - 1): v = max(v, 4.1)
    return ramp(EM, v)
def ridge(q): return ramp(EM, 4.6 + n_(q) * .7 + side(q) * .3)

class Fr:
    """絵の中の1点と向き。v: 右、u: 進む向き、z: 手前と奥。長さはモデルの単位"""
    def __init__(s, M, c, a): s.M, s.c, s.a = M, c, a; s.u = (math.sin(a), math.cos(a)); s.v = (math.cos(a), -math.sin(a))
    def at(s, v, u): return tuple(s.c[i] + s.v[i] * v + s.u[i] * u for i in (0, 1))
    def box(s, name, v, u, w, h, d, paint, z=0, rot=0, **k): return s.M.box(name, (*s.at(v, u), z), (w, h, d), paint, rot=-math.degrees(s.a) + rot, **k)
    def seg(s, name, p, q, w, d, paint, **k): return s.M.seg(name, s.at(*p), s.at(*q), w, d, paint, **k)
    def nib(s, name, p, q, w, d, k=None, light=6, ref=None):                                      # とげ。ref: 絵を共用する (根元, 先)
        m = tuple(a + (b - a) * .55 for a, b in zip(p, q)); r = ref or (None, None); return s.seg(name + '_a', p, m, w, d, thorn, like=r[0], light=light), s.seg(name + '_b', tuple(a + (b - a) * .5 for a, b in zip(p, q)), q, w * .52, d * .55, thorn_t, like=r[1], light=light + 3)
    def leaf(s, name, p, q, w, z=0, d=.34):                                                       # 葉: 軸、根元、腹、先
        w *= 1.2; g = lambda t: tuple(a + (b - a) * t for a, b in zip(p, q)); s.seg(name + '_s', g(0), g(.3), .4, d * .8, stem, z=z); s.seg(name + '_a', g(.2), g(.42), w * .64, d, leaf, z=z, D=3); s.seg(name + '_b', g(.38), g(.72), w, d + .08, leaf, z=z, D=3); s.seg(name + '_c', g(.68), g(.88), w * .6, d, leaf, z=z, D=3); s.seg(name + '_d', g(.86), g(1), w * .28, d * .85, leaf, z=z, D=3)

def handle(M, F):
    """F: 石突の宝石の中心、u は王冠の向き。px は絵の画素"""
    p = U
    M.group = 'grip'; F.box('grip_a', 0, 118 * p, 3.0, 178 * p, 2.2, grip); F.box('grip_b', 0, 118 * p, 2.2, 176 * p, 3.0, grip)
    M.group = 'pommel'; F.box('pommel_gem', 0, 0, 3.9, 3.9, 3.9, emblock, light=8, D=3)
    F.box('collar_a', 0, 47 * p, 3.7, .75, 3.7, gold); F.box('collar_b', 0, -49 * p, 2.7, .95, 2.7, gold); F.box('collar_c', 0, 57 * p, 3.3, .5, 3.35, inner)
    for s, n in ((1, 'r'), (-1, 'l')):                                                            # 横のかぎ飾り
        F.box(f'hook_{n}_a', s * 2.35, 0, .9, 1.9, 1.3, gold); F.box(f'hook_{n}_b', s * 3.05, .95, 1.3, .75, 1.15, gold); F.box(f'hook_{n}_c', s * 3.05, -.95, 1.3, .75, 1.15, gold); F.box(f'hook_{n}_d', s * 3.85, .85, .7, 1.25, 1.0, gold); F.box(f'hook_{n}_e', s * 3.85, -.95, .7, .9, 1.0, gold)
    M.group = 'ribbon'                                                                            # 垂れる蔓 (2本)。重力の向きに下がるので、向きは画面基準
    c = F.at(0, -2.9); W = lambda x, y: (c[0] + x, c[1] + y)
    for k, (P, z) in enumerate((((( -.5, .5), (-1.5, -1.6), (-1.0, -3.0), (-1.9, -4.9)), .35), (((.4, .4), (.8, -1.8), (2.0, -3.0), (2.4, -5.3)), -.35))):
        for j, (a, b) in enumerate(zip(P, P[1:])): M.seg(f'vine_{k}_{j}', W(*a), W(*b), 1.15 + .1 * (j % 2), .5 + .06 * (j % 2), vine, ext=(.15, .15), z=z)
        a, b = P[-2:]; l = math.dist(a, b); u = ((b[0] - a[0]) / l, (b[1] - a[1]) / l)
        for s in (-1, 1): e = (b[0] + u[1] * s * .36, b[1] - u[0] * s * .38); M.seg(f'vine_{k}_f{s}', W(*e), W(e[0] + u[0] * .75, e[1] + u[1] * .75), .4, .5, vine, ext=(.15, 0), z=z * 1.03)
    M.group = 'crown'; b = 243 * p; W2, D2 = 9.0, 5.6                                              # 王冠の帯
    F.box('neck', 0, 206 * p, 5.2, .95, 3.9, gold); F.box('neck_b', 0, 214 * p, 6.4, .5, 4.6, inner)
    F.box('band', 0, b, W2 - .5, 1.7, D2 - .5, panel); F.box('rim_low', 0, b - 1.05, W2 + .35, .72, D2 + .35, gold); F.box('rim_top', 0, b + 1.05, W2 + .1, .6, D2 + .1, gold)
    for z in (1, -1):
        for k, v in enumerate((-3.4, -1.75, 0, 1.75, 3.4)): F.box(f'band_gem{k}_{z}', v, b, 1.35 if k == 2 else .85, .85, .4, gem, z=z * (D2 / 2 - .2), light=12, D=3)
        H = b + 1.35; zz = z * (D2 / 2 - .35)                                                      # 正面と背面の板: 中央が高い山
        for k, (v, w, h) in enumerate(((0, 1.5, 4.6), (1.15, .85, 3.9), (1.95, .8, 3.1), (2.75, .8, 2.3), (3.5, .75, 2.9))):
            for s in ((1, -1) if v else (1,)): F.box(f'wall{k}_{s}_{z}', s * v, H + h / 2 - .1, w, h, .62 + .05 * (k % 2), panel, z=zz)
        F.box(f'cross_a{z}', 0, H + 5.0, 2.3, .95, .85, gold, z=zz); F.box(f'cross_b{z}', 0, H + 5.05, .95, 2.3, .95, gold, z=zz); F.box(f'cross_gem{z}', 0, H + 5.05, .8, .8, 1.25, gem, z=zz, light=12, D=3)
        F.box(f'big_a{z}', 0, H + 1.9, 1.44, 2.6, .95, gem, z=z * (D2 / 2 - .1), light=12, D=4); F.box(f'big_b{z}', 0, H + 1.9, 2.1, 1.8, .85, gem, z=z * (D2 / 2 - .1), light=12, D=4)
        for s in (1, -1): F.leaf(f'crown_leaf{s}_{z}', (s * 1.35, H + .15), (s * 2.75, H + 2.1), 1.05, z=z * (D2 / 2 + .02), d=.3)
        for s in (1, -1):                                                                         # 外へ開く角の柱
            F.seg(f'horn_{s}_{z}_a', (s * 4.15, H - .3), (s * 4.75, H + 3.0), 1.0, .95, gold, z=zz); F.seg(f'horn_{s}_{z}_b', (s * 4.65, H + 2.7), (s * 5.0, H + 4.1), 1.35, 1.2, gold, z=zz); F.seg(f'horn_{s}_{z}_c', (s * 4.98, H + 3.9), (s * 5.2, H + 5.3), .75, .75, gold, z=zz)
    for s in (1, -1):                                                                             # 左右の板と宝石
        F.seg(f'flank_{s}', (s * 4.15, H - .28), (s * 4.55, H + 1.9), .62, 4.4, panel); F.seg(f'flank_t{s}', (s * 4.55, H + 1.7), (s * 4.75, H + 3.0), .55, 1.9, inner); F.seg(f'flank_gem{s}', (s * 4.55, H + .1), (s * 4.95, H + 2.2), .8, 1.3, gem, light=12)
        F.box(f'band_side{s}', s * (W2 / 2 - .2), b, .4, .85, 1.4, gem, light=12)
    M.group = 'leaves'
    for s in (1, -1):
        for k, (e, w, z) in enumerate((((8.3, 2.4), 1.5, .5), ((9.2, -1.2), 1.9, 0), ((6.6, -4.6), 1.9, -.5))): F.leaf(f'big_leaf{s}_{k}', (s * 3.9, b - .6), (s * e[0], b + e[1]), w, z=z, d=.42)
    return F.at(0, b)

# ---- 節の並び (絵の画素の座標, 種類, 進む向きの長さ)。L 葉、E 翠玉、C 金冠の輪、K 芯だけ。末尾の数字は飾り (葉の小枝)
LINKS = [((355, 300), 'L', 74, 0), ((437, 245), 'L', 72, 0), ((512, 190), 'E', 70, 0), ((588, 149), 'C', 58, 3), ((663, 130), 'L', 62, 0), ((740, 129), 'E', 62, 0), ((812, 148), 'L', 60, 0), ((851, 172), 'c', 30, 0), ((885, 206), 'E', 58, 0), ((911, 260), 'L', 56, 1), ((904, 326), 'L', 60, 0), ((864, 396), 'E', 62, 0), ((805, 440), 'L', 62, 0), ((740, 465), 'C', 50, 2), ((675, 484), 'L', 62, 1), ((602, 507), 'E', 62, 0), ((544, 551), 'L', 58, 0), ((514, 607), 'L', 56, 0), ((519, 660), 'c', 30, 0), ((545, 706), 'E', 60, 0), ((601, 741), 'C', 50, 2), ((665, 753), 'L', 62, 0), ((745, 751), 'E', 64, 0), ((820, 724), 'L', 64, 2), ((868, 696), 'K', 40, 0)]
TIP = ((888, 684), (1062, 565))
def chain(M, P, T, tip, root, split=False):
    """P: 節の中心 (モデルの単位), T: 節の向き (ラジアン), tip: 穂先の根元と向き。split: 節ごとにグループを分ける (動く鞭用)"""
    first = {}; ref = {}; X = 3.55; F0 = None
    fr = [Fr(M, p, t) for p, t in zip(P, T)]
    M.group = 'joints'; F = fr[0]; M.seg('root', root, F.at(0, -1.2), 2.7, 2.7, dark)
    for k, (a, b) in enumerate(zip(fr, fr[1:])):
        la, lb = LINKS[k][2] * U / 2 - .15, LINKS[k + 1][2] * U / 2 - .15; p, q = a.at(0, la), b.at(0, -lb)
        if split:                                                                                 # つなぎ目を折れ目で2つに分ける
            m = tuple((i + j) / 2 for i, j in zip(p, q)); e = a.at(0, la - .3), b.at(0, .3 - lb); M.group = f'link_{k}'; M.seg(f'joint_{k}', e[0], m, 2.3, 2.3, joint, ext=(0, .35)); M.group = f'link_{k + 1}'; M.seg(f'joint_{k}b', m, e[1], 2.2, 2.2, joint, ext=(.35, 0))
        elif math.dist(p, q) > .25: M.seg(f'joint_{k}', p, q, 2.3, 2.3 + .05 * (k % 2), joint, ext=(.3, .3))
        M.box(f'pin_{k}', (*[(i + j) / 2 for i, j in zip(p, q)], 0), (1.9, 1.9, 1.9 + .05 * (k % 2)), joint, rot=-math.degrees((a.a + b.a) / 2) if abs(a.a - b.a) < 3 else 0, like=first.setdefault(('pin', k % 2), None) or None)
        first[('pin', k % 2)] = first[('pin', k % 2)] or M.cubes[-1]
    M.group = 'links'; cnt = dict(L=0, E=0, C=0, c=0, K=0)
    for k, (F, (_, kind, ln, orn)) in enumerate(zip(fr, LINKS)):
        L = ln * U; i = cnt[kind]; cnt[kind] += 1
        if split: M.group = f'link_{k}'
        if kind in 'LE':
            key = (kind, round(L, 2), i % 2); b = F.box(f'{dict(L="leaf", E="gem")[kind]}_{k}', 0, 0, X, L, X, leafy if kind == 'L' else emblock, light=7 if kind == 'E' else 0, D=3, like=first.get(key)); first.setdefault(key, b)
            for s in (1, -1):                                                                     # とげ: 上下に1本ずつ、手前と奥は交互
                o = .35 * (1 if (k + (s > 0)) % 2 else -1); r = F.nib(f'thorn_{k}_{s}', (s * (X / 2 - .1), o), (s * (X / 2 + 1.75), o + .5), 1.25, 1.2, ref=ref.get('n')); ref.setdefault('n', r)
            for s in ((1, -1) if kind == 'L' else ()):
                b = F.box(f'thornz_{k}_{s}', .2 * s, .3, 1.15, 1.15, 1.1, thorn, z=s * (X / 2 + .4), light=6, like=ref.get('z')); ref.setdefault('z', b); b = F.box(f'thornz_{k}_{s}t', .2 * s, .45, .6, .6, .9, thorn_t, z=s * (X / 2 + 1.2), light=9, like=ref.get('zt')); ref.setdefault('zt', b)
        if kind in 'CK': b = F.box(f'core_{k}', 0, 0, 2.95, L, 2.95, dark, D=3)
        if kind in 'Cc':                                                                          # 金冠の輪: 帯と8本の歯
            sgn = 1 if kind == 'C' else -1; u0 = -L / 2 + .55 if kind == 'C' else .1; Y = 3.9 if kind == 'C' else 4.05; key = 'ring' + kind; b = F.box(f'ring_{k}', 0, u0, Y, 1.0, Y, gold, like=first.get(key)); first.setdefault(key, b); g = Y / 2 - .37
            for a in (-1, 0, 1):
                for c in (-1, 0, 1):
                    if a or c: h = 1.15 if a and c else .85; kk = (key, bool(a and c)); b = F.box(f'tooth_{k}_{a}{c}', a * g, u0 + sgn * (.4 + h / 2), .64, h, .64, gold, z=c * g, like=first.get(kk)); first.setdefault(kk, b)
        for j in range(orn if orn < 3 else 3):                                                    # 小枝の葉
            s, e, w = (((1, (2.9, 2.0), 1.3), (1, (3.0, -.9), 1.0)) if orn == 1 else ((1, (3.2, .9), 1.35), (1, (2.2, -1.3), .95)) if orn == 2 else ((-1, (3.3, 1.3), 1.35), (1, (3.3, 1.5), 1.35), (1, (2.6, -1.0), .95)))[j]; F.leaf(f'sprig_{k}_{j}', (s * 1.5, .2), (s * (1.5 + e[0]), .2 + e[1]), w, z=.4 - .4 * j)
    # ---- 穂先
    F = Fr(M, tip[0], tip[1]); M.group = 'tip'
    F.box('tip_core', 0, .0, 2.6, 1.6, 2.6, dark, D=3); F.box('tip_ring', 0, .95, 4.6, 1.15, 3.4, gold); F.box('tip_plate', 0, 1.7, 2.6, 1.3, 2.7, gold)
    for s in (1, -1):
        F.seg(f'tip_horn{s}_a', (s * 1.9, 1.1), (s * 3.0, 2.1), 1.1, 1.7, gold); F.seg(f'tip_horn{s}_b', (s * 2.9, 1.8), (s * 3.1, 3.4), .85, 1.35, gold); F.seg(f'tip_horn{s}_c', (s * 3.1, 3.1), (s * 3.75, 4.5), .6, 1.0, gold)
        F.seg(f'tip_wing{s}_a', (s * .9, 2.2), (s * 2.0, 4.2), 1.1, .8, wing); F.seg(f'tip_wing{s}_b', (s * 1.8, 3.6), (s * 2.5, 5.6), .85, .65, wing); F.seg(f'tip_wing{s}_c', (s * 1.2, 3.6), (s * 1.6, 5.4), .8, .7, wing); F.seg(f'tip_wing{s}_d', (s * 2.4, 5.3), (s * 2.2, 6.4), .45, .5, wing)
    for k, (w, a, b, d) in enumerate(((1.7, 2.6, 9.9, 1.35), (2.7, 3.9, 9.0, 1.15), (3.5, 5.0, 8.0, .95), (1.0, 9.6, 10.75, 1.0))): F.box(f'blade_{k}', 0, (a + b) / 2, w, b - a, d, crystal, light=13, D=3)
    F.box('blade_ridge', 0, 8.2, .4, 4.2, 1.6, ridge, light=15); F.seg('blade_vein_r', (0, 7.4), (1.25, 8.0), .22, 1.42, ridge, light=15); F.seg('blade_vein_l', (0, 6.6), (-1.35, 7.5), .22, 1.42, ridge, light=15)
    F.box('tip_stud', 0, 1.75, 1.75, 1.75, 3.25, gold, rot=45); F.box('tip_stud_gem', 0, 1.75, 1.0, 1.0, 3.6, gem, light=13, rot=45, D=3); F.box('tip_stud2', 0, 4.25, 1.75, 1.75, 2.2, gold, rot=45); F.box('tip_stud2_gem', 0, 4.25, 1.0, 1.0, 2.55, gem, light=13, rot=45, D=3); F.box('tip_rod', 0, 3.0, .7, 1.8, 2.05, gold); F.box('tip_rod2', 0, 5.8, .6, 1.7, 1.75, gold); F.box('tip_rod3', 0, 6.5, 1.1, .5, 1.85, gold)

def catmull(P, n=24):
    P = [(2 * P[0][0] - P[1][0], 2 * P[0][1] - P[1][1]), *P, (2 * P[-1][0] - P[-2][0], 2 * P[-1][1] - P[-2][1])]; D = []
    for a, b, c, d in zip(P, P[1:], P[2:], P[3:]):
        for k in range(n): t = k / n; D.append(tuple(.5 * (2 * b[i] + (c[i] - a[i]) * t + (2 * a[i] - 5 * b[i] + 4 * c[i] - d[i]) * t * t + (3 * b[i] - a[i] - 3 * c[i] + d[i]) * t ** 3) for i in (0, 1)))
    D.append(P[-2]); S = [0]
    for a, b in zip(D, D[1:]): S.append(S[-1] + math.dist(a, b))
    return D, S
def along(D, S, s):                                                                               # 曲線の上で長さ s の点と向き
    j = min(max(1, sum(x < s for x in S)), len(S) - 1); f = (s - S[j - 1]) / (S[j] - S[j - 1]); a, b = D[j - 1], D[j]; p = tuple(a[i] + (b[i] - a[i]) * f for i in (0, 1)); g = D[max(0, j - 6)], D[min(len(D) - 1, j + 5)]; return p, math.atan2(g[1][0] - g[0][0], g[1][1] - g[0][1])
I = lambda q: ((q[0] - 573) * U, (812 - q[1]) * U)
A0 = math.atan2(147, 240)                                                                         # 柄の傾き (上から時計回り)

def finish(M, name): G = list(dict.fromkeys(c['group'] for c in M.cubes)); M.cubes.sort(key=lambda c: G.index(c['group'])); os.makedirs(f'{HERE}/{name}', exist_ok=True); return M.save(f'{HERE}/{name}')
def hold(M, r, s, hand, grip, tilt=0):
    """grip: 握りの位置 (作るときの座標)。tilt: 柄の傾き (度) を打ち消す"""
    from itemgen import rot
    r = (r[0], r[1], r[2] + tilt); v = rot(*r) @ (M.conv((*grip, 0)) - 8) * s; return dict(rotation=[round(a, 2) for a in r], translation=[round(float(a - b), 2) for a, b in zip(hand, v)], scale=[s] * 3)
def flat():
    M = Item('verdant_whip', tex=128, oy=-10.4, D=2); H = Fr(M, I((163, 635)), A0); root = handle(M, H); D, S = catmull([I((318, 352))] + [I(l[0]) for l in LINKS] + [I((905, 672))]); P, T = [], []
    for l in LINKS:
        c = I(l[0]); j = min(range(len(D)), key=lambda j: math.dist(D[j], c)); p, t = along(D, S, S[j]); P.append(c); T.append(t)
    chain(M, P, T, (I(TIP[0]), math.atan2(TIP[1][0] - TIP[0][0], TIP[0][1] - TIP[1][1])), root); g = H.at(0, 118 * U); d = math.degrees(A0); n = dict(translation=[0, 0, 0])
    t = hold(M, (0, -90, 10), .85, (0, -1.3, 1.4), g, d); f = hold(M, (0, -62, 18), .42, (.6, -.6, -.35), g, d)
    M.display = dict(thirdperson_righthand=t, thirdperson_lefthand=t, firstperson_righthand=f, firstperson_lefthand=f, gui=M.fit((14, -20, 0)), ground=dict(rotation=[0, 0, 0], translation=[0, 3, 0], scale=[.42] * 3), fixed=dict(n, rotation=[0, 180, 0], scale=[.56] * 3), on_shelf=dict(n, rotation=[0, 180, 0], scale=[.42] * 3))
    return M
def straight(M):
    """まっすぐ伸ばした鞭 (動く鞭用)。握りが y=0。戻り値: 折れ目の高さ (最後は穂先の根元)"""
    root = handle(M, Fr(M, (0, -118 * U), 0)); D0, S0 = catmull([I(l[0]) for l in LINKS]); s = [S0[min(range(len(D0)), key=lambda j: math.dist(D0[j], I(l[0])))] for l in LINKS]; y0 = 17.4 - 118 * U; end = s[-1] + math.dist(I(LINKS[-1][0]), I(TIP[0]))
    Y = [y0 + v for v in s]; M.group = 'link_0'; chain(M, [(0, y) for y in Y], [0] * len(Y), ((0, y0 + end), 0), root, True); h = [l[2] * U / 2 - .15 for l in LINKS]; return [(a + ha + b - hb) / 2 for a, b, ha, hb in zip(Y, Y[1:], h, h[1:])] + [y0 + end - .8]
LIE = [(0, 11.8), (.3, 17), (.4, 21.5), (-2.4, 25.6), (-7.2, 26.0), (-10.9, 22.6), (-12.0, 17), (-12.2, 9), (-12.4, 1), (-12.5, -7), (-12.2, -14), (-11.0, -21), (-7.6, -26.5), (-3, -31), (1, -34)]    # 手持ちの曲線 (v, u)。柄が前を向くので -v が下
def held():
    M = Item('verdant_whip_hand', tex=128, oy=10.5, D=2, k=.72); H = Fr(M, (4.5, 0), 0); root = handle(M, H); D0, S0 = catmull([I(l[0]) for l in LINKS]); s0 = []
    for l in LINKS: c = I(l[0]); s0.append(S0[min(range(len(D0)), key=lambda j: math.dist(D0[j], c))])
    end = s0[-1] + math.dist(I(LINKS[-1][0]), I(TIP[0])); D, S = catmull([H.at(*p) for p in LIE]); off = 5.6; f = min(1, (S[-1] - off) / end); print('曲線の長さ', round(S[-1], 1), '節の長さ', round(end + off, 1), '縮み', round(f, 3))
    Q = [along(D, S, off + s * f) for s in s0]; t = along(D, S, off + end * f); chain(M, [q[0] for q in Q], [q[1] for q in Q], t, root); g = H.at(0, 118 * U); n = dict(translation=[0, 0, 0])
    lo, hi = min(c['a'][1] for c in M.cubes), max(c['z'][1] for c in M.cubes); M.k = round(47.2 / (hi - lo), 3); M.oy = 8 - (lo + hi) / 2; print('縮尺', M.k)      # 座標の上限に収め、持ち方の拡大率で戻す
    t = hold(M, (0, -90, 4), round(.85 / M.k, 3), (.9, -1.3, 1.4), g); f = hold(M, FP, round(.42 / M.k, 3), (-.9, -.4, -.35), g)
    M.display = dict(thirdperson_righthand=t, thirdperson_lefthand=t, firstperson_righthand=f, firstperson_lefthand=f, gui=M.fit((14, -20, 0)), ground=dict(rotation=[0, 0, 0], translation=[0, 3, 0], scale=[.45] * 3), fixed=dict(n, rotation=[0, 180, 0], scale=[.6] * 3), on_shelf=dict(n, rotation=[0, 180, 0], scale=[.45] * 3))
    return M
FP = (0, 118, -18)
if __name__ == '__main__':
    for n, f in dict(verdant_whip=flat, verdant_whip_hand=held).items():
        if not sys.argv[1:] or n in sys.argv[1:]: finish(f(), n)
