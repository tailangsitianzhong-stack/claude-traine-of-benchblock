#!/usr/bin/env python3
"""深淵の王宮騎士 abyss_soldier: 王冠形の兜の奥で魂の火が燃える黒鎧の騎士。火をまとう幅広の剣と、亡者の顔が光る大盾、裂けた外套。"""
from abyss import *
M = Model('abyss_soldier', 256, 2, SH, uvh=128); C, S, bone = M.C, M.S, M.bone; M.pad = 1
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 19, 0)); bone('chest', 'body', (0, 22.5, 0)); bone('head', 'chest', (0, 32, 0)); bone('crown_fire', 'head', (0, 40.5, 0)); bone('cloth_front', 'body', (0, 19.5, -3)); bone('cloth_back', 'chest', (0, 31, 3.5), (-9, 0, 0))
for s, n in ((1, 'right'), (-1, 'left')):
    bone(f'{n}_arm', 'chest', (7.5 * s, 29.5, 0)); bone(f'{n}_pauldron', 'chest', (7 * s, 30, 0)); bone(f'{n}_forearm', f'{n}_arm', (7.5 * s, 22.5, 0)); bone(f'{n}_leg', 'root', (3 * s, 18.5, 0)); bone(f'{n}_shin', f'{n}_leg', (3 * s, 10.5, -.25)); bone(f'{n}_foot', f'{n}_shin', (3 * s, 2.5, 0)); bone(f'cloth_{n}', 'body', (4 * s, 20, 0), (0, 0, 9 * s))
RH, LH = np.array([12, 17.5, -5.5]), np.array([-11.5, 18.5, -4]); limb(M, 'right_arm', 'right_forearm', (7.5, 15.5, 0), RH, (1, -.4, .6)); limb(M, 'left_arm', 'left_forearm', (-7.5, 15.5, 0), LH, (-1, -.4, .6)); feet(M, 3, 2.5, lambda s: (5 * s, 2.5, -1 * s))
# ---- 兜: 目と、縦に空いた口元。縁は青い鋼
HF = ['................', '................', '................', '-------..-------', 's######ss######s', 's#oooo#ss#oooo#s', 's##ooo####ooo##s', 'sssss######sssss', '....s######s....', '.....s####s.....', '.....s####s.....', '.....s####s.....', '.....s####s.....', '.....s####s.....', '.....s####s.....', '.....s####s.....', '......####......', '......####......']
trim = lambda q: ramp(SV, 2.8 + (rnd(q.i, q.j // 2, q.n) - .5))
C('head', 'helm', (-4, 31.5, -4), (4, 40.5, 4), art(ar(.1), HF, 4, 40.5, .5, {'#': void, 'o': 4.9, 's': trim, '-': lambda q: ramp(AR, 3.4)}))
S('head', 'cheek', (1.25, 31, -4.75), (4.25, 34.5, -3.5), rim(ar(.3), sides='s')); S('head', 'cheek_s', (3.75, 31, -4), (4.5, 36, 1), ar(0)); S('head', 'ear', (3.9, 35.5, -1.5), (4.6, 38, .5), rim(ar(.1), AR, lift=-1.5)); S('head', 'brow', (.25, 37.75, -4.75), (4.25, 38.75, -3.5), sv, (0, 0, 8), (0, 37.75, -4)); C('head', 'brow_c', (-.75, 37, -5), (.75, 41.5, -3.75), sv)
C('head', 'crown_band', (-4.5, 39.5, -4.5), (4.5, 41.5, 4.5), lambda q: ramp(TL, .4) if q.face == 'up' else rim(ar(.4), PC, 1, sides='tb', lift=.5)(q))
C('head', 'spike_f', (-.75, 41, -4.75), (.75, 46.5, -3.5), sv); C('head', 'spike_f2', (-1.25, 40, -5), (1.25, 43.5, -4), sv)
for k, (x, z, h) in enumerate([(3.5, -4.75, 45), (3.75, -.6, 44), (3.5, 3.5, 45)]): S('head', f'spike_{k + 1}', (x, 39, z), (x + 1.25, h - 1.5, z + 1.25), sv); S('head', f'spike_t{k + 1}', (x + .25, h - 1.5, z + .25), (x + .75, h, z + .75), sv)
C('head', 'spike_b', (-.75, 41, 3.75), (.75, 45, 4.75), sv); flame(M, 'crown_fire', 'cf', (0, 41, 0), 8, 9, 3, 3, 5); C('chest', 'neck', (-2.5, 29.5, -2.5), (2.5, 32, 2.5), void)
# ---- 胸当て
C('chest', 'chest_in', (-5, 21.5, -2.75), (5, 30, 3), maily()); S('chest', 'pec', (0, 24.5, -4.25), (5.5, 30, -2), ar(.35), (0, 6, 0), (0, 27, -4)); S('chest', 'pec_rim', (-.1, 23.75, -4.5), (5.75, 24.75, -2), sv, (0, 6, 12), (0, 24, -4)); S('chest', 'gorget', (0, 29.5, -4.5), (4.5, 30.75, 3), sv, (0, 0, 14), (0, 29.5, -4)); C('chest', 'plac', (-2.75, 22, -3.75), (2.75, 24.25, -2.5), rim(ar(.2), sides='b')); C('chest', 'back', (-5.5, 22.5, 2), (5.5, 30.5, 4), ar(0))
S('chest', 'clasp', (4.25, 27, -5.25), (6.75, 29.75, -3.5), rim(ar(0.), IS, lift=.4)); hangchain(M, 'chest', 'chest_chain_r', (5.5, 27, -4.75), 6); hangchain(M, 'chest', 'chest_chain_l', (-3.5, 30, -5), 5)
# ---- 腰
C('body', 'waist', (-4.25, 18.5, -2.5), (4.25, 22.5, 2.5), maily()); C('body', 'belt', (-5, 19, -3.25), (5, 21, 3.25), lb); C('body', 'buckle', (-1.75, 18.5, -4), (1.75, 21.5, -3), gemsq(SV, 1, 3.8)); C('body', 'pelvis', (-4.25, 16.5, -2.5), (4.25, 19, 2.5), maily())
bd = lambda cs, y, a, s, l=0.: torn(rim(ember.cloth(cs, l), SV, 1, ('north', 'south'), 's', -.6), y, a, .5, s); C('cloth_front', 'tabard', (-2.25, 6.5, -3.5), (2.25, 19, -3), bd(TL, 6.5, 2, 4, .3))
S('cloth_right', 'tasset_a', (1.5, 14.5, -3.9), (5.5, 19, -2.9), rim(ar(.2))); S('cloth_right', 'tasset_b', (4, 14.5, -3), (5.25, 19.5, 3), rim(ar(.2))); S('cloth_right', 'tasset_c', (4.5, 11, -2.75), (5.6, 15, 2.75), rim(ar(0)))
C('cloth_back', 'cape', (-7.5, 4, 4), (7.5, 31, 4.5), torn(ember.cloth(TL, .1), 4, 9, 1, 6)); S('cloth_back', 'cape_s', (7, 5, -.5), (7.5, 30, 4), torn(ember.cloth(PC, 0), 5, 9, 1, 7), (0, -20, 0), (7.25, 20, 4.25))
# ---- 肩
for s, n in ((1, 'right'), (-1, 'left')):
    b = f'{n}_pauldron'; r = (0, 0, -14 * s); o = (7 * s, 30, 0); mm = lambda a, z: ((min(a[0] * s, z[0] * s), a[1], a[2]), (max(a[0] * s, z[0] * s), z[1], z[2])); m = n[0]
    C(b, f'pd_{m}', *mm((5.5, 27, -4), (12, 32.5, 4)), ar(.3), r, o); C(b, f'pd_{m}_low', *mm((6, 24.5, -3.5), (11.5, 27, 3.5)), rim(ar(0), sides='b'), r, o); C(b, f'pd_{m}_rim', *mm((5.25, 26.25, -4.5), (12.75, 27.5, 4.5)), sv, r, o); C(b, f'pd_{m}_in', *mm((4.75, 27, -4.75), (6, 34, 4.75)), sv, r, o); C(b, f'pd_{m}_top', *mm((6.5, 32, -2.5), (10.5, 33.5, 2.5)), ar(.5), r, o)
    path(M, b, f'horn_{m}a', (8 * s, 33, -.5), [((.35 * s, 1, .1), 2, 2.5), ((-.15 * s, 1, .05), 1.25, 2.5)], lambda u: ar(.4 + .6 * u)); path(M, b, f'horn_{m}b', (11 * s, 31.5, .5), [((.9 * s, 1, .1), 1.75, 2.25), ((.1 * s, 1, .05), 1., 2)], lambda u: ar(.4 + .6 * u))
bone('arm_chain', 'right_pauldron', (12, 27, 1)); R, _ = world(M, 'arm_chain'); M.bones['arm_chain']['rot'] = euler(R.T); chain1(M, 'arm_chain', 'ac_', [(12, 27, 1), (13.5, 23.5, 1.5), (16, 21.5, 2)])
# ---- 腕
S('right_arm', 'arm', (5.75, 21.5, -1.75), (9.25, 29, 1.75), maily()); S('right_forearm', 'elbow', (5.25, 21, -2.4), (9.75, 24.25, 2.4), rim(ar(.3))); S('right_forearm', 'fore', (5.5, 16.75, -2.25), (9.5, 21.5, 2.25), rim(ar(.1), sides='b')); S('right_forearm', 'hand', (5.75, 13.75, -2), (9.25, 17, 2), ar(-.1))
for k in range(4): S('right_forearm', f'finger_{k + 1}', (5.25, 13.75, -2.1 + 1.05 * k), (6.5, 16, -1.2 + 1.05 * k), ar(.5 - .3 * (k % 2)))
# ---- 脚
S('right_leg', 'thigh', (1, 10, -2), (5, 18, 2), maily()); S('right_shin', 'knee', (1, 9, -3.25), (5, 12.75, -1), rim(ar(.4), wide=1)); S('right_shin', 'knee_s', (.75, 10, -2), (5.25, 11.5, 2), sv); S('right_shin', 'shin', (1.25, 2.5, -2.25), (4.75, 10, 2.25), ar(.1)); S('right_shin', 'shin_rim', (1, 2.75, -2.5), (5, 4, 2.5), sv); S('right_foot', 'foot', (.75, 0, -3), (5.25, 3, 2.75), ar(-.1)); S('right_foot', 'toe', (1, 0, -5.75), (5, 2, -2.75), ar(.3))
# ---- 剣: ローカル +Y が切っ先
H = hold(M, 'sword', 'right_forearm', RH, (-.8, -.36, -.48), (-.35, -.1, 1)); A = lambda n, a, z, p, **k: C('sword', n, H + a, H + z, p, **k)
A('grip', (-.75, -4, -.75), (.75, 3, .75), lb); A('pommel', (-1.25, -6, -1.25), (1.25, -3.75, 1.25), gemsq(SV, 1, 3)); A('guard', (-2, 2.5, -1.25), (2, 6, 1.25), gemsq(SV, 1, 5)); jag = ar(.1, k=3)
for s, m in ((1, 'a'), (-1, 'b')): path(M, 'sword', f'quillon_{m}', H + [1.5 * s, 4, 0], [((1 * s, .1, 0), 1.75, 2.25), ((1 * s, .9, 0), 1.5, 1.75), ((-.2 * s, 1, 0), 1, 1.5)], lambda u: jag)
A('rica', (-1.75, 6, -.9), (1.75, 11, .9), lambda q: glowc(4.2) if q.face in ('north', 'south') and abs(q.i - q.w / 2 + .5) < 1 else jag(q)); A('rica_b', (-2.75, 8, -.75), (2.75, 10, .75), jag); soulblade(M, 'sword', 'bl', H + [0, 9, 0], 25, 7, 1.25, .5, 3)
# ---- 盾: 亡者の顔
FACE = ['...oo.......oo..', '..ooo.......ooo.', '..oooo.....oooo.', '..oocc....ooooo.', '...cc.....oooc..', '...........cc...', '................', '.......oo.......', '......oooo......', '.....oooooo.....', '....ooooooooo...', '....oooooooooo..', '....ooccccoooo..', '....oo....oooo..', '....oc.....ooo..', '....c.......o...']
G = at_world(M, 'left_forearm', LH + [-3.25, 0, -.5]); G = np.array([round(float(v) * 4) / 4 for v in G]); R, _ = world(M, 'left_forearm'); bone('shield', 'left_forearm', G, euler(R.T @ rot((0, 34, 0)) @ rot((5, 0, 0)))); B = lambda n, a, z, p, **k: C('shield', n, G + a, G + z, p, **k)
pk = lambda q: ramp(AR, .3) if q.face in ('north', 'south') and q.i % 5 == 4 else ar(.1, [mix(a, b, .35) for a, b in zip(AR, IS)], k=3)(q)
B('plank', (-5, -10.5, -.5), (5, 10.5, .5), art(pk, FACE, G[0] + 4, G[1] + 5, .5, {'o': 4.6, 'c': 3.}))
for s, m in ((1, 'r'), (-1, 'l')): B(f'rim_{m}', (min(5 * s, 6.25 * s), -11.5, -1), (max(5 * s, 6.25 * s), 11.5, 1), isl)
B('rim_t', (-5, 10.25, -1), (5, 11.5, 1), isl); B('rim_b', (-5, -11.5, -1), (5, -10.25, 1), isl); bolt_ = lambda q: ramp(IS, 4) if min(edge(q)) >= 2 and q.face == 'north' else isl(q)
for k, (x, y) in enumerate([(4.75, 10), (-4.75, 10), (4.75, -10), (-4.75, -10)]): B(f'corner_{k + 1}', (x - 1.5, y - 1.5, -1.4), (x + 1.5, y + 1.5, -.4), bolt_)
B('grip_s', (-1.25, -2, .5), (1.25, 2, 2), lb)
arc(M, 'fx_slash', (0, 26, 0), 7, 32, 5)
if __name__ == '__main__':
    import abyss_small; finish(M, abyss_small.soldier)
