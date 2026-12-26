#!/usr/bin/env python3
"""冥魂の巨王の頭 abyssal_gaoler_head: 仮面の左半分が大きく割れて穴があき、奥で燃える魂が見える。冠の内から大きな炎、外へ反る白銀の角。こめかみの鎖の枷に人魂。新しい動き lattice。"""
from common import *
M = gaol('build_head'); G = mob.G; C = M.C; M.uvh = 440
# ---- 仮面の割れ目: 額の左に穴、右の頬にも走る
CK = [[(-25, 61), (-18, 58), (-21, 54), (-13.5, 50.5), (-17, 46.5), (-11, 43), (-14, 39)], [(-24, 40), (-19, 34), (-25, 29.5), (-21, 25.5), (-26, 21), (-20, 16.5), (-22, 13), (-14, 9), (-16, 4), (-10, 0)], [(-21, 25.5), (-14, 26.5), (-9, 23), (-10, 18.5), (-5, 14.5)], [(-14, 26.5), (-11, 31)]]
wrap(M, ['m_fore_l', 'sh_1'], lambda p: seam_(p, CK, 2.6, hole=.5)); wrap(M, ['cr_band', 'brow_l', 'brow_b_l', 'cheek_l', 'cheek_p_l', 'ckb_l', 'm_out_l', 'm_chk_l', 'm_chk2_l', 'sh_2', 'lip_l', 'jaw_f', 'port_1', 'port_2', 'cr_ks_l'], lambda p: seam_(p, CK, 2.4, v=5.5))
wrap(M, ['m_fore_r'], lambda p: seam_(p, [[(17, 51), (15, 47.5), (19.5, 45), (18, 41)], [(19.5, 45), (26, 46.6)]], 1.1)); wrap(M, ['m_chk_r'], lambda p: seam_(p, [[(12.5, 29.5), (14.5, 25), (10.5, 20.5), (12.5, 14)]], 1.4))
split(M, ['cheek_p_r'], (24, 20), 6, 7, 4, w=.5); split(M, ['temple_r'], (-7, 33), 8, 12, 5, w=.6, faces=('east',)); split(M, ['hood_b'], (2, 30), 10, 21, 6, w=.8, faces=('south',)); split(M, ['jaw_f'], (11, 3.5), 5, 7, 7, w=.45); split(M, ['pd_r'], (38, -4), 8, 9, 8, w=.5); split(M, ['pd_r'], (10, -4), 8, 13, 9, w=.6, faces=('east',)); split(M, ['stock_f'], (18, -5.5), 6, 8, 10, w=.45); split(M, ['cr_band'], (0, 55), 8, 13, 11, w=.45, faces=('east', 'west', 'south'))
gleam(M, ['cr_key', 'cg_r', 'cgs_r', 'pd_gem_r'])
SH_ = []
for k, (x, y, z, w, h, r) in enumerate(((-15, 46.5, -31.5, 5, 4, (10, 14, 26)), (-22, 41.8, -30.5, 3.5, 4.5, (-12, 10, -20)), (-8.5, 38, -34, 3, 3, (12, -16, 38)), (-31.5, 48.5, -26, 4, 3.5, (0, 24, 16)), (-15.5, 23.6, -31, 3.5, 4, (14, 10, -28)), (-31.5, 30, -30, 3, 4, (-8, 26, 20)))):
    b = f'ab_shard_{k + 1}'; SH_.append(b); M.bone(b, 'head', (x, y, z)); C(b, b + '_p', (x - w / 2, y - h / 2, z - .75), (x + w / 2, y + h / 2, z + .75), lambda q: G.lit(G.ramp(FL, 4.2)) if q.face not in ('north', 'south') and (q.i + 2 * q.j) % 5 else G.irn(.7)(q), r, (x, y, z))
soulw(M, 'head', 'mask', (-19, 43, -33), 9); soulw(M, 'head', 'mask_b', (-24, 25, -35), 7); soulw(M, 'head', 'mask_c', (-13, 9, -33.5), 5)
# ---- 冠: 外へ反る長い角と、中で燃える炎
for g in (1, -1):
    for k, (x, z, L, o) in enumerate(((9, -30.6, 15, 3), (20.5, -30, 18, 7), (32.6, -17.5, 19, 9), (32.6, 1, 17, 9), (32.6, 17, 19, 9))): horn(M, 'crown', f'ab_cr{k}{"rl"[g < 0]}', [(x * g, 57, z), ((x + o * .7) * g, 57 + L * .45, z * 1.06), ((x + o) * g, 57 + L * .82, z * 1.07), ((x + o * .9) * g, 57 + L * 1.12, z * 1.04)], 4, 2, .3)
soulw(M, 'crown', 'cr_a', (0, 65.2, -2), 15); soulw(M, 'crown', 'cr_b', (15, 64, -8), 11); soulw(M, 'crown', 'cr_c', (-15, 64, 6), 12)
# ---- 肩: 角と炎
R_, O_ = (0, 0, -8), (30, 6, 10); t_ = lambda *p: turned(p, R_, O_); s = len(M.cubes)
for k, (z, L) in enumerate(((3, 0), (18, 4))): horn(M, 'shoulders', f'ab_pd{k}', [t_(45.5, 0, z), t_(52, 4 + L * .3, z), t_(54.5, 12 + L * .7, z), t_(52, 20 + L, z)], 4, 2, .3)
soulw(M, 'shoulders', 'pd', t_(38, 20, 10.5), 9); mirrored(M, s)
for n, g in (('right', 1), ('left', -1)): soulw(M, f'chain_{n}', f'ch_{n}', (39.5 * g, -.6, -9), 6, .7)
import gaol_giant as Z
V = Z.V
def more(P, name, L, loop, t, o, st):
    e = Z.env(t, L, loop); g = dict(roar=lambda t: Z.bump(.78, .86, 1.35, 1.8, t), emerge=lambda t: Z.bump(.56, .66, .9, 1.4, t), hurt=lambda t: .7 * Z.bump(0, .08, .2, .48, t), lattice=lambda t: Z.bump(1.58, 1.66, 1.95, 2.3, t) + 1.25 * Z.bump(2.78, 2.86, 3.1, 3.5, t)).get(name, lambda t: 0)(t); k = 1 - Z.ease(1.1, 1.6, t) if name == 'death' else 1
    for i, b in enumerate(SH_): s = 1.7 * i; d = V((-.3, -.9, .5, -1, .2, -1)[i], (.6, .2, .1, .7, -.4, -.3)[i], -1.) * 4.2 * g; st(b, Z.rz(7 * e * Z.sn(t, L, 1, s) + 18 * g * (-1) ** i) @ Z.ry(10 * e * Z.sn(t, L, 1, s + 1)), d + e * V(0, .8 * Z.sn(t, L, 1, s), -.6 * Z.sn(t, L, 1, s + 2)) + V(0, -30 * (1 - k), 0), k)
def lattice(P, out):
    """歯を食いしばって震え、1.60 と 2.80 に吠える"""
    f = P.fs['roar']; pose = dict(zip(f.__code__.co_freevars, (c.cell_contents for c in f.__closure__)))['pose']; Tn, bump, ease = Z.Tn, Z.bump, Z.ease; E, h1, h2 = 3.60, 1.60, 2.80
    hp = Tn((0, 0), (.4, -6), (1.3, -9), (1.5, -14), (h1 + .06, 13, 'hit'), (1.95, 11), (2.2, -4), (2.6, -9), (2.72, -15), (h2 + .06, 17, 'hit'), (3.15, 14), (3.45, 2), (E, 0)); z = Tn((0, 0), (.5, 4), (1.35, 6), (1.5, 9), (h1 + .06, -7, 'hit'), (1.95, -5), (2.3, 4), (2.72, 10), (h2 + .06, -10, 'hit'), (3.15, -7), (3.45, 0), (E, 0)); jw = Tn((0, 0), (.3, -3), (1.52, -3.4), (h1 + .06, 34, 'hit'), (1.95, 28), (2.2, -2), (2.4, -3.2), (2.74, -3.4), (h2 + .06, 42, 'hit'), (3.15, 36), (3.45, 4), (E, 0)); sw = Tn((0, 0), (1.5, 8), (1.68, -28), (1.95, 16), (2.2, -8), (2.7, 10), (2.9, -32), (3.15, 18), (3.35, -7), (E, 0))
    def f_(t, st, o):
        c = bump(.25, .8, 1.5, 1.58, t) + bump(2.15, 2.4, 2.72, 2.78, t); r1, r2 = bump(1.58, 1.66, 1.92, 2.15, t), bump(2.78, 2.86, 3.1, 3.42, t); r = r1 + r2; w = math.sin(62 * t) * r; k = .5 + .5 * ease(.3, 1.5, t); q = c * k
        pose(st, o, t, hp(t) + .7 * w + .5 * q * math.sin(55 * t), .9 * q * math.sin(48 * t), .8 * math.sin(47 * t) * r + .8 * q * math.sin(41 * t + 1), (.25 * q * math.sin(60 * t), -2.2 * c + 1.2 * r, 0), (0, 0, z(t)), (.2 * q * math.sin(52 * t + 2), 2. * r - 1. * c, 0), jw(t) + 1.6 * w, eye=1 - .45 * c + .4 * r, brow=11 * c + 13 * r, sway=sw(t), gap=.5 * r + .12 * q * (1 + math.sin(50 * t)), soul=1 + .14 * r + .08 * q)
        for h, a in ((h1, r1), (h2, r2)):
            if a > 0: b = ease(h, h + .4, t); st('fx_breath', Z.rx(-3), (0, -2, -15 - 7 * b), V(3.4, 3., 3.2 + 1.6 * b + .25 * math.sin(50 * t)) * a * (1 if h == h1 else 1.15))
        for n in ('right', 'left'): st(f'fx_flare_{n}', None, (0, 1.5, -5), V(1.6, 2.4 + .3 * math.sin(41 * t), 1.2) * r)
    P.clip('lattice', E, f_)
if __name__ == '__main__': save(M, 'gaol', lambda: moves(M, Z, 'head', more, lattice))
