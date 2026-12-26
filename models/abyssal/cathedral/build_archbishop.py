#!/usr/bin/env python3
"""冥魂の大司教 abyssal_judgment_archbishop: 三重冠の上に白銀の光輪が浮いて回り、割れた面の奥が燃える。司教杖の薔薇窓の中に人魂。4枚の翼は元の4色のまま、縁だけ白銀。
背から白銀の光条が翼の間へ伸び、裾の聖堂の窓から炎がもれる。新しい動き cross。"""
from common import *
M = cath('build_archbishop'); G = mob.G; C = M.C; M.keep = ('wing_', 'fx_ray_')
# ---- 翼: ガラスは元の4色、鉛の縁は白銀
LD1 = list(G.LD); LDS = hx('#34323f #5c5a70 #82819a #a9a8c0 #c4c3d8 #e2e0f0 #fcfbff'); GL1 = {k: list(v) for k, v in G.GL.items()}
def own(p):
    def f(q):
        for k, v in GL0.items(): G.GL[k][:] = v
        G.LD[:] = LDS
        try: return p(q)
        finally:
            for k, v in GL1.items(): G.GL[k][:] = v
            G.LD[:] = LD1
    return keepcut(f, p)
P_ = {}
for c in M.cubes:
    if c['bone'].startswith(M.keep): p = c['paint']; P_.setdefault(id(p), own(p)); c['paint'] = P_[id(p)]
# ---- 裂け目
rend(M, ['nape'], (-2.4, 46), (2, 53.4), 1, .8, 'south'); rend(M, ['torso', 'back'], (-3.6, 36), (2.8, 44), 2, .9, 'south'); rend(M, ['dome_1_r'], (7.4, 42), (11.6, 45.2), 3, .9); rend(M, ['dome_1_r'], (-3, 42), (2.4, 45.2), 4, .9, 'east'); rend(M, ['arm_r', 'elbow_r'], (7.6, 33), (10.4, 43), 5, .9); rend(M, ['sleeve_r'], (-1.6, 28.4), (1.6, 35), 6, .9, 'east'); rend(M, ['cf_r'], (6.6, 7), (5, 26.6), 7, 1., br=3); rend(M, ['cf_l'], (-4.4, 8), (-6.4, 24), 8, 1., br=3); rend(M, ['cs_r'], (-2.4, 6), (2, 26.6), 9, 1.05, 'east', 3); rend(M, ['tr_2'], (-3.4, 5), (1.6, 13.6), 10, 1.1, 'south', 3); rend(M, ['tr_1'], (-6, 14), (-4.6, 28), 11, .9, 'south')
# ---- 冠: 角の列と、上に浮いて回る白銀の光輪
s = len(M.cubes)
for k, (x, z, L, o) in enumerate(((4.8, -4.8, 7.4, 2.), (5., -.6, 9., 2.8), (4.8, 3.8, 8., 2.2))): horn(M, 'head', f'ab_cr{k}', [(x, 54.6, z), (x + o * .8, 54.8 + L * .4, z * 1.12), (x + o, 54.8 + L * .75, z * 1.14), (x + o * .8, 54.8 + L, z * 1.1)], 1.5, 1, .4)
mirrored(M, s)
hc = np.array([0, 71.2, -.5]); M.bone('ab_halo', 'head', fl_ if (fl_ := [float(v) for v in hc]) else None); R = 6.2; W = [hc + [R * math.sin(a), 0, R * math.cos(a)] for a in np.radians(np.arange(13) * 30)]
for i, (p, q) in enumerate(zip(W, W[1:])): G.seg(M, 'ab_halo', f'ab_hl{i + 1}', p, q, 1, 1.25, lambda q: G.lit(G.ramp(FL, 4.2)) if q.face in ('up', 'down') and q.j % 3 == 1 else silver(.8)(q), (0, 1, 0), .22)
for k in range(8): a = math.radians(45 * k); d = np.array([math.sin(a), 0, math.cos(a)]); L = 2.6 if k % 2 else 4.; horn(M, 'ab_halo', f'ab_hr{k}', [hc + d * (R + .3), hc + d * (R + L * .55) + [0, .4, 0], hc + d * (R + L) + [0, 1.2, 0]], 1, .5, .7, n=(0, 1, 0))
for k in range(4): a = math.radians(90 * k + 45); soulw(M, 'ab_halo', f'halo{k}', hc + [R * math.sin(a), .5, R * math.cos(a)], 3)
soulw(M, 'head', 'crown', (0, 67.6, -.5), 6); soulw(M, 'head', 'mask', (2., 50.6, -4.9), 6)
# ---- 肩と背: 反り返る角、翼の間へ伸びる光条
R_, O_ = (0, 0, -7), (8, 45, 0); t = lambda *p: turned(p, R_, O_); s = len(M.cubes)
for k, (z, L) in enumerate(((-3, 0), (3, 2.4))): horn(M, 'right_pauldron', f'ab_pd{k}', [t(13.2, 44.6, z), t(17., 46.6 + L * .3, z * 1.2), t(18.8, 50.6 + L * .8, z * 1.3), t(17.8, 54 + L, z * 1.3)], 2, 1, .4)
soulw(M, 'right_pauldron', 'dome', t(10, 51.2, 0), 4); mirrored(M, s)
c = np.array([0, 39.5, 8.4])
for k, (a, L) in enumerate(((0, 22), (90, 20), (180, 17), (-90, 20))):
    d = np.array([math.sin(math.radians(a)), math.cos(math.radians(a)), 0]); e = np.array([d[1], -d[0], 0]); horn(M, 'clasp', f'ab_ray{k}', [c + d * 6.4, c + d * (L - 5), c + d * L], 1.5, 1, .5); [horn(M, 'clasp', f'ab_rs{k}{"ab"[j]}', [c + d * 6.2 + e * g * 2.2, c + d * (L * .56) + e * g * 4, c + d * (L * .56 + 2.4) + e * g * 4.4], 1, 1, .5) for j, g in enumerate((1, -1))]
soulw(M, 'clasp', 'clasp', (0, 38, 11.2), 6)
# ---- 裾の聖堂: 窓からもれる炎と、まわりをめぐる人魂
for k, (x, z, n) in enumerate(((2.75, -5.6, 5), (-2.75, -5.6, 5), (2.75, 5.6, 5), (-2.75, 5.6, 5))): soulw(M, 'skirt', f'nave{k}', (x, 11.4, z), n, .8)
for k in range(4): a = math.radians(90 * k); soulw(M, 'orbit', f'orbit{k}', (11.4 * math.sin(a), 2.6 + .8 * (k % 2), -11.4 * math.cos(a)), 4)
# ---- 司教杖: 薔薇窓の中の人魂と、輪から反る角
H = np.array(M.bones['crosier']['origin']); cc = H + [5, 24.5, 0]; soulw(M, 'crosier', 'rose', cc + [0, -4.4, 0], 8); soulw(M, 'crosier', 'top', cc + [-.8, 9.2, 0], 4)
for k, a in enumerate((60, 100, 140)): a = math.radians(a); d = np.array([math.sin(a), math.cos(a), 0]); e = np.array([d[1], -d[0], 0]); horn(M, 'crosier', f'ab_cz{k}', [cc + d * 6.2, cc + d * 8 - e * .6, cc + d * 9.2 - e * 1.8], 1.5, 1, .5)
s0 = len(M.cubes); [horn(M, 'crosier', f'ab_cw{k}', [H + [1. * g, 15.6, 0], H + [3.2 * g, 14.8, 0], H + [4.4 * g, 12, 0]], 1, 1, .5) for k, g in enumerate((-1, 1))]
import cath_boss as Z
V = Z.V
def more(K, name, L, loop, t, o, v):
    e = Z.env(t, L, loop); sp = dict(slam=1, rays=1, ascend=1, judge_call=1, descend=1, cross=2).get(name, 1 if L >= 2.9 and loop else 0); A = K.A; o['ab_halo'] = (Z.ry(90 * sp * (t / L if loop else Z.ease(0, L, t))) @ Z.rx(2.4 * e * Z.sn(t, L, 1, 0)), V(0, .5 * e * Z.sn(t, L, 1, .8), 0), None)
def cross(K, out):
    """杖を引き寄せて両手で掲げ (0.50 - 1.02)、1.20 に体の正面へ突き立てる。4枚の翼を十字に開ききり、4.40 まで杖にすがって耐える。翼をたたみ、5.00 に待機へ"""
    F = mob.caller('archbishop'); wings, robe, boom, fx, keys, UPR = (F[k] for k in ('wings', 'robe', 'boom', 'fx', 'keys', 'UPR')) if 'keys' in F else (*(F[k] for k in ('wings', 'robe', 'boom', 'fx')), Z.keys, F['UPR']); T, bump, ease = Z.T, Z.bump, Z.ease
    E, h, e_ = 5.00, 1.20, 4.40; BT = 33.6; X, Zz = -.4, -14.6; hold = lambda t: ease(h, h + .12, t) * (1 - ease(e_ - .04, e_ + .16, t)); grow = lambda t: .55 + .45 * ease(1.6, 4.2, t)
    PL = dict(py=-1.6, pz=-1.4, lean=15, hd=8, rh=(X + 1.1, BT, Zz), axe=UPR, lh=(X - 1.1, BT + 8.5, Zz + .2)); st = lambda **k: dict(PL, **k)
    kw = keys(K, E, {}, {}, (.34, dict(py=-1, lean=8, hd=4, rh=(9, BT + 4, -14.5), axe=UPR, lh=(-8, 40, -14))), (.72, dict(py=4.6, pz=1.6, lean=-6, hd=-5, rh=(X + 1.1, 47, -13.4), axe=UPR, lh=(X - 1.1, 54.5, -13.2))), (1.04, dict(py=6, pz=2, lean=-9, hd=-8, rh=(X + 1.1, 49, -13), axe=UPR, lh=(X - 1.1, 56, -12.8))), (h, PL, 'hit'), (1.8, st(py=-2.2, lean=17, hd=12)), (2.7, st(py=-1.2, lean=13, hd=2)), (3.6, st(py=-2.8, lean=19, hd=15)), (4.2, st(py=-3., lean=20, hd=16)), (e_, st(py=-2, lean=16, hd=9)), (4.66, dict(py=-.4, pz=-.4, lean=5, hd=2, rh=(9, BT + 3, -14), axe=UPR, lh=(-9, 38, -12))), hw=lambda t: 1., rp=Z.pole(K, 'right', (1, -.45, .25), E), lp=Z.pole(K, 'left', (-1, -.35, .25), E))
    Z.add(kw, py=lambda t: Z.jolt(t, h, .9), px=lambda t: .3 * hold(t) * grow(t) * math.sin(54 * t), roll=lambda t: hold(t) * (1.6 * math.sin(2 * math.pi * (t - h) / 1.6) + .7 * grow(t) * math.sin(47 * t)), yaw=lambda t: 1.4 * hold(t) * math.sin(2 * math.pi * (t - h) / 2.13), hy=lambda t: hold(t) * 5 * math.sin(2 * math.pi * (t - h) / 2.13 + .8))
    W0 = wings(E, sp=T((0, 1), (.7, .5), (1.04, .4), (1.2, 1), (E, 1)), fl=T((0, 0), (1.04, -20), (h, 0), (E, 0)), q=T((0, 0), (e_ + .02, 0), (4.62, 1), (4.72, 1), (E, 0)), dn=T((0, 0), (1.04, -14), (h, 0), (E, 0)))
    CR = {1: (-3, 2, 7, 12, 17), -1: (81.5, 87.5, 93.5, 99.5)}                                                          # 上の2枚は真上へそろい、下の2枚は真横へ張る
    def spread(t, o, v):
        W0(t, o, v); w = Z.ease(h - .13, h, t) * (1 - Z.ease(e_, e_ + .14, t))
        if w <= 0: return
        for n, (s_, u) in Z.SD.items():
            tr = hold(t) * grow(t); o[f'wing_{n}'] = (Z.ry(s_ * (-14 * (1 - w) + 2 * w + 1.6 * tr * math.sin(61 * t + u))), None, V(1, 1, 1) * (1 + .12 * w)); d = 1.6 * Z.bump(h, h + .08, h + .12, h + .4, t)
            for k, an in enumerate(Z.FAN[u]): x0 = Z.MID[u] + (an - Z.MID[u]) * 1.; o[f'wing_{n}_{k + 1}'] = (Z.rz(-s_ * (x0 * (1 - w) + w * (CR[u][k] + d * (k - 2) + 1.5 * tr * math.sin(57 * t + 1.9 * k + s_ + 2 * u) + 1.2 * math.sin(2 * math.pi * (t - h) / 1.6 + .5 * k)))), None, None)
    HC, RO = F['HC'], F['RO']
    def light(t, o, v):
        w = hold(t)
        if w > .02: g = w * (1.5 + .22 * math.sin(2 * math.pi * 1.25 * (t - h)) + .1 * math.sin(40 * t)) + 1.3 * bump(h, h + .06, h + .12, h + .45, t); Z.fxset(M, o, 'fx_call', Z.rz(70 * (t - h)), Z.tip_at(K, o, 'crosier', HC + RO) + V(0, 0, -1.8), V(g, g, 1))
        for k, n in enumerate(Z.SD):
            if w > .02: j = 3 if k < 2 else 2; c = Z.tip_at(K, o, f'wing_{n}_{j}', Z.H_(M, f'wing_{n}_{j}') + V(0, 19 if k < 2 else 15, 0)); g = w * (.55 + .1 * math.sin(2 * math.pi * 1.25 * (t - h) + k)) + .7 * bump(h, h + .06, h + .12, h + .4, t); Z.fxset(M, o, f'fx_ray_{n}', Z.rz((80 if k % 2 else -80) * t), c + V(0, 0, -2.5), V(g, g, 1))
    ring = Z.ring_out(M, 'fx_ring', V(X, .4, Zz), h, .55, 2.5, 14.)
    out.append(K.clip('cross', E, more=Z.both(spread, robe(E, 360, T((0, 0), (1.04, -4), (h, 16), (1.6, 3), (e_, 3), (4.6, -4), (E, 0)), T((0, 0), (1., 0), (e_, 360), (E, 360))), boom(V(X, .3, Zz), h, 1.), ring, light, fx), **kw))
if __name__ == '__main__': save(M, 'cathedral', lambda: moves(M, Z, 'archbishop', more, cross))
