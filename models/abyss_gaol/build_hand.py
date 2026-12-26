#!/usr/bin/env python3
"""巨大化した巨王の手 gaoler_hand_right / gaoler_hand_left (幅48、手首から指先まで64、前腕32)。原点は手首。手のひらは下、指先が -Z。静止時は床に置いて力を抜いた形 (下面 y=0)。
使い方: build_hand.py [--left]。左は右の鏡写しに、鎖を巻いた前腕と千切れた枷。"""
from giant import *
LEFT = '--left' in sys.argv; sg = -1 if LEFT else 1; M = Model('gaoler_hand_' + ('left' if LEFT else 'right'), 512, 2, SH, uvh=128); pl = pl_; bone_ = M.bone
def bone(n, p, o, r=(0, 0, 0)): bone_(n, p, (o[0] * sg, o[1], o[2]), (r[0], r[1] * sg, r[2] * sg))
def C(b, n, a, z, p, r=(0, 0, 0), o=None): a, z = mm(sg, a, z); M.C(b, n, a, z, p, (r[0], r[1] * sg, r[2] * sg), None if o is None else (o[0] * sg, o[1], o[2]))
bone('root', None, (0, 0, 0)); bone('arm', 'root', (0, 10, 32)); bone('hand', 'arm', (0, 9, 0))
# ---- 前腕: 裂けた布、篭手、大きな枷
C('arm', 'sleeve', (-13, 1.5, 3), (13, 20, 32), fold(CO_, -.2, 7)); C('arm', 'sleeve_b', (-14.5, .75, 21), (14.5, 21.5, 31.5), fold(VT, -.3, 6)); C('arm', 'vamb', (-11, 19, 10), (11, 23, 28), burn(gild(pl(.3), 2, gap=.12), [[(-11, 24), (-5, 21), (-6, 16), (0, 14)], [(11, 19), (6, 17), (5, 12)]], face='up'))
for x, n in ((12, 'r'), (-15.5, 'l'))[:1 if LEFT else 2]: C('arm', 'vs_' + n, (x, 4, 11), (x + 3.5, 17.5, 28), gild(pl(.1), 2, gap=.12))
C('arm', 'cuff', (-16, .75, -2.5), (16, 21.75, 9.5), gild(irn(.35, True), 2, gap=.08)); C('arm', 'cuff_a', (-17, .25, -4), (17, 22.75, -1), irn(1.)); C('arm', 'cuff_b', (-17, .25, 7.5), (17, 22.75, 10.5), irn(.8)); C('arm', 'cuff_lk', (-5.5, 21, -2), (5.5, 27, 9), gild(irn(.8, True), 1)); C('arm', 'cuff_lf', (-4.5, 21.5, -3.75), (4.5, 26.75, -1.9), hole(irn(1.1), 0, 24.1, 5)); C('arm', 'cuff_ls', (-3, 26.5, 1), (-1.25, 31, 5), irn(1.2)); C('arm', 'cuff_lt', (1.25, 26.5, 1), (3, 31, 5), irn(1.2)); C('arm', 'cuff_lb', (-3, 30, 1.25), (3, 32, 4.75), irn(1.4))
for x, n in ((16, 'r'), (-19, 'l')): C('arm', 'cuff_h' + n, (x, 6, .5), (x + 3, 15.5, 6.5), irn(.6, True)); C('arm', 'cuff_p' + n, (x + (.75 if x > 0 else .5), 5, 2.25), (x + (2.5 if x > 0 else 2.25), 16.5, 4.75), au(.4))
if LEFT:
    for k in range(3): z = 13.5 + 5.5 * k; links(M, 'arm', f'wrap{k + 1}_', [(-15.9, 10, z), (-12.5, 23.6, z + .5), (12.5, 23.6, z + 1), (15.9, 10, z + 1.5)], 4, 7, 1.)
q = np.array([18.5 * sg, 4.5, 3.5]); bone('chain', 'arm', (18.5, 4.5, 3.5));
links(M, 'chain', 'ch_', [q, q + [2.5 * sg, -1.7, -6], q + [3 * sg, -1.8, -18]], 4, 6.5, 1.); trinket(M, 'chain', 'ch_o', q + [2.5 * sg, -3.2, -23], circ(13, 2.8, (100, 150)), IRN, (90, 20 * sg, 0), .8, t=1.5, s=2, top=False)
# ---- 手の甲と手のひら。手のひらには光る鍵穴の烙印
def palmp(q):
    if q.face != 'down': return ramp(LTH, 1.6)
    K = HOLE[11]; i, j = math.floor((q.x * sg - 2) * 1.0 + 5.5), math.floor((q.z + 19.5) * 1.0 + 8.5); on = lambda i, j: 0 <= j < 17 and 0 <= i < 11 and K[j][i] == '#'; r = math.hypot(q.x * sg - 2, q.z + 23)
    if on(i, j): return glowc(5.2 - .3 * r + (rnd(q.i, q.j, 3) - .5) * .4)
    if any(on(i + a, j + b) for a in (-1, 0, 1) for b in (-1, 0, 1)): return VOID
    e = min(q.i, q.w - 1 - q.i, q.j, q.h - 1 - q.j)
    if e == 2: return ramp(LTH, 4.2 if (q.i + q.j) % 4 < 2 else .6)
    return ramp(LTH, 2.3 + (noise(q, 6, 4) - .5) * 1.6 + (1. if e < 2 else 0) - (.9 if (q.i + q.j) % 22 == 0 or (q.i - q.j) % 22 == 0 else 0))
C('hand', 'wrist', (-11.5, 3, -7), (11.5, 17, 4), lambda q: seam(3)(q) if q.face in ('up', 'east', 'west') else VOID); C('hand', 'palm', (-17, 2, -33), (20.5, 13, -4), irn(-.4)); C('hand', 'pad', (-14, .5, -31), (18, 2.5, -8), palmp); C('hand', 'pad_t', (-19.5, 1, -19), (-10, 9, -5), irn(-.1))
C('hand', 'back', (-15, 12.5, -31), (18.5, 16.5, -6), burn(gild(irn(.35, True), 2, gap=.08), [[(-15, -26), (-10, -24), (-11, -18), (-8, -15)], [(18.5, -12), (13, -14), (12, -20), (15, -24)]], face='up')); C('hand', 'back_p', (-8, 16, -27), (11, 18.5, -9), gild(pl(.35), 2)); C('hand', 'gem', (-3, 18, -23), (6, 20.5, -13), lambda q: gemv(.2)(q) if q.face == 'up' and 1 < q.i < q.w - 2 and 1 < q.j < q.h - 2 else au(.5, 0)(q))
FG = (('index', -12.5, 28, 8.5), ('middle', -3, 31, 9), ('ring', 6.8, 28.5, 8.5), ('little', 16, 22.5, 7.5))
for k, (n, x, L, w) in enumerate(FG): C('hand', f'kn_{n}', (x - w / 2 - .4, 9.5, -34.5 + abs(k - 1) * .8), (x + w / 2 + .4, 18.25 - .3 * k, -27), gild(irn(.8, True), 1, gap=.06)); C('hand', f'ks_{n}', (x - 1.75, 17.5, -33 + abs(k - 1) * .8), (x + 1.75, 21.5 - .3 * k, -29), irn(1.5)); C('hand', f'kt_{n}', (x - .8, 21 - .3 * k, -32 + abs(k - 1) * .8), (x + .8, 23.5 - .3 * k, -30), au(.6, 0))
def finger(n, x, L, w, z0, y0, h, rots, parent='hand', ry_=0.):
    """関節ごとに骨を分けた指。関節のすき間から魂の火が漏れる"""
    p, z, y = parent, z0, y0
    for k, f in enumerate((.42, .32, .26)):
        l = L * f; b = f'{n}_{k + 1}'; bone(b, p, (x, y, z), (rots[k], ry_ if k == 0 else 0, 0)); w_, h_ = w - .8 * k, h - 1. * k; a = lambda *v: (x + v[0], y + v[1], z + v[2])
        C(b, b + '_j', a(-w_ / 2 + .9, -h_ / 2 + .8, -2), a(w_ / 2 - .9, h_ / 2 - .6, 2.2), seam(3.9)); C(b, b + '_c', a(-w_ / 2, -h_ / 2, -l + .9), a(w_ / 2, h_ / 2 - .5, -1.2), irn(.1 + .15 * k)); C(b, b + '_p', a(-w_ / 2 - .5, h_ / 2 - 2.75, -l + 1.6), a(w_ / 2 + .5, h_ / 2 + .75, -1.8), gild(pl(.45 - .1 * k), 1, gap=.08))
        if k == 2: C(b, b + '_n', a(-w_ / 2 + .6, -h_ / 2 + .6, -l - 2.2), a(w_ / 2 - .6, h_ / 2 - .2, -l + 1.4), irn(1.1)); C(b, b + '_t', a(-1.4, -h_ / 2 + .9, -l - 4.2), a(1.4, h_ / 2 - 1.6, -l - 1.8), irn(1.7))
        else: C(b, b + '_k', a(-w_ * .28, h_ / 2 + .2, -l - .6), a(w_ * .28, h_ / 2 + 2.1, -l + 3), irn(1.3))
        p, z = b, z - l
for n, x, L, w in FG: finger(n, x, L - 4.2, w, -33.5 + (.8 if n in ('index', 'ring') else 2.2 if n == 'little' else 0), 9.4, 8, (6, -20, -20) if n != 'little' else (4, -20, -22))
finger('thumb', -18.5, 21, 8, -13, 6.8, 7.5, (3, -9, -10), ry_=24.)
C('ring_1', 'band', (1.7, 4.6, -41), (11.9, 14.9, -37.5), au(.3)); C('ring_1', 'band_g', (4.3, 14.4, -42), (9.3, 17.4, -36.5), lambda q: gemv(.4)(q) if q.face == 'up' and 0 < q.i < q.w - 1 and 0 < q.j < q.h - 1 else au(.6, 0)(q))
import gaol_giant as Z; Z.hand_fx(M, sg)
if __name__ == '__main__': finish(M, (lambda M: Z.hand(M, sg)) if hasattr(Z, 'hand') else None)
