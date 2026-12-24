#!/usr/bin/env python3
"""深淵の魂喰らいの冥竜 ash_revenant: 魂の火で動く骨の竜。脚はなく、背骨がそのまま長い尾になって床の火の輪へ巻き、先に灯籠を提げる。翼の膜は青い炎。"""
from abyss import *
M = Model('ash_revenant', 256, 2, SH, uvh=256); C, S, bone = M.C, M.S, M.bone; M.pad = 1
BD_ = [(30, 25, 36), (52, 44, 58), (77, 66, 82), (106, 93, 110), (140, 127, 143)]; bo = lambda l=0., **k: soft(BD_, l, k=3.5, **k); hg = lambda l=0.: soft(HG, l, k=3)
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 25, 8)); bone('chest', 'body', (0, 28, 5)); bone('neck', 'chest', (0, 37, -2)); bone('head', 'neck', (0, 41, -11)); bone('jaw', 'head', (0, 39.5, -12), (-30, 0, 0)); bone('core', 'chest', (0, 29, 1)); bone('head_fire', 'jaw', (0, 37.5, -17))
for s, n in side2(): bone(f'{n}_arm', 'chest', (6.5 * s, 33, -2)); bone(f'{n}_forearm', f'{n}_arm', (6.5 * s, 24, -2)); bone(f'{n}_wing', 'chest', (4 * s, 38, 3), (0, -14 * s, 0)); bone(f'{n}_wing_tip', f'{n}_wing', (17 * s, 52, 4), (0, -10 * s, 0))
RH, LH = np.array([11.5, 19.5, -9]), np.array([-11.5, 19.5, -9]); bone('right_hand', 'right_forearm', (6.5, 15.5, -2)); bone('left_hand', 'left_forearm', (-6.5, 15.5, -2)); limb(M, 'right_arm', 'right_forearm', (6.5, 15.5, -2), RH, (.8, -.2, 1)); limb(M, 'left_arm', 'left_forearm', (-6.5, 15.5, -2), LH, (-.8, -.2, 1))
# ---- 頭
def skl(q):
    if q.face in ('east', 'west') and -18.5 < q.z < -13.5 and 42 <= q.y < 45.5:
        u = (q.z + 18.5) / 5; return glowc(5) if .15 < u < .85 and 42.3 + u * .8 <= q.y < 44.6 + u * .8 else VOID
    return bo(.2)(q)
def snt(q):
    if q.face == 'north' and 1 <= abs(q.x) < 2 and 43 <= q.y < 44: return VOID
    return bo(.35)(q)
C('head', 'skull', (-4.5, 39.5, -19), (4.5, 46.5, -9), skl); C('head', 'skull_t', (-3.5, 46.5, -17.5), (3.5, 48, -9.5), bo(.5)); S('head', 'browr', (2.5, 45, -20.5), (5.25, 46.75, -12), bo(.7), (0, 0, -8), (3, 46, -14)); S('head', 'orbit', (4.4, 40.5, -19.5), (5, 42.25, -12), bo(.5)); C('head', 'snout', (-3.5, 40.5, -28), (3.5, 44.5, -18.5), snt); C('head', 'snout_r', (-2, 44.25, -25.5), (2, 45.75, -18), bo(.5)); S('head', 'nostril', (.75, 43.75, -28.75), (3, 45.5, -26.25), bo(.7)); C('head', 'snout_f', (-3, 40, -28.75), (3, 42.5, -27), bo(.2))
tooth = lambda q: ramp(BO, 3.2 - 1.6 * (q.y < 38.5)); 
for k, (x, z, h) in enumerate([(1, -28.5, 2), (2.75, -27.75, 3), (2.9, -25, 1.75), (2.9, -23, 2.25), (2.9, -21, 1.5)]): S('head', f'tooth_{k + 1}', (x - .5, 41 - h, z), (x + .5, 41, z + 1), fang(BO))
C('jaw', 'jaw_b', (-3.25, 36.25, -26.5), (3.25, 38.25, -12), bo(.1)); S('jaw', 'jaw_s', (2.75, 37, -20), (4, 40.5, -10.5), bo(.3)); C('jaw', 'jaw_f', (-2.75, 35.5, -27.5), (2.75, 38.75, -25.5), bo(.4)); C('jaw', 'chin_sp', (-.5, 33.5, -25), (.5, 36.5, -23.5), hg(.6))
for k, (x, z, h) in enumerate([(1, -27, 1.75), (2.5, -26.25, 2.75), (2.75, -23.5, 1.75), (2.75, -21.25, 2)]): S('jaw', f'jtooth_{k + 1}', (x - .5, 38, z), (x + .5, 38 + h, z + 1), lambda q: ramp(BO, 1.4 + 2.2 * (1 - q.j / q.h)))
flame(M, 'head_fire', 'mf', (0, 38.2, -18), 6, 5, 3, 3, 0); C('jaw', 'throat', (-2.75, 38, -21), (2.75, 39, -12.5), lambda q: glowc(4 + rnd(q.i // 2, q.j // 2))); C('head', 'palate', (-3, 38.75, -18.5), (3, 39.75, -10), lambda q: glowc(3.4 + 1.4 * rnd(q.i // 2, q.j // 2)))
for s, m in side2():
    m = m[0]; H_ = lambda nm, p, L: path(M, 'head', f'{nm}_{m}', (p[0] * s, p[1], p[2]), [((d[0] * s, d[1], d[2]), w, l) for d, w, l in L], lambda u: hg(u))
    H_('hornA', (3, 47, -11), [((.25, .45, 1), 3.25, 4), ((.25, .9, .7), 2.75, 4), ((.1, 1, .05), 2.25, 3.5), ((0, 1, -.45), 1.25, 3)]); H_('hornB', (4.5, 44, -10), [((.6, .15, 1), 2.25, 3), ((.4, .45, .8), 1.75, 2.75), ((.1, 1, .5), 1, 2)]); H_('hornC', (4.25, 41, -10.5), [((.7, -.2, 1), 1.75, 2.5), ((.4, .15, 1), 1, 2)]); H_('hornD', (3.75, 47, -16), [((.4, .7, .7), 1.25, 2.25)])
# ---- 首と背骨
def vert(b, n, p, d, w, spk=0, glow=1, h=None):
    """椎骨: 胴 + 棘。p: 中心 d: 尾の方への向き"""
    p = np.array(p, float); o = [float(v) for v in p]; r = euler(basis(d, (0, 1, 0) if abs(unitv(d)[1]) < .8 else (0, 0, 1))); L = h or w * .75; q_ = lambda a: round(a * 2) / 2
    C(b, n, p - [w / 2, L / 2, w / 2 * .9], p + [w / 2, L / 2, w / 2 * .9], bo(.25), r, o); C(b, n + '_w', p - [w / 2 + w * .2, L / 4, w * .2], p + [w / 2 + w * .2, L / 4, w * .2], bo(.6), r, o)
    if spk: C(b, n + '_s', p + [-w * .12, -L * .3, w * .4], p + [w * .12, L * .25, w * .4 + spk], hg(.5), euler(basis(d, (0, 1, 0) if abs(unitv(d)[1]) < .8 else (0, 0, 1)) @ rot((-24, 0, 0))), o)
glow_ = lambda q: glowc(4 + 1.2 * (rnd(q.i, q.j, q.n) - .4))
def cord(b, n, p, q, w): seg(M, b, n, p, q, w, w, glow_, over=0)
NK = [(0, 37.5, 0), (0, 40, -3), (0, 41.5, -6), (0, 42.5, -9.5)]
for k, (p, q) in enumerate(zip(NK, NK[1:])): m = (np.array(p) + q) / 2; vert('neck', f'neck_{k + 1}', m, np.array(p) - q, 5.5 - .4 * k, 4)
seg(M, 'neck', 'neck_g', NK[0], NK[3], 3.5, 3.5, glow_)
for k, (x, y, z) in enumerate([(3.6, 38.5, -3.5), (0, 34.8, -3.8)]): pass
chain1(M, 'neck', 'nch', [(-3.9, 41.5, -1.5), (-3.9, 37, -4.5), (0, 35.2, -5.5), (3.9, 37, -4.5), (3.9, 41.5, -1.5)], IS, 1.5, 2.5); hangchain(M, 'neck', 'neck_chain', (1.5, 35.5, -5.5), 6)
SP = [(0, 37.5, .5), (0, 36.5, 4.5), (0, 33.5, 8), (0, 29.5, 10), (0, 25, 10.5)]
for k, (p, q) in enumerate(zip(SP, SP[1:])): vert('chest' if k < 3 else 'body', f'spine_{k + 1}', (np.array(p) + q) / 2, np.array(q) - p, 5.25 - .3 * k, (4.5, 4, 3.5, 3)[k], h=3.75)
seg(M, 'chest', 'spine_g', SP[0], SP[2], 3, 3, glow_); seg(M, 'body', 'spine_g2', SP[2], SP[4], 3, 3, glow_)
# ---- 肋骨と中の火
RB = [((0, 36, .5), 5.75, -5.5), ((0, 33.5, 3.5), 6.25, -5), ((0, 30.5, 6), 5.5, -4), ((0, 27.5, 7.5), 4.25, -2.5)]
for k, ((_, y, z), w, dz) in enumerate(RB):
    a, b, c, d = (1.25, y + .5, z + 1.5), (w, y - .5, z), (w - .25, y - 4.5, z + dz * .55), (w * .4, y - 7, z + dz * 1.05)
    for j, (p, q) in enumerate(((a, b), (b, c), (c, d))):
        n = unitv(np.array([1., .3, 0]) if j else np.array([0, 1., 0])); L = np.subtract(q, p); r = euler(basis(L, n)); o = [float(v) for v in p]; Ln = float(np.linalg.norm(L)); S('chest', f'rib_{k + 1}{"abc"[j]}', (o[0] - .5, o[1] - .35, o[2] - .5), (o[0] + .5, o[1] + Ln + .35, o[2] + .5), bo(.45 - .12 * j), r, o)
C('chest', 'sternum', (-1.25, 25, -5.75), (1.25, 31, -4.25), bo(.5), (-32, 0, 0), (0, 29, -5)); fc = fires((0, 28, 1), 5.2, .42, 4); C('core', 'fire_a', (-3.5, 25.5, -2), (3.5, 33.5, 4.5), fc, (-24, 0, 0), (0, 29, 1)); C('core', 'fire_b', (-2.5, 24, 1), (2.5, 31, 6.5), fires((0, 27, 3), 5.2, .4, 4), (-24, 0, 0), (0, 29, 1)); S('chest', 'collarb', (1, 34.5, -4), (7, 36.5, -1.5), bo(.4), (0, 0, -14), (1, 35.5, -3))
# ---- 腕
S('right_arm', 'shoulder', (4.75, 31.5, -3.75), (8.25, 35, -.25), bo(.6)); S('right_arm', 'arm', (5.5, 24, -3), (7.5, 32.5, -1), bo(.2)); S('right_forearm', 'elbow', (5, 22.75, -3.5), (8, 25.25, -.5), bo(.6)); S('right_forearm', 'fore_a', (5.25, 17, -3), (6.4, 24, -1), bo(.3)); S('right_forearm', 'fore_b', (6.9, 17, -3), (8, 24, -1), bo(.1)); S('right_forearm', 'wrist', (4.9, 15.5, -3.5), (8.1, 17.5, -.5), bo(.5)); S('right_hand', 'palm', (4.9, 12.75, -3), (8.1, 15.75, -1), bo(.2))
for k in range(4): x = 4.75 + .95 * k; S('right_hand', f'claw_{k + 1}', (x, 9.75, -3), (x + .8, 13, -2), bo(.5), (-14, 0, 6 - 4 * k), (x + .4, 13, -2.5)); S('right_hand', f'clawt_{k + 1}', (x + .05, 7.25, -2.1), (x + .7, 10, -1.35), hg(.8), (14, 0, 6 - 4 * k), (x + .4, 13, -2.5))
S('right_hand', 'cthumb', (4, 11, -3.75), (4.9, 14.5, -2.75), hg(.4), (-20, 0, 26), (4.5, 14.5, -3))
for s, n, L in ((1, 'right', 7), (-1, 'left', 11)): hangchain(M, f'{n}_forearm', f'{n}_wrist_chain', (6.5 * s, 16, -3.5), L); 
S('right_forearm', 'shackle', (4.6, 16.75, -3.9), (8.4, 18, -.1), isl)
# ---- 翼: 骨の指と、炎の膜
W0, TIPS = np.array([17., 52, 4]), [((32, 60.5, 4), (52, 58, 4)), ((33, 51, 4), (47, 41, 4)), ((27, 42, 4), (34, 28, 4)), ((19, 40, 4), (18, 28, 4))]
def poly(q):
    x, y = abs(q.x), q.y; P = [np.array(W0[:2])]; T_ = [np.array(t[1][:2], float) for t in TIPS] + [np.array([6., 37])]; J = [np.array(t[0][:2], float) for t in TIPS] + [np.array([8., 42])]; p = np.array([x, y]); a = lambda v: math.degrees(math.atan2(v[1], v[0])) if v[0] > 0 or v[1] > 0 else math.degrees(math.atan2(v[1], v[0])) 
    A = [math.degrees(math.atan2(*(j - P[0])[::-1])) for j in J]; B = [math.degrees(math.atan2(*(t - P[0])[::-1])) for t in T_]; v = p - P[0]; r = math.hypot(*v); th = math.degrees(math.atan2(v[1], v[0])); fix = lambda z: z if z <= 90 else z - 360
    th = fix(th); A = [fix(z) for z in A]; B = [fix(z) for z in B]
    for k in range(4):
        lerp = lambda q0, q1, rr: q0 + (q1 - q0) * min(1, rr); R0, R1 = np.linalg.norm(T_[k] - P[0]), np.linalg.norm(T_[k + 1] - P[0]); j0, j1 = np.linalg.norm(J[k] - P[0]), np.linalg.norm(J[k + 1] - P[0])
        e0 = A[k] if r < j0 else lerp(A[k], B[k], (r - j0) / (R0 - j0)); e1 = A[k + 1] if r < j1 else lerp(A[k + 1], B[k + 1], (r - j1) / (R1 - j1))
        if e1 <= th <= e0: u = (e0 - th) / max(1e-6, e0 - e1); lim = ((1 - u) * R0 + u * R1) * (1 - .16 * math.sin(math.pi * u)); return k, u, r / lim, r
    return None
def memb(s):
    def f(q):
        if q.face not in ('north', 'south'): return None
        z = poly(q)
        if not z: return None
        k, u, v, r = z; i, j = int(abs(q.x)), int(q.y); n = vn(i * .28, j * .28, k); e = .92 - .22 * rnd(int(u * 9), k, 5)
        if v > e or (v > .35 and n > .8) or (v > .7 and rnd(i // 2, j // 2, k) > .82): return None
        w = vn((i - j) * .22, (i + j) * .5, k + 5); return glowc(.6 + 4.6 * w * w + .8 * (1 - v)) if w > .22 else lit(mix(LV[0], BD_[0], .4))
    f.cut = True; return f
def vn(x, y, s): i, j = math.floor(x), math.floor(y); u, v = x - i, y - j; u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v); g = lambda a, b: rnd(i + a + 60, j + b + 60, s, 77); return (g(0, 0) * (1 - u) + g(1, 0) * u) * (1 - v) + (g(0, 1) * (1 - u) + g(1, 1) * u) * v
def bonep(b, n, p, q, w, l=.3, knob=1):
    seg(M, b, n, p, q, w, w, bo(l), over=.2)
    if knob: o = np.array(p, float); C(b, n + '_k', o - w * .72, o + w * .72, bo(l + .4), (0, 0, 30), [float(v) for v in o])
for s, n in side2():
    f = lambda p: np.array(p, float) * [s, 1, 1]; m = n[0]; bonep(f'{n}_wing', f'wa_{m}', f((4, 37, 3)), f((9, 41, 4)), 3.25); bonep(f'{n}_wing', f'wb_{m}1', f((9, 41, 4)), f((16.2, 51.2, 4)), 1.75, .4); bonep(f'{n}_wing', f'wb_{m}2', f((11, 39.8, 4)), f((17.8, 50, 4)), 1.5, .1, 0)
    b = f'{n}_wing_tip'; o = f(W0); C(b, f'wjoint_{m}', o - 2.25, o + 2.25, bo(.6), (0, 0, 35), [float(v) for v in o]); path(M, b, f'wclaw_{m}', o + [-.5 * s, 1, 0], [((-.5 * s, 1, -.2), 2.5, 3), ((.1 * s, 1, -.1), 2, 2.5), ((.7 * s, 1, 0), 1.25, 2)], lambda u: hg(.3 + u))
    for k, (j, t) in enumerate(TIPS):
        w = (2.25, 1.75, 1.5, 1.5)[k]; bonep(b, f'wf_{m}{k + 1}a', o, f(j), w, .3, 0); d = unitv(f(t) - f(j)); e = f(t) - d * (6, 4.5, 4, 3.5)[k]; bonep(b, f'wf_{m}{k + 1}b', f(j), e, w * .85, .2); path(M, b, f'wt_{m}{k + 1}', e, [(d, w * 1.1, (3.5, 2.5, 2.5, 2)[k]), (unitv(d + [0, -.6, 0]), w * .7, 2.5)], lambda u: hg(.4 + u))
    C(b, f'memb_{m}', *mm(s, (6, 28, 4.6), (52, 62, 5.1)), memb(s))
# ---- 尾
TP = [(0, 25, 10.5), (.5, 20, 11.5), (1.5, 14.5, 11), (2, 9.5, 8.5), (.5, 5.5, 4.5), (-4, 3.8, 1), (-9, 4, -1), (-13.5, 6.5, 0), (-17.5, 10, 2), (-20.5, 14, 4.5)]; tb = 'body'
for k, (p, q) in enumerate(zip(TP, TP[1:])):
    p, q = np.array(p, float), np.array(q, float)
    if k < 8: bone(f'tail_{k + 1}', tb, p); tb = f'tail_{k + 1}'
    L = np.linalg.norm(q - p); w = 5.25 - .38 * k; cord(tb, f'tail_g{k + 1}', p, q, round(w * 1.2) / 2)
    for j in range(2): vert(tb, f'tv_{k + 1}{"ab"[j]}', p + (q - p) * (.27 + .5 * j), q - p, w - .15 * j, (2.25 - .15 * k) if k < 7 else 0, h=L * .4)
bone('tail_lantern', tb, TP[-1], (0, 24, -14)); o = np.array(TP[-1], float); C('tail_lantern', 'tl_neck', o - [1, .5, 1], o + [1, 2, 1], bo(.5)); lamp(M, 'tail_lantern', 'tl', o + [0, 11.5, 0], 6, 6.5, [mix(a, b, .5) for a, b in zip(IS, HG + [HG[-1]])], post=2); bone('lantern_fire', 'tail_lantern', o + [0, 11.5, 0]); flame(M, 'lantern_fire', 'lf', o + [0, 11.25, 0], 5, 6, 21, 2, 3)
bone('tail_chain', 'tail_3', (3.5, 12, 7)); chain1(M, 'tail_chain', 'tch', [(3.5, 12, 7), (5.5, 7.5, 4), (3, 4.5, -1), (-2, 4, -3)], IS, 1.5, 2.5)
# ---- 床の火の輪と鬼火
bone('ring', 'root', (0, 0, 3)); firering(M, 'ring', 'fr', (-4, 0, 3), 13, 12, 7.5, 9, 4, 10); bone('ring_in', 'root', (-4, 0, 3)); firering(M, 'ring_in', 'fi', (-4, 0, 3), 7, 7, 6, 5, 9, 4)
for k, (x, y, z) in enumerate([(17, 30, -14), (-20, 34, -8), (15, 8, -10), (-6, 60, 8)]):
    b = f'wisp_{k + 1}'; bone(b, 'root', (x, y, z), (0, 25 * k, 0)); c = np.array([x, y, z], float); C(b, b + '_c', c - 1.5, c + 1.5, lambda q: ramp(LV, 1.5) if min(edge(q)) == 0 else glowc(4.7 - rnd(q.i, q.j))); flame(M, b, b + 'f', c + [0, 1.5, 0], 3, 4, 31 + k, 2, 1)
burst_(M, 'fx_flash', (0, 30, 0), 3, [(math.sin(a) * r, y, math.cos(a) * r, w, w, 1) for a, r, y, w in ((0, 0, 0, 3), (1, 3, 2, 1.5), (2.1, 4, -2, 1.5), (3.3, 3, 3, 2), (4.4, 5, 1, 1.5), (5.4, 4, -3, 1.5), (.5, 6, 0, 1.5), (3.8, 6, -1, 1.5))])
if __name__ == '__main__':
    import abyss_big; finish(M, abyss_big.wyrm)
