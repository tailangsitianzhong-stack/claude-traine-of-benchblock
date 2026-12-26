#!/usr/bin/env python3
"""色硝子の聖騎士 glass_templar: 兜は尖頭アーチの二連窓。片方のガラスは割れ、奥の空洞に青い光。肩に小尖塔、左手に窓をそのまま外した盾、右手に青い硝子の短剣。"""
from cathedral import *
M = Model('glass_templar', 128, 2, SH, uvh=80); C, S, bone = M.C, M.S, M.bone
base(M, (0, 8.75, 0), (0, 11.25, 0), (0, 17, -.25), (4.25, 15.75, 0), (4.75, 12, 0), (2.1, 8.75, 0), (2.1, 5, -.2), (2.1, 1.75, 0), (4.5, 16.25, 0))
for n, z, r in (('front', -2.75, 4), ('back', 2.75, -6)): bone(f'cloth_{n}', 'body', (0, 9.25, z), (r, 0, 0))
for s, n in side2(): bone(f'cloth_{n}', 'body', (3.4 * s, 9.25, 0), (0, 0, 6 * s))
RH, LH = np.array([7.25, 10, -5]), np.array([-6, 11.5, -5.5]); limb(M, 'right_arm', 'right_forearm', (4.75, 7.75, 0), RH, (1, -.3, .7)); limb(M, 'left_arm', 'left_forearm', (-4.75, 7.75, 0), LH, (-1, -.4, .6)); feet(M, 2.1, 1.75, lambda s: (2.6 * s, 1.75, -.7 * s), 12)
# ---- 兜: 正面と背の尖頭アーチの板の間を、段々の石で埋める
def gap(x, y):                                                                                                 # 右の窓 (画面の左) が割れて、奥の空洞に光
    if x < .3 or y > 22.3 or y < 18.2: return None
    e = .35 * rnd(int(y * 2), 4) + .2; d = math.hypot((x - 1.6) * 1.1, (y - 20.4) * .9)
    if abs(x - 1.6) > 1.35 - e and rnd(int(y * 2), int(x * 2), 8) > .45: return None
    return gc('b', 6.8 - 2. * d) if d < 1.3 else VOID
C('head', 'helm_f', (-3.25, 17, -4), (3.25, 26.5, -3), lancet(0, 17.25, 6.5, 9.25, 'bb', 'two', hole_=gap, v=2.9)); C('head', 'helm_1', (-3, 17, -3.25), (3, 21.5, 2.75), mbl(0, .7, 5)); C('head', 'helm_2', (-2.75, 21.25, -3.2), (2.75, 23.25, 2.7), mbl(.2, 0)); C('head', 'helm_3', (-2, 23, -3.15), (2, 24.75, 2.5), mbl(.3, 0)); C('head', 'helm_4', (-1, 24.5, -3.1), (1, 26, 2.25), mbl(.5, 0)); C('head', 'helm_b', (-3.25, 17, 2.5), (3.25, 26.5, 3.25), lancet(0, 17.25, 6.5, 9.25, 'b', 'latt', v=2.8))
S('head', 'jamb', (2.9, 16.75, -4.25), (3.9, 21.25, -2.75), gi(mbl(.4, 0), 1, 'tb')); archrim(M, 'head', 'hr', 0, 20.9, -3.6, 7.6, 1.5, .9, au(.2), 3); C('head', 'ridge', (-.4, 25.9, -3.4), (.4, 27.1, 2.9), au(.1)); C('head', 'fin_v', (-.5, 26.75, -3.75), (.5, 28.75, -2.75), au(.7, 0)); C('head', 'fin_h', (-1.25, 27.4, -3.6), (1.25, 28.1, -2.9), au(.5, 0)); C('head', 'sill', (-3.75, 16.4, -4.4), (3.75, 17.4, -2.9), au(0)); C('head', 'gorget', (-3.25, 15.75, -2.75), (3.25, 17, 2.75), ld(.3))
# ---- 胴: 石の胸当て。中央に青い細窓、胸の下に金の継ぎ
C('chest', 'torso', (-3.75, 11, -2.25), (3.75, 16.75, 2.25), mbl(-.6, .6, 6)); C('chest', 'breast', (-3.5, 12, -3.25), (3.5, 16.5, -2), lancet(0, 12.1, 2.6, 4.3, 'b', 'bar', under=gi(mbl(.3, .6, 5), 1, 'ts'), faces=('north',))); C('chest', 'back', (-3.5, 11.75, 2), (3.5, 16.5, 3.25), rosep(0, 14.2, 1.9, 'b', 6, faces=('south',), under=gi(mbl(0, .5), 1, 'ts'), rings=(.4, .99))); S('chest', 'lame', (2.9, 11.5, -2.75), (4, 15.75, 2.75), mbl(.1, 0))
C('body', 'waist', (-3.25, 9, -2), (3.25, 11.5, 2), ld(0)); C('body', 'belt', (-3.75, 9, -2.75), (3.75, 10.25, 2.75), gi(ld(.6), 1, 'b')); C('body', 'buckle', (-1, 8.75, -3.4), (1, 10.75, -2.6), lancet(0, 8.75, 2, 2, 'b', 'plain', under=au(.2, 0), rw=.4, faces=('north',)))
# ---- 垂れ布: 白地に青い帯。前は十字、裾は斜めに裂ける
CROSS = ['..#..', '..#..', '#####', '..#..', '..#..', '..#..', '..#..']
C('cloth_front', 'tab_f', (-2.25, 3, -3), (2.25, 9.25, -2.5), rags(mark(robe(.5, 5), CROSS, 0, 6.6, GL['b'], 2.8), 3, 1.25, 3, .6, AU)); C('cloth_back', 'tab_b', (-3, 2, 2.5), (3, 9.25, 3), rags(robe(.2, 4.5), 2, 1.75, 5, .6, AU)); S('cloth_right', 'tab_s', (3.25, 3.75, -2.25), (3.75, 9.25, 2.25), rags(robe(0, 4.5), 3.75, 1.5, 7, .6, AU))
for k, (a, z) in enumerate(((3.75, 7.75),)): S('body', f'fauld_{k + 1}', (1.6, 4.75, -3.2 + .25 * k), (3.6 + .3 * k, 9.25, -2.2 + .25 * k), gi(mbl(.2, 0), 1, 'b'), (3, 0, 5), (2.6, 9.5, -2.5))
# ---- 肩: 切妻の小屋根に小尖塔
S('right_pauldron', 'pd', (3.4, 14.25, -2.5), (7.1, 16.75, 2.5), gi(mbl(.2, 0), 1, 'b'), (0, 0, -6), (4.5, 16, 0)); S('right_pauldron', 'pd_t', (3.75, 16.5, -1.75), (6.4, 17.75, 1.75), mbl(.5, 0), (0, 0, -6), (4.5, 16, 0)); S('right_pauldron', 'pd_w', (6.9, 14.4, -1.25), (7.35, 16.9, 1.25), lancet(0, 14.4, 2.5, 2.5, 'b', 'plain', axis='z', faces=('east', 'west')), (0, 0, -6), (4.5, 16, 0))
for s, n in side2(): spire(M, f'{n}_pauldron', f'sp_{n[0]}', (5.3 * s, 17.5, 0), 2, 6, broken=s < 0, r=(0, 0, -6 * s), o=(4.5 * s, 16, 0))
S('right_arm', 'arm', (3.3, 11.5, -1.5), (6.2, 16.5, 1.5), robe(-.5, 3.5)); S('right_arm', 'elbow', (3.3, 11.25, -1.9), (6.3, 13, 1.75), gi(mbl(.3, 0), 1, 'b')); S('right_forearm', 'fore', (3.3, 8.75, -1.6), (6.2, 12.5, 1.6), dash(mbl(.1, 0), AU, 4, at=(1,))); S('right_forearm', 'glove', (3.5, 6.5, -1.5), (6, 9, 1.5), ld(.6))
# ---- 脚: 細いアーチを彫った脛当て
S('right_leg', 'thigh', (.6, 4.75, -1.6), (3.6, 9, 1.6), robe(-1., 3.5)); S('right_shin', 'shin', (.7, 1.5, -1.5), (3.5, 5.5, 1.5), ld(.2)); S('right_shin', 'greave', (.75, 1.6, -2.25), (3.45, 5.5, -.75), lancet(2.1, 1.75, 1.6, 3, 'b', 'plain', under=gi(mbl(.3, 0), 1, 't'), faces=('north',), rim='L', v=2.4)); S('right_shin', 'knee', (.9, 4.6, -2.75), (3.3, 6.5, -1.25), gi(mbl(.5, 0), 1, 'tb')); S('right_foot', 'boot', (.6, 0, -1.9), (3.6, 2.1, 1.9), mbl(-.3, 0)); S('right_foot', 'toe', (.9, 0, -3.5), (3.3, 1.5, -1.75), gi(mbl(.2, 0), 1, 'b'))
# ---- 短い剣: 鉛の芯に青い硝子の刃
H = hold(M, 'sword', 'right_forearm', RH, (.12, .75, -.65)); A = lambda n, a, z, p, *r: C('sword', n, H + a, H + z, p, *r)
A('sw_grip', (-.6, -1.75, -.6), (.6, 1.75, .6), strap(.6, stud=9)); A('sw_pom', (-.9, -2.9, -.9), (.9, -1.5, .9), glassbox('b', 3.6)); A('sw_guard', (-2.75, 1.5, -.8), (2.75, 2.5, .8), au(.2, 0)); A('sw_eye', (-1, 1.25, -1), (1, 3.25, 1), glassbox('b', 4.2))
def edgeb(cx, y0, L, W):
    def f(q):
        if flat_(q): return gc('b', 4.6)
        x = q.x - cx if q.face in ('north', 'south') else 0; u = (q.y - y0) / L
        if abs(x) < .3 and u < .8 and q.face in ('north', 'south'): return ramp(LD, 2.2)
        j = (q.y + abs(x) * .8 - y0) % 3; return ramp(LD, 1.6) if j < .5 and u < .85 and q.face in ('north', 'south') else gc('b', 3. + 2. * u + (1.3 if abs(x) > W / 2 - .6 else 0) + .6 * (x > 0))
    return f
for k, (w, y0, y1) in enumerate(((2.5, 2.4, 9), (2, 9, 11), (1, 11, 12.25))): A(f'sw_bl{k + 1}', (-w / 2, y0 - .02 * k, -.35 + .03 * k), (w / 2, y1, .35 - .03 * k), edgeb(H[0], H[1] + 2.4, 9.8, w))
# ---- 盾: 尖頭アーチの窓。鉛の枠、二連の窓と小さな薔薇。左下のガラスが欠けている
B = hold(M, 'shield', 'left_forearm', LH + [-.6, 0, -1.6], (.06, 1, .08), (.18, 0, 1)); sh = lambda n, a, z, p, *r, **k: C('shield', n, B + a, B + z, p, *r, **k); Y0, HH, W = -8.5, 17.5, 8.5; ys = Y0 + HH - archh(W)
def chip(x, y): return ramp(LD, .4) if x > 1.1 and y - B[1] < -4.6 + .9 * ((x * 2) % 2) + x * .5 and y - B[1] > -7.4 else None
sh('sh_f', (-W / 2, Y0, -.5), (W / 2, Y0 + HH, 0), lancet(B[0], B[1] + Y0, W, HH, 'bb', 'two', rim='L', hole_=chip, v=3.1)); sh('sh_b', (-W / 2, Y0, .04), (W / 2, Y0 + HH, .54), lancet(B[0], B[1] + Y0, W, HH, 'b', 'latt', rim='L', v=2.4, n=6)); [sh(f'sh_{m[0]}', *mm(g, (W / 2 - .7, Y0 - .25, -.9), (W / 2 + .35, ys + .3, .9)), gi(ld(1.2), 1, 'tb', gap=0)) for g, m in side2()]; sh('sh_sill', (-W / 2 - .75, Y0 - .75, -1.1), (W / 2 + .75, Y0 + .5, 1.1), au(.2)); archrim(M, 'shield', 'sh_r', B[0], B[1] + ys, B[2], W + .6, 1.7, 1., ld(1.3), 3); sh('sh_key', (-.75, Y0 + HH - .75, -1.1), (.75, Y0 + HH + 1.25, 1.1), au(.5, 0)); sh('sh_boss', (-1.25, -1.5, -1.25), (1.25, 1, -.4), mbl(.6, 0), (0, 0, 45), fl(B + [0, -.25, 0])); sh('sh_boss2', (-.75, -1., -1.75), (.75, .5, -1.2), glassbox('b', 4.4), (0, 0, 45), fl(B + [0, -.25, 0])); sh('sh_mull', (-.4, Y0 + .25, -.85), (.4, ys + 1, -.45), au(0))
import cath_small as Z; Z.templar_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'templar', None))
