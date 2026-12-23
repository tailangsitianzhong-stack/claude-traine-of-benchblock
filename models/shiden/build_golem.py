#!/usr/bin/env python3
"""重装 shiden_golem: 肋骨のような胸板の奥で紫電の渦が回る、黒い石の巨人。肩に避雷針。"""
from shiden import *
M = Model('shiden_golem', 128, 2, SHADE_, uvh=128); C, S, bone = M.C, M.S, M.bone; M.pad = 1
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 11, 0)); bone('head', 'body', (0, 21.5, -3)); bone('heart', 'body', (0, 16.5, -3.5))
for s, n in ((1, 'right'), (-1, 'left')):
    bone(f'{n}_arm', 'body', (8 * s, 21, 0), (0, 0, 7 * s)); bone(f'{n}_forearm', f'{n}_arm', (10.5 * s, 14.5, 0), (12, 0, -4 * s)); bone(f'{n}_leg', 'root', (3.6 * s, 10, 0))
def rock(lift=0.0, crack=0.0, trim=True):
    """黒い石板: 塊のむらと欠け、明るい縁"""
    def f(q):
        e, t, b = edge(q); m = min(e, t, b); big = min(q.w, q.h) >= 5
        if crack and big and q.face != 'down':
            c = hot(q, 0, .045, 1 - crack, 5)
            if c: return c
        n = noise(q, 3.2, 3); r = rnd(q.i // 2, q.j // 2, q.n, F(q)); v = 1.7 + lift + (.8 if n > .62 else -.8 if n < .34 else 0) + (r - .5) * .7
        if big and trim: v += 1.2 if t == 0 and q.face != 'down' else .7 if m == 0 and q.face == 'up' else .7 if e == 0 else -.9 if b == 0 else 0
        if q.face == 'up': v += .45
        if q.face == 'down': v = .5
        return ramp(BK, v)
    return f
LT = [(70, 66, 80), (104, 99, 114), (134, 128, 143), (164, 158, 172)]
light = tone(LT, (2, 2), 1.7)
def whirl(paint, big=True, faces=('north',)):
    """四角い渦の彫り。一部が光る"""
    def f(q):
        if q.face in faces and spiral(q, (q.w - 7) // 2, (q.h - 7) // 2, True, q.face == 'west'):
            i, j = q.i - (q.w - 7) // 2, q.j - (q.h - 7) // 2
            return glowc(3.8 + rnd(i, j)) if j >= 4 or i in (0, 6) and j > 2 else ramp(BK, .1)
        return paint(q)
    return f
# ---- 胴
C('body', 'chest_top', (-7.5, 19, -4.5), (7.5, 23.5, 4.5), veins(rock(), [[(4.5, 23), (3.6, 21.6), (4.2, 20.8), (2.8, 19.4)], [(-3, 19.5), (-4.4, 20.8), (-3.8, 21.6), (-5.6, 23.2)]], .3)); C('body', 'chest_core', (-6.5, 12.5, -2.5), (6.5, 19.25, 4), lambda q: glowc(.6 + 1.2 * noise(q, 3)) if q.face == 'north' else rock(-.4, .4)(q)); C('body', 'spine', (-2.5, 12, 3.5), (2.5, 23, 5.5), rock(.2, .3))
def swirl(q):
    if q.face != 'north': return glowc(2)
    x, y = q.x, q.y - 16; r = math.hypot(x, y * 1.15); a = math.atan2(y, x); v = 4.9 - .55 * r + 1.5 * math.sin(a * 2 + r * 1.9) + (rnd(q.i, q.j) - .5) * .5
    return glowc(max(.5, 5 if r < .9 else v))
C('heart', 'vortex', (-4.5, 12.75, -3.4), (4.5, 19, -2.4), swirl); C('heart', 'vortex_core', (-1, 15, -4), (1, 17, -3.3), lambda q: glowc(5))
rib = tone(LT, (2, 1), 1.1)
for k, (y, w) in enumerate([(17.4, 5), (15.2, 5), (13, 4.4)]):
    S('body', f'rib_{k + 1}', (2.2, y, -5.3), (2.2 + w, y + 1.35, -3.7), rib, (0, 0, -3), (6, y, -4)); S('body', f'rib_side_{k + 1}', (6 + (0 if k < 2 else -.5), y + .1, -4.7), (7.4 + (0 if k < 2 else -.5), y + 1.4, 3), rib, (0, 0, -3), (6, y, -4))
C('body', 'waist', (-3.5, 10.5, -2.25), (3.5, 13, 3), rock(-.7, .3)); C('body', 'pelvis', (-5, 9, -3.25), (5, 11.75, 3.5), rock(.1)); C('body', 'pelvis_front', (-2.75, 7.75, -3.75), (2.75, 11, -2.5), rock(.4)); C('body', 'pelvis_gem', (-.5, 9.9, -4), (.5, 10.9, -3.6), lambda q: glowc(3.4))
# ---- 頭
def face(q):
    if q.face == 'north' and 23.75 <= q.y < 25.25 and abs(q.x) < 3.4: return glowc(5) if 1.4 <= abs(q.x) < 2.6 and 24 <= q.y < 25 else glowc(3) if 1 <= abs(q.x) < 3 and 24 <= q.y < 25 else ramp(BK, 0)
    return veins(rock(.1), [[(3, 23.4), (2.6, 22.6), (3.1, 21.8), (2.8, 21)], [(-3, 23.4), (-2.6, 22.6), (-3, 21.6)]], .28)(q)
C('head', 'head', (-4, 20.75, -6.5), (4, 27.5, 1), face); C('head', 'brow', (-4.4, 25.25, -7.25), (4.4, 26.75, -2), light); S('head', 'temple', (3.4, 22.75, -7.25), (4.4, 25.5, -4), light); S('head', 'cheek_bar', (1.4, 22.75, -7.25), (4, 23.75, -6.25), light); C('head', 'nose', (-1, 20.5, -7.75), (1, 25.5, -6.25), light); C('head', 'crown_band', (-1.25, 25.5, -7.75), (1.25, 28.25, 1.25), light); S('head', 'cap', (1.5, 27.25, -6), (3.75, 28, .75), rock(.2))
# ---- 肩: 渦の彫りと避雷針
PR = dict(rot=(0, 0, -3), origin=(10, 21, 0))
S('right_arm', 'shoulder', (7.25, 17.75, -4), (15.25, 25, 4), whirl(rock(.1), True, ('north', 'east', 'south')), **PR); S('right_arm', 'rod_base', (9.75, 25, -1.75), (13.25, 26, 1.75), rock(.9), **PR); S('right_arm', 'rod', (10.75, 26, -.75), (12.25, 29.75, .75), lambda q: glowc(1.8 + 2.6 * (q.y - 26) / 3.5 + (rnd(q.i, q.j, q.n) - .5)), **PR); S('right_arm', 'rod_ball', (10.25, 29.5, -1.25), (12.75, 32, 1.25), light, **PR)
for s, n in ((1, 'right'), (-1, 'left')):
    q = n[0]; bone(f'spark_{q}', f'{n}_arm', (11.5 * s, 28, 0)); bolt(M, f'spark_{q}', f'arc_{q}', [(s * x, y, z) for x, y, z in ((11.4, 31, -1), (13.6, 30.4, -1.6), (13, 29.2, -2), (14.4, 28.2, -1.4), (12.4, 27.4, -1.6), (12.6, 26.2, -1.2))]); bolt(M, f'spark_{q}', f'arc_{q}b', [(s * x, y, z) for x, y, z in ((11, 28.6, 1), (9.4, 28.4, 1.6), (10, 27.2, 2), (8.6, 26.6, 1.4), (8, 25.2, 1))])
    cryst(M, f'{n}_arm', f'cr_sh_{q}', (15 * s, 22, .5), (s, .75, 0), 2, 3, 2, 20)
S('right_arm', 'upper', (8.25, 13.5, -2.25), (13, 18, 2.25), rock(-.2, .45))
# ---- 前腕: 太い石の籠手、光る指先
S('right_forearm', 'fore', (7.25, 6.25, -3.75), (14.25, 14.5, 3.75), veins(rock(.1, .25), [[(8, 13.6), (9.2, 11.6), (8.8, 10.8), (10.4, 9.4), (10, 8.6), (12.8, 7.2)], [(10.4, 9.4), (12, 10.4), (13.6, 10.2)]], .3, ('north',)))
S('right_forearm', 'fore_rim', (7, 13.25, -4), (14.5, 14.75, 4), rock(.8)); S('right_forearm', 'palm', (7.75, 3.75, -2.75), (13.5, 6.5, 3), rock(-.2))
tipg = lambda q: glowc(1.6 + 1.8 * noise(q, 2) + (.7 if min(edge(q)) == 0 else 0)) if q.y < 4.1 + .8 * rnd(q.i // 2, q.n) else rock(.2)(q)
for k in range(3): S('right_forearm', f'finger_{k + 1}', (8 + 1.85 * k, 2, -3.5), (9.7 + 1.85 * k, 5.25, -.75), tipg)
S('right_forearm', 'fingers_b', (8, 2.25, -.5), (13.4, 4, 2.75), tipg); S('right_forearm', 'thumb', (6.25, 2.75, -3.5), (7.9, 6, -1.5), tipg, (0, 0, -14), (7.5, 6, -2))
for s, n in ((1, 'right'), (-1, 'left')): cryst(M, f'{n}_forearm', f'cr_fa_{n[0]}', (14 * s, 11.6, .5), (s, .55, 0), 2, 3, 2, 20); cryst(M, f'{n}_forearm', f'cr_fb_{n[0]}', (14 * s, 8.4, .5), (s, .12, 0), 1.5, 2.25, 1.5, 20)
# ---- 脚
cb = lambda q: glowc(1.7 + 1.6 * noise(q, 2.2) + (.9 if min(edge(q)) == 0 else 0))
S('right_leg', 'thigh', (1.6, 5.5, -2.25), (6, 10.5, 2.5), veins(rock(0, .3), [[(2.6, 9.6), (3.4, 8.2), (2.8, 7.4), (4.6, 6.4)]], .28)); S('right_leg', 'shin', (.9, 0, -2.75), (6.5, 6.25, 3.25), rock(.1, .3)); S('right_leg', 'knee_cr', (2.4, 4.5, -3.5), (4.9, 7.25, -1.75), cb); S('right_leg', 'toe_cr', (2.6, 0, -4.5), (4.8, 2.25, -2.5), cb); S('right_leg', 'toe_cr_a', (.7, 0, -4), (2.6, 1.5, -2.5), cb); S('right_leg', 'toe_cr_b', (4.8, 0, -4), (6.7, 1.5, -2.5), cb)
# ---- 演出: 拳の落ちた所から走る稲妻
thunder(M, 'fx_quake', (0, 14, .5), 3, [(6 * math.cos(a), 6 * math.sin(a), 7 + 7 * rnd(k, 2), 1.5, k) for k, a in enumerate(np.arange(8) * math.pi / 4 + .3)], out=2.1)
if __name__ == '__main__':
    import shiden_small
    settle(M).save(HERE + '/shiden_golem', shiden_small.golem(M) if '--rest' not in sys.argv else ())
