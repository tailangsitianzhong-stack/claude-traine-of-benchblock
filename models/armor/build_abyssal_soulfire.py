"""冥魂の魂火の法衣: 魂火の法衣の火と宝石を紫白にし、襟と裾に白銀の刺しゅう、背に人魂を足したもの。使い方: python3 build_abyssal_soulfire.py [helmet chestplate leggings boots set ...]"""
from abysskit import *
import build_soulfire as base
fit(base.CL, hx('#09060f #150f22 #221a35 #31274a #443762 #5e4f80')); fit(base.WN, hx('#150820 #2c1244 #481f6c #663394 #8850b8')); fit(base.SV, hx('#2c2a38 #5c5a70 #8a889e #b4b3c8 #d8d7e6 #f6f5fd')); fit(base.LT, hx('#0e0a16 #1d1629 #30263f #463958 #5e4f72 #7a6a90')); fit(base.GL, SOUL, .12, 1)
def helmet(M):
    H = 'head'; paintof(M, ['tail_a', 'tail_b', 'end_a', 'end_b'], stitch); s = len(M.cubes)
    # 冠の四隅から立つ、内へ曲がる白銀の角
    for k, (p, q, w) in enumerate((((5.9, 33.0, -6.1), (7.0, 35.0, -6.6), 1.0), ((6.9, 34.7, -6.5), (7.0, 37.0, -6.2), .75), ((6.95, 36.6, -6.25), (6.0, 38.6, -5.4), .5))): M.bar(H, f'ab_horn{k}', p, q, w, w, sl(3.4 + .3 * k), Z, None, ext=.12, dens=4)
    for k, (p, q, w) in enumerate((((5.8, 30.6, 5.4), (6.9, 33.0, 6.2), 1.0), ((6.8, 32.7, 6.1), (6.9, 35.0, 6.0), .75), ((6.9, 34.7, 6.0), (6.1, 36.4, 5.2), .5))): M.bar(H, f'ab_hornb{k}', p, q, w, w, sl(3.4 + .3 * k), Z, None, ext=.12, dens=4)
    torch(M, H, 'ab_tip', (5.9, 38.2, -5.3), 1.5, 2.5, 3, 1); g = V(0, 24.0, 5.95); M.mirror(s); gem(M, H, 'ab_nape', (0, 26.6, 6.0), 3.0, 4.0, 1.3, base.SV, base.GL, z=1, back=.5)
def chestplate(M):
    B, A = 'body', 'right_arm'; paintof(M, ['robe', 'rear', 'tabard'], stitch); paintof(M, ['wide'], lambda p: stitch(p, 9)); paintof(M, ['pad_a', 'pad_b', 'pad_c'], lambda p: cracked(p, 2.6, .15, 6, .4))
    def collar(p):
        """首布の下の縁に白銀の刺しゅう"""
        return stitch(p, 1, ('north',))
    paintof(M, ['neck_g'], collar); s = len(M.cubes)
    # 肩: 爪が1本ずつ増える
    for k, (z, L) in enumerate(((-2.6, 1.7), (0, 2.3), (2.6, 1.7))): M.bar(A, f'ab_claw{k}', (10.6, 21.2, z), (11.4 + L * .5, 22.6, z * 1.1), .75, .5, sl(3.3), (0, 0, 1), dens=4); M.bar(A, f'ab_clawt{k}', (11.3 + L * .5, 22.4, z * 1.1), (11.0 + L * .5, 22.6 + L, z * 1.16), .5, .5, sl(4.2), (0, 0, 1), dens=4)
    M.mirror(s)
    # 背: 白銀の輪と、その左右に浮く人魂2つ (胸の火と同じ骨なので、火のゆらぎに合わせてふわりと動く)
    c = V(0, 18.2, 7.4)
    def ring(q):
        """欠けた光輪: 下が太い三日月、上は切れて、まん中に魂の火"""
        if q.face not in NS: return None
        x, y = q.x, q.y - c[1]; r, r1 = math.hypot(x, y), math.hypot(x, y - .75); a = abs(math.degrees(math.atan2(x, y)))
        u = (y + 1.7) / 3.6; w = 1.05 * (math.sin(math.pi * (u * 1.35 + .15)) if u < .26 else max(0, 1 - (u - .26) / .74) ** .72) if 0 <= u <= 1 else -1
        if abs(x - .2 * math.sin(u * 4.6) * u) < w: return glow(base.GL, 4.6 - 2.6 * u - 1.2 * abs(x))
        if r < 3.3 and r1 > 2.65 and a > 26: return ramp(base.SV, 4.3 if r > 3.0 else 2.4 if r1 < 2.9 else 3.4)
        k = round(a / 38) * 38; d = abs(a - k) * math.pi / 180 * r; L = 4.3 if k in (76, 152) else 3.9; return glow(base.GL, 3.8 - (r - 3.3)) if 3.3 <= r < L and d < .55 * (L - r) and a > 30 else None
    ring.holes = True; M.C(B, 'ab_halo', c - V(4.25, 4.25, .25), c + V(4.25, 4.25, .25), ring, dens=4)
    wisp(M, 'heart', 'ab_soul_r', (5.8, 19.0, 7.0), 2.0, 4.5, 1); wisp(M, 'heart', 'ab_soul_l', (-5.8, 15.6, 7.0), 2.0, 4.5, 3)
def leggings(M):
    paintof(M, ['over', 'skirt', 'apron', 'apron_b'], stitch); s = len(M.cubes); g = V(3.6, 9.2, -4.75); M.mirror(s); gem(M, 'body', 'ab_clasp', (0, 11.7, -4.25), 2.5, 3.0, .9, base.SV, base.GL, back=.5); wisp(M, 'lamp_s', 'ab_wisp', (-8.6, 9.0, -1.6), 1.5, 3.0, 2)
def boots(M):
    paintof(M, ['cuff'], lambda p: stitch(p, 2)); A = 'right_leg'; s = len(M.cubes)
    for k, x in enumerate((1.2, 2.55, 3.9)): M.bar(A, f'ab_claw{k}', (x, 1.4, -6.6), (x, 1.1, -7.8), .5, .5, sl(3.8), (0, 1, 0), dens=4)
    M.bar(A, 'ab_heel', (2.45, 2.0, 3.2), (2.45, 3.8, 4.6), .75, .5, sl(3.4), (1, 0, 0), dens=4); M.mirror(s)
K = extend(base, 'abyssal_soulfire', '冥魂の魂火の法衣', dict(helmet=helmet, chestplate=chestplate, leggings=leggings, boots=boots), lambda t: {}, {}, base.L)
if __name__ == '__main__': K.main()
