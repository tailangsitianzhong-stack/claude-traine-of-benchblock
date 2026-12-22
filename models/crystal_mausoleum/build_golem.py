#!/usr/bin/env python3
"""重装 crystal_golem: 頭のない石の体、胸に光る核の窓、全身から生えた結晶。"""
from crystal import *
M = Model('crystal_golem', 128, 2, SHADE, uvh=128); C, S, bone = M.C, M.S, M.bone
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 8, 0)); bone('crown', 'body', (0, 20, 0))
for s, n in ((1, 'right'), (-1, 'left')):
    bone(f'{n}_arm', 'body', (5.5 * s, 18.5, 0)); bone(f'{n}_forearm', f'{n}_arm', (7.5 * s, 13.5, 0)); bone(f'{n}_leg', 'root', (2.5 * s, 7.5, 0))

def torso(q):
    c = stone(moss=.33, lift=.1)(q)
    if q.face == 'north' and abs(q.x) < 5:
        ax, y = abs(q.x), q.y
        if 3.5 < ax < 4 and 10 < y < 18.5 or 18.5 < y < 19 and ax > 1.5 or 9.5 < y < 10 and ax > 2.5: return ramp(ST, .6)    # 彫り
    if q.face in ('east', 'west', 'south') and min(edge(q)) == 2 and rnd(q.i // 3, q.j // 3, q.n, 31) > .3 and c[1] <= c[2]: return ramp(ST, .7)
    return c
C('body', 'torso', (-5, 8.5, -3.5), (5, 20, 3.5), torso)
C('body', 'waist', (-3, 6.5, -2.5), (3, 8.5, 2.5), stone(moss=.42, lift=-.3), inflate=-.03)
def core(q):
    if q.face != 'north': return lit(PU[2])
    u, t = q.x / 1.75, (16.5 - q.y) / 5.5; d = math.hypot((u + .1) * .7, (t - .52) * 2.1); n = (rnd(q.i, q.j, 3) - .5) * 1.1       # u: 右が + / t: 上 0 下 1
    c = ramp(PU, .9 + 4.2 * t + n) if t < .5 + .16 * -u + .1 * (rnd(q.i, 9) - .5) else ramp(CY, 4.2 - 3.6 * (t - .4) / .6 + n)
    return lit(mix(c, (244, 255, 253), max(0, 1.05 - d * 1.75)))
C('body', 'core', (-1.75, 11, -4.1), (1.75, 16.5, -3.25), core)
frame = lambda q: ramp(BR, (2.5 if q.face in ('north', 'up') else 1.1) - (.8 if q.y < 11 and q.face == 'north' and q.j else 0) + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .9)
C('body', 'core_frame_top', (-2.25, 16.5, -4.75), (2.25, 17.5, -3.25), frame)
S('body', 'core_frame_corner', (1.75, 16, -4.75), (2.75, 17, -3.25), frame, inflate=.01)
S('body', 'core_frame_side', (1.75, 11, -4.75), (3.25, 16, -3.25), frame)
C('body', 'core_frame_sill', (-2.5, 10, -5), (2.5, 11, -3.25), frame)
C('body', 'core_frame_foot', (-2, 9.5, -4.5), (2, 10, -3.25), frame)

S('right_arm', 'arm_upper', (5.25, 14, -3), (9.75, 20, 3), stone(moss=.27, carve=True, lift=.15))
S('right_arm', 'arm_joint', (6, 12.5, -2), (9, 14.5, 2), stone(moss=.3, lift=-1))
S('right_forearm', 'arm_lower', (5.25, 6.5, -3), (9.75, 13, 3), stone(moss=.31, carve=True, lift=.1))
S('right_forearm', 'arm_band', (5.25, 5.5, -3), (9.75, 6.5, 3), lambda q: ramp(BR, 2.6 if q.j == 0 else 1) if q.face not in ('up', 'down') else ramp(BR, 1), inflate=.15)
S('right_forearm', 'fist', (5.25, 3, -3), (9.75, 5.5, 3), stone(lift=-.3, carve=False))
S('right_leg', 'leg', (.5, 2, -2.5), (4.5, 7.5, 2.5), stone(moss=.33))
def foot(q):
    if q.face in ('up', 'down'): return ramp(BR, 1.8 if q.face == 'up' else .2)
    v = rnd(q.i // 2, q.n, F(q)); return ramp(BR, 2.4 - .25 * q.j) if v > .45 else ramp(ST, 1.3 + v - .15 * q.j)
S('right_leg', 'foot', (.25, 0, -3.25), (4.75, 2.5, 2.75), foot)

# ---- 結晶。頭頂は大きな柱、腕は外と前へ
for k, (x, z, d, w, L, cs, tip) in enumerate([
        (-2, 0, (-.32, 1, 0), 2.5, 5.5, PU, 1), (1.2, -.6, (.12, 1, -.05), 2, 4.5, CY, 0), (-.4, 1.6, (.05, 1, .15), 2, 3.5, PU, 1), (2.7, -1.2, (.6, 1, -.15), 1.5, 1.5, CY, 0),
        (-3.8, .8, (-.75, 1, .1), 1.5, 2.5, PU, 0), (-.5, -2, (.1, 1, -.3), 1.5, 1.25, CY, 0), (.6, .9, (.1, 1, .1), 1.5, 2.5, PU, 0), (-1.2, 2.4, (-.3, 1, .5), 1.5, 2.5, CY, 0)]):
    crystal(M, 'crown', f'cr_top_{k + 1}', (x, 20, z), d, w, L, cs, tip, twist=k * 23)
A = dict(r=[('arm', 7.8, 20, .2, (.2, 1, .1), 2, 2.5, PU, .5), ('arm', 6.3, 20, -1.2, (0, 1, 0), 1, 1, CY, 0), ('arm', 7.8, 17.2, -3, (.25, .1, -1), 1.5, 1, PU, 0), ('arm', 9.75, 18, .6, (1, .2, .2), 1.5, 1.5, CY, 0),
            ('forearm', 9.75, 11, 1, (1, .3, .2), 1.5, 1.5, CY, 0), ('forearm', 8.6, 8, -3, (.2, 0, -1), 1.5, 1, CY, 0), ('forearm', 6.4, 10.2, -3, (0, .1, -1), .5, .5, CY, 0), ('forearm', 9.75, 8, -.6, (1, -.1, -.1), 1.5, 1, PU, 0)],
         l=[('arm', -8, 20, .3, (-.12, 1, .1), 2, 2, CY, 0), ('arm', -6.3, 20, -.6, (.1, 1, 0), 1, .5, PU, 0), ('arm', -7.6, 17.2, -3, (0, .1, -1), 1.5, 1, PU, 0), ('arm', -9.75, 17.6, .2, (-1, .25, -.1), 2, 2.5, PU, 0),
            ('arm', -9.75, 15.6, -.4, (-1, -.15, .2), 1, 1, CY, .5), ('forearm', -9.75, 10.4, .2, (-1, .25, 0), 1.5, 2.5, CY, 0), ('forearm', -9.75, 8, -1, (-1, 0, -.2), 1.5, 1, PU, .5), ('forearm', -8, 8, -3, (-.1, 0, -1), 1.5, 1, CY, 0), ('forearm', -6.3, 10.2, -3, (0, .1, -1), .5, .5, CY, 0), ('forearm', -9.75, 8.3, 1.4, (-1, .1, .4), 1, 1, CY, 0)])
for s, l in A.items():
    for k, (b, x, y, z, d, w, L, cs, tip) in enumerate(l): crystal(M, ('right_' if s == 'r' else 'left_') + b, f'cr_{s}_{k + 1}', (x, y, z), d, w, L, cs, tip, twist=15 + 30 * k)
crystal(M, 'body', 'cr_back_1', (2, 16, 3.5), (.3, .5, 1), 2, 3, PU, .5); crystal(M, 'body', 'cr_back_2', (-1.5, 13.5, 3.5), (-.3, .3, 1), 1.5, 2, CY); crystal(M, 'body', 'cr_back_3', (-2.8, 17.5, 3.5), (-.3, .8, 1), 1.5, 2, PU)
if __name__ == '__main__':
    import anim_small
    M.save(HERE + '/crystal_golem', anim_small.golem(M))
