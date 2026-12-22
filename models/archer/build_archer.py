#!/usr/bin/env python3
"""ミニアーチャーの .bbmodel とテクスチャを生成する。

座標: 正面 -Z / +X がキャラの右 / 16 ユニット = 1 ブロック / 回転は ZYX 順。
テクスチャは UV 128x128 に対して画像 256x256 (1 ユニット = 2 ドット)。
"""
import base64, io, json, math, os, uuid
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
UV, D = 128, 2          # UV サイズ, 1ユニットあたりのドット数
NS = uuid.UUID('6f1d3c1e-0000-4000-8000-00000000a3c4')
uid = lambda s: str(uuid.uuid5(NS, s))

# ---------------------------------------------------------------- 色
P = dict(
    g_hi=(122, 162, 100), g_l=(100, 142, 84), g=(80, 118, 68), g_d=(60, 92, 54), g_dd=(42, 66, 40), g_k=(26, 40, 24),
    trim=(160, 180, 116), trim_d=(130, 150, 92),
    h_l=(222, 134, 82), h=(200, 108, 66), h_m=(182, 90, 56), h_d=(156, 70, 48), h_dd=(122, 50, 38),
    s=(252, 216, 186), s_d=(232, 184, 152), s_dd=(196, 146, 120), blush=(240, 178, 160),
    lash=(50, 18, 18), iris=(120, 58, 40), iris_l=(146, 78, 52), white=(252, 250, 248), grey=(226, 218, 218), brow=(160, 68, 50),
    l_l=(160, 106, 70), l=(132, 84, 54), l_m=(112, 68, 44), l_d=(88, 52, 34), l_dd=(62, 36, 26),
    t_l=(226, 212, 176), t=(190, 164, 116), t_d=(158, 130, 86), w=(236, 226, 204), w_d=(206, 192, 164),
    au_l=(240, 200, 108), au=(210, 158, 66), au_d=(162, 112, 44), pants=(74, 54, 42), pants_d=(52, 38, 32),
    lf_l=(168, 206, 88), lf=(128, 172, 60), lf_d=(88, 128, 42), wd_l=(166, 112, 66), wd=(136, 90, 54), wd_d=(104, 66, 40),
    teal=(62, 138, 112), teal_d=(44, 106, 88), fw=(232, 228, 208), string=(196, 188, 172), red=(158, 84, 66), red_d=(126, 58, 48),
)
def rnd(*a):
    h = 2166136261
    for v in a:
        h = ((h ^ (int(math.floor(v)) & 0xffffffff)) * 16777619) & 0xffffffff
        h ^= h >> 13
    return (h & 0xffff) / 65536
def mix(a, b, t): return tuple(int(round(p + (q - p) * t)) for p, q in zip(a, b))
def mul(c, k):
    k = min(k, 255 / max(c))                                     # 色相が変わらないように上限で止める
    return tuple(max(0, min(255, int(round(v * k)))) for v in c)

# 塗り関数の引数 q: face, x,y,z (ドット中心の回転前座標), i,j (面の左上からのドット), w,h (面のドット数), n (キューブ番号)
class Q:
    __slots__ = 'face x y z i j w h n'.split()

def ramp(cols, cell=(2, 3), edge=True):
    """手塗り風: 大きめの色むら + 上端を明るく、下端を暗く。cols は明るい順に3色。"""
    def f(q):
        r = rnd(q.i // cell[0], q.j // cell[1], q.n, ord(q.face[0]))
        c = cols[1]
        if r < .22: c = mix(cols[1], cols[0], .55)
        elif r > .78: c = mix(cols[1], cols[2], .55)
        if edge and q.h >= 3 and q.face not in ('up', 'down'):
            if q.j == 0: c = mix(c, cols[0], .6)
            elif q.j == q.h - 1: c = mix(c, cols[2], .7)
        if q.face == 'up': c = mix(c, cols[0], .4)
        if q.face == 'down': c = cols[2] if cols[0] != P['s'] else cols[1]
        return c
    return f
def R(*names, **k): return ramp([P[n] for n in names], **k)
def solid(n): return lambda q: P[n]

LEATHER, LEATHER_D = R('l_l', 'l', 'l_d'), R('l', 'l_m', 'l_dd')
GOLD, SKIN = R('au_l', 'au', 'au_d', cell=(1, 1)), R('s', 's', 's_d')
WOOD, LEAF = R('wd_l', 'wd', 'wd_d', cell=(1, 3)), R('lf_l', 'lf', 'lf_d', cell=(1, 1))
TAN, PANTS = R('t_l', 't', 't_d'), R('pants', 'pants', 'pants_d')
CLOTH, CLOTH_D = R('g_l', 'g', 'g_d'), R('g_d', 'g_dd', 'g_k', cell=(3, 4))

# ---------------------------------------------------------------- 組み立て
bones, cubes = {}, []
def bone(name, parent, origin, rot=(0, 0, 0)):
    bones[name] = dict(name=name, parent=parent, origin=list(origin), rot=list(rot))
def C(b, name, a, z, paint, rot=(0, 0, 0), origin=None, inflate=0.0):
    a, z = [round(v, 4) for v in a], [round(v, 4) for v in z]
    assert all(q > p for p, q in zip(a, z)), name
    cubes.append(dict(bone=b, name=name, a=a, z=z, paint=paint, rot=list(rot), origin=list(origin or bones[b]['origin']), inflate=inflate))
def S(b, name, a, z, paint, rot=(0, 0, 0), origin=None, **k):
    """左右対称に2つ。引数は +X (キャラの右) 側。"""
    C(b, name + '_right', a, z, paint, rot, origin, **k)
    o = origin and (-origin[0], origin[1], origin[2])
    C(b, name + '_left', (-z[0], a[1], a[2]), (-a[0], z[1], z[2]), paint, (rot[0], -rot[1], -rot[2]), o, **k)

bone('root', None, (0, 0, 0))
bone('body', 'root', (0, 4, 0))
bone('head', 'body', (0, 9.5, 0))
bone('hood_tip', 'head', (0, 19, 5))
bone('feather', 'head', (-6.5, 16.5, -1.5), (42, 0, 12))
bone('closed_eyes', 'head', (0, 10, 0))
bone('cape', 'body', (0, 9, 2.25), (-3.5, 0, 0))
bone('cape_lower', 'cape', (0, 5, 2.5))
bone('quiver', 'body', (-4.2, 5.75, 5.2), (7, 0, 41))
bone('skirt', 'body', (0, 5, 0))
bone('left_arm', 'body', (-4, 8.75, 0), (0, 0, -9))

# ---- 顔: 16x16 ドット。上の行から。
FACE = [
    'hhhhhhhhhhhhhhhh', 'hhhhhhhhhhhhhhhh', 'hhhhhhhhhhhhhhhh', 'dddddddddddddddd',
    'dddddddddddddddd', 'dddddddddddddddd', 'hssbbbssssbbbssh', 'hssssssssssssssh',
    'hsKKKKssssKKKKsh', 'hKKWKKssssKKWKKh', 'hKgWKKssssKKWgKh', 'hsgWIIssssIIWgsh',
    'hsgWiissssiiWgsh', 'hsssssssssssssSh'.replace('S', 's'), 'hpppssssssssppph', 'hpppssssssssppph']
FC = dict(h='h_d', d='s_d', s='s', b='brow', K='lash', W='white', g='grey', I='iris', i='iris_l', p='blush')
FACE_CLOSED = {8: None}
def face(q):
    if q.face == 'north': return P[FC[FACE[q.j][q.i]]]
    if q.face == 'down': return P['s_dd']
    return P['h_dd']
def closed(q):
    """petted 用の閉じた目。普段は頭の中に隠れている。"""
    if q.face != 'north': return None
    c = FACE[q.j + 8][q.i]
    col = P['s'] if c in 'KWgIi' else P[FC[c]]
    e = q.i if q.i < 8 else 15 - q.i
    if (q.j, e) in {(2, 2), (2, 3), (2, 4), (3, 1), (3, 5)}: col = P['lash']
    return col

C('head', 'head_base', (-4, 10, -4), (4, 18, 4), face)
C('closed_eyes', 'closed_eyes_overlay', (-4, 10, -3.75), (4, 14, -3.25), closed)
C('body', 'neck', (-1, 9, -1), (1, 10.5, 1), R('s_d', 's_dd', 's_dd'))

# ---- 髪: フードの開口部を埋める
def hair(q):
    ax = abs(q.x)
    c = mix(P['h'], P['h_m'], rnd(math.floor(q.x + 40), 7))
    if q.face == 'north':
        hl = 15.75 + .5 * int(rnd(math.floor(q.x * 2 + 50), 13) * 2.6)
        if ax < 4 and hl - .3 < q.y < hl + (.8 if rnd(math.floor(q.x + 50), 4) > .5 else .3): c = mix(c, P['h_l'], .85)   # 天使の輪
        if q.y > 17.4: c = mix(c, P['h_d'], .8)                   # フードの影
        elif q.y > 16.9: c = mix(c, P['h_d'], .35)
        if 1.5 <= ax < 2 and q.y > 15: c = P['h_d'] if q.y < 17 else P['h_dd']   # 分け目
        if ax > 4: c = mix(c, P['h_d'], .55 if q.y > 12 else .8)
        elif q.y < 14: c = mix(c, P['h_d'], .3)
        if q.j == q.h - 1: c = mix(c, P['h_d'], .6)
    elif q.face == 'down': c = P['h_dd']
    elif q.face in ('east', 'west'): c = mix(c, P['h_d'], .55 + .35 * rnd(q.z * 2 + 40, q.y // 2, 6))
    return c
for y0, y1, hw, zf in [(18, 18.5, 2.5, -5.5), (17, 18, 3.5, -5.5), (16.5, 17, 4.25, -5.25), (16, 16.5, 4.75, -5.25)]:
    C('head', f'hair_top_{y0}', (-hw, y0, zf), (hw, y1, -3.5), hair)
S('head', 'hair_top_side', (2.75, 15, -5), (4.75, 16, -3.5), hair, inflate=0.02)
C('head', 'bang_center_tip', (-.5, 13, -5.25), (.5, 14, -4), hair)
C('head', 'bang_center', (-1.5, 14, -5.5), (1.5, 17, -4), hair, inflate=.01)
C('head', 'bang_center_low', (-1, 13.5, -5.25), (1, 14, -4.25), hair, inflate=.02)
S('head', 'bang_mid', (1.5, 15.5, -5.25), (2.5, 16.5, -4), hair, inflate=0.03)
S('head', 'bang_outer', (2.5, 15, -5.25), (3.5, 16.5, -4), hair, inflate=0.04)
S('head', 'bang_side', (3.25, 14, -5), (4.25, 15.5, -3.75), hair, inflate=.05)
S('head', 'lock_upper', (4, 11.5, -4.75), (5.25, 15.5, -2.5), hair)
S('head', 'lock_mid', (3.75, 9.5, -4.5), (5, 11.5, -2.75), hair)
S('head', 'lock_inner', (3.5, 9.5, -5), (4.5, 14, -4), hair, inflate=0.02)
S('head', 'lock_tip', (3.25, 8.5, -4.75), (4.25, 10, -3.75), hair, inflate=.02)

# ---- フード: 横縞の層を積んで丸みを作る
def zedge(y):
    for lo, z in [(18.5, -6), (17.5, -5.75), (16.5, -5.25), (15, -4.5), (14, -4), (12.5, -3.5), (9, -3)]:
        if y >= lo: return z
    return -3
def hood(q):
    y, ax = q.y, abs(q.x)
    e = q.z - zedge(y)
    if q.face == 'north' and ax < (3.5 if y > 17.5 else 4.25 if y > 16.5 else 4.75 if y > 15 else 5.75) and y < 18.5: return P['g_k'] if rnd(q.i // 2, q.j // 2, 5) > .3 else P['g_dd']
    k = 0.0                                                      # -1 暗い .. +1 明るい
    if q.face in ('east', 'west', 'up') or (q.face == 'north' and y >= 18.5):
        if e < 1: k = .35
        elif e < 1.5: k = -.45                                   # 縁に沿った折り目
        elif e < 2.5: k = .2
        elif e < 3 and y > 15: k = -.3
    if y > 19 and ax < 1.5: k += .45                             # 頭頂の明るい帯
    elif y > 18.5 and 1.5 <= ax < 2 and q.face != 'south': k -= .25
    if y < 11.5: k -= .5
    elif q.z > 4.5: k -= .2
    if q.face == 'south' and ax < .5: k -= .5                     # 後ろの縫い目
    elif q.face == 'south': k -= .15 + (.25 if rnd(q.x // 1.5 + 20, 9) > .6 else 0)
    r = rnd(q.z // 2.5 + 30, y // .5, 11) if q.face in ('east', 'west') else rnd(q.x // 1.5 + 30, y // 1, q.z // 2 + 9)
    k += .3 if r > .85 else -.3 if r < .12 else 0
    if q.face == 'down': k -= .8
    if q.face == 'up' and q.y < 20.9: k += .1
    return mix(P['g'], P['g_hi'], min(1, k)) if k > 0 else mix(P['g'], P['g_dd'], min(1, -k))
def trim(q):
    if q.face in ('down',): return P['g_dd']
    front = q.face == 'north' or (q.face in ('east', 'west') and q.z < zedge(q.y) + .5) or (q.face == 'up' and q.z < zedge(q.y) + .5)
    if front:
        inner = abs(q.x) if q.face == 'north' else 0
        r = rnd(q.j // 2, q.n, 8)
        if q.face == 'north' and q.w > 1:
            on = (q.i == (q.w - 1 if q.x > 0 else 0)) or (abs(q.x) < 4.5 and q.j == q.h - 1)   # 開口部に接する側
            if abs(q.x) < 1.5: on = q.j == q.h - 1
            return (P['trim'] if r > .25 else P['trim_d']) if on else (P['g_l'] if r > .5 else P['g'])
        return P['trim_d'] if r > .35 else P['g_l']
    return hood(q)
for y0, y1, hw, zf, zb in [
        (21, 21.5, 2.25, -2.25, 3.75), (20.5, 21, 3.25, -3.25, 4.75), (20, 20.5, 3.75, -4.25, 5.25), (19.5, 20, 4.25, -5.25, 5.75),
        (18.5, 19.5, 5, -5, 6), (17.5, 18.5, 5.75, -4.5, 6), (16.5, 17.5, 5.75, -4, 6), (15, 16.5, 6.25, -3.5, 6),
        (14, 15, 6.25, -3, 6), (12.5, 14, 6.75, -3, 6), (11, 12.5, 6.75, -2.5, 6), (10, 11, 6.25, -2.5, 5), (9.5, 10, 5.25, -2, 4)]:
    C('head', f'hood_{y0}', (-hw, y0, zf), (hw, y1, zb), hood, inflate=-.01 if y0 == 10 else 0)
C('head', 'hood_brim', (-1.5, 18.5, -6.25), (1.5, 19.5, -5.25), trim)
S('head', 'hood_rim_a', (1.5, 18.5, -6), (2.5, 19.5, -5), trim)
S('head', 'hood_rim_b', (2.5, 18, -6), (3.5, 19, -4.75), trim)
S('head', 'hood_rim_c', (3.5, 17, -5.75), (4.5, 18.5, -4.25), trim, inflate=0.02)
S('head', 'hood_rim_d', (4.25, 16.5, -5.25), (5.75, 17.5, -4.25), trim, inflate=.01)
S('head', 'hood_rim_e', (4.75, 15, -4.5), (6.25, 16.5, -3.5), trim)
S('head', 'hood_rim_f', (5.25, 14, -4), (6.25, 15, -3), trim)
S('head', 'hood_rim_g', (5.75, 12.5, -3.5), (6.75, 14, -2.5), trim, inflate=0.03)
S('head', 'hood_rim_h', (5.75, 11, -3), (6.75, 12.5, -2), trim, inflate=0.02)
S('head', 'hood_rim_i', (5.25, 10, -3), (6.25, 11, -2), trim, inflate=0.03)
C('hood_tip', 'hood_tip_a', (-3.5, 17.5, 5.5), (3.5, 20, 6.5), hood, inflate=0.02)
C('hood_tip', 'hood_tip_b', (-2.5, 16.5, 6), (2.5, 19, 7.5), hood)
C('hood_tip', 'hood_tip_c', (-1.5, 15.5, 7), (1.5, 17.5, 8.5), hood)

# ---- 羽根飾り (左側頭部)
def feather(q):
    if q.y > 21: return P['red'] if (q.i + q.j) % 3 else P['red_d']
    if q.face in ('east', 'west') and abs(q.z + 1.5) < .3 and q.w % 2: return P['red_d'] if q.j % 2 else P['red']
    if q.face in ('east', 'west') and abs(q.z + 1.5) < .5: return P['red'] if q.j % 2 else P['t_l']
    return P['fw'] if rnd(q.i, q.j, 2) > .3 else P['w_d']
C('feather', 'feather_clip', (-7, 16, -2), (-6, 17, -1), GOLD, rot=(-42, 0, -12))
C('feather', 'feather_vane', (-7, 17.75, -2.75), (-6.5, 20.75, -.25), feather)
C('feather', 'feather_vane_long', (-7, 17, -2.25), (-6.5, 21.75, -.75), feather, inflate=.02)
C('feather', 'feather_tip', (-7, 21.5, -1.75), (-6.5, 22.75, -.75), feather, inflate=.01)

# ---- 胴
def torso(q):
    y, x, ax = q.y, q.x, abs(q.x)
    if q.face == 'up': return P['g_d']
    if q.face == 'north':
        if y < 7 and ax < .5 and y > 6: return P['l_d'] if (q.i + q.j) % 2 else P['t']            # 編み上げ
        if y >= 6 + 0 and ax >= max(.4, 1.9 - (y - 6) * .75): 
            return LEATHER_D(q) if y < 6.5 else LEATHER(q)
        if y < 6: return P['g']
        return P['t'] if ax < .5 else (P['g_l'] if ax < 1 else P['g'])
    if q.face == 'south': return CLOTH_D(q)
    return LEATHER(q) if y > 6.5 else CLOTH(q)
C('body', 'torso', (-3, 5, -2), (3, 9.5, 2), torso)
def strap(q): return P['l_dd'] if q.face == 'down' else (P['l_m'] if q.i % 4 else P['l_d'])
C('body', 'strap_a', (-2.75, 7.25, -2.4), (2.75, 8.25, -1.9), strap, rot=(0, 0, 30), origin=(0, 7.75, -2))
C('body', 'strap_b', (-2.75, 7.25, -2.45), (2.75, 8.25, -1.95), strap, rot=(0, 0, -30), origin=(0, 7.75, -2))
def diamond(q):
    if q.face == 'north' and 0 < q.i < q.w - 1 and 0 < q.j < q.h - 1: return P['l_dd']
    return P['au_l'] if (q.i + q.j) % 3 == 0 else P['au']
C('body', 'chest_buckle', (-.75, 7, -2.8), (.75, 8.5, -2.3), diamond, rot=(0, 0, 45), origin=(0, 7.75, -2.5))
C('body', 'clasp', (-.75, 8.75, -2.6), (.75, 9.25, -2.1), GOLD)
def leaf(b, name, x, y, z, ang, k=0):
    """付け根 (x,y,z) から上へ伸びる、先の細い葉。"""
    o = (x, y, z)
    C(b, name, (x - .5, y, z - .25), (x + .5, y + 1, z + .25), LEAF, rot=(0, 0, ang), origin=o)
    C(b, name + '_tip', (x - .25, y + 1, z - .25), (x + .25, y + 1.5, z + .25), LEAF, rot=(0, 0, ang), origin=o)
leaf('body', 'chest_leaf_a', -1.5, 8.25, -2.65, 28)
leaf('body', 'chest_leaf_b', -1.4, 8.1, -2.7, 82)
# 肩を覆う布 (フードの裾)
S('body', 'cowl_front', (1, 8.75, -2.25), (4, 9.75, -.75), CLOTH_D)
S('body', 'cowl_low', (2.25, 8.25, -2.35), (3.75, 9, -1.35), CLOTH_D)
C('body', 'cowl_back', (-4, 8, -.75), (4, 9.75, 2.75), CLOTH_D)
# ---- ベルトと小物
C('body', 'belt', (-3, 5, -2), (3, 6, 2), LEATHER_D, inflate=.25)
def buckle(q):
    if q.face == 'north' and q.j == 1 and q.i in (1, 2): return P['l_dd']
    return P['au_l'] if q.j == 0 else P['au']
C('body', 'belt_buckle', (-1, 4.75, -2.75), (1, 6.25, -2.25), buckle)
def pouch(q):
    if q.face == 'north' and q.j == 1: return P['l_d']
    return LEATHER(q)
C('body', 'pouch_front', (-4, 4, -3.25), (-2, 6, -1.75), pouch)
C('body', 'pouch_clasp', (-3.25, 4.75, -3.6), (-2.75, 5.5, -3.1), GOLD)
C('body', 'pouch_side', (3, 4, -2.25), (4, 6, -.75), LEATHER, inflate=0.04)
# ---- 上着の裾
def skirt_front(q):
    if q.face == 'north':
        inner = q.i == (q.w - 1 if q.x > 0 else 0)
        if q.j >= q.h - 1 or inner: return P['t_l'] if rnd(q.i, q.j) > .4 else P['t']
        return P['g_l'] if rnd(q.i // 2, q.j // 2, 4) > .6 else P['g']
    return P['t'] if q.j == q.h - 1 and q.face != 'up' else P['g_d']
def skirt(q):
    if q.face in ('up', 'down'): return P['g_dd']
    return (P['t_l'] if rnd(q.i, 3) > .4 else P['t']) if q.j == q.h - 1 else CLOTH(q)
C('skirt', 'skirt_main', (-3.25, 3.25, -2), (3.25, 5, 2.25), skirt, inflate=.02)
S('skirt', 'skirt_panel', (.75, 2.75, -2.6), (2.25, 5, -1.85), skirt_front)
S('skirt', 'skirt_corner', (2.25, 3.25, -2.6), (3.75, 5, -1.85), skirt_front)
S('skirt', 'skirt_side', (3, 3.25, -1.85), (3.5, 5, 2.4), skirt)
C('skirt', 'skirt_inner', (-.75, 3.25, -2.45), (.75, 5, -1.95), TAN)
leaf('skirt', 'belt_leaf', 2.75, 3.75, -2.8, 28)

# ---- 腕
def wrap(q):
    if q.face in ('up', 'down'): return P['l_d']
    return P['l_dd'] if q.j % 2 else mix(P['l_m'], P['l'], .5 * (rnd(q.i // 2, q.j, q.n) > .5))
SLEEVE = R('w', 'w_d', 't')
def arm(b, side):
    x0 = 2.75 if side > 0 else -5.25
    C(b, f'{b}_sleeve', (x0, 7, -1.25), (x0 + 2.5, 9.25, 1.25), SLEEVE)
    C(b, f'{b}_wrap', (x0, 5.25, -1.25), (x0 + 2.5, 7, 1.25), wrap, inflate=.12)
    C(b, f'{b}_hand', (x0, 4, -1.25), (x0 + 2.5, 5.5, 1.25), SKIN, inflate=.09)   # 柄の角が拳からはみ出さない大きさ
arm('left_arm', -1)
C('left_arm', 'left_shoulder_cloth', (-5.25, 8.25, -1.5), (-2.75, 9.75, 1.5), CLOTH_D, inflate=.12)
def guard(q):
    if q.face == 'west':
        g = ['LLLLLL', 'lmmmGl', 'lmmGGl', 'lmGGgl', 'lGGgml', 'lgmmml', 'LLLLLL'][min(q.j, 6)][min(q.i, 5)]
        return P[dict(l='l', L='l_l', m='l_m', G='lf', g='lf_d')[g]] if g != 'm' else P['l_m']
    return P['l_m']
C('left_arm', 'left_arm_guard', (-5.75, 4.75 + .5, -1.5), (-5.25, 8.25 + .5 - .5, 1.5), guard)
C('left_arm', 'left_thumb', (-3.25, 4.25, -1.75), (-2.5, 5.25, -1), SKIN)

# ---- 脚
for s, n in ((1, 'right_leg'), (-1, 'left_leg')):
    bone(n, 'root', (1.75 * s, 4, 0))
    b = lambda a, z: ((a[0], a[1], a[2]), (z[0], z[1], z[2])) if s > 0 else ((-z[0], a[1], a[2]), (-a[0], z[1], z[2]))
    C(n, n + '_pants', *b((.5, 1.5, -1.25), (3, 4, 1.25)), PANTS)
    C(n, n + '_shaft', *b((.5, 1, -1.5), (3, 2, 1.5)), LEATHER_D, inflate=.02)
    C(n, n + '_cuff', *b((.25, 1.5, -1.75), (3.25, 2.5, 1.75)), R('l_l', 'l', 'l_m'))
    C(n, n + '_foot', *b((.25, 0, -2.5), (3.25, 1.25, 1.5)), LEATHER, inflate=0)

# ---- マント
def cape(q):
    if q.face in ('up', 'down'): return P['g_dd']
    fold = rnd(q.x // 1 + 40, 17)
    c = mix(P['g_d'], P['g_dd'], .25 + fold * .75)
    if q.face == 'north': c = mix(c, P['g_k'], .35)
    if q.name_low and q.j == q.h - 1: c = mix(c, P['g_k'], .3)
    return c
Q.name_low = False
C('cape', 'cape_upper', (-4, 5, 2.25), (4, 9.5, 2.75), cape)
C('cape_lower', 'cape_mid', (-4.75, 2.5, 2.5), (3.25, 5.25, 3), cape)
C('cape_lower', 'cape_hem', (-4, 1.5, 2.75), (3, 2.75, 3.25), cape)
C('cape_lower', 'cape_hem_corner', (-5.5, 1, 2.65), (-4, 4, 3.15), cape)   # 右側は弓が通るので細くする

# ---- 矢筒 (背中の左側) 。ボーンの局所で +Y が口。
qx, qy, qz = bones['quiver']['origin']
def qv(q):
    if q.face == 'up': return P['l_dd']
    r = q.h - 1 - q.j
    if 3 <= r <= 4: return P['l_l'] if rnd(q.i // 2, r) > .4 else P['l']
    return LEATHER_D(q)
def rim(q):
    if q.face == 'up' and 0 < q.i < q.w - 1 and 0 < q.j < q.h - 1: return P['l_dd']
    return R('au', 't_d', 'l', cell=(2, 1))(q)
C('quiver', 'quiver_body', (qx - 1.25, qy - 4, qz - 1.25), (qx + 1.25, qy + 3.5, qz + 1.25), qv)
C('quiver', 'quiver_rim', (qx - 1.5, qy + 3.25, qz - 1.5), (qx + 1.5, qy + 4.25, qz + 1.5), rim)
def fletch(q):
    if q.face in ('up', 'down'): return P['teal_d']
    return P['fw'] if ((q.i if q.i < 2 else 3 - q.i) + q.j) % 4 < 2 else (P['teal'] if q.face != 'south' else P['teal_d'])
for i, (dx, dz, top) in enumerate([(-.75, -.6, 9.75), (.75, -.1, 10.5), (0, .75, 9.5)]):
    ax_, az = qx + dx, qz + dz
    tilt = dict(rot=(dz * 5, 0, -dx * 6), origin=(ax_, qy + 3, az))
    C('quiver', f'arrow_{i}_shaft', (ax_ - .25, qy + 2, az - .25), (ax_ + .25, qy + top, az + .25), WOOD, **tilt)
    C('quiver', f'arrow_{i}_fletch', (ax_ - 1, qy + top - 3.25, az - .05), (ax_ + 1, qy + top - .75, az + .05), fletch, **tilt)
C('body', 'quiver_strap_back', (-3.5, 6.9, 2.6), (3.5, 7.9, 3.1), strap, rot=(0, 0, -35), origin=(0, 7.4, 2.9))

# ---- 右腕と弓。腕は前・外へ上げ、柄は拳を貫いて前腕とほぼ直角。
def rot(r):
    x, y, z = map(math.radians, r)
    cx, sx, cy, sy, cz, sz = math.cos(x), math.sin(x), math.cos(y), math.sin(y), math.cos(z), math.sin(z)
    return np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
def euler(m):
    y = math.asin(max(-1, min(1, -m[2, 0])))
    return [round(math.degrees(v), 4) for v in (math.atan2(m[2, 1], m[2, 2]), y, math.atan2(m[1, 0], m[0, 0]))]
T = json.loads(os.environ.get('BOW', '[24, 62, 0.14, 45, 0.4]'))   # 腕の上げ / 開き / 弓の横傾き / ひねり / 弦の離れ
ARM = (T[0], 0, T[1])
GRIP = (4, 4.97, 0)
up = np.array([T[2], .58, -.75]); up /= np.linalg.norm(up)       # 弓の上端の向き (モデル座標)
u = rot(ARM).T @ up                                              # 柄が拳の前後の面をまっすぐ貫くよう、腕を軸まわりに回す
ARM = euler(rot(ARM) @ rot((0, math.degrees(math.atan2(-u[0], -u[2])), 0)))
bone('right_arm', 'body', (4, 8.75, 0), ARM)
arm('right_arm', 1)
fore = rot(ARM) @ np.array([0, -1, 0])
back = -fore + up * (fore @ up); back /= np.linalg.norm(back)
inner = np.cross(up, back); inner *= -np.sign(inner[0])          # 腕の内側 (体の側)
TWIST = math.radians(T[3])                                         # 弦が手首に刺さらないよう、腕の内側へ逃がす角度
belly = back * math.cos(TWIST) + inner * math.sin(TWIST)         # 弦の側
want = np.column_stack([np.cross(up, belly), up, belly])
bone('bow', 'right_arm', GRIP, euler(rot(ARM).T @ want))
forearm = rot(ARM) @ np.array([0, -1, 0])
tip_y = 8.75 + forearm[1] * 4 - up[1] * 10 + belly[1] * (2.5 + T[4])
print('柄と前腕の角度: %.1f 度' % math.degrees(math.acos(forearm @ up)), '弓の上端 x=%.1f' % (4 + forearm[0] * 4 + up[0] * 10 + belly[0] * (2.5 + T[4])), '下端 y=%.1f' % tip_y)
gx, gy, gz = GRIP
C('bow', 'bow_riser', (gx - .5, gy - 3.5, gz - .5), (gx + .5, gy + 3.5, gz + .5), R('l_m', 'l_d', 'l_dd', cell=(1, 2)), inflate=.03)
LIMB = [(3.25, 0.0), (6.0, .3 + T[4] * .4), (7.6, 1.1 + T[4]), (8.4, 2.1 + T[4]), (10.0, 2.5 + T[4])]
for s, tag in ((1, 'upper'), (-1, 'lower')):
    for k, ((y0, z0), (y1, z1)) in enumerate(zip(LIMB, LIMB[1:])):
        L = math.hypot(y1 - y0, z1 - z0); a = math.degrees(math.atan2(z1 - z0, y1 - y0))
        o = (gx, gy + s * y0, gz + z0); n = round((L + .35) * 2) / 2
        lo, hi = (0, n) if s > 0 else (-n, 0)
        th = .5 if k < 3 else .45
        C('bow', f'bow_{tag}_{k}', (gx - th, o[1] + lo, o[2] - .5), (gx + th, o[1] + hi, o[2] + .5), WOOD, rot=(s * a, 0, 0), origin=o)
        if k: C('bow', f'bow_{tag}_band_{k}', (gx - .5, o[1] - .25, o[2] - .5), (gx + .5, o[1] + .25, o[2] + .5), GOLD, rot=(s * a, 0, 0), origin=o, inflate=.16)
    yy = gy + s * 2.25
    C('bow', f'bow_{tag}_crown', (gx - .5, min(yy, yy + s * .5), gz - .5), (gx + .5, max(yy, yy + s * .5), gz + .5), GOLD, inflate=.3)
    C('bow', f'bow_{tag}_horn', (gx - .5, min(yy, yy + s * 1.5), gz + .5), (gx + .5, max(yy, yy + s * 1.5), gz + 1), GOLD, inflate=.02)
    for m, (dy, ln, r) in enumerate([(3.25, 1.5, 20)] + ([(4.75, 1.5, -15)] if s > 0 else [])):
        ly = gy + s * dy
        C('bow', f'bow_{tag}_leaf_{m}', (gx - .5, ly - .25, gz - 1.5), (gx + .5, ly + .25, gz - .5), LEAF, rot=(r, 0, 0), origin=(gx, ly, gz - .5))
        C('bow', f'bow_{tag}_leaftip_{m}', (gx - .25, ly - 1, gz - 1.75), (gx + .25, ly, gz - 1.25), LEAF, rot=(r, 0, 0), origin=(gx, ly, gz - .5))
    tip = (gx, gy + s * 8.9, gz + 2.35 + T[4])
    b = 'string_' + tag
    bone(b, 'bow', tip)
    C(b, b, (gx - .125, min(gy, tip[1]), tip[2] - .125), (gx + .125, max(gy, tip[1]), tip[2] + .125), solid('string'))

# ---------------------------------------------------------------- UV 配置と塗り
def size(c): return [round(q - p, 4) for p, q in zip(c['a'], c['z'])]
def pack():
    order = sorted(range(len(cubes)), key=lambda i: (-math.ceil(size(cubes[i])[1] + size(cubes[i])[2]), -size(cubes[i])[0]))
    sky = [0] * UV
    for i in order:
        w, h, d = size(cubes[i]); W, H = math.ceil(2 * (w + d)), math.ceil(h + d)
        y, x = min((max(sky[x:x + W]), x) for x in range(UV - W + 1))
        assert y + H <= UV, 'テクスチャに入りきらない: ' + cubes[i]['name']
        cubes[i]['uv'] = (x, y); sky[x:x + W] = [y + H] * W
    print('UV 使用高さ', max(sky), '/', UV)
def paint():
    img = np.zeros((UV * D, UV * D, 4), np.uint8)
    if os.environ.get('NOPAINT'): return Image.fromarray(img)      # 形だけ調べるとき用
    for n, c in enumerate(cubes):
        w, h, d = size(c); u, v = c['uv']; (x0, y0, z0), (x1, y1, z1) = c['a'], c['z']
        # 面: 左上UV, 幅, 高さ, (i,j の割合) -> 座標
        F = dict(
            east=(u, v + d, d, h, lambda s, t: (x1, y1 - t, z1 - s)), north=(u + d, v + d, w, h, lambda s, t: (x1 - s, y1 - t, z0)),
            west=(u + d + w, v + d, d, h, lambda s, t: (x0, y1 - t, z0 + s)), south=(u + 2 * d + w, v + d, w, h, lambda s, t: (x0 + s, y1 - t, z1)),
            up=(u + d, v, w, d, lambda s, t: (x1 - s, y1, z1 - t)), down=(u + d + w, v, w, d, lambda s, t: (x1 - s, y0, z0 + t)))
        for f in ('up', 'down', 'south', 'west', 'east', 'north'):           # 端数サイズで重なるドットは見える面を優先
            fu, fv, fw, fh, pos = F[f]
            px0, py0 = int(math.floor(fu * D + 1e-6)), int(math.floor(fv * D + 1e-6))
            W, H = int(math.ceil((fu + fw) * D - 1e-6)) - px0, int(math.ceil((fv + fh) * D - 1e-6)) - py0
            for j in range(H):
                for i in range(W):
                    q = Q(); q.face, q.i, q.j, q.w, q.h, q.n = f, i, j, W, H, n
                    q.x, q.y, q.z = pos(min(fw, max(0, (px0 + i + .5) / D - fu)), min(fh, max(0, (py0 + j + .5) / D - fv)))
                    col = c['paint'](q)
                    if col is not None: col = mul(col, dict(north=1.12, south=1.1, east=1.24, west=1.24, up=1.0, down=1.3)[f])
                    if col is not None and px0 + i < UV * D and py0 + j < UV * D: img[py0 + j, px0 + i] = (*col, 255)
    return Image.fromarray(img)

def build():
    pack(); tex = paint()
    buf = io.BytesIO(); tex.save(buf, 'PNG', optimize=True)
    tex.save(os.path.join(HERE, 'mini_archer_texture.png'), optimize=True)
    els = []
    for c in cubes:
        w, h, d = size(c); u, v = c['uv']
        fc = dict(north=[u + d, v + d, u + d + w, v + d + h], east=[u, v + d, u + d, v + d + h], south=[u + 2 * d + w, v + d, u + 2 * d + 2 * w, v + d + h],
                  west=[u + d + w, v + d, u + 2 * d + w, v + d + h], up=[u + d + w, v + d, u + d, v], down=[u + d + 2 * w, v, u + d + w, v + d])
        els.append(dict(name=c['name'], box_uv=True, rescale=False, locked=False, render_order='default', allow_mirror_modeling=True, autouv=0, color=0,
                        **{'from': c['a']}, to=c['z'], inflate=c['inflate'], origin=c['origin'], rotation=c['rot'], uv_offset=list(c['uv']),
                        faces={k: dict(uv=r, texture=0) for k, r in fc.items()}, type='cube', uuid=uid('cube/' + c['name'])))
    assert len({e['name'] for e in els}) == len(els)
    def node(n):
        b = bones[n]
        return dict(name=n, origin=b['origin'], rotation=b['rot'], color=0, uuid=uid('bone/' + n), export=True, mirror_uv=False, isOpen=n in ('root', 'body'), locked=False,
                    visibility=True, autouv=0, children=[node(m) for m in bones if bones[m]['parent'] == n] + [uid('cube/' + c['name']) for c in cubes if c['bone'] == n])
    model = dict(meta=dict(format_version='4.10', model_format='modded_entity', box_uv=True), name='mini_archer', model_identifier='', modded_entity_version='1.17',
                 modded_entity_flip_y=True, visible_box=[3, 3, 1], variable_placeholders='', resolution=dict(width=UV, height=UV), elements=els, outliner=[node('root')],
                 textures=[dict(name='mini_archer_texture.png', id='0', width=UV * D, height=UV * D, uv_width=UV, uv_height=UV, render_mode='default', visible=True,
                                internal=True, saved=True, uuid=uid('texture'), source='data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode())], animations=[])
    json.dump(model, open(os.path.join(HERE, 'mini_archer.bbmodel'), 'w'), ensure_ascii=False)
    print('キューブ', len(els), 'ボーン', len(bones))

if __name__ == '__main__':
    build()
