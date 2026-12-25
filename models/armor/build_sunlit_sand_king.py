"""陽光の砂王の装束: 砂王の装束に、陽光の飾りを足したもの。使い方: python3 build_sunlit_sand_king.py [helmet chestplate leggings boots set ...]"""
from sunkit import *
import build_sand_king as base
def helmet(M):
    H = 'head'; C = M.C
    # 額の上: 角に抱かれた太陽の円盤
    sun(M, H, 'su_disc', (0, 34.3, -6.3), 2.75, rays=12, core=.42, lift=.4); C(H, 'su_foot', (-.75, 31.4, -6.6), (.75, 32.6, -5.9), sg(2.6), dens=4); s = len(M.cubes)
    for k, (p, q, w) in enumerate((((1.0, 31.2, -6.2), (3.0, 32.2, -6.2), 1.0), ((2.9, 31.9, -6.2), (3.7, 34.2, -6.2), .75), ((3.65, 33.9, -6.2), (3.1, 36.3, -6.2), .5))): M.bar(H, f'su_horn_{k}', p, q, w, .75, sg(3.3) if k < 2 else raypaint, Z, None, ext=.1, dens=4)
    # 帯の上に並ぶ光条と、耳の太陽
    for k, (x, L) in enumerate(((4.4, 1.6), (5.4, 1.1))): ray(M, H, f'su_ray_{k}', (x, 30.4, -5.75), (.12 + .12 * k, 1, 0), L, .75)
    sun(M, H, 'su_ear', (6.35, 29.6, -.6), 1.75, (1, 0, 0), rays=8, core=.42, lift=.3); M.mirror(s)
    M.bone('sun_motes', H, (0, 31, 0)); motes(M, 'sun_motes', 'su_mote', ((6.6, 34.0, -3.4), (-5.6, 35.4, -4.6), (-7.4, 31.6, 3.4), (5.0, 35.6, 4.6)), SL_)
def chestplate(M):
    B, A = 'body', 'right_arm'; sun(M, B, 'su_heart', (0, 17.6, -4.95), 2.5, rays=12, core=.4, lift=.4); sun(M, B, 'su_back', (0, 18.4, 4.75), 3.0, (0, 0, 1), rays=12, core=.36, lift=.35); s = len(M.cubes)
    # 肩: 縁から立ち上がる光条と、板の上の太陽
    for k, (z, L) in enumerate(((-3.1, 1.4), (-1.6, 1.8), (0, 2.1), (1.6, 1.8), (3.1, 1.4))): ray(M, A, f'su_pad_{k}', (6.1, 25.6, z), (.45, 1, .16 * z), L, .75, .5, (1, -.3, 0))
    n = V(sin(50), cos(50), 0); sun(M, A, 'su_padsun', V(9.4, 21.7, 0) + n * 1.6, 2.1, n, (-cos(50), sin(50), 0), rays=8, core=.42, lift=.25); M.mirror(s)
    # 前垂れの紋
    sun(M, 'tabard', 'su_tab', (0, 7.4, -5.05), 1.5, rays=8, core=.4, lift=.25)
def leggings(M):
    s = len(M.cubes); A = 'right_leg'; X = 2.4
    sun(M, A, 'su_knee', (X, 5.9, -4.0), 2.6, rays=12, core=0, r1=.6); g = V(X, 5.9, -4.95); M.put(A, 'su_knee_g', g - V(.5, .5, .25), g + V(.5, .5, .25), corep, None, (0, 0, 45), g.tolist(), dens=4); M.mirror(s)
    sun(M, 'body', 'su_belt', (0, 11.6, -4.1), 1.75, rays=8, core=.42, lift=.3); sun(M, 'body', 'su_backb', (0, 11.6, 4.0), 1.75, (0, 0, 1), rays=8, core=.42, lift=.3)
def boots(M):
    s = len(M.cubes); A = 'right_leg'; sun(M, A, 'su_cuff', (2.8, 4.5, -3.95), 1.9, rays=12, core=0, r1=.55)
    for k, (x, L) in enumerate(((1.3, 1.0), (2.55, 1.5), (3.8, 1.0))): ray(M, A, f'su_toe_{k}', (x, 2.0, -6.7), (0, .75, -.55), L, .75, .5, (0, .6, 1))
    sun(M, 'right_wing', 'su_heel', (5.0, 2.2, 1.7), 2.0, (1, 0, 0), rays=12, core=0, r1=.55); M.mirror(s)
FL = lambda t: dict(sun_motes=(rot((0, 360 * t / 6, 0)), V(0, .4 * wv(t, 2), 0), None))
J = dict(helmet=[('sun_motes', 'head', dict(yRot='-rad(60 * s)', y='-.4F * w(s, 2, 0)'))])
K = extend(base, 'sunlit_sand_king', '陽光の砂王の装束', dict(helmet=helmet, chestplate=chestplate, leggings=leggings, boots=boots), FL, J)
if __name__ == '__main__': K.main()
