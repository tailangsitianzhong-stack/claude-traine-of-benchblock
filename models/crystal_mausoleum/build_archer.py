#!/usr/bin/env python3
"""射手 crystal_archer: 段のある石布の頭巾、結晶の矢羽の矢筒、低く構えた結晶の弓。"""
from crystal import *
M = Model('crystal_archer', 128, 2, SHADE); C, S, bone = M.C, M.S, M.bone
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 5.5, 0)); bone('head', 'body', (0, 11.5, 0))
bone('quiver', 'body', (2.6, 8.5, 3.2), (-10, 0, -27))
RA, LA = (-4, 0, 7), (38, 14, -16)
bone('right_arm', 'body', (3.4, 10.75, 0), RA); bone('left_arm', 'body', (-3.4, 10.75, 0), LA)
for s, n in ((1, 'right'), (-1, 'left')): bone(f'{n}_leg', 'root', (1.6 * s, 5.5, 0))

# ---- 頭巾: 3段。正面は奥まった顔のまわりに青銅の縁
def cloth(q):
    v = 1.6 + (rnd(q.i // 3, q.j // 2, q.n, F(q)) - .5) * 1.3 + (rnd(q.i, q.j, q.n, F(q)) - .5) * .4
    if q.face not in ('up', 'down') and q.h > 2: v += .5 if q.j == 0 else -.7 if q.j == q.h - 1 else 0
    if q.face == 'up': v += .25
    if q.face == 'down': v = .3
    return ramp(ST, v)
def halfw(y): return 0 if y > 17.25 else 1.5 if y > 16.75 else 2 if y > 16.25 else 2.5 if y > 15.75 else 3 if y > 12.25 else 2.5 if y > 11.75 else 0     # 開口部の半幅
def rim(q):
    if q.face != 'north': return VOID if q.face in ('east', 'west', 'down', 'up') and abs(q.x) < 3.2 and q.y < 17.4 and (q.x > 0) != (q.face == 'east') else cloth(q)
    ax, w = abs(q.x), halfw(q.y)
    near = any(abs(ax - halfw(q.y + dy)) < .5 and ax > halfw(q.y + dy) for dy in (0,)) or halfw(q.y - .5) > ax and w <= ax or halfw(q.y + .5) > ax and w <= ax
    return ramp(BR, 2.3 + (rnd(q.i, q.j, q.n) - .5) * 1.3) if near else cloth(q)
def face(q):
    if q.face != 'north': return cloth(q)
    ax, y = abs(q.x), q.y
    if 13.75 <= y < 14.75 and 1 <= ax < 2: return lit((132, 66, 208) if y > 14.25 else (158, 104, 222) if ax < 1.5 else (222, 212, 240))
    if y < 13.75: return ramp(TE, (1.9 if 12.75 <= y < 13.25 else 2.7 if 12.25 <= y < 12.75 else 1.5) - (.9 if ax > 2.5 else 0) + (rnd(q.i // 3, q.j, 5) - .5) * .5)
    return (30, 35, 40) if ax < 1 and y < 15.5 else VOID
C('head', 'hood_low', (-4, 11.25, -3), (4, 15.75, 4), face)
C('head', 'hood_mid', (-3.5, 15.75, -3), (3.5, 18.25, 3.5), face)
C('head', 'hood_top', (-3, 18.25, -3.5), (3, 19.75, 3), cloth)
C('head', 'hood_tail', (-2.5, 11, 3.75), (2.5, 14.5, 4.75), cloth)
C('head', 'rim_top', (-3.5, 17.25, -4), (3.5, 18.25, -3), rim)
S('head', 'rim_a', (1.5, 16.75, -4), (3.5, 17.25, -3), rim); S('head', 'rim_b', (2, 16.25, -4), (3.5, 16.75, -3), rim); S('head', 'rim_c', (2.5, 15.75, -4), (4, 16.25, -3), rim)
S('head', 'rim_side', (3, 12.25, -4), (4, 15.75, -3), rim); S('head', 'rim_d', (2.5, 11.75, -4), (4, 12.25, -3), rim); C('head', 'rim_chin', (-3.5, 11.25, -4), (3.5, 11.75, -3), rim)
def shard(name, p, d, hs, cs=PU, tw=0):
    """1ドット幅の柱を並べた、羽のような結晶。hs: 柱ごとの高さ"""
    x, y, z = p; r = aim(d, tw); H = max(hs)
    for k, h in enumerate(hs): x0 = x + (k - len(hs) / 2) / 2; C('head', f'{name}_{k + 1}', (x0, y - .5, z - .5), (x0 + .5, y + h, z + .5 - .25 * (k % 2)), crystal_paint(cs, y - .5, y + H), r, p)
shard('cr_hood_a', (1.2, 19.75, -1.4), (.28, 1, -.1), [1.5, 2.5, 1], tw=10); shard('cr_hood_b', (-1.4, 19.75, -.6), (-.25, 1, 0), [1, 2, 1.25], tw=-10); shard('cr_hood_c', (.6, 19.75, 1.6), (.15, 1, .3), [1.25, 2, .75], tw=60)
shard('cr_hood_side', (3.5, 16.6, .4), (1, .55, .35), [1.25, 2.25, 1], tw=80); shard('cr_hood_side2', (-3.5, 17, 1.4), (-1, .5, .3), [1, 1.5], tw=80)

# ---- 胴
def torso(q):
    if q.face == 'north':
        if abs(abs(q.x) + (q.y - 9.75) * .9 - 1.6) < .36 and q.y > 7: return ramp(BR, 1.8)
    return stone(lift=.1)(q)
C('body', 'torso', (-3, 6, -2), (3, 11.75, 2), torso)
C('body', 'collar', (-2.5, 10.75, -2.5), (2.5, 11.75, 2.25), cloth, inflate=.03)
C('body', 'belt', (-3.25, 5.75, -2.25), (3.25, 7, 2.25), leather, inflate=.02)
C('body', 'belt_buckle', (-1, 5.5, -2.6), (1, 7, -2), inflate=.05, paint=lambda q: ramp(BR, 1.1 if q.face == 'north' and 1 <= q.i < 3 and q.j == 1 else 2.6))
def skirt(q):
    if q.face in ('up', 'down'): return ramp(ST, .6)
    return bronze(q) if q.h - 1 - q.j == 0 or (q.face == 'north' and abs(q.x) < 1.25) else stone(lift=-.1)(q)
S('body', 'skirt_front', (.75, 4.5, -2.5), (3.25, 6, -1.5), skirt); S('body', 'skirt_side', (2.5, 4.5, -1.5), (3.5, 6, 2.5), skirt); C('body', 'skirt_back', (-2.5, 4.5, 1.5), (2.5, 6, 2.5), skirt)
def strap(q): return leather(q)
C('body', 'strap_front', (-4.25, 8.5, -2.5), (4, 9.5, -1.9), strap, (0, 0, 42), (0, 9, -2)); C('body', 'strap_back', (-4, 8.5, 1.9), (4, 9.5, 2.4), strap, (0, 0, 42), (0, 9, 2))
C('body', 'strap_buckle', (-1, 8, -2.9), (1, 10, -2.3), lambda q: ramp(LE, .3) if q.face == 'north' and 1 <= q.i < 3 and 1 <= q.j < 3 else ramp(BR, 2.9 - .3 * q.j), (0, 0, 42), (0, 9, -2))

# ---- 腕
def sleeve(q):
    if q.face in ('up', 'down'): return ramp(ST, .7)
    if 7.25 < q.y < 7.75: return ramp(BR, 2.3)
    if 6.75 < q.y < 7.25: return ramp(LE, 2)
    return stone(lift=0)(q) if q.y < 6.75 else teal(q)
S('right_arm', 'arm', (3, 4.75, -1.5), (5.75, 11.25, 1.5), sleeve)
S('right_arm', 'pauldron', (2.8, 9.25, -2), (6.05, 11.75, 2), stone(lift=.15, trim='b'))

# ---- 脚
def leg(q):
    if q.face in ('up', 'down'): return ramp(ST, .5)
    if q.y > 3: return teal(q)
    if q.y > 2.5: return ramp(BR, 2.4)
    if q.y > 2: return ramp(LE, 2)
    return stone(lift=-.5)(q)
S('right_leg', 'leg', (.25, 0, -1.6), (3.25, 5.5, 1.4), leg, inflate=-.02)

# ---- 矢筒 (右肩の後ろ)
C('quiver', 'quiver_body', (1.1, 3.5, 2.2), (4.1, 11.5, 4.7), leather)
C('quiver', 'quiver_rim', (.85, 11, 1.95), (4.35, 12.5, 4.95), tone(BR, (2, 1), 2.4)); C('quiver', 'quiver_band', (.85, 5, 1.95), (4.35, 6, 4.95), bronze)
for k, (x, z, L, cs) in enumerate([(1.5, 2.6, 4, CY), (2.35, 3.9, 5.25, PU), (3.1, 2.7, 4.75, CY), (3.7, 4.1, 3.75, PU)]):
    y = 12.5 + L
    C('quiver', f'arrow{k + 1}_shaft', (x - .25, 11.5, z - .25), (x + .25, y - .5, z + .25), tone(LE, (1, 2)))
    a = 25 + 40 * (k % 2)
    C('quiver', f'arrow{k + 1}_fletch_a', (x - .75, y - 2, z - .25), (x + .75, y - .5, z + .25), crystal_paint(cs, y - 2.5, y + .5), (0, a, 0), (x, y, z), inflate=.02)
    C('quiver', f'arrow{k + 1}_fletch_b', (x - .25, y - 2, z - .75), (x + .25, y - .5, z + .75), crystal_paint(cs, y - 2.5, y + .5), (0, a, 0), (x, y, z), inflate=.03)
    C('quiver', f'arrow{k + 1}_fletch_c', (x - .75, y - .5, z - .25), (x - .25, y + .25, z + .25), crystal_paint(cs, y - 2.5, y + .5), (0, a, 0), (x, y, z)); C('quiver', f'arrow{k + 1}_fletch_d', (x + .25, y - .5, z - .25), (x + .75, y + .25, z + .25), crystal_paint(cs, y - 2.5, y + .5), (0, a, 0), (x, y, z))

# ---- 弓: 握りが原点、弓の腕が ±Y、弦が +Z。静止時は横に倒して低く構える
G = np.array([-4.4, 5, -1.2])
ly = np.array([-.96, .1, .12]); ly /= np.linalg.norm(ly); lz = np.array([0, .8, .6]); lz -= ly * (lz @ ly); lz /= np.linalg.norm(lz)
W = np.stack([np.cross(ly, lz), ly, lz], 1)
bone('bow', 'left_arm', G, euler(rot(LA).T @ W))
def B(name, a, z, paint, r=0, o=(0, 0, 0), **k): C('bow', name, G + a, G + z, paint, (r, 0, 0), [float(v) for v in G + o], **k)
grip = lambda q: ramp(LE if (q.i + q.j) % 3 else BR, 2.2 + (rnd(q.i, q.j, q.n) - .5))
B('bow_grip', (-.5, -1.25, -.6), (.5, 1.25, .4), grip)
for s, n in ((1, 'a'), (-1, 'b')):
    def seg(name, y0, y1, z0, z1, t, paint, r, oy, oz):
        B(f'bow_{name}_{n}', (-t, min(s * y0, s * y1), z0), (t, max(s * y0, s * y1), z1), paint, s * r, (0, s * oy, oz), inflate=.02 if 'cr' in name else 0)
    seg('riser', .75, 2.25, -.9, .6, .75, wood, 12, .75, 0)
    seg('limb', 1.75, 4.25, -.6, .65, .6, wood, 28, 1.75, 0)
    seg('outer', 3.75, 6.25, .7, 1.7, .5, wood, 40, 3.75, 1.2)
    seg('cr_joint', 1.5, 3, -1.75, -.25, .75, lambda q: lit(ramp(CY, 2.1 + 1.2 * (rnd(q.i, q.j, q.n, F(q)) - .5) - .9 * (q.j / max(1, q.h - 1)) + (.8 if q.face == 'north' else 0))), 20, 1.5, 0)
    seg('cr_tip', 4.75, 6.25, -.3, 1, .65, lambda q: lit(ramp(PU, 2.6 + 1.2 * (rnd(q.i, q.j, q.n, F(q)) - .5) - .9 * (q.j / max(1, q.h - 1)) + (.8 if q.face == 'north' else 0))), 40, 3.75, 1.2)
tip = np.array([0, 3.75, 1.2]) + rot((40, 0, 0)) @ np.array([0, 2.2, 0])                    # 弦をかける所
def string(q):
    v = rnd(math.floor((q.y + 40) / 1.0), 5); return lit((96, 214, 222) if v > .62 else (96, 120, 220) if v > .3 else (132, 86, 220))
for s, n in ((1, 'a'), (-1, 'b')):                                                        # 弦は上下に分け、引くと折れ曲がる
    bone(f'string_{n}', 'bow', G + [0, s * tip[1], tip[2]]); C(f'string_{n}', f'bow_string_{n}', G + (-.13, min(0, s * tip[1]), tip[2] - .13), G + (.13, max(0, s * tip[1]), tip[2] + .13), string)
# ---- つがえる矢: ふだんは矢筒の中に隠れている。原点が矢筈、矢じりは -Y
NOCK = np.array([2.6, 8.5, 3.2]) + rot((-10, 0, -27)) @ np.array([0, 2.75, .25]); bone('arrow', 'body', NOCK, (-10, 0, -27))
def AR(name, a, z, paint, r=(0, 0, 0)): C('arrow', name, NOCK + a, NOCK + z, paint, r, [float(v) for v in NOCK])
AR('shot_shaft', (-.25, -6, -.25), (.25, 0, .25), tone(LE, (1, 2))); AR('shot_fletch_a', (-.75, -1.75, -.2), (.75, -.25, .2), crystal_paint(CY, NOCK[1] - 2, NOCK[1])); AR('shot_fletch_b', (-.2, -1.7, -.75), (.2, -.3, .75), crystal_paint(CY, NOCK[1] - 2, NOCK[1]))
AR('shot_head_a', (-.5, -6.75, -.5), (.5, -5.5, .5), lambda q: lit(PU[3])); AR('shot_head_b', (-.25, -7.5, -.25), (.25, -6.75, .25), lambda q: lit(PU[4]))
if __name__ == '__main__':
    import anim_small
    M.save(HERE + '/crystal_archer', anim_small.archer(M))
