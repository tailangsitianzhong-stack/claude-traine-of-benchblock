"""冥魂の枯王の甲冑: 枯王の甲冑を黒曜と白銀の色にし、枯れ枝の先に紫白の火をともし、胸の枝を光る割れ目にしたもの。使い方: python3 build_abyssal_withered_king.py [helmet chestplate leggings boots set ...]"""
from abysskit import *
import build_withered_king as base
fit(base.IR, hx('#0c0916 #1b152c #30274a #565070 #a4a3bc #f0effa')); fit(base.RU, hx('#180a34 #34166a #5222a0 #7c4ad0')); fit(base.BN, hx('#2a2030 #4e4250 #7e7078 #aea09e #d8ccc2 #f6f0ea')); fit(base.RL_, hx('#0e0a18 #1e152e #32254a #483764 #60507e #7e6e9c')); fit(base.DC, OB); fit(base.BR, hx('#140a28 #2a1650 #42247a #5c36a0 #7850c0'))
def eye(q):
    """面頬の奥で燃える目"""
    a, b = (abs(q.x) - 2.4) / 1.5, (q.y - 26.9 - .25 * (abs(q.x) - 2.4)) / .8; r = a * a + b * b; return glow(SOUL, 5.4 - 3.8 * r) if r < 1.25 else (12, 6, 24)
def helmet(M):
    H = 'head'; paintof(M, ['slit'], lambda p: lambda q: eye(q) if q.face == 'north' else p(q)); paintof(M, ['spire'], lambda p: cracked(p, 2.6, .15, 5, .45)); paintof(M, ['back', 'side', 'dome_a'], lambda p: cracked(p, 3.4, .16, 2, .4)); s = len(M.cubes)
    torch(M, H, 'ab_corner', (6.0, 35.2, -6.1), 2.5, 4.0, 3, 2); torch(M, H, 'ab_back', (6.2, 33.0, 6.1), 2.5, 4.0, 7, 2); torch(M, H, 'ab_side', (6.0, 33.0, 0.2), 2.0, 4.0, 11, 1); M.mirror(s)
    torch(M, H, 'ab_spire', (0, 35.9, -6.75), 2.5, 4.0, 15, 2, 45); C = M.C; g = V(0, 30.7, -7.05); C(H, 'ab_gem', g - V(.75, 1.25, .25), g + V(.75, 1.25, .25), hexa(g, 1.5, 2.5, .8, stone(SOUL, 1.5, 2.5)), dens=4)
    for k, (x, y, z, h) in enumerate(((3.0, 33.4, 2.4, 4.0), (-3.4, 33.2, 1.0, 4.5), (.4, 33.8, 3.0, 5.0))): wisp(M, H, f'ab_wisp{k}', (x, y, z), 2.0, h, k)
def chestplate(M):
    B, A = 'body', 'right_arm'; paintof(M, ['tree'], aflame); paintof(M, ['breast'], lambda p: cracked(p, 3.0, .15, 21, .35)); paintof(M, ['torso'], lambda p: cracked(p, 3.0, .18, 4, .6, ('south',))); paintof(M, ['pad_b', 'pad_c', 'vamb', 'tas_*'], lambda p: cracked(p, 2.4, .15, 6, .4)); s = len(M.cubes)
    # 肩: 枯れ枝の先に火、板の縁に白銀の爪
    for k, (p, W, H) in enumerate((((9.6, 30.2, -1.2), 2.5, 4.0), ((12.6, 28.0, -1.2), 2.5, 3.5), ((10.4, 28.8, 2.0), 2.0, 3.5))): torch(M, A, f'ab_ant{k}', p, W, H, 3 * k + 1, 2, 20)
    for k, z in enumerate((-2.4, 0, 2.4)): M.bar(A, f'ab_claw{k}', (10.6, 21.0, z), (12.4, 22.6, z * 1.12), .75, .5, sl(3.4), (0, 0, 1), dens=4); M.bar(A, f'ab_clawt{k}', (12.2, 22.4, z * 1.1), (12.9, 23.8, z * 1.15), .5, .5, lambda q: glow(SOUL, 4.0 + n1(q)), (0, 0, 1), dens=4)
    M.mirror(s); gem(M, B, 'ab_heart', (0, 18.3, -5.35), 3.0, 3.75, 1.3, SVR, SOUL, back=0)
    # 背: 枯れ枝が胸から突き抜けて広がり、付け根に光る割れ目。枝先に人魂
    T = [([(0, 13.8), (.2, 16.0), (0, 18.2), (.3, 20.4)], 1.1, .5), ([(.1, 16.4), (1.6, 17.8), (3.0, 18.2), (4.2, 19.6), (5.4, 20.0), (6.2, 21.6)], .9, .4), ([(0, 17.2), (-1.8, 18.2), (-2.8, 19.6), (-4.4, 20.2), (-5.4, 21.8)], .9, .4), ([(3.0, 18.2), (4.6, 17.6), (5.8, 16.6)], .6, .3), ([(-2.2, 18.8), (-3.8, 18.0), (-5.0, 18.2), (-6.2, 17.0)], .6, .3), ([(.1, 15.4), (1.4, 15.0), (2.6, 13.8)], .6, .3), ([(0, 15.0), (-1.6, 14.4), (-3.0, 14.6)], .6, .3), ([(4.2, 19.6), (4.0, 21.2)], .6, .3), ([(-4.4, 20.2), (-4.0, 21.6)], .6, .3)]
    twigs(M, B, 'ab_tree', (-6.5, 13.5, 4.1), (6.5, 22.0, 4.6), T, base.BN); paintof(M, ['ab_tree'], lambda p: lambda q: (lambda c: c if c is None or math.hypot(q.x, q.y - 17.2) > 2.7 + 1.2 * rnd(q.i // 2, q.j // 2, 5) else glow(SOUL, 5.4 - .95 * math.hypot(q.x, q.y - 17.2)))(p(q)))
    wisp(M, B, 'ab_soul_r', (5.6, 20.6, 5.8), 2.0, 4.5, 1); wisp(M, B, 'ab_soul_l', (-5.6, 15.6, 5.8), 2.0, 4.0, 3)
def leggings(M):
    A = 'right_leg'; paintof(M, ['greave', 'lame_*'], lambda p: cracked(p, 2.4, .16, 31, .45)); paintof(M, ['apron', 'apron_b'], stitch); g = V(2.4, 6.9, -4.62); s = len(M.cubes); M.C(A, 'ab_knee', g - V(.75, 1.0, .25), g + V(.75, 1.0, .25), hexa(g, 1.5, 2.0, .7, stone(SOUL, 1.5, 2.0)), dens=4); torch(M, A, 'ab_root', (5.7, 5.2, -2.3), 2.0, 3.0, 5, 1); M.mirror(s)
    h = V(0, 9.6, -4.28); M.C('body', 'ab_front', h - V(.75, 1.0, .25), h + V(.75, 1.0, .25), hexa(h, 1.5, 2.0, .8, stone(SOUL, 1.5, 2.0)), dens=4)
    for k, (x, y) in enumerate(((2.3, 13.6), (-2.6, 13.4), (-6.0, 13.0))): torch(M, 'body', f'ab_vine{k}', (x, y, -5.05), 1.5, 2.5, 8 + 2 * k, 1)
def boots(M):
    A = 'right_leg'; paintof(M, ['greave', 'sab_*', 'toe'], lambda p: cracked(p, 2.2, .16, 41, .5)); s = len(M.cubes);
    torch(M, A, 'ab_root', (6.4, 5.4, 1.0), 2.0, 3.0, 3, 1, 30); [M.bar(A, f'ab_claw{k}', (1.2 + 1.25 * k, .7, -7.0), (1.2 + 1.25 * k, .5, -8.0), .5, .5, sl(3.8), (0, 1, 0), dens=4) for k in range(3)]; M.mirror(s)
K = extend(base, 'abyssal_withered_king', '冥魂の枯王の甲冑', dict(helmet=helmet, chestplate=chestplate, leggings=leggings, boots=boots), lambda t: {}, {}, base.L)
if __name__ == '__main__': K.main()
