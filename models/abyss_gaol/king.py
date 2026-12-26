"""看守の巨王の部品: 鉄仮面と王冠 (巨大化した頭にも同じ形を使う)、背の檻、鍵の戦鎚"""
from gaol import *
def sigil(cy, cx=0, D=2):
    """王の印: 鍵穴を抱く冠"""
    A = ['#.....#.....#', '##...###...##', '###.#####.###', '#############', '.###########.', '.............', '....#####....', '...##...##...', '...##...##...', '....#####....', '......#......', '.....###.....']
    b = gild(irn(.3), 1, gap=.08); return mark(b, A, cx, cy, AU, 4.6, D=D)
def face(M, b, c, s=1.):
    """c: 首の付け根の中心 (仮面の下)。幅 12s, 冠の先まで 19.5s。あごの骨 jaw"""
    c = np.array(c, float); V = lambda *v: np.array(v, float) * s; C = lambda n, a, z, p, r=(0, 0, 0), o=None, bn=b, **k: M.C(bn, n, c + V(*a), c + V(*z), p, r, fl(c + V(*o)) if o is not None else None, **k)
    def T(n, a, z, p, r=(0, 0, 0), o=(0, 0, 0), bn=b):
        for g, m in side2(): x, y = mm(g, a, z); C(f'{n}_{m[0]}', x, y, p, (r[0], r[1] * g, r[2] * g), (o[0] * g, o[1], o[2]), bn)
        i = len(M.cubes) - 2; M.cubes[i + 1]['mirror_of'] = i
    def mask(q):
        x, y = abs(q.x - c[0]) / s, (q.y - c[1]) / s
        if q.face == 'north':
            lo = 6.6 + .32 * x
            if 1.5 <= x < 5 and lo <= y < 8.9 + .3 * x: d = math.hypot((x - 3) * .9, y - 8.3); return glowc(5.4 - 1.7 * d) if d < 1.5 else VOID
            if 1.1 <= x < 5.4 and lo - .5 <= y < 9.5 + .3 * x: return ramp(IRN, .2)
            if x < .3 and y > 9.6: return ramp(IRN, .5)
            if abs(x - 3.6 - .25 * math.sin(y * 3)) < .28 and 2.4 < y < 5.8: return ramp(IRN, .4)                                  # 頬の涙の筋
        return irn(.35, True)(q)
    C('mask', (-6, 2.75, -6), (6, 12.5, 4), mask); C('nose', (-.9, 4.75, -7.5), (.9, 9.75, -5.75), irn(.9)); C('nose_l', (-1.4, 4.25, -7.75), (1.4, 5.75, -5.9), irn(.6))
    T('brow', (.4, 9.9, -7.1), (5.9, 11.6, -5.6), irn(1.1), (0, 0, 13), (.5, 10, -6)); T('cheek', (3.6, 2.5, -7), (6.6, 7.25, -3.5), gild(irn(.5, True), 1, gap=.1), (0, -10, 4), (5, 5, -6)); T('temple', (5.75, 4, -4), (7, 12, 3), pl_(.1)); C('hood', (-6.4, 1, 1.5), (6.4, 12.25, 5.25), fold(CO_, -.1, 5)); C('gorget', (-7, -1, -5.25), (7, 1.5, 5.5), gild(pl_(.2), 1, 'tb'))
    # 口: 上あごの落とし格子と、下から突き出す下あご
    C('throat', (-4, -.25, -5), (4, 3.25, 1), lambda q: glowc(3.2 - .5 * abs(q.x - c[0]) / s + (noise(q, 3, 4) - .5) * 2) if q.face == 'north' else VOID); C('lip', (-4.9, 3, -7.1), (4.9, 4.5, -5.25), au(.1)); [C(f'port_{k + 1}', (-3.9 + 1.7 * k, .9 + .35 * (k % 2), -6.9), (-2.9 + 1.7 * k, 3.25, -6), irn(1.4)) for k in range(5)]
    for k in range(1, 5): M.cubes[-k].update(mirror_of=len(M.cubes) - 5 if k in (2, 4) and 0 else None)
    M.bone('jaw', b, fl(c + V(0, 2, .5))); C('jaw_f', (-4.6, -2.25, -7.25), (4.6, .75, -4.75), gild(irn(.5, True), 1, gap=.1), bn='jaw'); T('jaw_s', (4.25, -1.75, -5.75), (6.1, 2.25, 1.25), irn(.2), bn='jaw'); C('chin', (-1.75, -3.5, -7.75), (1.75, -.75, -5.5), hole(irn(.9), c[0], c[1] - 2.1 * s, 3) if s < 2 else irn(.9), bn='jaw'); T('tusk', (2.6, .5, -7), (3.8, 2.4, -6), irn(1.6), bn='jaw')
    # 冠: ひびの入った金の輪、前は鍵の歯の形の尖り
    C('cr_band', (-6.9, 11.75, -7.1), (6.9, 14.25, 5.25), gild(au(.2), 1, 'tb', l=.8, gap=0)); C('cr_vel', (-5.75, 13.5, -5.75), (5.75, 15.75, 4), fold(VT, .3, 4)); C('cr_key', (-2, 11, -8.1), (2, 14.75, -6.75), jewel_())
    def spike(n, x, z, L, w, r=(0, 0, 0)):
        C(n + 'a', (x - w / 2, 13.75, z - .5), (x + w / 2, 13.75 + L * .72, z + .5), au(.2), r, (x, 13.75, z)); C(n + 'b', (x - w / 4, 13.75 + L * .7, z - .35), (x + w / 4, 13.75 + L, z + .35), au(.6, 0), r, (x, 13.75, z))
    spike('cr_c', 0, -6.4, 6.25, 2.6); C('cr_cb1', (-2.4, 16.4, -6.75), (2.4, 17.4, -6.05), au(.3))
    for g, m in side2():
        spike(f'cr_1{m[0]}', 3.4 * g, -6.3, 4, 1.9, (0, 0, -5 * g)); spike(f'cr_2{m[0]}', 6.1 * g, -5.6, 5.4, 2., (0, 0, -9 * g)); spike(f'cr_3{m[0]}', 6.4 * g, -1, 3.8, 1.8, (0, 90, 0)); spike(f'cr_4{m[0]}', 6.1 * g, 3.9, 5, 2., (0, 0, -9 * g)); C(f'cr_bit{m[0]}', *mm(g, (6.9, 16.4, -6), (8.3, 17.4, -5.2)), au(.2), (0, 0, -9 * g), (6.1 * g, 13.75, -5.6)); C(f'cr_g{m[0]}', *mm(g, (3.6, 12.25, -7.6), (5.2, 13.75, -6.9)), jewel_(AU, 0 if s < 2 else 1)); C(f'cr_gs{m[0]}', *mm(g, (6.6, 12.1, -2.25), (7.3, 13.9, .25)), jewel_())
    spike('cr_5', 0, 4.75, 5, 2.2)
def pl_(l=0., **k): return plate(NV_, l, **k)
def cage(M):
    """背の檻: 鳥籠形。中に囚われた魂"""
    B = np.array([0, 40, 9.]); M.bone('cage', 'chest', fl(B), (5, 0, 0)); C = lambda n, a, z, p, *r: M.C('cage', n, B + a, B + z, p, *r)
    C('cg_base', (-9.5, -2, .25), (9.5, 0, 14.5), gild(irn(.5, True), 1, 'tb')); C('cg_base2', (-7.5, -3.75, 2), (7.5, -1.9, 12.75), irn(.1)); C('cg_bars', (-8.5, 0, 1), (8.5, 18, 13.5), barsp(irn(.9), 2, 6, IRN, 18)); C('cg_ring', (-9, 9, .5), (9, 10.25, 14), barsp(irn(1.), 3, 3)); M.cubes[-1]['paint'] = irn(1.)
    M.cubes.pop()
    for n, a, z in (('n', (-9, 8.75, .5), (9, 10.25, 1.5)), ('s', (-9, 8.75, 13), (9, 10.25, 14)), ('e', (8, 8.75, 1.4), (9.05, 10.25, 13.1)), ('w', (-9.05, 8.75, 1.4), (-8, 10.25, 13.1))): C(f'cg_h{n}', a, z, irn(1.))
    for k, (x, z) in enumerate(((8.5, 1), (-8.5, 1), (8.5, 13.5), (-8.5, 13.5))): C(f'cg_post{k + 1}', (x - 1, -.5, z - 1), (x + 1, 18.5, z + 1), irn(.8)); share(M, 'cgp')
    C('cg_r1', (-9.75, 18, 0), (9.75, 19.75, 14.75), gild(irn(.6, True), 1, 'tb')); C('cg_r2', (-7.75, 19.5, 1.75), (7.75, 21.75, 13), pl_(.2)); C('cg_r3', (-5, 21.5, 3.75), (5, 23.5, 11), gild(pl_(.4), 1, 'b')); C('cg_r4', (-2, 23.25, 5.75), (2, 25, 9), au(.2)); M.C('cage', 'cg_loop', fl(B + [-2.75, 24.5, 6.75]), fl(B + [2.75, 30, 8]), pix(circ(11, 2.8), IRN, 1.2))
    for k, (x, z) in enumerate(((9, .75), (-9, .75), (9, 14), (-9, 14))): C(f'cg_sp{k + 1}', (x - .8, 19.5, z - .8), (x + .8, 23.5, z + .8), irn(1.5)); share(M, 'cgs')
    C('cg_lock', (-2.5, 6.5, 13.9), (2.5, 12.5, 16), hole(gild(irn(.8), 1), 0, B[1] + 9.6, 5, faces=('south',)))
    for k, (x, y, z, w, h) in enumerate(((3.5, 2.5, 6, 6, 9), (-3.75, 5.6, 8.65, 5, 8), (.5, 9.7, 9.2, 4, 6))):
        n = f'soul_{k + 1}'; p = B + [x, y, z]; M.bone(n, 'cage', fl(p)); wisp(M, n, f's{k}', p, w, h, 3 * k + 1); M.C(n, f'soulf_{k + 1}', fl(p + [-w * .28, h * .12, -w * .3]), fl(p + [w * .28, h * .5, w * .3]), eyesp(p[0], p[1] + h * .36, k))
    # 檻と肩から真下へ垂れる鎖。先に開いた枷
    for k, (x, y, z, L) in enumerate(((8.5, 38, 21, 17), (-8.5, 38, 21, 21), (3, 37, 20.5, 24), (-3.5, 37, 20.5, 14), (21.5, 40.5, 5.5, 13), (-21.5, 40.5, 5.5, 16))):
        n = f'hang_{k + 1}'; q = hang(M, n, 'chest' if k < 4 else ('right_pauldron' if x > 0 else 'left_pauldron'), (x, y, z)); links(M, n, f'h{k + 1}_', [q, q - [0, L, 0]], 3, 5, .75); trinket(M, n, f'h{k + 1}_o', q - [0, L - .75, 0], circ(13, 2.8, (100, 150)), AU if k in (1, 2) else IRN, (0, 40 * k, 0), 1., t=1.25)
def eyesp(cx, cy, k):
    """魂の顔: 白い地に黒い目と口"""
    def f(q):
        if q.face in ('up', 'down'): return None
        a = q.i - (q.w - 1) / 2; j = q.j / q.h
        if .28 < j < .52 and 1 <= abs(a) < 2.6: return VOID
        if .66 < j < .92 and abs(a) < 1.2: return VOID
        return glowc(4.8 - 1.2 * abs(a) / q.w * 2 - .8 * j)
    return f
def hammer(M, RH):
    """鍵の戦鎚: +Y が頭、+X が打つ面"""
    H = hold(M, 'hammer', 'right_forearm', RH, (.02, 1, .03), (0, 0, 1)); A = lambda n, a, z, p, *r: M.C('hammer', n, H + a, H + z, p, *r); ir = irn
    A('hm_shaft', (-1.4, -19, -1.4), (1.4, 27, 1.4), lambda q: ramp(AU, 3.8) if q.j % 23 < 2 and not flat_(q) else ir(.3)(q)); A('hm_grip', (-1.75, -6.5, -1.75), (1.75, 6.5, 1.75), strap(.2, stud=4)); [A(f'hm_col{k + 1}', (-2.3, y, -2.3), (2.3, y + 1.75, 2.3), au(.1)) for k, y in enumerate((-8, 6.25, 11.5))]
    ringz(M, 'hammer', 'hm_bow', H + [0, -24, 0], 4.25, 2, 2.25, 8, gild(irn(.8), 1, 'tb', gap=.08), a0=22.5); A('hm_bowg', (-1.5, -25.5, -.9), (1.5, -22.5, .9), jewel_(AU, 1, True)); A('hm_bowt', (-.5, -22.6, -.5), (.5, -19.6, .5), irn(1.)); A('hm_bowb', (-.5, -28.6, -.5), (.5, -25.4, .5), irn(1.))
    # 頭: 鍵の歯。3段の歯と、それをつなぐ打つ面
    A('hd_core', (-3.25, 13, -3.75), (3.25, 31, 3.75), gild(irn(.3, True), 2, gap=.1)); [A(f'hd_t{k + 1}', (3, y, -d), (x, y + h, d), gild(pl_(.25), 1, gap=.12)) for k, (y, h, x, d) in enumerate(((13.75, 4.75, 12, 3.5), (20, 4, 9.5, 3.1), (25.5, 4.75, 12, 3.5)))]
    A('hd_face', (11, 12.75, -4.25), (15, 31.25, 4.25), gild(irn(.5, True), 2, gap=.1)); A('hd_edge', (14.75, 14.25, -3.25), (16.25, 29.75, 3.25), irn(1.2)); [A(f'hd_stud{k + 1}', (16, y, -1), (18, y + 2, 1), irn(1.6)) for k, y in enumerate((15.75, 21, 26.25))]
    A('hd_b1', (-7, 16.5, -2.75), (-3, 27.5, 2.75), gild(pl_(.1), 1)); A('hd_b2', (-9.75, 18.75, -2), (-6.75, 25.25, 2), irn(.8)); A('hd_b3', (-13, 20.75, -1), (-9.5, 23.25, 1), irn(1.4)); A('hd_top', (-2.25, 30.75, -2.25), (2.25, 33.5, 2.25), au(.2)); A('hd_sp', (-1.1, 33.25, -1.1), (1.1, 37.5, 1.1), irn(1.4)); A('hd_sp2', (-.5, 37.25, -.5), (.5, 39.5, .5), irn(1.8))
    A('hd_hole', (-2.75, 18.25, -4.75), (2.75, 26, 4.75), hole(au(0, 0), H[0], H[1] + 22.1, 7, faces=('north', 'south'), rim=AU))
