#!/usr/bin/env python3
"""犬面の処刑人 jackal_executioner: 黒と金の犬の仮面と縞の頭巾、砂色の裸の上半身の大男。鋲の腕甲、鎖の前垂れ、身の丈ほどの黒い両刃の大斧。帯の金具に欠けた太陽。"""
from trial import *
M = Model('jackal_executioner', 256, 2, SH, uvh=160); C, S, bone = M.C, M.S, M.bone; sk = skin; ob = lambda l=0.: met(OB, l - .2); go = gold; bl = lambda l=0.: clothp(OB, l + .2)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 20, 0)); bone('chest', 'body', (0, 24.5, 0)); bone('head', 'chest', (0, 35.5, -1)); bone('cloth_front', 'body', (0, 21, -4.5)); bone('cloth_back', 'body', (0, 21, 4), (6, 0, 0))
for s, n in side2():
    bone(f'{n}_arm', 'chest', (9.75 * s, 33.5, 0)); bone(f'{n}_forearm', f'{n}_arm', (10.5 * s, 25, 0)); bone(f'{n}_leg', 'root', (4.5 * s, 20, 0)); bone(f'{n}_shin', f'{n}_leg', (4.5 * s, 11.25, -.4)); bone(f'{n}_foot', f'{n}_shin', (4.5 * s, 3.5, 0)); bone(f'cloth_{n}', 'body', (6 * s, 21, 0), (0, 0, 7 * s))
RH, LH = np.array([14, 23.5, -6]), np.array([-5, 20.25, -9.25]); limb(M, 'right_arm', 'right_forearm', (10.5, 14.75, 0), RH, (1, -.3, .7)); limb(M, 'left_arm', 'left_forearm', (-10.5, 14.75, 0), LH, (-1, -.3, .5)); feet(M, 4.5, 3.5, lambda s: (6.75 * s, 3.5, -1 * s), 16)
# ---- 犬の仮面
def face(q):
    if q.face == 'north':
        u, y = abs(q.x), q.y
        if 1.5 <= u < 3.75 and 39 + (u - 1.5) * .3 <= y < 40.4 + (u - 1.5) * .35: return glowc(4.3 - .7 * (u > 3) - .5 * (y < 39.8))
        if 1. <= u < 4.25 and 38.5 + (u - 1.5) * .3 <= y < 41 + (u - 1.5) * .35: return ramp(GD, 2.6)
    return ob(.35)(q)
C('head', 'skull', (-4.25, 35.75, -5.5), (4.25, 42.5, 2.5), face); C('head', 'skull_t', (-3.5, 42.25, -4.75), (3.5, 43.5, 1.5), ob(.8)); S('head', 'brow', (.75, 40.9, -6.25), (4.5, 41.9, -5), ob(.9), (0, 0, 12), (.75, 41, -5.5)); C('head', 'stripe', (-1, 40.5, -6.1), (1, 44, -1), trim(ob(.2), GD))
C('head', 'muz_a', (-2.25, 37, -9.5), (2.25, 39.75, -5), ob(.6)); C('head', 'muz_b', (-1.6, 36.9, -14), (1.6, 39, -9), ob(.8), (7, 0, 0), (0, 39, -9)); C('head', 'nose', (-1.1, 37.6, -14.75), (1.1, 39, -13.75), ob(-.4), (7, 0, 0), (0, 39, -9)); C('head', 'jaw', (-1.4, 34.9, -12.25), (1.4, 36.25, -4.75), ob(.1)); C('head', 'teeth', (-1.75, 36.1, -13), (1.75, 37.1, -6.5), cut(lambda q: None if q.face in ('up', 'down') or (q.i % 2 and q.j) else ramp(GD, 3.4 - q.j * .8)))
def ear(q):
    if q.face == 'north' and min(edge(q)[0], 1) and q.w > 2: return ramp(GD, 2.4 + (rnd(q.i, q.j) - .5))
    return ob(.6)(q)
for k, (y0, y1, x0, x1, d) in enumerate(((42, 45, 1.75, 4.5, 2), (44.9, 47.5, 2, 4.25, 1.6), (47.4, 49, 2.4, 3.9, 1.2))): S('head', f'ear_{k + 1}', (x0, y0, -1.5 - d / 2), (x1, y1, -1.5 + d / 2), ear, (0, 0, -5), (3, 42, -1.5))
nm = lambda: nemes(GD, OB, 3); C('head', 'nem_t', (-5, 40, -3.5), (5, 43, 4), nm()); S('head', 'nem_s', (4, 33.5, -3.75), (6.5, 41.5, 3.5), nm(), (0, 0, 8), (4.5, 41, 0)); C('head', 'nem_b', (-5.5, 32, 2.5), (5.5, 42, 5), nm()); S('head', 'lappet', (3.25, 28.5, -6.25), (6, 38, -4), nemes(GD, OB, 3, GD))
# ---- 胴
PEC = [[(.2, 33.5), (.2, 28.75), (3.5, 28), (7, 28.9)]]; ABS = [[(0, 28), (0, 21)], [(.2, 26.2), (3, 26.4)], [(.2, 24.2), (3, 24.4)], [(3.4, 28), (3.4, 21)]]
C('chest', 'chest_box', (-8.25, 27.5, -4), (8.25, 35.25, 4.25), sk()); S('chest', 'pec', (.1, 28.5, -5.1), (7.75, 33.75, -3.5), sk(l=.35), (0, 5, 0), (0, 31, -4)); C('chest', 'chest_low', (-7, 24.5, -3.6), (7, 28, 3.6), shape(sk(l=-.1), ABS, SN)); C('chest', 'neck', (-3.25, 34, -3), (3.25, 37, 3), sk(l=-.5)); S('chest', 'trap', (2, 34, -2.5), (8, 36.75, 3), sk(l=.2), (0, 0, -14), (4, 35, 0)); C('chest', 'back', (-7, 27, 3.75), (7, 34.5, 5.25), shape(sk(l=.1), [[(0, 27), (0, 35)], [(6, 34), (1.5, 29)]], SN, 1.1, ('south',)))
C('chest', 'collar_f', (-8, 28, -5.9), (8, 36, -5.4), arccollar(0, 36.5, (3.5, 8), (TQ, RD_), 14)); C('chest', 'collar_b', (-8, 28, 5.3), (8, 36, 5.8), arccollar(0, 36.5, (3.5, 8), (TQ, RD_), 14)); C('chest', 'collar_t', (-7, 34.75, -5.4), (7, 36, 5.3), collar([[RD_, GD, TQ, OB]]))
C('body', 'waist', (-6.5, 19, -3.5), (6.5, 25, 3.5), shape(sk(l=-.2), ABS, SN)); C('body', 'belt', (-7.25, 19.5, -4.25), (7.25, 22.75, 4.25), trim(lambda q: ramp(BN, .4 if (q.i + q.j) % 4 in (0, 1) and q.j % 2 else 1.8), GD, sides='tb', lift=-1.2)); C('body', 'buckle', (-3.25, 18, -5.75), (3.25, 24.5, -4), sun(trim(trim(lambda q: ramp(BZ, .2), GD, 1), GD, 1), 0, 21.25, v=4))
def chn(q):
    if q.face not in ('north', 'south'): return None
    k, m = divmod(q.i, 4); L = (10, 13, 16, 13, 10)[min(4, k)]; j = q.j + 2 * (k % 2)
    if q.j > L * 2 - 1 or m == 3: return None
    return ramp(ST, 2.8 + (rnd(k, j // 4) - .5)) if (m in (0, 2) and j % 4 != 3) or (m == 1 and j % 4 in (0, 2)) else ramp(ST, .1)
C('cloth_front', 'chains', (-4.75, 3.5, -5.6), (4.75, 19.5, -5.1), cut(chn)); S('cloth_right', 'rag_f', (3.75, 11, -4.75), (7.25, 21, -4.25), torn(bl(), 11, 4, .5, 3)); S('cloth_right', 'rag_s', (6.75, 11, -4.25), (7.25, 21, 4.25), torn(bl(-.2), 11, 4, .5, 4)); C('cloth_front', 'rag_c', (-4, 12, -4.9), (4, 20.5, -4.4), torn(bl(-.4), 12, 3, .5, 9)); C('cloth_back', 'rag_b', (-6.5, 9, 4.75), (6.5, 21, 5.25), torn(bl(-.1), 9, 5, .5, 5)); C('body', 'wrapw', (-7, 17.5, -4), (7, 20, 4), bl(.4))
# ---- 腕
S('right_arm', 'delt', (7.5, 28, -3.5), (13.75, 35.75, 3.5), sk(l=.2), (0, 0, -8), (9.75, 33.5, 0)); S('right_arm', 'arm', (8, 23.5, -3), (13.25, 29.5, 3), sk(l=-.05)); C('left_arm', 'armlet', (-13.6, 25.75, -3.35), (-7.65, 28, 3.35), go(.1)); C('left_arm', 'armlet_g', (-14.25, 25.25, -1.75), (-13.25, 28.5, 1.75), boxgem(GD, OB)); S('right_forearm', 'elbow', (8.25, 23, -2.9), (13, 26, 2.9), sk(l=-.1))
S('right_forearm', 'brace', (7.6, 18.5, -3.4), (13.6, 24.25, 3.4), trim(ob(.1), GD, 2, sides='tb')); S('right_forearm', 'hand', (8.25, 13, -2.75), (12.75, 18.75, 2.75), sk(l=.25)); [S('right_forearm', f'finger_{k + 1}', (7.6, 12.75, -2.8 + 1.9 * k), (9.75, 16, -1.1 + 1.9 * k), sk(l=.5 - .25 * (k % 2))) for k in range(3)]
for k, (x, y, z, f) in enumerate([(14, 22.5, -1.5, 0), (14, 20.2, 1.5, 0), (14, 22.5, 1.75, 0), (14, 20.2, -1.75, 0), (9.2, 22.4, -4, 1), (12, 22.4, -4, 1), (9.2, 20.2, -4, 1), (12, 20.2, -4, 1)]): a = (.75, .5)[f]; S('right_forearm', f'stud_{k + 1}', (x - a, y - .5, z - (.5 if not f else .75)), (x + a, y + .5, z + (.5 if not f else .75)), go(.6))
# ---- 脚
S('right_leg', 'thigh', (1.25, 10.5, -3.5), (7.75, 19.5, 3.5), sk(l=-.05)); S('right_shin', 'shin', (1.5, 3, -3), (7.5, 12, 3.1), sk()); S('right_shin', 'knee', (2.25, 10, -3.9), (6.75, 13.25, -2.75), sk(l=.35)); S('right_shin', 'calf', (2, 6.5, 2.75), (7, 11.25, 4), sk(l=.1)); S('right_shin', 'wrap', (1.2, 4, -3.35), (7.8, 9.75, 3.45), wrapp(OB, .1, 3, .12)); S('right_foot', 'foot', (1.25, 0, -4), (7.75, 4, 3.5), sk(l=.05)); [S('right_foot', f'toe_{k + 1}', (1.2 + 2.2 * k, 0, -6.5), (3.2 + 2.2 * k, 2.5 - .25 * k, -3.75), sk(l=.35 - .15 * (k % 2))) for k in range(3)]
# ---- 大斧: +Y が頭、+X が大きい刃
H = hold(M, 'axe', 'right_forearm', RH, LH - RH, (0, .25, -1)); A = lambda n, a, z, p, *r: C('axe', n, H + a, H + z, p, *r); T_ = 34.
A('haft', (-.85, -8, -.85), (.85, 39, .85), grain(LB, .4)); bw = wrapp(BN, -.3, 3, .1); A('haft_w1', (-1.1, 3, -1.1), (1.1, 13, 1.1), bw); [A(f'haft_w{k + 2}', (-w, y, -w), (w, y + 2, w), wrapp(BN, -.1, 2, .1, k)) for k, (y, w) in enumerate(((21.5, 1.25), (23.4, 1.45), (25.3, 1.65)))]; A('pom', (-1.5, -10.5, -1.5), (1.5, -7.5, 1.5), sk(BN, .1)); A('pom_b', (-1.85, -11.5, -1.85), (1.85, -9.25, 1.85), sk(BN, .4)); A('haft_t', (-1.35, 38, -1.35), (1.35, 41, 1.35), sk(BN, .2))
def sock(q):
    if q.face in ('up', 'down') or min(edge(q)) < 1: return ramp(GD, 2.8 - .8 * (q.face == 'down'))
    u, v = q.i / (q.w - 1), q.j / (q.h - 1); return ramp(GD, 3) if abs(u - v) < .1 or abs(u + v - 1) < .1 else ramp(OB, .4)
A('sock', (-3, T_ - 4.5, -2.25), (3, T_ + 4.5, 2.25), sock)
def dark(o, R0):
    def f(q):
        if q.face not in ('north', 'south'): return ramp(OB, 1.6)
        n = cracks(q, 4.5, 8); return ramp(GD, 2.4 + rnd(q.i, q.j)) if n < .36 and noise(q, 6, 2) > .5 else ramp(OB, 1.3 + (noise(q, 3, 1) - .5) * 1.6)
    return f
steel = lambda q: ramp(ST, (4 if q.j <= 1 else 2.6) + (rnd(q.i // 2, q.j, q.n) - .5) * 1.1) if q.face in ('north', 'south') else ramp(ST, 3.7 if q.face == 'up' else 1.8)
O = H + [0, T_, 0]
for nm_, s, cx, r, w, n, hw, neck in (('big', 1, -1., 11.25, 6, 18, 3, ((2.5, 6, 3.5), (5.5, 8.5, 5.5), (8, 10, 7.5))), ('sml', -1, -.5, 7, 3.5, 14, 2, ((2.5, 5, 2.75), (4.5, 6.5, 4.25)))):
    for k, (x0, x1, h) in enumerate(neck): a, z = mm(s, (x0, -h, -.8 + .05 * k), (x1, h, .8 - .05 * k)); C('axe', f'{nm_}_n{k + 1}', O + a, O + z, dark(O, 0))
    c = O + [cx * s, 0, 0]; keep_ = [k for k in range(-hw, hw + 1)]; q0 = n // 4 * 0; ang = 360 / n
    for k in keep_:
        a = -90 * s + ang * k; L = 2 * (r + w / 2) * math.tan(math.pi / n); e = abs(k) / (hw + .01); d = .03 * (k % 2); ww = w * (1 - .35 * e * e); ww = round(ww * 2) / 2
        C('axe', f'{nm_}_b{k + hw + 1}', c + [-L / 2, r + w / 2 - ww, -.65 - d], c + [L / 2, r + w / 2, .65 + d], dark(O, 0), (0, 0, a), fl(c)); C('axe', f'{nm_}_e{k + hw + 1}', c + [-L / 2 - .05, r + w / 2 - .05, -.4 - d], c + [L / 2 + .05, r + w / 2 + (2 if k % 2 == 0 else 1.75) + .5 * (abs(k) == hw), .4 + d], steel, (0, 0, a), fl(c))
import trial_big as Z; Z.jackal_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'jackal', None))
