#!/usr/bin/env python3
"""冥魂の灯喰らい abyssal_light_eater: 腹の灯りは喰った魂の紫白の炎。金の仮面は白銀になって割れ、冠の中が燃えあがる。背には喰われた燭台が突き刺さったまま灯り、
闇の衣の裾から喰われた者の手がいくつも浮かぶ。新しい動き grasp。"""
from common import *
M = pal('build_eater'); G = mob.G; C = M.C; SLIM = ('--rest' in sys.argv)
# ---- 裂け目
wrap(M, ['mask_1'], lambda p: seam_(p, [[(-1.4, 57.6), (-2.6, 55.6), (-1.7, 53.6), (-2.5, 51.4), (-1.3, 49.2), (-2.4, 47), (-1.2, 44.4)], [(-1.3, 49.2), (.4, 48), (1.4, 48.4)], [(-2.6, 55.6), (-4.2, 54.6)]], .62, v=5.4, keep=True))
for n, a, b, k, f, w in ((['fore_u_r', 'fore_l_r'], (17, 9.4), (21, 29), 2, 'north', 1.1), (['arm_u_r', 'arm_l_r'], (15.4, 31), (19, 49), 3, 'north', 1.1), (['yoke'], (4, 44), (13, 53.4), 4, 'north', 1.2), (['thigh_r', 'knee_r', 'shin_r'], (4.4, 4), (8.6, 21.6), 5, 'north', 1.05), (['ck_1'], (-6, 11.4), (3, 23), 6, 'south', 1.2), (['ck_2'], (-7, 1), (-5.6, 11.6), 7, 'south', 1.2), (['ck_2'], (6, 1), (3, 11.6), 8, 'south', 1.1), (['cf'], (1.4, 7), (-1, 19.6), 9, 'north', 1.)): rend(M, n, a, b, k, w, f, 3)
# ---- 冠: 内から炎、外へ反る角
soulw(M, 'head', 'crown', (0, 58.6, -17), 12 if 0 else 10)
s = len(M.cubes)
for k, (z, L, o) in enumerate(((-21.4, 5.6, 2.6), (-14, 8., 3.6))): horn(M, 'head', f'ab_cr{k}', [(5.6, 57.6, z), (5.8 + o, 58.6, z), (6.8 + o, 58.6 + L * .55, z + .4), (6. + o, 58.6 + L, z + .8)], 1.5, 1, .5)
mirrored(M, s)
# ---- 肩: 喰われた燭台の腕が突き出て灯る / 前腕の棘
s = len(M.cubes); R_, O_ = (0, 0, -8), (15.5, 49, 0); t = lambda *p: turned(p, R_, O_)
horn(M, 'right_pauldron', 'ab_pd0', [t(19.6, 50, 3), t(24, 52, 3.4), t(26, 57, 3.6), t(25, 62, 3.8)], 2.5, 1.5, .4); horn(M, 'right_pauldron', 'ab_pd1', [t(19.6, 50, -3), t(23.4, 52, -4), t(24, 57.4, -4.6)], 2, 1.5, .4)
for k, (y, L) in enumerate(((15.4, 5), (22.6, 6))): horn(M, 'right_forearm', f'ab_fs{k}', [(22.4, y, 0), (24.6, y + 1, .8), (25.4, y + L, 1.6)], 1.5, 1, .4)
mirrored(M, s)
def stick(k, b, p, d, L, sz):
    """突き刺さった白銀の燭台: 軸、受け皿、炎"""
    p, d = np.array(p, float), np.array(d, float); d /= np.linalg.norm(d); q = p + d * L; G.seg(M, b, f'ab_ks{k}', p, q, 1, 1, silver(.1), (0, 0, 1), .1); r = G.fl(q); C(b, f'ab_kd{k}', q - [1.75, .3, 1.75], q + [1.75, .45, 1.75], silver(.7)); soulw(M, b, f'stick{k}', q + [0, .5, 0], sz)
for k, (p, d, L, sz) in enumerate((((5.6, 63, 4), (.35, 1, .1), 5.5, 6), ((-6, 62, 6), (-.4, 1, .25), 6.5, 6), ((10.6, 57.4, 6), (.8, 1, .3), 5., 4), ((-11, 57, 3), (-.9, 1, -.05), 5., 4))): stick(k, 'chest', p, d, L, sz)
# ---- 腹の灯り: 喰った魂の炎
LB = np.array([0, 32.5, -6.]); soulw(M, 'belly_light', 'belly', LB + [0, -8., -1.4], 9, .8); soulw(M, 'belly_light', 'belly_r', LB + [4, -4.6, .3], 6); soulw(M, 'belly_light', 'belly_l', LB + [-4.2, -1.4, .5], 6)
# ---- 闇の衣の裾に浮かぶ、喰われた者の手
def ghost(v0, v1):
    def f(q):
        u = (q.j + .5) / q.h if not G.flat_(q) else .3; return G.lit(G.ramp(FL, v1 + (v0 - v1) * u + (rnd(q.i, q.j, q.n) - .5) * .7 + (.5 if q.i == 0 else 0)))
    return f
from cathedral import basis
GH = []
def hand(k, b, p, d, n, g=1.):
    """手首が闇に溶けた手: 骨 ab_gh_k (手) と ab_gf_k (指)。d: 指の向き、n: 手の甲の向き"""
    p = np.array(p, float); h = f'ab_gh_{k}'; M.bone(h, b, G.fl(p), euler(basis(np.array(d, float) / np.linalg.norm(d), n))); X = lambda bb, nm, a, z, pt, *r: C(bb, f'{nm}{k}', p + np.array(a) * g, p + np.array(z) * g, pt, *r)
    X(h, 'gw', (-1, -5, -.75), (1, .4, .75), ghost(.2, 2.4)); X(h, 'gp', (-1.75, 0, -.8), (1.75, 3.25, .8), ghost(2., 3.2)); f = f'ab_gf_{k}'; o = p + np.array([0, 3.1, 0]) * g; M.bone(f, h, G.fl(o)); s_ = 1 if k % 2 else -1
    for i, (x, L, a) in enumerate(((-1.3, 3, 14), (0, 3.75, 0), (1.3, 3.25, -13))): q = p + np.array([x, 3., 0]) * g; C(f, f'gf{k}_{i}', q + np.array([-.5, 0, -.5]) * g, q + np.array([.5, L, .5]) * g, ghost(3., 4.8), (0, 0, a), G.fl(q))
    q = p + np.array([1.5 * s_, 1., 0]) * g; C(h, f'gt{k}', q + np.array([-.5, 0, -.5]) * g, q + np.array([.5, 2.75, .5]) * g, ghost(2.6, 4.4), (0, 0, -52 * s_), G.fl(q)); GH.append((h, f, 1.7 * k))
for k, (b, p, d, n, g) in enumerate((('shroud_7', (-11.4, 17.5, 15.6), (-.3, .75, .6), (0, .5, 1), 1.25), ('shroud_7', (-3.6, 15.4, 15.8), (.15, -.35, .95), (0, 1, .4), 1.25), ('shroud_7', (4.6, 18.6, 15.8), (.1, .9, .5), (0, .4, 1), 1.25), ('shroud_7', (11.8, 16.2, 15.6), (.5, .35, .8), (0, .9, .4), 1.25), ('shroud_8', (12.6, 26, 10.6), (.25, -.1, 1), (0, 1, 0), 1.1), ('shroud_9', (-12.6, 27.5, 10.6), (-.2, .6, .85), (0, .8, -.5), 1.1), ('shroud_10', (14.6, 28.6, -9.4), (.2, .15, -1), (0, 1, .2), 1.1), ('shroud_11', (-14.6, 30, -9.4), (-.25, .7, -.75), (0, .7, .6), 1.1))): hand(k + 1, b, p, d, n, g)
import palace_boss as Z
V = Z.V
def more(K, name, L, loop, t, o, v):
    e = Z.env(t, L, loop)
    for h, f, s in GH: o[h] = (K.A.local(h) @ Z.rx(7 * e * Z.sn(t, L, 1, s)) @ Z.rz(9 * e * Z.sn(t, L, 1, s + 1.3)), None, None); o[f] = (Z.rx(-(12 * e + (0 if loop else 0)) * (1 + Z.sn(t, L, 2, s))), None, None)
def grasp(K, out):
    """両腕を高く振り上げ (0.30 - 0.60)、0.80 に肘まで床の影へ突っ込む。2.90 まで床の下をかき回し、3.40 に引き抜いて待機へ"""
    F = mob.caller('eater'); act, poolfx = F['act'], F['poolfx']; T, ease, bump = Z.T, Z.ease, Z.bump; E, h, e_ = 3.40, .80, 2.90; F['act'].jadd = None
    dn = lambda s: ((.06 * s, -1, -.12), (0, -.12, -1)); up = lambda s: ((.2 * s, .9, -.5), (0, .5, .9)); st_ = lambda t: ease(h + .02, h + .3, t) * (1 - ease(e_ - .16, e_, t)); W = 2 * math.pi / 1.05
    PL = dict(py=-13, pz=-4, lean=47, hd=-24, rh=(15, GY, -27), lh=(-15, GY, -27), axe=dn(1), lx=dn(-1), jw=10, sf=30, rg=-6, lg=-6); P = lambda **k: dict(PL, **k)
    def stir(t, o, v):
        w = st_(t); a = Z.ease(h - .06, h + .06, t) * (1 - Z.ease(e_ + .06, e_ + .3, t))
        if a > .01:
            Z.fxset(M, o, 'fx_pool', Z.ry(26 * math.sin(1.3 * t)), V(0, .5, -27), V(1.75 + .05 * math.sin(9 * t), 1, 1.05) * a)
        for i, (t0, L) in enumerate(((h, .4), (e_ + .02, .3))):
            if t0 - .01 < t < t0 + L: u = (t - t0 + .01) / (L + .01); Z.fxset(M, o, 'fx_impact', Z.ry(36 * u), V(0, .5, -27), V(2. + 2. * u, 2. * math.sin(math.pi * min(1, .32 + .6 * u)), 1.2 + 1.6 * u) * (1.25 if i == 0 else .9) * (1 - u ** 3))
    ck = lambda t, p: math.sin(W * (t - h) + p)
    act('grasp', E, {}, {}, (.26, dict(py=-3, pz=2, lean=10, hd=-4, rh=(23, 16, -10), lh=(-23, 16, -10), axe=((.3, -.4, -1), (0, 1, 0)), lx=((-.3, -.4, -1), (0, 1, 0)), jw=0, sf=4, rg=8, lg=8)), (.52, dict(py=1.5, pz=3, lean=-13, hd=7, rh=(22, 78, -10), lh=(-22, 78, -10), axe=up(1), lx=up(-1), jw=26, sf=10, rg=-12, lg=-12)), (.64, dict(py=2, pz=3.5, lean=-16, hd=9, rh=(20, 80, -6), lh=(-20, 80, -6), axe=up(1), lx=up(-1), jw=30, sf=12, rg=-12, lg=-12)), (h, PL, 'hit'), (e_, P(lean=45, hd=-20, rh=(16, GY + 1, -26), lh=(-16, GY + 1, -26))), (3.08, dict(py=-6, pz=0, lean=22, hd=-6, rh=(18, 16, -26), lh=(-18, 16, -26), axe=((.1, -.5, -1), (0, 1, -.5)), lx=((-.1, -.5, -1), (0, 1, -.5)), jw=14, sf=22, rg=24, lg=24)), (3.22, dict(py=-2, pz=0, lean=7, hd=-1, rh=(19.5, 17, -20), lh=(-19.5, 17, -20), jw=8, sf=6, rg=8, lg=8)), more=stir, pu=lambda t: .6 * st_(t) * (.6 + .4 * math.sin(W * (t - h))),
        wob=dict(py=lambda t: Z.jolt(t, h, 1.) + 1.1 * st_(t) * math.sin(2 * W * (t - h)) * .6, roll=lambda t: 4.6 * st_(t) * ck(t, .4), yaw=lambda t: 5.5 * st_(t) * ck(t, 0), hy=lambda t: -9 * st_(t) * ck(t, .5), hr=lambda t: 5 * st_(t) * ck(t, 1.2), rh=lambda t: V(4.5 * ck(t, 0), 1.6 * ck(t, 1.), 6. * ck(t, math.pi / 2)) * st_(t), lh=lambda t: V(4.5 * ck(t, .5), -1.6 * ck(t, 1.), -6. * ck(t, math.pi / 2)) * st_(t)), sr=lambda t: 2. * bump(.1, .3, .7, h, t), sl=lambda t: -2. * bump(.1, .3, .7, h, t))
GY = -12.5
if __name__ == '__main__': save(M, 'palace', lambda: moves(M, Z, 'eater', more, grasp))
