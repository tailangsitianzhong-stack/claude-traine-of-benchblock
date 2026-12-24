#!/usr/bin/env python3
"""歯車の衛士 gear_footman: 苔むした石の兵。T 字の切れこみの奥で琥珀の目が光り、胸で赤銅の歯車が回る。右手に赤銅の帯を巻いた石の大槌、左手に欠けた太陽の歯車盾。"""
from clock import *
M = Model('gear_footman', 128, 2, SH, uvh=64); C, S, bone = M.C, M.S, M.bone
st = stone; joint = tone(DS, (2, 2), .9)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 11.5, 0)); bone('chest', 'body', (0, 13.5, 0)); bone('head', 'chest', (0, 20.25, 0)); bone('gear', 'chest', (0, 17.25, -3.5))
for s, n in side2():
    bone(f'{n}_arm', 'chest', (6.25 * s, 19, 0)); bone(f'{n}_pauldron', 'chest', (5 * s, 19.5, 0)); bone(f'{n}_forearm', f'{n}_arm', (6.4 * s, 14.5, 0)); bone(f'{n}_leg', 'root', (2.6 * s, 11.5, 0)); bone(f'{n}_shin', f'{n}_leg', (2.6 * s, 6.5, -.25)); bone(f'{n}_foot', f'{n}_shin', (2.6 * s, 2.25, 0))
RH, LH = np.array([9.5, 11, -4.5]), np.array([-8.75, 11, -4.25]); limb(M, 'right_arm', 'right_forearm', (6.4, 9, 0), RH, (1, -.4, .8)); limb(M, 'left_arm', 'left_forearm', (-6.4, 9, 0), LH, (-1, -.4, .8)); feet(M, 2.6, 2.25, lambda s: (3.7 * s, 2.25, -.3 * s), 14)
# ---- 兜
HX = ['##############', '##############', '##..........##', '##.o......o.##', '##..........##', '#####....#####', '.####....####.', '..###....###..', '..###....###..', '..###....###..']
def face(q):
    if q.face == 'north' and 20.5 <= q.y < 25 and abs(q.x) < 3:
        i, j = math.floor(7 - q.x * 2), math.floor((25.5 - q.y) * 2)
        if .75 < abs(q.x) < 2 and 23.5 <= q.y < 24.5: return glowc(4.9 - .8 * (abs(q.x) > 1.5) - .5 * (q.y < 24))
        if abs(q.x) < 1 or 23 <= q.y and abs(q.x) < 2.5: return VOID
    return st(.3, .4)(q)
C('head', 'helm', (-3.5, 20.25, -3.5), (3.5, 27, 3.5), face)
def visor(q):
    if q.face not in ('north', 'south'): return st(0, 0, .5)(q)
    j, i = min(9, q.j), q.i; return st(.1, 0, .45, crack=0)(q) if HX[j][i] == '#' else None
C('head', 'visor', (-3.5, 20.5, -4), (3.5, 25.5, -3.5), cut(visor)); C('head', 'crest', (-1, 25, -4.25), (1, 27.75, 3.75), st(.12, .2, .6)); S('head', 'ear', (3.5, 22.25, -1.25), (4.25, 25, 1.25), st(.1, 0, .3))
# ---- 胴
C('chest', 'neck', (-2, 19.5, -2), (2, 21, 2), joint); C('chest', 'chest_box', (-4.5, 14.75, -3), (4.5, 20.5, 3), st(.32, .45, .1)); C('chest', 'chest_low', (-4, 13, -2.6), (4, 15, 2.6), st(.28, .2, .1)); C('chest', 'back', (-3.25, 15, 2.75), (3.25, 20, 3.75), st(.35, .4, .25)); seal(M, 'chest', 'back_seal', (0, 17.5, 4.2), .7, SG, face='south')
C('body', 'waist', (-3, 11.5, -2), (3, 13.75, 2), joint); C('body', 'belt', (-4, 10.5, -2.8), (4, 12.5, 2.8), st(.16, .2, .3)); C('body', 'plate', (-1.75, 7.5, -3.4), (1.75, 11.75, -2.5), trim(st(.25, .3, .1), SG, lift=.4)); C('body', 'plate_back', (-2, 7.75, 2.5), (2, 11.5, 3.2), st(.3, .3)); S('body', 'hip', (3.6, 7.5, -2), (4.6, 12, 2), trim(st(.3, .3), SG, lift=.3), (0, 0, 9), (4, 12, 0))
cog(M, 'gear', 'gear', (0, 17.25, -3.5), 3.25, 1.1, CO, hub=0, ring=.5, dark=[(50, 24, 18), (92, 44, 28), (120, 60, 36)]); C('gear', 'gear_hub', (-.75, 16.5, -4.5), (.75, 18, -3.5), metal(SG, lift=1.2), (0, 0, 0))
# ---- 腕
S('right_pauldron', 'pad', (4.25, 17.5, -3), (9, 21.25, 3), trim(st(.42, .5, .15), SG, lift=.5), (0, 0, -10), (5, 19.5, 0)); S('right_pauldron', 'pad_rim', (4.5, 16.75, -3.25), (9.4, 18, 3.25), st(.1, 0, .5), (0, 0, -10), (5, 19.5, 0))
S('right_arm', 'arm', (4.9, 13.75, -1.75), (7.9, 19, 1.75), st(.12, 0, -.35)); S('right_forearm', 'fore', (4.5, 10, -2.25), (8.3, 15, 2.25), trim(st(.24, .3, .05), SG, lift=.3, sides='b')); S('right_forearm', 'hand', (4.9, 7.75, -1.75), (7.9, 10.25, 1.75), st(0, 0, .15, crack=0)); S('right_forearm', 'fingers', (4.6, 7.5, -1.6), (5.4, 9.5, 1.6), lambda q: ramp(SG, .6) if q.face in ('east', 'west') and q.i % 2 == 1 and q.h > 2 else st(0, 0, .4)(q))
# ---- 脚
S('right_leg', 'thigh', (.75, 6, -1.9), (4.5, 11.25, 1.9), st(.2, .3, -.1)); S('right_shin', 'shin', (.6, 2, -2.1), (4.6, 6.75, 2.1), st(.22, .3)); S('right_shin', 'knee', (.75, 5, -3), (4.45, 8, -1.5), trim(st(.2, .2, .2), SG, lift=.4)); S('right_foot', 'foot', (.4, 0, -4), (4.8, 2.6, 2.4), st(.2, .2, .15)); S('right_foot', 'ankle', (.35, 1.9, -2.4), (4.85, 3.1, 2.5), st(.05, 0, .45))
# ---- 大槌: +Y が柄の先、±Z が打つ面
H = hold(M, 'hammer', 'right_forearm', RH, (.2, .93, -.3), (-.45, .3, .85)); A = lambda n, a, z, p, **k: C('hammer', n, H + a, H + z, p, **k)
A('haft', (-.6, -5.5, -.6), (.6, 8, .6), grain(LB, .5)); A('pommel', (-1.1, -7, -1.1), (1.1, -5, 1.1), met(SG, .4)); A('socket', (-1.25, 6, -1.4), (1.25, 8.25, 1.4), met(SG, .3)); A('mallet', (-2.75, 7.5, -4.5), (2.75, 13, 4.5), st(.2, .2, .1)); [A(f'band_{k + 1}', (-3, 7.25, z - .6), (3, 13.25, z + .6), met(CO, .1)) for k, z in enumerate((-2.75, 2.75))]; A('mallet_top', (-1, 12.75, -1), (1, 14, 1), met(SG, .5))
# ---- 盾: -Z が表
G = hold(M, 'shield', 'left_forearm', LH + [-1, .5, -1.6], (.05, 1, .05), (.3, 0, .95)); c = G
drum(M, 'shield', 'sh_disc', c, 9, 1, lambda q: ramp(DS, 1.3 + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .8), k=.25); ringz(M, 'shield', 'sh_rim', c, 4.75, 1.5, 1.6, 8, met(CO, .1), a0=0); cog(M, 'shield', 'sh_gear', c - [0, 0, .65], 4.4, .8, ST, lift=-.2)
seal(M, 'shield', 'sh_boss', c + [0, 0, -1.75], .9, w=4.5); C('shield', 'sh_grip', c + [-.75, -2.5, .4], c + [.75, 2.5, 1.4], met(DS))
import clock_small as Z; Z.footman_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'footman', None))
