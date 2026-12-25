#!/usr/bin/env python3
"""陽光の霧幻の主 sunlit_mist_sovereign: 大灯籠の中に小さな太陽、縁の光る薄衣、枝角の冠に光の輪。新しい技 sunflare つき。"""
from base import *
T, G, M = base('mist_sovereign', 'build_sovereign', None, dict(CY=[(246, 186, 78), (255, 224, 138), (255, 244, 204), (255, 254, 246)], TG=[(150, 84, 24), (246, 186, 78), (255, 224, 138), (255, 244, 204), (255, 252, 240)]))
C, S, bone = M.C, M.S, M.bone; H, O = G['H'], G['O']; trim_ = U.PAINT['trim']
def has(n): return any(c['name'] == n or n.endswith('*') and c['name'].startswith(n[:-1]) for c in M.cubes)
# ---- 薄衣と霧の縁、枝角と冠の先
for n in ('cape_*', 'over_*', 'stole*', 'veil*', 'slv_v*', 'slv_t*', 'slv_d*', 'arm_v*', 'rf', 'ra_*', 'rs_*', 'rbk', 'rbs_*', 'tab_s*', 'mi*', 'cowl_s*', 'cowl_b'):
    if has(n): repaint(M, n, rim)
for n in ('ant_1d*', 'ant_2b*', 'ant_3b*', 'ant_4b*', 'ant_5a*', 'sp_a_3*', 'sp_b_3*', 'sp_c_3*', 'sp_d_3*', 'sp_e_3*', 'gem_t', 'shield_p', 'pd_t*'): repaint(M, n, tip)
for n in ('crown_r', 'curl_b*', 'pd_k*', 'shield_t', 'shield_b', 'brace*', 'st_ring*', 'st_tip2'): repaint(M, n, platp(.4))
repaint(M, 'gem', glowbox(GOLD, 1))
# ---- 大灯籠: 火袋は枠だけを残して開け、中に小さな太陽を置く
def pane(q):
    if q.face not in ('north', 'south'): return None
    e, t, b = edge(q); c = (q.w - 1) / 2; u = abs(q.i - c)
    if e == 0 or b < 2 or t < 2 or u > c - 3 and t < 4 or e == 1 and (b < 4 or t < 5): return ramp(GOLD, 3.1 - .8 * (e == 0 and q.i > c) + (rnd(q.i, q.j) - .5) * .4)
    return glowc(4.4) if e == 1 and (q.j % 4 == 1) else None
pane.cut = True; repaint(M, 'pane_*', pane); repaint(M, 'fl_core', lambda q: glowc(3.6 + 1.2 * rnd(q.i, q.j // 2)))
for n in ('lb_a*', 'lb_b*', 'roof_c*', 'lpost_*'): repaint(M, n, platp(.4))
for n in ('roof_a*', 'roof_b*', 'eave*', 'lb_c*'): repaint(M, n, goldp(.2))
sc = O + [0, 5, 0]; T.ball(M, 'flame', 'sun_lt', sc, 6.5, lambda q: glowc(5 - .9 * (min(edge(q)) == 0) + (rnd(q.i, q.j, q.n) - .5) * .4))
for k in range(6):
    a = math.radians(60 * k); d = np.array([math.sin(a), 0, -math.cos(a)]); G['seg'](M, 'staff', f'sun_ev_{k + 1}', O + d * 6.5 + [0, 12.25, 0], O + d * 10.5 + [0, 16, 0], 1.75, 1, rayp(), d, .3); T.share(M, 'sun_ev'); G['seg'](M, 'staff', f'sun_ew_{k + 1}', O + d * 5 + [0, -2.5, 0], O + d * 8.5 + [0, -5.5, 0], 1.5, 1, rayp(), d, .3); T.share(M, 'sun_ew')
c = O + [0, 19, 0]; sun(M, 'staff', 'sun_kb', c, 2.5, .75, r=.99, n=8); rays(M, 'staff', 'sun_ky', c, 2.5, [(-90, 3.5, 1.25), (-48, 3, 1.25), (48, 3, 1.25), (90, 3.5, 1.25), (0, 2.5, 1.25)], .5, tip=False)
# ---- 枝角の冠の光の輪
ZC = 6.5; c = np.array([0, 67.5, ZC]); ringz(M, 'head', 'sun_r1', c, 11, 1.25, 1.5, 24, trim_(goldp(.3), GOLD, lift=.8, sides='t')); ringz(M, 'head', 'sun_r2', c, 9.6, .75, 1, 20, lambda q: glowc(4.8)); sun(M, 'head', 'sun_r0', c, 8.5, .5, r=.55, n=16)
rays(M, 'head', 'sun_cr', c, 11.6, [(a, 7 if a == 0 else 6 if k % 2 == 0 else 4.25, 2.25 if k % 2 == 0 else 1.5) for k, a in enumerate(range(-96, 97, 16))], .75)
# ---- 肩: 日輪と光条
Rz = rot((0, 0, -14)); Q = np.array([7, 51, 0]); at = lambda *p: Q + Rz @ (np.array(p, float) - Q)
sun(M, 'right_pauldron', 'sun_ps', at(15.95, 50.4, 0), 3, .75, 'x', (0, 0, -14), S, r=.7, n=12); sun(M, 'right_pauldron', 'sun_pf', at(9.5, 51.5, -5.6), 2.75, .5, 'z', (0, 0, -14), S, r=.7, n=12); rays(M, 'right_pauldron', 'sun_py', at(11.5, 52, 0), 1.5, [(-16, 5.5, 2), (-42, 7, 2.25), (-68, 6.5, 2)], 1.25, put=S)
C2 = lambda n, a, z, p: S('right_pauldron', n, a, z, p, (0, 0, -14), (7, 51, 0)); C2('sun_pr', (12.75, 51.5, -6), (13.75, 53.5, 6), platp(.4))
# ---- 胸と背
sun(M, 'chest', 'sun_ch', (0, 43.5, -4.6), 2.5, .5, r=.7, n=8); c = (0, 44, 8.2); sun(M, 'chest', 'sun_bk', c, 5.5, .75, r=.62, n=16); ringz(M, 'chest', 'sun_bg', np.array(c, float), 6.4, 1, 1.25, 16, goldp(.4))
rays(M, 'chest', 'sun_br', c, 7, [(a, L, 2.25) for a, L in ((-122, 6), (-102, 7.5), (-82, 9), (-62, 9), (62, 9), (82, 9), (102, 7.5), (122, 6))], .75)
# ---- 帯の盾と前垂れ
rays(M, 'body', 'sun_bl', (0, 35, -5.9), 4.75, [(a, 3.5, 1.25) for a in (-90, 90, -58, 58, -122, 122)], .5, tip=False); sun(M, 'tabard', 'sun_tb', (0, 13.75, -6.75), 2.25, .5, r=.7, n=8)
sun(M, 'right_forearm', 'sun_fa', (13.1, 35.5, 0), 2.25, .5, 'x', put=S, r=.7, n=8)
# ---- まわりの小さな灯籠: 光の輪
for k in range(4): b = f'orb_{k + 1}'; p = np.array(M.bones[b]['origin'], float); sun(M, b, f'sun_ob_{k + 1}', p + [0, -4.4, 0], 5, .5, r=.76, n=12, open_=True)
# ---- sunflare の光 (普段は大きさ 0): 膨らむ太陽と、弾ける光条の輪
P = np.array([0, 45., 0]); bone('fx_sun', 'root', P); T.ball(M, 'fx_sun', 'fx_sun_o', P, 3.5, lambda q: glowc(5 - .7 * (min(edge(q)) == 0) + (rnd(q.i, q.j, q.n) - .5) * .4)); bone('fx_flare', 'root', P)
for k in range(12): C('fx_flare', f'fx_flare_{k + 1}', P + [-.5 + .25 * (k % 2), 1.5, -.25 - .02 * (k % 2)], P + [.5 - .25 * (k % 2), 4 if k % 2 == 0 else 3.25, .25 + .02 * (k % 2)], rayp(), (0, 0, 30 * k), fl(P))

HIT = 1.50
def flare_clip(L_):
    """新しい攻撃 sunflare (2.40 秒): 大灯籠を胸の前で抱え込み (0.50 - 1.34)、1.50 で高く掲げて光を解き放つ。L_: 元の動きの計算の中身"""
    K, A, aim, fx, R0, L0, B0, base, orbs, OP, OR, dR, dL, polR, polL, H, M_ = (L_[k] for k in ('K', 'A', 'aim', 'fx', 'R0', 'L0', 'B0', 'base', 'orbs', 'OP', 'OR', 'dR', 'dL', 'polR', 'polL', 'H', 'M')); from mist_big import P3, QT, bump, ease, both, num, ry, rz, rx, fxset, near_pose, I3, ONE; from mist_big import T as TT
    E, h = 2.40, HIT; b_ = lambda *k: TT((0, 0), *k, (E, 0)); hug = lambda t: ease(.46, .56, t) * (1 - ease(1.34, 1.4, t)); sh = lambda t: .28 * math.sin(68 * t) * hug(t) * ease(.6, 1.3, t); D = TT((0, dR), (E, dR)) if 0 else None
    SUN = np.array([0, 26., 0]); HR, HL, HA = np.array(HUG[0]), np.array(HUG[1]), aim(*HUG[2]); UP = aim((-.05, 1, .16)); lp_ = lambda t: ease(.1, .45, t) * (1 - ease(2., 2.35, t))
    def light(t, o, v):
        """抱えた灯籠の光: 三度、息をするように膨らみ、1.50 で弾ける"""
        R, p = near_pose(A, o, 'staff'); c = p + R @ SUN; f = np.array([0, 0, -1.]) * ease(.4, .52, t) * (1 - ease(1.34, h, t))
        if .4 < t < h: u = (t - .4) / (h - .4); s = .9 + 1.35 * u ** 1.4 + .16 * math.sin(2 * math.pi * 3 * u) * u; fxset(M_, o, 'fx_sun', rz(60 * t), c + 3 * f, s * ease(.4, .52, t))
        elif h <= t < 2.2: u = (t - h) / .7; fxset(M_, o, 'fx_sun', rz(60 * t), c, (2.4 + 2.2 * (1 - (1 - min(1, u * 4)) ** 2)) * (1 - ease(.3, 1, u)))
        if .7 < t < h: u = (t - .7) / (h - .7); fxset(M_, o, 'fx_flare', rz(40 * u), c + 8 * f, (2.4 + 1.6 * u) * ease(0, .25, u))
        elif h <= t < 2.1: u = (t - h) / .6; q = 1 - (1 - u) ** 2.2; fxset(M_, o, 'fx_flare', rz(40 + 30 * q), c, (3.9 + 4.6 * q) * (1 - ease(.45, 1, u)))
        if h <= t < h + .5: u = (t - h) / .5; q = 1 - (1 - u) ** 2; fxset(M_, o, 'fx_wave', ry(40 * u), (0, 10 + 4 * u, 0), np.array([1.6 + 13 * q, 3.4 * (1 - u ** 2.5) + .1, 1.6 + 13 * q]))
        elif .3 < t < 1.3: u = ((t - .3) % .5) / .5; fxset(M_, o, 'fx_heal', ry(-160 * u), (0, 34, 0), np.array([12 - 7 * u, 2.2, 12 - 7 * u]) * min(1, u * 6) * (1 - ease(.85, 1, u)))
    near_ = lambda t: ease(.12, .6, t) * (1 - ease(1.36, h, t)); far = lambda t: bump(h - .06, h + .06, 1.85, 2.3, t); ob = lambda t, k: (360 * ease(1.36, 2.3, t), -3 * near_(t) + 12 * far(t), (44 - OP[k][1]) * .25 * near_(t) + 3 * far(t), 1 - .25 * near_(t) + .35 * far(t))
    return K.clip('sunflare', E, wf=lambda t: 1, bl=lambda t: .5, py=lambda t: num(b_((.28, 1.5), (.52, -4), (1.34, -4.8), (h, 6, 'hit'), (1.95, 4.4))(t)) + sh(t), pz=b_((.52, 1), (1.34, 1.6), (h, -1.5, 'hit'), (1.95, -1)), lean=b_((.28, -3), (.52, 13), (1.34, 16), (h, -13, 'hit'), (1.95, -10)), yaw=b_((.28, -8), (.52, 0), (1.34, 0), (h, 0), (1.95, 0)), hd=b_((.28, 3), (.52, 7), (1.34, 10), (h, 14, 'hit'), (1.95, 11)), hr=lambda t: 1.2 * sh(t),
        rh=P3((0, R0), (.28, HUG[3]), (.52, HR), (1.34, HR), (1.42, HUG[4]), (h, (17, 66, -11), 'hit'), (1.95, (17, 65, -11)), (2.18, (19.5, 49, -16)), (E, R0)), lh=P3((0, L0), (.28, (-17, 43, -20)), (.52, HL), (1.34, HL), (1.42, (-16, 50, -20)), (h, (-28, 58, -4), 'hit'), (1.95, (-28, 57, -4)), (E, L0)), rp=lambda t: polR * (1 - lp_(t)) + dR * lp_(t), lp=lambda t: polL * (1 - lp_(t)) + dL * lp_(t),
        axe=QT((0, B0), (.28, aim((-.2, 1, -.12))), (.52, HA), (1.34, HA), (1.42, aim((-.2, 1, -.2))), (h, UP, 'hit'), (1.95, UP), (E, B0)),
        more=both(base(E, False, 1.4, TT((0, 0), (.5, -8), (1.34, -10), (h, 28), (1.95, 12), (E, 0)), lambda t: 360 * ease(.1, 2.25, t), TT((0, 0), (.52, -3), (1.34, -3), (h, 14), (1.95, 8), (E, 0)), TT((0, 1), (.52, .9), (1.34, 1.3), (h, 1.34), (1.95, 1.15), (E, 1)), TT((0, 0), (1.34, -8), (h, 28), (1.95, 12), (E, 0))), orbs(E, False, ob, 0.), light, fx))
HUG = ((15.5, 31, -14), (-12.5, 38, -19.5), ((-.78, .53, -.29), (.1, .2, 1)), (20, 38, -17), (17, 47, -20))     # 抱え込み: 右手、左手、柄の向き、行き、戻り
def make_all(M):
    import mist_big as Z; old = Z.done
    def hook(K, M_, out, hits, *a): out.append(flare_clip(sys._getframe(1).f_locals)); return old(K, M_, out, {**hits, 'sunflare': HIT}, *a)
    Z.done = hook; return Z.sovereign(M)
if __name__ == '__main__': done(M, make_all)
