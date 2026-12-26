#!/usr/bin/env python3
"""影絵の射手 silhouette_archer: 芝居の切り絵の人形。3枚の薄い板を重ね、金の留め針で関節をつないである。縁だけが橙に燃え、体には月と星が抜いてある。弓も同じ切り絵。"""
from palace import *
M = Model('silhouette_archer', 128, 2, SH, uvh=96); C, S, bone = M.C, M.S, M.bone
base(M, (0, 10, 0), (0, 12.5, 0), (0, 18, -.5), (3.6, 16.75, -.25), (4.4, 13, -.25), (1.7, 10, 0), (1.7, 5.75, 0), (1.7, 1.25, 0), (3.6, 17, 0))
RH, LH = np.array([6., 11.5, -2.]), np.array([-8.5, 12.75, -2.75]); limb(M, 'right_arm', 'right_forearm', (4.4, 9.25, -.25), RH, (1, .1, .1)); limb(M, 'left_arm', 'left_forearm', (-4.4, 9.25, -.25), LH, (-1, -.3, .1)); feet(M, 1.7, 1.25, lambda s: (2.3 * s, 1.25, -.4 * s), 4)
mr = lambda P: (lambda f: (lambda x, y: f(abs(x), y)))(poly(P)); disc = lambda cx, cy, r: (lambda x, y: math.hypot(x - cx, y - cy) < r); anyof = lambda *F_: (lambda x, y: any(f(x, y) for f in F_))
moon = lambda cx, cy, r: (lambda x, y: math.hypot(x - cx, y - cy) < r and math.hypot(x - cx - .75 * r, y - cy - .3 * r) > r * .85); star4 = lambda cx, cy, r: (lambda x, y: abs(x - cx) ** .55 + abs(y - cy) ** .55 < r ** .55)
def plate_(b, n, a, z, sil, **k): C(b, n, a, z, paper(sil, **k))
# ---- 奥の板: ぎざぎざの外套。裾は雫になる
bone('cape_1', 'chest', (0, 17.5, 1.75), (-4, 0, 0)); bone('cape_2', 'cape_1', (0, 9.5, 1.75), (-4, 0, 0))
cape = lambda x, y: abs(x) < 3.2 + (17.5 - y) * .28 + .5 * math.sin(y * 2.2) * (y < 15) and y < 18 - .25 * abs(x)
hole = anyof(moon(-2.6, 12.6, 1.7), star4(2.6, 13.4, 1.6), star4(3.6, 10.6, 1.), star4(-3.8, 9.9, .9), star4(1.2, 10.9, .9))
low_ = lambda x, y: cape(x, y) and y > 3.2 + 1.9 * abs(math.sin(x * 1.05 + .4)) + 2.4 * abs(math.sin(x * .45)) - 1.2 * (abs(x) > 4)
C('cape_1', 'cp_1', (-6, 9.5, 1.5), (6, 18, 2.), paper(cape, 3.2, DR, 2.6, dirs='lr', holes= lambda x, y: hole(x, y) and y > 9.9, lit_=.75, back=2.4)); C('cape_2', 'cp_2', (-7.5, 1, 1.45), (7.5, 9.5, 1.95), paper(low_, 2.7, DR, 2.4, hole, lit_=.75, back=2., dirs='lrd')); bone('cape_d', 'cape_2', (0, 3.5, 1.7))
for k, (x, y, L) in enumerate(((-5, 3.5, 2.5), (-1.5, 3, 2), (2.6, 2.75, 1.5), (5.2, 4., 2.5))): C('cape_d', f'cd_{k + 1}', (x - .5, y - L, 1.5), (x + .5, y, 1.9), paper(lambda u, v, x=x, y=y, L=L: abs(u - x) < .45 * min(1, (v - y + L) * 1.3) and not (.45 < (y - v) / L < .6), 2.6, DR, None))
# ---- 中の板: 胴と腰。くびれた上着に金の留め金
torso = mr([(0, 9), (2.6, 9), (3.2, 8.4), (2.9, 10.4), (1.75, 12.4), (2.9, 15), (4.2, 17.2), (3.4, 18), (0, 18)]); C('chest', 'torso', (-4.5, 12.25, -.25), (4.5, 18, .25), paper(torso, 4., SB, 3.6, anyof(star4(0, 13.6, .9)), back=3, dirs='lr')); skirt = mr([(0, 12.5), (1.9, 12.5), (3.2, 9.8), (4., 7.5), (2.9, 8.2), (2.4, 6.6), (1.4, 8), (.6, 6.2), (0, 7.4)])
C('body', 'hips', (-4.25, 6, -.27), (4.25, 12.5, .23), paper(skirt, 3.7, SB, 3.4, anyof(star4(-1.9, 9.4, .8), star4(1.9, 9.4, .8)), back=3, dirs='d')); C('body', 'belt', (-2.4, 11, -.75), (2.4, 12, .6), goldm(0)); C('body', 'buckle', (-.75, 10.75, -1.1), (.75, 12.25, -.5), goldm(.6, 0), (0, 0, 45), (0, 11.5, -.8))
# ---- 手前の板: 肩掛けの襟
mant = mr([(0, 14.2), (.9, 15.2), (1.7, 14.4), (2.6, 15.6), (3.5, 14.9), (5.4, 16.9), (3.6, 18.2), (1.6, 19), (0, 18.2)]); C('chest', 'mantle', (-5.5, 14, -1.75), (5.5, 19, -1.25), paper(mant, 4., DR, 3.4, anyof(star4(-2.8, 16.8, .9), star4(2.8, 16.8, .9), disc(0, 16.4, .45)), back=3, dirs='u'))
# ---- 頭: 横に張った羽根帽子の切り絵、半分の仮面
hat = anyof(mr([(0, 23.2), (4.2, 22.6), (5.1, 23.4), (3, 24.3), (0, 24.6)]), poly([(-2.4, 24), (2.4, 24), (2., 26.2), (.6, 26.9), (-1.4, 26.4)]), poly([(1.4, 24.2), (3.2, 26.2), (5.6, 27.9), (5.4, 26.6), (6.3, 26.4), (4.9, 25.3), (5.4, 24.6), (3.4, 24.2)]))
C('head', 'hat', (-5.5, 22.5, -1.25), (6.5, 28, -.75), paper(hat, 4., DR, 3.6, anyof(star4(-.2, 25.2, .8)), back=3, dirs='u')); face_ = mr([(0, 17.6), (1.1, 18.2), (2.3, 20), (2.6, 23.3), (0, 23.6)]); C('head', 'head_p', (-3, 17.5, -.75), (3, 24, -.25), paper(face_, 3.6, SB, None, back=3)); hair = mr([(0, 23), (2.7, 23), (3.4, 20), (3., 17.4), (3.7, 15.4), (2.2, 16.6), (1.6, 15), (0, 16.4)]); C('head', 'hair', (-4, 15, .2), (4, 23, .7), paper(hair, 2.8, SB, 2.6, back=2.6, lit_=.7, dirs='lr'))
def mask(q):
    if q.face not in ('north', 'south'): return None
    x, y = q.x, q.y; w = 2.7 - .5 * max(0, 21 - y)
    if abs(x) > w or y < 19.4 + .5 * (abs(x) < .5) or y > 22.9 - .25 * abs(x): return None
    e = eyeh(math.copysign(1.4, x), 21.35, 1.1, .75, math.copysign(16, x))(x, y)
    if e > -.8: return eyec(e, .8)
    return ramp(AU, 4.6 - .4 * abs(x) + .3 * (y - 21) + (noise(q, 3, 2) - .5)) if x > -.4 or cracks(q, 3, 4) > .3 else ramp(AU, .4)
C('head', 'mask', (-3, 19, -2), (3, 23, -1.5), cut(mask)); C('head', 'pin_h', (-.5, 23, -2.1), (.5, 24, -.5), goldm(.6, 0), (0, 0, 45), (0, 23.5, -1.3))
# ---- 腕と脚: 1枚ずつの板を金の針でとめる
def limbp(cx, y0, y1, w0, w1, bump_=.0): return lambda x, y: abs(x - cx) < w0 + (w1 - w0) * (y - y0) / (y1 - y0) + bump_ * math.sin(math.pi * (y - y0) / (y1 - y0)) and y0 <= y <= y1
S('right_arm', 'arm', (2.75, 12.5, -.5), (5.75, 17.5, 0), paper(limbp(4.1, 12.5, 17.5, .85, 1.1, .25), 4., SB, 3.4, back=3, dirs='o')); glove = lambda x, y: limbp(4.4, 10, 13.5, .7, 1., .1)(x, y) or (abs(x - 4.4) < 1.1 and 9.9 < y < 10.9) or (8 <= y <= 10 and abs(x - 4.4) < .9 and not (y < 8.8 and int((x - 4.4 + .9) / .5) % 2))
S('right_forearm', 'fore', (3.15, 8, -.55), (5.65, 13.5, -.05), paper(glove, 4.2, SB, 3.4, back=3, dirs='o')); S('right_arm', 'pin_s', (3.1, 16.25, -1.), (4.1, 17.25, .5), goldm(.4, 0)); S('right_forearm', 'pin_e', (3.9, 12.5, -.95), (4.9, 13.5, .4), goldm(.4, 0))
S('right_leg', 'thigh', (.2, 5.25, -.45), (3.2, 10.25, .05), paper(limbp(1.7, 5.25, 10.25, .85, 1.3, .1), 3.6, SB, 3., back=3, dirs='o')); shin = lambda x, y: limbp(1.7, 1, 6.2, .6, .95, .35)(x, y); S('right_shin', 'shin', (.2, 1, -.5), (3.2, 6.25, 0), paper(shin, 3.8, SB, 3.2, back=3, dirs='o')); S('right_shin', 'pin_k', (1.2, 5.25, -.9), (2.2, 6.25, .4), goldm(.3, 0)); S('right_foot', 'shoe', (1.1, 0, -2.6), (2.3, 1.4, 1.), shade(.8)); S('right_foot', 'curl', (1.35, .75, -3.5), (2.05, 2., -2.4), goldm(.2, 0))
# ---- 弓: 鳥の翼の形に抜いた切り絵。弦は光る。ふだんは体と同じ向き、撃つ時に横を向く
B = hold(M, 'bow', 'left_forearm', LH, (-.05, 1, 0), (1, 0, 0)); BH, BX = 12.5, 5.25
def bow(z, y):
    z, y = z - B[2] - 2, y - B[1]; a = abs(y); u = a / BH; c = -1.9 + 5.1 * u ** 2.1 - 1.6 * math.exp(-((u - .55) / .2) ** 2) * .55; w = 1.3 - .7 * u + .35 * math.exp(-((u - .32) / .12) ** 2)
    if abs(z - c) < w and a < BH: return True
    return any(poly([(c0 - .4, y0), (c0 - 2.6, y0 + 2.4), (c0 + .4, y0 + 1.6)])(z, a) for c0, y0 in ((-1.7, 3.), (-1.35, 5.4), (-.4, 7.8)))
C('bow', 'bw', B + [-.25, -BH, -3.25], B + [.25, BH, 5.5], paper(bow, 4., DR, 4., lambda z, y: abs(abs(y - B[1]) - 4.4) < .8 and abs(z - B[2] - .25) < .3, faces=('east', 'west'), axis='z', dirs='l')); C('bow', 'bw_grip', B + [-.6, -1.5, -.75], B + [.6, 1.5, .75], goldm(.2))
for s, n in ((1, 'u'), (-1, 'd')): bone(f'string_{n}', 'bow', fl(B + [0, 12 * s, BX - .4])); C(f'string_{n}', f'st_{n}', B + [-.25, min(0, 12 * s), BX - .65], B + [.25, max(0, 12 * s), BX - .15], lambda q: em(4.)); share(M, 'str')
# ---- 矢: ふだんは右手に下げる
A_ = hold(M, 'arrow', 'right_forearm', RH + [0, .25, -.6], (.42, -.6, -.68), (0, .8, -.7))
C('arrow', 'ar_s', A_ + [-.25, -1, -.25], A_ + [.25, 11, .25], lambda q: em(4.6, .8) if rnd(q.j // 2, 3) > .35 else ramp(AU, 3.6)); C('arrow', 'ar_t', A_ + [-1.25, 10, -.2], A_ + [1.25, 13.5, .2], paper(lambda x, y: abs(x - A_[0]) < 1.2 * min(1, (A_[1] + 13.5 - y) / 2.4) * min(1, (y - A_[1] - 9.8) * 1.4), 4.6, AU, 5.)); C('arrow', 'ar_f', A_ + [-1.25, -1.5, -.2], A_ + [1.25, 1.75, .2], paper(lambda x, y: .1 < abs(x - A_[0]) < 1.2 and abs(y - A_[1] - .2 + abs(x - A_[0]) * .8) < 1.1, 4.2, DR, 3.6))
import palace_small as Z; Z.archer_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'archer', None))
