#!/usr/bin/env python3
"""射手 kessho_archer: 角のある破れ頭巾の獣。いばらの大弓に紅い光の弦を張り、結晶の矢を低く構える。"""
from kessho import *
M = Model('kessho_archer', 128, 2, SHADE_, uvh=128); C, S, bone = M.C, M.S, M.bone; M.pad = 1
def X(b, n, p, d, w, L, tip=None, tw=20): rcr(M, b, n, p, d, w, L, tip, tw)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 9.5, 0)); bone('chest', 'body', (0, 11.5, 0)); bone('head', 'chest', (0, 16, -1.5)); bone('core', 'chest', (0, 13, -2.75)); bone('quiver', 'chest', (0, 14.5, 3))
for s, n in ((1, 'right'), (-1, 'left')):
    bone(f'{n}_arm', 'chest', (4.25 * s, 15.25, 0)); bone(f'{n}_forearm', f'{n}_arm', (4.25 * s, 10.75, 0)); bone(f'{n}_leg', 'root', (2.25 * s, 9.5, .5)); bone(f'{n}_shin', f'{n}_leg', (2.25 * s, 5.25, .5)); bone(f'{n}_foot', f'{n}_shin', (2.25 * s, .25, .5)); bone(f'cloth_{n}', 'body', (3 * s, 9.5, 0), (0, 0, 10 * s))
bone('cloth_front', 'body', (0, 9.5, -2.25), (5, 0, 0)); bone('cloth_back', 'body', (0, 9.5, 2.25), (-8, 0, 0))
GRIP, NOCK = np.array([-4.6, 8.75, -6.]), np.array([-1.4, 11.4, -3.2]); FWD = unitv(GRIP - NOCK); LIM = np.array([-.86, .5, .1]); LIM = unitv(LIM - FWD * (LIM @ FWD))
Fr = limb(M, 'right_arm', 'right_forearm', (4.25, 5.5, 0), NOCK + [.4, 0, .2], (.9, -.5, .3)); Fl = limb(M, 'left_arm', 'left_forearm', (-4.25, 5.75, 0), GRIP, (-.8, -.6, .4))
for s, n in ((1, 'right'), (-1, 'left')): Fs = limb(M, f'{n}_leg', f'{n}_shin', (2.25 * s, .25, .5), (4.4 * s, 1.75, .9), (.5 * s, 0, -1)); M.bones[f'{n}_foot']['rot'] = euler(Fs.T @ rot((0, -14 * s, 0)))
cl, red = cloth(DK, .35), cloth(RD, .2); fur = tone([(46, 34, 30), (70, 52, 42), (94, 72, 56), (118, 94, 74)], (1, 2), 1.4); hide = tone(HN, (1, 2), 1.4)
# ---- 頭巾: 破れた口の奥に、つり上がった目と牙の面
def two(q): return red(q) if noise(q, 5, 7) < .42 else cl(q)
def halfw(y): return 0 if not 16.5 < y < 21.5 else .6 if y > 21 else 1.6 if y > 20.4 else 2.6 if y > 17.6 else 2
C('head', 'hood', (-3.75, 15.75, -3.75), (3.75, 22, 3), lambda q: VOID if q.face == 'north' else two(q)); C('head', 'hood_top', (-3, 22, -3.5), (3, 23, 2.5), two); C('head', 'hood_peak', (-1.75, 23, -3), (1.75, 23.75, 2), two); C('head', 'hood_back', (-2.75, 16, 3), (2.75, 21.5, 4), two)
def rimp(q):
    ax = abs(q.x); w = halfw(q.y + .6 * (rnd(int(q.x * 2) + 40, 3) - .5))
    if q.face == 'north' and ax < w: return None
    if q.face not in ('north', 'south', 'up', 'down') and ax < 3: return VOID
    return (red if ax < w + .75 else two)(q) if q.face == 'north' else VOID if q.face == 'south' else two(q)
rimp.cut = True; C('head', 'rim', (-3.75, 15.5, -4.5), (3.75, 22, -3.5), rimp); C('head', 'rim_top', (-2.5, 22, -4.25), (2.5, 22.75, -3.25), red)
def face(q):
    if q.face != 'north': return VOID
    ax = abs(q.x); lo = 18.9 + (ax - .5) * .45
    if .5 <= ax < 2.25 and lo <= q.y < lo + 1: return glowc(4.3 if .75 <= ax < 1.75 else 2.4)
    if q.y > 20 and ax < .5: return ramp(RD, 2)
    if 16.25 < q.y < 18.25 and ax < 2.25: return ramp(HN, 3 - (18.25 - q.y) * .7) if q.i % 2 == 0 and q.y > 16.5 + (q.i % 4) * .3 else ramp(FL, .1)
    return ramp(FL, .5) if q.y < 19 and ax > 1.75 else VOID
C('head', 'face', (-3, 16, -3.95), (3, 21.5, -3.5), face)
path(M, 'head', 'horn', (2.75, 21.5, -.5), [((1, .5, 0), 2, 1.5), ((.45, 1, 0), 1.75, 1.5), ((-.15, 1, -.05), 1.25, 1.5), ((-.35, 1, -.1), 1, 1.25), ((-.2, 1, -.1), .5, 1)], lambda u: lambda q: ramp(HN if u < .7 else FL, .5 + 1.6 * (q.j % 2) + (rnd(q.i, q.n) - .5) * .6), mirror=True)
# ---- 肩掛け: ぼろ布と結晶の羽
rag = lambda y0, amp, sd, p=red: torn(p, y0, amp, .5, sd, None)
C('chest', 'scarf', (-3.5, 14.75, -3.5), (3.5, 16.25, 2.5), red); C('chest', 'scarf_front', (-3, 12.25, -3.6), (3, 15.25, -3.1), rag(12.25, 2.25, 2)); C('chest', 'scarf_back', (-3.5, 11.5, 2.5), (3.5, 16, 3), rag(11.5, 2.5, 3, two))
S('chest', 'mantle', (2.5, 13, -2.75), (6, 16.5, 2.75), rag(13, 2, 4, two), (0, 0, -18), (3, 16, 0))
for s, n in ((1, 'r'), (-1, 'l')):
    for k, (x, y, z, d, w, L) in enumerate([(4, 16, -1.6, (.7, .75, -.45), 1.25, 1.5), (5, 15.4, -1.8, (1, .45, -.4), 1.25, 1.75), (5.4, 14.6, -1.2, (1, .1, -.3), 1, 1.5), (4.4, 16, .2, (.55, 1, .1), 1.25, 1.75), (5.4, 15.4, .4, (1, .5, .1), 1.25, 1.5), (4.6, 15.6, 1.8, (.6, .7, .6), 1, 1.5), (5.4, 14.4, 1.2, (1, .15, .3), 1, 1.25)]): X('chest', f'mt_{n}{k + 1}', (s * x, y, z), (s * d[0], d[1], d[2]), w, L, None, 15 * k)
# ---- 胴
tunic = tone([(38, 40, 42), (54, 58, 58), (72, 78, 76), (92, 98, 94)], (2, 2), 1.4)
def body(q):
    if q.face in ('north', 'south'):
        for a in (1, -1):
            if abs(q.x * a - (q.y - 12.5) * .85) < .6: return ramp(LE, 2.4 if (q.i + q.j) % 3 else 1.4)
    return tunic(q)
C('chest', 'chest_box', (-3.25, 11, -2.25), (3.25, 15.5, 2.25), body); C('body', 'waist', (-2.75, 8.75, -2), (2.75, 11.75, 2), tunic); X('core', 'core', (0, 13, -2.2), (0, .3, -1), 1.25, .75, .5, 45)
C('body', 'belt', (-3.25, 9, -2.5), (3.25, 10.25, 2.5), leather); C('body', 'belt_low', (-3.4, 8.25, -2.6), (3.4, 9, 2.6), leather); C('body', 'buckle', (-1, 8.6, -3), (1, 10.6, -2.4), lambda q: VOID if q.face == 'north' and 1 <= q.i < 3 and 1 <= q.j < 3 else brass(q))
C('cloth_front', 'cloth_front', (-1.5, 2.5, -2.75), (1.5, 9, -2.25), rag(2.5, 3, 5, cl)); C('cloth_back', 'cloth_back', (-2.5, 3, 2.25), (2.5, 9, 2.75), rag(3, 3, 6, two)); S('cloth_right', 'skirt', (1, 5, -2.65), (3.5, 9.5, -2.15), rag(5, 2, 7, two)); S('cloth_right', 'skirt_side', (3, 5, -2.25), (3.5, 9.5, 2.25), rag(5, 2, 8, two))
# ---- 腕: 結晶の羽が生えた赤い前腕
S('right_arm', 'up', (3, 10.25, -1.25), (5.5, 14.75, 1.25), fur); S('right_forearm', 'low', (3, 6.75, -1.25), (5.5, 11.25, 1.25), hide); S('right_forearm', 'wrist', (2.75, 7.25, -1.5), (5.75, 8.25, 1.5), hide)
for s, n in ((1, 'right'), (-1, 'left')):
    for k, (x, y, z, d, w, L) in enumerate([(5.2, 8, 0, (.6, 1, .1), 1.25, 2.25), (4.6, 8.2, 1.1, (.2, 1, .55), 1.25, 2.5), (5.2, 9.4, .8, (.7, 1, .4), 1, 1.75), (3.6, 8.4, 1.2, (-.25, 1, .5), 1, 2), (5.3, 9.2, -.7, (.8, 1, -.2), 1, 1.5)]): X(f'{n}_forearm', f'fa_{n[0]}{k + 1}', (s * x, y, z), (s * d[0], d[1], d[2]), w, L, None, 12 * k)
S('right_forearm', 'hand', (3.25, 4.75, -1), (5.25, 6.9, 1), hide)
for k, (x, z, r) in enumerate([(3.4, -.9, 30), (4.0, -1.1, 34), (4.6, -.9, 30)]): S('right_forearm', f'finger_{k + 1}', (x, 4, z - .4), (x + .5, 5.5, z + .35), tone(HN, (1, 1), 2.1), (r, 0, 0), (x, 5.25, z))
# ---- 脚: 毛皮のもも、鱗のすね、かぎ爪の足
S('right_leg', 'thigh', (.75, 4.75, -1.25), (3.75, 10, 2.25), fur); S('right_leg', 'thigh_rag', (.5, 6.5, -1.5), (4, 9.5, 2.5), rag(6.5, 1.5, 9, fur)); S('right_shin', 'shin', (1.25, .5, -.6), (3.25, 5.75, 1.6), hide); S('right_shin', 'knee', (1, 4.5, -1), (3.5, 6, 1), hide); S('right_shin', 'spur', (1.75, 1.5, 1.4), (2.75, 2.5, 2.75), horn_, (-25, 0, 0), (2.25, 2, 1.5))
S('right_foot', 'foot', (1.1, -1.5, -1.75), (3.4, .5, 1.5), hide)
for k, (x, a) in enumerate([(1.2, 12), (2.25, 0), (3.3, -12)]): S('right_foot', f'toe_{k + 1}', (x - .45, -1.5, -3.5), (x + .45, -.5, -1.25), hide, (0, a, 0), (x, -1, -1.25)); S('right_foot', f'talon_{k + 1}', (x - .25, -1.5, -4.5), (x + .25, -.9, -3.25), lambda q: ramp(CR, 2.6), (0, a, 0), (x, -1, -1.25))
# ---- 弓: 左手。ローカルは +Y が弓の上、-Z が矢の向き
G = at_world(M, 'left_forearm', GRIP); R, _ = world(M, 'left_forearm'); W = basis(LIM, -FWD); bone('bow', 'left_forearm', G, euler(R.T @ W)); bk = lambda u: lambda q: ramp(HN if u < .85 else FL, 1.2 + (.8 if q.j % 3 == 0 else 0) + (rnd(q.i, q.j // 2, q.n) - .5) * .9)
C('bow', 'grip', G - [.75, 1.75, .75], G + [.75, 1.75, .75], leather); TP = {}
for s, n in ((1, 'a'), (-1, 'b')):
    TP[n] = path(M, 'bow', f'limb_{n}', G + [0, 1.5 * s, 0], [((0, s, -.35), 1.5, 2), ((0, s, .15), 1.75, 2.25), ((0, s, .55), 1.5, 2.25), ((0, s, .75), 1.25, 2)], bk); path(M, 'bow', f'nib_{n}', TP[n], [((0, s, -.1), 1, 1.25), ((0, s, -.7), .5, 1.25)], lambda u: horn_); C('bow', f'wrap_{n}', TP[n] - [.8, .6, .8], TP[n] + [.8, .4, .8], leather)
    for k, (y, z, d, L) in enumerate([(3, -.9, (0, .25 * s, -1), 1.5), (5.3, -.5, (0, .35 * s, -1), 2), (7.4, .5, (0, .5 * s, -1), 1.75)]): X('bow', f'thorn_{n}{k + 1}', G + [0, y * s, z], d, 1, L, 1, 45)
N0 = G + [0, 0, float(np.linalg.norm(GRIP - NOCK))]
for n in 'ab': d = N0 - TP[n]; L = float(np.linalg.norm(d)); bone(f'string_{n}', 'bow', TP[n], aim(-d, 0)); o = np.array(M.bones[f'string_{n}']['origin']); C(f'string_{n}', f'string_{n}', o - [.2, L, .2], o + [.2, 0, .2], lambda q: glowc(4.2 + .6 * (q.j % 3 == 0)))
bone('arrow', 'bow', N0); o = N0; C('arrow', 'shaft', o + [-.3, -.3, -10], o + [.3, .3, .5], lambda q: glowc(3.2 + .8 * rnd(q.i, q.j))); [C('arrow', f'fletch_{k}', o + a, o + z, lambda q: glowc(2.2 + (q.i % 2) * 1.2)) for k, (a, z) in enumerate([((-1, -.15, -1.75), (1, .15, .75)), ((-.15, -1, -1.75), (.15, 1, .75))])]
for k, (w, z0, z1) in enumerate([(1.5, -11, -9.75), (1.1, -12, -10.9), (.6, -13, -11.9), (.25, -14, -12.9)]): C('arrow', f'head_{k + 1}', o + [-w, -.35, z0], o + [w, .35, z1], crystal_paint(CR, o[1] - 1.5, o[1] + 1))
S_ = [(-1, .9), (1, .9)]; [C('arrow', f'head_barb{k}', o + (min(0, 1.5 * s), -.3, -10), o + (max(0, 1.5 * s), .3, -9.25), lambda q: glowc(3), (0, 35 * s, 0), o + [1.2 * s, 0, -9.75]) for k, (s, _) in enumerate(S_)]
# ---- 背の矢: 右に羽根、左に鏃が扇に広がる
for k, (dx, dy, L) in enumerate([(.75, 1, 8.5), (.5, 1, 9.5), (1, .7, 8)]):
    d = (dx, dy, .15); r = aim(d, 0); p = [1.5, 13.5, 3.25 + .3 * k]; C('quiver', f'q_shaft{k + 1}', np.array(p) - [.25, 0, .25], np.array(p) + [.25, L, .25], wood_, r, p); C('quiver', f'q_fl{k + 1}', np.array(p) + [-1, L - 2.5, -.15], np.array(p) + [1, L, .15], lambda q: ramp(RD, 2.6 + (q.j % 2) * .4 - abs(q.i - 1.5) * .3), r, p)
for k, (dx, dy, L) in enumerate([(-.5, 1, 9.5), (-.95, .85, 9), (-1, .35, 8.5)]):
    d = (dx, dy, .1); r = aim(d, 0); p = [-1.5, 13.5, 3.4 + .3 * k]; q0 = np.array(p); C('quiver', f'h_shaft{k + 1}', q0 - [.3, 0, .3], q0 + [.3, L, .3], wood_, r, p); C('quiver', f'h_node{k + 1}', q0 + [-.5, L * .7, -.5], q0 + [.5, L * .7 + .75, .5], wood_, r, p)
    for j, (w, a, z) in enumerate([(1.25, 0, 1), (.85, .9, 2), (.4, 1.9, 3.25)]): C('quiver', f'h_head{k + 1}{j}', q0 + [-w, L + a - .3, -.3], q0 + [w, L + z - .3, .3], crystal_paint(CR, p[1] + L - 1, p[1] + L + 3), r, p)
bone('shards', 'root', (0, 11, 0)); [shard(M, 'shards', f'shard_{k + 1}', p, w, L, (0, 20 * k, a)) for k, (p, w, L, a) in enumerate([((8.5, 15, -1.5), 1, 2.75, -20), ((9.25, 11, -1), .75, 2, 10), ((7.75, 8.5, -2.5), 1, 2.5, 35), ((-9, 5, -2.5), .75, 2, 25)])]
if __name__ == '__main__':
    import kessho_small; finish(M, getattr(kessho_small, 'archer', None))
