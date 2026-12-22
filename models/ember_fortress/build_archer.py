#!/usr/bin/env python3
"""射手 ember_archer: 裾の焼けた黒い外套、真鍮の仮面、炎の矢羽。弓に矢をつがえたまま構える。"""
from ember import *
M = Model('ember_archer', 128, 2, EMBER_SHADE, uvh=64); C, S, bone = M.C, M.S, M.bone; M.pad = 1
SHR, SHL = np.array([3.6, 11.75, 0]), np.array([-3.6, 11.75, 0]); HR, HL = np.array([4.6, 5.25, 0]), np.array([-4.6, 5.25, 0])      # 腕を下ろした時の手
def armto(sh, h, d): return turnm(h - sh, d)
RAm, LAm = armto(SHR, HR, (-.5, -.45, -.68)), armto(SHL, HL, (0, -.5, -.87)); RA, LA = euler(RAm), euler(LAm)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 5.75, 0)); bone('head', 'body', (0, 12.25, 0)); bone('quiver', 'body', (2.6, 9, 3.2), (-10, 0, -27))
bone('right_arm', 'body', SHR, RA); bone('left_arm', 'body', SHL, LA); bone('cloak', 'body', (0, 12, 2.5), (-7, 0, 0))
for s, n in ((1, 'right'), (-1, 'left')): bone(f'{n}_leg', 'root', (1.7 * s, 5.75, 0))
cl = cloth(DK, .2)

# ---- 頭巾
def halfw(y): return 0 if not 12.5 < y < 19 else 1.5 if y > 18.5 else 2.25 if y > 18 else 2.75 if y > 17.25 else 3 if y > 13.5 else 2.5
hem = lambda q: glowc(1.4 + 2.2 * rnd(q.i, q.j, q.n, 3))
C('head', 'hood', (-4, 12, -2.75), (4, 19.25, 4), lambda q: VOID if q.face == 'north' and abs(q.x) < 3.2 else cl(q)); C('head', 'hood_top', (-3.5, 19.25, -3.25), (3.5, 20.5, 3.5), cl); C('head', 'hood_tail', (-2.5, 15, 4), (2.5, 19, 5), cl); C('head', 'hood_tail_b', (-1.5, 16.5, 5), (1.5, 18.5, 6), cl)
rimp = opening(halfw, hem, cl, .5)
C('head', 'rim_top', (-4, 18, -4), (4, 19.75, -2.75), rimp); S('head', 'rim_side', (2.75, 13, -4), (4.25, 18, -2.75), rimp); C('head', 'rim_chin', (-3.25, 12, -3.75), (3.25, 12.75, -2.75), cl)
def mask(q):
    if q.face != 'north': return brass(q)
    ax = abs(q.x)
    if 14.9 <= q.y < 16 and .75 <= ax < 2.25: return glowc(4.8 if 1.25 <= ax < 1.75 else 3)
    if 14.4 <= q.y < 16.6 and ax < 2.5: return ramp(RU, .1 + .3 * rnd(q.i, q.j))
    return ramp(GO, 1.9 + (.8 if 16.5 < q.y < 17.1 or 14 < q.y < 14.5 else 0) - (.8 if q.y < 13.6 and int((q.x + 9) * 1) % 2 else 0) + (rnd(q.i // 2, q.j, q.n) - .5) * .7)
C('head', 'mask', (-2.75, 12.75, -3.4), (2.75, 18, -2.5), mask); C('head', 'mask_visor', (-2.75, 16.5, -3.9), (2.75, 17.25, -3), brass)

# ---- 胴と外套
C('body', 'torso', (-3, 5.75, -2), (3, 12.25, 2), lambda q: leather(q) if q.y < 9.5 else cl(q)); C('body', 'scarf', (-3.25, 11, -2.75), (3.25, 12.75, 2.75), cl)
C('body', 'scarf_v', (-1.75, 9.75, -2.6), (1.75, 11.25, -1.9), lambda q: cl(q) if abs(q.x) < (q.y - 9.5) * 1.1 else None)
C('body', 'belt', (-3.25, 5.75, -2.25), (3.25, 7, 2.25), leather, inflate=.02); C('body', 'belt_buckle', (-1, 5.5, -2.75), (1, 7.25, -2.1), lambda q: ramp(GO, .5) if q.face == 'north' and 1 <= q.i < 3 and q.j == 1 else brass(q))
C('body', 'strap', (-4, 9, -2.5), (4, 9.9, -1.95), leather, (0, 0, 42), (0, 9.4, -2)); C('body', 'strap_ring', (-.9, 8.6, -2.8), (.9, 10.3, -2.2), brass, (0, 0, 42), (0, 9.4, -2))
S('body', 'skirt_front', (.5, 3.25, -2.5), (3.25, 6, -2), burnt(cl, 3.25, 2, .5, 3)); S('body', 'skirt_side', (3, 3.25, -2), (3.5, 6, 2), burnt(cl, 3.25, 2, .5, 4))
C('cloak', 'cloak', (-4, 2.5, 2.5), (4, 12, 3), burnt(cl, 2.5, 3.5, .5, 5, holes=.05)); S('cloak', 'cloak_side', (3.5, 3.5, .5), (4, 11, 2.5), burnt(cl, 3.5, 3, .5, 6))

# ---- 腕: 肩に焼けた肩掛け
def sleeve(q):
    if q.face in ('up', 'down'): return ramp(LE, .8)
    if q.y < 6.25: return leather(q)
    return ramp(IR, 1.5 + rnd(q.i, q.j // 2, q.n)) if 8 < q.y < 9 else tone(LE, (3, 1), .9)(q) if q.y < 9 else cl(q)
S('right_arm', 'arm', (3.25, 4.75, -1.4), (5.95, 12, 1.4), sleeve, (0, 0, 0)); S('right_arm', 'mantle', (3, 8, -1.9), (6.4, 12.5, 1.9), burnt(cl, 8, 2.2, .5, 7, .8))

# ---- 脚
def leg(q): return cl(q) if q.y > 3.5 else leather(q)
S('right_leg', 'leg', (.35, 1, -1.5), (3.15, 5.75, 1.5), leg, inflate=-.02); S('right_leg', 'knee', (.75, 3, -2.1), (2.75, 4.75, -1.4), iron(.1, '', .5)); S('right_leg', 'boot', (.15, 0, -2), (3.35, 2, 1.75), tone(LE, (3, 1), 1.9)); S('right_leg', 'boot_toe', (.4, 0, -2.75), (3.1, 1.25, -2), leather)

# ---- 矢筒
C('quiver', 'quiver_body', (1.1, 4, 2.4), (4.1, 11.5, 4.9), leather); C('quiver', 'quiver_rim', (.6, 11, 1.9), (4.6, 12.75, 5.4), brass); C('quiver', 'quiver_band', (.85, 5.5, 2.15), (4.35, 6.5, 5.15), brass)
def fl(y): return lambda q: glowc(1.2 + 2.6 * rnd(q.i, q.j, q.n) + (.8 if q.y < y - 1 else 0)) if not (q.j == 0 and rnd(q.i, q.n, 8) > .5) else None
for k, (x, z, L) in enumerate([(1.5, 2.9, 4), (2.35, 4.1, 5.25), (3.2, 2.9, 4.75), (3.8, 4.4, 3.75)]):
    y = 12.5 + L; C('quiver', f'arrow{k + 1}_shaft', (x - .25, 11.5, z - .25), (x + .25, y - .5, z + .25), wood)
    for t, a in (('a', 45), ('b', -45)): C('quiver', f'arrow{k + 1}_fletch_{t}', (x - 1, y - 2.5, z - .1), (x + 1, y, z + .1), fl(y), (0, a, 0), (x, y, z))

# ---- 弓: 握りが原点、腕が ±Y、弦が +Z。矢は右手から握りの上を通る
hr, hl = SHR + RAm @ (HR - SHR), SHL + LAm @ (HL - SHL); back = unitv(hr - hl); ly = np.array([-.35, .8, .3]); ly = unitv(ly - back * (ly @ back)); W = np.stack([np.cross(ly, back), ly, back], 1); PULL = float(np.linalg.norm(hr - hl)); print('右手', hr.round(1), '左手', hl.round(1), '引き', round(PULL, 2))
bone('bow', 'left_arm', HL, euler(LAm.T @ W)); G = HL
def B(name, a, z, paint, r=0, o=(0, 0, 0), b='bow', **k): C(b, name, G + a, G + z, paint, (r, 0, 0), [float(v) for v in G + o], **k)
bw = lambda q: hot(q, 1, .09, .3, 3) or tone(WR, (2, 1), 1.9)(q)
B('bow_grip', (-.5, -1.25, -.6), (.5, 1.25, .5), leather)
for s, n in ((1, 'a'), (-1, 'b')):
    def seg(name, y0, y1, z0, z1, t, paint, r, oy, oz): B(f'bow_{name}_{n}', (-t, min(s * y0, s * y1), z0), (t, max(s * y0, s * y1), z1), paint, s * r, (0, s * oy, oz))
    seg('riser', 1, 3, -.75, .75, .65, bw, 10, 1, 0); seg('band', 2.5, 3.5, -1, .9, .9, iron(0, '', .6), 10, 1, 0)
    seg('limb', 2.75, 5.5, -.2, 1.05, .55, bw, 28, 2.75, .5); seg('band2', 4.75, 5.5, -.4, 1.3, .8, iron(0, '', .6), 28, 2.75, .5)
    seg('tip', 5, 7.25, 1.6, 2.6, .5, bw, 42, 5, 2); seg('hook', 6.75, 7.5, .75, 2.4, .5, bw, 42, 5, 2)
TIP = np.array([0, 5, 2.]) + rot((42, 0, 0)) @ np.array([0, 2, 0]); NOCKZ = PULL                       # 弦をかける所 / 静止時に引いている位置
for s, n in ((1, 'a'), (-1, 'b')):
    o = TIP * [1, s, 1]; d = np.array([0, 0, NOCKZ]) - o; R = turnm((0, -s, 0), d); bone(f'string_{n}', 'bow', G + o, euler(R)); L = round(float(np.linalg.norm(d)), 3)
    C(f'string_{n}', f'bow_string_{n}', G + o + (-.13, min(0, -s * L), -.13), G + o + (.13, max(0, -s * L), .13), lambda q: glowc(2 + 1.6 * (rnd(q.j // 2, 5) > .5)))
# ---- つがえた矢: 原点が矢筈、矢じりは -Y
NOCK = hr; AD = unitv(hl + W @ np.array([0, .5, 0]) - hr); bone('arrow', 'body', NOCK, euler(turnm((0, -1, 0), AD)))
def AR(name, a, z, paint, r=(0, 0, 0)): C('arrow', name, NOCK + a, NOCK + z, paint, r, [float(v) for v in NOCK])
AR('shot_shaft', (-.25, -8.5, -.25), (.25, 0, .25), tone(GO, (1, 2), 1.2))
for t, a in (('a', 45), ('b', -45)): AR(f'shot_fletch_{t}', (-1, -2.5, -.1), (1, 0, .1), fl(NOCK[1]), (0, a, 0))
AR('shot_head_a', (-.5, -9.5, -.5), (.5, -8, .5), lambda q: glowc(3 + rnd(q.i, q.j))); AR('shot_head_b', (-.25, -10.5, -.25), (.25, -9.5, .25), lambda q: glowc(4.6))
if __name__ == '__main__':
    import ember_small
    settle(M).save(HERE + '/ember_archer', ember_small.archer(M))
