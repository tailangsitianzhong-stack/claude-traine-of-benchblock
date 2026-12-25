#!/usr/bin/env python3
"""陽光の刻の番人王 sunlit_clockwork_regent: 背の文字盤が日時計の光輪になり、二本の針の剣が光を帯びる。白い布に黄金の太陽。新しい技 dial つき。"""
from base import *
def faceglow(T): d = T.dial; T.dial = lambda *a, **k: d(*a, **{**k, 'face': (1.7, 5.)})                     # 文字盤: 縁は濃い金、真ん中は白く光る
T, G, M = base('clockwork_regent', 'build_regent', None, dict(CL=IVORY, CO=[(122, 76, 26), (168, 110, 38), (222, 160, 62), (246, 200, 104), (255, 230, 164)]), pre=faceglow)
C, S, bone = M.C, M.S, M.bone; HC = G['HC']; RED_ = T.clothp(RED, .3)
for n in ('medal', 'knee_m*', 'tasset_g*', 'belt_b', 'pd_b*', 'lug_*', 'jewel', 'hub_*', 'l_boss', 's_boss', 'l_pom*', 's_pom*'): repaint(M, n, glowbox(GOLD, 2 if n in ('medal', 'belt_b', 'jewel', 'l_boss', 's_boss') else 1))
for n in ('crown_rim', 'pd_rim*', 'collar_f', 'fore_r*', 'toe_u*', 'foot_b*', 'spine'): repaint(M, n, platp(.4))
for n in ('sp_f_3', 'sp_b_3', 'sp_c_3*', 'sp_d_3*', 'sp_s_3*', 'sp_m_3*', 's_ridge', 'pd_spk*'): repaint(M, n, lambda q: glowc(4.7 + (rnd(q.i, q.j, q.n) - .5) * .5))
Hl, Hs = (np.array(M.bones[b]['origin'], float) for b in ('sword_long', 'sword_short'))
def silver(q):
    """短針の剣: 白金の刃に光の芯"""
    d = abs(q.x - Hs[0]); u = (q.y - Hs[1] - 8) / 23; return glowc(4.9 - .5 * d) if d < 1. - .4 * u else ramp(PLAT, 2.6 + 1.2 * (edge(q)[0] == 0) - .5 * (q.x > Hs[0]) + (rnd(q.i, q.j // 3, 3) - .5) * .5)
repaint(M, 's_bl_*', silver)
@wrap
def robe(p):
    """マントの背に黄金の太陽"""
    A = sunart(6.5, r=.5, n=16)
    def f(q):
        c = p(q)
        if c is None or q.face != 'south': return c
        i, j = math.floor(13 - (q.x) * 2), math.floor(13 - (q.y - 25) * 2)
        return tuple(int(v) for v in A[j, i, :3]) + ((1,) if A[j, i, 3] == 1 else ()) if 0 <= i < 26 and 0 <= j < 26 and A[j, i, 3] else c
    f.cut = True; return f
repaint(M, 'cape', robe)
# ---- 背の日時計の光輪: 回る光条の輪 (sun_ring) と、頭の後ろの太陽
bone('sun_ring', 'halo', HC); z = np.array([0, 0, 1.6])
rays(M, 'sun_ring', 'sun_hr', HC + z, 20, [(30 * k, 9.25 if k % 3 == 0 else 7.5 if k % 3 == 1 else 7.5, 5 if k % 3 == 0 else 3.5) for k in range(12)], .75)
ringz(M, 'sun_ring', 'sun_rg', HC + z * 1.05, 24.25, .75, 1.25, 16, goldp(.5)); sun(M, 'sun_ring', 'sun_nim', HC + [0, 0, .1], 11.25, .5, r=.62, n=24, thick=1.6)
# ---- 剣: つばの太陽と光条、刃のまわりにゆらめく光
def aura(H, L, w):
    def f(q):
        if q.face not in ('north', 'south'): return None
        u = (q.y - H[1] - 9) / (L - 9); d = abs(q.x - H[0]); e = w * (1 - u ** 2.5) * (.72 + .28 * abs(((q.y + (q.x > H[0]) * 1.5) % 4) / 2 - 1)); return glowc(2.9 - 1.5 * d / w + rnd(q.i, q.j, 4) * .5) if d < e else None
    f.cut = True; return f
for nm, t, H, L, w in (('sword_long', 'l', Hl, 40, 4.5), ('sword_short', 's', Hs, 31, 4)):
    C(nm, f'sun_{t}a', H + [-w, 9, -.2], H + [w, L, .2], aura(H, L, w))
    for s, n in ((-1, 'f'), (1, 'b')): sun(M, nm, f'sun_{t}d{n}', H + [0, 6.75, 2.3 * s], 3.25, .5, r=.68, n=12)
    rays(M, nm, f'sun_{t}g', H + [0, 6.75, 0], 3, [(a, 4.5, 1.25) for a in (-112, -82, 82, 112)], 1, tip=False)
# ---- 王冠の太陽
sun(M, 'head', 'sun_hd', (0, 70, -8), 3.25, .75, r=.99, n=8); rays(M, 'head', 'sun_cr', (0, 70, -7.2), 3.25, [(-76, 4.5, 1.75), (-38, 5.5, 1.75), (0, 7.25, 2), (38, 5.5, 1.75), (76, 4.5, 1.75)], .75)
# ---- 肩の日輪と光条
O = np.array([10.5, 52.5, 0]); Rz = rot((0, 0, -9)); at = lambda *p: O + Rz @ (np.array(p, float) - O)
sun(M, 'right_pauldron', 'sun_ps', at(21.2, 54.5, 0), 4, .75, 'x', (0, 0, -9), S, r=.7, n=12); sun(M, 'right_pauldron', 'sun_pf', at(15.5, 54.25, -7.7), 3.25, .5, 'z', (0, 0, -9), S, r=.7, n=12)
rays(M, 'right_pauldron', 'sun_py', (14.5, 55, -1), 3, [(6, 5.5, 2), (-20, 7.5, 2.5), (-46, 8, 2.5), (-72, 6.5, 2)], 1.25, put=S)
# ---- 胸と振り子
rays(M, 'chest', 'sun_ch', (0, 45.25, -6.1), 5, [(a, 3, 1.5) for a in (-90, 90, -58, 58, -122, 122)], .75, tip=False)
rays(M, 'pendulum', 'sun_pn', (0, 15, -9), 3, [(45 * k, 2.25, 1.25) for k in range(8)], .75, tip=False); sun(M, 'pendulum', 'sun_pd', (0, 15, -9.9), 2.75, .5, r=.99, n=8)
# ---- dial の光: 剣を突き立てた床の光 (普段は大きさ 0)
FK = 4.
for n, x in (('right', 4), ('left', -4)):
    b = f'fx_dial_{n}'; bone(b, 'root', (x, 48, 0)); o = np.array([x, 48., 0]); img = sunart(2.75, 2, r=.34, n=12); H_, W_ = img.shape[:2]
    def flatp(q, o=o, img=img, W_=W_, H_=H_):
        i, j = math.floor(W_ / 2 - (q.x - o[0]) * 2), math.floor(H_ / 2 - (q.z - o[2]) * 2)
        return (*(int(v) for v in img[j, i, :3]), 1) if q.face in ('up', 'down') and 0 <= i < W_ and 0 <= j < H_ and img[j, i, 3] else None
    flatp.cut = True; C(b, f'{b}_disc', o + [-2.75, -.05, -2.75], o + [2.75, .05, 2.75], flatp)
    for k in range(4): a = math.radians(90 * k + 45); c = o + [math.cos(a) * 1.4, 0, math.sin(a) * 1.4]; C(b, f'{b}_{k + 1}', c + [-.25, 0, -.25], c + [.25, 1.5 + .5 * (k % 2), .25], lambda q: glowc(5 - 2 * (q.j / q.h < .5) + (rnd(q.i, q.j) - .5)), euler(basis((math.cos(a) * .35, 1, math.sin(a) * .35), (0, 0, 1))), fl(c))

def dial_clip(L_):
    """新しい攻撃 dial (4.00 秒): 二本の剣を高く掲げ、1.20 で床に突き立て、3.60 まで両手で柄を押さえ、最後に引き抜く。L_: 元の動きの計算の中身"""
    K, aim, laim, sh, co, fx, R0, L0, B0, S0 = (L_[k] for k in ('K', 'aim', 'laim', 'sh', 'co', 'fx', 'R0', 'L0', 'B0', 'S0')); from clock_big import T, P3, QT, bump, ease, pole, both, num, ry, near_pose, fxset
    E, h, e = 4.0, 1.20, 3.60; tre = lambda t, a: a * math.sin(2 * math.pi * 9 * t) * bump(h + .1, h + .5, e - .3, e, t); press = lambda t: ease(h + .15, 3.4, t)
    up, fw, dn = ((0, 1, .08), (0, .08, -1)), ((0, -.05, -1), (0, -1, 0)), lambda s: ((-.05 * s, -1, -.07), (0, -.07, 1)); PR, PL = np.array([10.5, 34.6, -19.5]), np.array([-10, 26., -17.5])
    ks = lambda A, B, s: QT((0, B), (.3, A((.25 * s, -.75, -.6), (.1 * s, -.6, .75))), (.5, A(*fw)), (.7, A(*up)), (.92, A(*up)), (1.04, A(*fw)), (1.14, A(*dn(s))), (h, A(*dn(s)), 'hit'), (e, A(*dn(s))), (3.76, A((0, -1, -.25), (0, -.25, 1))), (E, B))
    base_ = lambda A, *k: T((0, 0), *k, (E, 0))
    def light(t, o, v):
        for n, b, L in (('right', 'sword_long', 40), ('left', 'sword_short', 31)):
            if h - .02 < t < e + .25:
                R, p = near_pose(K.A, o, b); g = p + R @ np.array([0, 1., 0]) * (p[1] / max(.2, -(R @ np.array([0, 1., 0]))[1])); g = np.array([g[0], .35, g[2]]) if t < e else L_['_g'][n]; L_.setdefault('_g', {})[n] = g if t < e else L_['_g'][n]
                k = ease(h - .02, h + .08, t) * (1 - ease(e, e + .25, t)); s = FK * k * (.62 + .22 * math.sin(2 * math.pi * 1.25 * (t - h)) * (1 - press(t)) + .38 * press(t)); fxset(K.M, o, f'fx_dial_{n}', ry(150 * (t - h) * (1 if n == 'right' else -1)), g, np.array([s, FK * k * (.5 + .9 * press(t)), s]))
    return K.clip('dial', E, wf=lambda t: 1, hw=lambda t: ease(1.02, h, t) * (1 - ease(e + .1, 3.85, t)), hl=lambda t: ease(1.02, h, t) * (1 - ease(e + .1, 3.85, t)), bl=lambda t: .5,
        py=lambda t: num(base_(0, (.3, -4.5), (.7, 1.2), (.92, 1.6), (h, -8, 'hit'), (3.45, -9.2), (3.78, -2))(t)), pz=base_(0, (.3, 1), (.7, 2), (.92, 2.6), (h, -4, 'hit'), (e, -4), (3.8, 0)),
        lean=lambda t: num(base_(0, (.3, 12), (.7, -9), (.92, -11), (h, 19, 'hit'), (3.45, 22), (3.78, 2))(t)) + tre(t, .35), roll=base_(0, (h, 5, 'hit'), (e, 5), (3.85, 0)), yaw=base_(0, (.3, -4), (.7, 0), (.92, 0), (h, -5, 'hit'), (e, -5), (3.85, 0)), hd=base_(0, (.3, -8), (.7, 12), (.92, 14), (h, -10, 'hit'), (3.45, -13), (3.75, 3)),
        fr=base_(0, (.75, 0), (1.12, 6), (3.62, 6), (3.92, 0)), fl=base_(0, (.75, 0), (1.12, -7), (3.62, -7), (3.95, 0)), sr=base_(0, (.75, 0), (1.12, 2), (3.62, 2), (3.92, 0)), sl=base_(0, (.75, 0), (1.12, -2), (3.62, -2), (3.95, 0)), lr=lambda t: 2 * bump(.8, .92, 1., 1.12, t) + 1.6 * bump(3.64, 3.74, 3.82, 3.92, t), ll=lambda t: 2.4 * bump(.8, .92, 1., 1.12, t) + 1.6 * bump(3.66, 3.76, 3.85, 3.95, t),
        rh=lambda t: P3((0, R0), (.3, (19, 38, -15)), (.5, (17, 56, -21)), (.7, (12.5, 72, -7)), (.92, (12, 72.8, -6)), (1.04, (12.5, 66, -17)), (h, PR, 'hit'), (e, PR - [0, .8, 0]), (3.76, (15, 44, -20)), (E, R0))(t) + np.array([tre(t, .1), 0, 0]), lh=lambda t: P3((0, L0), (.3, (-19, 38, -15)), (.5, (-17, 56, -21)), (.7, (-12.5, 72, -7)), (.92, (-12, 72.8, -6)), (1.04, (-12.5, 64, -17)), (h, PL, 'hit'), (e, PL - [0, .8, 0]), (3.76, (-15, 38, -20)), (E, L0))(t) - np.array([tre(t, .1), 0, 0]),
        rp=pole(K, 'right', (1, -.2, .35), E), lp=pole(K, 'left', (-1, -.2, .35), E), axe=ks(aim, B0, 1), more=both(sh(ks(laim, S0, -1), True), co(E, False, 1.4, T((0, 0), (h, 0), (e, 720), (E, 720)), T((0, 0), (h, 0), (e, 360), (E, 360)), T((0, 0), (.9, 40), (h, 0), (e, 1080), (E, 1080)), halo=lambda t: 1 + .05 * bump(1., h, 3.45, 3.85, t)), ring, light, fx))
def ring(t, o, v):
    """dial の間、背の光条の輪が回る (90 度の倍数で終わるので、止まった姿と同じ形に戻る)"""
    from clock_big import rz, T, num, I3
    o['sun_ring'] = (rz(num(T((0, 0), (.6, 8), (1.2, 40, 'lin'), (3.55, 560, 'lin'), (4., 630))(t))), None, None)
def make_all(M):
    import clock_big as Z; old = Z.done
    def hook(K, M_, out, hits, *a):
        out.append(dial_clip(sys._getframe(1).f_locals)); return old(K, M_, out, {**hits, 'dial': 1.20}, *a)
    Z.done = hook; return Z.regent(M)
def after(M, an):
    """元からある動きでも、背の光条の輪がゆっくり回る (90 度で同じ形になるので、つなぎ目は見えない)"""
    for n in ('idle', 'walk', 'guard'): L = next(a['length'] for a in an if a['name'] == n); animate(M, an, n, 'sun_ring', L, rot_=[(0, (0, 0, 0)), (L, (0, 0, 90))])
    for n, a in (('sweep', 90), ('thrust', 90), ('gears', 90), ('unleash', 360)): L = next(x['length'] for x in an if x['name'] == n); animate(M, an, n, 'sun_ring', L, rot_=[(L * k / 8, (0, 0, a * ease_(k / 8))) for k in range(9)])
ease_ = lambda u: u * u * (3 - 2 * u)
if __name__ == '__main__': done(M, make_all, after)
