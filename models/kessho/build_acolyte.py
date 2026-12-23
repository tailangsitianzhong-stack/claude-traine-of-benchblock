#!/usr/bin/env python3
"""支援 kessho_acolyte: 結晶の冠をかぶり、足のない紅い煙で浮く祭司。体のまわりを結晶のかけらの輪が2つ回る。"""
from kessho import *
M = Model('kessho_acolyte', 256, 2, SHADE_, uvh=64); C, S, bone = M.C, M.S, M.bone; M.pad = 1
def X(b, n, p, d, w, L, tip=None, tw=20): rcr(M, b, n, p, d, w, L, tip, tw)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 13, 0)); bone('chest', 'body', (0, 15.5, 0)); bone('head', 'chest', (0, 21.5, 0)); bone('crown', 'head', (0, 27, 0)); bone('core', 'chest', (0, 20, -3))
for s, n in ((1, 'right'), (-1, 'left')): bone(f'{n}_arm', 'chest', (4 * s, 20.25, 0)); bone(f'{n}_forearm', f'{n}_arm', (4 * s, 16.25, 0)); bone(f'robe_{n}', 'body', (3 * s, 13, 0), (0, 0, 13 * s)); bone(f'stole_{n}', 'chest', (2.4 * s, 19.5, -2.75), (-3, 0, 7 * s))
bone('robe_front', 'body', (0, 13, -2.5), (5, 0, 0)); bone('robe_back', 'body', (0, 13, 2.5), (-9, 0, 0)); bone('smoke_1', 'body', (0, 10, 0)); bone('smoke_2', 'smoke_1', (0, 6, 0)); bone('smoke_3', 'smoke_2', (.5, 3, 0))
HR, HL = np.array([9.2, 15.5, -3.0]), np.array([-8.6, 16, -4.]); Fr = limb(M, 'right_arm', 'right_forearm', (4, 11.25, 0), HR, (.6, -1, .4)); Fl = limb(M, 'left_arm', 'left_forearm', (-4, 11.25, 0), HL, (-.5, -1, .4))
RB = [(34, 24, 38), (53, 38, 58), (76, 55, 80), (102, 76, 106)]; robe, red, inner = cloth(RB, .3), cloth(RD, .5), cloth([(24, 8, 14), (44, 14, 22), (66, 20, 30), (90, 28, 38)], 0); trim = tone([(120, 44, 48), (156, 66, 64), (190, 96, 86), (216, 134, 116)], (2, 1), 1.6); skin = tone([(92, 58, 66), (124, 80, 86), (156, 106, 108), (184, 134, 132)], (1, 1), 1.6)
# ---- 頭巾と冠
def halfw(y): return 0 if not 21.5 < y < 26.5 else 1 if y > 26 else 1.75 if y > 25.25 else 2.75 if y > 22.5 else 2 if y > 22 else 1.25
C('head', 'hood', (-3.5, 21, -2.75), (3.5, 27, 3.5), lambda q: VOID if q.face == 'north' else robe(q)); C('head', 'hood_top', (-2.75, 27, -2.5), (2.75, 28.5, 3), robe); C('head', 'hood_back', (-2.5, 21.5, 3.5), (2.5, 26.5, 4.25), robe)
def rimp(q):
    ax = abs(q.x)
    if q.face == 'north': return None if ax < halfw(q.y) else (trim if ax < halfw(q.y) + .5 or ax < halfw(q.y - .5) or ax < halfw(q.y + .5) else robe)(q)
    return VOID if q.face == 'south' else robe(q)
rimp.cut = True; C('head', 'rim', (-3.75, 21, -3.75), (3.75, 27, -2.75), rimp); S('head', 'eye', (.7, 24, -3.1), (2.2, 24.6, -2.6), lambda q: glowc(5), (0, 0, 14), (1.4, 24.3, -3))
hr = lambda u: lambda q: lit(ramp(CR, .4 + 2.6 * u + (rnd(q.i, q.j, q.n) - .5) * .9)); band = lambda q: ramp(HN, 1.9 + (.9 if q.j == 0 else -.6) + (rnd(q.i // 2, q.n) - .5))
C('crown', 'band_f', (-4, 26, -4.25), (4, 27.5, -3.25), band); S('crown', 'band_s', (3.25, 26, -3.5), (4.25, 27.5, 4), band); C('crown', 'band_b', (-4, 26, 3.5), (4, 27.5, 4.5), band)
path(M, 'crown', 'tine_a', (0, 27.4, -3.75), [((0, 1, -.1), 1.75, 1.75), ((0, 1, 0), 1.25, 1.75), ((0, 1, 0), .5, 1.5)], hr)
for nm, p, h in (('b', (2.5, 27.2, -3.75), 1), ('c', (4, 27.2, -1.8), .8), ('d', (4, 27.2, 1), .8), ('e', (2.4, 27.2, 4), .8)): path(M, 'crown', f'tine_{nm}', p, [((.55 if nm != 'e' else .3, 1, -.15 if nm < 'd' else .2), 1.25, 1.5 * h), ((-.05, 1, 0), 1, 1.5 * h), ((-.2, 1, 0), .5, 1.25 * h)], hr, mirror=True)
def dia(M_, b, n, p, w, fr_=trim, z=.6): x, y, zz = p; C(b, n, (x - w / 2, y - w / 2, zz - z), (x + w / 2, y + w / 2, zz + z), lambda q: fr_(q) if q.face != 'north' or min(edge(q)) == 0 else glowc(4.6 - 2 * (q.i + q.j - 2) / max(1, q.w + q.h - 6)), (0, 0, 45), p)
dia(M, 'crown', 'crown_gem', (0, 26.9, -4.5), 2.25)
# ---- 胴: 襟の結晶、宝石、赤い帯 (ストラ)
C('chest', 'torso', (-3.25, 15, -2.25), (3.25, 21.25, 2.25), robe); C('body', 'waist', (-3, 12.5, -2.1), (3, 15.75, 2.1), robe); C('chest', 'neck', (-2.5, 20.5, -2.75), (2.5, 22, 2.5), inner); S('chest', 'yoke', (.5, 19.5, -2.9), (5.5, 21.5, 2.75), red, (0, 0, -10), (2, 21, 0))
for s, n in ((1, 'r'), (-1, 'l')):
    for k, (x, y, z, d, w, L) in enumerate([(3.6, 21, .6, (.45, 1, .1), 1.75, 4), (4.8, 20.8, .2, (.85, 1, .05), 1.75, 3.75), (5.2, 20, -.4, (1, .5, -.1), 1.5, 3), (3.8, 20.8, -1.4, (.6, .9, -.5), 1.25, 2.25), (5, 19.8, -1.6, (1, .35, -.5), 1.25, 1.75), (4.6, 20.6, 2, (.7, 1, .5), 1.5, 3)]): X('chest', f'col_{n}{k + 1}', (x * s, y, z), (d[0] * s, d[1], d[2]), w, L, None, 14 * k)
    X('chest', f'col_{n}7', (5.2 * s, 19.2, -.4), (s, -.1, -.2), 1, 1.75, None, 0)
[dia(M, 'chest', f'gem_{n}', (3 * s, 20, -3.3), 1.75) for s, n in ((1, 'r'), (-1, 'l'))]; dia(M, 'core', 'gem_c', (0, 19.4, -3.4), 2.25); dia(M, 'body', 'gem_belt', (0, 14, -3), 2.25)
def stole(q): return trim(q) if edge(q)[0] == 0 else glowc(1.4) if noise(q, 1.6, 8) > .8 and q.y < 14 else red(q)
S('stole_right', 'stole', (1.5, 9, -3.3), (3.5, 19.5, -2.8), torn(stole, 9, 2, .5, 4)); [S('chest', f'lace_{k}', (.1, 17 + .9 * k, -2.75), (1.6, 17.5 + .9 * k, -2.25), trim, (0, 0, 32), (.8, 17.25 + .9 * k, -2.5)) for k in range(2)]
C('body', 'belt', (-3.4, 13.25, -2.5), (3.4, 14.75, 2.5), leather)
# ---- 法衣の裾と煙の尾
hem = CR[1]
C('robe_front', 'apron', (-1.5, 6.5, -3.1), (1.5, 13, -2.6), torn(lambda q: trim(q) if edge(q)[0] == 0 else red(q), 6.5, 2.5, .5, 5)); S('robe_right', 'robe_f', (.5, 5, -2.75), (3.5, 13.5, -2.25), torn(robe, 5, 3.5, .5, 6, RD)); S('robe_right', 'robe_s', (3, 4.5, -2.5), (3.5, 13.5, 2.5), torn(robe, 4.5, 4, .5, 7, RD)); C('robe_back', 'robe_b', (-3.5, 4.5, 2.25), (3.5, 13.5, 2.75), torn(robe, 4.5, 4, .5, 8, RD)); C('body', 'skirt_in', (-2.75, 9.5, -2), (2.75, 13, 2), inner)
mist = lambda y0, y1: lambda q: glowc(max(.2, .5 + 2.2 * noise(q, 2.2, 3) + 1.2 * (q.y - y0) / (y1 - y0) * rnd(q.i, q.j, 4)))
C('smoke_1', 'sm_a', (-1.75, 6, -1.5), (1.75, 11, 1.5), mist(4, 11)); C('smoke_1', 'sm_b', (-1.25, 7.5, -2), (2.25, 9.5, 1), mist(4, 11), (0, 0, 12), (0, 8, 0)); C('smoke_2', 'sm_c', (-.5, 3, -1), (2, 6.5, 1), mist(1, 8), (0, 0, 14), (0, 6, 0)); C('smoke_3', 'sm_d', (-.75, 1.25, -.75), (1, 3.5, .75), mist(-1, 5), (0, 0, -24), (.5, 3, 0)); C('smoke_3', 'sm_e', (.4, .25, -.5), (1.4, 2, .5), mist(-1, 5), (0, 0, 20), (.8, 1.75, 0))
# ---- 腕: 広い袖
S('right_arm', 'sleeve_up', (2.75, 15.5, -1.5), (5.5, 20.75, 1.5), robe)
def sleeve(q): return inner(q) if q.face == 'down' else trim(q) if q.y < 12.8 and q.face != 'up' else robe(q)
S('right_forearm', 'sleeve', (2.75, 12.25, -1.75), (5.25, 16.75, 1.75), sleeve); S('right_forearm', 'sleeve_drop', (3, 12.25, 1.5), (5, 15, 4.25), sleeve, (-10, 0, 0), (4, 14, 1.5)); S('right_forearm', 'wrist', (3.25, 11.25, -.75), (4.75, 12.5, .75), skin); S('right_forearm', 'hand', (3, 10, -1), (5, 11.75, 1), skin)
for k, (x, r) in enumerate([(3.1, 0), (3.75, 0), (4.4, 0)]): C('left_forearm', f'fing_l{k + 1}', (-x - .5, 8.5, -.25), (-x, 10.25, .35), skin, (24 - 6 * k, 0, 8 * (k - 1)), (-x - .25, 10, 0)); C('right_forearm', f'fing_r{k + 1}', (3 + .6 * k, 9.5, -1.6), (3.55 + .6 * k, 11, -.8), skin)
C('left_forearm', 'thumb_l', (-3.3, 9.5, -1), (-2.75, 11, -.4), skin, (20, 0, 30), (-3, 11, -.7))
# ---- 杖: ねじれた木。輪の中に光る玉、輪の外に結晶
G = at_world(M, 'right_forearm', HR); R, _ = world(M, 'right_forearm'); W = rot((0, 0, -6)) @ rot((-4, 0, 0)); bone('staff', 'right_forearm', G, euler(R.T @ W)); g = G
tw = tone(WO, (1, 3), 1.5)
C('staff', 'pole', g + [-.6, -10, -.6], g + [.6, 3, .6], tw); C('staff', 'wrap', g + [-.8, -4.5, -.8], g + [.8, 1.75, .8], tone([(70, 58, 60), (98, 82, 82), (126, 108, 104), (152, 134, 126)], (3, 1), 1.4)); [shard(M, 'staff', 'butt', tuple(g + [0, -11.2, 0]), 1.5, 3.5)]
path(M, 'staff', 'tw_a', g + [.2, 2.75, 0], [((.5, 1, 0), 1, 1.75), ((-.45, 1, .2), 1, 2.25), ((.3, 1, 0), 1, 1.5)], lambda u: tw); path(M, 'staff', 'tw_b', g + [-.2, 2.75, .2], [((-.5, 1, 0), 1, 1.75), ((.45, 1, -.2), 1, 2.25), ((-.3, 1, 0), 1, 1.5)], lambda u: tw)
O = g + [0, 12, 0]; bone('orb', 'staff', O); bone('spark_a', 'staff', O); bone('spark_b', 'staff', O)
def ball(q): return glowc(4.9 - .55 * (abs(q.i - q.w * .4) + abs(q.j - q.h * .35)) * .7 + (rnd(q.i, q.j, q.n) - .5) * .9)
C('orb', 'orb_a', O - [1.5, 1.5, 1.5], O + [1.5, 1.5, 1.5], ball); C('orb', 'orb_b', O - [2, 1, 1], O + [2, 1, 1], ball); C('orb', 'orb_c', O - [1, 2, 1], O + [1, 2, 1], ball); C('orb', 'orb_d', O - [1, 1, 2], O + [1, 1, 2], ball)
N = 9
for k in range(N):
    a = math.radians(-60 + k * 300 / N - 0) ; a0 = math.radians(-90 + 32 + k * (296 / N)); a1 = math.radians(-90 + 32 + (k + 1) * (296 / N)) ; a0, a1 = a0 - 0, a1 - 0; p, q = (O + np.array([math.cos(t) * 4.1, math.sin(t) * 4.1, 0]) for t in (a0, a1))
    if k == N // 2: continue
    L = float(np.linalg.norm(q - p)); o = [float(v) for v in p]; C('staff', f'ring_{k + 1}', (o[0] - .55, o[1] - .25, o[2] - .55), (o[0] + .55, o[1] + L + .25, o[2] + .55), tw, aim(q - p, 0), o)
[path(M, 'staff', f'fork_{s}', g + [.3 * s, 7.6, 0], [((s * .75, .45, 0), 1, 1.9)], lambda u: tw) for s in (1, -1)]
for k, a in enumerate((-20, 20, 58, 122, 160, 200)): t = math.radians(a); X('staff', f'ring_sp{k + 1}', O + np.array([math.cos(t) * 4.5, math.sin(t) * 4.5, 0]), (math.cos(t), math.sin(t), 0), 1, 2.25, 1, 45)
shard(M, 'orb', 'top', tuple(O + [0, 7.4, 0]), 2, 5)
for b, L in (('spark_a', [((1.2, 1.4), (3.4, 5.6), 1), ((-1.6, .6), (-6, -1.4), 2), ((.6, -1.6), (2, -6), 3)]), ('spark_b', [((-1, 1.6), (-3.4, 6), 4), ((1.8, 0), (6.4, -.6), 5), ((-.8, -1.6), (-2.6, -6), 6)])): [bolt(M, b, f'{b}_{k}', zig(O + [*p, -.6], O + [*q, -.8], 4, .45, sd), .4) for k, (p, q, sd) in enumerate(L)]
# ---- 体をめぐる2つの輪: 渦の帯と結晶のかけら
def ribbon(q): return None if noise(q, 3.5, 6) < .3 else glowc(1.6 + 2 * rnd(q.i, q.j, 2) * noise(q, 2, 7))
ribbon.cut = True
def halo(b, c, rad, n, tilt, sh, hgt, skip=()):
    bone(b, 'body', c, tilt); c = np.array(c, float)
    for k in range(n):
        if k in skip: continue
        a = 2 * math.pi * k / n; p = c + [math.cos(a) * rad, 0, math.sin(a) * rad]; w = round(2 * rad * math.sin(math.pi / n) * 2) / 2; C(b, f'{b}_{k + 1}', p - [w / 2, hgt / 2, .25], p + [w / 2, hgt / 2, .25], ribbon, (0, 90 - math.degrees(a), 0), [float(v) for v in p])
    for k, (a, dr, dy, w, L, r) in enumerate(sh): a = math.radians(a); bone(f'{b}_s{k + 1}', b, [float(v) for v in c + [math.cos(a) * (rad + dr), dy, math.sin(a) * (rad + dr)]]); shard(M, f'{b}_s{k + 1}', f'{b}_sh{k + 1}', tuple(M.bones[f'{b}_s{k + 1}']['origin']), w, L, r)
halo('halo_a', (0, 21, 2.5), 10, 16, (-78, 0, 0), [(90, 1, 0, 2, 5.5, (78, 0, 0)), (132, .6, 0, 2.25, 6, (78, 0, -28)), (165, .8, 0, 1.75, 4.5, (78, 0, -60)), (200, .5, 0, 1.25, 2.75, (78, 0, -20)), (52, .8, 0, 1.5, 3.5, (78, 0, 24)), (-20, .4, .4, 1.25, 2.75, (78, 0, 30))], 1.5, (12, 13, 14, 15, 0, 1))
halo('halo_b', (0, 8, 0), 10, 16, (6, 0, -4), [(200, .6, 0, 1.75, 4, (20, 0, -20)), (330, .4, 0, 1.25, 3.25, (0, 0, 20)), (240, .8, -1.2, 1.25, 2.75, (0, 0, 25)), (290, .2, -1, 1.25, 2.75, (0, 0, -30)), (110, .6, .5, 1.5, 3.5, (0, 0, 15)), (30, .5, .4, 1, 2.5, (0, 0, -15))], 1)
if __name__ == '__main__':
    import kessho_small; finish(M, getattr(kessho_small, 'acolyte', None))
