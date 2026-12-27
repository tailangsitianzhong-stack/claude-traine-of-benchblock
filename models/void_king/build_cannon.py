#!/usr/bin/env python3
"""虚ろの大砲 void_cannon: 骨の爪で床をつかむ、黒ずんだ鉄の大砲。砲口を欠けた骨の輪が囲み、砲身の上の目が狙う。
原点は clock_cannon と同じ: turret (0,6,0) barrel (0,22,0)。砲口は barrel の原点から前へ 21px。barrel はゲームが回し、反動は中の barrel_slide が動く。"""
import void as _v
from void import *
_v.TALL = 0.; Y = 22.
M = VModel('void_cannon', 256, 2, uvh=128); M.gap = .06; C, S2, bn, seg, spike = M.C, M.S2, M.bone, M.seg, M.spike
def bo(l=.5, crack=.45, *m, chip=.35, glow=0., seed=0, **k): return bone(l - .3, crack, 7., .36, chip, .7, glow, seed, mods=m, **k)
fe = lambda l=0., s=0, *m: iron(l - .25, .5, s, m)
bn('root', None, (0, 0, 0)); bn('base', 'root', (0, 0, 0)); bn('turret', 'root', (0, 6, 0)); bn('barrel', 'turret', (0, Y, 0)); bn('barrel_slide', 'barrel', (0, Y, 0))
# ---- 台座
C('base', 'pl_a', (-13.5, 0, -13.5), (13.5, 3.5, 13.5), fe(0, 1, grooves((2.6,), .4))); C('base', 'pl_b', (-10.1, .25, -10.1), (10.1, 3.75, 10.1), fe(.2, 2), (0, 45, 0)); C('base', 'pl_c', (-10, 3.25, -10), (10, 5.75, 10), fe(-.3, 3), (0, 22.5, 0)); C('base', 'pl_d', (-9.5, 3.5, -9.5), (9.5, 5.6, 9.5), fe(-.1, 4), (0, 67.5, 0))
for k in range(4):
    a = math.radians(45 + 90 * k); d = np.array([math.sin(a), 0, math.cos(a)]); up = np.array([0, 1., 0]); seg('base', f'cl{k + 1}a', d * 8.5 + up * 5.2, d * 14.6 + up * 3.4, 4.5, 2.75, bo(.7, .5, glow=.1, seed=5 + k), (0, 1, 0)); seg('base', f'cl{k + 1}b', d * 14.2 + up * 4.2, d * 16.4 + up * .1, 3, 2.25, bo(1.1, .2, seed=9 + k), d + up * .3)
for s, n in ((-1, 'f'), (1, 'b')): z = 13.4 * s; C('base', f'emb_{n}', (-5, .5, min(z, z + 1.4 * s)), (5, 5, max(z, z + 1.4 * s)), bo(.9, .4, carve((0, 2.7, 3.6, 1.7, 0)), glow=.15, seed=13 + s), (0, 90 + 90 * s, 0), (0, 2.75, z + .7 * s))
# ---- 回る台
C('turret', 'dk_a', (-8.5, 5.5, -8.5), (8.5, 7.1, 8.5), fe(.1, 15)); C('turret', 'dk_b', (-8.25, 5.6, -8.25), (8.25, 7.2, 8.25), fe(.3, 16), (0, 45, 0))
S2('turret', 'ck_a', (7, 6.5, -7.25), (9.75, 14, 7.25), bo(.2, .7, glow=.15, seed=17)); S2('turret', 'ck_b', (7.12, 13.5, -5), (9.6, 21, 5), bo(.5, .6, seed=19)); S2('turret', 'ck_c', (6.95, 19, -3.25), (10.4, 25, 3.25), fe(.5, 21)); S2('turret', 'ck_d', (10.2, 20.5, -1.75), (11.4, 23.5, 1.75), bo(1.2, .2, seed=22))
spike('turret', 'hn', (8.6, 24.6, .5), (.35, 1, .25), 3, 6.4, bo(1.2, .2), 2, (0, 0, 1), True, curve=(-.8, .2, .2)); spike('turret', 'tk', (8.7, 9, -6.6), (.5, -.1, -1), 3.5, 7.5, bo(1.1, .25), 3, (0, 1, 0), True, curve=(-1., .5, 0), t=.8)
S2('turret', 'rb', (9.5, 8, -5.5), (10.75, 10, 5.5), fe(.3, 23)); S2('turret', 'rc', (9.4, 15.5, -4), (10.5, 17.5, 4), fe(.4, 24))
seg('turret', 'pin', (-10.8, 12.4, 2.6), (-15.2, 13.6, 4.2), 2.25, 2.25, fe(.4, 25), (0, 1, 0)); seg('turret', 'pinh', (-14.2, 13.3, 3.85), (-15.5, 13.7, 4.35), 3.75, 3.75, fe(.8, 26), (0, 1, 0))
bn('chain_1', 'turret', (-13, 12.6, 3.4)); bn('chain_1b', 'chain_1', (-13.6, 7.4, 1.4)); chain(M, ['chain_1', 'chain_1b'], 'ch', [(-13, 12.6, 3.4), (-13.6, 7.4, 1.4), (-11.4, 7.6, -5.)], w=2.75, L=4.75, t=.85)
# ---- 砲身
def tube(n, z0, z1, w, p, b='barrel_slide'):
    h = .415 * w; C(b, n + '_a', (-h, Y - h, z0), (h, Y + h, z1), p); h -= .04; C(b, n + '_b', (-h, Y - h, z0 + .09), (h, Y + h, z1 - .09), p, (0, 0, 45), (0, Y, 0))
def muzzle(q):
    c = bo(1., .3, seed=30)(q); r = np.hypot(q.Q[..., 0], q.Q[..., 1] - Y)
    if q.face != 'north': return c
    c = np.where((r < 4.1)[..., None], ramp(VD, np.where(r > 3.3, 2.2, 0.)), c); g = (r < 3.) & (noise(q.Q, 1.2, 5) > .6) | (r < 1.1); q.glow = np.where(g, .8, getattr(q, 'glow', np.zeros((q.h, q.w)))); return np.where(g[..., None], ramp(EY, 1.6 + 1.4 * (r < 1.6) + 0 * r), c)
tube('br', 1, 10.5, 10.8, fe(0, 31)); tube('bd', -12.5, 1.5, 9.4, fe(.15, 33)); tube('nk', -18.6, -12, 8, fe(-.1, 35)); 
for k in range(4): C('barrel_slide', f'mz_{k + 1}', (-5.75, Y - 2.4 - .03 * k, -21 + .07 * k), (5.75, Y + 2.4 + .03 * k, -17.6 - .06 * k), muzzle, (0, 0, 45 * k), (0, Y, 0))
tube('r1', -13.6, -11.6, 10.4, bo(.7, .4, seed=37)); tube('r2', 3.6, 5.8, 11.9, bo(.7, .4, seed=39))
C('barrel_slide', 'cap', (-3.25, Y - 3.25, 10.2), (3.25, Y + 3.25, 11.6), bo(.9, .3, carve((0, Y, 2.6, 1.5, 0)), seed=41), (0, 180, 0), (0, Y, 10.9)); C('barrel_slide', 'spn', (-1.25, Y + 3.4, -11.8), (1.25, Y + 5.2, -9), bo(1.1, .2, seed=42)); C('barrel_slide', 'spn2', (-1.25, Y + 4, 6.2), (1.25, Y + 6.6, 8.8), bo(1.1, .2, seed=43))
for k, a in enumerate((45, 90, 135, 180, 225, 270, 315)):                                              # 砲口を囲む欠けた骨の輪 (上が欠けて、その間から目がのぞく)
    t = math.radians(a); d = np.array([math.sin(t), math.cos(t), 0]); o = np.array([0, Y, -17.8]) + d * 4.8; bn(f'jaw_{k + 1}', 'barrel_slide', fl(o)); seg(f'jaw_{k + 1}', f'jw{k + 1}a', o, o + d * 3.1 + [0, 0, -1.9], 3.25, 1.75, bo(.9, .3, seed=45 + k), d * .55 + [0, 0, 1]); seg(f'jaw_{k + 1}', f'jw{k + 1}b', o + d * 2.8 + [0, 0, -1.7], o + d * 3.5 + [0, 0, -4.4], 2, 1.25, bo(1.4, .1, seed=52 + k), d)
# ---- 狙う目
E = np.array([0, 28., -4.5]); bn('eye', 'barrel_slide', fl(E)); bn('lid_up', 'barrel_slide', fl(E)); bn('lid_low', 'barrel_slide', fl(E)); ip = iris(E, 3.05, slit=.75, big=True, pupil=.3, seed=6)
C('eye', 'ey1', E + [-2.75, -2., -1.8], E + [2.75, 2., 1.6], ip, noao=True); C('eye', 'ey2', E + [-2., -2.6, -1.6], E + [2., 2.6, 1.5], ip, noao=True); C('eye', 'ey3', E + [-1.9, -1.8, -2.4], E + [1.9, 1.8, 1.4], ip, noao=True)
C('lid_up', 'lu', E + [-3.1, 1.5, -2.9], E + [3.1, 3.1, -.2], bo(1., .2, seed=60), noao=True); C('lid_low', 'll', E + [-3.1, -3., -2.8], E + [3.1, -1.7, -.2], bo(.4, .2, seed=61), noao=True)
S2('barrel_slide', 'sk', (2.9, 25.5, -6.4), (4.5, 30.8, .2), bo(.7, .5, seed=62), (0, 0, -6), (3.6, 28, -3)); C('barrel_slide', 'sk_b', (-3.25, 25.5, -3.1), (3.25, 31.2, .6), bo(.5, .5, seed=64)); C('barrel_slide', 'sk_c', (-1.5, 29.6, -2.2), (1.5, 31.95, 1.5), bo(1.3, .2, seed=65))
# ---- 演出
O = np.array([0, Y, -21.]); bn('fx_flash', 'barrel', fl(O)); bn('fx_smoke', 'barrel', fl(O))
C('fx_flash', 'fl0', O + [-2.5, -2.5, -5], O + [2.5, 2.5, -.5], glowp(6.), (0, 0, 20), noao=True); C('fx_flash', 'fl1', O + [-1.5, -1.5, -10], O + [1.5, 1.5, -4], glowp(5.2), (0, 0, 60), noao=True)
for k in range(5): t = math.radians(72 * k + 10); d = np.array([math.sin(t), math.cos(t), -.55]); seg('fx_flash', f'fl{k + 2}', O + d * 2, O + d * 7.5, 2, 1.25, glowp(3.6), (0, 0, 1))
for k, (x, y, z, w) in enumerate(((-2, -1, -3, 4), (2.2, .6, -4, 3.5), (-.4, 2.4, -6, 3), (.8, -2.2, -7, 2.5))): c = O + [x, y, z]; C('fx_smoke', f'sm{k + 1}', c - w / 2, c + w / 2, flesh(.7 + .3 * k, .5, .5), (20 * k, 35 * k, 15 * k), fl(c), noao=True)
if __name__ == '__main__':
    import prop_move as Z; finish(M, Z.cannon)
