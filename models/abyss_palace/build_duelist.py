#!/usr/bin/env python3
"""仮面の決闘者 masked_duelist: 長いくちばしの金の仮面と、後ろへ流した濡れ羽の羽根飾り。燕尾服の尾は溶けた蝋のようにほどける。左手を背に回し、橙に燃える細身の長剣を前へ構える。"""
from palace import *
M = Model('masked_duelist', 128, 2, SH, uvh=80); C, S, bone = M.C, M.S, M.bone; sa, sb = satin, shade
base(M, (0, 10.5, 0), (0, 12.75, 0), (0, 18, -.25), (3.4, 16.9, 0), (3.9, 13.25, 0), (1.5, 10.5, 0), (1.5, 6, -.2), (1.5, 1.5, 0), (3.5, 17.25, 0))
for s, n in side2(): bone(f'tail_{n[0]}1', 'body', (1.7 * s, 10.75, 1.9), (-9, 0, 4 * s)); bone(f'tail_{n[0]}2', f'tail_{n[0]}1', (1.9 * s, 6.25, 2.15), (-9, 0, 2 * s))
RH, LH = np.array([6, 13.5, -6.25]), np.array([-1.5, 11.75, 4.25]); limb(M, 'right_arm', 'right_forearm', (3.9, 9.5, 0), RH, (1, -.6, .4)); limb(M, 'left_arm', 'left_forearm', (-3.9, 9.5, 0), LH, (-1, -.1, .5)); feet(M, 1.5, 1.5, lambda s: ((2.1 if s > 0 else -1.5), 1.5, (-2.2 if s > 0 else 1.6)), 16)
# ---- 頭: 影の上にくちばしの仮面
C('head', 'skull', (-2.25, 17.75, -2.25), (2.25, 23.25, 2.5), sb(-.2)); C('head', 'hair', (-2.5, 21.25, -2), (2.5, 24, 3), sb(.6)); C('head', 'hair_b', (-2, 17, 2.25), (2, 23, 3.5), melt(sb(.3), 17, 2, 3))
def mask(q):
    if q.face not in ('north', 'south'): return None
    x, y = q.x, q.y; w = 2.9 - .35 * max(0, 20 - y) + (.5 if y > 22.4 else 0) - (1.2 * max(0, y - 22.9))
    if abs(x) > w or y < 18.4 + .35 * abs(x): return None
    e = eyeh(math.copysign(1.55, x), 21.1, 1.2, .85, math.copysign(14, x))(x, y)
    if e > -.9: return eyec(e, .9)
    if y > 22.2 and abs(abs(x) - 1.5) < .3 + .2 * (y - 22): return ramp(SB, 2.)
    if abs(abs(x) - w) < .5: return em(2.7, .8) if y < 21.8 else ramp(AU, 5.2)
    return ramp(AU, 4.6 - .3 * abs(x) - .28 * (22.5 - y) + (noise(q, 3, 2) - .5) * .8) if cracks(q, 4, 3) > .22 else ramp(AU, .2)
C('head', 'mask', (-3, 18, -3.25), (3, 24, -2.75), cut(mask))
bk = lambda l: (lambda q: em(4.2) if q.face in ('east', 'west') and q.j == q.h // 2 else goldm(l, .06)(q) if q.face != 'up' or abs(q.i - (q.w - 1) / 2) > .6 else ramp(AU, 5.8))
for k, (w, h, a, z, y, r) in enumerate(((2.5, 2.5, -5.25, -3., 19.6, 6), (1.75, 1.75, -7.5, -5., 19.35, 14), (1., 1.25, -9.25, -7.25, 18.75, 24))): C('head', f'beak_{k + 1}', (-w / 2, y - h / 2, a), (w / 2, y + h / 2, z), bk(.3 - .2 * k), (-r + 2, 0, 0), (0, y, z))
# ---- 羽根飾り: 額から後ろへ流れる濡れ羽
def feather(q):
    if q.face not in ('east', 'west'): return None
    u = (q.y - 23) / 7.; z = q.z + .2 - .0 * u; w = 1.15 * math.sin(math.pi * min(1, max(0, u * .8 + .16))) ** .7
    if not 0 <= u <= 1 or abs(z) > w: return None
    if abs(z) < .26: return em(4.4 - 2.2 * u, .9)
    return None if int(q.y * 2 + abs(z) * 2) % 6 == 0 and abs(z) > .6 else ramp(SB, 3.2 + 1.4 * (z < 0) + (rnd(q.i, q.j) - .5) * .6)
for k, (x, L, r) in enumerate(((0, 0, -30), (.9, 0, -48), (-.9, 0, -48), (0, 0, -66))): C('head', f'plume_{k + 1}', (x - .25, 23, -1.5), (x + .25, 30, 1.5), cut(feather), (r, 28 * x, -7 * x), (x, 23, -.5)); share(M, 'pl')
C('head', 'brooch', (-.75, 22.75, -3.75), (.75, 24.25, -2.5), goldm(.5, 0), (0, 0, 45), (0, 23.5, -3))
# ---- 胴: 立ち襟、胸飾り、細い腰の燕尾服
C('chest', 'coat', (-3, 12.5, -1.75), (3, 17.75, 1.75), sa(0)); C('chest', 'coat_b', (-2.75, 12.25, 1.5), (2.75, 17.5, 2.5), gild(sa(.2), 1, 's', gap=.3)); C('body', 'waist', (-2.25, 10, -1.5), (2.25, 13, 1.5), sa(-.4)); C('body', 'sash', (-2.6, 10.5, -1.9), (2.6, 11.75, 1.9), gild(sa(.6, 3), 1, 'b', gap=.2))
def vest(q):
    if q.face != 'north': return sa(-.2)(q)
    x = abs(q.x); y = q.y
    if x < .55 + .28 * (y - 13): return ramp(AU, 5.2) if x < .3 and int(y * 2) % 4 == 0 else damask(sa(.9, 3), v=1.2, s=5, rows=('..#..', '.###.', '##.##', '.###.', '..#..'))(q)
    if x < 1.05 + .28 * (y - 13): return ramp(AU, 4.6 + (rnd(q.j) - .5)) if rnd(q.j // 2, 3) > .14 else ramp(SB, .6)
    return ramp(DR, 3.7 - .4 * x + (y > 17) * .6)
C('chest', 'vest', (-2.75, 12.75, -2.5), (2.75, 17.5, -1.5), vest); C('chest', 'jabot', (-1.25, 14.5, -3.25), (1.25, 17.75, -2.25), melt(sa(2., 2.5), 14.5, 1.25, 5, step=1, hem=AU)); C('chest', 'pin', (-.5, 16.5, -3.6), (.5, 17.5, -2.75), ember(4.4), (0, 0, 45), (0, 17, -3))
S('chest', 'collar', (1.4, 16.75, -2.5), (2.4, 20.25, 2.25), lambda q: ramp(AU, 4.6) if q.j == 0 and not flat_(q) else sa(.4, 4)(q), (0, 0, -14), (1.4, 16.75, 0)); C('chest', 'collar_b', (-2.25, 16.75, 2.1), (2.25, 20, 2.9), lambda q: ramp(AU, 4.4) if q.j == 0 and not flat_(q) else sa(.2, 4)(q), (-8, 0, 0), (0, 16.75, 2.2))
# ---- 燕尾
S('tail_r1', 't1', (.1, 6., 1.75), (3.4, 11, 2.35), cut(lambda q: None if q.face == 'down' else gild(sa(.2), 1, 's', gap=.2)(q)), origin=(1.7, 10.75, 1.9)) if 0 else None
for s, n in side2(): C(f'tail_{n[0]}1', f't1_{n[0]}', *mm(s, (.1, 6, 1.75), (3.4, 11, 2.3)), cut(lambda q: None if q.face == 'down' else gild(sa(.3), 1, 's', gap=.2)(q))); C(f'tail_{n[0]}2', f't2_{n[0]}', *mm(s, (.35, .5, 1.85), (3.35, 6.5, 2.35)), melt(gline(sa(.1), 's', 2.6, .7, gap=.35), .5, 3.5, 4, step=1.1))
flip(M, 't1_r', 't1_l'); flip(M, 't2_r', 't2_l')
# ---- 肩と腕: 房飾りの肩章、折り返した袖口の奥は空洞
S('right_pauldron', 'epau', (2.4, 16.75, -1.75), (5.4, 18, 1.75), goldm(0), (0, 0, -10), (3.5, 17.25, 0)); S('right_pauldron', 'fringe', (2.7, 15, -1.9), (5.6, 17, 1.9), melt(clad(AU, 0, 3.4), 15, 1.6, 8, step=.75, drop=0), (0, 0, -10), (3.5, 17.25, 0))
S('right_arm', 'arm', (2.75, 13, -1.25), (5.1, 17.25, 1.25), sa(0, 3.5)); S('right_forearm', 'fore', (2.9, 10.75, -1.15), (5, 13.75, 1.15), sa(.1, 3.5)); S('right_forearm', 'cuff', (2.4, 10.25, -1.7), (5.5, 12, 1.7), lambda q: VOID if q.face == 'down' and min(edge(q)) > 0 else gild(sa(.7, 3), 1, 'tb', gap=.1)(q)); S('right_forearm', 'glove', (3.1, 8.4, -.9), (4.7, 10.5, .9), sb(.9))
# ---- 脚: 細い膝丈のズボンと長靴
S('right_leg', 'thigh', (.3, 5.75, -1.35), (2.8, 10.75, 1.35), sa(-1.1, 3.5)); S('right_shin', 'shin', (.55, 1.25, -1.1), (2.55, 6.25, 1.1), sb(.4)); S('right_shin', 'top', (.25, 4.75, -1.5), (2.85, 6.25, 1.45), gild(sb(.9), 1, 't', gap=.1)); S('right_foot', 'shoe', (.4, .5, -2.9), (2.6, 1.9, 1.), sb(.8)); S('right_foot', 'heel', (.7, 0, .1), (2.3, 1, 1.4), goldm(-.4, 0)); S('right_foot', 'sole', (.6, 0, -3.1), (2.4, .75, -1.4), goldm(-.2, 0))
# ---- 細身の長剣: 刃は橙に燃え、鍔は巻いた金の籠
H = hold(M, 'rapier', 'right_forearm', RH, (-.22, .32, -1), (0, 1, .3)); A = lambda n, a, z, p, *r: C('rapier', n, H + a, H + z, p, *r)
def blade(q):
    if flat_(q): return em(5.6)
    u = (q.y - H[1] - 2.5) / 15.5; return em(4.3 - 1.1 * u + 1.1 * (q.i % 2) + (noise(q, 2, 4) - .5) * .8) if rnd(int(q.y * 2), 5) > .06 else em(2.2)
A('rp_grip', (-.5, -1.75, -.5), (.5, 1.5, .5), strap(1., stud=3)); A('rp_pom', (-.8, -2.9, -.8), (.8, -1.6, .8), goldm(.3, 0)); A('rp_cup', (-1.5, 1.4, -1.5), (1.5, 2.4, 1.5), goldm(.2)); A('rp_cup2', (-1, 2.2, -1), (1, 2.9, 1), goldm(.5, 0)); A('rp_quil', (-3, 1.1, -.4), (3, 1.8, .4), goldm(.4, 0)); A('rp_bow', (-.35, -2.25, -2.1), (.35, 1.75, -1.5), goldm(.3, 0)); A('rp_bow2', (-.3, -2.35, -1.9), (.3, -1.7, .25), goldm(0, 0)); A('rp_b1', (-.5, 2.75, -.25), (.5, 13, .25), blade); A('rp_b2', (-.25, 12.9, -.22), (.25, 18, .22), blade)
import palace_small as Z; Z.duelist_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'duelist', None))
