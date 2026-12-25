"""陽光の霧の狩装束: 霧の狩装束に、陽光の飾りを足したもの。使い方: python3 build_sunlit_mist.py [helmet chestplate leggings boots set ...]"""
from sunkit import *
import build_mist as base
def helmet(M):
    H = 'head'; c = V(0, 30.6, 6.9); b = 'halo'; M.bone(b, H, c.tolist())
    # 頭巾の後ろに浮く光輪: 上から左右 115 度まで。大きい光条だけ立体
    F = sunp(7.5, 24, .74, 0, .5, 118); p = lambda q: F(q, c[0], c[1]); p.holes = True; M.C(b, 'su_halo', c - V(7.5, 7.5, .25), c + V(7.5, 7.5, .25), p, dens=4, inflate=0)
    for k, a in enumerate((-90, -60, -30, 0, 30, 60, 90)): d = V(sin(a), cos(a), 0); ray(M, b, f'su_hray_{k}', c + d * 5.0 + V(0, 0, .05 * (k % 2)), d, 3.6 if k % 2 else 4.4, .75, .75)
    # 額の石の後ろの光条と、耳の太陽
    s = len(M.cubes)
    for k, (a, L) in enumerate(((22, 2.6), (48, 2.0))): d = V(sin(a), cos(a), 0); ray(M, H, f'su_brow_{k}', V(0, 30.6, -6.1) + d * 1.7, d, L, .75)
    sun(M, H, 'su_ear', (5.75, 29.0, -2.6), 2.0, (1, 0, 0), rays=12, core=0, r1=.55); M.mirror(s); ray(M, H, 'su_brow_m', (0, 32.4, -6.1), (0, 1, 0), 2.6, 1.0)
def chestplate(M):
    B, A = 'body', 'right_arm'; sun(M, B, 'su_neck', (0, 20.9, -5.3), 3.0, rays=16, core=0, r1=.56, arc=180, arc0=48); sun(M, B, 'su_clasp', (0, 12.4, -4.95), 3.1, rays=16, core=0, r1=.6); g = V(0, 12.4, -5.75); M.put(B, 'su_clasp_g', g - V(.5, .5, .3), g + V(.5, .5, .3), corep, None, (0, 0, 45), g.tolist(), dens=4)
    # マントの大きな太陽の紋 (マントと同じ傾き)
    o = V(0, 22.0, 5.0); R = rot((-7, 0, 0)); c = o + R @ (V(0, 11.6, 5.75) - o); sun(M, 'cape', 'su_cape', c, 4.0, R @ V(0, 0, 1), R @ V(0, 1, 0), rays=16, core=.34, lift=.3); s = len(M.cubes)
    # 肩: 羽の根元の太陽と、羽のあいだの光条
    n = V(sin(12), cos(12), 0); sun(M, A, 'su_padsun', V(6.6, 25.7, 0), 1.9, n, (0, 0, -1), rays=12, core=.42, lift=.3)
    for k, (z, L) in enumerate(((-3.6, 4.2), (-1.0, 5.2), (1.0, 5.2), (3.6, 4.2))): ray(M, A, f'su_pad_{k}', (6.8, 25.35 - .06 * abs(z), z), (1, .05, .1 * z), L, .75, .5, (.1, 1, 0))
    M.mirror(s)
def leggings(M):
    s = len(M.cubes); A = 'right_leg'; X = 2.4
    sun(M, A, 'su_knee', (X, 5.9, -4.0), 2.6, rays=12, core=0, r1=.6); g = V(X, 5.9, -4.95); M.put(A, 'su_knee_g', g - V(.5, .5, .25), g + V(.5, .5, .25), corep, None, (0, 0, 45), g.tolist(), dens=4)
    sun(M, A, 'su_pouch', (7.9, 8.3, -.6), 1.5, (1, 0, 0), rays=8, core=.42, lift=.3); M.mirror(s); sun(M, 'body', 'su_belt', (0, 11.7, -4.15), 1.75, rays=8, core=.42, lift=.3)
def boots(M):
    s = len(M.cubes); A = 'right_leg'; sun(M, A, 'su_ank', (2.45, 3.3, -4.6), 2.1, rays=12, core=0, r1=.6)
    for k, (x, L) in enumerate(((1.3, 1.0), (2.55, 1.5), (3.8, 1.0))): ray(M, A, f'su_toe_{k}', (x, 2.0, -6.7), (0, .75, -.55), L, .75, .5, (0, .6, 1))
    sun(M, 'right_wing', 'su_heel', (5.0, 2.2, 1.7), 2.0, (1, 0, 0), rays=12, core=0, r1=.55); M.mirror(s)
FL = lambda t: dict(halo=(rot((0, 0, 2.5 * wv(t, 1))), V(0, .35 * wv(t, 2), 0), None))
J = dict(helmet=[('halo', 'head', dict(zRot='rad(2.5F * w(s, 1, 0))', y='-.35F * w(s, 2, 0)'))])
K = extend(base, 'sunlit_mist', '陽光の霧の狩装束', dict(helmet=helmet, chestplate=chestplate, leggings=leggings, boots=boots), FL, J)
if __name__ == '__main__': K.main()
