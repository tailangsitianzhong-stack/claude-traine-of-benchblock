#!/usr/bin/env python3
"""石棺の番人 coffin_guard: 砂岩と赤銅の太った墓守。河馬の丸い面、幅広の首飾り、全身の包帯。欠けた太陽を彫った石棺の蓋を両手で大盾に構える。"""
from heavy import *
M = Model('coffin_guard', 128, 2, SH, uvh=128); C, S, bone = M.C, M.S, M.bone; wr = wrapp; sx = lambda l=0., m=0., **k: rock(SX, m, .2, lift=l, **k); gd = gold
base(M, (0, 10, 0), (0, 14, 0), (0, 27, -2.5), (9.75, 24, 0), (10.5, 17, 0), (4.5, 10, 0), (4.5, 6, -.25), (4.5, 2.5, 0), (7.5, 25.5, 0)); bone('cloth_back', 'body', (0, 11.5, 6.25), (4, 0, 0))
RH, LH = np.array([7.75, 15, -11]), np.array([-7.75, 15, -11]); limb(M, 'right_arm', 'right_forearm', (10.5, 9, 0), RH, (1, -.35, .5)); limb(M, 'left_arm', 'left_forearm', (-10.5, 9, 0), LH, (-1, -.35, .5)); feet(M, 4.5, 2.5, lambda s: (5.4 * s, 2.55, -.4 * s), 18)
# ---- 河馬の面: 幅の広い鼻先、下から出た牙、小さな丸い耳、頭の上に低い冠
HP = [(56, 44, 42), (88, 70, 66), (120, 98, 90), (150, 126, 114), (184, 160, 144)]                                # 乾いた河馬の肌
hp = lambda l=0., k=3.4: skin(HP, l, k)
def face(q):
    u = abs(q.x)
    if q.face == 'north' and 29.75 <= q.y < 32: return glowc(4.2 - .6 * (u > 3.5)) if 2 <= u < 4 and 30.25 <= q.y < 31.25 else VOID if 1.5 <= u < 4.5 and q.y < 31.75 - .5 * (u < 2) else hp(.1)(q)
    return hp(-.05)(q)
def snout(q):
    u = abs(q.x)
    if q.face == 'north' and 27 <= q.y < 28.25 and 2 <= u < 3.75: return VOID if q.y < 28 else ramp(HP, 0)
    if q.face == 'north' and (u < .5 and q.y < 26.25 or q.j == q.h - 1): return ramp(HP, .3)
    if q.face == 'up' and 1.75 <= u < 4 and q.z < -12: return ramp(HP, 3.6)
    return hp(.3, 4)(q)
C('head', 'skull', (-4.5, 26.5, -7.5), (4.5, 33.25, 1), face); C('head', 'snout', (-5.5, 24.75, -13), (5.5, 28.75, -7), snout); C('head', 'snout_t', (-3.5, 28.5, -11.25), (3.5, 29.5, -7), hp(.4)); C('head', 'jaw', (-4.75, 23.75, -12), (4.75, 25, -5.5), lambda q: ramp(CL, .6) if q.face == 'up' else hp(-.45)(q)); S('head', 'tusk', (3.5, 23.75, -13.75), (4.75, 26.25, -12.5), met(BN, 1)); S('head', 'ear', (3.5, 32.25, -2.5), (6, 35, -1.25), lambda q: ramp(CO, .8) if q.face == 'north' and min(edge(q)) > 0 else hp(.2)(q), (0, 0, -16), (4, 32.5, -2)); C('head', 'nape', (-3.75, 25, -1), (3.75, 32, 2.5), wr(l=-.1, seed=3))
C('head', 'crown', (-3.25, 33, -5.75), (3.25, 34.75, -.75), lambda q: ramp(LP, 1.6) if q.face != 'up' and q.j == 1 and q.i % 4 < 2 else gd(.1)(q)); C('head', 'browband', (-4.75, 32, -7.9), (4.75, 33.25, -6.75), red(.4))
# ---- 胴: 包帯を巻いた太鼓腹と、色の段の幅広の首飾り
C('chest', 'belly', (-9, 14.25, -6), (9, 22.5, 6), wr(seed=2)); C('chest', 'belly_f', (-6.75, 13.5, -7.75), (6.75, 20.75, -5.75), wr(l=.2, seed=4)); C('chest', 'chest_box', (-8, 22.25, -4.75), (8, 26.75, 4.75), wr(l=-.2, seed=5)); C('chest', 'back', (-6.75, 15.5, 5.75), (6.75, 22, 7.25), wr(l=.1, seed=6)); C('chest', 'neck', (-4, 26.5, -3.5), (4, 28, 3), wr(l=-.9))
band(M, 'chest', 'mantle', (-8.75, 23.75, -6.25), (8.75, 27.25, 6.25), 1, collar((CO, LP, SX), GD, 3)); C('chest', 'bib', (-7, 20.25, -8.4), (7, 24.5, -7.65), cut(lambda q: None if q.face in ('up',) or abs(q.x) > 7 - max(0, 22.5 - q.y) * 1.4 else (gd(.2)(q) if q.j in (0, q.h - 1) or abs(q.x) > 6.4 - max(0, 22.5 - q.y) * 1.4 else ramp(TQ if (q.i // 3) % 2 else CO, 2.1 + .5 * rnd(q.i // 3, q.j // 3)))))
bd = lambda n, b, a, z, r, l=.3, seed=1: C(b, n, a, z, lambda q: ramp(WR, 2.9 + l + (rnd(q.i // 3, q.n) - .5) * .7 - (1.5 if q.face not in ('up', 'down') and q.j == q.h - 1 else 0)), r, [(u + v) / 2 for u, v in zip(a, z)])
bd('wrap_b', 'chest', (-9.5, 16.75, 6.3), (9.5, 18.75, 7.7), (0, 0, 16)); bd('wrap_b2', 'chest', (-9, 18, 6.5), (9, 19.75, 7.9), (0, 0, -20), .1)
C('body', 'hips', (-7.75, 9, -5.25), (7.75, 14.5, 5.25), wr(l=-.2, seed=7)); band(M, 'body', 'belt', (-8.75, 11.25, -6.5), (8.75, 13.5, 6.5), 1, rivets(red(0), GD, 6)); C('body', 'buckle', (-2.5, 10.5, -7.75), (2.5, 14.25, -6.25), boxgem(GD, None, 1, v=4)); S('body', 'tasset', (6.5, 6, -3.75), (9, 11.75, 3.75), trim(red(-.1), GD, 1, sides='bs', lift=.1), (0, 0, 9), (7.5, 11.5, 0)); C('cloth_back', 'flap_b', (-5, 3.75, 6), (5, 12, 6.5), torn(hem_(clothp(SD, .4), CO, 1, 's'), 3.75, 2, .5, 3)); C('body', 'flap_f', (-3.5, 5, -6.5), (3.5, 11.5, -5.75), torn(hem_(clothp(SD, .5), CO, 1, 's'), 5, 1.5, .5, 4))
# ---- 腕: 包帯、赤銅の肩当てと腕輪
R_, O_ = (0, 0, -14), (7.5, 25.5, 0); P_ = lambda n, a, z, p: S('right_pauldron', n, a, z, p, R_, O_)
P_('pad', (7, 22.5, -5), (14.5, 28.5, 5), trim(red(0), GD, 1, lift=.2)); P_('pad_t', (8, 28.25, -3), (13, 29.75, 3), gd(.1)); P_('pad_l', (13.25, 20.75, -4), (15, 25.5, 4), sx(.1, crack=.3))
S('right_arm', 'arm', (7.75, 16.25, -2.75), (13, 24.5, 2.75), wr(seed=8)); S('right_forearm', 'fore', (7.25, 11, -3.25), (13.75, 18, 3.25), wr(l=.1, seed=9)); [S('right_forearm', f'ring_{n}', *v) for n, v in (('a', ((6.75, 15.75, -3.75), (14.25, 17.25, 3.75), red(.3))), ('b', ((6.75, 11.25, -3.75), (14.25, 12.75, 3.75), gd(.1))))]; S('right_forearm', 'hand', (8, 7.25, -2.75), (13, 11.5, 2.75), hp(.1))
# ---- 脚: 短く太い包帯の脚、河馬の足
S('right_leg', 'thigh', (.75, 5.75, -3.75), (8.5, 10.5, 3.75), wr(l=-.1, seed=10)); S('right_shin', 'shin', (1, 3, -3.5), (8, 6.75, 3.25), wr(seed=11)); S('right_shin', 'greave', (1.5, 3.75, -4.75), (7.5, 8, -3), trim(red(0), GD, 1, lift=.2)); S('right_foot', 'foot', (.5, 0, -4.25), (8.5, 3.25, 4.25), hp(-.1)); [S('right_foot', f'toe_{k + 1}', (.6 + 2.65 * k, 0, -6.5), (3.05 + 2.65 * k, 2.25 + .25 * (k == 1), -3.75), hp(.45 - .25 * (k % 2))) for k in range(3)]
# ---- 石棺の蓋: 人形の棺の輪郭。-Z が表。両手は肩の横の縁を握る
H = hold(M, 'lid', 'right_forearm', RH, (0, 1, .06), (0, -.06, 1)); O = H + [-7.75, -3, 0]; A = lambda n, a, z, p, *r: C('lid', n, O + a, O + z, p, *r); T_ = [(-10.5, -8.5, 5), (-8.5, -3.5, 6.25), (-3.5, 6.5, 7.75), (6.5, 8.75, 6.25), (8.75, 10.25, 4.25)]
for k, (a, b, w) in enumerate(T_): A(f'slab_{k + 1}', (-w, a, -1.25), (w, b, 1.25), trim(sx(-.1, crack=.7), CO, 2, ('north', 'south'), 's' + 'b' * (k == 0) + 't' * (k > 2), lift=.3))
def relief(q):
    x, y = q.x - O[0], q.y - O[1]; r = math.hypot(x, y - 1.25)
    if q.face != 'north': return sx(.5, crack=0)(q)
    p = (lambda q: ramp(RU, .2 + .5 * rnd(q.i // 2, q.j // 2, 4))) if r < 5.6 else (lambda q: ramp(GD, 3.1 if q.i + q.j < q.w else 2)) if r < 6.2 else sx(.35, crack=.5)
    return stamp(p, SUNB, O[0], O[1] + 1.25, halo=False, v=4.2)(q)
A('panel', (-6.5, -3.75, -2.25), (6.5, 6.25, -1), relief)
def legs_(q):
    x = q.x - O[0]
    if q.face != 'north': return sx(.35, crack=0)(q)
    if abs(x) < 1.75: return ramp(GD, 2.9) if q.j % 4 == 1 and abs(x) < 1 or q.j % 4 == 2 and abs(x) < .5 else ramp(CO, .6)
    return ramp(CO, 1.9) if q.j % 7 in (5, 6) else glyphs(sx(.3, crack=0), SX, ('north',), 1, 5, v=.6)(q)
A('panel_low', (-5, -8.75, -2), (5, -3.5, -1), legs_); A('panel_foot', (-3.75, -10.25, -2.25), (3.75, -8.5, -1), trim(sx(.2, crack=0), CO, 1, lift=.4))
A('hood', (-3.25, 6, -2), (3.25, 9.75, -1), glyphs(trim(sx(.3, crack=0), CO, 1, sides='ts', lift=.4), SX, ('north',), 2, 3, v=.5)); A('boss', (-1.5, 7.25, -2.75), (1.5, 10, -1.75), boxgem(GD, TQ, 1))
for s, n in ((1, 'r'), (-1, 'l')): A(f'clamp_{n}', *mm(s, (6.75, 1.75, -1.9), (8.25, 4.25, 1.9)), rivets(red(.3), GD, 4)); A(f'bar_{n}', *mm(s, (4.75, -8.25, -2.4), (6.75, -7, 1.75)), red(.2))
twin(M, 'clamp_r', 'clamp_l'); twin(M, 'bar_r', 'bar_l')
S('right_forearm', 'thumb', (6.75, 7.5, -3), (8.5, 10.25, -1), hp(.5))
for n, b, p, d, L, w, sw in [('rib_hipr', 'body', (6, 12, 6), (.35, -.8, .6), 9, 1.5, (.3, -1, .1)), ('rib_hipl', 'body', (-6.5, 12.5, 6), (-.5, -.7, .6), 7.5, 1.5, (-.2, -1, .2)), ('rib_neck', 'chest', (-5, 26, 6), (-.5, -.2, .8), 7, 1.5, (-.3, -.9, .3))]: ribbon(M, n, b, p, d, L, w, (0, 0, 1), sway=sw)
import heavy_foes as Z
if __name__ == '__main__': finish(M, getattr(Z, 'coffin', None))
