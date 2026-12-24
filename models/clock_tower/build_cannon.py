#!/usr/bin/env python3
"""時計塔の大砲 clock_cannon: 回る文字盤の台座に据えた銅の大砲。砲尾に光る文字盤、横に狙いの歯車。砲口は -Z。barrel をゲームが回し、反動は中の barrel_slide が動く。"""
from clock import *
M = Model('clock_cannon', 256, 2, SH, uvh=128); C, S, bone = M.C, M.S, M.bone; Y = 22.; co, go = lambda l=0.: met(CO, l), lambda l=0.: met(GD, l + .1)
bone('root', None, (0, 0, 0)); bone('base', 'root', (0, 0, 0)); bone('turret', 'root', (0, 6, 0)); bone('barrel', 'turret', (0, Y, 0)); bone('barrel_slide', 'barrel', (0, Y, 0)); bone('hand_long', 'barrel_slide', (0, Y, 15.2)); bone('hand_short', 'barrel_slide', (0, Y, 15.2))
def plate(q):
    """台座の上面: 輪と 12 の目盛り"""
    if q.face != 'up': return trim(stone(.25, .35, lift=-.1), CO, 1, sides='t', lift=.2)(q)
    r = math.hypot(q.x, q.z); a = (math.degrees(math.atan2(q.x, -q.z)) / 30 + .5) % 1 - .5
    if min(edge(q)) == 0: return ramp(CO, 3)
    if 12.3 < r < 15 and abs(a) * r * .52 < .5: return glowc(4)
    if 11.8 < r < 12.4 or 15 < r < 15.6: return ramp(GD, 2.4 + rnd(q.i // 2, q.j // 2))
    return ramp(BK, .6 + .7 * rnd(q.i // 3, q.j // 3, 2)) if 12.4 <= r <= 15 else ramp(CO, 1.6 + .8 * rnd(q.i // 3, q.j // 3, 4))
drum(M, 'base', 'plate', (0, 2, 0), 32, 4, plate, 'y', k=.24); drum(M, 'turret', 'deck', (0, 5.2, 0), 22, 2.75, co(-.2), 'y', k=.24); seal(M, 'base', 'emblem', (0, 3, -16.6), .8, CO, SUN9)
for k, a in enumerate((45, 135, 225, 315)): x, z = 13.6 * math.sin(math.radians(a)), 13.6 * math.cos(math.radians(a)); C('base', f'bolt_{k + 1}', (x - 1.25, 3, z - 1.25), (x + 1.25, 5.5, z + 1.25), go(.3), (0, a, 0), fl((x, 4, z)))
S('turret', 'cheek_a', (6.75, 6, -8), (9.5, 14, 8), trim(co(.1), GD, 1, ('east', 'west'))); S('turret', 'cheek_b', (6.9, 13.75, -5.5), (9.35, 21, 5.5), trim(co(.1), GD, 1, ('east', 'west'))); S('turret', 'cheek_c', (6.6, 20, -3.25), (9.7, 25, 3.25), trim(co(.3), GD, 1, ('east', 'west'))); S('turret', 'step', (6.9, 13.5, -7.25), (9.35, 16, 7.25), go()); C('turret', 'cross', (-7, 8, -5), (7, 11, 5), co(-.5)); C('barrel', 'axle', (-11, Y - 1.25, -1.25), (11, Y + 1.25, 1.25), go(.6))
for s, n in side2(): bone(f'{n}_gear', 'turret', (10.6 * s, 13, 1.5)); cog(M, f'{n}_gear', f'cog_{n[0]}', (10.6 * s, 13, 1.5), 5, 1.5, GD, 'x', hub=.32, ring=.55, dark=CO); bone(f'{n}_pinion', 'turret', (10.6 * s, 9.5, -4.75)); cog(M, f'{n}_pinion', f'pin_{n[0]}', (10.6 * s, 9.5, -4.75), 2.5, 1.25, CO, 'x', teeth_=4, tw=.24, hub=.4)
B = lambda n, z0, z1, w, p, k=.25: drum(M, 'barrel_slide', n, (0, Y, (z0 + z1) / 2), w, z1 - z0, p, k=k)
def muzzle(q):
    if q.face == 'north': r = math.hypot(q.x, q.y - Y); return VOID if r < 3.4 else ramp(CO, .8) if r < 4 else ramp(GD, 3 - (r > 5.6))
    return go(.3)(q)
B('breech', 3, 13, 13, co(.1)); B('body', -13, 3.2, 11, co(.3)); B('neck', -26, -12.8, 9, co(.1)); B('muzzle', -30, -25.8, 12, muzzle); B('band_a', 2, 4.5, 14, go(.1)); B('band_b', -14.5, -12, 12, go(.1)); B('band_c', -21, -19.5, 10, go(-.1)); B('tail', 12.75, 14.5, 14, go(.2))
img = dial(5.5, 1.6, num=['I'] * 12, size=1.5, dots=False, face=(3.4, 4.6)); C('barrel_slide', 'dial', (-5.5, Y - 5.5, 14.4), (5.5, Y + 5.5, 14.9), pic(img, 0, Y, flip=True)); spear(M, 'hand_long', 'hl', (0, Y, 15.2), 4.75, 1.75, .5, BK, 0, .5); spear(M, 'hand_short', 'hs', (0, Y, 15.2), 3.25, 1.75, .5, BK, -120, .5, .1); C('barrel_slide', 'dial_pin', (-.75, Y - .75, 14.5), (.75, Y + .75, 16), go(1))
S('barrel_slide', 'lug', (4.75, Y - 1.5, -9.5), (6.25, Y + 1.5, -5.5), boxgem(GD, None, 1)); C('barrel_slide', 'sight', (-.75, Y + 5.5, -29), (.75, Y + 8, -27), go(.8)); C('barrel_slide', 'fuse', (-1, Y + 6.25, 8), (1, Y + 8.5, 10), boxgem(GD, None, 1))
import clock_props as Z; Z.cannon_fx(M)
if __name__ == '__main__': finish(M, Z.cannon)
