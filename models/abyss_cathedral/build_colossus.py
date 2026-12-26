#!/usr/bin/env python3
"""薔薇窓の巨像 rose_colossus: 大聖堂の正面がそのまま立ち上がった石の巨像。胸に赤い薔薇窓、頭は切妻の下の割れた石の面、肩に小尖塔 (片方は折れている)、両腕は柱。"""
from cathedral import *
M = Model('rose_colossus', 256, 2, SH, uvh=128); C, S, bone = M.C, M.S, M.bone; st = lambda l=0., g=.55, c=8.5, **k: mbl(l, g, c, **k)
base(M, (0, 10, 0), (0, 13, 0), (0, 25.5, -3.5), (10.5, 24.5, 0), (11.75, 17, 0), (5, 10, 0), (5, 6, -.4), (5, 2.5, 0), (10, 26, 0))
RH, LH = np.array([14.5, 4.5, -3.5]), np.array([-14.5, 4.5, -3.5]); limb(M, 'right_arm', 'right_forearm', (11.75, 4.5, 0), RH, (1, -.2, .8)); limb(M, 'left_arm', 'left_forearm', (-11.75, 4.5, 0), LH, (-1, -.2, .8)); feet(M, 5, 2.5, lambda s: (5.5 * s, 2.5, -.4 * s), 8)
# ---- 胴: 正面の壁。両脇に控え壁、上に切妻屋根
C('chest', 'wall', (-8, 13, -4.5), (8, 26.5, 4.5), st(0)); C('chest', 'gab_1', (-7, 26.25, -4), (7, 28.5, 4), st(.2, .3)); C('chest', 'gab_2', (-5, 28.25, -3.9), (5, 30.5, 3.9), st(.3, .3)); C('chest', 'gab_3', (-3, 30.25, -3.8), (3, 32.25, 3.8), st(.4, 0))
for s, m in side2(): C('chest', f'roof_{m[0]}', *mm(s, (-.5, 32.6, -4.75 - .05 * (s < 0)), (12, 34, 4.75 + .05 * (s < 0))), lambda q: gi(ld(.8), 1, 'tb', gap=.12)(q) if q.face in ('north', 'south') else latt('r', 6, 2.2, rim=ld(1.))(q) if q.face == 'up' else ld(0)(q), (0, 0, -41 * s), (0, 33.6, 0))
twin(M, 'roof_r', 'roof_l'); C('chest', 'ridge', (-.75, 32.75, -5.25), (.75, 34.5, 5.25), au(.1)); C('chest', 'fin', (-.6, 34.25, -5), (.6, 36.5, -3.8), au(.5, 0)); C('chest', 'fin_h', (-1.6, 35, -4.8), (1.6, 35.9, -4), au(.4, 0))
for y0, y1, x0, z0, l in ((13, 20, 7.5, -6.25, 0), (20, 25.5, 7.75, -5.5, .2)): S('chest', f'butt_{y0}', (x0 - .5, y0, z0), (x0 + 2, y1, z0 + 2.75), gi(st(l, .3), 1, 't')); 
S('chest', 'butt_c', (7.4, 25.25, -5.2), (9.4, 26.5, -3), au(.2)); C('chest', 'corn', (-8.75, 26, -5.25), (8.75, 27.25, 5.25), gi(st(.3, 0), 1, 'tb')); C('chest', 'sill', (-8.5, 12, -5.5), (8.5, 14, 5.25), gi(st(-.1, 0), 1, 'tb'))
# ---- 薔薇窓: 石の輪・金の輪、ガラスは独立した骨 rose
rc = (0, 18.75, -4.5); bone('rose', 'chest', rc); R = 5.75
C('rose', 'rose_g', (-R, rc[1] - R, -5.1), (R, rc[1] + R, -4.6), rosep(0, rc[1], R, 'rr', 8, v=3.2, rings=(.27, .72, 1.))); ringz(M, 'chest', 'rw', (0, rc[1], -5.1), 6.35, 1.5, 1.9, 12, lambda q: st(.5, 0)(q) if q.j else ramp(WH, 6.6)); ringz(M, 'chest', 'rg', (0, rc[1], -5.75), 5.6, .6, 1., 12, au(.3)); C('rose', 'hub', (-1, rc[1] - 1, -5.9), (1, rc[1] + 1, -5), glassbox('r', 4.6), (0, 0, 45), rc)
for k in range(8): a = 45 * k + 22.5; C('rose', f'spoke_{k + 1}', (-.3, rc[1] + 1.6, -5.5), (.3, rc[1] + 4.1, -4.9), ld(1.8), (0, 0, a), rc); share(M, 'spk')
# ---- 頭: 切妻の下の壁龕に、割れた石の面
def niche(q):
    if q.face != 'north': return VOID
    d = math.hypot((q.x - 1.5) * .9, (q.y - 26.6) * 1.1); return gc('r', 6.4 - 1.9 * d) if d < 1.6 else gc('r', 2.2 - .5 * d) if d < 3 else VOID
C('head', 'void', (-3, 23.25, -8.25), (3, 29.5, -4), niche)
def face(q):
    if q.face not in ('north', 'south'): return st(.2, 0)(q) if q.w > 1 and q.face == 'west' else None
    x, y = q.x, q.y; e = .4 + .35 * (y - 25) - .5 * (int(y * 2) % 4 == 1) - .5 * (int(y) % 3 == 0)
    if y > 24.4 and x > e: return None
    if y > 24.4 and x > e - .55: return ramp(AU, 4.8)
    if abs(x + 1.7) < 1.1 and abs(y - 26.6) < .5: return gc('r', 4.8) if y < 26.6 else ramp(LD, .8)
    if abs(x) < .5 and 24.8 < y < 27.4: return ramp(WH, 6.8 if x < 0 else 4.2)
    if abs(x) < 1.75 and 23.9 < y < 24.4: return ramp(LD, 1.2)
    return ramp(WH, 5.6 - .25 * abs(x + 1) - .15 * (29 - y) + (noise(q, 3, 2) - .5))
C('head', 'face', (-3.25, 23, -9), (3.25, 29.5, -8.25), cut(face)); C('head', 'brow', (-3.6, 28.25, -9.4), (.5, 29.25, -7.75), st(.6, 0)); S('head', 'jaw', (2.6, 22.75, -9.25), (4, 25.5, -4.5), gi(st(.1, 0), 1, 'b')); C('head', 'chin', (-2.75, 21.75, -9.25), (2.75, 23.5, -5), gi(st(.1, 0), 1, 'b')); C('head', 'side_l', (-4, 25.25, -8.75), (-2.9, 29.5, -4.25), st(0, 0)); archrim(M, 'head', 'hd', 0, 28.25, -7.6, 8.5, 2.6, 1.1, gi(st(.5, 0), 1, 't', gap=.1), 2)
raise_(M, 2, ['head'])
# ---- 腰と脚: 段々の基壇
C('body', 'hips', (-6, 9, -4), (6, 12.75, 4), st(-.6, .3)); C('body', 'apron', (-3, 7, -5), (3, 12.25, -3.5), lancet(0, 7.25, 4, 4.5, 'r', 'plain', under=gi(st(.1, 0), 1, 'b'), faces=('north',))); C('body', 'apron_b', (-3.5, 7.5, 3.5), (3.5, 12.25, 5), gi(st(-.1, 0), 1, 'b'))
S('right_leg', 'thigh', (2.25, 5, -3), (8, 10.75, 3), flute(-.3)); S('right_shin', 'shin', (2.5, 2.25, -2.75), (7.75, 6.75, 2.75), flute(-.6)); S('right_shin', 'knee', (2.1, 5.25, -3.75), (8.1, 6.75, 3.2), gi(st(.3, 0), 1, 'tb')); S('right_foot', 'plinth', (1.75, 1.5, -4), (8.25, 3.25, 4), st(.1, .3)); S('right_foot', 'plinth_b', (1.25, 0, -4.75), (8.75, 1.75, 4.5), gi(st(-.1, .3), 1, 't'))
# ---- 肩: 四角い柱頭の上に小尖塔。右は高く、左は折れて薔薇の蔓のような鉛だけ残る
S('right_pauldron', 'sh', (8, 22.75, -4), (15.5, 27, 4), gi(st(.1, .5), 1, 'tb')); S('right_pauldron', 'sh_t', (9, 26.75, -3), (14.5, 28.5, 3), st(.4, 0)); S('right_pauldron', 'sh_w', (15.3, 23.25, -1.75), (15.8, 26.75, 1.75), lancet(0, 23.25, 3.5, 3.5, 'r', 'plain', axis='z', faces=('east', 'west')))
for s, n in side2(): spire(M, f'{n}_pauldron', f'sp_{n[0]}', (11.75 * s, 28.25, 0), 3.5, 9, st(.3, 0), broken=s < 0)
for k, (x, z) in enumerate(((9.5, -2.75), (14.25, -2.75), (14.25, 2.75))): S('right_pauldron', f'pin_{k + 1}', (x - .5, 26.75, z - .5), (x + .5, 30 - .5 * k, z + .5), au(.3)); share(M, ('pin', k)) if 0 else None
# ---- 腕: 縦溝の柱。先は柱の台座がこぶしになる
S('right_arm', 'col_u', (8.75, 16.5, -2.75), (14.25, 24, 2.75), flute(-.2)); S('right_arm', 'ring_u', (8.4, 17.25, -3.1), (14.6, 18.75, 3.1), au(.1))
S('right_forearm', 'col_l', (8.75, 8.5, -3), (14.75, 17.25, 3), flute(.1, gold=True)); S('right_forearm', 'cap', (8.1, 15, -3.65), (15.4, 17.5, 3.65), gi(st(.3, .3), 1, 'tb')); S('right_forearm', 'neck', (8.4, 9.5, -3.35), (15.1, 10.75, 3.35), au(.1))
for s, n in side2():
    f = hold(M, f'{n}_fist', f'{n}_forearm', RH if s > 0 else LH, (0, 1, 0)) if 0 else None; q = np.array([11.75 * s, 4.5, 0]); bone(f'{n}_fist', f'{n}_forearm', fl(q))
S('right_fist', 'fist', (7.5, 3.25, -4.25), (16, 8.75, 4.25), gi(st(.1, .8, 6), 1, 't')); S('right_fist', 'fist_b', (7, 1.25, -4.75), (16.5, 3.5, 4.75), gi(st(-.1, .3), 1, 'tb')); S('right_fist', 'fist_w', (10, 4, -4.65), (13.5, 8.25, -4.2), lancet(11.75, 4, 3.5, 4.25, 'r', 'plain', v=3.4))
# ---- 背: 後陣。細窓3つと飛び梁
C('chest', 'apse', (-5, 13.75, 4.25), (5, 25, 7), st(-.1, .5)); C('chest', 'apse_c', (-5.5, 24.5, 4), (5.5, 26.25, 7.5), gi(ld(.8), 1, 'tb')); W3 = [lancet(x, 15.75, 2.5, 7.5, 'r', 'bar', faces=('south',), v=3., seed=k) for k, x in enumerate((-3, .25, 3.25))]
C('chest', 'apse_w', (-4.75, 15.5, 6.9), (4.75, 23.5, 7.4), cut(lambda q: W3[min(range(3), key=lambda i: abs((-3, .25, 3.25)[i] - q.x))](q))); 
for s, m in side2(): rod(M, 'chest', f'fly_{m[0]}', (4.5 * s, 23.5, 6), (8.5 * s, 17.5, 7.5), 1.25, 1.5, st(.2, 0)); C('chest', f'flyp_{m[0]}', *mm(s, (7.5, 12.5, 6), (9.5, 19, 8.5)), gi(st(.1, 0), 1, 't')); C('chest', f'flys_{m[0]}', *mm(s, (8, 18.75, 6.75), (9, 21, 7.75)), au(.3, 0))
twin(M, 'fly_r', 'fly_l'); twin(M, 'flyp_r', 'flyp_l'); twin(M, 'flys_r', 'flys_l')
import cath_big as Z; Z.colossus_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'colossus', None))
