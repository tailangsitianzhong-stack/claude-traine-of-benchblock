#!/usr/bin/env python3
"""ぜんまいの繕い手 winding_mender: 真鍮の仮面に赤茶と緑青の頭巾の技師。背に大きなぜんまい、右手に歯車と緑の結晶のねじ巻きの杖。"""
from clock import *
M = Model('winding_mender', 128, 2, SH, uvh=64); C, S, bone = M.C, M.S, M.bone
br, te, le = met(GD, .1), met(CU, -.3), lambda cs=LB, l=0.: tone(cs, (2, 2), 1.5 + l); tcl = lambda q: ramp(CU, .9 + (rnd(q.i // 2, q.j // 3, q.n) - .5) * .9 + .4 * (q.face == 'up')); rcl = clothp(CL, .5); gg = gemp(TG, .3, True)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 10, 0)); bone('chest', 'body', (0, 11.5, 0)); bone('head', 'chest', (0, 17.25, 0)); bone('key', 'chest', (-3.5, 17.25, 5.5), (0, 0, 24)); bone('cloth_front', 'body', (0, 11, -2.6)); bone('cloth_back', 'body', (0, 11, 2.5), (7, 0, 0))
for s, n in side2():
    bone(f'{n}_arm', 'chest', (5 * s, 16.25, 0)); bone(f'{n}_pauldron', 'chest', (4 * s, 16.75, 0)); bone(f'{n}_forearm', f'{n}_arm', (5.1 * s, 12.5, 0)); bone(f'{n}_leg', 'root', (2.1 * s, 10, 0)); bone(f'{n}_shin', f'{n}_leg', (2.1 * s, 5.5, -.25)); bone(f'{n}_foot', f'{n}_shin', (2.1 * s, 1.75, 0)); bone(f'cloth_{n}', 'body', (3.25 * s, 11, 0), (0, 0, 9 * s))
RH, LH = np.array([7.75, 12.25, -4]), np.array([-6, 9.75, -4.25]); limb(M, 'right_arm', 'right_forearm', (5.1, 8, 0), RH, (1, -.6, .5)); limb(M, 'left_arm', 'left_forearm', (-5.1, 8, 0), LH, (-1, -.4, .8)); feet(M, 2.1, 1.75, lambda s: (2.8 * s, 1.75, -.2 * s), 14)
# ---- 頭巾と仮面
C('head', 'hood', (-3.5, 17.25, -2.5), (3.5, 24, 3.75), rcl); C('head', 'hood_t', (-2.5, 23.75, -2.25), (2.5, 25, 3), lambda q: tcl(q) if q.x > -.5 else rcl(q)); C('head', 'hood_b', (-2.75, 17, 3), (2.75, 22.5, 4.75), clothp(CL, .1))
def rimf(q):
    if q.face == 'up': return br(q) if abs(q.x) < 1.25 else None
    if q.face not in ('north', 'south'): return br(q) if q.y < 22.25 else None
    u, y = abs(q.x), q.y - 17.25; e = 3.5 if y < 5 else 3.5 - (y - 5) * .9
    return None if u > e or (u < e - 1 and y < 6) else ramp(GD, 2.7 + (.6 if u > e - .5 else -.4) + (rnd(q.i, q.j) - .5) * .4)
C('head', 'hood_rim', (-3.5, 17.25, -3.25), (3.5, 24.75, -2.5), cut(rimf))
FACE = ['.########.', '##########', '###DHHD###', 'DDDDHHDDDD', 'DEEDHHDEED', 'DDEEHHEEDD', '##DDHHDD##', 'GG##HH##GG', 'GG##HH##GG', '.G######G.']
def maskp(q):
    if q.face != 'north': return ramp(GD, 1.2)
    k = FACE[min(9, q.j * 10 // q.h)][min(9, q.i)]; n = (rnd(q.i, q.j) - .5) * .4
    return glowc(4.5 - .6 * (q.j == 5)) if k == 'E' else VOID if k == '.' else ramp(LB, 0) if k == 'D' else ramp(DS, .8 + q.i % 2) if k == 'G' else ramp(GD, (3.3 if k == 'H' else 2.1 - .05 * q.j) + n)
C('head', 'mask', (-2.5, 17.5, -3), (2.5, 22.5, -2), maskp); C('head', 'gem_f', (-.6, 21.75, -3.5), (.6, 23, -2.75), gg, (0, 0, 45), (0, 22.4, -3)); cogflat(M, 'head', 'hood_cog', (-3.75, 22, .5), 1.75, .75, GD, axis='x', hub=CU, hole=.35, r=(0, 0, 0))
# ---- 胴
C('chest', 'torso', (-3.25, 11, -2), (3.25, 17.25, 2), le(LB, -.2)); C('chest', 'breast', (-2.75, 12, -2.75), (2.75, 17, -1.9), stamp(trim(lambda q: ramp(CU, .35 + .4 * rnd(q.i // 2, q.j // 2, 3)), GD, lift=.2), SUN9, 0, 14.5, halo=False)); C('chest', 'collar', (-3, 16.5, -2.4), (3, 17.75, 2.4), rcl); S('chest', 'clasp', (2.4, 15.75, -3.1), (3.9, 17.25, -2.2), boxgem(GD, TG, glow=True)); C('chest', 'pack', (-2.25, 12, 1.9), (2.25, 17, 3), trim(te, GD))
C('body', 'belt', (-3.5, 10, -2.4), (3.5, 11.5, 2.4), le(LB, .3)); C('body', 'buckle', (-1, 9.75, -2.9), (1, 11.75, -2.2), boxgem(GD, TG, glow=True)); S('body', 'pouch', (3, 7.75, -1.75), (4.75, 10.5, 1), lambda q: ramp(GD, 3) if q.j == 2 and q.i == q.w // 2 and q.face in ('north', 'east', 'west') else le(LB, .4 if q.j < 2 else 0)(q))
def tab(q):
    if q.face not in ('north', 'south'): return ramp(GD, 2)
    y = q.y - 3.25; u = abs(q.x)
    if y < u * .9: return None
    if y < u * .9 + .75 or u > 1.5: return ramp(GD, 2.6 + (rnd(q.i, q.j) - .5) * .6)
    return ramp(CO, 2.2) if (abs(y - 4 - u * 1.2) < .4 or (u < .4 and 1.5 < y < 4)) else tcl(q)
C('cloth_front', 'tabard', (-2, 3.25, -3.1), (2, 11, -2.6), cut(tab)); hem = lambda q: ramp(GD, 2.4 + (rnd(q.i, q.j) - .5) * .7) if (q.y < 3.6 and q.face not in ('up', 'down')) or (q.face == 'north' and q.i == 0) else rcl(q)
S('cloth_right', 'coat_f', (2, 2.5, -2.75), (4.25, 11, -2.25), hem); S('cloth_right', 'coat_s', (3.75, 2.5, -2.25), (4.25, 11, 2.75), hem); C('cloth_back', 'coat_b', (-3.75, 2.75, 2.5), (3.75, 11.25, 3), torn(hem, 2.75, 1.5, 1, 3))
# ---- 背のぜんまいと歯車
C('chest', 'shaft', (-4.25, 16.5, 2), (-2.75, 18, 5), met(GD, -.4)); C('key', 'key_hub', (-4.5, 16.25, 4.75), (-2.5, 18.25, 6.25), met(GD, .4)); kp = met(GD, .5)
for s, m in ((1, 'a'), (-1, 'b')):
    y = 17.25 + 3 * s
    for k, (x0, x1, y0, y1) in enumerate([(-2.25, -1.25, -1.5, 1.5), (1.25, 2.25, -1.5, 1.5), (-1.75, 1.75, 1.25, 2.5), (-1.75, 1.75, -2.25, -1.25)]): C('key', f'key_{m}{k + 1}', (x0 - 3.5, min(y + y0 * s, y + y1 * s), 5 + .02 * k), (x1 - 3.5, max(y + y0 * s, y + y1 * s), 6 - .02 * k), kp)
cogflat(M, 'chest', 'bcog', (-4, 11.5, 3), 2.25, .75, GD)
# ---- 腕
S('right_pauldron', 'pad', (3.5, 14.75, -2.25), (6.75, 17.5, 2.25), trim(te, GD, sides='bs'), (0, 0, -12), (4, 16.75, 0)); S('right_arm', 'arm', (3.9, 12, -1.4), (6.4, 16.25, 1.4), le(LB, -.6)); S('right_forearm', 'brace', (3.6, 9.25, -1.7), (6.6, 12.9, 1.7), lambda q: gg(q) if q.face in ('north', 'east') and abs(q.i - (q.w - 1) / 2) < 1 and 2 <= q.j < 5 else trim(te, GD)(q)); S('right_forearm', 'hand', (3.9, 7, -1.3), (6.3, 9.25, 1.3), le(LB, .3))
# ---- 脚
S('right_leg', 'thigh', (.75, 5, -1.5), (3.5, 10, 1.5), le(LD, .1)); S('right_shin', 'boot', (.6, 1.5, -1.5), (3.6, 5.75, 1.5), le(LB, .2)); S('right_shin', 'knee', (.9, 4.25, -2.4), (3.3, 6.75, -1.3), boxgem(GD, CO)); S('right_foot', 'foot', (.5, 0, -3.25), (3.7, 1.9, 1.75), lambda q: br(q) if q.y < .6 or q.z < -2.25 else le(LB, .3)(q))
# ---- ねじ巻きの杖
H = hold(M, 'staff', 'right_forearm', RH, (0, 1, 0)); A = lambda n, a, z, p, *r: C('staff', n, H + a, H + z, p, *r); wrap = lambda q: ramp(PL, 2.3 if (q.j + q.i) % 4 else .8)
A('haft_l', (-.5, -10, -.5), (.5, -2.5, .5), grain(LB, .2)); A('haft_w', (-.65, -2.5, -.65), (.65, 5.5, .65), wrap); [A(f'nut_{k + 1}', (-w, y, -w), (w, y + 1, w), br) for k, (y, w) in enumerate([(-10.5, 1), (5.25, 1), (7.25, 1.1)])]; A('neck', (-.6, 6, -.6), (.6, 7.5, .6), br); cryst(M, 'staff', 'c_low', H + [0, -10.25, 0], (0, -1, 0), 1.25, 1.2, .8, 0, .2, TG)
A('node', (-1.25, 8.25, -1), (1.25, 10.75, 1), boxgem(GD, TG, glow=True), (0, 0, 45), fl(H + [0, 9.5, 0]))
for s, m in ((1, 'a'), (-1, 'b')): cogflat(M, 'staff', f'scog_{m}', H + [2.6 * s, 10.1, 0], 1.75, .75, GD, r=(0, 0, 22 * s), hole=.5)
O = H + [0, 14.75, 0]; p = cogp(GD, O, 3.75, lift=.2); ringz(M, 'staff', 'ring', O, 2.75, 1, 1.25, 8, p, a0=22.5); cogflat(M, 'staff', 'ring_t', O, 4, .75, GD, n=12, hole=.72, tooth=.2); A('ring_top', (-.75, 18.25, -.75), (.75, 19.5, .75), br)
for nm, y, L in (('c_mid', 14.75, 3.5), ('c_top', 20.75, 3.5)): c = H + [0, y, 0]; A(nm, (-.75, y - L * .25, -.75), (.75, y + L * .25, .75), gg, (0, 45, 0), fl(c)); A(nm + 't', (-.5, y - L / 2, -.5), (.5, y + L / 2, .5), gemp(TG, .8, True), (0, 45, 0), fl(c))
import clock_small as Z; Z.mender_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'mender', None))
