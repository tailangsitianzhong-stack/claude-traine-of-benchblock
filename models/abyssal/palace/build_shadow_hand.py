#!/usr/bin/env python3
"""影の手 shadow_hand: 床の影から突き出る黒い腕と、指を広げた大きな手。指先と割れ目が紫白に光る。動きは grasp だけ。"""
import uuid
from common import *
sys.path[:0] = [f'{TOP}/abyss_palace']
import palace as G; mob.G = G
import pal_move as Z
for P, c in ((G.SB, '#05030a #0b0814 #140e22 #1f1634 #2e224a #413262 #685796'),): P[:] = hx(c)
fit(G.EM, FL, .05, 1.)
M = Model('shadow_hand', 128, 2, G.SH, uvh=64); M.n0 = 0; M.b0 = {}; M.wisps = []; M.ns = uuid.uuid5(uuid.UUID('6f1d3c1e-0000-4000-8000-000000000001'), M.name); C, bone = M.C, M.bone; sb = G.shade; V = Z.V; z0 = 3.5
bone('root', None, (0, 0, 0)); bone('pool', 'root', (0, .3, z0 - 1)); bone('arm', 'root', (0, -8, z0)); bone('hand', 'arm', (0, 8, z0))
# ---- 床の影だまりと、めくれ上がる影の切れはし
def pool(q):
    if not G.flat_(q): return None
    x, z = q.x, q.z - z0 + 1; a = math.atan2(x, z); d = math.hypot(x, z) + 1.3 * math.sin(5 * a) + .7 * math.sin(11 * a + 1); return None if d > 10 else G.em(2.6 + rnd(q.i, q.j)) if 8.6 < d < 9.2 and rnd(int(a * 6), 3) > .4 else G.ramp(G.SB, .4 + 1.6 * (d > 8.6))
C('pool', 'pool', (-11, .05, z0 - 12), (11, .3, z0 + 10), G.cut(pool))
for k, a in enumerate((35, 125, 215, 305)): t = math.radians(a); p = V(6.4 * math.sin(t), 0, z0 - 1 - 6. * math.cos(t)); bone(f'rag_{k + 1}', 'pool', G.fl(p)); C(f'rag_{k + 1}', f'rg{k + 1}', p + [-1.5, 0, -.5], p + [1.5, 4.5, .5], sb(.4), (24, -a + 180, 0), G.fl(p)); G.share(M, 'rag')
# ---- 腕
crk = lambda p, paths, w=.75, face='north': seam_(p, paths, w, face, v=5.4)
back = lambda p, sd: G.burnt(p, .42, 5.5, sd, 4.2, .7)
C('arm', 'arm_1', (-4, -7.5, z0 - 3.5), (4, 1.5, z0 + 3.5), back(sb(.1), 3)); C('arm', 'arm_2', (-3.25, 1, z0 - 2.75), (3.25, 9, z0 + 2.75), crk(back(sb(.4), 5), [[(-1.6, 1), (.2, 3), (-.8, 5), (1.2, 7), (.4, 9)], [(-.8, 5), (-2.6, 6.4)]]))
C('arm', 'cuff', (-3.75, 6.25, z0 - 3.2), (3.75, 7.25, z0 + 3.2), silver(-.2))
# ---- 手のひら
C('hand', 'palm', (-5, 8, z0 - 2.25), (5, 15.5, z0 + 2.25), crk(back(sb(.7), 7), [[(.4, 8), (-1, 10), (.6, 11.6), (-.6, 13.4), (1.4, 15.5)], [(.6, 11.6), (3.2, 12.6), (4.6, 12)], [(-1, 10), (-3.6, 11.6), (-3.8, 13.6)]], .85))
C('hand', 'heel', (-3.75, 7.5, z0 - 3), (3.75, 10, z0 + 2.6), sb(.9)); C('hand', 'knuck', (-5.4, 13.75, z0 - .75), (5.4, 16, z0 + 3), sb(1.3))
nail = lambda q: G.em(3.4 + 2.2 * (1 - (q.j + .5) / q.h if not G.flat_(q) else 1) + (rnd(q.i, q.j, q.n) - .5) * .6)
def finger(n, p, rz_, rx_, w, Ls):
    """3つの節と光る爪。根元が n、先へ n b, n c"""
    b = 'hand'; p = V(*p); r = (rx_, 0, rz_)
    for k, L in enumerate(Ls):
        nm = n + ('', 'b', 'c')[k]; bone(nm, b, G.fl(p), r); v = (w, w - .25, w - .75)[k]; C(nm, nm + '_s', p + [-v / 2, -.5 if k else -1, -v / 2], p + [v / 2, L, v / 2], (lambda Q, P0: P0 if k == 2 else crk(crk(P0, Q, .6, 'south'), Q, .5) if k else crk(P0, Q, .6, 'south'))([[(p[0] - .7, p[1] - .4), (p[0] + .6, p[1] + L * .4), (p[0] - .5, p[1] + L * .75), (p[0] + .3, p[1] + L)]], sb(1. + .2 * k)))
        if k == 2: C(nm, nm + '_n', p + [-.5, L - .3, -.5], p + [.5, L + 2, .5], nail)
        p = p + [0, L - .1, 0]; b = nm; r = ((-9, -12)[min(k, 1)], 0, 0)
for k, (x, a, L) in enumerate(((-4.1, 21, (4, 3.25, 2.25)), (-1.4, 7, (4.5, 3.75, 2.5)), (1.4, -6, (4.25, 3.5, 2.5)), (4.1, -20, (3.5, 2.75, 2)))): finger(f'f{k + 1}', (x, 15.25, z0 + .8), a, 7, 2.5, L)
finger('th', (-4.4, 10.5, z0 - .6), 46, -8, 2.75, (4, 3, 1.75))
s_ = [soulw(M, 'pool', f'p{k}', p, 3) for k, p in enumerate(((7.4, .4, z0 - 4), (-7.6, .4, z0 + 3)))]; soulw(M, 'hand', 'palm', (0, 10.4, z0 - 3.8), 4)
# ---- 握りつぶした瞬間の閃光: 長さの違う先細りの光
bone('fx_crush', 'root', (0, 12.5, z0 - 6.5))
def crush(q):
    if q.face not in ('north', 'south'): return None
    x, y = q.x, q.y - 12.5; r = math.hypot(x, y); a = math.degrees(math.atan2(x, y)) % 360; k = int(a / 40 + .5) % 9; d = abs((a - 40 * k + 180) % 360 - 180); L = 4.6 + 4.6 * rnd(k, 3); w = 1.5 * (1 - r / L)
    return None if r > L or r * math.sin(math.radians(min(d, 90))) > w or d > 40 else G.em(6. - 4.6 * r / L)
C('fx_crush', 'fx_cr', (-10, 2.5, z0 - 6.75), (10, 22.5, z0 - 6.25), G.cut(crush))
def grasp(M):
    """0.00 床の下 / 0.10 - 0.25 指をそろえて突き出し、開く / 0.30 握りつぶす / 0.80 まで握ったまま震える / 1.20 床へ沈む"""
    P = Z.Prop(M); T, num, rx, rz, ease, bump = Z.T, Z.num, Z.rx, Z.rz, Z.ease, Z.bump
    up = T((0, 0), (.09, .2), (.24, 1.), (.3, .96), (.36, 1), (.8, 1), (.9, .94), (1.18, .03), (1.2, 0)); wd = T((0, .5), (.09, .6), (.24, 1), (1.2, 1)); pl = T((0, 0), (.08, .9), (.26, 1.1), (.4, 1), (.85, 1), (1.12, .9), (1.2, 0))
    CU = T((0, 14), (.12, 14), (.235, -16), (.3, 74), (.36, 68), (.8, 70), (1.2, 74)); CB = T((0, 6), (.12, 6), (.235, -10), (.3, 86), (.36, 80), (.8, 82), (1.2, 86)); CC = T((0, 4), (.12, 4), (.235, -4), (.3, 62), (.36, 58), (.8, 60), (1.2, 62)); SP = T((0, .2), (.12, .2), (.235, 1.3), (.3, .35), (1.2, .3)); HX = T((0, 0), (.12, 0), (.235, -10), (.3, 16), (.38, 12), (.8, 13), (1.2, 20)); FZ = {1: 21, 2: 7, 3: -6, 4: -20}
    def f(t, st, o):
        q = ease(.3, .34, t) * (1 - ease(.76, .86, t)); y = max(.001, num(up(t))); w = num(wd(t)) if y > .01 else .001; sq = q * (.5 + .5 * math.sin(2 * math.pi * 6 * (t - .3)))
        st('arm', rx(-num(HX(t)) * .35) @ rz(1.2 * q * math.sin(52 * t)), (0, 0, 0), (w, y, w)); st('hand', rx(-num(HX(t))) @ rz(1.6 * q * math.sin(47 * t + 1))); k = max(.001, num(pl(t))); st('pool', None, (0, 0, 0), (k, k, k))
        for i in range(1, 5): g = 1 + .05 * math.sin(2 * i); st(f'f{i}', rz((num(SP(t)) - 1) * FZ[i]) @ rx(-(num(CU(t)) + 5 * sq) * g)); st(f'f{i}b', rx(-(num(CB(t)) + 4 * sq) * g)); st(f'f{i}c', rx(-(num(CC(t)) + 3 * sq) * g))
        a = ease(.235, .3, t); c = (1 - ease(.12, .235, t)) * (1 - a); st('th', rz(-34 * a - 24 * c) @ rx(-38 * a)); st('thb', rx(-40 * a) @ rz(-34 * a)); st('thc', rx(-28 * a) @ rz(-26 * a))
        if .29 < t < .52: u = (t - .29) / .23; st('fx_crush', rz(40 * u), (0, 0, 0), V(1, 1, 1) * (.4 + .8 * math.sin(math.pi * min(1, .25 + .6 * u))) * (1 - u ** 3))
        for i in range(4): st(f'rag_{i + 1}', rx(-22 * bump(.06, .2, .3, .7, t) + 8 * math.sin(9 * t + 1.7 * i)), (0, 0, 0), (1, max(.001, ease(.03, .2, t) * (1 - ease(.85, 1.15, t)) * (1 + .5 * bump(.1, .22, .28, .5, t))), 1))
    P.clip('grasp', 1.2, f); return P.done()
if __name__ == '__main__': save(M, 'palace', lambda: moves(M, Z, grasp))
