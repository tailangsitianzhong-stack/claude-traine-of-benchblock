#!/usr/bin/env python3
"""葬送の楽士 dirge_fiddler: 溶けて垂れたつばの広い帽子、口の無い細長い泣き仮面、背の曲がった長い外套。肩に黒いヴァイオリン、右手に長い弓。4本の弦だけが暗闇で光る。"""
from palace import *
M = Model('dirge_fiddler', 128, 2, SH, uvh=96); C, S, bone = M.C, M.S, M.bone; sa, sb = satin, shade
base(M, (0, 8.5, 0), (0, 11, .5), (0, 16, -1.5), (3.3, 15, 0), (3.9, 11.75, 0), (1.6, 8.5, 0), (1.6, 5, -.2), (1.6, 1.25, 0), (3.4, 15.5, 0))
for n, z, r in (('front', -2.4, 4), ('back', 2.6, -7)): bone(f'cloth_{n}', 'body', (0, 9.5, z), (r, 0, 0))
for s, n in side2(): bone(f'cloth_{n}', 'body', (2.6 * s, 9.5, 0), (0, 0, 9 * s))
RH, LH = np.array([4.75, 13.75, -7.25]), np.array([-8., 15.2, -7.]); limb(M, 'right_arm', 'right_forearm', (3.9, 7.5, 0), RH, (1, -.4, .2)); limb(M, 'left_arm', 'left_forearm', (-3.9, 7.5, 0), LH, (-1, -1, .2)); feet(M, 1.6, 1.25, lambda s: (1.8 * s, 1.25, -.4 * s), 12)
# ---- 頭: 細長い面と、しおれた帽子
C('head', 'dark', (-2.25, 16, -2.75), (2.25, 22, 1.5), sb(-.4)); C('head', 'hair', (-2.75, 13.75, .25), (2.75, 21.5, 2.25), melt(sb(.4), 13.75, 3.5, 6, step=1.1)); S('head', 'lock', (2., 14.5, -2.6), (3., 21.5, .5), melt(sb(.6), 14.5, 3, 9, step=.9))
def mask(q):
    if q.face not in ('north', 'south'): return None
    x, y = q.x, q.y; w = 2.3 - .13 * max(0, 19 - y) ** 1.5
    if abs(x) > w or y < 14.5: return None
    e = eyeh(math.copysign(1.1, x), 19.3, 1.05, .85, math.copysign(-28, x))(x, y)
    if e > -.9: return eyec(e, .9)
    if abs(abs(x) - 1.45) < .28 and 15.6 + .8 * (x > 0) < y < 19: return em(3.9 - .25 * (19 - y))                       # 涙の筋
    if abs(x) < .3 and 17 < y < 20.5: return ramp(AU, 5.6)
    if x < 0 and cracks(q, 4, 8) < .22: return ramp(AU, .3)
    return ramp(AU, 4.2 - .5 * abs(x) - .16 * (20 - y) + (noise(q, 3, 2) - .5) * .7)                                 # 口は無い
C('head', 'mask', (-2.5, 14.5, -3.75), (2.5, 21, -3.25), cut(mask))
felt = lambda l=0.: sb(l + .5, .6)
for k, a in enumerate((0, 45)): C('head', f'brim_{k + 1}', (-6.25, 20.75 + .02 * k, -3.6), (6.25, 21.5 + .02 * k, 3.6) if k else (6.25, 21.5, 3.6), lambda q: em(2.9, .8) if q.face in ('north', 'south', 'east', 'west') and q.j == q.h - 1 and rnd(q.i // 3, q.n, F(q)) > .3 else felt(.3)(q), (0, a, 0), (0, 21, 0)) if 0 else None
def brim(q):
    if not flat_(q): return None
    r = math.hypot(q.x, q.z + .4) + .5 * noise(q, 5, 7); return None if r > 7. else em(3.1, .85) if r > 6.5 and rnd(int(math.degrees(math.atan2(q.x, q.z)) // 14), 4) > .28 else ramp(SB, (4.6 if q.face == 'up' else 1.4) - .16 * r + .5 * math.sin(r * 2.4))
C('head', 'brim', (-7, 20.9, -7), (7, 21.4, 7), cut(brim)); C('head', 'brim_u', (-4.5, 21.3, -4.25), (4.5, 22, 3.75), felt(.3))
for k, (x, z, a, w) in enumerate(((-4.6, -3.6, 38, 3), (4.9, -2.4, -62, 2.5), (3.6, 5, 210, 3), (-5, 3.4, 125, 3))): C('head', f'drip_{k + 1}', (x - w / 2, 18.2 - .5 * (k % 2), z - .25), (x + w / 2, 21.1, z + .25), melt(sb(.6), 18.2 - .5 * (k % 2), 2.4, 3 + k, step=1), (0, a, 0), (x, 21, z))
C('head', 'crown_1', (-3, 21.75, -2.9), (3, 24., 2.6), felt(.1), (0, 0, 3), (0, 21.5, 0)); C('head', 'band', (-3.25, 21.9, -3.15), (3.25, 23, 2.85), gild(sa(.6), 1, 'tb', gap=.25), (0, 0, 3), (0, 21.5, 0)); C('head', 'crown_2', (-2.6, 24, -2.6), (2.6, 25.5, 2.2), felt(.3), (-6, 0, 8), (0, 24, 0)); C('head', 'crown_3', (-1.6, 25.1, -1.6), (2.2, 26.5, 1.75), felt(.6), (-14, 0, 16), (0, 25, 0))
C('head', 'rose', (2.4, 22.25, -3.9), (4.4, 24.25, -2.4), sa(1.4, 2.2), (0, -20, 30), (3.4, 23.2, -3.2)); C('head', 'rose_c', (3, 22.8, -4.25), (3.9, 23.7, -3.2), goldm(.3, 0), (0, -20, 75), (3.4, 23.2, -3.4))
# ---- 胴: 曲がった背、二段の肩掛け、長い外套
C('chest', 'coat', (-2.9, 10.75, -1.75), (2.9, 16, 2.25), sa(-.1), (-8, 0, 0)); C('chest', 'hump', (-2.75, 12.5, 1.75), (2.75, 16.25, 3.5), sa(.1), (-8, 0, 0)); C('chest', 'cape_1', (-4.4, 12.75, -2.6), (4.4, 16.25, 3.25), melt(gild(sa(.5), 1, 't', gap=.3), 12.75, 1.5, 12, step=1.2, hem=AU), (-8, 0, 0)); C('chest', 'cape_2', (-3.5, 14.75, -2.9), (3.5, 16.9, 3.1), melt(sa(.9), 14.75, 1, 15, step=1.2, hem=AU), (-8, 0, 0))
C('body', 'waist', (-2.4, 8.25, -1.75), (2.4, 11.5, 1.9), sa(-.5)); C('body', 'belt', (-2.75, 9, -2.1), (2.75, 10, 2.25), gild(sb(.6), 1, 'b', gap=.2)); C('body', 'skirt', (-2.75, 3.75, -1.9), (2.75, 9, 1.9), sa(-1.))
def coatf(q): return None if abs(q.x) < .3 + .11 * (9 - q.y) and q.y < 9 else ramp(AU, 4.2) if abs(q.x) < .85 + .11 * (9 - q.y) and rnd(q.j // 2, 4) > .2 else sa(.2)(q)
C('cloth_front', 'sk_f', (-3.25, .6, -2.7), (3.25, 9.75, -2.2), melt(coatf, .6, 2.5, 4, step=1.1)); C('cloth_back', 'sk_b', (-3.75, .3, 2.4), (3.75, 9.75, 2.9), melt(sa(0), .3, 3.2, 9, step=1.2)); S('cloth_right', 'sk_s', (2.6, .5, -2.75), (3.1, 9.75, 2.75), melt(sa(-.1), .5, 2.8, 11, step=1.2))
S('right_leg', 'thigh', (.5, 4.5, -1.25), (2.75, 8.5, 1.25), sb(-.3)); S('right_shin', 'shin', (.6, 1, -1.1), (2.6, 5.25, 1.1), sb(0)); S('right_foot', 'shoe', (.6, 0, -2.9), (2.6, 1.5, 1.2), sb(.7)); S('right_foot', 'buck', (1, .75, -2.4), (2.2, 1.75, -1.75), goldm(0, 0))
S('right_arm', 'arm', (2.6, 11.5, -1.25), (5., 15.75, 1.25), sa(0, 3.5)); S('right_forearm', 'fore', (2.8, 9.25, -1.2), (5.1, 12.25, 1.2), sa(.1, 3.5)); S('right_forearm', 'cuff', (2.4, 8.75, -1.7), (5.5, 10.25, 1.7), lambda q: VOID if q.face == 'down' and min(edge(q)) > 0 else gild(sa(.7, 3), 1, 'tb', gap=.15)(q)); S('right_forearm', 'hand', (3.1, 6.4, -.8), (4.7, 9, .8), sb(1.)); S('right_forearm', 'fing', (3.2, 5.6, -.6), (4.6, 6.75, .4), sb(.8))
# ---- ヴァイオリン: 左の肩から前へ。黒い鏡のような胴に金の縁、4本の弦が光る
V0 = np.array([-3.2, 15.4, -5.1]); V1 = np.array([-8.6, 17.2, -8.6]); Vd = V1 - V0; hv = hold(M, 'violin', 'chest', V0, tuple(Vd), (-.1, .62, -.78)); A = lambda n, a, z, p, *r: C('violin', n, hv + a, hv + z, p, *r)
def body_(y): y = y; return 2.6 * math.sqrt(max(0, 1 - ((y - 1.5) / 2.75) ** 2)) if y < 2.4 else 1.55 + .0 * y if y < 3.7 else 2.1 * math.sqrt(max(0, 1 - ((y - 4.75) / 2.) ** 2))
def top_(q):
    x, y = q.x - hv[0], q.y - hv[1]; w = max(body_(y), 0)
    if q.face not in ('north', 'south') or abs(x) > w: return None
    if abs(x) > w - .5 or y > 6.4 or y < -.9: return ramp(AU, 4.6 + (rnd(q.j, 3) - .5))
    if q.face == 'south' and .9 < abs(x) < 1.45 and 1.8 < y < 4.2 and abs(abs(x) - 1.15 - .25 * math.sin((y - 3) * 2.4)) < .3: return ramp(AU, .1)
    return ramp(DR, 3.4 + 1.8 * math.exp(-((x + .8 - .2 * y) / .5) ** 2) - .3 * abs(x) + (noise(q, 3, 4) - .5))
A('vi_top', (-2.75, -1.25, .5), (2.75, 6.75, 1.), cut(top_)); A('vi_bot', (-2.75, -1.25, -.6), (2.75, 6.75, -.1), cut(top_)); A('vi_b1', (-2.25, -.9, -.4), (2.25, 2.4, .8), lambda q: ramp(DR, 1.4) if min(edge(q)) else ramp(AU, 3.6)); A('vi_b2', (-1.4, 2.2, -.35), (1.4, 3.9, .75), lambda q: ramp(DR, 1.2)); A('vi_b3', (-1.75, 3.7, -.4), (1.75, 6.4, .8), lambda q: ramp(DR, 1.4) if min(edge(q)) else ramp(AU, 3.6)); A('vi_neck', (-.75, 5.5, -.1), (.75, 11, .6), sb(.6)); A('vi_scr', (-.75, 10.75, -.9), (.75, 12.25, .8), goldm(.2, 0)); A('vi_peg', (-1.5, 11, -.3), (1.5, 11.6, .3), goldm(.4, 0)); A('vi_brg', (-1.25, 1.9, .9), (1.25, 2.4, 1.6), goldm(.3, 0))
A('vi_str', (-1, .1, 1.55), (1, 11, 1.6 + .2), lambda q: em(5.2 - .3 * (q.i // 1 % 2)) if q.face == 'south' and q.i % 1 == 0 else em(4)) if 0 else None
for k in range(4): x = -.9 + .6 * k; bone(f'string_{k + 1}', 'violin', fl(hv + [x, 5.5, 1.5])); C(f'string_{k + 1}', f'vs_{k + 1}', hv + [x - .12, .25, 1.35], hv + [x + .12, 11, 1.6], lambda q: em(4.)); share(M, 'vs')
# ---- 弓: 長くしなる。毛は火の色
bw = hold(M, 'fiddle_bow', 'right_forearm', RH + [0, .4, -.4], (-1, .27, -.1), (0, .1, 1)); A = lambda n, a, z, p, *r: C('fiddle_bow', n, bw + a, bw + z, p, *r)
A('fb_stick', (-.3, -1.5, -.3), (.3, 14.5, .3), sb(1.4)); A('fb_frog', (-.5, -1, -1.2), (.5, .5, .2), goldm(.3, 0)); A('fb_tip', (-.4, 14.25, -1.1), (.4, 15.25, .4), goldm(.2, 0)); A('fb_hair', (-.25, .25, -1.1), (.25, 14.5, -.75), lambda q: em(3.4, .9))
raise_(M, 1.25, ['head'])
import palace_small as Z; Z.fiddler_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'fiddler', None))
