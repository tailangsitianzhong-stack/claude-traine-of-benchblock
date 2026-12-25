#!/usr/bin/env python3
"""陽光の試練の王 sunlit_trial_pharaoh: 冠に大きな日輪をいただき、翼に黄金の光る羽根が増え、4枚の石板は光る板になる。新しい技 sunfall つき。"""
from base import *
T, G, M = base('trial_pharaoh', 'build_pharaoh')
C, S, bone = M.C, M.S, M.bone; H, K_ = G['H'], G['G']; WR, LP, GD = T.WR, T.LP, T.GD
for n in ('gem', 'cob_a', 'back_s', 'kh_gem'): repaint(M, n, glowbox(GOLD, 2 if n in ('gem', 'back_s') else 1))
for n in ('crown_r', 'pd_b*', 'fore_b*', 'chin', 'sc_n1', 'sc_n2', 'sc_n3', 'sc_n4', 'sc_low', 'beard_b', 'wa_tip*'): repaint(M, n, platp(.4))
for n in ('sp_a_3*', 'sp_b_3*', 'sp_c_3*', 'sp_d_3*', 'cob_e', 'sc_spk'): repaint(M, n, lambda q: glowc(4.7 + (rnd(q.i, q.j, q.n) - .5) * .5))
repaint(M, 'kh_bl*', hotedge); repaint(M, 'tab', T.glyphs(G['tabp'], SUNLV, ('north', 'south'), 3, 5, True, 4.4))
# ---- 羽: 先は黄金に光る
def tipf(q): u = 1 - (q.j + .5) / q.h if q.face not in ('up', 'down') else 1; return glowc(1.9 + 2.9 * u - .5 * (edge(q)[0] == 0) + (rnd(q.i, q.j, q.n) - .5) * .4)
def goldf(q):
    """黄金の羽根"""
    if q.face not in ('north', 'south'): return ramp(GD, 2.4)
    c = q.w // 2; return glowc(4.2) if q.i == c else ramp(GD, (3.3 if edge(q)[0] == 0 else 2.2) + (.6 if (q.j + abs(q.i - c)) % 4 == 0 else 0) + (rnd(q.i, q.j // 2, q.n) - .5) * .5)
repaint(M, 'ft_*', tipf); ARM, sseg = G['ARM'], G['sseg']; N = G['FN']
for k in range(N - 1):
    u = (k + .5) / (N - 1); v = u * 3.55; i = min(3, int(v)); p = ARM[4 - i] + (ARM[3 - i] - ARM[4 - i]) * (v - i) + [0, 0, 1.55 + .06 * (k % 3)]; a = math.radians(58 - 112 * u ** .92); d = np.array([math.cos(a), math.sin(a), .16]); d /= np.linalg.norm(d); L = 21 - 3 * abs(u - .3) - 7.5 * max(0, u - .45) / .55 + 2.5; b = f'right_plume_{1 if k < 4 else 2 if k < 8 else 3}'
    sseg(b, f'sun_fa_{k + 1}', p + d * 3, p + d * L * .8, 2.5, .6, goldf, .2); sseg(b, f'sun_fb_{k + 1}', p + d * L * .8, p + d * L, 1.5, .5, tipf, .2)
sun(M, 'right_wing', 'sun_wg', np.array(ARM[3]) + [0, 0, -1.5], 2.5, .5, put=S, r=.7, n=12); sun(M, 'right_wing', 'sun_wh', np.array(ARM[1]) + [0, 0, -1.5], 2, .5, put=S, r=.7, n=8)
# ---- 冠の大きな日輪: 光る円盤、黄金の輪、光条、支える角
ZC = 2.5; O = np.array([0, 75.5, ZC]); T.drum(M, 'head', 'sun_dc', O, 11, .75, shine(O, 5.5, 5.2, 2.6), d=.1, k=.24); ringz(M, 'head', 'sun_rg', O, 6, 1.25, 1.75, 16, U.PAINT['trim'](goldp(.2), GOLD, lift=.8, sides='t')); ringz(M, 'head', 'sun_ri', O, 5, .5, 1.25, 16, platp(.6))
rays(M, 'head', 'sun_cr', O, 6.5, [(a, 7 if a == 0 else 5.75 if k % 2 == 1 else 4.5, 2.25 if k % 2 == 1 else 1.5) for k, a in enumerate(range(-51, 52, 17))], .75)
S('head', 'sun_hn', (3.25, 67.5, ZC - .75), (5.75, 70.25, ZC + .75), goldp(.3), (0, 0, -20), (4.5, 67.5, ZC))
# ---- 浮かぶ石板 -> 光る板: 黄金の枠、上の日輪、左右の光条
def slabp(q, seed):
    if q.face not in ('north', 'south'): return ramp(GD, 3.1 if q.face == 'up' else 2.)
    m = min(edge(q)); t, b = q.j, q.h - 1 - q.j
    return ramp(GD, 3.4 if q.j == 0 or q.i == 0 else 1.8) if m == 0 else ramp(GD, 2.4) if m == 1 else glowc(1.55 + 1.1 * (1 - math.hypot((q.i - q.w / 2) / q.w, (q.j - q.h / 2) / q.h) * 1.6) + (rnd(q.i, q.j, q.n) - .5) * .35)
for k, (p, r) in enumerate(G['TB']):
    p = np.array(p, float); b = f'tablet_{k + 1}'; repaint(M, f'slab_{k + 1}', T.glyphs(lambda q, k=k: slabp(q, k), SUNLV, ('north', 'south'), 2, k, True, 5.))
    C(b, f'sun_tb_{k + 1}', p + [-3.9, -5.4, -.7], p + [3.9, -4.5, .7], platp(.5)); C(b, f'sun_tt_{k + 1}', p + [-3.9, 4.5, -.7], p + [3.9, 5.4, .7], platp(.5)); sun(M, b, f'sun_ts_{k + 1}', p + [0, 5.25, 0], 2, 1.75, r=.99, n=8)
    rays(M, b, f'sun_tr_{k + 1}', p + [0, 5.25, 0], 2, [(a, 2, 1) for a in (-48, 0, 48)], .5, tip=False)
# ---- 肩、背、腰、ひざ、武器
Rz = rot((0, 0, -12)); Q = np.array([9, 51.5, 0]); at = lambda *p: Q + Rz @ (np.array(p, float) - Q)
sun(M, 'right_pauldron', 'sun_ps', at(16, 50.5, 0), 3, .75, 'x', (0, 0, -12), S, r=.7, n=12); sun(M, 'right_pauldron', 'sun_pf', at(12, 51.25, -5), 2.5, .5, 'z', (0, 0, -12), S, r=.7, n=12); rays(M, 'right_pauldron', 'sun_py', (12, 51.5, -.5), 2, [(-8, 5, 2), (-36, 6, 2), (-64, 5.5, 2)], 1.25, put=S)
sun(M, 'chest', 'sun_bk', (0, 47.5, 9), 5.5, .5, r=.66, n=16); rays(M, 'chest', 'sun_br', (0, 47.5, 9.1), 5, [(a, 4, 2) for a in (-22, 22, 158, 180, 202)], .75)
rays(M, 'chest', 'sun_ch', (0, 46.75, -6.4), 2.5, [(a, 2.75, 1.25) for a in (-90, 90, -128, 128)], .5, tip=False)
rays(M, 'body', 'sun_bl', (0, 35.5, -4.9), 3.25, [(a, 3, 1.25) for a in (-90, 90, -55, 55, -125, 125)], .5, tip=False)
sun(M, 'right_shin', 'sun_kn', (4.25, 18.6, -3.9), 2.25, .5, put=S, r=.7, n=8)
c = H + [0, 21, 0]; rays(M, 'sceptre', 'sun_sc', c, 4, [(a, 3.5, 1.5) for a in (-90, -45, 45, 90, 135, -135)], .75); sun(M, 'sceptre', 'sun_sh', H + [0, 14.6, -1.8], 1.75, .5, r=.99, n=8)
for s, n in ((-1, 'a'), (1, 'b')): sun(M, 'khopesh', f'sun_kh{n}', K_ + [0, 4.4, 2.1 * s], 2.5, .5, r=.7, n=8)
# ---- sunfall の光 (普段は大きさ 0): 石板のうしろの光輪 4つと、頭上の小さな太陽
for k, (p, r) in enumerate(G['TB']):
    p = np.array(p, float); b = f'fx_halo_{k + 1}'; bone(b, f'tablet_{k + 1}', p); sun(M, b, b, p, 3.25, .5, r=.42, n=12)
FK = 2.7; P = np.array([0, 48., 0]); bone('fx_sun', 'root', P); T.ball(M, 'fx_sun', 'fx_sun_o', P, 3.5, lambda q: glowc(5 - .9 * (min(edge(q)) == 0) + (rnd(q.i, q.j, q.n) - .5) * .4))
for k in range(8): a = math.radians(45 * k); C('fx_sun', f'fx_sun_{k + 1}', P + [-.5 + .25 * (k % 2), 2, -.25 - .02 * (k % 2)], P + [.5 - .25 * (k % 2), 4.5 if k % 2 == 0 else 4, .25 + .02 * (k % 2)], rayp(), (0, 0, 45 * k), fl(P))

HT = (1.60, 2.40)
def fall_clip(L_):
    """新しい攻撃 sunfall (2.80 秒): 王笏を天へ、石板は頭上で輪になって光る。1.60 と 2.40 で前を指す。L_: 元の動きの計算の中身"""
    K, aim, laim, sh, wings, slabs, fx, R0, L0, B0, S0, TP, TR = (L_[k] for k in ('K', 'aim', 'laim', 'sh', 'wings', 'slabs', 'fx', 'R0', 'L0', 'B0', 'S0', 'TP', 'TR')); from trial_big import P3, QT, bump, ease, pole, both, num, ry, rz, fxset, frac, I3, ONE; from trial_big import T as TT
    E, (h, g) = 2.80, HT; b_ = lambda *k: TT((0, 0), *k, (E, 0)); shake = lambda t: sum(.35 * math.sin(75 * t) * bump(x, x + .01, x + .08, x + .22, t) for x in HT); UP, DN, D2 = aim((-.22, 1, .06)), aim((-.06, .02, -1), (0, 1, 0)), aim((-.05, -.06, -1), (0, 1, 0)); kick = lambda t: sum(bump(x - .03, x + .02, x + .06, x + .32, t) for x in HT)
    A0, A1 = (0., 180., -6., 186.), (45, 135, -45, 225)
    def ring(t, k):
        """石板: まず真上へ昇り、それから頭上の輪に加わって回る。戻りは逆の順"""
        q = ease(.1, 1.05, t) * (1 - ease(2.44, E, t)); qh, qr = ease(0, .7, q), ease(.45, 1, q); p = TP[k]; r0 = math.hypot(p[0], p[2]); th = math.radians(A0[k] + (A1[k] - A0[k]) * qr) + 2 * math.pi * num(TT((0, 0), (.6, 0), (1.45, .42), (h, .5), (2.25, .92), (g, 1), (E, 1))(t)) * (qr > 0); rr = r0 + (25 - 3 * kick(t) - r0) * qr
        return np.array([rr * math.cos(th), p[1] + (99 - 3.5 * kick(t) - p[1]) * qh, rr * math.sin(th)]), frac(ry(-math.degrees(th) - 90) @ TR[k].T, qr) @ TR[k]
    lit_ = lambda t: ease(.55, 1.15, t) * (1 - ease(2.46, 2.74, t)) * (.62 + .2 * bump(1.3, 1.5, h, h + .02, t) + .2 * bump(2.12, 2.32, g, g + .02, t) + .5 * kick(t))
    def light(t, o, v):
        l = num(lit_(t))
        if l > .02:
            for k in range(4): o[f'fx_halo_{k + 1}'] = (rz(60 * t), None, ONE * l * 2.7); o[f'fx_glyph_{k + 1}'] = (I3, None, ONE * min(1.12, l * 1.4))
            fxset(M, o, 'fx_sun', rz(70 * t), (0, 101, 0), FK * l * 1.05)
    return K.clip('sunfall', E, wf=lambda t: 1, **{q: (lambda t: ease(.12, .4, t) * (1 - ease(2.52, 2.78, t))) for q in ('hw', 'hl')}, bl=lambda t: .5,
        py=lambda t: num(b_((.3, -3.4), (.75, 1), (1.4, 1.8), (h, -4.2, 'hit'), (1.78, -3.8), (2.05, .4), (2.24, 1.2), (g, -5, 'hit'), (2.52, -4.6))(t)) + shake(t), pz=b_((.3, 1), (.75, 2.4), (1.4, 3), (h, -4, 'hit'), (1.78, -3.8), (2.05, .8), (2.24, 1.2), (g, -5, 'hit'), (2.52, -4.8)),
        lean=b_((.3, 9), (.75, -9), (1.4, -13), (h, 15, 'hit'), (1.78, 13), (2.05, -7), (2.24, -10), (g, 18, 'hit'), (2.52, 16)), yaw=b_((.75, -8), (1.4, -11), (h, 14, 'hit'), (1.78, 13), (2.05, -12), (2.24, -16), (g, 20, 'hit'), (2.52, 19)), hd=b_((.3, -8), (.75, 13), (1.4, 16), (h, -9, 'hit'), (1.78, -8), (2.05, 9), (2.24, 11), (g, -11, 'hit'), (2.52, -10)), hy=b_((.75, 6), (1.4, 8), (h, -12, 'hit'), (1.78, -11), (2.05, 8), (2.24, 11), (g, -17, 'hit'), (2.52, -16)),
        fr=b_((1.3, 0), (h - .02, -8), (2.5, -8), (2.74, 0)), lr=lambda t: 3.2 * bump(1.3, 1.42, 1.5, h - .02, t) + 1.8 * bump(2.5, 2.58, 2.66, 2.74, t), fl=b_((.12, 0), (.45, 3.5), (2.56, 3.5), (2.78, 0)), ll=lambda t: 1.8 * bump(.12, .24, .33, .45, t) + 1.4 * bump(2.56, 2.63, 2.7, 2.78, t),
        rh=P3((0, R0), (.3, (16, 38, -18)), (.75, (13.5, 65, -10)), (1.4, (13, 69.5, -8)), (1.52, (14, 66, -17)), (h, (12, 52, -28), 'hit'), (1.78, (12, 52, -28)), (2.05, (14, 66, -12)), (2.24, (13.5, 69, -8)), (2.33, (14, 65, -18)), (g, (13, 50, -29), 'hit'), (2.5, (13, 50, -28.5)), (2.63, (17.5, 45, -21)), (E, R0)), rp=pole(K, 'right', (1, -.4, .3), E),
        axe=QT((0, B0), (.3, aim((.05, 1, -.3))), (.75, UP), (1.4, UP), (h, DN, 'hit'), (1.78, DN), (2.05, aim((-.12, 1, -.05))), (2.24, UP), (g, D2, 'hit'), (2.48, D2), (2.61, aim((.22, 1, -.3))), (E, B0)),
        lh=P3((0, L0), (.3, (-20, 36, -14)), (.75, (-28, 47, -8)), (1.4, (-29, 50, -7)), (h, (-28, 42, 1), 'hit'), (1.78, (-28, 42, 1)), (2.05, (-29, 48, -5)), (2.24, (-29, 50, -4)), (g, (-28, 41, 3), 'hit'), (2.52, (-28, 41, 2)), (E, L0)), lp=pole(K, 'left', (-1, -.4, .25), E),
        more=both(sh(QT((0, S0), (.3, laim((-.5, -.5, -.7), (.1, .4, -1))), (.75, laim((-.85, .2, -.45), (.1, .3, -1))), (1.4, laim((-.85, .35, -.4), (.1, .3, -1))), (h, laim((-.85, -.25, .2), (.1, .2, -1))), (1.78, laim((-.85, -.25, .2), (.1, .2, -1))), (2.05, laim((-.85, .25, -.3), (.1, .3, -1))), (2.24, laim((-.85, .35, -.3), (.1, .3, -1))), (g, laim((-.82, -.32, .3), (.1, .2, -1))), (2.52, laim((-.82, -.32, .3), (.1, .2, -1))), (E, S0)), True),
            wings(E, False, b_((.3, -10), (.8, 10), (1.4, 14), (h, -10, 'hit'), (1.78, -8), (2.24, 13), (g, -13, 'hit'), (2.52, -10)), b_((.3, -6), (1.4, 10), (h, -6), (1.78, -4), (2.24, 9), (g, -8), (2.52, -6)), TT((0, 6), (.3, 14), (1.4, 0), (h, 18), (1.78, 15), (2.24, 0), (g, 20), (2.52, 16), (E, 6)), 1.5), slabs(E, False, ring, 0.), light, fx))
def make_all(M):
    import trial_big as Z; old = Z.done
    def hook(K, M_, out, hits, *a):
        out.append(fall_clip(sys._getframe(1).f_locals)); return old(K, M_, out, {**hits, 'sunfall': HT[0]}, *a)
    Z.done = hook; return Z.pharaoh(M)
if __name__ == '__main__': done(M, make_all)
