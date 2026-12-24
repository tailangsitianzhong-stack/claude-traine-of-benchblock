"""緑王の防具4点と、全部着せた見本。使い方: python3 build_verdant_king.py [helmet chestplate leggings boots set ...]"""
from armorkit import *
sin = lambda d: math.sin(math.radians(d)); cos = lambda d: math.cos(math.radians(d)); V = lambda *a: np.array(a, float)
polar = lambda a, r, y=0., rz=None: V(sin(a) * r, y, -cos(a) * (r if rz is None else rz))

def helmet(M):
    H = 'head'; C = M.C; s = len(M.cubes)
    # 壁 (右半分を作って写す)
    C(H, 'wall_side', (4.55, 24.6, -2.6), (5.55, 30.2, 3.6), block(1.8, 'west', crack=.7)); M.put(H, 'wall_corner', V(4.6, 27.2, 4.3) - V(1.5, 3, .5), V(4.6, 27.2, 4.3) + V(1.5, 3, .5), block(1.6, 'north'), None, (0, -45, 0), (4.6, 27.2, 4.3))
    C(H, 'pillar', (3.0, 23.6, -6.0), (4.5, 28.6, -4.7), crys(2.4, .1)); M.put(H, 'post', V(4.75, 27, -4.3) - V(.8, 3.2, .8), V(4.75, 27, -4.3) + V(.8, 3.2, .8), block(2.1), None, (0, 45, 0), (4.75, 27, -4.3)); C(H, 'step', (2.2, 27.2, -5.6), (3.2, 28.8, -4.7), block(2.0))
    for k, (a, h, w) in enumerate(((22, 2.0, 1.0), (40, 3.4, 1.25), (66, 1.6, 1.25), (112, 2.6, 1.25), (136, 4.2, 1.5), (160, 2.2, 1.25))): p = polar(a, 5.0 if a < 60 or a > 120 else 5.1, 29.6, 5.0); M.crystal(H, f'rim_{k}', p, (sin(a) * .12, 1, -cos(a) * .12), h + 1.4, w, roll=20 * k)
    # こめかみの金の八角枠と角
    for k in range(6): a = 60 * k; p, q = V(6.1, 28.3 + 2.3 * cos(a), 2.3 * sin(a) + .3), V(6.1, 28.3 + 2.3 * cos(a + 60), 2.3 * sin(a + 60) + .3); M.bar(H, f'temple_{k}', p, q, .75, 1.3, gold, None, 'tp', ext=.2)
    HP = [V(5.2, 28.0, .3), V(8.0, 28.7, .5), V(9.7, 31.2, .6), V(10.2, 34.8, .5), V(9.4, 38.2, .2), V(8.2, 40.8, -.1)]; WD = (2.5, 3.0, 2.75, 2.25, 1.5)
    for k, (p, q, w) in enumerate(zip(HP, HP[1:], WD)): M.bar(H, f'horn_{k}', p, q, w, w, crys(2.0 + .28 * k, .12 * k), (.75, 0, 1), None, ext=.12)
    M.bar(H, 'horn_5', HP[-1], HP[-1] + V(-.65, 1.5, -.1), 1.0, 1.0, crys(3.4, .4), (.75, 0, 1), ext=.2); M.bar(H, 'horn_t', HP[-1] + V(-.6, 1.4, -.1), HP[-1] + V(-1.25, 2.9, -.15), .5, .5, crys(3.8, .5), (.75, 0, 1))
    hx = [V(6.9, 27.0, -1.4), V(8.9, 28.0, -2.0), V(10.9, 29.8, -1.5), V(12.1, 32.0, .5), V(10.8, 33.6, 2.3), V(8.6, 34.8, 1.6), V(8.3, 36.2, -.8), V(9.8, 37.4, -1.4)]
    M.vine(H, 'hornvine', hx, .75, 12, leaves=((2, (.5, .2, -1)), (4, (1, .3, -.4)), (6, (1, .6, .5)), (9, (-1, .5, -.2)), (11, (.4, 1, -.8)))); M.vine(H, 'hornvine2', [V(8.4, 27.8, -1.7), V(8.9, 26.0, -1.6), V(8.4, 24.4, -1.2)], .5, 3, leaves=((2, (1, -.6, -.3)), (3, (-.3, -1, 0))))
    # 下のとげの半輪と、垂れる金の根
    M.ring(H, 'halfring', (0, 26.0, .2), 6.5, 6.5, .9, .8, 5, arc=(62, 150), thorns=(72, 100, 128, 146), key='rg1', tl=1.6)
    for k, (a, L, dx) in enumerate(((84, 2.4, .4), (122, 3.2, -.4), (143, 3.8, .5))): p = polar(a, 6.4, 25.8); M.vine(H, f'root_{k}', [p, p + V(dx, -L * .5, .5), p + V(-dx * .6, -L, .3)], .75, 3, root, .5, key='rt', leaves=((3, (dx, -1, .4)),) if k != 1 else ())
    M.leaf(H, 'lf_a', polar(74, 6.8, 26.3), (1, .3, -.8), 2.4); M.leaf(H, 'lf_b', polar(118, 6.9, 26.4), (1, .5, .6), 2.0)
    M.mirror(s); 
    # まん中の物
    C(H, 'wall_back', (-4.0, 24.4, 4.7), (4.0, 30.3, 5.7), block(1.7, 'north', crack=.9)); C(H, 'brow', (-3.4, 28.4, -5.6), (3.4, 30.2, -4.6), block(2.0, 'south', moss=.5)); C(H, 'cap', (-4.55, 31.0, -4.55), (4.55, 32.6, 4.55), block(.9)); C(H, 'cap2', (-3.0, 32.5, -3.0), (3.0, 33.1, 3.0), core)
    M.ring(H, 'band', (0, 30.1, 0), 5.9, 5.9, 1.3, .7, 12, arc=(-15, 345), thorns=(28, 55, 90, 125, 152, 180, 208, 235, 270, 305, 332), tl=1.2, key='rg0')
    M.diamond(H, 'front', (0, 31.0, -6.7), 3.5, (0, 0, -1), .6, 1.1); [M.bar(H, f'front_up{k}', (0, y0, -6.65), (0, y1, -6.6), w, .8, gold, (0, 0, -1)) for k, (y0, y1, w) in enumerate(((32, 33.6, 1.5), (33.2, 35.0, 2.25), (34.8, 36.0, 1.5), (35.8, 37.2, .75)))]; M.crystal(H, 'front_drop', (0, 29.6, -6.0), (0, -1, -.05), 2.6, 1.5, sink=.2)
    M.diamond(H, 'rear', (0, 30.2, 6.6), 2.6, (0, 0, 1), .55, .9); M.crystal(H, 'rear_drop', (0, 29, 6.0), (0, -1, .06), 3.8, 1.5)
    for k, (x, y, w) in enumerate(((-2.0, 25.6, .75), (1.7, 26.5, 1.0), (.4, 24.6, .75))): M.shard(H, f'chip_{k}', (x, y, -6.1), w, w * 2.2, ((-.3, 1, 0), (.4, 1, 0), (-.2, 1, .1))[k])
    [M.mossy(H, f'moss_{k}', p, w, l) for k, (p, w, l) in enumerate((((3.7, 29.7, -6.3), 1.5, 2.5), ((-3.0, 31.0, -6.3), 2.0, 2.0), ((-5.7, 30.4, 2.5), 1.0, 3.0), ((2.6, 31.1, 6.3), 2.0, 3.0)))]
    M.vine(H, 'browvine', [V(-5.6, 30.4, -4.4), V(-3.6, 29.2, -6.2), V(-1.9, 28.6, -6.3), V(-3.3, 27.2, -6.2)], .5, 6, leaves=((6, (.3, -1, -.3)),))
    # 浮くとげの輪・光る宝石・冠
    M.bone('halo', H, (0, 35.6, 0)); M.ring('halo', 'halo', (0, 35.6, 0), 4.9, 4.9, .8, .7, 12, thorns=(20, 65, 110, 160, 205, 250, 295, 340), tl=1.6, key='rg2', wob=.12); M.bone('halo_gem', H, (0, 36, 0)); M.shard('halo_gem', 'halo_gem', (0, 36, 0), 2.6, 4.2, paint=core, roll=45, key='hg')
    for k, a in enumerate((40, 190, 285)): p = polar(a, 4.9, 35.5); M.leaf('halo', f'halo_lf{k}', p, (sin(a), .4, -cos(a)), 2.2); M.mossy('halo', f'halo_ms{k}', p + V(0, .55, 0), 1.0, 2.5, 1.0)
    M.bone('crown', H, (0, 39.4, 0)); K = 'crown'; M.ring(K, 'crown', (0, 39.4, 0), 4.5, 4.5, 1.25, .75, 8, arc=(-22.5, 337.5), key='rg3')
    for k in range(8):
        a = 45 * k; o = polar(a, 1); p = polar(a, 4.75, 39.6)
        if k % 2 == 0: M.diamond(K, f'cr_{k}', p + V(0, .1, 0), 2.1, o, .45, .8); [M.bar(K, f'cr_{k}u{i}', p + V(0, y0, 0) + o * y0 * .08, p + V(0, y1, 0) + o * y1 * .08, w, .6, gold, o, f'cu{i}') for i, (y0, y1, w) in enumerate(((.8, 1.8, 1.75), (1.5, 3.2, 2.5), (3.0, 4.1, 1.75), (3.9, 5.1, .75)))]
        else: [M.bar(K, f'cr_{k}u{i}', p + V(0, y0, 0) + o * y0 * .08, p + V(0, y1, 0) + o * y1 * .08, w, .6, gold, o, f'cu{i}') for i, (y0, y1, w) in enumerate(((0, 1.0, 1.25), (.7, 1.9, 2.0), (1.7, 2.5, 1.25), (2.3, 3.3, .5)))]; M.shard(K, f'cr_{k}g', p + o * .4 + V(0, .1, 0), .75, 1.5, key='cg')
    M.vine(K, 'crownvine', [polar(a, 4.75 + .5 * (i % 2), 39.5 + (1.0, -.3, .9, .0, 1.3, .4)[i]) for i, a in enumerate((130, 160, 190, 220, 255, 290))], .5, 10, leaves=((0, (.6, 1, .6)), (4, (.2, .8, 1)), (10, (-1, 1, -.2)))); M.vine(K, 'crowndrop', [polar(300, 4.9, 39.4), polar(305, 5.2, 37.8), polar(298, 5.1, 36.8)], .5, 3)
    M.bone('crown_gem', H, (0, 45.4, 0)); M.shard('crown_gem', 'crown_gem', (0, 45.4, 0), 1.75, 4.2, roll=45, key='kg')

def chestplate(M):
    B = 'body'; C = M.C; s = len(M.cubes); z0 = -3.7
    # 右半分: 前の八角のわく、背中の板、襟
    for k, (a, w, r) in enumerate(((22, 2.6, 4.1), (67, 2.2, 3.9), (112, 2.3, 3.9), (158, 2.8, 4.1))): p, q = V(sin(a - 24) * r, 18.3 + cos(a - 24) * r * 1.12, z0), V(sin(a + 24) * r, 18.3 + cos(a + 24) * r * 1.12, z0 + .15); M.bar(B, f'frame_{k}', p, q, 1.75, w, block(2.2 - .15 * k, crack=.3), (0, 0, -1), None, ext=.2)
    C(B, 'flank', (3.7, 13.2, -2.7), (4.75, 23.6, 2.7), block(1.6, 'west')); C(B, 'back', (.2, 12.9, 2.5), (4.5, 23.4, 3.6), block(1.8, 'north', crack=.6)); M.crystal(B, 'collar_f', (3.0, 22.6, -3.1), (.12, 1, -.1), 3.3, 1.75, sink=.3); M.crystal(B, 'collar_b', (3.3, 22.4, 3.3), (.2, 1, .3), 4.4, 2.0); M.crystal(B, 'collar_c', (1.4, 22.6, 3.7), (.05, 1, .2), 3.4, 1.75, roll=30)
    # 金のとげの襟
    P = M.path([V(3.6, 25.6, .6), V(3.7, 25.2, -2.4), V(3.0, 23.4, -4.5), V(2.2, 22.2, -5.1), V(1.9, 21.5, -5.3)], 6)
    for k, (p, q) in enumerate(zip(P, P[1:])): M.bar(B, f'neck_{k}', p, q, .95, .95, gold, None, 'nk', ext=.2)
    M.thorn(B, 'neck_end', P[-1], V(-.45, -1, -.1), 1.7, .75); [M.thorn(B, f'neck_th{k}', P[i], d, L) for k, (i, d, L) in enumerate(((1, (.5, 1, -.2), 2.0), (2, (1, .5, -.4), 1.6), (3, (-.8, .3, -.8), 1.5), (4, (1, .2, -.4), 1.6), (5, (-.9, -.1, -.5), 1.2)))]
    # 胸の宝石へ向くとげ
    for k, (a, r) in enumerate(((55, 4.7), (92, 4.9), (128, 4.8), (160, 5.0))): p = V(sin(a) * r, 18.3 + cos(a) * r, -5.1); M.thorn(B, f'point_{k}', p, V(-sin(a), -cos(a), -.12), (2.1, 2.7, 2.1, 2.3)[k], 1.0)
    # 腰
    C(B, 'belt', (.6, 12.3, -3.9), (4.5, 14.0, -2.6), block(1.9, 'south', moss=.4)); C(B, 'belt_b', (.6, 12.3, 2.9), (4.5, 14.0, 4.1), block(1.7, 'north')); M.ring(B, 'hipring', (0, 13.4, 0), 5.0, 5.6, .85, .75, 3, arc=(22, 62), thorns=(30, 46, 60), key='rg1', tl=1.5); M.ring(B, 'hipring_b', (0, 13.4, 0), 5.0, 5.9, .85, .75, 3, arc=(120, 162), thorns=(126, 142, 158), key='rg1', tl=1.5)
    M.crystal(B, 'hip_c', (4.3, 12.6, -2.8), (.6, -1, -.2), 5.4, 2.25, sink=.4, roll=45); M.crystal(B, 'hip_d', (4.2, 12.4, 3.4), (.5, -1, .3), 4.8, 2.0, sink=.4, roll=20)
    M.vine(B, 'hipvine', [V(4.2, 12.2, -4.2), V(6.6, 11.0, -4.5), V(5.4, 9.6, -4.7)], .5, 4, leaves=((2, (1, .4, -.4)), (4, (.8, -.7, 0))))
    for k, (x, z, L, p) in enumerate(((1.0, -4.0, 4.4, shine), (2.5, -4.1, 3.6, root), (1.4, 4.2, 4.6, shine), (3.0, 4.3, 3.8, root))): b = V(x, 12.6, z); t = (.5, -.45)[k % 2]; M.vine(B, f'root_{k}', [b, b + V(t, -L * .35, -.3 if z < 0 else .3), b + V(-t * .5, -L * .7, 0), b + V(t, -L, .1)], .75, 4, p, .6, key='rs' if p is shine else 'rt', leaves=((2, (1, -.3, 0)), (4, (-.4, -1, 0))) if k % 2 else ()); M.vine(B, f'fork_{k}', [b + V(t * .2, -L * .5, 0), b + V(t * 2.2, -L * .78, 0)], .5, 2, p, 1, key='rs' if p is shine else 'rt') if k % 2 == 0 else None
    M.vine(B, 'sidevine', [V(3.8, 21.5, -4.2), V(4.9, 19.5, -4.6), V(4.1, 17.4, -5.2), V(4.8, 15.4, -4.8), V(3.4, 13.8, -5.0)], .75, 6, leaves=((2, (1, .3, -.6)), (4, (1, -.4, -.5)))); M.vine(B, 'backvine', [V(4.2, 23.4, 4.0), V(2.6, 21, 4.4), V(3.8, 18.4, 4.3), V(1.6, 16.2, 4.3), V(2.8, 13.6, 4.5)], .75, 6, leaves=((1, (1, .6, .5)), (4, (-1, .2, .6))))
    # 腕
    A = 'right_arm'; C(A, 'under', (4, 12, -2), (8, 24, 2), under(), inflate=.27); C(A, 'cap', (4.3, 21.0, -2.8), (8.9, 25.0, 2.8), block(1.9, crack=.5)); C(A, 'cap_low', (5.4, 19.4, -2.6), (8.8, 21.1, 2.6), block(1.4))
    F = lambda a: V(6.7 + 3.3 * sin(a), 22.5 + 3.3 * cos(a), -3.4 + .1 * abs(cos(a)))                                                # 前の金の八角わく (内側は開いている)
    for k in range(6): a = -22 + 45 * k; M.bar(A, f'oct_{k}', F(a), F(a + 45), 1.15, 1.5, gold, (0, 0, -1), 'oc', ext=.25); q = [F(a) * [1, 1, -1], F(a + 45) * [1, 1, -1]]; M.bar(A, f'octb_{k}', *q, 1.15, 1.5, gold, (0, 0, 1), 'oc', ext=.25)
    for z, n in ((-4.0, 'f'), (4.0, 'b')): M.put(A, 'sq_' + n, V(5.4, 19.6, z) - V(1.05, 1.05, .5), V(5.4, 19.6, z) + V(1.05, 1.05, .5), gold, 'sq', (0, 0, 14), (5.4, 19.6, z)); zz = z * 1.09; M.put(A, 'sqg_' + n, V(5.4, 19.6, zz) - V(.6, .6, .5), V(5.4, 19.6, zz) + V(.6, .6, .5), gemp, 'sqg', (0, 0, 14), (5.4, 19.6, zz))
    for k, (p, d, L, w) in enumerate((((7.6, 23.8, -1.6), (.75, 1, -.5), 6.0, 2.0), ((8.4, 22.6, -.6), (1, .45, -.35), 6.5, 2.0), ((8.4, 21.4, 1.0), (1, .05, .3), 6.2, 1.75), ((8.2, 20.4, -1.0), (.8, -.6, -.35), 4.6, 1.75), ((7.4, 24.2, 1.4), (.6, 1, .35), 5.4, 1.75), ((8.6, 22.2, 1.9), (.9, .5, .75), 5.0, 1.5))): M.crystal(A, f'sp_{k}', p, d, L, w, roll=25 * k)
    M.vine(A, 'armvine', [V(5.6, 24.9, -3.2), V(7.2, 23.6, -4.6), V(8.0, 21.4, -4.4), V(7.2, 19.6, -4.4), V(8.6, 18.2, -3.2)], .75, 6, leaves=((6, (.6, -1, -.3)), (4, (1, .3, -.8))))
    M.ring(A, 'wrist', (6.3, 18.0, 0), 3.5, 3.5, .85, .75, 7, arc=(-35, 215), thorns=(0, 45, 90, 135, 180), key='rg1', tl=1.2, tilt=(0, 0, -10)); C(A, 'glove', (4, 12, -2), (8, 16, 2), block(1.7, crack=.3), inflate=.6)
    for k, (a, h, w, y) in enumerate(((20, 4.6, 1.5, 12.0), (52, 6.2, 1.75, 11.6), (90, 5.2, 2.0, 11.4), (128, 6.6, 1.75, 11.8), (160, 4.4, 1.5, 12.2))): p = V(6.1, y, 0) + polar(a, 2.7); M.crystal(A, f'hand_{k}', p, V(sin(a) * .22, 1, -cos(a) * .22), h, w, sink=.6, roll=30 * k)
    M.crystal(A, 'hand_low', (7.0, 13.2, 0), (.25, -1, 0), 3.4, 1.75); M.ring(A, 'handvine', (6.4, 14.4, 0), 3.7, 3.7, .75, .6, 5, wood, (-25, 205), key='hv', wob=.45); p = V(8.8, 13.8, -2.0); M.vine(A, 'handdrop', [p, p + V(.5, -2, -.3), p + V(0, -3.8, 0)], .5, 4, leaves=((0, (1, .5, -.5)), (2, (1, -.2, -.3)), (4, (-.2, -1, -.2)))); M.vine(A, 'handdrop2', [V(8.4, 13.9, 2.2), V(9.0, 12.2, 2.5), V(8.6, 10.8, 2.4)], .5, 3, leaves=((3, (.6, -1, .3)),))
    M.mirror(s)
    # 背中から広がる大結晶 (左右で少し違う)。枝とつるが巻く
    for sx, n in ((1, 'r'), (-1, 'l')):
        t = sx < 0; W = lambda x, y, z: V(sx * x, y, z)
        L = ((.62, 1, .30, 17.5, 3.25), (1.0, .85, .26, 12.5, 2.75), (.22, 1, .30, 10.5, 2.25), (1, .38, .30, 11.0, 2.5), (1, .02, .36, 8.6, 2.0), (.42, 1, .62, 11.0, 2.5), (.85, 1, .7, 8.5, 2.0)) if not t else ((.85, 1, .30, 16.5, 3.25), (.45, 1, .28, 11.5, 2.5), (1, .5, .28, 14.0, 2.75), (.12, 1, .30, 8.6, 2.0), (1, .12, .34, 9.6, 2.25), (.62, 1, .66, 11.0, 2.5), (1, .7, .72, 8.0, 2.0))
        for k, (x, y, z, l, w) in enumerate(L): M.crystal(B, f'fan{n}_{k}', W(3.6 + .25 * (k % 3), 21.6 + .5 * (k % 2) - (1.2 if y < .5 else 0), 4.3 + .7 * (k > 4)), W(x, y, z), l, w, crys(2.2, .05, 1.6, 14) if w > 2.6 else None, 'crb' if w > 2.6 else 'cr', roll=20 * k)
        d = unit(W(*L[0][:3])); e = unit(W(*L[1 if not t else 2][:3])); b0 = W(3.4, 21.0, 5.0); up = lambda s, o: b0 + d * s + np.array(o); f = V(0, 0, -1)
        M.vine(B, f'branch{n}', [W(2.6, 19.0, 4.6), up(1.5, W(-.6, 0, 1.4)), up(4.5, W(-1.6, 0, -.6)), up(7, W(.6, .3, -2.4)), up(9.5, W(1.9, 0, -.6)), up(11.5, W(.2, .3, 1.4))], 1.25, 10, end=.45, leaves=((3, W(-1, .6, .5)), (5, W(-.7, .3, 1)), (7, W(1, .6, .6)), (10, W(-.4, 1, .4))), key='br')
        g = b0 + e * 4; M.vine(B, f'branch2{n}', [up(2.2, W(-.4, 0, -1.2)), g + W(.3, .8, -2.1), g + e * 3 + W(0, -1.4, -1.4), g + e * 5 + W(.3, 1.2, .8)], 1.0, 6, end=.5, leaves=((3, W(.3, -.6, 1)), (6, W(1, .6, .2))), key='br')
        M.vine(B, f'branch3{n}', [W(5.4, 20.6, 5.4), W(8.0, 19.6, 5.8), W(9.4, 17.4, 6.0), W(8.6, 15.2, 6.2), W(9.6, 13.4, 5.9)], .75, 6, end=.6, leaves=((2, W(1, .4, .3)), (4, W(-1, -.2, .4)), (6, W(.2, -1, 0))))
    # まん中
    C(B, 'under', (-4, 12, -2), (4, 24, 2), under(.8), inflate=.27)
    def burst(q):
        a, b = q.x, q.y - 18.3; r = math.hypot(a, b); w = (math.degrees(math.atan2(b, a)) + 360) % 30
        if q.face != 'north': return ramp(DK, .8)
        if r < 2.6 + .7 * rnd(q.i, q.j) : return lit(ramp(GL, 3.4 - r * .55))
        if abs(w - 15) < 34 / max(1, r) * .45 and r < 3.3 + 1.6 * rnd(math.floor((math.degrees(math.atan2(b, a)) + 360) / 30), 8): return lit(ramp(GL, 3.0 - r * .4))
        return ramp(DK, 2.6 - r * .35 + rnd(q.i, q.j) * .5)
    C(B, 'cavity', (-3.9, 13.8, -3.2), (3.9, 23.0, -2.4), burst); M.bone('core', B, (0, 18.3, -4.3))
    for k, a in enumerate((0, 60, -60)): M.put('core', f'core_{k}', V(-.85, 16.83, -4.5 - .06 * k), V(.85, 19.77, -3.3), lambda q: lit(ramp(GL, (1.2, 1.9)[q.j < q.h / 2] + (.5 if border(q) == 0 else 0))), 'co', (0, 0, a), (0, 18.3, -4.3))
    for k, a in enumerate((30, 90, -30)): M.put('core', f'corei_{k}', V(-.5, 17.4, -5.0 - .09 * k), V(.5, 19.2, -4.4), lambda q: lit(ramp(GL, (2.4, 3.6)[q.j < q.h / 2] + .4 * rnd(q.i, q.j))), 'coi', (0, 0, a), (0, 18.3, -4.3))
    C(B, 'top_f', (-2.0, 22.6, -4.5), (2.0, 24.4, -2.9), block(2.3, 'south', moss=.8)); C(B, 'spine', (-1.2, 14, 3.4), (1.2, 21.4, 4.4), crys(2.4, .15)); M.diamond(B, 'backgem', (0, 20.6, 5.0), 3.6, (0, 0, 1), .65, 1.1); [M.thorn(B, f'backth_{k}', V(0, 20.6, 5.0) + V(sin(a), cos(a), 0) * 2.3, V(sin(a), cos(a), .1), 2.2, 1.0) for k, a in enumerate((90, 135, 180, 225, 270))]; M.crystal(B, 'backup', (0, 22.0, 4.6), (0, 1, .16), 5.6, 2.25, roll=45)
    hx = [V(1.5 * sin(60 * k) , 13.3 + 2.1 * cos(60 * k), -5.0) for k in range(7)]; [M.bar(B, f'buckle_{k}', p, q, .85, 1.2, gold, (0, 0, -1), 'bk', ext=.2) for k, (p, q) in enumerate(zip(hx, hx[1:]))]; C(B, 'buckle_g', (-.95, 11.9, -5.42), (.95, 14.7, -4.2), gemp); M.put(B, 'buckle_h', V(-.6, 12.2, -5.7), V(.6, 14.4, -5.2), core)
    [M.mossy(B, f'moss_{k}', p, 2.0, 2.5) for k, p in enumerate(((-2.4, 24.6, -4.6), (1.5, 24.7, -4.6), (-3.2, 14.4, -4.2), (2.6, 14.4, 4.3)))]
    M.bone('float_low', B, (0, 8.2, -5.0)); M.shard('float_low', 'float_low', (0, 8.2, -5.0), 1.5, 3.2, roll=45, key='kg'); M.bone('float_back', B, (0, 28.6, 6.6)); M.shard('float_back', 'float_back', (0, 29.4, 6.8), 1.5, 3.4, roll=45, key='kg'); M.shard('float_back', 'float_back2', (1.9, 27.2, 6.6), .75, 1.8, roll=45, key='kh')

def leggings(M):
    B = 'body'; C = M.C; s = len(M.cubes)
    # 腰の四角い結晶の輪
    for k, (a, w) in enumerate(((21, 2.25), (58, 2.25), (90, 1.75), (122, 2.25), (159, 2.25))):
        p = polar(a, 5.0, 11.7, 3.9) + V(0, .25 * (k % 2), 0); M.put(B, f'cube_{k}', p - w / 2, p + w / 2, crys(2.5, .1), 'cb', (6, -a + 8, 5 * (-1) ** k), p.tolist())
    G = [polar(a, 4.9, 11.8, 3.8) for a in (0, 21, 58, 90, 122, 159, 180)]; [M.bar(B, f'string_{k}', p, q, .75, .5, shine, None, 'sg') for k, (p, q) in enumerate(zip(G, G[1:]))]
    M.vine(B, 'waistvine', [polar(a, 5.6 + .3 * (i % 2), 11.9 + (1.2, -1.2)[i % 2], 4.9) for i, a in enumerate((4, 38, 74, 106, 140, 176))], .5, 12, leaves=((3, (.4, 1, -.5)), (7, (1, .8, -.2)), (11, (.3, 1, .8))))
    # 脚
    A = 'right_leg'; C(A, 'under', (-.1, 0, -2), (3.9, 12, 2), under(1.3), inflate=.25); X = 2.1
    for k, (a, w, L, y) in enumerate(((-8, 2.5, 4.0, 10.6), (52, 2.0, 3.2, 10.8), (90, 2.5, 3.8, 10.6), (130, 2.0, 3.2, 10.8), (186, 2.5, 4.0, 10.6))):          # 吊り下がる結晶の板
        o = polar(a, 1); p = V(X, y, 0) + polar(a, 2.75 if k % 2 == 0 else 3.0); d = V(0, -1, 0) + o * .22; q = p + unit(d) * (L - w * .55); M.bar(A, f'plate_{k}', p, q, w, 1.0, crys(2.4, .08), o, 'pl'); R = basis(d, o); g = round(w * .7071 * 4) / 4; M.put(A, f'plate_{k}t', q - V(g / 2, g / 2, .45), q + V(g / 2, g / 2, .45), crys(2.0, .05), 'plt', euler(R @ rot((0, 0, 45))), q.tolist()); M.bar(A, f'link_{k}', p + V(0, 1.1, 0) - o * .1, p - V(0, .7, 0) + o * .35, .75, .75, root, o, 'lk')
    M.vine(A, 'platevine', [V(X, 10.0, 0) + polar(a, 4.0 + .25 * (i % 2), (.3, -1.4)[i % 2]) for i, a in enumerate((-20, 15, 50, 85, 120, 160, 195))], .5, 9, leaves=((4, (1, .5, -.4)), (8, (.7, -.4, .8))))
    M.ring(A, 'thigh', (X, 7.7, 0), 3.7, 3.8, .85, .8, 8, arc=(-33, 213), thorns=(-20, 12, 45, 78, 110, 145, 180, 202), key='rg1', tl=1.3, tilt=(0, 0, -4))
    for k, (a, L) in enumerate(((42, 2.4), (88, 3.2), (140, 2.8), (178, 3.0))): p = V(X, 7.4, 0) + polar(a, 3.6); t = (.5, -.5)[k % 2]; o = polar(a, 1); u = V(-o[2], 0, o[0]); M.vine(A, f'root_{k}', [p, p + u * t - V(0, L * .5, 0) + o * .3, p - u * t * .4 - V(0, L, 0) + o * .2], .75, 3, root, .55, key='rt', leaves=((3, o - V(0, .8, 0)),) if k % 2 else ())
    M.bone('right_knee', A, (X, 6.1, -4.95)); c = V(X, 6.1, -4.95); M.put('right_knee', 'knee', c - V(1.15, 1.15, .6), c + V(1.15, 1.15, .6), gemp, 'kn', (0, 0, 45), c.tolist()); M.put('right_knee', 'knee2', c - V(.75, .75, .95), c + V(.75, .75, .95), gemp, 'kn2', (0, 0, 45), c.tolist())
    for k, (a, y, L, w) in enumerate(((0, 4.6, 4.0, 1.75), (48, 5.2, 3.8, 1.5), (92, 5.6, 4.4, 1.75), (135, 5.2, 3.8, 1.5), (180, 5.4, 4.6, 1.75), (-42, 4.8, 3.2, 1.25))): p = V(X, y, 0) + polar(a, 2.75); M.crystal(A, f'shin_{k}', p, V(0, -1, 0) + polar(a, .06), L, w, crys(2.3, .1), 'sn', roll=0); M.put(A, f'shin_{k}c', p - V(w * .36, .3, w * .36), p + V(w * .36, .35, w * .36), crys(3.2, .2), 'snc')
    M.vine(A, 'shinvine', [V(X, 3.6, 0) + polar(a, 3.9, (.8, 0, -.7, -1.2)[i]) for i, a in enumerate((-30, 20, 70, 120))], .5, 6, leaves=((5, (1, .2, .3)),))
    for k, (a, y) in enumerate(((62, 2.6), (112, 2.2))): M.shard(A, f'drop_{k}', V(X, y, 0) + polar(a, 4.4), .75, 1.9, key='kh', roll=45)
    M.mirror(s); C(B, 'under', (-4, 11, -2), (4, 13, 2), under(.5), inflate=.24)

def boots(M):
    C = M.C; s = len(M.cubes); A = 'right_leg'; X = 2.15
    C(A, 'foot', (.12, .35, -5.4), (4.65, 2.1, 2.7), block(1.9, crack=.5, moss=.15)); C(A, 'sole', (.3, 0, -5.0), (4.5, .45, 2.5), block(.6)); C(A, 'instep', (.25, 2.0, -3.6), (4.2, 2.7, 2.6), block(2.2))
    # すねの筒。前は割れて開いている
    C(A, 'shaft_b', (.15, 2.6, 2.3), (4.2, 6.0, 3.2), block(1.8, 'north', crack=.5)); C(A, 'shaft_o', (4.1, 2.6, -2.2), (5.0, 5.4, 2.5), block(2.0, 'west', crack=.7)); C(A, 'shaft_f1', (3.2, 2.6, -3.0), (4.9, 4.7, -2.1), block(2.3, 'south')); C(A, 'shaft_f2', (.2, 2.6, -3.0), (1.1, 3.9, -2.1), block(2.2, 'south')); C(A, 'shaft_f3', (.8, 2.6, -2.9), (3.3, 3.5, -2.2), block(1.9, 'south'))
    for k, (x, L, w) in enumerate(((.85, 2.8, 1.25), (2.38, 3.9, 1.5), (3.95, 3.0, 1.25))): p = V(x, 1.4, -4.9); q = p + V((x - X) * .12, .15, -L * .55); M.bar(A, f'claw_{k}', p, q, w, w * .9 // .25 * .25, crys(2.7, .15), (0, 1, 0), 'cl', ext=.15); M.bar(A, f'claw_{k}m', q - V(0, 0, -.2), q + V((x - X) * .05, -.65, -L * .32), w * .68 // .25 * .25, w * .68 // .25 * .25, crys(3.1, .25), (0, 1, 0), 'clm'); M.tip(A, f'claw_{k}t', q + V((x - X) * .06, -.72, -L * .33), V(0, -.6, -1), w * .5 // .25 * .25, crys(3.3, .3), 'clt')
    for k, (p, d, L, w) in enumerate((((3.7, 1.9, -3.8), (.35, 1, -.25), 4.0, 1.75), ((.8, 1.9, -4.0), (-.1, 1, -.15), 2.4, 1.25), ((4.4, 1.9, -4.5), (.8, .8, -.3), 2.2, 1.0), ((4.7, 1.8, 1.0), (1, .95, .25), 4.4, 1.75), ((4.6, 1.2, -.4), (1, .35, 0), 3.0, 1.25), ((3.4, 1.9, 3.0), (.5, .8, 1), 3.2, 1.25))): M.crystal(A, f'cry_{k}', p, d, L, w, roll=30 * k)
    M.ring(A, 'band', (X, 3.2, 0), 3.9, 4.1, .75, .7, 9, arc=(-31, 211), key='rg0'); hx = [V(X, 0, 0) + polar(a, 4.25 + .35 * (i % 2), y) for i, (a, y) in enumerate(((-28, 3.7), (-10, 2.6), (12, 3.8), (40, 2.6), (66, 3.8), (95, 2.5), (125, 3.8), (160, 2.6), (195, 3.7)))]
    M.vine(A, 'bandvine', hx, .75, 12, leaves=((0, (-.3, 1, -1)), (8, (1, .8, .2)))); M.vine(A, 'trunk', [V(3.4, 3.2, -4.2), V(4.6, 2.5, -3.0), V(5.2, 1.6, -1.2), V(5.0, .6, .6)], 1.0, 5, key='br', end=.8); M.vine(A, 'trunk2', [V(5.1, 3.0, 1.6), V(5.3, 2.2, .4), V(5.2, 1.6, -.9)], .75, 3); M.vine(A, 'topvine', [V(4.8, 1.0, -4.6), V(3.6, 2.4, -4.7), V(1.4, 2.4, -4.4), V(-.4, 1.4, -4.7)], .5, 6)
    M.put(A, 'moss_a', V(1.6, 1.95, -5.45), V(3.4, 2.35, -3.9), moss); M.put(A, 'moss_b', V(4.3, .2, -4.2), V(5.0, 2.3, -2.7), mossy)
    # 浮く結晶の輪 (内側は開いている)
    K = 'right_halo'; M.bone(K, A, (X, 5.9, 0)); M.ring(K, 'halo', (X, 5.9, 0), 4.4, 4.6, .6, .6, 8, root, (-28, 208), key='rh')
    for k in range(7): a = -24 + 38 * k; M.shard(K, f'halo_{k}', V(X, 5.9, 0) + polar(a, 4.6, 0, 4.8), (1.25, 1.0)[k % 2], (2.4, 1.8)[k % 2], roll=45 - a, key='hs')
    M.vine(K, 'halovine', [V(X, 6.0, 0) + polar(a, 4.8, (.4, -.9, .5)[i]) for i, a in enumerate((66, 90, 114))], .5, 4, leaves=((0, (.6, 1, -.6)), (4, (1, .8, .6)))); M.mossy(K, 'halomoss', V(X, 6.4, 0) + polar(26, 4.7), 1.0, 2.0, 1.0)
    M.mirror(s)
    # 足元の渦 (平たい板)
    def swirl(q):
        if q.face != 'up': return None
        a, b = (q.i + .5) / q.w - .5, (q.j + .5) / q.h - .5; r = math.hypot(a, b) * 2; t = (math.degrees(math.atan2(b, a)) / 180 + r * 1.9) % 1
        if r > .97 or r > .3 and t > .62 - .3 * r or r > .5 and rnd(q.i, q.j) > 1.25 - r * .55: return None
        return lit(ramp(GL, 4 - 3.2 * r + (.4 if t < .18 else 0)))
    for n, sx, y in (('right', 1, .06), ('left', -1, .14)): b = f'{n}_swirl'; M.bone(b, f'{n}_leg', (2.0 * sx, y, -1)); M.put(b, b, V(2.0 * sx - 6.5, y - .03, -7.5), V(2.0 * sx + 6.5, y + .03, 5.5), swirl)

def player(M):
    """着せて見せるための簡単な体"""
    sk = [(150, 110, 88), (196, 150, 122), (226, 184, 154)]; cl = [(52, 56, 66), (74, 80, 92), (98, 104, 118)]; p = lambda cs: lambda q: ramp(cs, 1 + side(q) * .5 + (rnd(q.i // 2, q.j // 2, q.n) - .5) * .35)
    def face(q):
        if q.face == 'up' or q.face == 'south' or q.j < q.h * .25: return ramp([(44, 32, 28), (66, 48, 40), (88, 66, 52)], 1 + (rnd(q.i // 2, q.j, q.n) - .5))
        x, y = int(q.i * 8 / q.w), int(q.j * 8 / q.h); return (245, 245, 240) if q.face == 'north' and y == 4 and x in (1, 6) else (46, 110, 84) if q.face == 'north' and y == 4 and x in (2, 5) else p(sk)(q)
    M.C('head', 'pl_head', (-4, 24, -4), (4, 32, 4), face); M.C('body', 'pl_body', (-4, 12, -2), (4, 24, 2), p(cl))
    for n, x in (('right', 4), ('left', -8)): M.C(n + '_arm', f'pl_{n}_arm', (x, 12, -2), (x + 4, 24, 2), p(sk))
    for n, x in (('right', -.1), ('left', -3.9)): M.C(n + '_leg', f'pl_{n}_leg', (x, 0, -2), (x + 4, 12, 2), p(cl))
PIECES = dict(helmet=helmet, chestplate=chestplate, leggings=leggings, boots=boots); L = 6.
def floating(t):
    w = lambda k, ph=0: math.sin(2 * math.pi * (k * t / L + ph)); up = lambda v: np.array([0, v, 0.])
    return dict(halo=(rot((3 * w(1), 14 * w(1, .1), 3 * w(1, .25))), up(.35 * w(2)), None), halo_gem=(rot((0, 360 * t / L, 0)), up(.4 * w(2, .3)), None), crown=(rot((2 * w(1, .5), -12 * w(1), 2 * w(1, .75))), up(.55 * w(2, .15)), None), crown_gem=(rot((0, -360 * t / L, 0)), up(.7 * w(2, .45)), None),
        core=(None, None, np.ones(3) * (1 + .07 * w(4))), float_low=(rot((0, 360 * t / L, 0)), up(.45 * w(2)), None), float_back=(rot((0, 10 * w(1), 0)), up(.5 * w(2, .4)), None), right_knee=(None, np.array([0, .22 * w(2, .2), -.15 * w(1)]), None), left_knee=(None, np.array([0, .22 * w(2, .7), -.15 * w(1)]), None),
        right_halo=(rot((3 * w(1), 5 * w(1), 0)), up(.4 * w(2, .1)), None), left_halo=(rot((3 * w(1, .5), -5 * w(1), 0)), up(.4 * w(2, .6)), None), right_swirl=(rot((0, -720 * t / L, 0)), None, None), left_swirl=(rot((0, 720 * t / L, 0)), None, None))
def anims(M):
    f = lambda t: {k: v for k, v in floating(t).items() if k in M.bones}; return [bake(Rig(M), 'float', L, True, f, M.uid, tol=(1, .04, .01))[0]]
def walk(M):
    """着せた見本だけに入れる、歩く動き"""
    T = .8
    def f(t):
        s = math.sin(2 * math.pi * t / T); R = lambda x, z=0: (rot((x, 0, z)), None, None); o = {k: v for k, v in floating(t).items() if k in M.bones and 'swirl' not in k and 'gem' not in k and 'float' not in k and 'knee' not in k and 'halo' not in k and 'crown' not in k}
        return dict(right_arm=R(-38 * s, 0), left_arm=R(38 * s, 0), right_leg=R(42 * s), left_leg=R(-42 * s), head=(rot((0, 0, 0)), None, None))
    return [bake(Rig(M), 'walk', T, True, f, M.uid, tol=(1.5, .1, .02))[0]]
if __name__ == '__main__':
    for n in sys.argv[1:] or [*PIECES, 'set']:
        if n == 'set': M = Armor('verdant_king_set', 256, 256, 2); player(M); [f(M) for f in PIECES.values()] and None; M.finish(f'{HERE}/verdant_king/preview', anims(M) + walk(M))
        else: M = Armor('verdant_king_' + n, 64, 128 if n == 'chestplate' else 64, 2); PIECES[n](M); M.finish(f'{HERE}/verdant_king/{n}', anims(M))
