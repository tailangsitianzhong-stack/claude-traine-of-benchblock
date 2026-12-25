#!/usr/bin/env python3
"""投槍の墓守 spear_warden: 包帯を巻いた骸骨の射手。黄金と緑松石の丸い冠と縞の頭巾、幅広の首飾り。右手に光る穂先の投げ槍、背に槍の筒。"""
from trial import *
M = Model('spear_warden', 128, 2, SH, uvh=96); C, S, bone = M.C, M.S, M.bone; wr = wrapp; go = gold
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 12, 0)); bone('chest', 'body', (0, 14, 0)); bone('head', 'chest', (0, 20.5, 0)); bone('quiver', 'chest', (-2.5, 16, 3.5), (8, 0, 18)); bone('cloth_front', 'body', (0, 12, -2.4)); bone('cloth_back', 'body', (0, 12, 2.2), (6, 0, 0))
for s, n in side2():
    bone(f'{n}_arm', 'chest', (4.9 * s, 19, 0)); bone(f'{n}_forearm', f'{n}_arm', (5 * s, 14.75, 0)); bone(f'{n}_leg', 'root', (2.1 * s, 12, 0)); bone(f'{n}_shin', f'{n}_leg', (2.1 * s, 6.75, -.25)); bone(f'{n}_foot', f'{n}_shin', (2.1 * s, 2, 0)); bone(f'cloth_{n}', 'body', (3 * s, 12, 0), (0, 0, 10 * s))
bone('left_pauldron', 'chest', (-4 * 1., 19.5, 0))
RH, LH = np.array([8.25, 14.5, -3.75]), np.array([-7.5, 10.75, -3.5]); limb(M, 'right_arm', 'right_forearm', (5, 9.75, 0), RH, (1, -.5, .6)); limb(M, 'left_arm', 'left_forearm', (-5, 9.75, 0), LH, (-1, -.4, .8)); feet(M, 2.1, 2, lambda s: (3.1 * s, 2, -.6 * s), 14)
# ---- どくろ
SKL = ['bbbbbbbbbb', 'bbbbbbbbbb', 'bDDDbbDDDb', 'bDEEbbEEDb', 'bDEEbbEEDb', 'bbbbDDbbbb', '.bbbDDbbb.', '.btbtbtbt.', '.bDbDbDbD.', '..tbtbtb..']
def skull(q):
    if q.face == 'north' and q.y < 25.5:
        k = SKL[min(9, int((25.5 - q.y) * 2))][min(9, max(0, int(5 - q.x * 2)))]
        return glowc(4 - .6 * (q.y < 23.5)) if k == 'E' else VOID if k == 'D' else ramp(BN, 3.7) if k == 't' else ramp(BN, .6) if k == '.' else skin(BN, .3, 2.5)(q)
    return skin(BN, .1, 2.5)(q)
C('head', 'skull', (-2.5, 20.5, -2.75), (2.5, 26, 2.25), skull); C('head', 'cap', (-3, 25.5, -3), (3, 28, 3), nemes(GD, CO, 3)); C('head', 'band', (-3.25, 24.75, -3.4), (3.25, 26.25, 3.25), trim(go(-.3), GD, sides='tb')); S('head', 'lappet', (2.5, 17.75, -2.5), (3.75, 25.25, 1.25), nemes(GD, TQ, 2, GD), (0, 0, 7), (3, 25, 0)); C('head', 'nemes_b', (-3.25, 18.5, 1.75), (3.25, 25.5, 3.25), nemes(GD, TQ, 2))
C('head', 'uraeus', (-1, 25, -4.25), (1, 28.25, -3), boxgem(GD, TQ)); ringz(M, 'head', 'crown', (0, 26, .5), 5.25, 2.75, 1.25, 14, lambda q: ramp(GD, .7) if q.face in ('north', 'south') and q.j == 2 and abs(q.i - q.w // 2) < 1 else trim(go(-.1), GD, sides='s')(q) if q.i else ramp(GD, 1), skip=(5, 6, 7, 8, 9)); C('head', 'crown_gem', (-1, 29.25, -.75), (1, 33.5, 1.75), boxgem(GD, TQ))
# ---- 胴: 肋骨と背骨
def ribs(q):
    if q.face in ('up', 'down'): return VOID
    k = (q.j + (abs(q.x) < 1.2 and q.face == 'north') * 0 + int(abs(q.x) * .7 if q.face == 'north' else 0)) % 4
    return ramp(BN, 2.8) if q.face == 'north' and abs(q.x) < .5 else VOID if k in (2, 3) else skin(BN, .3 - .6 * (k == 1))(q)
C('chest', 'ribs', (-3.5, 14.75, -2), (3.5, 20, 2), ribs); C('chest', 'spine', (-1, 12, -.75), (1, 15, 1), wr()); C('chest', 'collar', (-4, 18.25, -2.75), (4, 20.75, 2.75), collar([[GD, TQ], GD])); C('chest', 'collar_f', (-3, 16.75, -2.9), (3, 18.5, -2), collar([[TQ, GD, TQ]])); medal(M, 'chest', 'medal', (0, 15.75, -3.2)); seg(M, 'chest', 'strap', (3.2, 18.75, -2.35), (-2.9, 14.5, -2.35), 1.25, .5, tone(LB, (2, 2), 1.3))
C('body', 'pelvis', (-3, 11, -1.75), (3, 13, 1.75), skin(BN, 0)); C('body', 'belt', (-3.5, 10.25, -2.25), (3.5, 12, 2.25), trim(tone(LB, (2, 2), 1.4), GD, sides='tb', lift=-.3)); C('body', 'buckle', (-1.25, 10, -3), (1.25, 12.5, -2), boxgem(GD, TQ))
C('cloth_front', 'tab', (-1, 5, -3), (1, 11, -2.5), lambda q: trim(lambda q: ramp(GD, .7 if (q.j + abs(q.i - 1)) % 4 == 0 else 2), GD)(q)); C('cloth_front', 'loin', (-2, 3.5, -2.5), (2, 11.5, -2), torn(clothp(WR, .8), 3.5, 2, .5, 3)); C('cloth_back', 'loin_b', (-3, 4.5, 2.2), (3, 11.5, 2.7), torn(clothp(WR, .5), 4.5, 2, .5, 5)); S('cloth_right', 'tasset', (1.75, 8, -2.75), (4, 12, -2.25), trim(tone(LB, (2, 2), 1.6), GD, sides='bs', lift=-.2)); S('cloth_right', 'skirt_s', (3.5, 5.25, -2.25), (4, 11.75, 2.25), torn(clothp(WR, .4), 5.5, 2, .5, 7))
# ---- 腕と脚
S('right_arm', 'arm', (3.9, 14.25, -1.25), (6.15, 19.5, 1.25), wr()); S('right_forearm', 'fore', (3.75, 10.75, -1.4), (6.25, 15, 1.4), wr(l=.1, seed=2)); S('right_forearm', 'hand', (3.95, 8.5, -1.25), (6.15, 11, 1.25), wr(l=.3, seed=3)); C('left_pauldron', 'pad', (-7, 17.75, -2.25), (-3.5, 20.75, 2.25), trim(go(-.6), GD, lift=.2), (0, 0, 14), (-4, 19.5, 0)); C('left_forearm', 'brace', (-6.75, 10.75, -1.9), (-3.4, 14.75, 1.9), trim(engrave(go(-.7), GD, 4, ('north', 'west')), GD)); C('right_forearm', 'band_r', (3.5, 12, -1.65), (6.5, 14, 1.65), tone(LB, (2, 2), 1.5))
S('right_leg', 'thigh', (.8, 6.25, -1.5), (3.5, 11.75, 1.5), wr(seed=4)); S('right_shin', 'shin', (.9, 1.75, -1.4), (3.4, 7, 1.4), wr(seed=5)); S('right_shin', 'greave', (.6, 2.25, -2.1), (3.7, 7.75, .75), trim(engrave(go(-.6)), GD, lift=.2)); S('right_foot', 'foot', (.7, 0, -3.5), (3.6, 2, 1.5), wr(seed=6))
# ---- 背の筒と槍
lt = lambda l=0.: tone(LB, (2, 2), 1.4 + l); Q0 = np.array([-2.5, 16, 3.5]); q = lambda n, a, z, p: C('quiver', n, Q0 + a, Q0 + z, p); q('q_tube', (-2, -6, .5), (2, 5.5, 4.5), lt()); q('q_rim', (-2.4, 4.5, .1), (2.4, 6.75, 4.9), lambda q: VOID if q.face == 'up' and min(edge(q)) > 0 else trim(go(-.4), GD, sides='tb')(q)); q('q_band', (-2.25, -1, .25), (2.25, .5, 4.75), go(-.3)); q('q_low', (-2.25, -6.5, .25), (2.25, -4.75, 4.75), go(-.2))
for k, (x, z, h) in enumerate(((-1, 1.75, 11), (1, 1.75, 12), (0, 3.25, 13))): q(f'q_sp{k + 1}', (x - .25, 5, z - .25), (x + .25, h - 2.5, z + .25), lt(.4)); q(f'q_tip{k + 1}', (x - .75, h - 3, z - .25), (x + .75, h - 1, z + .25), go(.6)); q(f'q_top{k + 1}', (x - .25, h - 1.25, z - .23), (x + .25, h + .25, z + .23), go(1))
# ---- 投げ槍: +Y が先
H = hold(M, 'spear', 'right_forearm', RH, (.08, .97, -.22), (0, .2, 1)); A = lambda n, a, z, p, *r: C('spear', n, H + a, H + z, p, *r)
A('haft', (-.5, -10.5, -.5), (.5, 9.5, .5), grain(LB, .4)); A('butt', (-.8, -12, -.8), (.8, -10.25, .8), go(.4)); A('tie', (-.75, 7, -.75), (.75, 9.25, .75), wr(h=2)); A('neck', (-.9, 9, -.6), (.9, 10.5, .6), go(.3)); gl = lambda q: glowc(4.5 - .9 * (q.i in (0, q.w - 1)) + (rnd(q.i, q.j) - .5) * .5) if q.w > 1 else glowc(3.6)
for k, (y0, y1, w) in enumerate(((10.25, 11.5, 2.5), (11.25, 13.5, 3.5), (13.25, 15.5, 2.5), (15.25, 17.25, 1.5), (17, 18.75, .5))): A(f'tip_{k + 1}', (-w / 2, y0, -.35 + .02 * k), (w / 2, y1, .35 - .02 * k), gl)
A('tip_gem', (-.75, 11.25, -.6), (.75, 12.75, .6), gemp(TQ, .3), (0, 0, 45), fl(H + [0, 12, 0]))
for k, (y, z) in enumerate(((7.25, .8), (-7.5, .6))): ribbon(M, f'rib_{k + 1}', 'spear', world(M, 'spear')[1] + world(M, 'spear')[0] @ np.array([0, y, z]), (.25, -.6, .8), 5, 1)
import trial_small as Z; Z.spear_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'spear', None))
