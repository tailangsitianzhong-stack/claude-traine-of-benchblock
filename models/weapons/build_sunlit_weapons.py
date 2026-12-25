"""陽光の武器: 砂王の双剣と霧の長弓の部品はそのままに、陽光の飾り (金の光条・太陽の紋・光る核) を足したもの。持ち方は元と同じなので、動きと演出も元のものがそのまま使える。
使い方: python3 build_sunlit_weapons.py [sun wind bow]"""
import os, sys
from itemgen import *
import build_sand_king_swords as SK, build_mist_longbow as ML
HERE = os.path.dirname(os.path.abspath(__file__)); V = lambda *a: np.array(a, float)
SG = [(122, 66, 14), (180, 110, 24), (226, 158, 40), (250, 200, 72), (255, 230, 130), (255, 249, 204)]; SL = [(236, 140, 24), (250, 178, 44), (255, 208, 84), (255, 230, 134), (255, 246, 196), (255, 254, 238)]        # 陽の金 / 光
nz = lambda q, k=0: rnd(q.i, q.j, q.n, k) - .5
gold = lambda v=3.0: lambda q: ramp(SG, v + dict(up=.6, down=-.9, west=-.5, east=-.5).get(q.face, 0) + (.7 if q.j == 0 or q.i == 0 else -.5 if q.j == q.h - 1 else 0) * (min(q.w, q.h) > 2) + nz(q) * .5)
def light(q): return ramp(SL, 3.4 - (abs(q.lx) / q.sx + abs(q.ly) / q.sy) * 1.6 + nz(q) * .5 + (0 if q.face in ('north', 'south') else -.6))
tipp = lambda q: ramp(SL, 1.6 + 2.6 * (1 - q.j / max(1, q.h - 1)) + nz(q) * .4)
d2 = lambda a: V(math.sin(math.radians(a)), math.cos(math.radians(a)))      # 上から右回りの角度 → 向き
def ray(M, n, p, d, L, w=.8, t=1.2, mirror=False):
    """光条: 金の根元と、光る細い先"""
    p, d = V(*p), V(*d) / np.linalg.norm(d); M.seg(n, p, p + d * L * .62, w, t, gold(), mirror=mirror); M.seg(n + '_t', p + d * L * .55, p + d * L, w * .55, t * .75, tipp, light=14, mirror=mirror)
def core(M, n, c, s, t): M.box(n + '_a', (*c, 0), (s, s, t), light, rot=45, light=15)
def motes(M, P, s=.45):
    for k, (x, y, z) in enumerate(P): M.box(f'su_mote_{k}', (x, y, z), (s * (1, .7)[k % 2],) * 3, light, light=15, rot=45 * (k % 2))
def back(M):
    """刃の背の光条と、まわりの光の粒"""
    for k, (x, y, L) in enumerate(((2.3, 20.2, 1.9), (2.3, 22.4, 2.4), (.6, 27.2, 2.2), (.6, 29.8, 2.6), (1.3, 33.0, 2.2))): ray(M, f'su_back_{k}', (x, y), (.85, .75), L, .75, 1.0)
    motes(M, ((4.6, 26.0, .9), (3.4, 31.4, -1.1), (-5.9, 24.0, 1.2), (-5.6, 34.6, -1.0), (6.0, 37.2, .8), (-6.0, 29.6, -1.3)))
def sun():
    M = SK.sun(); M.name = 'sunlit_sand_king_sun'; M.group = 'sunlight'; C = V(0, 13.6)
    for a, L in ((24, 2.6), (70, 3.4), (110, 3.4), (156, 2.0)): ray(M, f'su_ray_{a}', C + d2(a) * 2.8, d2(a), L, .85, 1.25, True)
    M.ring('su_rim', C, 1.95, 1.6, 12, 3.45, gold(3.6), start=15); core(M, 'su_core', C, 1.35, 3.95); core(M, 'su_pom', (0, 1.25), 1.0, 3.0); M.box('su_pom_f', (0, 1.25, 0), (1.45, 1.45, 2.75), gold(3.2), rot=45); back(M); return M
def wind():
    M = SK.wind(); M.name = 'sunlit_sand_king_wind'; M.group = 'sunlight'; C = V(0, 13.1)
    TP = [(1.9, 11.75), (2.8, 11.65), (3.7, 11.75), (4.7, 12.2), (5.75, 12.95), (6.5, 13.8), (7.0, 14.75), (7.2, 16.5)]; BS = [(1.8, 13.1), (2.45, 13.1), (3.1, 13.2), (3.65, 13.4), (4.1, 13.7), (4.5, 14.1), (4.7, 14.6), (4.8, 15.3)]
    for k, (b, t) in enumerate(zip(BS, TP)): u = (V(*t) - b) / np.linalg.norm(V(*t) - b); M.seg(f'su_feather_{k}', V(*t) - u * .45, V(*t) + u * (.55 + .12 * k), .6, 1.75 + .1 * (k % 2), tipp if k % 2 else gold(3.6), light=12 if k % 2 else 0, mirror=True)
    M.ring('su_rim', C, 1.75, 1.3, 12, 3.4, gold(3.5), start=15); core(M, 'su_core', C, 1.5, 3.75)
    for a, L in ((28, 2.3), (52, 2.8), (76, 2.2)): ray(M, f'su_ray_{a}', V(0, 17.0) + d2(a) * 2.7, d2(a), L, .8, 1.6, True)
    core(M, 'su_pom', (0, 1.1), 1.0, 3.0); [ray(M, f'su_pom_{k}', (0, .2), d2(a), 2.0, .7, 1.3) for k, a in enumerate((180, 150, 210))]; back(M); return M
def bow(name, k=None):
    M = ML.bow('sunlit_' + name, k); O = V(.9, .4)
    def ray_(n, p, a, L, w=.85, t=1.3):
        """弓のしなりに合わせて動く光条 (p が |y|>7 の時)"""
        p, d = V(*p), d2(a); r = -a; c = p + d * L * .31; e = p + d * L * .775
        if abs(p[1]) > 7: q, s = M.bend(tuple(p)); R = math.radians(s); T = lambda v: V(*q) + V(v[0] * math.cos(R) - v[1] * math.sin(R), v[0] * math.sin(R) + v[1] * math.cos(R)); c, e, r = T(c - p), T(e - p), r + s
        M.box(n, (*c, 0), (w, L * .62, t), gold(), rot=(r + 180) % 360 - 180); M.box(n + '_t', (*e, 0), (w * .55, L * .45, t * .75), tipp, rot=(r + 180) % 360 - 180, light=14)
    # 握りの火の玉: 金の輪と光条 (矢の通る横だけ空ける)
    M.ring('su_rim', O, 2.75, 2.2, 12, 3.2, gold(3.5), start=15)
    for a in (32, 62, 118, 148, 212, 242, 298, 328): ray_(f'su_ray_{a}', O + d2(a) * 2.6, a, 2.0 if a % 4 else 2.7, .85, 1.5)
    for s, n in ((1, 'up'), (-1, 'dn')):
        S = lambda a: a if s > 0 else 180 - a
        # 腕の付け根の小さな太陽
        for j, r in enumerate((0, 45)): M.b(f'su_boss{j}_{n}', -.36, s * 8.36, 2.3, 2.3, 2.5 + .1 * j, gold(3.0 + .4 * j), rot=r)
        M.b(f'su_bossc_{n}', -.3, s * 8.3, 1.1, 1.1, 3.0, light, rot=45, light=15); [ray_(f'su_boss_{j}_{n}', V(-.3, s * 8.3) + d2(S(a)) * 1.1, S(a), 1.9, .7, 1.1) for j, a in enumerate((60, 95, 130))]
        # 腕の金の帯と、外側へ伸びる光条
        for j, (x, y, a) in enumerate(((.5, 11.4, 52), (5.1, 14.9, 28))): M.b(f'su_band{j}_{n}', x, s * y, .9, 2.2, 2.4, gold(3.3), rot=s * a)
        for j, (x, y, L) in enumerate(((5.0, 16.3, 1.9), (6.2, 17.6, 2.4), (7.2, 19.2, 2.0))): ray_(f'su_limb{j}_{n}', (x, s * y), S(-42), L, .8, 1.0)
        for j, (a, L) in enumerate(((-58, 1.8), (-18, 1.5), (62, 1.8))): ray_(f'su_tip{j}_{n}', (8.4, s * 22.0), S(a), L, .7, 1.2)
        M.b(f'su_tipc_{n}', 8.5, s * 22.0, 1.1, 1.1, 2.2, light, rot=45, light=15)
    return M
def aura():
    M = ML.aura(); M.name = 'sunlit_mist_longbow_aura'
    for j, (x, y, z, s) in enumerate(((-7.6, 7.6, 1, .8), (-9.4, -2.8, 2, .6), (-4.2, -9.6, -2, .8), (13.6, 6.6, 2, .8), (14.0, -9.0, -1, .6), (6.0, 10.2, -3, .6), (11.6, 9.4, 1, .5), (-9.8, 5.0, -1, .5))): M.box(f'su_spark{j}', (x, y, z), (s,) * 3, light, light=15, rot=45 * (j % 2))
    return M
def copy_items(src, dst, sub):
    t = open(f'{HERE}/{src}').read(); [t := t.replace(a, b) for a, b in sub]; os.makedirs(os.path.dirname(f'{HERE}/{dst}'), exist_ok=True); open(f'{HERE}/{dst}', 'w').write(t)
if __name__ == '__main__':
    W = sys.argv[1:] or ['sun', 'wind', 'bow']
    for n, f in (('sun', sun), ('wind', wind)):
        if n in W: M = f(); SK.holds(M, n == 'wind'); os.makedirs(f'{HERE}/{M.name}', exist_ok=True); M.save(f'{HERE}/{M.name}')
    copy_items('sand_king_sun/items/sand_king_twinblades.json', 'sunlit_sand_king_sun/items/sunlit_sand_king_twinblades.json', [('item/sand_king', 'item/sunlit_sand_king')])
    if 'bow' in W:
        F = HERE + '/sunlit_mist_longbow'; os.makedirs(F, exist_ok=True); first = bow('mist_longbow_pull_5', 5); L = [first] + [bow(f'mist_longbow_pull_{k}', k) for k in range(5)] + [bow('mist_longbow'), aura()]; ML.holds(L[-2])
        for M in L:
            M.display = L[-2].display; M.save(F)
            if 'pull' in M.name: f = f'{F}/{M.name}.bbmodel'; d = json.load(open(f)); d['textures'][0]['name'] = 'sunlit_mist_longbow.png'; json.dump(d, open(f, 'w'), ensure_ascii=False); os.remove(f'{F}/{M.name}.png')
        copy_items('mist_longbow/items/mist_longbow.json', 'sunlit_mist_longbow/items/sunlit_mist_longbow.json', [('item/mist_longbow', 'item/sunlit_mist_longbow')])
