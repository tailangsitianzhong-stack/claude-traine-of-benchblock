#!/usr/bin/env python3
"""影の手下 shade_thrall: 床に溜まった影から、大きな両手と仮面のかけら1枚だけが浮き上がった小さな手下。かけらの目だけが光る。"""
from palace import *
M = Model('shade_thrall', 128, 2, SH, uvh=64); C, S, bone = M.C, M.S, M.bone; sb = shade
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 1, 1.5)); bone('pool', 'root', (0, .3, 1.5)); bone('chest', 'body', (0, 3.25, .75)); bone('head', 'chest', (0, 6.5, -1.5)); 
for s, n in side2(): bone(f'{n}_arm', 'chest', (2.75 * s, 5, -.25)); bone(f'{n}_forearm', f'{n}_arm', (5.5 * s, 5, -.25))
# ---- 影だまり: 重なる平たい塊と、後ろへ引く煙の尾
def pool(r, l):
    def f(q):
        if not flat_(q): return None
        d = math.hypot(q.x, (q.z - 1.5) * .95) + 1.6 * (noise(q, 4, 12) - .5) + .5 * math.sin(math.atan2(q.x, q.z - 1.5) * 7); return None if d > r else ramp(SB, l + 1.8 * (d > r - .8) - .15 * d + (rnd(q.i, q.j) - .5) * .3)
    return cut(f)
C('pool', 'pool', (-6.5, .1, -4.75), (6.5, .6, 7.75), pool(5.9, 2.6)); C('body', 'mound_1', (-4, .25, -2.25), (4, 2.25, 5), sb(-.2)); C('body', 'mound_2', (-3, 1.75, -1.75), (3, 4, 3.75), sb(.1), (0, 45, 0), (0, 2, 1)); C('chest', 'neck_1', (-2.5, 3.5, -1.75), (2.5, 6.25, 2), sb(.3), (14, 0, 0)); C('chest', 'neck_2', (-1.75, 5.25, -2.5), (1.75, 7.75, .75), sb(.5), (20, 0, 0))
for k, (x, z, r) in enumerate(((0, 5, 0), (-2.4, 4., -22), (2.5, 4.2, 24))): bone(f'wisp_{k + 1}', 'pool', (x, 1, z), (0, r, 0)); C(f'wisp_{k + 1}', f'ws_{k + 1}', (x - .9, .35, z - .5), (x + .9, 1.85, z + 3), sb(-.1)); C(f'wisp_{k + 1}', f'wt_{k + 1}', (x - .5, .3, z + 2.75), (x + .5, 1.2, z + 5.5 - .5 * k), sb(.2))
# ---- 仮面のかけら: 上の左が欠け、片目だけ
C('head', 'dark', (-1.75, 6.75, -3), (2., 11., -.5), sb(-.3)); C('head', 'hood_1', (-2.75, 6.5, -2.4), (2.75, 10.75, 1.25), sb(.2), (8, 0, 0)); C('head', 'hood_2', (-2.1, 10., -1.9), (2.1, 12, 1.75), sb(.5), (-10, 0, 0), (0, 10.5, 0))
for k, (x, z, a, b) in enumerate(((-1.25, .5, -40, 16), (.9, .9, -52, -10), (-.1, 1.4, -78, 4))): bone(f'curl_{k + 1}', 'head', (x, 11, z), (a, 0, b)); C(f'curl_{k + 1}', f'cu_{k + 1}', (x - .75, 10.75, z - .75), (x + .75, 13., z + .75), sb(.7)); C(f'curl_{k + 1}', f'cv_{k + 1}', (x - .4, 12.75, z - .4), (x + .4, 14.75, z + .4), sb(1.1), (-22, 0, 0), (x, 12.9, z))
def shard(q):
    if q.face not in ('north', 'south'): return None
    x, y = q.x, q.y; w = 2.9 - .5 * max(0, 8.6 - y) - .35 * max(0, y - 11.2); e = -1.1 + .45 * (y - 7) - .6 * (int(y * 1.6) % 2)
    if abs(x) > w or x < e or y > 12.9 - .5 * abs(x - .9): return None                                                # 割れ口は斜め
    d = eyeh(1.15, 9.7, 1.35, 1.1, 14)(x, y)
    if d > -1.1: return eyec(d, 1.1, 4.6)
    if x < e + .5: return em(3.6)
    return ramp(AU, 4.7 - .2 * abs(x - 1) - .2 * (11 - y) + (noise(q, 3, 2) - .5)) if cracks(q, 5, 5) > .16 else ramp(AU, .3)
C('head', 'mask', (-3, 6.25, -3.6), (3, 13, -3.1), cut(shard))
# ---- 大きな手: 甲と、3本の指に親指。爪だけ金
for s, n in side2():
    limb(M, f'{n}_arm', f'{n}_forearm', (9 * s, 5, -.25), (5.75 * s, 2, -4), (.3 * s, 1, .2)); h = f'{n}_hand'; p = at_world(M, f'{n}_forearm', (5.6 * s, 1.1, -4.5)); bone(h, f'{n}_forearm', fl(p)); twist_(M, h); p = np.array(M.bones[h]['origin'])
    M.bones[h]['rot'] = euler(rot(M.bones[h]['rot']) @ rot((0, -12 * s, 0)))
    C(h, f'palm_{n[0]}', p + [-1.75, -.6, -1.75], p + [1.75, 1.15, 1.75], sb(.9)); C(h, f'wrist_{n[0]}', p + [-1.1, -.25, 1.25], p + [1.1, 1., 3], sb(.5))
    for k, (x, z, a, L) in enumerate(((-1.25, -1.6, 14, 2.5), (0, -1.75, 0, 3), (1.25, -1.6, -14, 2.5), (-1.7, .3, 62, 2.25))):
        q = p + np.array([x * s, .4, z]); b = f'{n}_f{k + 1}'; bone(b, h, fl(q), (14, a * s, 0)); C(b, f'fa{k + 1}_{n[0]}', q + [-.5, -.5, -L], q + [.5, .5, .25], sb(1.2)); b2 = b + 'b'; bone(b2, b, fl(q + [0, 0, -L + .1]), (-42, 0, 0)); C(b2, f'fb{k + 1}_{n[0]}', q + [-.45, -.4, -L - 1.4], q + [.45, .4, -L + .25], sb(1.5)); C(b2, f'fc{k + 1}_{n[0]}', q + [-.25, -.25, -L - 2.4], q + [.25, .25, -L - 1.25], goldm(.4, 0))
S('right_arm', 'arm', (2.5, 4.1, -1.1), (6, 5.9, .6), sb(.4)); S('right_forearm', 'fore', (5.25, 4.25, -.95), (8.5, 5.75, .45), sb(.6))
import palace_small as Z; Z.thrall_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'thrall', None))
