"""歯車の時計塔の小型の敵4体のアニメーション。名前・長さ・当たる瞬間は計画書のとおり。手の位置は胸が起きているときのモデルの座標 (右+ 上+ 前-)。"""
from clock_move import *
import clock as Z

def footman_fx(M): Z.crescent(M, 'fx_slash', (0, 17, 0), 6, 27, 6, n=6)
def footman(M):
    K = kin(M, 'hammer', ((0, 1, 0), (0, 0, 1))); K.FOOT = (4, 2.4); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; B0 = K.AX; aim = lambda d, e=(0, 1, 0): A.aim('hammer', d, e); out = Out(); fx = hide(M); G0 = A.rel('shield'); H = np.array(M.bones['hammer']['origin'], float); P = lambda t, o, v: pads(K, o, .3)
    sh = lambda f: held(K, 'shield', f)
    L = 2.8; w = lambda *a, **k: wave(L, *a, **k); br = lambda t: sn(t, L)
    out.append(K.clip('idle', L, True, bl=lambda t: .4, py=lambda t: -.35 + .22 * br(t), lean=lambda t: 2.5 - 1.4 * br(t), roll=w(.8, ph=1), hd=lambda t: -1 + 2 * br(t - .2), hy=w(9, ph=2.2), rh=lambda t: R0 + [.2 * br(t), .3 * br(t) + 1.1, 0], lh=lambda t: L0 + [-.2 * br(t), .35 * br(t) + .4, 0], axe=lambda t: rx(1.5 * br(t - .3)) @ B0, more=both(P, spin('gear', even(L)), sh(lambda t: rx(1.5 * br(t - .2)) @ G0), fx)))
    L = 1.0; s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('walk', L, True, bl=lambda t: .5, py=lambda t: -.75 + .4 * math.cos(4 * math.pi * t / L + .8), px=s(.6, 1, 2.2), lean=s(1.5, 2, .4, 9), yaw=s(8, 1, 1.2), roll=s(4, 1, 2.4), hd=s(1.5, 2, 1, -5), hy=s(-6, 1, 1.2), **legs(L, 3.4, 1.6), wf=lambda t: .7, rh=lambda t: R0 + [.3, 2.4 + s(.4, 2, .4)(t), s(1.6, 1, 1.5, -.4)(t)], lh=lambda t: L0 + [0, s(.4, 2, .4, .9)(t), s(2, 1, 1.5 + math.pi)(t)], axe=lambda t: rx(s(6, 1, 1)(t)) @ B0, more=both(P, spin('gear', even(L)), sh(lambda t: rx(s(3, 2)(t)) @ G0), fx)))
    # ---- 盾を引き、槌を右の後ろへ大きく構え (0.20 - 0.27)、右から左前へ打ち払う (0.35 秒)
    E, h = .70, .35
    def mk(m): return K.clip('attack', E, wf=lambda t: 1, bl=lambda t: .45, py=T((0, 0), (.2, -1), (.27, -1.1), (h, -1.5, 'hit'), (.47, -1.5), (E, 0)), pz=T((0, 0), (.22, 1.2), (.27, 1.3), (h, -3.2, 'hit'), (.48, -3), (E, 0)), lean=T((0, 0), (.2, 2), (.27, 1), (h, 18, 'hit'), (.45, 18), (E, 0)), yaw=T((0, 0), (.2, -46), (.27, -49), (h, 14, 'hit'), (.45, 34), (E, 0)), roll=T((0, 0), (.22, -5), (h, 6), (E, 0)), hd=T((0, 0), (.24, 0), (h, -14), (.45, -13), (E, 0)), hy=T((0, 0), (.22, 42), (.27, 44), (h, -8), (.46, -26), (E, 0)),
        fl=T((0, 0), (.12, 0), (.31, -4.4), (.5, -4.4), (.66, 0), (E, 0)), ll=lambda t: 1.8 * bump(.12, .2, .24, .32, t) + .7 * bump(.5, .57, .6, .67, t), fr=T((0, 0), (.1, 1.2), (.55, 1.2), (E, 0)), tr=lambda t: 18 * bump(.26, .35, .46, .62, t),
        rh=P3((0, R0), (.09, (13, 13.5, -2)), (.2, (14.4, 17, 4)), (.27, (14, 17.5, 5)), (.31, (14.5, 17, -4.5)), (h, (5.5, 16, -9), 'hit'), (.45, (-.5, 15.5, -8)), (.58, (6, 14, -8)), (E, R0)), rp=pole(K, 'right', (1, -.4, .3), E), lh=P3((0, L0), (.16, (-7, 14, -7)), (.27, (-6.5, 14.5, -7.5)), (h, (-12.5, 14, 3)), (.48, (-12, 13.5, 3.5)), (E, L0)), lp=pole(K, 'left', (-1, -.2, .5), E),
        axe=QT((0, B0), (.2, aim((.62, .28, .74))), (.27, aim((.5, .32, .82))), (.31, aim((.97, .1, -.22))), (h, aim((-.03, -.06, -1)), 'hit'), (.45, aim((-.86, -.1, -.5))), (.58, aim((-.3, .4, -.85))), (E, B0)), more=both(P, spin('gear', T((0, 0), (.24, -60), (h, 200), (E, 360))), sh(QT((0, G0), (.25, ry(-12) @ G0), (h, ry(42) @ G0), (.48, ry(44) @ G0), (E, G0))), m, fx))
    out.append(mk(trail(K, mk, 'hammer', H + [0, 12.5, 0], h, 6, 27, back=.07)))
    hurts(K, out, .42, both(P, spin('gear', T((0, 0), (.1, -80), (.2, -100), (.42, 0))), sh(QT((0, G0), (.1, rx(-9) @ G0), (.42, G0))), fx), .7, (1, 1.6, .8), (-.6, 1.8, -1))
    return done(K, M, out, dict(attack=h), 'hammer')

def gunner_fx(M):
    Z.burst_(M, 'fx_flash', (0, 15, 0), 3, [(0, -1.5, 0, 5, 5, 1), (3, 1, 0, 2.5, 4.5, 1), (-3, 1, 0, 2.5, 4.5, 1), (0, 3, 1, 2.5, 4.5, 1)]); M.bone('fx_smoke', 'root', (0, 14, 0))
    for k, (x, y, z, w) in enumerate([(0, 0, 0, 1.5), (.9, .5, .3, 1), (-.8, .4, -.3, 1)]): Z.cloud(M, 'fx_smoke', f'smk_{k + 1}', (x, 14 + y, z), w, w, (20 * k, 30 * k, 0), 0)
def gunner(M):
    K = kin(M, 'cannon', ((0, 1, 0), (0, 0, 1)), hang=dict(cloth_front=('front', .4))); K.FOOT = (3.75, 2); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; B0 = K.AX; aim = lambda d, e=(0, 1, 0): A.aim('cannon', d, e); out = Out(); fx = hide(M); H = np.array(M.bones['cannon']['origin'], float)
    P = lambda t, o, v: pads(K, o, .3); bask = lambda f: off(K, 'basket', lambda t: rx(num(f(t)))); gear = lambda f: spin('gear', f, rx)
    L = 3.0; w = lambda *a, **k: wave(L, *a, **k); br = lambda t: sn(t, L)
    out.append(K.clip('idle', L, True, bl=lambda t: .4, py=lambda t: -.35 + .22 * br(t), lean=lambda t: 3 - 1.3 * br(t), roll=w(.8, ph=1), hd=lambda t: -2 + 2 * br(t - .2), hy=w(12, ph=2.2), rh=lambda t: R0 + [.1 * br(t), .25 * br(t) + .2, 0], lh=lambda t: L0 + [-.2 * br(t), .3 * br(t) + .7, 0], axe=lambda t: rx(2 * br(t - .3)) @ B0, more=both(P, gear(lambda t: 8 * br(t)), bask(lambda t: .8 * br(t - .4)), fx)))
    L = 1.1; s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('walk', L, True, bl=lambda t: .5, py=lambda t: -.8 + .4 * math.cos(4 * math.pi * t / L + .8), px=s(.5, 1, 2.2), lean=s(1.4, 2, .4, 9), yaw=s(6, 1, 1.2), roll=s(3, 1, 2.4), hd=s(1.4, 2, 1, -6), hy=s(-5, 1, 1.2), **legs(L, 3.4, 1.6), wf=lambda t: .7, rh=lambda t: R0 + [0, .8 + s(.4, 2, .4)(t), s(.8, 1, 1.5)(t)], lh=lambda t: L0 + [0, 1 + s(.3, 2, .4)(t), s(2.6, 1, 1.5 + math.pi)(t)], axe=lambda t: rx(s(3, 2, 1, 4)(t)) @ B0, more=both(P, gear(lambda t: s(6, 2)(t)), bask(s(2, 2, 2)), fx)))
    # ---- 左手で砲の歯車を巻き (0.12 - 0.60)、腰を落として構え (0.70)、止めてねらい、撃つ (1.10 秒)
    E, h = 1.60, 1.10; F0 = aim((-.05, .02, -1)); MZ = H + [0, 13, 0]
    def grip(t):
        a = -2 * math.pi * 1.5 * ease(.14, .6, t); g = np.array([-4., .25 + 1.3 * math.cos(a), 1.3 * math.sin(a)]); q = ease(.6, .72, t); return g * (1 - q) + np.array([-1.6, 4, -3.2]) * q
    turn_ = T((0, 0), (.14, 0), (.6, -540), (.72, -560), (h, -565), (1.16, -720), (E, -720))
    def mk(m): return K.clip('shoot', E, wl=lambda t: ease(.02, .14, t) * (1 - ease(1.32, 1.5, t)), grip=grip, bl=lambda t: .5, wf=lambda t: bump(0, .2, 1.4, E, t), py=T((0, 0), (.2, -.4), (.6, -.5), (.72, -1.8), (h, -1.9), (h + .06, -1.3, 'hit'), (1.3, -1.2), (E, 0)), pz=T((0, 0), (.6, .3), (.72, -.5), (h, -.6), (h + .06, 2.6, 'hit'), (1.28, 1.8), (E, 0)), lean=T((0, 0), (.2, 7), (.6, 8), (.72, 10), (h, 11), (h + .06, -12, 'hit'), (1.28, -6), (E, 0)), yaw=T((0, 0), (.2, -26), (.6, -28), (.72, -36), (h, -37), (h + .06, -44, 'hit'), (1.3, -38), (E, 0)), hd=T((0, 0), (.2, -12), (.58, -12), (.72, -6), (h, -6), (h + .06, 6), (E, 0)), hy=T((0, 0), (.2, 14), (.55, 12), (.72, 34), (h, 35), (1.3, 34), (E, 0)), hr=T((0, 0), (.6, 0), (.72, 6), (h, 7), (E, 0)),
        fl=T((0, 0), (.6, 0), (.72, -3.2), (1.36, -3.2), (1.54, 0), (E, 0)), ll=lambda t: 1.4 * bump(.6, .65, .68, .73, t) + .8 * bump(1.36, 1.43, 1.47, 1.55, t), fr=T((0, 0), (.05, 0), (.2, 2.2), (h, 2.2), (h + .08, 3.4), (1.36, 3.4), (1.54, 0), (E, 0)), lr=lambda t: 1. * bump(.05, .1, .14, .2, t) + .7 * bump(1.4, 1.46, 1.5, 1.56, t),
        rh=P3((0, R0), (.18, (4.2, 14, -5.2)), (.6, (4.2, 14, -5.2)), (.72, (4.4, 16.2, -5)), (h, (4.4, 16.2, -5)), (h + .05, (4.8, 17, -1.6), 'hit'), (1.28, (4.8, 16, -3)), (E, R0)), rp=pole(K, 'right', (1, -.5, .3), E), lp=pole(K, 'left', (-1, -.3, -.8), E), axe=QT((0, B0), (.18, aim((-.12, -.12, -1))), (.6, aim((-.12, -.12, -1))), (.72, F0), (h, F0), (h + .06, aim((-.05, .28, -1)), 'hit'), (1.28, aim((-.05, .2, -1))), (E, B0)), more=both(P, gear(turn_), bask(T((0, 0), (.72, -2), (h, -2), (h + .07, 7), (1.3, -3), (E, 0))), m, fx))
    at = at_pose(K, mk, h, 'cannon', MZ); f0 = lambda t, o, v: fxset(M, o, 'fx_flash', rx(-90) @ rz(30), at + [0, 0, -2 * ease(h, h + .1, t)], 3 * (1.1 - .3 * ease(h, h + .1, t)) * (1 - ease(h + .06, h + .14, t))) if h - .001 <= t < h + .14 else None
    out.append(mk(both(f0, smoke(M, 'fx_smoke', at + [0, 0, -1], 3.2, h + .03, .42, 5, (0, 0, -5)))))
    hurts(K, out, .42, both(P, gear(T((0, 0), (.1, 25), (.42, 0))), bask(T((0, 0), (.1, 6), (.24, -3), (.42, 0))), fx), .7, (.4, 1, 1.2), (-.6, 1.8, -1))
    return done(K, M, out, dict(shoot=h), 'cannon')

def mender_fx(M):
    Z.glowring(M, 'fx_ring', (0, 11, 0), 2.6, 6, 3, 2); M.bone('fx_cross', 'root', (0, 10, 0))
    p = Z.cut(lambda q: Z.lit(Z.ramp(Z.TG, 4.2 - 1.2 * (min(q.i, q.w - 1 - q.i, q.j, q.h - 1 - q.j) == 0))) if q.face in ('north', 'south') and (abs(q.i - (q.w - 1) / 2) < 1 or abs(q.j - (q.h - 1) / 2) < 1) else None)
    for k, (x, y, z) in enumerate([(3.5, 0, -2.5), (-3.5, 1.5, -2), (.5, 3, 3.5)]): M.C('fx_cross', f'cross_{k + 1}', (x - 1, 9 + y, z - .25), (x + 1, 11 + y, z + .25), p)
def KEY(f): return lambda t: rz(num(f(t)))
def mender(M):
    K = kin(M, 'staff', ((0, 1, 0), (0, 0, 1)), hang=dict(cloth_front=('front', .6), cloth_back=('back', .6), cloth_right=('side', .4), cloth_left=('side', .4))); K.FOOT = (3, 1.8); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; B0 = K.AX; aim = lambda d, e=(0, 0, 1): A.aim('staff', d, e); out = Out(); fx = hide(M); P = lambda t, o, v: pads(K, o, .3)
    L = 3.0; w = lambda *a, **k: wave(L, *a, **k); br = lambda t: sn(t, L)
    out.append(K.clip('idle', L, True, bl=lambda t: .4, py=lambda t: -.25 + .2 * br(t), lean=lambda t: 2 - 1.2 * br(t), roll=w(.7, ph=1), hd=lambda t: 2 * br(t - .2), hy=w(9, ph=2.2), rh=lambda t: R0 + [0, .2 * br(t) + .5, 0], axe=lambda t: rz(1. * br(t - .2)) @ B0, lh=lambda t: L0 + [-.2 * br(t), .4 * br(t) + .4, 0], more=both(P, off(K, 'key', KEY(even(L))), fx)))
    L = 1.1; s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('walk', L, True, bl=lambda t: .5, py=lambda t: -.55 + .35 * math.cos(4 * math.pi * t / L + .8), px=s(.5, 1, 2.2), lean=s(1.4, 2, .4, 8), yaw=s(5, 1, 1.2), roll=s(2.6, 1, 2.4), hd=s(1.4, 2, 1, -5), hy=s(-4, 1, 1.2), **legs(L, 2.7, 1.3), wf=lambda t: .8, rh=lambda t: R0 + [.2, 1.9 + s(.4, 2, .4)(t), s(1, 1, 1.5, -.3)(t)], lh=lambda t: L0 + [0, .8 + s(.3, 2, .4)(t), s(2, 1, 1.5 + math.pi)(t)], axe=lambda t: rx(s(4, 1, 1, 4)(t)) @ B0, more=both(P, off(K, 'key', KEY(even(L))), fx)))
    # ---- 杖を差し上げてねじ巻きのように回し (0.08 - 0.40)、石突きで床を突くと背のぜんまいが一気に回る (0.40 秒)
    E, h = 1.0, .40; tw = T((0, 0), (.1, 20), (.3, -150), (h, -180), (.62, -185), (.95, -360), (E, -360))
    def aura(t, o, v):
        if h - .02 < t < .95: u = (t - h + .02) / (.97 - h); q = 1 - (1 - u) ** 2; fxset(M, o, 'fx_ring', ry(60 * u), (0, 2 + 5 * u, 0), np.array([.8 + 2.5 * q, 1.1 * (1 - u ** 3), .8 + 2.5 * q])); fxset(M, o, 'fx_cross', ry(-30 * u), (0, 9 + 9 * q, 0), min(1, u * 7) * 1.5 * (1 - u ** 4))
    out.append(K.clip('heal', E, wf=lambda t: keep(E, .1, .15)(t), wl=lambda t: ease(.03, .15, t) * (1 - ease(.7, .92, t)), grip=lambda t: np.array([0, -2.8, 0]), bl=lambda t: .5, py=T((0, 0), (.24, .5), (h, -1.6, 'hit'), (.62, -1.4), (E, 0)), pz=T((0, 0), (.24, .5), (h, -.6), (.62, -.5), (E, 0)), lean=T((0, 0), (.24, -9), (h, 10, 'hit'), (.62, 8), (E, 0)), yaw=T((0, 0), (.24, -18), (h, -20), (.62, -20), (E, 0)), hd=T((0, 0), (.24, 10), (h, -8), (.6, 4), (E, 0)), hy=T((0, 0), (.24, 16), (.62, 18), (E, 0)),
        rh=P3((0, R0), (.13, (3.5, 14.5, -5.8)), (.26, (1.6, 17.3, -5.8)), (.32, (1.6, 17.4, -5.8)), (h, (1.6, 14.6, -6), 'hit'), (.64, (1.6, 14.6, -6)), (E, R0)), rp=pole(K, 'right', (1, -.4, .3), E), lp=pole(K, 'left', (-1, -.3, -.9), E), axe=lambda t: aim((.05 * keep(E)(t), 1, -.06 * keep(E)(t))) @ ry(num(tw(t))) if .0 < t < E else B0,
        more=both(P, off(K, 'key', KEY(T((0, 0), (.24, -50), (h, 160), (.62, 720), (E, 1080)))), aura, fx)))
    hurts(K, out, .40, both(P, off(K, 'key', KEY(T((0, 0), (.1, -60), (.2, -80), (.4, 0)))), fx), .65, (.4, 1.4, .8), (-.6, 1.8, -1), axe=QT((0, B0), (.1, rz(-6) @ B0), (.4, B0)))
    return done(K, M, out, dict(heal=h), 'staff')

class Free:
    """腕や脚の逆算を使わない敵の動き。fn(t, out)"""
    def __init__(self, A, name, L, loop, fn): self.a, self.name, self.L, self.loop, self.fn = A, name, L, loop, fn
    def __call__(self, t): o = {}; self.fn(t, o); return o
def moth_fx(M): pass
def moth(M):
    A = Actor(M, base='body'); A.B = M.bones; out = []; WG = [('right_wing', 1, 0), ('left_wing', -1, 0), ('right_hind_wing', 1, .7), ('left_hind_wing', -1, .7)]; LG = [b for b in M.bones if '_leg' in b]
    def base(t, o, L, loop, pos, pitch, roll=0, yaw=0, flap=None, belly=0, legs_=0, gear=0, head=(0, 0), ant=0):
        """flap(t, 遅れ): 羽の角度 (上が +)"""
        o['root'] = (I3, None, None); o['body'] = (ry(yaw) @ rx(-pitch) @ rz(roll), np.array(pos, float), None); o['head'] = (ry(head[1]) @ rx(-head[0]), None, None); o['abdomen'] = (rx(belly) @ A.local('abdomen'), None, None)
        for b, s, lag in WG: o[b] = (rz(s * flap(t, lag)) @ A.local(b), None, None)
        for i, b in enumerate(LG): o[b] = (rx(legs_ + 5 * env(t, L, loop) * sn(t, L, 2, i)) @ A.local(b), None, None)
        for b in ('right_cog', 'left_cog'): o[b] = (rx(gear), None, None)
        for s, b in ((1, 'right_antenna'), (-1, 'left_antenna')): o[b] = (rx(ant + 5 * env(t, L, loop) * sn(t, L, 2, s)) @ A.local(b), None, None)
    F = lambda L, n, a=34, c=2: (lambda t, lag: c + a * math.sin(2 * math.pi * n * t / L - lag))
    L = 2.0; f = F(L, 10); out.append(Free(A, 'idle', L, True, lambda t, o: base(t, o, L, True, (.4 * sn(t, L, 1, 1), 1 + .8 * sn(t, L), 0), 2 * sn(t, L, 1, 1), 3 * sn(t, L, 1, 2), 0, f, 4 * sn(t, L, 1, -.6), 0, 360 * t / L, (3 * sn(t, L, 1, .5), 8 * sn(t, L, 1, 2)))))
    L2 = .8; g = F(L2, 4, 38); out.append(Free(A, 'walk', L2, True, lambda t, o: base(t, o, L2, True, (0, 1.9 + .6 * sn(t, L2), 0), 9 + 2 * sn(t, L2, 1, 1), 4 * sn(t, L2, 1, 2), 0, g, 5 + 4 * sn(t, L2, 1, -.6), 14, 360 * t / L2, (5, 0), 10)))
    # ---- 羽を立てて身を引き (0.38 - 0.46)、前へ突っ込む (0.55 秒)
    E, h = 1.0, .55; ps = P3((0, (0, 0, 0)), (.18, (0, 1.5, 2)), (.38, (0, 3.2, 4.6)), (.47, (0, 3.4, 5)), (h, (0, 2.2, -6.5), 'hit'), (.7, (0, 1.4, -6)), (E, (0, 0, 0))); pt = T((0, 0), (.38, -24), (.47, -27), (h, 24, 'hit'), (.68, 18), (E, 0)); up = T((0, 2), (.2, 40), (.36, 66), (.47, 68), (h, -6), (.66, 4), (E, 2)); sw = T((0, 0), (.46, 0), (h, 1), (.66, .8), (.86, 0), (E, 0)); be = T((0, 0), (.38, 26), (.47, 30), (h, -14), (.7, -8), (E, 0)); ge = T((0, 0), (.45, -90), (h, 60), (.8, 330), (E, 360)); lg = T((0, 0), (.4, -16), (h, 42), (.7, 36), (E, 0))
    def dive(t, o):
        fl = lambda t, lag: num(up(t)) + (1 - bump(.12, .3, .62, .85, t)) * 30 * env(t, E, False) ** .3 * math.sin(2 * math.pi * 6 * t / E - lag) * ease(0, .05, t) * (1 - ease(.95, E, t)) + (1 - ease(.0, .05, t) * (1 - ease(.95, E, t))) * 0
        base(t, o, E, False, ps(t), num(pt(t)), 0, 0, fl, num(be(t)), num(lg(t)), num(ge(t)), (num(pt(t)) * -.4, 0), num(lg(t)) * .5)
        k = num(sw(t))
        for b, s, _ in WG: o[b] = (ry(-s * 48 * k) @ o[b][0], None, None)
    out.append(Free(A, 'dive', E, False, dive))
    E2 = .40; z = P3((0, (0, 0, 0)), (.09, (.6, 2.6, 2.4)), (.09 + .13, (0, 1.2, .8)), (E2, (0, 0, 0))); q = T((0, 0), (.08, -20), (.22, 6), (E2, 0)); r = T((0, 0), (.08, 16), (.22, -8), (E2, 0)); hw = T((0, 2), (.08, 46), (.2, -14), (E2, 2)); out.append(Free(A, 'hurt', E2, False, lambda t, o: base(t, o, E2, False, z(t), num(q(t)), num(r(t)), 0, lambda t, lag: num(hw(t)), -num(q(t)) * .8, num(q(t)), num(T((0, 0), (.1, -40), (E2, 0))(t)), (num(q(t)) * .5, 0))))
    an = make(M, out, (3, .12, .03), (.6, .8)); W = A.rig.world(pose_at(ANIMS['dive'][1], h)); p, hh = A.rig.fast(W, ['head']); print('   dive の頭の先', round(float(-(p[:, 2] - np.abs(hh[:, :, 2]).sum(1)).min() / 16), 2)); return an
