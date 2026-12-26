#!/usr/bin/env python3
"""樹脂の大甲 resin_hulk: 黒い深層岩の体を、背と両腕の橙の樹脂の塊が厚く覆う。樹脂に埋まった面がぼんやり光る。長く太い腕を床近くまで垂らす。"""
from heavy import *
M = Model('resin_hulk', 128, 2, SH, uvh=128); C, S, bone = M.C, M.S, M.bone; dk = lambda l=0., g=0., **k: rock(DS, 0, 0, glow=g, lift=l, **k)
base(M, (0, 10, 0), (0, 13.5, -.5), (0, 26, -6), (10.75, 25, -1.5), (12.25, 15.5, -.5), (4.25, 10, 0), (4.25, 6, -.25), (4.25, 2.5, 0), (8, 26, -1)); bone('hump', 'chest', (0, 22, 4)); bone('cloth_front', 'body', (0, 10.5, -4.5)); bone('cloth_back', 'body', (0, 10.5, 4.25), (5, 0, 0))
RH, LH = np.array([14.75, 6, -7]), np.array([-14.75, 6, -7]); limb(M, 'right_arm', 'right_forearm', (12.25, 4.5, -.5), RH, (1, -.2, .8)); limb(M, 'left_arm', 'left_forearm', (-12.25, 4.5, -.5), LH, (-1, -.2, .8)); feet(M, 4.25, 2.5, lambda s: (5.3 * s, 2.55, -.4 * s), 18)
def rs(l=0., g=.5, seed=0):
    """樹脂の塊: 縁は濃く、奥に明るい芯が透ける (芯だけ薄く光る)。上の縁に照り"""
    def f(q):
        e, t, b = edge(q); m = min(e, t, b); s = min(q.w, q.h); n = noise(q, 4.2, 40 + seed); v = 1.55 + l + (n - .5) * 1.7 + (rnd(q.i // 2, q.j // 2, q.n, 6) - .5) * .5
        if q.face == 'up': v += .6
        elif q.face == 'down': v -= .8
        else: v += .8 if t == 0 else .3 if t == 1 else -.7 if b == 0 else -.35 if e == 0 else 0
        if s >= 6 and m >= 2 and n > 1 - g: k = (n - 1 + g) / g; return (*ramp(RS, 2.35 + l * .4 + 1.3 * k), .25 + .35 * k)
        if s >= 6 and q.face not in ('up', 'down') and t in (2, 3) and 2 <= q.i <= 3 + (q.w > 12) * 2: return ramp(RS, 4)                       # 照り
        return ramp(RS, v)
    return f
# ---- 頭: 樹脂に埋まった面
FACE = ['sssss...', 'mmmmms..', 'hmmmmms.', 'hmmmmDms', 'mmDDDDms', 'mDDeeDms', 'mDeeDmms', 'hmDDmmms', 'hmmmmms.', 'hmmmmms.', 'mcmcms..', 'mcmcs...', 'ssss....']   # 真ん中から外へ
def face(q):
    if q.face == 'north':
        i, j = int(abs(q.x) * 2), math.floor((31.25 - q.y) * 2)
        if 0 <= j < 13 and i < 8 and FACE[j][i] != '.': c = FACE[j][i]; return glowc(4.6) if c == 'e' else ramp(HK, .2 + .4 * rnd(q.i, q.j)) if c == 'D' else ramp(RS, .5 if c == 's' else 1) if c in 'sc' else (*ramp(RS, (3.7 if c == 'h' else 3.25) - .1 * j + .3 * rnd(q.i, q.j)), .6)
    return rs(.1, .4)(q)
C('head', 'head_res', (-4.75, 24.25, -12.5), (4.75, 32.75, -4), face); C('head', 'head_t', (-3.75, 32.5, -11.25), (3.75, 34, -5), rs(.35, .4, 1)); C('head', 'head_jaw', (-3.5, 23, -11.75), (3.5, 24.75, -5.5), rs(-.4)); C('head', 'neck', (-3.5, 24.5, -5), (3.5, 30, 1), dk(-.6))
for k, (x, y, w, h) in enumerate(((-4, 31, 2, 3), (1.5, 32.25, 1.5, 1.5), (4.25, 29.75, 1.5, 3))): blob(M, 'head', f'drip_{k + 1}', (x, y, -12.6 + .04 * k), w, h)
# ---- 胴: ひびの奥が琥珀に光る深層岩、胸に欠けた太陽
C('chest', 'chest_box', (-8.75, 17.5, -6), (8.75, 27.5, 4.5), dk(.15, .3)); C('chest', 'chest_top', (-6.5, 27.25, -3.5), (6.5, 29.5, 4), rs(.2)); C('chest', 'belly', (-6.75, 12.25, -4.5), (6.75, 18, 4), dk(-.1, .35)); S('chest', 'rib', (5, 17.5, -7), (9, 21.5, -4.5), dk(.4)); S('chest', 'pec', (4.75, 22, -7.25), (9, 26.75, -5), dk(.3))
C('chest', 'emblem', (-4.75, 15, -7.75), (4.75, 24.5, -5.5), stamp(trim(lambda q: ramp(DS, .1 + .5 * rnd(q.i // 2, q.j // 2, 3)), RS, 1, lift=.5), SUN17, 0, 19.75, halo=False)); blob(M, 'chest', 'drop_1', (-4.5, 25.5, -7.9), 2.5, 2.5); blob(M, 'chest', 'drop_2', (4.75, 17, -7.86), 2, 2)
C('body', 'pelvis', (-6.75, 8, -4), (6.75, 12.75, 4), dk(-.2)); band(M, 'body', 'belt', (-7.25, 10.5, -5), (7.25, 12.75, 5), 1, tone(FU, (3, 2), 1.7)); C('body', 'knot', (-2, 9.75, -5.75), (2, 13, -4.5), rs(.4, .5, 3)); C('cloth_front', 'loin', (-4, 3.25, -5), (4, 11.25, -4.5), torn(clothp(RG, .3), 3.25, 3, .5, 3)); C('cloth_back', 'loin_b', (-6, 3, 4.5), (6, 11.25, 5), torn(clothp(RG, .1), 3, 3, .5, 5)); S('body', 'flap', (6.5, 4, -3.5), (7, 11.5, 3.5), torn(clothp(RG, .2), 4, 2.5, .5, 7), (0, 0, 9), (6.75, 11.5, 0))
# ---- 背の樹脂の大塊
C('hump', 'hump_a', (-8, 17, 4), (8, 29.5, 11), rs(0, .55, 2)); C('hump', 'hump_b', (-6, 28.5, .5), (6, 33.5, 9.5), rs(.25, .55, 3), (-8, 0, 3), (0, 29, 5)); C('hump', 'hump_c', (-5.75, 13.5, 3.75), (5.75, 17.5, 8.75), rs(-.25, .5, 4)); C('hump', 'hump_d', (-5, 19.5, 10.5), (4, 27, 13.5), rs(.2, .6, 5), (0, 0, -9), (0, 23, 11)); C('hump', 'hump_e', (-9.75, 21, 3), (-6, 28, 8.5), rs(.1, .5, 6), (0, 0, 8), (-8, 24, 6)); C('hump', 'hump_f', (6.5, 18.5, 3.5), (9.75, 25.5, 9), rs(-.05, .5, 7), (0, 0, 6), (8, 22, 6))
for k, (x, y, w, h) in enumerate(((-5.5, 17, 2.5, 3.5), (.5, 14, 2, 2.5), (5, 17.5, 2, 4))): blob(M, 'hump', f'hdrip_{k + 1}', (x, y, 10.9 - 2.2 * (k == 1) + .04 * k), w, h)
# ---- 腕: 深層岩の芯に樹脂の塊
S('right_arm', 'arm', (8.75, 14.75, -4), (14, 26, 1.5), dk(.1, .3)); S('right_arm', 'arm_r', (12, 15.5, -4.5), (15.75, 21.5, 2), rs(-.1, .5, 8))
R_, O_ = (0, 0, -12), (8, 26, -1); P_ = lambda n, a, z, p: S('right_pauldron', n, a, z, p, R_, O_); P_('pad', (7.25, 23.5, -6.75), (16.75, 31.5, 4.75), rs(.05, .5, 9)); P_('pad_t', (8.5, 31, -4.5), (14, 33, 2.5), rs(.4, .4, 10)); P_('pad_d', (14.75, 20.5, -4.5), (17.25, 25.5, 2.5), rs(-.3, .5, 11))
S('right_forearm', 'fore', (9.75, 6.5, -3), (14.75, 16.5, 2), dk(0, .3)); S('right_forearm', 'shell', (8.25, 7.75, -5.25), (17, 15, 4.25), rs(.05, .55, 12)); S('right_forearm', 'shell_t', (13, 14, -4), (17.5, 18.5, 3), rs(.3, .5, 13)); S('right_forearm', 'shell_b', (9, 5.75, -4.25), (15.75, 8, 3.25), rs(-.35, .5, 14))
for k, (x, y, w, h) in enumerate(((10, 8.5, 2, 3), (14.5, 9, 2.5, 4))): S('right_forearm', f'adrip_{k + 1}a', (x - w / 2, y - h / 2, -6), (x + w / 2, y + h / 2, -4.75), res(.5, .4)); S('right_forearm', f'adrip_{k + 1}b', (x - w / 4, y - h, -5.75), (x + w / 4, y - h / 2 + .25, -5), res(.2, .3))
for s, n in side2():
    b = f'{n}_hand'; bone(b, f'{n}_forearm', (12.25 * s, 4.5, -.5))
S('right_hand', 'palm', (9.25, 1.75, -3.25), (15.25, 6.25, 2.5), dk(.25)); [S('right_hand', f'claw_{k + 1}', (8.25 + .25 * (k % 2), -.75, -3.6 + 2.2 * k), (10.75 + .25 * (k % 2), 3.5, -1.7 + 2.2 * k), sidep(dk(.75 - .3 * (k % 2), crack=0))) for k in range(3)]; S('right_hand', 'claw_o', (13.5, -.5, -2.5), (15.75, 3.5, 1), sidep(dk(.5, crack=0))); S('right_hand', 'knuck', (8.75, 3.25, -4), (15.75, 5.5, -2.5), rs(.3, .4, 15))
# ---- 脚
S('right_leg', 'thigh', (1.25, 5.75, -3.25), (7.5, 10.5, 3.25), dk(0, .2)); S('right_shin', 'shin', (1, 2.75, -3.5), (7.5, 6.75, 3.25), dk(.1)); S('right_shin', 'knee', (1.75, 4.5, -4.75), (6.75, 8.5, -3), rs(0, .4, 16)); S('right_foot', 'foot', (.6, 0, -4), (8, 3.25, 4), dk(.2)); [S('right_foot', f'toe_{k + 1}', (.75 + 3.65 * k, 0, -6.5), (4.15 + 3.65 * k, 2.5, -3.5), dk(.55 - .2 * k, crack=0)) for k in range(2)]
import heavy_foes as Z; Z.resin_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'resin', None))
