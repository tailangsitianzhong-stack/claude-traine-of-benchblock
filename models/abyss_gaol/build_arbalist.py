#!/usr/bin/env python3
"""牢番の弩兵 gaol_arbalist: 頭が格子窓の見張り塔 (ひさしの付いた四角い兜)。背に牢の扉を背負い、鉄の弓の大弩を両手で構える。"""
from gaol import *
M = Model('gaol_arbalist', 128, 2, SH, uvh=96); C, S, bone = M.C, M.S, M.bone
base(M, (0, 8.25, 0), (0, 10.75, 0), (0, 17.25, 0), (5.25, 15.5, 0), (5.75, 11.75, 0), (2.6, 8.25, 0), (2.6, 5, -.2), (2.6, 1.75, 0), (5.5, 16.25, 0))
for n, z, r in (('front', -3, -3), ('back', 3, 4)): bone(f'cloth_{n}', 'body', (0, 8.75, z), (r, 0, 0))
RH, LH = np.array([2.75, 11.2, -6.25]), np.array([-1.5, 11.1, -7.25]); limb(M, 'right_arm', 'right_forearm', (6, 7.25, 0), RH, (1, -.5, .7)); limb(M, 'left_arm', 'left_forearm', (-6, 7.25, 0), LH, (-1, -.8, .2)); feet(M, 2.6, 1.75, lambda s: (3.4 * s, 1.75, -.9 * s), 16)
# ---- 兜: 見張り塔。窓の奥一面が魂の火で、手前に鉄格子。ひさしと低い屋根
def tower(q):
    if q.face == 'north' and 19.25 <= q.y < 23.5 and abs(q.x) < 3.25: return glowc(4.9 - .55 * math.hypot(q.x * .8, q.y - 21) - (1.2 if q.y > 23 else 0) + (noise(q, 2.4, 4) - .5) * 1.5)
    if q.face in ('east', 'west') and 19.75 <= q.y < 22.75 and abs(q.z) < .8 : return VOID if abs(q.z) > .3 else glowc(2.4)
    return gild(plate(NV_, .1), 1, 'bs')(q)
C('head', 'tower', (-4.25, 16.75, -4), (4.25, 25, 4), tower)
def grid(q):
    if flat_(q): return irn(.6)(q)
    e, t, b = edge(q); x = q.i if q.face == 'north' else q.w - 1 - q.i
    if min(e, t, b) < 1: return irn(1.)(q)
    return ramp(IRN, 5 - 1.4 * (x % 4)) if x % 4 in (3, 0) and 1 < x < q.w - 2 else None
C('head', 'bars', (-4, 18.5, -4.75), (4, 24.25, -4.25), cut(grid)); C('head', 'sill', (-4.5, 17.5, -5.25), (4.5, 18.75, -3.75), irn(.9, True)); C('head', 'lintel', (-4.5, 23.75, -5.5), (4.5, 25.25, -3.75), au(0)); C('head', 'eave', (-5.25, 25, -5), (5.25, 26, 5), irn(.6, True)); C('head', 'roof', (-3.75, 25.9, -3.5), (3.75, 27.25, 3.5), plate(NV_, .5, False)); C('head', 'ridge', (-1.5, 27, -2), (1.5, 28.25, 2), au(.2))
S('head', 'corner', (3.9, 16.25, -4.6), (4.9, 25.1, -3.5), irn(.8)); C('head', 'gorget', (-3.75, 15.75, -3.5), (3.75, 17.25, 3.5), fold(VT, -.6))
# ---- 胴: 綿入れの胴着に、角ばった胸板。太矢の帯
C('chest', 'torso', (-4.75, 10.25, -2.75), (4.75, 16.5, 2.75), quilt(CO_, .3)); C('chest', 'breast', (-4, 12, -3.75), (4, 16.25, -2.5), gild(plate(NV_, .2), 1, gap=.25)); C('body', 'hips', (-4.25, 7.75, -2.6), (4.25, 10.75, 2.6), quilt(CO_, 0)); C('body', 'belt', (-4.9, 9, -3.2), (4.9, 10.5, 3.2), strap(.4)); C('body', 'lock', (-1.25, 8.25, -4), (1.25, 10.75, -3), hole(irn(.9), 0, 9.5, 3))
C('chest', 'bando', (-1.1, 9, -4.1), (1.1, 18, 3.4), strap(.4), (0, 0, -42), (0, 13.5, 0))
for k in range(3): C('chest', f'bolt_{k + 1}', (-.5, 11.25 + 2.1 * k, -4.9), (.5, 14 + 2.1 * k, -3.9), lambda q: ramp(AU, 4.4) if q.j < 2 else irn(1.)(q), (0, 0, -42), (0, 13.5, 0)); share(M, 'blt')
C('cloth_front', 'flap_f', (-3, 3, -3.25), (3, 8.75, -2.75), rags(fold(VT, .2, 4), 3, 1.75, 2, .5, AU)); C('cloth_back', 'flap_b', (-4.25, 3, 2.75), (4.25, 8.75, 3.25), rags(fold(CO_, .3), 3, 2, 6, .5)); S('body', 'tasset', (3.75, 4.5, -2.5), (5.5, 9.25, 2.5), gild(plate(NV_, 0, False), 1, 'b'), (0, 0, 8), (4.25, 9, 0))
# ---- 背の扉: 鉄枠と蝶番、格子窓、輪の取っ手
bone('door', 'chest', (0, 14, 3), (-5, 0, 0))
def door(q):
    if q.face in ('north', 'south'):
        x, y = q.x, q.y
        if abs(x) < 2.5 and 16 <= y < 20: return irn(1.8)(q) if .5 < abs(x) % 1.67 < 1.1 or abs(y - 18) < .3 else VOID
        if edge(q)[0] < 2 or min(edge(q)[1:]) < 2 or abs(y - 14.25) < .8 or abs(y - 7.75) < .8: return ramp(IRN, 5.4) if (q.i % 5 == 2 and (q.j + 1) % 13 < 3 and rnd(q.i, 3) > .2) else irn(.3)(q)
        return ramp(CO_, 1.5 + 1.2 * rnd(q.i // 3, 5) - (1.2 if q.i % 3 == 0 else 0) + (rnd(q.i, q.j // 5, 4) - .5) * .6)
    return irn(.4)(q)
C('door', 'slab', (-5.5, 5.25, 3.5), (5.5, 22, 5), door)
for k, y in enumerate((7, 13.5)): C('door', f'hinge_{k + 1}', (2, y, 4.8), (6.25, y + 1.5, 5.6), au(.1)); C('door', f'pin_{k + 1}', (5.75, y - .5, 3.75), (6.75, y + 2, 5.25), irn(1.))
C('door', 'lockbox', (-5, 9.75, 4.75), (-2.25, 13, 6), hole(irn(.7), -3.6, 11.4, 3, faces=('south',))); trinket(M, 'door', 'pull', (0, 12.5, 5.5), RINGA, AU, (12, 0, 0)); S('door', 'strap', (2.65, 9.25, -4.15), (3.85, 17.45, 3.7), lambda q: strap(.2)(q) if q.face in ('up', 'north') or q.y > 16 else None, (5, 0, 0), (0, 14, 3))
# ---- 肩と腕: 銃眼のような四角い肩当て
S('right_pauldron', 'pad', (4, 14, -3), (9, 17, 3), gild(plate(NV_, .3), 1, 'bs')); [S('right_pauldron', f'mer_{k + 1}', (5, 16.9, -2.75 + 2.1 * k), (8, 18.4, -1.45 + 2.1 * k), irn(.8)) for k in range(3)]
S('right_arm', 'arm', (4.25, 11, -1.75), (7.5, 16, 1.75), quilt(CO_, .2)); S('right_forearm', 'fore', (4.4, 8, -1.75), (7.6, 12.5, 1.75), strap(.1)); S('right_forearm', 'brace', (4.1, 8.5, -2.1), (7.9, 11, 2.1), gild(plate(NV_, .5, False), 1, 't')); S('right_forearm', 'hand', (4.5, 6, -1.6), (7.5, 8.5, 1.6), irn(.1))
S('right_leg', 'thigh', (.8, 4.75, -1.9), (4.5, 8.75, 1.9), quilt(CO_, -.2)); S('right_shin', 'shin', (1, 1.5, -1.75), (4.2, 5.5, 1.75), strap(-.2)); S('right_shin', 'greave', (.9, 2, -2.6), (4.3, 6.5, -1.4), gild(plate(NV_, .3, False), 1, 't')); S('right_foot', 'boot', (.8, 0, -2.25), (4.4, 2.25, 2.1), irn(-.4)); S('right_foot', 'toe', (1, 0, -4), (4.2, 1.6, -2), irn(.3))
# ---- 大弩: 台の先が +Y、上の面が +Z
H = hold(M, 'arbalest', 'right_forearm', RH, (-.03, -.06, -1), (0, 1, -.06)); A = lambda n, a, z, p, *r, b='arbalest': C(b, n, H + a, H + z, p, *r); wd = lambda l=0.: grain([(30, 22, 34), (48, 36, 50), (70, 54, 70), (94, 74, 90)], l)
A('stock', (-1.1, -3, -.4), (1.1, 11, 1.4), wd(.4)); A('butt', (-1.4, -4.75, -1.4), (1.4, -2.5, 1.2), gild(wd(.2), 1, 'b')); A('rail', (-.6, 0, 1.3), (.6, 11.5, 1.9), au(.2)); A('trig', (-.4, -1.5, -2.25), (.4, 1.75, -1.5), irn(.8)); A('trig_a', (-.4, 1.25, -2), (.4, 2, -.25), irn(.6)); A('nose', (-1.9, 9.5, -.75), (1.9, 12, 1.75), irn(.8, True)); A('stirrup', (-1.25, 11.75, .1), (1.25, 13.25, .9), lambda q: irn(1.4)(q) if min(edge(q)) < 1 or q.face not in ('north', 'south') else VOID)
bone('winch', 'arbalest', H + [0, -.875, .5]); A('winch', (-2.75, -1.5, -.1), (2.75, -.25, 1.1), irn(1.), b='winch'); [A(f'crank_{n}', *mm(s, (2.6, -3, -.15), (3.4, 1.25, 1.15)), au(0), b='winch') for s, n in ((1, 'r'), (-1, 'l'))]; twin(M, 'crank_r', 'crank_l'); A('gem', (-.9, 3, -1.25), (.9, 6, -.25), jewel_())
TIP = {}
for s, n in ((1, 'r'), (-1, 'l')):
    b = f'limb_{n}'; bone(b, 'arbalest', H + [1.5 * s, 10.75, .75]); p = lambda x, y: H + [x * s, y, .75]
    seg(M, b, b + '_1', p(1.2, 10.75), p(5.75, 11.25), 1.9, 1.5, irn(.8), over=.2); seg(M, b, b + '_2', p(5.5, 11.3), p(9.75, 9), 1.4, 1.25, irn(1.1), over=.3); A(b + '_tip', *mm(s, (9, 7.9, -.1), (10.5, 9.4, 1.6)), au(.3), b=b); TIP[n] = p(9.75, 8.6) + [0, 0, .85]
for a in ('1', '2', '_tip'): twin(M, f'limb_r_{a}' if a != '_tip' else 'limb_r_tip', f'limb_l_{a}' if a != '_tip' else 'limb_l_tip')
NOCK = H + [0, 1.5, 1.6]
for s, n in ((1, 'r'), (-1, 'l')): d = NOCK - TIP[n]; bone(f'string_{n}', 'arbalest', TIP[n], euler(basis(d, (0, 0, 1)))); L = float(np.linalg.norm(d)); C(f'string_{n}', f'str_{n}', TIP[n] - [.25, 0, .25], TIP[n] + [.25, L, .25], lambda q: ramp(IRN, 5.6))
bone('bolt', 'arbalest', NOCK + [0, 0, .7]); B = lambda n, a, z, p: C('bolt', n, NOCK + a, NOCK + z, p); B('bt_shaft', (-.4, 0, .4), (.4, 11, 1.2), wd(1.2)); B('bt_head', (-.9, 10.5, .25), (.9, 12.5, 1.35), lambda q: glowc(4.2 + rnd(q.i, q.j))); B('bt_tip', (-.4, 12.25, .4), (.4, 14, 1.2), lambda q: glowc(4.9)); B('bt_vane', (-1.25, .25, .55), (1.25, 3, 1.05), fold(VT, .8, 2))
import gaol_small as Z; Z.arbalist_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'arbalist', None))
