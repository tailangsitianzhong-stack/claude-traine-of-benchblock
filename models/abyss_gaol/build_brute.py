#!/usr/bin/env python3
"""鉄枷の巨漢 gaol_brute: 首に鉄張りの首かせ板をはめられた太った囚人。逆さの鉄鍋の兜、左右で大きさの違う覗き穴。前腕を丸ごと覆う箱のような枷、胸の鎖を留める大錠、鎖で引きずる大鉄球。"""
from gaol import *
M = Model('gaol_brute', 256, 2, SH, uvh=128); C, S, bone = M.C, M.S, M.bone; hd = hide_
base(M, (0, 10, 0), (0, 14.5, 0), (0, 26.5, -2.5), (8.75, 23, 0), (10.25, 16.5, 0), (4, 10, 0), (4, 6, -.25), (4, 2.25, 0), (8.5, 23.5, 0))
for n, z, r in (('front', -5.5, -4), ('back', 5, 5)): bone(f'cloth_{n}', 'body', (0, 10.5, z), (r, 0, 0))
RH, LH = np.array([13.75, 9.75, -5]), np.array([-13.25, 9.25, -4]); limb(M, 'right_arm', 'right_forearm', (10.75, 8, 0), RH, (1, -.2, .8)); limb(M, 'left_arm', 'left_forearm', (-10.75, 8, 0), LH, (-1, -.2, .8)); feet(M, 4, 2.25, lambda s: (5.2 * s, 2.25, -.5 * s), 18)
# ---- 兜: 逆さの鉄鍋。大小の穴、下に鍵穴
def pot(q):
    if q.face == 'north':
        for x, y, r in ((1.9, 30.4, 1.35), (-1.9, 30.1, .95)):
            d = math.hypot(q.x - x, q.y - y)
            if d < r: return glowc(5.2 - 2.4 * (d / r) ** 2)
            if d < r + .6: return ramp(IRN, .2 if q.y > y - r * .6 else 4)
        if 27.25 <= q.y < 28.4 and abs(q.x) < 2.75 and int(q.x * 2 + 40) % 2 == 0: return VOID
    return irn(.15, True)(q)
C('head', 'pot', (-4.25, 26.25, -6.5), (4.25, 32.75, 1.5), pot); C('head', 'pot_t', (-3.25, 32.5, -5.5), (3.25, 34, .5), irn(.6)); C('head', 'rim', (-4.75, 31.5, -7), (4.75, 32.5, 2), au(0)); C('head', 'ear_', (-5.25, 28, -3.5), (5.25, 29.75, -1.5), irn(1.)); S('head', 'grip', (1, 33.75, -3), (1.75, 35.5, -2), irn(1.2)); C('head', 'grip_t', (-1.75, 35, -3), (1.75, 35.75, -2), irn(1.5))
for k in range(3): C('head', f'pspk_{k + 1}', (-3.6 + 2.85 * k, 25.4, -6.9), (-2.1 + 2.85 * k, 27, -6), irn(1.3))
# ---- 首かせ: 二枚の厚板を鉄で締めたもの
wd = lambda l=0.: grain([(24, 18, 30), (40, 30, 44), (60, 46, 62), (84, 66, 82), (110, 90, 104)], l)
def yoke(q):
    if q.face in ('north', 'south') and abs(q.y - 24.75) < .3: return VOID
    return wd(.6)(q)
C('chest', 'yoke', (-10.25, 23.25, -7.5), (10.25, 26.25, 4), yoke); S('chest', 'yoke_b', (6.5, 22.9, -7.9), (8.5, 26.6, 4.4), irn(.7, True)); C('chest', 'yoke_lock', (-1.75, 22.5, -8.75), (1.75, 25.75, -7), hole(gild(irn(.8), 1, gap=.1), 0, 24.1, 3)); S('chest', 'yoke_e', (10, 23.6, -5.5), (11, 25.9, 2), au(.1))
# ---- 胴: 肉の厚い腹、縫い目、×に掛けた鎖と大錠
C('chest', 'belly', (-8, 13, -5.5), (8, 21.5, 5), hd(0, scar=.9)); C('chest', 'gut', (-6.5, 12.25, -7.25), (6.5, 19, -5), lambda q: ramp(HID, .6) if q.face == 'north' and (math.hypot(q.x, q.y - 13.4) < .6 or abs(q.y - 14.5 - .03 * q.x ** 2) < .28 and abs(q.x) > 3) else hd(.5)(q)); C('chest', 'torso', (-8.5, 18.5, -4.75), (8.5, 24, 4.75), hd(.1)); S('chest', 'pec', (.4, 18.75, -6), (7.25, 23, -4.5), hd(.4)); C('chest', 'back', (-7, 14.5, 4.5), (7, 23, 6.5), hd(.1, scar=.9)); C('chest', 'spine', (-1.25, 14, 6), (1.25, 23.5, 7.25), hd(.7, 2))
for s, n in side2(): links(M, 'chest', f'cc{n[0]}_', [(7.6 * s, 22.75, -6.4), (0, 17.4, -8), (-7.75 * s, 12.5, -6.4)], 2.5, 4.25, .5); links(M, 'chest', f'cb{n[0]}_', [(7.4 * s, 22.5, 6.9), (0, 18, 7.9), (-7.6 * s, 13, 6.4)], 2.5, 4.25, .5)
C('chest', 'padlock', (-2.75, 14.25, -9.75), (2.75, 19, -8), hole(gild(irn(.5), 1), 0, 16.6, 5, v=4.8)); S('chest', 'pl_s', (1, 18.75, -9.25), (2, 20.75, -8.5), irn(1.2)); C('chest', 'pl_t', (-2, 20.25, -9.25), (2, 21.25, -8.5), irn(1.4))
C('body', 'hips', (-7.25, 9, -5), (7.25, 13.5, 5), fold(CO_, 0, 4)); C('body', 'belt', (-8.4, 11, -6), (8.4, 13, 5.75), strap(.4)); C('body', 'buckle', (-2, 10.25, -7), (2, 13.75, -5.75), jewel_()); C('cloth_front', 'flap_f', (-4.25, 3.5, -6), (4.25, 11, -5.5), rags(fold(VT, .1, 4.5), 3.5, 2.5, 3, .5, AU)); C('cloth_back', 'flap_b', (-5.5, 3.5, 5), (5.5, 11, 5.5), rags(fold(CO_, .4, 4.5), 3.5, 3, 5, .5))
q = hang(M, 'keys', 'body', (-7.6, 11.5, -5.5)); keyring(M, 'keys', 'key', q)
# ---- 腕: 太い二の腕と、箱のような大枷
S('right_pauldron', 'sh', (7.25, 19.25, -3.75), (13.25, 24.25, 3.75), mark(hd(.35), TALLY, 10.5, 21.75, v=.3)); S('right_arm', 'arm', (7.5, 14.5, -3), (13, 21, 3), hd(0)); S('right_forearm', 'elbow', (7.75, 14, -2.75), (12.75, 17.25, 2.75), hd(-.2))
S('right_forearm', 'box', (6.5, 7.5, -4.25), (14.75, 14.75, 4.25), irn(.1, True)); [S('right_forearm', f'box_{n}', (6, y, -4.75), (15.25, y + 1.5, 4.75), p) for n, y, p in (('t', 13.5, gild(irn(.9), 1, 'tb')), ('b', 7, gild(irn(.7), 1, 'tb')))]; S('right_forearm', 'hinge', (14.5, 8.75, -1.25), (16, 13.25, 1.25), au(.1)); S('right_forearm', 'boxlock', (8.6, 9.25, -5.4), (12.6, 13, -4), hole(irn(.7), 10.6, 11.1, 3, rim=IRN)); S('right_forearm', 'fist', (7.75, 4.75, -2.9), (13.5, 7.75, 2.9), hd(.3)); S('right_forearm', 'thumb', (7.25, 5, -3.75), (9.25, 7.5, -2.25), hd(.6))
S('right_forearm', 'loop', (15.4, 9.75, -1), (17.4, 12.25, 1), lambda q: irn(1.4)(q) if min(edge(q)) < 1 else VOID)
# ---- 脚: 裸足に足枷
S('right_leg', 'thigh', (.5, 5.5, -3.75), (8, 10.5, 3.75), fold(CO_, .1, 4)); S('right_shin', 'shin', (1, 1.75, -3), (7.25, 6.5, 3), hd(-.1)); S('right_shin', 'cuffrag', (.6, 4.25, -3.4), (7.6, 7, 3.4), rags(fold(CO_, .5, 3), 4.25, 1.5, 8, .5)); S('right_shin', 'shackle', (.75, 2.25, -3.5), (7.5, 4.25, 3.5), irn(.9, True)); S('right_foot', 'foot', (.6, 0, -4), (7.4, 2.75, 3.25), hd(.1)); [S('right_foot', f'toe_{k + 1}', (.7 + 2.25 * k, 0, -5.75), (2.75 + 2.25 * k, 1.9, -3.75), hd(.7 - .3 * (k % 2))) for k in range(3)]
# ---- 鉄球と鎖 (世界に置く骨。鎖は輪ごとの骨)
BC = np.array([17.5, 5.5, 9.5]); bone('ball', 'root', fl(BC)); R = 5.5
def bp(q):
    n = unitv(np.array([q.x, q.y, q.z]) - BC + 1e-6); k = float(n @ unitv((.4, .8, -.5))); c = cracks(q, 9, 3)
    if c < .22 and min(edge(q)) > 0: return glowc(2.6 + 1.6 * rnd(q.i // 2, q.j // 2))
    if c < .7: return ramp(IRN, .3)
    return ramp(IRN, 2.4 + 1.9 * k + (rnd(q.i, q.j, q.n) - .5) * .5 + bev(q) * .3)
for n, v in enumerate(((11, 5, 5), (5, 11, 5), (5, 5, 11), (9, 9, 4), (4, 9, 9), (9, 4, 9), (7.5, 7.5, 7.5))): C('ball', f'ball_{"abcdefg"[n]}', BC - np.array(v) / 2, BC + np.array(v) / 2, bp)
for k, (d) in enumerate(((1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1), (0, 1, 0), (0, -1, 0))):
    if d == (0, -1, 0): continue
    seg(M, 'ball', f'bspk_{k + 1}', BC + np.array(d) * 5, BC + np.array(d) * 7, 1.75, 1.75, irn(1.6), (0, 0, 1) if not d[2] else (0, 1, 0), 0)
C('ball', 'bloop', BC + [-1.75, 6.25, -.5], BC + [1.75, 9.25, .5], lambda q: irn(1.5)(q) if min(edge(q)) < 2 or flat_(q) else None); M.cubes[-1]['paint'].cut = True
H = hold(M, 'right_hand_', 'right_forearm', RH + [0, -1.5, 0], (0, 1, 0)); NL = 7; LK = 3.25
for k in range(NL): bone(f'chain_{k + 1}', 'root', (0, 12 + .001 * k, 0)); C(f'chain_{k + 1}', f'clk_{k + 1}', (-1.25, 12, -.25), (1.25, 16, .25), linkf(IRN, .3), (0, 45 if k % 2 else -45, 0), (0, 12, 0)); share(M, 'clk')
import gaol_big as Z; Z.brute_rest(M, NL, LK, world(M, 'right_hand_')[1], BC); Z.brute_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'brute', None))
