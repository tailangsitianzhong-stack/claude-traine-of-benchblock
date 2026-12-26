#!/usr/bin/env python3
"""燭台の助祭 candle_deacon: 頭は九本のろうそくの燭台。垂れたろうが肩まで固まり、襟の奥は黄の光だけ。釣鐘の形の長い法衣、右手に小さな鐘、左手に灯明の皿。"""
from cathedral import *
M = Model('candle_deacon', 128, 2, SH, uvh=112); C, S, bone = M.C, M.S, M.bone; rb = lambda l=0., k=4.5, **kw: robe(l, k, **kw)
base(M, (0, 6, 0), (0, 10.25, .25), (0, 16, -.75), (4, 14.25, 0), (4.6, 10.75, 0), (2, 6, 0), (2, 4, 0), (2, 1.5, 0), (4, 15, 0)); nolegs(M)
for n, z, r in (('front', -3.4, 9), ('back', 3.4, -10)): bone(f'cloth_{n}', 'body', (0, 7.75, z), (r, 0, 0))
for s, n in side2(): bone(f'cloth_{n}', 'body', (3.9 * s, 7.75, 0), (0, 0, 13 * s))
RH, LH = np.array([6.5, 12.25, -6]), np.array([-5.5, 9.5, -6]); limb(M, 'right_arm', 'right_forearm', (4.6, 6.75, 0), RH, (1, -.7, .3)); limb(M, 'left_arm', 'left_forearm', (-4.6, 6.75, 0), LH, (-1, -.7, .3))
# ---- 頭: 金の軸と受け皿、太いろうそく1本と細いろうそく8本
def eyes(q):
    if q.face != 'north': return VOID
    d = math.hypot((abs(q.x) - 1.3) * 1.1, (q.y - 16.6) * 1.); return gc('y', 5.4 - 2. * d) if d < .95 else gc('y', 2.2 - .9 * math.hypot(q.x * .7, q.y - 15.2)) if math.hypot(q.x * .7, q.y - 15.2) < 1.4 else VOID
C('head', 'dark', (-2.5, 15, -3.25), (2.5, 18.5, 1.5), eyes); hc = np.array([0, 18.5, -.75])
for a in (0, 45): C('head', f'dish_{"ab"[a > 0]}', hc + [-3.25, 0, -3.25], hc + [3.25, 1, 3.25], lambda q: gi(ld(1.), 1, 'tb', gap=.05)(q) if not flat_(q) else wax(-.2)(q), (0, a, 0), fl(hc)); share(M, 'dish')
bone('candle_1', 'head', hc)
def candle(b, n, c, w, h, seed, fw=2., fh=3.):
    """ろうそく: 溶けた肩、垂れた筋、芯、火 (独立した骨 flame_)"""
    c = np.array(c, float); 
    def p(q):
        if q.face == 'up': return gc('y', 4.6) if min(edge(q)) > 0 else ramp(WAX, 5)
        if q.face == 'down': return ramp(WAX, 1)
        u = q.j / q.h; L = 2 + 4 * rnd(q.i // 2, q.n, F(q), seed); return gc('y', 3.9 - .5 * q.j) if q.j < 2 else ramp(WAX, 5. if q.j < L + 1 and q.i % 2 else 4.2 - 2. * u + (noise(q, 3, seed) - .5))
    C(b, n, c - [w / 2, 0, w / 2], c + [w / 2, h, w / 2], p); f = fl(c + [0, h, 0]); k = n.split('_')[1]; bone(f'flame_{k}', b, f); flame(M, f'flame_{k}', f'fl{k}', f, fw, fh, 'y', 0)
candle('head', 'can_1', hc + [0, .75, 0], 2.5, 4.5, 1, 2.5, 3.5)
for k in range(6):
    a = math.radians(60 * k + 30); r = 2.7; h = (3.25, 2, 3.75, 2.5, 3., 1.5)[k]; candle('head', f'can_{k + 2}', hc + [r * math.sin(a), .75, -r * math.cos(a)], 1.5, h, k + 2, 1.5, 2.5)
for s, m in side2():                                                                                              # 左右へ曲がって伸びる腕と、その先の灯
    C('head', f'arm_{m[0]}1', *mm(s, (2.75, 18.25, -1.25), (5.25, 19.1, -.25)), au(.2)); C('head', f'arm_{m[0]}2', *mm(s, (4.4, 18.4, -1.2), (5.2, 20.75, -.3)), au(.4)); C('head', f'arm_{m[0]}3', *mm(s, (3.9, 20.5, -1.7), (5.7, 21.1, .2)), au(.5)); candle('head', f'can_{8 if s > 0 else 9}', (4.8 * s, 21, -.75), 1.25 if 0 else 1.5, 1.75, 9, 1.5, 2.5)
twin(M, 'arm_r', 'arm_l')
C('head', 'drip_f', (-3.75, 14.25, -4.4), (3.75, 18.9, -3.9), drips(wax(.3), 18.9, 4.6, 5, eyes=2.3)); C('head', 'drip_b', (-3.75, 14.5, 2.4), (3.75, 18.9, 2.9), drips(wax(0), 18.9, 4.4, 7)); S('head', 'drip_s', (3.6, 15, -3.75), (4.1, 18.85, 2.25), drips(wax(-.1), 18.85, 3.75, 4))
# ---- 襟の奥: 空洞の光と、立ち襟
C('chest', 'hollow', (-2.5, 14.25, -3), (2.5, 16.5, 1.75), lambda q: gc('y', 5.4 - .9 * abs(q.x) - .4 * abs(q.y - 15.6)) if q.face == 'north' else VOID)
for s, m in side2(): C('chest', f'col_{m[0]}', *mm(s, (2.4, 14, -3.4), (3.6, 17.25, 2.5)), lambda q: ramp(AU, 4.2) if q.j < 1 and not flat_(q) else robe(.4, 4)(q), (0, 0, -9 * s), (3 * s, 14, 0))
twin(M, 'col_r', 'col_l'); C('chest', 'col_b', (-3.25, 14, 1.75), (3.25, 17.75, 2.9), lambda q: ramp(AU, 4.2) if q.j < 1 and not flat_(q) else robe(.2, 4)(q), (-8, 0, 0), (0, 14, 2))
# ---- 肩掛け (溶けたろうの粒) と釣鐘形の法衣
C('chest', 'cape', (-5, 11.75, -3.5), (5, 14.75, 3.4), lambda q: robe(.2, 4, hem='G', hw=1)(q)); C('chest', 'cape_t', (-3.9, 14, -2.9), (3.9, 15.1, 2.8), robe(.6, 4)); C('chest', 'capew', (-5.4, 11.75, -3.9), (5.4, 14.9, 3.8), drips(wax(.4), 14.9, 3.1, 11)); C('chest', 'hump', (-3, 11, 2.75), (3, 15, 4.75), robe(-.2, 4))
C('chest', 'torso', (-3.9, 8.75, -2.75), (3.9, 12.5, 2.75), rb(-.4)); C('body', 'cinct', (-4.25, 7.5, -3.25), (4.25, 9, 3.25), gi(latt('y', 5, 3.2, rim=au(.1)), 1, 'tb', gap=.05)); C('body', 'skirt_1', (-4.1, 4.5, -3.4), (4.1, 8, 3.4), rb(-.3)); C('body', 'skirt_2', (-4.5, 1.5, -3.75), (4.5, 5, 3.75), rb(-.9))
win = lambda cx, p: lancet(cx, 1.75, 2.75, 4.75, 'yy', 'bar', under=p, faces=('north', 'south'), v=3.3, seed=int(cx) + 2)
def arcade(p, cs):
    W = [win(c, p) for c in cs]
    def f(q): x = q.x if q.face in ('north', 'south') else 99; k = min(range(len(cs)), key=lambda i: abs(cs[i] - x)); return W[k](q)
    return f
def arcz(p): return lancet(0, 1.75, 2.75, 4.75, 'yy', 'bar', under=p, faces=('east', 'west'), axis='z', v=3.3)
C('cloth_front', 'sk_f', (-4.25, .25, -4), (4.25, 8.25, -3.4), arcade(rb(.3, hem='G', hw=1), (-2.75, 2.75))); C('cloth_front', 'sk_ff', (-1.25, .5, -4.6), (1.25, 9, -4), rags(dash(robe(.8, 5), AU, 4.2, at=(1,)), .5, .75, 2, .6, AU)); C('cloth_back', 'sk_b', (-4.6, .25, 3.4), (4.6, 8.25, 4), arcade(rb(.1, hem='G', hw=1), (-2.75, .25, 3.25))); S('cloth_right', 'sk_s', (3.75, .25, -3.9), (4.35, 8.25, 3.9), arcz(rb(.1, hem='G', hw=1)))
C('body', 'pool', (-5, 0, -4.5), (5, .5, 4.5), cut(lambda q: None if q.face in ('down',) or (q.face == 'up' and math.hypot(q.x / 5, q.z / 4.5) > .82 + .2 * rnd(int((math.atan2(q.x, q.z) + 3.2) * 3), 4)) or not flat_(q) else ramp(WAX, 3.4)))
# ---- 腕
S('right_arm', 'arm', (2.9, 10, -1.6), (6, 14.75, 1.6), rb(.2, 3.5)); S('right_forearm', 'sleeve', (2.9, 8.5, -2), (6.3, 11.75, 2), rb(.3, 3.5)); S('right_forearm', 'cuff', (2.7, 7.6, -2.3), (6.5, 8.9, 2.3), lambda q: VOID if q.face == 'down' and min(edge(q)) > 0 else au(.2)(q)); S('right_forearm', 'hand', (3.6, 5.75, -1.1), (5.6, 8, 1.1), wax(.2))
# ---- 小さな鐘: 柄を握り、鐘は手の下。舌は別の骨
H = hold(M, 'bell', 'right_forearm', RH, (.1, 1, -.12)); A = lambda n, a, z, p, *r: C('bell', n, H + a, H + z, p, *r)
bp = lambda l=0.: (lambda q: (VOID if q.face == 'down' and min(edge(q)) > 0 else au(l)(q)))
A('bl_grip', (-.5, -1.25, -.5), (.5, 2, .5), strap(.7, stud=9)); A('bl_ring', (-.9, 1.75, -.35), (.9, 3.25, .35), au(.5, 0)); A('bl_top', (-1.25, -2.25, -1.25), (1.25, -1, 1.25), bp(.5)); A('bl_body', (-1.75, -4.25, -1.75), (1.75, -2, 1.75), lambda q: gc('y', 4.4 - .4 * (q.i % 3)) if not flat_(q) and q.j in (1, 2) and q.i % 3 else bp(.2)(q)); A('bl_lip', (-2.25, -5.25, -2.25), (2.25, -4, 2.25), bp(.4)); bone('clapper', 'bell', fl(H + [0, -3, 0])); C('clapper', 'clap', H + [-.5, -6, -.5], H + [.5, -3.25, .5], ld(1.6))
# ---- 左手の灯明の皿
q0 = hang(M, 'votive', 'left_forearm', LH + [0, .25, 0]); C('votive', 'vt_dish', q0 + [-2, 0, -2], q0 + [2, .75, 2], au(.2)); C('votive', 'vt_can', q0 + [-1, .6, -1], q0 + [1, 2.5, 1], lambda q: gc('y', 4.4 - .5 * q.j) if q.j < 2 or q.face == 'up' else wax(.1)(q)); f = fl(q0 + [0, 2.5, 0]); bone('flame_10', 'votive', f); flame(M, 'flame_10', 'flv', f, 1.5, 2.5, 'y', 0)
import cath_small as Z; Z.deacon_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'deacon', None))
