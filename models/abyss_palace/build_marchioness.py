#!/usr/bin/env python3
"""黒鏡の女侯爵 mirror_marchioness: 背の高い影の貴婦人。顔は割れた鏡の仮面、扇のように開いた高い立ち襟、床まで広がる重ねのドレス。長い柄の大きな黒い手鏡を薙刀のように扱う。"""
from palace import *
M = Model('mirror_marchioness', 256, 2, SH, uvh=192); C, S, bone = M.C, M.S, M.bone; sa, sb = satin, shade; dm = lambda l=0., v=1.1, **k: damask(sa(l, **k), v=v)
base(M, (0, 19, 0), (0, 23, 0), (0, 32.75, -.25), (3.9, 31, 0), (4.6, 25, 0), (2, 19, 0), (2, 10, 0), (2, 2, 0), (4, 31.5, 0)); nolegs(M)
RH, LH = np.array([9.25, 23.5, -6.5]), np.array([-7.75, 23.5, -6.]); limb(M, 'right_arm', 'right_forearm', (4.6, 19, 0), RH, (1, -.5, .5)); limb(M, 'left_arm', 'left_forearm', (-4.6, 19, 0), LH, (-1, -.6, .5))
# ---- 頭: 鏡の仮面と、高く結い上げた髪
C('head', 'neck', (-1.1, 30.75, -1.2), (1.1, 33.5, 1), sb(1.)); C('head', 'skull', (-2.25, 32.75, -2.25), (2.25, 38, 2.5), sb(-.2)); C('head', 'choker', (-1.4, 31.4, -1.5), (1.4, 32.2, 1.3), goldm(.3, 0))
FX = (0, 35.4)
def mask(q):
    if q.face not in ('north', 'south'): return None
    x, y = q.x, q.y - FX[1]; w = 2.75 * math.sqrt(max(0, 1 - (y / 3.6) ** 2)) - .32 * max(0, -y - 1); d = w - abs(x)
    if d < 0: return None
    if d < .55: return em(3.6) if q.face == 'north' else ramp(AU, 3)
    e = eyeh(math.copysign(1.2, x), .35, .95, .5, math.copysign(16, x))(x, y)
    if e > -.75: return em(4.6) if e > .3 else em(3.2) if e > 0 else VOID
    c = min(abs(x + .5 - .55 * (y + 2)), abs(x - 1.2 + .8 * (y - 1)) if y > -1 else 9); t = (x * .8 + y + 20) % 4.4
    return ramp(MR, 5.8) if c < .26 else ramp(MR, 5. if t < .9 else 4.2 if 1.6 < t < 2 else 2.8 + .25 * y)
C('head', 'mask', (-3, 31.75, -3.1), (3, 39, -2.6), cut(mask)); 
C('head', 'hair_1', (-2.75, 36.5, -2), (2.75, 40, 3.25), gild(sb(.4), 1, 't', gap=.3)); C('head', 'hair_2', (-2.25, 39.5, -1.6), (2.25, 43, 2.75), gild(sb(.6), 1, 't', gap=.3), (6, 0, 0), (0, 39.5, .5)); C('head', 'hair_3', (-1.6, 42.4, -1), (1.6, 45.5, 2.1), gild(sb(.9), 1, 't', gap=.3), (12, 0, 0), (0, 42.5, .8)); C('head', 'hair_4', (-1, 45, -.5), (1, 47.25, 1.4), sb(1.1), (22, 0, 0), (0, 45, .5))
S('head', 'roll', (2., 36, -1.4), (3.75, 38.75, 1.9), sb(.7), (0, 0, -8), (2.4, 37, 0)); S('head', 'curl', (2.4, 32.25, -1.), (3.5, 36.5, .9), melt(sb(.8), 32.25, 2.4, 6, step=.9))
C('head', 'tiara', (-2.75, 38.4, -2.75), (2.75, 41.5, -2.25), cut(lambda q: None if q.face not in ('north', 'south') or q.y > 39.2 + 2.1 * abs(math.cos(q.x * 1.45)) * (1 - abs(q.x) / 4.2) else em(4.4) if abs(q.x) < .6 and 39.2 < q.y < 40.3 else ramp(AU, 4.8 - .5 * (39.6 - q.y)))); C('head', 'veil', (-2.5, 28.5, 3.1), (2.5, 41, 3.5), melt(sa(.1, 3), 28.5, 5, 3, step=1.2), (-8, 0, 0), (0, 41, 3.2))
for s, n in side2(): C('head', f'pin_{n[0]}', *mm(s, (-.3, 40.5, .4), (6, 41.1, 1)), goldm(.4, 0), (0, 0, 28 * s), (0, 40.8, .7)); C('head', f'pinb_{n[0]}', *mm(s, (5.6, 40.1, 0), (6.9, 41.4, 1.4)), ember(3.8), (0, 0, 28 * s), (0, 40.8, .7))
# ---- 高い立ち襟: 7枚の扇。金の骨、裏はうっすら光る縁
def fan_(q):
    if q.face not in ('north', 'south'): return None
    u = (q.y - 30) / 11; w = .55 + 1.6 * u; x = abs(q.x)
    if x > w or q.y > 40.6 - .5 * x * x: return None
    if x > w - .5 or q.y > 40. - .5 * x * x: return em(3.2, .9) if q.face == 'north' and u > .35 else ramp(AU, 4.4)
    return ramp(AU, 3.8) if x < .3 else dm(.5, 1.4)(q)
for k, a in enumerate((0, 24, -24, 47, -47, 70, -70)): L_ = abs(a) / 70; C('chest', f'coll_{k + 1}', (-2.5, 30, 2.6 - .06 * k), (2.5, 41, 3.1 - .06 * k), cut(fan_), (10 - 4 * L_, -a * .42, -a), (0, 30.5, 1.7)); share(M, 'coll')
# ---- 胴: 締めたコルセットに鏡のかけら
C('chest', 'bust', (-3.5, 27, -2.4), (3.5, 31.5, 2.1), dm(.2)); C('chest', 'corset', (-2.6, 23, -1.9), (2.6, 27.5, 1.8), sa(.1, 3)); C('body', 'waist', (-2.25, 19.5, -1.7), (2.25, 23.5, 1.6), sa(-.2, 3))
def stom(q):
    if q.face != 'north': return sa(.3, 3)(q)
    x, y = abs(q.x), q.y; w = .5 + .2 * (y - 21)
    if x > w: return None
    if x > w - .5: return ramp(AU, 4.8)
    return mirr(.8, 3)(q) if (y - 21) % 3 > .6 else ramp(AU, 3.6)
C('chest', 'stom', (-2.5, 21.5, -2.9), (2.5, 31, -2.3), cut(stom)); S('chest', 'lapel', (1.2, 27.4, -2.95), (3.7, 31.4, -2.2), gild(sa(.8, 3), 1, 'st', gap=.14), (0, 0, -8), (2.4, 29, -2.6)); C('chest', 'gem', (-.9, 30, -3.5), (.9, 31.8, -2.6), ember(3.8), (0, 0, 45), (0, 30.9, -3)); C('body', 'girdle', (-2.9, 19.4, -2.3), (2.9, 20.9, 2.2), gild(sa(.6, 3), 1, 'tb', gap=.14))
# ---- 肩と袖: ふくらんだ肩、ひじから下がる長い袖
S('right_pauldron', 'puff', (2.9, 28.75, -2.4), (6.9, 32.75, 2.4), dm(.6), (0, 0, -6), (4, 31.5, 0)); S('right_pauldron', 'puff_t', (3.6, 32.4, -1.7), (6.4, 33.5, 1.7), sa(1.1), (0, 0, -6), (4, 31.5, 0)); S('right_pauldron', 'puff_b', (3.2, 28, -2.7), (6.7, 29.1, 2.7), goldm(.1), (0, 0, -6), (4, 31.5, 0))
S('right_arm', 'arm', (3.4, 24.5, -1.3), (5.8, 30, 1.3), sa(.2, 3)); S('right_forearm', 'fore', (3.5, 21, -1.2), (5.7, 25.5, 1.2), sa(.3, 3)); S('right_forearm', 'wrist', (3.2, 20.4, -1.5), (6, 21.5, 1.5), goldm(.2, 0)); S('right_forearm', 'hand', (3.8, 18, -.8), (5.4, 20.75, .8), sb(1.2)); 
for s, n in side2():
    b = f'sleeve_{n}'; e = np.array([4.6 * s, 23, 0]); hang(M, b, f'{n}_forearm', world(M, f'{n}_forearm')[1] + world(M, f'{n}_forearm')[0] @ (e - M.bones[f'{n}_forearm']['origin'])); p = np.array(M.bones[b]['origin'])
    C(b, f'slv_{n[0]}', p + [-2.25, -10.5, -.9], p + [2.25, 1., 1.6], melt(gline(sa(.5), '', 3), p[1] - 10.5, 4.5, 6, step=1.3, hem=AU))
twin(M, 'slv_r', 'slv_l')
# ---- ドレス: 重ねの釣鐘形。上着は前で開き、奥に金の織り
for n, z, r in (('front', -2.4, 20), ('back', 2.4, -22)): bone(f'cloth_{n}', 'body', (0, 20, z), (r, 0, 0))
for s, n in side2(): bone(f'cloth_{n}', 'body', (2.75 * s, 20, 0), (0, 0, 21 * s))
C('body', 'petti_1', (-3., 13.5, -2.9), (3., 20, 2.9), sa(-.6)); C('body', 'petti_2', (-4.2, 5, -4.2), (4.2, 14, 4.2), sa(-.6)); PH = sa(-.4, hem='G', hw=2)
C('body', 'petti_3', (-7, .6, -7), (7, 4.75, 7), PH); C('body', 'petti_4', (-6, .65, -6), (6, 5.5, 6), PH, (0, 45, 0), (0, 0, 0))
def panel(q):
    x = abs(q.x); y = q.y
    if y < 1.1: return ramp(AU, 4.)
    return damask(sa(.7, 3), AU, 7, 1.3)(q)
C('cloth_front', 'dr_f', (-7, .4, -2.9), (7, 20.5, -2.4), trap(panel, 1.6, .26, 20.5))
OV = melt(dm(.3), 1.2, 4, 3, step=1.4, hem=AU)
def overp(q):
    x = abs(q.x); w = 3.2 + .3 * (20.75 - q.y); c = OV(q)
    if q.face in ('up', 'down') or x > w or c is None: return None
    return em(2.8, .9) if q.face == 'north' and abs(q.x) < .95 and q.y > 5.2 else ramp(AU, 4.6) if abs(q.x) < 1.5 and q.y > 5.2 else c
for s, n in side2(): bone(f'over_{n}', 'body', (1.4 * s, 20.25, -2.6), (19, 22 * s, 11 * s)); C(f'over_{n}', f'dr_o{n[0]}', *mm(s, (.4, 1.2, -3.2), (9.4, 20.75, -2.65)), cut(overp))
flip(M, 'dr_or', 'dr_ol')
S('cloth_right', 'dr_s', (2.75, .3, -8), (3.3, 20.5, 8), trap(melt(dm(.1), .3, 4.5, 8, step=1.4, hem=AU), 2.6, .26, 20.5)); C('cloth_back', 'dr_b', (-8.5, .3, 2.4), (8.5, 20.5, 2.95), trap(melt(dm(.1), .3, 4, 12, step=1.4, hem=AU), 3., .27, 20.5)); bone('train', 'cloth_back', (0, 3.5, 2.9), (-46, 0, 0)); C('train', 'dr_t', (-7.5, -6.5, 2.95), (7.5, 4.2, 3.4), melt(sa(.2), -6.5, 5, 2, step=1.5))
for s, n in side2(): bone(f'bustle_{n}', 'body', (2.2 * s, 20.5, 1.4), (-24, -38 * s, 18 * s)); C(f'bustle_{n}', f'bst_{n[0]}', *mm(s, (.2, 6, 1.6), (7.2, 21, 2.15)), trap(melt(dm(.5), 6, 3.5, 4, step=1.3, hem=AU), 3.2, .3, 21))
flip(M, 'bst_r', 'bst_l'); C('body', 'bow_k', (-1.25, 19.5, 2.2), (1.25, 21.75, 3.5), sa(1.)); S('body', 'bow_l', (1, 19.25, 2.4), (4.5, 22, 3.1), sa(.9), (0, 12, 16), (1.2, 20.6, 2.8))
# ---- 長い柄の黒い手鏡
H = hold(M, 'mirror', 'right_forearm', RH, (.24, 1, -.14), (0, .14, 1)); A = lambda n, a, z, p, *r: C('mirror', n, H + a, H + z, p, *r); MC = 14.75
A('mr_pole', (-.5, -15.5, -.5), (.5, 9, .5), lambda q: ramp(SB, 4.6 - (q.i % 2)) if q.j % 9 else ramp(AU, 4.2)); A('mr_tip', (-.6, -18, -.6), (.6, -15.2, .6), goldm(.2, 0)); A('mr_k1', (-1, -1.9, -1), (1, -1.1, 1), goldm(.4, 0)); A('mr_k2', (-1, 1.1, -1), (1, 1.9, 1), goldm(.4, 0)); A('mr_neck', (-1.25, 7, -1), (1.25, 9.25, 1), goldm(.3))
def glass(q):
    if q.face not in ('north', 'south'): return ramp(AU, 2)
    x, y = q.x - H[0], q.y - H[1] - MC; r = math.hypot(x / 4.2, y / 5.2)
    if r > 1: return None
    if r > .9: return VOID
    return mirr(.2 + .5 * (y / 6), 4)(q)
def rimg(q):
    """鏡の縁: 金の透かしと、内がわの光る輪"""
    if q.face not in ('north', 'south'): return None
    x, y = q.x - H[0], q.y - H[1] - MC; r = math.hypot(x / 4.2, y / 5.2); a = math.degrees(math.atan2(x, y)); o = 1.32 + .1 * abs(math.sin(math.radians(a * 4))) + (.26 * max(0, 1 - abs((a + 180) % 60 - 30) / 9) if abs(a) < 150 else 0)
    if r < .93 or r > o: return None
    return em(4.4) if r < 1.03 else em(3., .9) if r > o - .09 and rnd(int(a // 8), 4) > .25 else ramp(AU, 1.2) if r < 1.09 else ramp(AU, 4.8 - .3 * y / 3 + (noise(q, 2, 5) - .5)) if (a * 1 + 400 * r) % 23 > 5 else ramp(AU, 2.)
bone('glass', 'mirror', fl(H + [0, MC, 0])); C('glass', 'mr_g', H + [-4.5, MC - 5.5, -.4], H + [4.5, MC + 5.5, .1], cut(glass)); A('mr_f1', (-7, MC - 8.5, -.8), (7, MC + 8.5, -.45), cut(rimg)); A('mr_f2', (-7, MC - 8.5, .15), (7, MC + 8.5, .5), cut(rimg)); share(M, 'x') if 0 else None
for k, (x, y, a) in enumerate(((0, 6.6, 0), (4.9, 3.1, -57), (-4.9, 3.1, 57))): p = H + [x, MC + y, -.15]; C('mirror', f'mr_t{k + 1}', p + [-.8, 0, -.75], p + [.8, 2.5, .75], goldm(.5, 0), (0, 0, a), fl(p)); C('mirror', f'mr_u{k + 1}', p + [-.4, 2.4, -.4], p + [.4, 4., .4], goldm(.8, 0), (0, 0, a), fl(p))
import palace_big as Z; Z.marchioness_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'marchioness', None))
