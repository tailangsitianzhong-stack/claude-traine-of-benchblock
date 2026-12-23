"""前衛・射手・重装・支援のアニメーション。向きは胴基準で (右+ 上+ 前-)。腕の向き A.arm だけは左右とも外側が +。"""
from motion import *

def toward(A, b, base=None):
    """ボーン b (手先が -Y) を、静止時のひねりを保ったまま向き d へ向ける関数"""
    R = A.rest(b); d0 = R @ np.array([0, -1., 0]); return lambda d: turn(d0, unit(d)) @ R
def sway(axis, a): return around(unit(axis), math.radians(a))
def scale(k): return np.ones(3) * k

# ================================================================ 前衛: 6本脚のカニ
class Crab:
    """胴は bx by bz だけ動き、足は床に残る。f / l: 足ごとの前後と上げ {(側, a|b|c): 関数}"""
    LEG = [(n, k) for n in ('right', 'left') for k in 'abc']
    def __init__(self, M):
        for k in ('bx', 'by', 'bz'): BASE.setdefault(k, 0)
        self.A = A = Actor(M, weapons=dict(shield=('left_arm', (0, 0, -1), (0, 1, 0)))); self.q = {}; self.bp = np.array(M.bones['body']['origin'], float); self.short = 0
        for n, k in self.LEG:
            b = f'{n}_leg_{k}'; (T0, h), (S0, kn) = A.W0[b], A.W0[b + '_shin']; c = [c for c in M.cubes if c['bone'] == b + '_shin']; lo = min(c, key=lambda c: c['a'][1]); o = np.array(M.bones[b + '_shin']['origin'], float); foot = kn + S0 @ (np.array([(lo['a'][0] + lo['z'][0]) / 2, lo['a'][1], (lo['a'][2] + lo['z'][2]) / 2]) - o)
            self.q[n, k] = dict(h=h, foot=foot, L1=np.linalg.norm(kn - h), L2=np.linalg.norm(foot - kn), T0=T0, S0=S0, d0=unit(kn - h), e0=unit(foot - kn), n0=self.side(h, foot), s=1 if n == 'right' else -1)
    @staticmethod
    def side(h, f): d = f - h; return unit(np.cross([0, 1., 0], [d[0], 0, d[2]]))
    def clip(self, name, L, loop=False, f=None, l=None, claw=None, **k):
        f, l = f or {}, l or {}
        def solve(c, t, v, out):
            Rb = ry(v['yaw']) @ rx(-v['lean']) @ rz(v['roll']); pos = np.array([v['bx'], v['by'], v['bz']]); out['body'] = (Rb, pos, None); th = ry(v['yaw'] * .35)
            for key, q in self.q.items():
                h = th @ q['h'] + pos; foot = q['foot'] + [0, num(l[key](t)) if key in l else 0, num(f[key](t)) if key in f else 0]; n = self.side(h, foot); kn, s = ik(h, foot, q['L1'], q['L2'], np.array([0, 1., 0]))
                if s > self.short: self.short = s; self.at = (name, round(t, 2), key)
                d, e = unit(kn - h), unit(foot - kn); T = frame(d, n) @ frame(q['d0'], q['n0']).T @ q['T0']; S = frame(e, n) @ frame(q['e0'], q['n0']).T @ q['S0']; b = f'{key[0]}_leg_{key[1]}'; out[b] = (T, h - q['h'], None); out[b + '_shin'] = (T.T @ S, None, None)
            out['shell'] = (rx(-.25 * v['hd']) @ ry(v['hy'] * .15), None, None); out['claw'] = (rx(-num(claw(t)) if claw else -16), None, None)
        return Clip(self.A, name, L, loop, solver=solve, **k)

def soldier(M):
    K = Crab(M); A = K.A; r, l, sh = (A.rest(b) for b in ('right_arm', 'left_arm', 'shield')); R, Q = toward(A, 'right_arm'), toward(A, 'left_arm'); out = []; TRI = {('right', 'a'): 0, ('left', 'b'): 0, ('right', 'c'): 0, ('left', 'a'): .5, ('right', 'b'): .5, ('left', 'c'): .5}
    w = lambda *a, **k: wave(2.0, *a, **k)
    out.append(K.clip('idle', 2.0, True, by=w(.45, ph=.4, c=-.35), lean=w(1.2), hd=w(1.8, ph=-.6), hy=w(4, ph=.8), roll=w(1, ph=1.2), claw=w(7, 2, .3, 15), mats=dict(right_arm=lambda t: rx(w(2.5, ph=-.6, c=4)(t)) @ r, left_arm=lambda t: rx(w(1.8, ph=-.4)(t)) @ l)))
    L = .8; s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('walk', L, True, f={k: swing(p, 2.1, L, .55) for k, p in TRI.items()}, l={k: lift(p, 1.7, L, .55) for k, p in TRI.items()}, by=s(.4, 2, .4, -.4), bx=s(.5, 1, .3), lean=s(1.3, 2, 0, 5), yaw=s(3.5, 1, 1.3), roll=s(3, 1, .4), hd=s(1.6, 2, 1, -3), hy=s(-3, 1, 1.3), claw=s(6, 2, 0, 12),
        mats=dict(right_arm=lambda t: rz(6) @ rx(s(4, 1, 1, 10)(t)) @ r, left_arm=lambda t: rz(-9) @ rx(s(-4, 1, 1, 5)(t)) @ l, shield=lambda t: rx(s(-2, 1, 1, 2)(t)) @ sh)))
    # ---- はさみを開いて引き、踏み込んで突き出し、当たる瞬間に閉じる (0.40 秒)
    H, E = .4, .8; step = lambda a, b, d, c, e: (T((0, 0), (a, 0), (b, d), (c, d), (e, 0), (E, 0)), T((0, 0), (a, 0), ((a + b) / 2, 1.8), (b, 0), (c, 0), ((c + e) / 2, 1.2), (e, 0), (E, 0))); F, U = {}, {}
    for k, a in {('right', 'a'): (.2, .38, -4, .54, .72), ('left', 'a'): (.24, .4, -3.4, .58, .76), ('right', 'b'): (.26, .4, -2.4, .56, .72), ('left', 'b'): (.22, .38, -2.4, .6, .76)}.items(): F[k], U[k] = step(*a)
    out.append(K.clip('attack', E, f=F, l=U, yaw=T((0, 0), (.22, -24), (.28, -26), (H, 24, 'hit'), (.54, 25), (E, 0)), lean=T((0, 0), (.22, -7), (.28, -8), (H, 13, 'hit'), (.54, 12), (E, 0)), roll=T((0, 0), (.24, 5), (H, -5), (E, 0)), bz=T((0, 0), (.25, 1.4), (H, -3.2, 'hit'), (.54, -3), (E, 0)), by=T((0, 0), (.24, -1.2), (H, -.6), (E, 0)),
        hy=T((0, 0), (.26, 20), (H, -14), (.54, -14), (E, 0)), hd=T((0, 0), (.26, 4), (H, -7), (E, 0)), claw=T((0, 16), (.2, 44), (.34, 48), (H + .02, -2, 'hit'), (.6, 0), (E, 16)),
        mats=dict(right_arm=QT((0, r), (.14, R((.8, -.25, -.55))), (.25, R((.8, .1, .1))), (.29, R((.78, .1, .05))), (.35, R((.4, 0, -.95)), 'lin'), (H, R((-.12, -.12, -1)), 'hit'), (.54, R((-.16, -.16, -1))), (E, r)), left_arm=QT((0, l), (.25, Q((-.6, -.6, -.6))), (H, Q((-.9, -.55, -.1))), (.54, Q((-.88, -.58, -.12))), (E, l)), shield=QT((0, sh), (.26, ry(-10) @ sh), (H, ry(24) @ sh), (.54, ry(22) @ sh), (E, sh)))))
    out.append(K.clip('hurt', .35, lean=T((0, 0), (.07, -13), (.2, 4), (.35, 0)), yaw=T((0, 0), (.07, 11), (.22, -2), (.35, 0)), roll=T((0, 0), (.07, 5), (.35, 0)), bz=T((0, 0), (.08, 2), (.2, 1.3), (.35, 0)), by=T((0, 0), (.09, -1), (.35, 0)), hd=T((0, 0), (.07, -13), (.2, 7), (.35, 0)), hy=T((0, 0), (.07, -10), (.35, 0)), claw=T((0, 16), (.08, 36), (.35, 16)),
        mats=dict(right_arm=QT((0, r), (.08, R((.85, -.1, -.5))), (.35, r)), left_arm=QT((0, l), (.08, Q((-.85, -.55, -.35))), (.35, l)))))
    res = make(M, out, tol=(1.8, .12, .03), fine=(.35, .8))
    if K.short > .1: print('   脚が届かない', round(K.short, 2), K.at)
    return res

# ================================================================ 射手: 傘を縮めて泳ぐクラゲ
def archer(M):
    A = Actor(M); TN = [f't{k}' for k in range(1, 9)]; B = M.bones; out = []; N0 = A.W0['nozzle'][0]; rad = {}
    for n in TN: p = np.array(B[n + '_a']['origin'], float) * [1, 0, 1]; rad[n] = unit(p if np.linalg.norm(p) > .5 else (0, 0, 1)) if n != 't8' else np.array([0, 0, 1.])
    def deco(L, loop, spread, trail=lambda t: 0, arm=lambda t: (I3, I3), noz=lambda t: I3, bub=lambda t: (0, 0, 1), fx=lambda t: 1, amp=5, k=1):
        """spread: 触手の開き (外が +) trail: 後ろへのたなびき。根元 -> 先の順に遅れて伝わる"""
        def f(t, o, v):
            e = 1 if loop else math.sin(math.pi * min(1, t / L)) ** .7
            for i, n in enumerate(TN):
                ax = np.cross([0, -1., 0], rad[n]); q = (t - .1) % L if loop else max(0, t - .07 * (1 - ease(.6 * L, .95 * L, t))); p = 2 * math.pi * k * t / L + i * 2.4; g = 1 if n != 't8' else .4
                o[n + '_a'] = (rx(-num(trail(t))) @ sway(ax, g * num(spread(t)) + amp * .5 * e * math.sin(p)), None, None); o[n + '_b'] = (rx(-num(trail(q)) * .7) @ sway(ax, -g * .9 * num(spread(q)) + amp * e * math.sin(p - 1.1)), None, None)
            a, b = arm(t); o['arm'] = (a, None, None); o['arm_b'] = (b, None, None); W = o['body'][0] @ a @ b; o['nozzle'] = (W.T @ noz(t) @ N0, None, None); y, sp, s = bub(t); o['bubbles'] = (ry(sp), (0, y, 0), scale(s)); o['fx_splash'] = (I3, None, scale(fx(t)))
        return f
    L = 2.4; w = lambda *a, **k: wave(L, *a, **k)
    out.append(Clip(A, 'idle', L, True, floor=False, y=w(.9, ph=.3, c=.9), lean=w(1.8, ph=1), roll=w(1.5, ph=2.2), yaw=w(3, ph=.5), more=deco(L, True, w(5, ph=-1.1, c=1), arm=lambda t: (rx(w(4, ph=-.5)(t)), rx(w(-4, ph=-1.2)(t))), bub=lambda t: (w(.7, ph=1.2, c=.7)(t), w(20)(t), 1))))
    L2 = 1.1; s = lambda *a, **k: wave(L2, *a, **k)
    out.append(Clip(A, 'move', L2, True, floor=False, y=s(1.6, ph=1.4, c=1.6), lean=s(3, ph=.6, c=15), roll=s(2, ph=.2), more=deco(L2, True, s(11, ph=-1.2, c=-1), lambda t: s(5, ph=-.6, c=17)(t), lambda t: (rx(s(6, ph=-.5, c=-4)(t)), rx(s(-4, ph=-1.2, c=-4)(t))), bub=lambda t: (s(.6, ph=1.2, c=.6)(t), s(20)(t), 1), amp=4)))
    # ---- 水弾: 傘をふくらませるように触手を開いてため、0.50 秒に発射。反動で後ろへ流れる
    H, E = .5, 1.2; aim = QT((0, I3), (.3, rx(4)), (H - .02, rx(2)), (H + .07, rx(22), 'hit'), (.75, rx(6)), (E, I3)); a1 = QT((0, I3), (.32, rx(-26)), (.44, rx(-28)), (H, rx(16), 'hit'), (.62, rx(4)), (E, I3)); a2 = QT((0, I3), (.32, rx(22)), (.44, rx(24)), (H, rx(-8), 'hit'), (.62, rx(8)), (E, I3))
    out.append(Clip(A, 'shoot', E, floor=False, y=T((0, 0), (.34, -.8), (H, 1), (.75, 1.6), (E, 0)), z=T((0, 0), (.38, 1.6), (H, -1.4, 'hit'), (.68, 2.4), (E, 0)), lean=T((0, 0), (.38, -8), (H, 9, 'hit'), (.68, -5), (E, 0)), yaw=T((0, 0), (.38, 6), (H, -5), (E, 0)),
        more=deco(E, False, T((0, 0), (.36, 22), (.44, 24), (H + .08, -10), (.85, 4), (E, 0)), T((0, 0), (.4, -4), (H + .1, -12), (.8, 5), (E, 0)), lambda t: (a1(t), a2(t)), aim, lambda t: (1.5 * bump(.1, .45, .6, 1.1, t), 180 * 0, 1), lambda t: 1 + 4.2 * ease(H - .01, H + .05, t) * (1 - ease(H + .08, H + .26, t)), amp=3)))
    E = .35; out.append(Clip(A, 'hurt', E, floor=False, y=T((0, 0), (.08, 1), (E, 0)), z=T((0, 0), (.08, 2.6), (.2, 2), (E, 0)), lean=T((0, 0), (.07, -16), (.2, 5), (E, 0)), yaw=T((0, 0), (.07, 13), (.22, -2), (E, 0)), roll=T((0, 0), (.07, 7), (E, 0)), more=deco(E, False, T((0, 0), (.1, 16), (.24, -4), (E, 0)), T((0, 0), (.1, -10), (.24, 4), (E, 0)), lambda t: (rx(14 * bump(0, .08, .1, E, t)), I3), amp=0)))
    return make(M, out, tol=(2.2, .15, .04), fine=(.5, .8))

# ================================================================ 重装
def golem(M):
    A = Actor(M, weapons={f'{n}_forearm': (f'{n}_arm', (0, -1, 0), (0, 0, -1)) for n in ('right', 'left')}); up = lambda n, d, tw=0: A.arm(n, d, tw); R = {b: A.rest(b) for n in ('right', 'left') for b in (f'{n}_arm', f'{n}_forearm')}; out = []; sg = dict(right=1, left=-1)
    def deco(orb, claw): return lambda t, o, v: (o.__setitem__('heart', (I3, None, scale(num(orb(t))))), o.__setitem__('claw', (rz(num(claw(t))), None, None)))
    w = lambda *a, **k: wave(2.4, *a, **k); m = {}
    for n, s in sg.items(): m[f'{n}_arm'] = (lambda n, s: lambda t: rz(s * w(1.5, ph=-.5, c=1)(t)) @ rx(w(2)(t)) @ R[f'{n}_arm'])(n, s); m[f'{n}_forearm'] = (lambda n: lambda t: rx(w(3, ph=-.8, c=1)(t)) @ R[f'{n}_forearm'])(n)
    out.append(Clip(A, 'idle', 2.4, True, lean=w(1.3, c=1), roll=w(.8, ph=.9), hd=w(1.5, ph=-.8), hy=w(4, ph=.4), more=deco(w(.025, 2, c=.99), w(6, ph=.5, c=6)), mats=m))
    L = 1.1; q = lambda *a, **k: wave(L, *a, **k); m = {}
    for n, s in sg.items(): m[f'{n}_arm'] = (lambda n, s: lambda t: rz(s * 4) @ rx(q(12 * s, 1, 1.5, 3)(t)) @ R[f'{n}_arm'])(n, s); m[f'{n}_forearm'] = (lambda n, s: lambda t: rz(s * 3) @ rx(q(19 * s, 1, 1.1, 18)(t)) @ R[f'{n}_forearm'])(n, s)
    out.append(Clip(A, 'walk', L, True, fr=swing(0, 2.8, L, .56), fl=swing(.5, 2.8, L, .56), lr=lift(0, 1.5, L, .56), ll=lift(.5, 1.5, L, .56), x=q(-1, 1, .2), lean=q(2, 2, .4, 6), yaw=q(8, 1, 1.3), roll=q(5, 1, 0), hd=q(2, 2, 1.4, -3), hy=q(-6, 1, 1.3), more=deco(q(.025, 2, c=.99), q(5, 2, 0, 5)), mats=m))
    # ---- はさみを開いて振りかぶり、体ごと打ち下ろして閉じる (0.55 秒)
    H, E = .55, 1.1; r, f, l, g = R['right_arm'], R['right_forearm'], R['left_arm'], R['left_forearm']
    out.append(Clip(A, 'attack', E, yaw=T((0, 0), (.32, -34), (.42, -38), (H, 28, 'hit'), (.7, 31), (E, 0)), lean=T((0, 0), (.32, -6), (.42, -8), (H, 24, 'hit'), (.7, 23), (E, 0)), roll=T((0, 0), (.4, 8), (H, -8), (.7, -8), (E, 0)), z=T((0, 0), (.4, 1.4), (H, -4), (.72, -4), (E, 0)),
        fr=T((0, 0), (.1, 0), (.3, 2), (.8, 2), (1.0, 0), (E, 0)), fl=T((0, 0), (.32, 0), (H - .03, -4.6), (.78, -4.6), (1.0, 0), (E, 0)), ll=T((0, 0), (.32, 0), (.43, 1.8), (H - .03, 0), (.78, 0), (.9, 1), (1.0, 0), (E, 0)), hy=T((0, 0), (.4, 26), (H, -18), (.7, -18), (E, 0)), hd=T((0, 0), (.4, 4), (H, -10), (.7, -9), (E, 0)),
        more=deco(lambda t: .99 + .035 * bump(.1, .4, .62, .95, t), T((0, 0), (.3, 34), (.48, 38), (H + .02, -5, 'hit'), (.8, -3), (E, 0))),
        mats=dict(right_arm=QT((0, r), (.2, up('right', (.9, -.3, .1))), (.36, up('right', (.95, .05, .28))), (.42, up('right', (.95, .1, .3))), (.49, up('right', (.6, 0, -.8)), 'lin'), (H, up('right', (-.02, -.4, -.9)), 'hit'), (.7, up('right', (-.05, -.45, -.88))), (E, r)),
            right_forearm=QT((0, f), (.2, up('right', (.5, .1, -.85))), (.36, up('right', (.15, .95, -.3))), (.42, up('right', (.15, .98, -.1))), (.49, up('right', (.1, .4, -.9)), 'lin'), (H, up('right', (-.2, -.55, -.8)), 'hit'), (.7, up('right', (-.2, -.58, -.78))), (E, f)),
            left_arm=QT((0, l), (.4, up('left', (.55, -.75, -.4))), (H, up('left', (.7, -.7, .1))), (.72, up('left', (.65, -.75, .1))), (E, l)), left_forearm=QT((0, g), (.4, up('left', (0, .1, -.95))), (H, up('left', (.5, -.8, -.1))), (.72, up('left', (.45, -.85, -.1))), (E, g)))))
    out.append(Clip(A, 'hurt', .4, lean=T((0, 0), (.08, -10), (.24, 4), (.4, 0)), yaw=T((0, 0), (.08, 10), (.26, -2), (.4, 0)), roll=T((0, 0), (.08, 4), (.4, 0)), z=T((0, 0), (.1, 1.1), (.4, 0)), fl=T((0, 0), (.1, .5), (.4, 0)), hd=T((0, 0), (.08, -12), (.24, 6), (.4, 0)), more=deco(lambda t: .99 + .03 * math.sin(math.pi * t / .4) ** 2, T((0, 0), (.1, 22), (.4, 0))),
        mats=dict(right_arm=QT((0, r), (.09, up('right', (.55, -.8, -.3))), (.4, r)), left_arm=QT((0, l), (.09, up('left', (.55, -.8, -.35))), (.4, l)), right_forearm=QT((0, f), (.09, up('right', (.35, -.7, -.7))), (.4, f)), left_forearm=QT((0, g), (.09, up('left', (.3, -.7, -.75))), (.4, g)))))
    return make(M, out)

# ================================================================ 支援: 水に乗って浮く祭司。杖は左手
def acolyte(M):
    A = Actor(M, weapons=dict(staff=('left_arm', (0, 1, 0), (0, 0, -1))), hang=dict(robe_front=('front', .8), robe_back=('back', .8), robe_right=('side', .8), robe_left=('side', .8))); r, l, st = A.rest('right_arm'), A.rest('left_arm'), A.rest('staff'); R, Q = toward(A, 'right_arm'), toward(A, 'left_arm'); out = []
    def deco(L, loop, lamp=lambda t: 1, bub=lambda t: (0, 0, 1), drop=lambda t: (0, 1), wisp=lambda t: 0, bend=lambda t: 0, k=1):
        """bend: 水の尾のなびき (後ろが +)"""
        def f(t, o, v):
            e = 1 if loop else math.sin(math.pi * min(1, t / L)); p = 2 * math.pi * k * t / L
            for i, n in enumerate('abc'): o['tail_' + n] = (ry((9 + 5 * i) * e * math.sin(p - .9 * i)) @ rz(5 * e * math.sin(p - .9 * i + 1)) @ rx(-num(bend(t)) * (.45, .35, .2)[i] + v['lean'] * (.6 if i == 0 else 0)), None, None)
            y, sp, s = bub(t); o['bubbles'] = (ry(sp), (0, y, 0), scale(s)); y, s = drop(t); o['drop'] = (I3, (v['x'], v['y'] + y, v['z']), scale(s)); o['wisps'] = (ry(num(wisp(t))), None, None); o['lamp'] = (I3, None, scale(num(lamp(t))))
        return f
    L = 2.4; w = lambda *a, **k: wave(L, *a, **k)
    out.append(Clip(A, 'idle', L, True, floor=False, y=w(.8, ph=.3, c=.8), lean=w(1, c=1), hd=w(2, ph=-.6), hy=w(3, ph=.7), more=deco(L, True, w(.06, 2, c=1), lambda t: (w(.7, ph=1.4)(t), w(8)(t), 1), lambda t: (w(.5, ph=-1)(t), 1), lambda t: 360 * t / L),
        mats=dict(right_arm=lambda t: rx(w(3, ph=-.4)(t)) @ r, left_arm=lambda t: rx(w(1.2, ph=-.4)(t)) @ l, staff=lambda t: rz(w(.8)(t)) @ st)))
    L2 = 1.0; s = lambda *a, **k: wave(L2, *a, **k)
    out.append(Clip(A, 'move', L2, True, floor=False, wind=lambda t: 9, y=s(.7, ph=.3, c=1), lean=s(1, ph=.5, c=9), roll=s(1.6), yaw=s(3, 1, 1.3), hd=s(1.4, ph=1, c=-6), more=deco(L2, True, lambda t: 1, lambda t: (s(.6, ph=1.4)(t), s(10)(t), 1), lambda t: (s(.4, ph=-1)(t), 1), lambda t: 360 * t / L2, s(4, c=24)),
        mats=dict(right_arm=lambda t: rx(s(6, 1, 1.4, 4)(t)) @ r, left_arm=lambda t: rx(s(4, 1, 1.4, 8)(t)) @ l, staff=lambda t: rx(s(3, 1, 1.4, 4)(t)) @ st)))
    # ---- 回復: 杖を掲げ、右の手のひらを上げると (0.42 秒)、灯が大きく光って泡が回る
    E = 1.0; g = lambda t: bump(.2, .42, .72, .96, t)
    out.append(Clip(A, 'heal', E, floor=False, y=T((0, 0), (.16, 0), (.42, 2.6), (.7, 2.6), (E, 0)), lean=T((0, 0), (.18, 7), (.4, -7), (.7, -7), (E, 0)), hd=T((0, 0), (.18, 8), (.42, -13), (.7, -13), (E, 0)), roll=T((0, 0), (.4, -3), (.7, -3), (E, 0)),
        more=deco(E, False, lambda t: 1 + .4 * g(t) * (1 + .1 * math.sin(t * 40)), lambda t: (1.5 * g(t), 360 * ease(.12, .95, t), 1 + .4 * g(t)), lambda t: (2 * g(t), 1 + .7 * g(t)), lambda t: 720 * ease(.05, .97, t)),
        mats=dict(left_arm=QT((0, l), (.16, rx(-6) @ l), (.36, Q((-.65, .45, -.6))), (.7, Q((-.65, .48, -.58))), (E, l)), staff=QT((0, st), (.16, rx(6) @ st), (.38, rot((-3, 0, 5))), (.7, rot((-3, 0, 5))), (E, st)), right_arm=QT((0, r), (.2, R((.4, -.85, .1))), (.42, R((.75, .25, -.6))), (.7, R((.75, .3, -.6))), (E, r)))))
    E = .35; out.append(Clip(A, 'hurt', E, floor=False, y=T((0, 0), (.09, 1), (E, 0)), lean=T((0, 0), (.07, -14), (.2, 4), (E, 0)), yaw=T((0, 0), (.07, -9), (.22, 2), (E, 0)), z=T((0, 0), (.08, 1.8), (.2, 1.3), (E, 0)), hd=T((0, 0), (.07, -13), (.2, 7), (E, 0)), hy=T((0, 0), (.07, 9), (E, 0)), more=deco(E, False, bend=T((0, 0), (.1, -14), (.24, 6), (E, 0))),
        mats=dict(right_arm=QT((0, r), (.08, R((.8, -.35, -.5))), (E, r)), left_arm=QT((0, l), (.08, rx(9) @ l), (E, l)), staff=QT((0, st), (.08, rx(-7) @ st), (E, st)))))
    return make(M, out, tol=(1.8, .12, .035), fine=(.4, .8))
