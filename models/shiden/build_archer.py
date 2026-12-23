#!/usr/bin/env python3
"""射手 shiden_archer: 結晶の冠の頭巾と覆面。低く構えた黒鉄の弓に、稲妻の矢をつがえる。"""
from shiden import *
M = Model('shiden_archer', 128, 2, SHADE_, uvh=96); C, S, bone = M.C, M.S, M.bone; M.pad = 1
GO, LE, IR, RD, DK = ember.GO, ember.LE, ember.IR, ember.RD, ember.DK; VOID = ember.VOID
SHR, SHL = np.array([4.0, 13.25, 0]), np.array([-4.0, 13.25, 0]); HR, HL = np.array([4.9, 6, 0]), np.array([-4.9, 6, 0])
def armto(sh, h, d): return turnm(h - sh, d)
RAm, LAm = armto(SHR, HR, (-.5, -.22, -.84)), armto(SHL, HL, (.28, -.7, -.66)); RA, LA = euler(RAm), euler(LAm)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 7.25, 0)); bone('head', 'body', (0, 13.75, 0)); bone('quiver', 'body', (-2, 9.25, 4), (-14, 0, 26)); bone('right_arm', 'body', SHR, RA); bone('left_arm', 'body', SHL, LA); bone('cloak', 'body', (0, 13.5, 2.5), (-8, 0, 0))
for s, n in ((1, 'right'), (-1, 'left')): bone(f'{n}_leg', 'root', (1.8 * s, 7.25, 0))
cl = cloth(DK, .3); pc = cloth(RD, .3); plate = iron(.15, '', .25); rim = framed(iron(.35, '', .1), SI)

# ---- 頭巾: 冠のような結晶
def halfw(y): return 0 if not 14.4 < y < 20.6 else 1 if y > 20 else 2 if y > 19.4 else 2.75 if y > 18.6 else 3.1 if y > 15.2 else 2.6
C('head', 'hood', (-4, 13.5, -2.75), (4, 21, 4.25), lambda q: VOID if q.face == 'north' and abs(q.x) < 3.4 else pc(q)); C('head', 'hood_top', (-3.5, 21, -3.25), (3.5, 22.25, 3.75), pc); C('head', 'hood_top2', (-2.5, 22.25, -2), (2.5, 23, 3), pc); C('head', 'hood_tail', (-2.75, 16, 4.25), (2.75, 20.75, 5.25), pc); C('head', 'hood_tail_b', (-1.5, 17.5, 5.25), (1.5, 20, 6.25), pc)
rimp = opening(halfw, pink, pc, .5); C('head', 'rim_top', (-4, 19.5, -4), (4, 21.75, -2.75), rimp); S('head', 'rim_side', (2.75, 14.5, -4), (4.25, 19.5, -2.75), rimp); C('head', 'rim_chin', (-3.5, 13.5, -3.75), (3.5, 14.5, -2.75), rimp)
def face(q):
    if q.face != 'north': return VOID
    ax = abs(q.x); lo = 17.2 + (ax - .75) * .28
    if .75 <= ax < 2.85 and lo <= q.y < lo + (1.1 if ax < 2.4 else .6): return glowc(5 if 1.1 <= ax < 2.4 else 3.8)
    return VOID
C('head', 'face', (-3, 14.25, -3.1), (3, 20, -2.6), face); C('head', 'mask', (-2.75, 14.25, -3.9), (2.75, 16.75, -2.9), lambda q: iron(.1, '', .1 + (.5 if abs(q.x) < 1 else 0))(q)); C('head', 'mask_nose', (-1, 14.5, -4.3), (1, 17.25, -3.5), iron(0, '', .7))
cryst(M, 'head', 'cr_front', (0, 20.25, -4), (0, 1, -.35), 1.5, 2.75, 1.5, 45); C('head', 'cr_front_low', (-.5, 19, -4.6), (.5, 20.25, -3.9), lambda q: glowc(2.5))
for k, (z, h) in enumerate([(-2.2, 1.5), (-.2, 1.75), (1.8, 1.25)]): cryst(M, 'head', f'cr_ridge_{k + 1}', (0, 22 + (.7 if k else 0), z), (0, 1, .55), 1, h + .5, 1.2, 0)
for s, n in ((1, 'r'), (-1, 'l')):
    cryst(M, 'head', f'cr_side_{n}', (3.6 * s, 20.6, -1.5), (.55 * s, 1, .1), 1.5, 3, 1.75, 10); cryst(M, 'head', f'cr_low_{n}', (4 * s, 18.4, -.5), (1 * s, .75, .15), 1, 2, 1.25, 10)
# ---- 胴と外套
C('body', 'torso', (-3.25, 7.25, -2), (3.25, 13.75, 2), cl); C('body', 'vest', (-3.4, 9.5, -2.4), (3.4, 13.5, 2.4), veins(lambda q: pc(q) if abs(q.x) < 2 else cl(q), [[(-1.6, 12.6), (-1.1, 11.6), (-1.5, 11.2), (-.9, 10.2)]], .25)); C('body', 'scarf', (-3.5, 12.5, -3), (3.5, 14.25, 3), pc); C('body', 'scarf_v', (-2, 11, -2.95), (2, 12.75, -2.2), lambda q: pc(q) if abs(q.x) < (q.y - 10.6) * 1.1 else None)
C('body', 'strap', (-4.4, 10.3, -2.75), (4.4, 11.4, -2.2), leather, (0, 0, 40), (0, 10.8, -2)); C('body', 'strap_ring', (-.8, 10, -3.2), (.8, 11.6, -2.6), gemp(SI), (0, 0, 0), (0, 10.8, -2)); C('body', 'strap_back', (-4.4, 10.3, 2.2), (4.4, 11.4, 2.75), leather, (0, 0, -40), (0, 10.8, 2))
C('body', 'belt', (-3.6, 7.25, -2.5), (3.6, 8.5, 2.5), leather); C('body', 'buckle', (-1.1, 7, -3), (1.1, 8.9, -2.4), silver); S('body', 'hip_plate', (2.4, 5.5, -2.9), (4, 8, -2.2), rim, (0, 0, 10), (3, 8, -2.5))
S('body', 'skirt_front', (.25, 4, -2.6), (3.25, 7.5, -2.1), torn(pc, 4, 2.25, .5, 3)); S('body', 'skirt_side', (3.2, 4, -2), (3.7, 7.5, 2), torn(cl, 4, 2, .5, 4))
C('cloak', 'cloak', (-4.25, 3, 2.6), (4.25, 13.5, 3.1), torn(pc, 3, 4, .5, 5, PK)); S('cloak', 'cloak_side', (3.75, 4, .6), (4.25, 12.5, 2.6), torn(pc, 4, 3.5, .5, 6, PK))
# ---- 腕
def sleeve(q):
    if q.face in ('up', 'down'): return ramp(LE, 1)
    if q.y < 7.5: return leather(q)
    return tone(LE, (3, 1), 1.8)(q) if 8 < q.y < 10.5 and q.j % 3 == 0 else cl(q)
S('right_arm', 'arm', (3.5, 5.5, -1.4), (6.25, 13.75, 1.4), sleeve)
S('right_arm', 'vambrace', (3.3, 7.25, -1.95), (6.45, 10.75, -1.1), rim); S('right_arm', 'vambrace_side', (5.8, 7.25, -1.3), (6.7, 10.75, 1.6), rim); S('right_arm', 'pauldron', (3.6, 12, -2.25), (7, 14.5, 2.25), framed(iron(.35, '', .3), SI), (0, 0, 8), (4, 13, 0)); S('right_arm', 'pauldron_low', (4.4, 10.5, -2), (7.1, 12.25, 2), framed(iron(.35, '', 0), SI), (0, 0, 8), (4, 13, 0))
cryst(M, 'left_arm', 'cr_arm_a', (-6.2, 13.75, .5), (-.6, 1, .1), 1.5, 2, 1.5, 15); cryst(M, 'left_arm', 'cr_arm_b', (-6.8, 12, 1), (-1, .5, .3), 1, 1.75, 1.25, 15); cryst(M, 'right_arm', 'cr_arm_c', (6.2, 13.9, .5), (.6, 1, .1), 1, 1.5, 1.25, 15)
# ---- 脚
def leg(q): return leather(q) if q.y < 4.5 and q.face != 'north' and int(q.y * 2) % 3 == 0 else cl(q)
S('right_leg', 'leg', (.4, 1, -1.5), (3.2, 7.5, 1.5), leg); S('right_leg', 'shin', (.35, 1.75, -2.15), (3.25, 4.5, -1.2), rim); S('right_leg', 'knee', (.6, 4.25, -2.5), (3, 6, -1.3), iron(0, '', .6)); S('right_leg', 'boot', (.2, 0, -2), (3.4, 2, 1.75), leather); S('right_leg', 'boot_toe', (.4, 0, -2.9), (3.2, 1.4, -1.9), tone(LE, (3, 1), 1.2))
# ---- 矢筒
Q = np.array([-2, 9.25, 4]); C('quiver', 'quiver_body', Q + (-1.6, -5.5, .1), Q + (1.6, 3, 2.9), leather); C('quiver', 'quiver_rim', Q + (-2, 2.5, -.3), Q + (2, 4.5, 3.3), iron(.2, 'm', .3)); C('quiver', 'quiver_band', Q + (-1.85, -3, -.15), Q + (1.85, -2, 3.15), iron(.1, '', .4))
fl = lambda q: glowc(2.2 + 2.4 * ((q.j // 2) % 2) + (rnd(q.i, q.j, q.n) - .5)) if not (q.j == 0 and q.i in (0, q.w - 1)) else None
for k, (x, z, L) in enumerate([(-1.1, .8, 5.5), (.1, 2.2, 6.5), (1.1, .8, 5.75)]):
    p = Q + (x, 4.5, z); C('quiver', f'arrow{k + 1}_shaft', p + (-.25, -1, -.25), p + (.25, L - .5, .25), leather)
    for t, a in (('a', 45), ('b', -45)): C('quiver', f'arrow{k + 1}_fl_{t}', p + (-1, L - 3, -.1), p + (1, L, .1), fl, (0, a, 0), [float(v) for v in p])
# ---- 弓: 握りが原点、腕が ±Y、弦が +Z
hr, hl = SHR + RAm @ (HR - SHR), SHL + LAm @ (HL - SHL); back = unitv((.22, .93, -.1)); ly = np.array([1., .02, .3]); ly = unitv(ly - back * (ly @ back)); W = np.stack([np.cross(ly, back), ly, back], 1); PULL = W.T @ (hr - hl); print('右手', hr.round(1), '左手', hl.round(1), '引き', PULL.round(1))
bone('bow', 'left_arm', HL, euler(LAm.T @ W)); G = HL
def B(name, a, z, paint, r=0, o=(0, 0, 0), b='bow', **k): C(b, name, G + a, G + z, paint, (r, 0, 0), [float(v) for v in G + o], **k)
bw = lambda q: hot(q, 1, .06, .5, 3) or iron(.2, '', .1)(q)
B('bow_grip', (-.55, -1.25, -.65), (.55, 1.25, .55), leather)
for s, n in ((1, 'a'), (-1, 'b')):
    def seg(name, y0, y1, z0, z1, t, paint, r, oy, oz): B(f'bow_{name}_{n}', (-t, min(s * y0, s * y1), z0), (t, max(s * y0, s * y1), z1), paint, s * r, (0, s * oy, oz))
    seg('riser', 1, 3.25, -.85, .85, .7, iron(.2, '', .2), 8, 1, 0); seg('limb', 2.75, 6, -.35, 1.05, .6, bw, 28, 2.75, .4); seg('bend', 5.25, 6.5, .1, 1.9, .75, iron(0, '', .5), 28, 2.75, .4)
    seg('tip', 5.5, 8.5, 1.8, 2.8, .5, bw, 38, 5.5, 2); seg('hook', 8, 9.5, .9, 2.4, .5, iron(0, '', .6), 38, 5.5, 2); seg('wrap', 7, 8, 1.6, 3, .7, tone(PK, base=1.6), 38, 5.5, 2)
TIP = np.array([0, 5.5, 2.]) + rot((38, 0, 0)) @ np.array([0, 2.5, .4])
for s, n in ((1, 'a'), (-1, 'b')):
    o = TIP * [1, s, 1]; d = PULL - o; R = turnm((0, -s, 0), d); bone(f'string_{n}', 'bow', G + o, euler(R)); L = round(float(np.linalg.norm(d)), 3)
    C(f'string_{n}', f'bow_string_{n}', G + o + (-.15, min(0, -s * L), -.15), G + o + (.15, max(0, -s * L), .15), lambda q: glowc(3 + 1.6 * (rnd(q.j // 2, 5) > .5)))
    bone(f'spark_{n}', 'bow', G + (0, s * 5, 0)); bolt(M, f'spark_{n}', f'arc_{n}', [G + p for p in ((.3, s * 2.5, -.6), (.9, s * 3.6, -2), (-.4, s * 4.6, -1.6), (.5, s * 5.8, -2.6), (-.3, s * 6.9, -.8), (.4, s * 7.8, .2))])
# ---- つがえた矢: 原点が矢筈、矢じりは -Y
NOCK = hr; AD = unitv(hl + W @ np.array([0, .5, 0]) - hr); bone('arrow', 'body', NOCK, euler(turnm((0, -1, 0), AD)))
def AR(name, a, z, paint, r=(0, 0, 0)): C('arrow', name, NOCK + a, NOCK + z, paint, r, [float(v) for v in NOCK])
AR('shot_shaft', (-.25, -9, -.25), (.25, 0, .25), lambda q: glowc(3.6 + rnd(q.j // 2, 3)))
for t, a in (('a', 45), ('b', -45)): AR(f'shot_fletch_{t}', (-1, -2.75, -.1), (1, -.25, .1), fl, (0, a, 0))
AR('shot_head_a', (-1.25, -10, -.3), (1.25, -8.75, .3), lambda q: glowc(3.4 + rnd(q.i, q.j))); AR('shot_head_b', (-.8, -11.25, -.3), (.8, -10, .3), lambda q: glowc(4.2)); AR('shot_head_c', (-.35, -12.25, -.3), (.35, -11.25, .3), lambda q: glowc(5))
if __name__ == '__main__':
    import shiden_small
    settle(M).save(HERE + '/shiden_archer', shiden_small.archer(M) if '--rest' not in sys.argv else ())
