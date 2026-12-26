"""冥魂の武器: 枯王の大斧と魂火の杖の強化版。元の部品はそのままに、色を冥魂の炎・白銀・黒曜へ置き換え、燃える刃・折れた王冠・開いた爪冠・人魂を足す。
握り・持ち方 (Display)・全体の長さ・まとまりの名前・テクスチャの大きさは元と同じ。使い方: python3 build_abyssal_weapons.py [axe staff]  (あと finish_item.cjs)"""
import os, sys, copy
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, HERE + '/../abyssal']
from itemgen import *
from palette import *
V = lambda *a: np.array(a, float); nz = lambda q, k=0: rnd(q.i, q.j, q.n, k) - .5
d2 = lambda a: V(math.sin(math.radians(a)), math.cos(math.radians(a)))                                    # 上から右回りの角度 → 向き
SD = dict(up=.6, down=-.9, west=-.4, east=-.4)
def recold(M, s=.13):
    """塗り関数の中で作られる青い光も炎の色へ"""
    for c in M.cubes: c['paint'] = (lambda p: lambda q: (lambda v: None if v is None else cold(v, s))(p(q)))(c['paint'])
silver = lambda v=3.2, a=.6: lambda q: ramp(SV, v + SD.get(q.face, 0) + (.8 if q.j == 0 or q.i == 0 else -.9 if q.i == q.w - 1 or q.j == q.h - 1 else 0) * (min(q.w, q.h) > 2) + nz(q) * a)
fire = lambda v=3.6, k=1.4: lambda q: ramp(FL, v + k * (.5 - (q.j + .5) / q.h) * -1 + nz(q) * .7)          # 根元が白く、先へ紫
hot = lambda q: ramp(FL, 5.0 - abs(q.lx) / q.sx * 1.6 + nz(q) * .5)
def tear(M, n, p, a, h, w=1.1, z=0, t=None):
    """人魂: しずく形の炎。p が丸い下、a の向きへ尖る"""
    p, u = V(*p), d2(a)
    for k, (f0, f1, ww, v) in enumerate(((0, .2, .62, 4.4), (.12, .52, 1., 5.), (.46, .76, .66, 4.), (.7, 1, .32, 3.1))): M.seg(f'{n}_{k}', p + u * h * f0, p + u * h * f1, w * ww, (t or w) * ww * (1 - .04 * k), lambda q, v=v: ramp(FL, v - .9 * abs(q.lx) / q.sx + nz(q) * .5), light=15, z=z)
def tongue(M, n, p, a, L, w, d, z=0):
    """刃から噴く炎の舌 (2段)"""
    p, u, v = V(*p), d2(a), d2(a + 14); M.seg(n + '_a', p - u * .3, p + u * L * .55, w, d, fire(3.9, -1.6), light=15, z=z); M.seg(n + '_b', p + u * L * .45, p + u * L * .5 + v * L * .5, w * .5, d * .7, fire(2.7, -1.6), light=15, z=z)
def crack(M, n, P, w=.34, d=2.0):
    for k, (a, b) in enumerate(zip(P, P[1:])): M.seg(f'{n}_{k}', a, b, w * (1 - .12 * k), d + .05 * (k % 2), hot, ext=(.08, .08), light=15, D=2.5)
def axe():
    import build_withered_king_axe as X
    X.holds(); M = X.M; keep = copy.deepcopy(M.display); L0 = M.corners(); A = X.A; HUB = X.HUB
    for P, new, lo, hi in ((X.STONE, hx('#0e0a18 #282238 #443e58 #6c6882 #9b99b0 #d2d0e2'), 0, 1), (X.BODY, OB, 0, .95), (X.ROOT, hx('#0f0a10 #231a22 #3c2e34 #5a484a #7e6a66 #aa9890'), 0, 1), (X.IRON, SV, 0, 1), (X.RUST, SV, 0, .82), (X.GEM, FL, 0, 1), (X.CYAN, FL, .42, 1), (X.PURP, FL, .3, .9), (X.CLOTH, hx('#0c0618 #1c0e34 #341a58 #52307e #7a50a8'), 0, 1), (X.SOUL, FL, .3, 1), (X.WRAP, hx('#140e18 #2c2030 #46344a #644e68'), 0, 1), (X.PALE, SV, .0, .7), (X.MOSS, OB, .2, 1)): fit(P, new, lo, hi)
    recold(M); s0 = len(M.cubes)
    for g, L, t0, t1, s in (('big', X.BIG, (65, 505), (1535, 1400), -1), ('small', X.SML, (805, 120), (1710, 725), 1)):      # 刃の縁に沿って燃える筋と、炎の舌
        M.group = g; P = [A(*t0)] + [A(*b) for _, b in L] + [A(*t1)]
        for k, (p, q) in enumerate(zip(P, P[1:])):
            u = (q - p) / np.linalg.norm(q - p); m = V(-u[1], u[0]) * s; end = k in (0, len(P) - 2); f0, f1 = (.42, 1) if k == 0 else (0, .58) if end else (0, 1); a, b = p + (q - p) * f0, p + (q - p) * f1; o = -.32 if end else -.12
            M.seg(f'soul_{g}_{k}', a + m * o, b + m * o, .62 if not end else .42, 2.42 + .07 * (k % 2), lambda q_: ramp(FL, (4.9 if q_.i >= q_.w / 2 else 3.6) + nz(q_) * 1.6), ext=(.05, .05), light=15)
            if g == 'small' and 5 <= k <= 9: continue
            if not end and k % 2 == (1 if g == 'big' else 0) or g == 'big' and k in (6, 8): tongue(M, f'lick_{g}_{k}', (p + q) / 2 + m * .1, math.degrees(math.atan2(*(m * .8 + V(0, .75)))), 1.5 + .7 * rnd(k, 3), .78, 1.1 + .1 * (k % 3))
    # 渦から刃へ走る割れ目
    M.group = 'runes'; crack(M, 'rift_a', (A(805, 640), A(660, 720), A(640, 850), A(480, 930), A(470, 1010)), .42, 1.95); crack(M, 'rift_b', (A(900, 1000), A(850, 1090), A(905, 1180), A(850, 1240)), .42, 1.95); crack(M, 'rift_c', (A(1250, 470), A(1330, 430), A(1340, 350)), .36, 1.95)
    # 斧頭の背 (小さい刃の上): 折れた王冠
    M.group = 'crown'; O = V(0, HUB); c = (A(1250, 105) + A(1690, 540)) / 2; u = (c - O) / np.linalg.norm(c - O); ang = math.degrees(math.atan2(*u)); v = V(u[1], -u[0]); K = O + u * 6.15
    M.seg('bk_band', K - v * 3.3, K + v * 3.3, 1.7, 3.5, silver(3.0)); [M.seg(f'bk_rim{j}', K - v * 3.6 + u * e, K + v * 3.6 + u * e, .5, 3.9, silver(4.0)) for j, e in enumerate((-.8, .8))]
    M.box('bk_gem_f', (*K, 0), (2.2, 2.2, 4.1), silver(3.8), rot=45 - ang); M.box('bk_gem', (*K, 0), (1.4, 1.4, 4.4), hot, rot=45 - ang, light=15, D=3)
    for k, (x, h, le) in enumerate(((-3.0, 3.1, -16), (-1.55, 4.0, -7), (0, 5.0, 0), (1.55, 1.5, 7), (3.0, 3.1, 16))):
        b = K + v * x + u * .9; e = d2(ang + le); f = k == 3; M.seg(f'bk_sp{k}_a', b, b + e * h * (.62 if not f else 1), 1.15, 2.9 - .1 * k, silver(3.4)); 
        if not f: M.seg(f'bk_sp{k}_b', b + e * h * .5, b + e * h, .62, 2.3 - .08 * k, silver(4.2)); M.box(f'bk_ball{k}', (*(b + e * h), 0), (.85, .85, 1.2), hot, rot=45 - ang - le, light=15)
        else: M.seg('bk_break', b + e * (h - .1), b + e * (h + .28), .95, 2.3, hot, light=15); g = b + e * (h + 1.7) + v * .8; w = d2(ang + 38); M.seg('bk_chip_a', g - w * .8, g + w * .6, 1.0, 2.2, silver(3.6)); M.seg('bk_chip_b', g + w * .5, g + w * 1.6, .55, 1.6, silver(4.3)); M.seg('bk_chip_c', g - w * 1.05, g - w * .75, .8, 1.8, hot, light=15)
    # 枯れた冠の上の人魂と、石突の灯
    M.group = 'crown'
    for k, (x, y, a, h) in enumerate(((-1.55, 8.2, -8, 3.0), (1.7, 8.6, 9, 3.0), (-2.6, 9.3, -16, 2.3))): tear(M, f'wisp{k}', (x, HUB + y), a, h, 1.15, z=(2.0, -2.0, -1.4)[k])
    M.name = 'abyssal_withered_king_axe'; M.display = keep; same(M, L0, s0); G = X.aura(); recold(G); G.name = 'abyssal_withered_king_axe_aura'; G.display = keep
    for k, (x, y, h) in enumerate(((598, 60, 1.6), (1395, 60, 1.5))): tear(G, f'wisp{k}', A(x, y) if k else X.B(700, 560), 50, h, .8)
    return M, G
def same(M, L0, s0):
    n = len(M.cubes) - s0; G = list(dict.fromkeys(c['group'] for c in M.cubes)); M.cubes.sort(key=lambda c: G.index(c['group'])); s0 = len(M.cubes) - n       # まとまりごとに並べる (書き出した .json と同じ順)
    C = M.corners(); print(M.name, '足した部品', len(M.cubes) - s0, '元の範囲', L0.min((0, 1)).round(1), L0.max((0, 1)).round(1), '今', C.min((0, 1)).round(1), C.max((0, 1)).round(1))
def staff():
    import build_soulfire_staff as X
    X.holds(); M = X.M; keep = copy.deepcopy(M.display); L0 = M.corners(); A, B, O = X.A, X.B, X.O
    for P, new, lo, hi in ((X.BONE, hx('#12101c #282436 #423e54 #646078 #8e8ba4 #bcbad0'), 0, 1), (X.PURB, OB, .2, 1), (X.SCULK, OB, 0, .9), (X.CY, FL, .45, 1), (X.SOUL, FL, .2, 1), (X.TEAL, FL, .0, .7), (X.VINE, hx('#0a0616 #180e2c #2c1a4a #44296a #64458c'), 0, 1), (X.WRAP, hx('#120e1a #261f32 #40364e #5e526e #84789a'), 0, 1), (X.CRYS, FL, .3, 1), (X.IRON, SV, .1, 1), (X.SHAFT, OB, 0, 1)): fit(P, new, lo, hi)
    def orb(q):
        """暗い紫の珠の中で、3つの人魂が尾を引いて回る"""
        if q.face != 'north': return ramp(FL, 2.4 + nz(q) * 1.4)
        x, y = q.x - O[0], q.y - O[1]; r = math.hypot(x, y); a = math.atan2(y, x); best = 0
        for k in range(3):
            for j in range(8):
                f = j / 7; b = 2 * math.pi * k / 3 + 1.55 + 1.2 * f; R = 1.3 + .1 * f; w = .62 * (1 - f) ** .9 + .06; e = math.hypot(x - R * math.cos(b), y - R * math.sin(b)); best = max(best, (1 - f * .55) * (1.35 - e / w))
        if best > .42: return ramp(FL, 2.9 + 2.4 * min(1, best) + nz(q) * .3)
        if r < 2.2: return ramp(hx('#08030f #160730 #2c0f58'), .3 + r * .55 + nz(q) * .5)
        return ramp(FL, (3.4 if r < 2.65 else 2.4 - (r - 2.65) * 1.2) + nz(q) * 1.2)
    old = X.orb
    for c in M.cubes:
        if c['paint'] is old: c['paint'] = orb
    recold(M); s0 = len(M.cubes)
    def turn(pre, o, deg):
        """部品のまとまりを点 o のまわりに開く"""
        r = math.radians(deg); R = np.array([[math.cos(r), -math.sin(r)], [math.sin(r), math.cos(r)]])
        for c in M.cubes:
            if c['name'].startswith(pre): m = (c['a'] + c['z']) / 2; h = (c['z'] - c['a']) / 2; n = V(*(R @ (m[:2] - o) + o), m[2]); c['a'], c['z'], c['at'], c['rot'] = n - h, n + h, n.copy(), (c['rot'] + deg + 180) % 360 - 180
    turn('hl_', A(290, 460), 13); turn('hr_', A(950, 365), -15)
    # 内側に1段増えた白銀の爪
    M.group = 'crescent'
    def talon(n, L, w=1.35, d=3.0):
        P = [O + d2(a) * r for a, r in L]; m = len(P) - 1
        for k in range(m): f = k / m; M.seg(f'{n}_{k}', P[k], P[k + 1], w * (1 - .55 * f), d * (1 - .4 * f), silver(3.0 + .4 * k), ext=(.12, .16))
        e = (P[-1] - P[-2]) / np.linalg.norm(P[-1] - P[-2]); M.seg(n + '_t', P[-1] - e * .1, P[-1] + e * .75, w * .3, d * .4, hot, light=15)
    for n, L, w in (('tal_a', ((-39, 5.9), (-45, 7.6), (-44, 9.2), (-37, 10.0), (-30, 9.6)), 1.6), ('tal_b', ((117, 5.9), (117, 7.6), (111, 9.2), (100, 10.2), (88, 10.2)), 1.6), ('tal_c', ((-77, 6.0), (-81, 7.8), (-79, 9.4), (-71, 10.4)), 1.35), ('tal_d', ((150, 6.4), (154, 8.0), (149, 9.4), (139, 10.2)), 1.35)): talon(n, L, w)
    for k, (a, b) in enumerate((((330, 508), (215, 516)), ((400, 706), (290, 790)), ((595, 765), (590, 925)), ((880, 415), (985, 385)))): p, q = A(*a), A(*b); w = (q - p) / np.linalg.norm(q - p); v = V(-w[1], w[0]); crack(M, f'rib_crack{k}', (p + w * .3 + v * .3, p + w * 1.0 - v * .25, p + w * 1.7 + v * .2, q - w * .2 - v * .1), .3, 3.62)
    # 珠から浮き出る3つの人魂の頭
    M.group = 'orb'
    for k in range(3): b = 2 * math.pi * k / 3 + 1.55; p = O + 1.3 * V(math.cos(b), math.sin(b)); M.box(f'soul{k}', (*p, 0), (.72, .72, 3.7 + .05 * k), hot, rot=math.degrees(b), light=15, D=3)
    # 爪のまわりに漂う人魂、石突の白銀
    M.group = 'crescent'
    for k, (x, y, h) in enumerate(((60, 560, 2.6), (1165, 700, 2.4), (690, 1010, 2.2))): tear(M, f'wisp{k}', A(x, y), 59.1, h, 1.1, z=(.6, -.6, .9)[k])
    M.group = 'butt'; M.box('butt_ring', (0, X.Y(1225, 890) + .06, 0), (3.13, .42, 3.17), silver(3.9)); M.group = 'neck'; M.box('neck_silver', (0, X.y1 - 1.05, 0), (2.7, .42, 3.0), silver(3.9))
    M.name = 'abyssal_soulfire_staff'; M.display = keep; same(M, L0, s0)
    G = X.flame(); G.name = 'abyssal_soulfire_staff_flame'; G.display = keep; k = 1.13
    for c in G.cubes: m, h = (c['a'] + c['z']) / 2, (c['z'] - c['a']) / 2 * k; far = m[1] < X.ORB - 8; n = m if far else V(*(O + (m[:2] - O) * k), m[2] * k); n[1] = min(n[1], 47 - abs(h[1])); c['a'], c['z'], c['at'] = n - h, n + h, n.copy()
    recold(G); return M, G
def items(n):
    s = f'{HERE}/{n}/items/{n}.json'; d = f'{HERE}/abyssal_{n}/items'; os.makedirs(d, exist_ok=True); open(f'{d}/abyssal_{n}.json', 'w').write(open(s).read().replace('item/' + n, 'item/abyssal_' + n))
if __name__ == '__main__':
    for n, f, s in (('axe', axe, 'withered_king_axe'), ('staff', staff, 'soulfire_staff')):
        if n in (sys.argv[1:] or ['axe', 'staff']): F = f'{HERE}/abyssal_{s}'; os.makedirs(F, exist_ok=True); [m.save(F) for m in f()]; items(s)
