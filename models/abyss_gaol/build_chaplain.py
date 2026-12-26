#!/usr/bin/env python3
"""鍵番の教誨師 gaol_chaplain: 深い頭巾の奥は魂の火だけ。口は鉄の口枷。頭のうしろに鍵が放射状に並ぶ輪、体のまわりに開いた枷の付いた鎖が浮く。三つ葉の柄の大きな鍵の杖。"""
from gaol import *
M = Model('gaol_chaplain', 128, 2, SH, uvh=96); C, S, bone = M.C, M.S, M.bone
base(M, (0, 8, 0), (0, 11, 0), (0, 17.25, -.5), (4.25, 15.75, 0), (4.75, 12, 0), (2, 8, 0), (2, 4.75, -.2), (2, 1.5, 0), (4.5, 16.5, 0))
for n, z, r in (('front', -3, -5), ('back', 3, 6)): bone(f'cloth_{n}', 'body', (0, 9.25, z), (r, 0, 0))
for s, n in side2(): bone(f'cloth_{n}', 'body', (3.6 * s, 9.25, 0), (0, 0, 7 * s))
RH, LH = np.array([8, 13, -5]), np.array([-4.5, 12, -6]); limb(M, 'right_arm', 'right_forearm', (4.75, 7.75, 0), RH, (1, -.6, .5)); limb(M, 'left_arm', 'left_forearm', (-4.75, 7.75, 0), LH, (-1, -.6, .4)); feet(M, 2, 1.5, lambda s: (2.4 * s, 1.5, -.4 * s), 10)
# ---- 頭巾: 前へ垂れた深い布。中は暗く、二つの火と口枷
def deep(q):
    if q.face != 'north': return VOID
    x, y = abs(q.x), q.y; d = math.hypot((x - 1.55) * 1.0, (y - 21.2) * 1.5)
    if d < .95: return glowc(5.2 - 1.8 * d)
    if 21.2 < y < 23.75 and abs(x - 1.7 - (y - 21.2) * .28) < .45 - .13 * (y - 21.2): return glowc(3 - .9 * (y - 21.2))
    return ramp([VOID, (20, 32, 58)], 1.2 - .35 * d)
C('head', 'dark', (-3, 17.25, -3.75), (3, 24, 1), deep); hd = lambda l=0., k=4: fold(CO_, l, k)
C('head', 'hood_t', (-4, 23.75, -4.75), (4, 25.75, 3.5), hd(.7)); S('head', 'hood_s', (2.75, 17, -4.5), (4.25, 24.25, 3.25), lambda q: au(.2)(q) if q.face == 'north' and q.i % 3 == 0 else hd(.2)(q)); C('head', 'hood_b', (-3.75, 16.75, 2), (3.75, 24.25, 4.25), hd(0)); C('head', 'hood_peak', (-2.75, 24.5, -6.25), (2.75, 26.5, -.5), hd(1.), (9, 0, 0), (0, 25, -3)); C('head', 'hood_tail', (-1.75, 21, 4), (1.75, 25.25, 6.25), hd(-.1), (-22, 0, 0), (0, 25, 4)); C('head', 'hood_rim', (-3.25, 23.1, -5.1), (3.25, 24, -4.25), au(0))
C('head', 'muzzle', (-2.9, 16.75, -5), (2.9, 19.5, -2), hole(gild(irn(.4, False), 1, 'tb', gap=.2), 0, 18, 3)); S('head', 'muz_s', (2.6, 17.5, -4.75), (3.4, 18.75, 1), irn(1.))
# ---- 頭のうしろの鍵の輪
bone('halo', 'head', (0, 21.5, 4.75)); hc = (0, 21.5, 4.75); C('halo', 'hl_ring', (-5.75, 15.75, 4.35), (5.75, 27.25, 5.1), pix(RINGB, AU, .4))
for k in range(7):
    a = -114 + 38 * k; m = KEYA if k % 2 else KEYB; h = len(m) / 2; w = 2.5; C('halo', f'hkey_{k + 1}', (-w / 2, hc[1] + 4.75, hc[2] - .25), (w / 2, hc[1] + 4.75 + h, hc[2] + .25), pix(m[::-1], AU if k % 2 == 0 else IRN, .5), (0, 0, a), hc); share(M, ('hk', k % 2))
# ---- 僧衣: 釣鐘形に重ねた布、紫の襟垂れ
C('chest', 'robe', (-3.75, 10.5, -2.5), (3.75, 16.75, 2.5), hd(.1)); C('chest', 'cape', (-5, 13.75, -3.25), (5, 17.5, 3.25), lambda q: au(.1)(q) if q.j == q.h - 1 and not flat_(q) else fold(VT, -.1, 3.6)(q)); C('body', 'waist', (-3.5, 8.5, -2.4), (3.5, 11.25, 2.4), hd(-.4)); C('body', 'cord', (-3.9, 9.5, -2.9), (3.9, 10.5, 2.9), irn(.9))
C('chest', 'stole', (-1.5, 9, -3.75), (1.5, 15.25, -3), lambda q: au(.2, 0)(q) if edge(q)[0] == 0 or q.j == q.h - 1 else fold(VT, .6, 3)(q)); trinket(M, 'chest', 'stole_key', (0, 15.75, -4), KEYA, AU, l=.6)
C('body', 'skirt', (-3.9, 4, -3), (3.9, 9, 3), hd(-.2)); C('cloth_front', 'sk_f', (-3.5, 1, -3.75), (3.5, 9.25, -3.25), rags(hd(.4), 1, 2, 4, .5, VT)); C('cloth_front', 'sk_ff', (-1.75, .75, -4.1), (1.75, 9.25, -3.6), rags(fold(VT, .5, 3), .75, 1.25, 2, .5, AU)); C('cloth_back', 'sk_b', (-4, .75, 3.25), (4, 9.25, 3.75), rags(hd(.2), .75, 2.25, 9, .5, VT)); S('cloth_right', 'sk_s', (3.75, 1, -3.25), (4.25, 9.25, 3.25), rags(hd(.1), 1, 2, 11, .5, VT))
S('right_leg', 'thigh', (.6, 4.5, -1.5), (3.4, 8, 1.5), hd(-.8)); S('right_shin', 'shin', (.7, 1.25, -1.4), (3.3, 5, 1.4), hd(-.8)); S('right_foot', 'shoe', (.6, 0, -2.75), (3.4, 1.75, 1.75), strap(-.4))
# ---- 腕: 広い袖、手首に枷、鉄の指
S('right_arm', 'arm', (3.2, 11, -1.75), (6.3, 16.5, 1.75), hd(.3)); S('right_forearm', 'sleeve', (2.9, 8.75, -2.25), (6.6, 13, 2.25), lambda q: ramp(VT, 3) if q.j == q.h - 1 and not flat_(q) else VOID if q.face == 'down' and min(edge(q)) > 0 else hd(.4)(q)); S('right_forearm', 'wrist', (3.4, 7.75, -1.5), (6.1, 9, 1.5), irn(1.)); S('right_forearm', 'hand', (3.6, 6.25, -1.25), (5.9, 8, 1.25), irn(.3))
# ---- 鍵の杖: 上に三つ葉の柄 (中に魂の火)、下に歯。+Y が上
H = hold(M, 'staff', 'right_forearm', RH, (.06, 1, .04)); A = lambda n, a, z, p, *r: C('staff', n, H + a, H + z, p, *r)
A('st_shaft', (-.6, -12, -.6), (.6, 9.5, .6), irn(.7)); A('st_col', (-1.1, 6.5, -1.1), (1.1, 8, 1.1), au(.2)); [A(f'st_bit_{k + 1}', (.4, -11.75 + 2.4 * k, -.5), (3.4 - .8 * (k == 1), -10.1 + 2.4 * k, .5), au(.1)) for k in range(2)]; A('st_bit_v', (2.6, -11.5, -.45), (3.5, -8, .45), au(0))
for n, x, y in (('t', 0, 15.6), ('r', 2.7, 11.4), ('l', -2.7, 11.4)): ringz(M, 'staff', f'st_{n}', H + [x, y, 0], 1.9, .8, .9 + .04 * (n == 't'), 6, au(.4, 0), a0=30 if n == 't' else 0)
A('st_heart', (-1, 11.75, -.75), (1, 13.75, .75), jewel_(AU, 1, True)); wisp(M, 'staff', 'st_fire', H + [0, 14.1, 0], 2, 3.5, 4)
# ---- 浮かぶ鎖: 体を囲む弧2本
def orbit(n, r, y, a0, a1, tilt, k):
    b = f'chain_{n}'; bone(b, 'body', (0, y, 0), (tilt, 0, 6)); P = [np.array([r * math.sin(math.radians(a)), y, -r * math.cos(math.radians(a))]) for a in np.linspace(a0, a1, k)]; links(M, b, f'{n}lk_', P, 2, 4)
    for i, (p, q) in enumerate(((P[0], P[1]), (P[-1], P[-2]))): d = unitv(p - q); c = p + d * 2; C(b, f'{n}cf_{i + 1}', c - [2.25, 2.25, .5], c + [2.25, 2.25, .5], pix(MAN, AU if i else IRN, .8), (0, -math.degrees(math.atan2(d[2], d[0])), 0), fl(c))
orbit('a', 8, 13.5, 95, 215, 9, 8); orbit('b', 7.25, 7.5, -125, 20, -8, 8)
import gaol_small as Z; Z.chaplain_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'chaplain', None))
