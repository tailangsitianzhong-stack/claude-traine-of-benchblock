"""凝縮体 void_king の動き。巨体の計算 (rig.py) を剣士用に組みかえる。
値の意味 (rig.py と同じ物は省く): baz bel bro 剣の向き (右への角度, 上への角度, 刃の倒れ: 0 振り下ろし / 90 右から左の横斬り / -90 左から右) / rh 右手首 rp 右ひじの向き rg 握り (1 握る 0 開く)
 lh lf ln lp 左手首・指の向き・手の甲の向き・ひじの向き lc ls 指の握り・開き pe 手のひらの瞼の開き / wy wl wr 体全体の 左回り・前傾・左傾き pv その中心の高さ sc 全体の大きさ sq 縦の伸び縮み / co cx cs ch cb 冠の 回り・かけらの広がり・大きさ・上への移動・後ろへの移動 / bf 1 なら剣先が床に入ってよい"""
import rig
from rig import *
BL = 43.4
BASE = dict.fromkeys('ry px py pz hl hy hr cl cy cr nd ny nr nx nz gl ex ey co cx ch cb pe lc ls lt wy wl wr bf baz bel bro'.split(), 0.) | dict(nf=.25, cs=1., sc=1., sq=1., rg=1., pv=24.)
def aim(az, el): a, e = math.radians(az), math.radians(el); return V(math.sin(a) * math.cos(e), math.sin(e), -math.cos(a) * math.cos(e))
class King:
    floor = None; body = 'py'
    def __init__(self, M):
        self.M, self.rig, self.B = M, Rig(M), M.bones; self.W0 = W = self.rig.world({}); self.L0 = {b: rot(M.bones[b]['rot']) for b in M.bones}; self.off = {b: np.array(q['origin'], float) - (M.bones[q['parent']]['origin'] if q['parent'] else 0) for b, q in M.bones.items()}; self.short = {}; self.base = dict(BASE); self.gp = self.off['blade']
        for c, n, s in (('r', 'right', 1), ('l', 'left', -1)):
            sh, el, wr = (W[f'{n}_{q}'][1] for q in ('arm', 'forearm', 'hand')); u = unit(wr - sh); bul = unit((el - sh) - u * ((el - sh) @ u)); setattr(self, c + 'A', dict(L1=np.linalg.norm(el - sh), L2=np.linalg.norm(wr - el), Ea=basis(sh - el, bul).T @ W[f'{n}_arm'][0], Ef=basis(el - wr, bul).T @ W[f'{n}_forearm'][0]))
            hp, kn, an = (W[f'{n}_{q}'][1] for q in ('leg', 'shin', 'foot')); u = unit(an - hp); bul = unit((kn - hp) - u * ((kn - hp) @ u)); setattr(self, c + 'G', dict(L1=np.linalg.norm(kn - hp), L2=np.linalg.norm(an - kn), Ea=basis(hp - kn, -bul).T @ W[f'{n}_leg'][0], Ef=basis(kn - an, -bul).T @ W[f'{n}_shin'][0])); self.base |= {c + 'h': wr, c + 'p': V(.9 * s, 0, 1), c + 'a': an, c + 'k': V(.3 * s, 0, -1), c + 'o': V(0, 12)}
        self.base |= dict(lf=V(-.1, -1, -.15), ln=V(-1, 0, -.15)); self.sec = [b for b in M.bones if b.startswith(('chain_', 'veil_'))]; self.spinner = 0
    def solve(self, v):
        o, W = {}, {}; B = self.B
        def go(b, R=None, p=None, s=None, world=False):
            pa = B[b]['parent']; PR, pt = W[pa] if pa else (I3, V(0, 0, 0)); L = self.L0[b] if R is None else PR.T @ R if world else R; W[b] = (PR @ L, pt + PR @ (self.off[b] + (0 if p is None else p)))
            if R is not None or p is not None or s is not None: o[b] = (L, None if p is None else np.asarray(p, float), s)
        D = lambda l, y, r: ry(y) @ rx(-l) @ rz(r); go('root'); go('body', D(v['hl'], v['hy'], v['hr']) @ self.L0['body'], V(v['px'], v['py'], v['pz'])); go('chest', D(v['cl'], v['cy'], v['cr']) @ self.L0['chest'])
        Dc = W['chest'][0] @ self.W0['chest'][0].T; Dh = ry(v['ny']) @ rx(-v['nd']) @ rz(v['nr']) @ frac(Dc, float(v['nf'])); go('head', Dh @ self.W0['head'][0], W['chest'][0].T @ V(v['nx'], 0, v['nz']), world=True); g = float(v['gl']); go('great_eye', ry(v['ex']) @ rx(-v['ey'])); go('great_lid_right', ry(-g)); go('great_lid_left', ry(g))
        go('crown', self.L0['crown'] @ rz(v['co']), V(0, v['ch'], v['cb']), ONE * float(v['cs']))
        for i in (1, 2, 3): b = f'crown_{i}'; go(b, None, unit(self.off[b]) * float(v['cx']) * (.8 + .3 * i))
        def arm(c, n, s, H, bend=0.):
            A = getattr(self, c + 'A'); go(f'{n}_arm'); S = W[f'{n}_arm'][1]; h = np.asarray(v[c + 'h'], float); el, sh = ik(S, h, A['L1'], A['L2'], np.asarray(v[c + 'p'], float))
            if sh > self.short.get(c, (0,))[0]: self.short[c] = (sh, getattr(self, 'now', ''))
            wr = h if sh == 0 else S + unit(h - S) * (A['L1'] + A['L2']) * .9995; u = unit(wr - S); bul = (el - S) - u * ((el - S) @ u); bul = unit(bul) if np.linalg.norm(bul) > 1e-3 else unit(np.asarray(v[c + 'p'], float)); Ra = basis(S - el, bul) @ A['Ea']; Rf = basis(el - wr, bul) @ A['Ef']; ax = unit(wr - el); de = 0.
            if bend: f = H.T @ ax; de = math.atan2(-f[2], -f[1]); m = min(1, math.hypot(f[1], f[2]) / .5); de = max(-1.75, min(1.75, de)) * bend * m; H = H @ rx(math.degrees(de))
            z1, z2 = Rf[:, 2] - ax * (Rf[:, 2] @ ax), H[:, 2] - ax * (H[:, 2] @ ax); tw = math.atan2(np.cross(z1, z2) @ ax, z1 @ z2) if np.linalg.norm(z2) > .15 else 0.; w = min(1, np.linalg.norm(z2) / .5); Rf = around(ax, max(-1.4, min(1.4, tw)) * .6 * w) @ Rf
            go(f'{n}_arm', Ra, world=True); go(f'{n}_forearm', Rf, world=True); go(f'{n}_hand', H, world=True); d = frac(Ra @ (Dc @ self.W0[f'{n}_arm'][0]).T, .45); go(f'{n}_pauldron', d @ Dc @ self.W0[f'{n}_pauldron'][0], world=True); return de
        el = float(v['bel']); HB = lambda e: ry(-v['baz']) @ rx(e) @ rz(-v['bro'])
        for _ in range(3):                                                                         # 剣先を床より上に保つ
            de = arm('r', 'right', 1, HB(el), .6); y = W['right_hand'][1][1] + (W['right_hand'][0] @ self.gp)[1]; m = (.7 - y) / BL; e = (el + 180) % 360 - 180
            if v['bf'] > .5 or y < .8 or math.sin(math.radians(e)) >= m - 1e-4: break
            a = math.degrees(math.asin(max(-1, m))); el = el - e + (a if abs(e) < 90 else (180 - a) * (1 if e > 0 else -1) + (-360 + 360 if e > 0 else 360 - 2 * (180 - a) * 0 - 360 + 2 * a))
        go('blade', rx(-math.degrees(de))); go('right_fingers', rz(72 * (1 - v['rg']))); go('right_thumb', rz(-50 * (1 - v['rg'])))
        y = -unit(v['lf']); x = -np.asarray(v['ln'], float); x = unit(x - y * (x @ y)); arm('l', 'left', -1, np.stack([x, y, np.cross(x, y)], 1)); cu, sp = float(v['lc']), float(v['ls'])
        for i in range(4): k = cu * (1 + .12 * (i - 1.5) * (cu < .85)); go(f'left_f{i + 1}', self.L0[f'left_f{i + 1}'] @ rx((i - 1.5) * sp) @ rz(78 * k)); go(f'left_f{i + 1}b', rz(92 * k))
        go('left_thumb', self.L0['left_thumb'] @ rz(45 * v['lt'])); p = float(v['pe']); L = self.L0['palm_lid_up']; go('palm_lid_up', L @ rx(p)); go('palm_lid_low', L @ rx(-p * .85))
        for c, n, s in (('r', 'right', 1), ('l', 'left', -1)):
            G = getattr(self, c + 'G'); go(f'{n}_leg'); S = W[f'{n}_leg'][1]; h = np.asarray(v[c + 'a'], float); kn, sh = ik(S, h, G['L1'], G['L2'], np.asarray(v[c + 'k'], float))
            if sh > self.short.get(c + '脚', (0,))[0]: self.short[c + '脚'] = (sh, getattr(self, 'now', ''))
            an = h if sh == 0 else S + unit(h - S) * (G['L1'] + G['L2']) * .9995; u = unit(an - S); bul = (kn - S) - u * ((kn - S) @ u); bul = unit(bul) if np.linalg.norm(bul) > 1e-3 else unit(np.asarray(v[c + 'k'], float)); fo = v[c + 'o']; go(f'{n}_leg', basis(S - kn, -bul) @ G['Ea'], world=True); go(f'{n}_shin', basis(kn - an, -bul) @ G['Ef'], world=True); go(f'{n}_foot', ry(-s * float(fo[1])) @ rx(-float(fo[0])), world=True)
            for k, (a, lim) in enumerate(((.55, 1.), (.35, 1.))):                                    # 草摺は腿に押されて開く
                b = f'{n}_tasset_{k + 1}'; d = turn(V(0, -1, 0), -W[f'{n}_leg'][0][:, 1]); q = W['body'][0] @ self.W0['body'][0].T; go(b, frac(d @ q.T, a) @ q @ self.W0[b][0], world=True)
        for b in B:
            if b not in W: go(b)
        Rr = ry(v['wy']) @ rx(-v['wl']) @ rz(v['wr']); C = V(0, v['pv'], 0); s = float(v['sc']); S_ = V(s / math.sqrt(max(.05, v['sq'])), s * v['sq'], s / math.sqrt(max(.05, v['sq']))); lift = V(0, v['ry'], 0)
        o['root'] = (Rr, C - Rr @ (C * S_) + lift, S_)
        for b in W: R, p = W[b]; W[b] = (Rr @ R, Rr @ (p - C) + C + lift)
        return o, W
class KClip(Clip):
    second = Clip.second
    def val(self, t):
        v = {}
        for c, (f, mv) in self.tr.items(): d = self.lag.get(c, 0); q = f(t - d * math.sin(math.pi * min(1, max(0, t / self.L))) if d else t); v[c] = q if len(q) > 1 else float(q[0])
        if self.wob: self.wob(t, v)
        return v
    def run(self):
        A = self.a; N = int(round(self.L * 60)); self.N = N; self.F = []; Ws = []
        for i in range(N + 1): t = i * self.L / N; A.now = f'{self.name} {t:.2f}'; o, W = A.solve(self.val(t)); self.F.append((o, W)); Ws.append(W)
        self.second(Ws, N); self.W = Ws
        for i in range(N + 1):
            o = self.F[i][0]
            for b in A.B:
                if b.startswith('fx_'): o[b] = (I3, None, ONE * 0.)
            for f in self.fx: f(i * self.L / N, o, Ws[i], self)
            self.F[i] = o
        for b in {b for o in self.F for b in o}:
            u = [any(o.get(b, (None,) * 3)[k] is not None for o in self.F) for k in range(3)]; d = (A.L0[b], np.zeros(3), ONE)
            for o in self.F: q = o.get(b, (None,) * 3); o[b] = tuple(d[k] if u[k] and q[k] is None else q[k] for k in range(3))
    def at(self, t): return self.W[max(0, min(self.N, int(round(t / self.L * self.N))))]
# ---- 演出
def tip(W): R, p = W['blade']; return p + R @ V(0, 0, -BL)
def inroot(W, R, p, A, b): Rr, q = W['root']; return Rr.T @ R, Rr.T @ (np.asarray(p, float) - q) - A.off[b]
def arc(t0, a=.05, z=.17, k=1., fol=.075):
    """斬撃の弧: 剣先の通った面に置く。t0: 当たる瞬間"""
    def f(t, o, W, c):
        if not t0 - a <= t <= t0 + z: return
        tr = min(t, t0 + fol); X = c.at(tr); P = tip(X); u = P - tip(c.at(tr - .034)); C = (X['right_arm'][1] + X['chest'][1]) / 2
        if np.linalg.norm(u) < .3: u = tip(c.at(t0)) - tip(c.at(t0 - .034))
        x = P - C; r = np.linalg.norm(x); x = x / r; y = unit(u - x * (u @ x)); R = np.stack([x, y, np.cross(x, y)], 1)
        for m in range(3):
            b = f'fx_slash_{m + 1}'; on = t0 - a + .022 * m <= t <= t0 + z - .04 * m
            if on: Rl, p = inroot(W, R, C, c.a, b); th = 1 - .75 * ease(t0 + .04, t0 + z, t); o[b] = (Rl, p, V(k * r / 44, k * r / 44, th))
    return f
def rift(a, b, c_, d, k=1., z=1.5):
    def f(t, o, W, c):
        w = bump(a, b, c_, d, t)
        if w > .001: o['fx_rift'] = (I3, V(0, 0, z), V(k * (.05 + .95 * w), k * (.35 + .65 * min(1, 2.2 * w)), 1))
    return f
def dust(t0, x=0., z=0., r=1.6, L=.5):
    def f(t, o, W, c):
        u = (t - t0) / L
        if 0 <= u < 1: q = 1 - (1 - u) ** 2.4; s = r * (.45 + .8 * q); o['fx_dust'] = (ry(40), V(x, 5.5 * r * math.sin(math.pi * min(1, u * 1.1)) * .5, z), V(s, .9 * r * (1 - .92 * u ** 1.6), s))
    return f
def wind(a, b, c_, d, k0=.4, k1=1.6, sp=420., y=0., h=1.):
    def f(t, o, W, c):
        w = bump(a, b, c_, d, t)
        if w > .001: q = ease(a, d, t); s = k0 + (k1 - k0) * (1 - (1 - (t - a) / (d - a)) ** 2.5); o['fx_wind'] = (ry(-sp * (t - a)), V(0, y, 0), V(s, h * w, s) * (.2 + .8 * w))
    return f
def orb(a, b, c_, d, k=1., pos=None):
    def f(t, o, W, c):
        w = bump(a, b, c_, d, t)
        if w > .001: o['fx_charge'] = (rz(300 * t), pos, ONE * k * w * (1 + .16 * math.sin(38 * t)))
    return f
def leak(a, b, c_, d, k=1.):
    def f(t, o, W, c):
        for m in (1, 2):
            w = bump(a + .18 * m, b + .25 * m, c_, d, t)
            if w > .001: o[f'fx_leak_{m}'] = (I3, None, V(.8 + .3 * w, .8 + .3 * w, .8 + .3 * w) * w * k * (1 + .12 * math.sin(31 * t + m)))
    return f
# ---- 姿勢
I_ = dict(py=-2.6, pz=.6, hl=6., hy=-16., cl=8., cy=-6., nd=3., ny=2., gl=4., rh=V(10.6, 20.2, -3.6), rp=V(1, .1, .7), baz=14., bel=-26., bro=14., lh=V(-9.4, 21.4, -4.2), lf=V(.12, -.92, -.45), ln=V(-1, 0, -.1), lp=V(-1, 0, .8), lc=.34, ls=7., lt=.2, ra=V(5.4, 2.75, 4.6), la=V(-4.4, 2.75, -4.4), ro=V(0, 34), lo=V(0, 4), rk=V(.75, 0, -1), lk=V(-.25, 0, -1))
def idle_pose(): return dict(I_)
def tired_pose(): return dict(py=-10.6, pz=1.5, hl=16., hy=-6., cl=20., cy=4., nd=17., ny=4., nr=5., gl=-7., rh=V(5.6, 30.4, -10.6), rp=V(1, -.1, .3), baz=-10., bel=-55., bro=0., bf=1., lh=V(-7.4, 14.4, -7.), lf=V(.3, -.6, -.75), ln=V(-.6, .5, -.5), lp=V(-1, .2, .6), lc=.45, ls=4., lt=.3, ra=V(4.2, 5.4, 10.), ro=V(52, 6), rk=V(.25, -.8, -1), la=V(-4.6, 2.75, -5.2), lo=V(0, 8), lk=V(-.35, .2, -1), co=6., ch=-3.4, cb=1.4)
def float_pose(): return dict(ry=24., py=0., pz=0., hl=-4., hy=0., cl=-9., cy=0., nd=-8., ny=0., gl=26., rh=V(18.6, 36.5, -2.), rp=V(.4, -1, .5), baz=78., bel=8., bro=40., lh=V(-18.6, 37., -2.), lf=V(-.85, .4, -.35), ln=V(-.35, -.2, 1), lp=V(-.4, -1, .5), lc=.08, ls=12., lt=0., pe=66., ra=V(3.4, 1.4, 2.4), la=V(-3., 4.6, -1.2), ro=V(48, 8), lo=V(36, 8), rk=V(.3, 0, -1), lk=V(-.3, 0, -1), cs=1.75, cx=5., ch=1.5, cb=2.)
def breath(L, k=1.):
    def w(t, v): b = math.sin(2 * math.pi * t / L); c = math.sin(2 * math.pi * t / L - .8); v['py'] += .35 * k * b; v['cl'] += -1.6 * k * c; v['nd'] += 1.2 * k * c; v['ch'] += .5 * k * math.sin(2 * math.pi * t / L - 1.4); v['cr'] += .8 * k * math.sin(2 * math.pi * t / L + .6)
    return w
def clips(A):
    C = []; I, T, S = idle_pose(), tired_pose(), float_pose(); A.base |= I
    LAG = dict(co=.04, ch=.05, cb=.05, nd=.02)
    def add(name, L, a, b, ks=(), **k):
        if k.get('loop') and name != 'run':                                                        # 揺れは、始めの形からのずれとして足す
            w = k['wob']
            def wob(t, v, w=w): p, q = dict(v), dict(v); w(t, p); w(0., q); v.update({c: v[c] + p[c] - q[c] for c in v})
            k['wob'] = wob
        C.append(KClip(A, name, L, a, b, ks, lag=k.pop('lag', {}), **k))
    IK = lambda *q: {k: I[k] for k in q}; FEET = IK('ra', 'la', 'ro', 'lo', 'rk', 'lk')
    # ---- 登場: 宙で丸まって回り、床へ降り、剣を横へ払う
    ball = dict(ry=20., sc=.25, wy=-300., wl=20., py=-1., pz=2., hl=40., hy=0., cl=48., cy=0., nd=34., ny=0., gl=-8., rh=V(5.5, 21., -9.), rp=V(1, -.2, .2), baz=-160., bel=-10., bro=0., bf=1., lh=V(-3.5, 20., -10.), lf=V(1, -.2, -.3), ln=V(-.2, .2, -1), lc=.6, ra=V(3.2, 13.5, 2.5), la=V(-3.2, 14.5, 1.5), ro=V(40, 0), lo=V(40, 0), rk=V(.25, .9, -1), lk=V(-.25, .9, -1), cs=.55, cx=-1.)
    crouch = dict(ry=0., py=-11., pz=1., hl=26., hy=-8., cl=26., cy=-4., nd=20., ny=0., gl=-8., rh=V(12.5, 17., 2.5), baz=128., bel=14., bro=0., bf=0., lh=V(-6., 5.6, -9.5), lf=V(-.2, -.35, -1), ln=V(-.1, 1, -.2), lc=.12, ls=11., ra=V(5.6, 2.75, 5.5), la=V(-5.2, 2.75, -4.4), ro=V(0, 30), lo=V(0, 14), rk=V(.8, .1, -1), lk=V(-.5, .1, -1), cs=1.)
    ks = [(.45, dict(sc=1., sq=1.)), (.85, dict(ry=23., wy=-70., wl=6.)), (1.02, dict(sq=1.1, hl=20., cl=22., nd=14., ra=V(4.6, 7., 3.), la=V(-4.4, 8., -3.), ro=V(25, 20), lo=V(25, 10), wy=-12., wl=0., rh=V(13., 26., 1.), baz=100., bel=30., lh=V(-10., 24., -4.), lc=.2, cs=.8, cx=2.)), (1.22, {**crouch, 'sq': .9, 'wy': 0., 'cx': 4.}, 'hit'), (1.36, dict(sq=1., cx=1.)), (1.6, dict(py=-10.4, nd=17., cl=25., ch=-1.)), (1.84, dict(nd=-6., gl=22., cl=22., cx=0., ch=0.), 'hit'), (2.06, dict(py=-6., hl=9., hy=-26., cl=12., cy=-34., nd=2., ny=30., rh=V(13., 27., 5.), baz=150., bel=6., bro=82., rp=V(1, .1, .6), lh=V(-7., 25., -9.), lf=V(.6, -.2, -.8), ln=V(-.7, .3, -.6))), (2.2, dict(py=-6.6, pz=-1., hl=10., hy=2., cl=12., cy=10., ny=-6., rh=V(5., 27.5, -15.), baz=6., bel=-2., bro=86., gl=30., lh=V(-13., 25., 3.), lf=V(-.7, -.4, .3)), 'lin'), (2.3, dict(hy=12., cy=36., ny=-26., rh=V(-6.5, 27., -11.5), baz=-104., bel=2., bro=88., cx=4., lh=V(-15., 26., 8.)), 'hit'), (2.52, dict(cy=38., baz=-110., rh=V(-6.8, 26.6, -11.), gl=20.))]
    add('emerge', 3., ball, I, ks, fx=[rift(.0, .1, .3, .55, .55, 4.), wind(.05, .3, .8, 1.1, .5, .9, 520., -2., 1.6), dust(1.22, 0, 0, 2.1, .6), arc(2.2, .06, .2)])
    # ---- 待機と走り
    def sway(t, v): breath(2.)(t, v); q = 2 * math.pi * t / 2.; v['px'] += 1.1 * math.sin(q); v['hr'] += -1.4 * math.sin(q); v['baz'] += 5. * math.sin(q + .7); v['bel'] += 1.4 * math.cos(q); v['rh'] = v['rh'] + V(.7 * math.sin(q), .3 * math.cos(q), .3 * math.sin(q)); v['lh'] = v['lh'] + V(.6 * math.sin(q - .4), .5 * math.sin(q - .8), .4 * math.sin(q)); v['ny'] += -1.6 * math.sin(q); v['co'] += 4 * math.sin(q - .9); v['lc'] += .08 * math.sin(q + 1); v['gl'] += 1.6 * math.sin(q + .5)
    add('idle', 2., I, I, loop=True, wob=sway)
    RUN = dict(py=-3.2, pz=0., hl=26., hy=0., cl=16., cy=0., nd=-22., ny=0., gl=8., rh=V(10.5, 20.5, 8.), rp=V(1, .2, .8), baz=152., bel=-18., bro=0., lh=V(-8.5, 22., -3.), lf=V(0, -.5, .8), ln=V(-1, 0, 0), lp=V(-.7, .2, 1), lc=.6, ch=-1., cb=3., ro=V(0, 4), lo=V(0, 4), rk=V(.12, 0, -1), lk=V(-.12, 0, -1), ra=V(2.8, 2.75, 0), la=V(-2.8, 2.75, 0))
    def run(t, v):
        for c, s, ph in (('r', 1, 0.), ('l', -1, .5)):
            u = (t / .5 + ph) % 1
            if u < .42: q = u / .42; z, y, fo = -10.5 + 22 * q, 2.75 + 1.6 * max(0, q - .7) / .3, 34 * max(0, q - .55) / .45 - 14 * max(0, .25 - q) / .25
            else: q = (u - .42) / .58; e = q * q * (3 - 2 * q); z, y, fo = 11.5 - 22 * e, 2.75 + 1.6 * (1 - q) + 8.5 * math.sin(math.pi * min(1, q * 1.08)) ** 1.2 * (q < .926), 34 + 26 * math.sin(math.pi * q) - 48 * q
            v[c + 'a'] = V(2.6 * s, y, z + 1.5); v[c + 'o'] = V(fo, 4)
        p = 2 * math.pi * t / .5; v['py'] += 1.1 * math.cos(2 * p + .7); v['hy'] += 9 * math.cos(p); v['cy'] += -15 * math.cos(p); v['ny'] += 5 * math.cos(p); v['rh'] = v['rh'] + V(0, .6 * math.sin(2 * p), 1.8 * math.cos(p)); v['baz'] += 4 * math.sin(p); v['lh'] = v['lh'] + V(1. * math.cos(p), 2.2 * math.cos(p) ** 2, -8.5 * math.cos(p)); v['lf'] = V(.1, -.5 - .3 * math.cos(p), -.5 * math.cos(p) - .3); v['cr'] += 2.5 * math.sin(p); v['cb'] += .5 * math.sin(2 * p)
    add('run', .5, RUN, RUN, loop=True, wob=run)
    # ---- 斬り下ろしと、だまし技 (0.30 まで全く同じ)
    up = dict(py=-1.2, pz=2.2, hl=-3., hy=-24., cl=-8., cy=-18., cr=4., nd=4., ny=20., gl=10., rh=V(8.6, 42.6, 1.5), rp=V(1, .2, .5), baz=2., bel=128., bro=6., lh=V(-10.5, 29., -9.), lf=V(-.1, .5, -.85), ln=V(-.8, .4, .3), lc=.2, ls=10., cx=2., **FEET); cut = dict(py=-6.4, pz=-3.4, hl=17., hy=6., cl=22., cy=16., cr=-3., nd=-8., ny=-8., gl=24., rh=V(3.6, 25., -15.5), baz=-7., bel=-8., bro=-6., lh=V(-13.5, 23., 5.), lf=V(-.5, -.7, .4), lc=.3, la=V(-4., 2.75, -9.6), lo=V(0, 4), lk=V(-.2, 0, -1), ra=V(5., 3.2, 7.6), ro=V(20, 24), cx=4.)
    aft = dict(py=-7.4, hl=20., cl=26., cy=22., rh=V(1.6, 18.6, -13.6), baz=-16., bel=-23., gl=14.)
    pre = [(.13, dict(py=-4., cl=9., gl=0., rh=V(11., 24., 1.), baz=16., bel=20.)), (.24, up), (.3, dict(up), 'hit')]
    add('slash', .8, I, I, pre + [(.345, dict(rh=V(7., 40., -8.), bel=76.)), (.4, cut, 'lin'), (.455, aft, 'hit'), (.56, dict(aft, gl=9.))], fx=[arc(.4, .055, .17)])
    hold = dict(up)
    add('delay_slash', 2., I, I, pre + [(.42, dict(hold, pe=0.)), (.52, dict(pe=68.)), (1.28, dict(pe=68.)), (1.3, dict(hold)), (1.36, dict(up, py=-.6, cl=-11., bel=136., pe=30.)), (1.395, dict(rh=V(7., 40., -8.), bel=76., pe=0.)), (1.45, cut, 'lin'), (1.505, aft, 'hit'), (1.68, dict(aft, gl=9.))], fx=[arc(1.45, .055, .2)])
    # ---- 3連続: 右上から / 左から返す / 1回転して水平に
    ks = [(.13, dict(py=-3.6, cl=8., rh=V(11.5, 26., 2.), baz=40., bel=30.)), (.27, dict(py=-1.8, pz=1.6, hl=0., hy=-28., cl=-4., cy=-26., cr=6., nd=2., ny=30., gl=8., rh=V(13., 40., 1.), baz=62., bel=112., bro=36., lh=V(-9., 27., -9.), lf=V(.1, .3, -.9), lc=.2)), (.4, dict(py=-5.6, pz=-2., hl=13., hy=4., cl=16., cy=12., cr=-2., ny=-6., gl=22., rh=V(3.5, 26., -15.4), baz=-10., bel=-4., bro=40., lh=V(-13., 24., 5.), lf=V(-.6, -.6, .4), la=V(-4., 2.75, -8.6), lo=V(0, 4)), 'lin'), (.465, dict(cy=34., hy=10., ny=-24., rh=V(-6.6, 21.5, -11.2), baz=-92., bel=-16., bro=44.), 'hit'), (.6, dict(py=-6., cy=40., rh=V(-8., 23.5, -10.), baz=-128., bel=-6., bro=-60.)), (.68, dict(baz=-134., bro=-84., bel=0., ra=V(5., 2.75, 5.))), (.8, dict(py=-6.6, pz=-3.6, hy=-6., cy=2., cr=4., ny=4., rh=V(5.4, 27., -15.6), baz=8., bel=4., bro=-86., gl=26., lh=V(-11., 25., 3.), ra=V(5.4, 2.75, -5.4), ro=V(0, 14), la=V(-4.4, 3., 3.), lo=V(14, 20)), 'lin'), (.87, dict(hy=-20., cy=-32., ny=30., rh=V(15., 29., -4.), baz=112., bel=10., bro=-84.), 'hit'),
          (1.05, dict(py=-9., hl=12., cl=18., cy=-38., rh=V(13.6, 25., 4.), baz=158., bel=4., bro=88., gl=2., lh=V(-5., 26., -11.), lf=V(.7, -.2, -.7))), (1.2, dict(wy=-26., py=-9.6)), (1.45, dict(wy=338., py=-7., pz=-1., hl=10., hy=4., cl=12., cy=6., ny=0., rh=V(8., 27., -14.6), baz=22., bel=0., bro=90., gl=34., cx=7., lh=V(-15.5, 28., 4.), lf=V(-.9, -.1, .4), ra=V(6.6, 2.75, 5.), ro=V(0, 30), la=V(-5., 2.75, -6.6), lo=V(0, 6)), 'lin'), (1.54, dict(wy=360., cy=36., hy=10., ny=-26., rh=V(-5.6, 27., -11.6), baz=-96., bel=4., cx=5.), 'hit'), (1.74, dict(wy=360., cy=38., baz=-102., gl=14., cx=3.))]
    def hop(t, v): h = 5.5 * bump(1.2, 1.3, 1.36, 1.45, t); v['ry'] += h; v['ra'] = v['ra'] + V(0, 0 * h, 0)
    add('combo', 2.2, I, {**I, 'wy': 360.}, ks, wob=hop, fx=[arc(.4, .055, .16), arc(.8, .055, .16), arc(1.45, .1, .2, 1.04), dust(1.47, 0, 0, 1.5, .45)])
    # ---- 突き抜け
    low = dict(py=-9.6, pz=4., hl=22., hy=-30., cl=16., cy=-26., nd=-14., ny=42., gl=-2., rh=V(12.6, 22.4, 8.), rp=V(1, .4, .8), baz=4., bel=3., bro=70., lh=V(-3., 23., -13.), lf=V(.2, .1, -1), ln=V(-.4, .8, .1), lc=.1, la=V(-4.2, 2.75, -8.8), lo=V(0, 2), ra=V(5.4, 3.4, 9.2), ro=V(24, 22), cb=2.); go_ = dict(py=-8.4, pz=-6., hl=40., hy=14., cl=18., cy=24., nd=-34., ny=-12., gl=26., rh=V(4., 28., -24.), baz=0., bel=0., bro=70., lh=V(-11., 27., 9.), lf=V(-.2, .2, 1), ln=V(-.9, .4, 0), la=V(-3., 4., -13.), lo=V(-6, 0), ra=V(3., 5.4, 17.), ro=V(66, 4), sq=.92, cb=4., cx=3.)
    add('dash', .9, I, I, [(.2, low), (.3, dict(low, py=-10.4, pz=5.)), (.36, go_, 'hit'), (.54, dict(go_, pz=-7.)), (.66, dict(py=-8.6, pz=-1., hl=20., cl=14., cy=10., nd=-10., sq=1., la=V(-4.6, 2.75, -8.4), lo=V(0, 6), ra=V(5.2, 3., 8.2), ro=V(16, 28), rh=V(6., 24.5, -15.), cb=-1., gl=12.), 'hit')], fx=[wind(.33, .37, .5, .62, .5, .75, 900., 4., .8), dust(.35, 0, 8, 1.5, .4)])
    # ---- 消える・現れる・背後からの突き
    gone = dict(sc=0., sq=1.5, pv=28., wy=-150., hl=30., cl=40., nd=30., cy=0., hy=0., rh=V(6., 24., -8.), baz=0., bel=70., lh=V(-4., 24., -8.), lf=V(.7, .3, -.6), lc=.7, ra=V(3.4, 9., 2.), la=V(-3.4, 10., 0.), ro=V(40, 0), lo=V(40, 0), cs=.4, gl=40.)
    add('vanish', .4, dict(I, pv=28.), gone, [(.1, dict(py=-5., cl=16., nd=10., gl=30., sc=1.04, sq=.92, wy=0., cs=1.2)), (.36, dict(sc=0.)), (.4, dict(sc=0.))], fx=[rift(.02, .14, .28, .4, .8), wind(.0, .1, .3, .4, 1.2, .3, -700., 0., 1.2)])
    out = dict(sc=0., sq=1.4, pv=28., wy=90., hl=24., cl=26., nd=16., cy=0., rh=V(6., 25., -7.), baz=10., bel=50., lh=V(-5., 24., -7.), cs=.5, gl=30.)
    add('appear', .3, out, dict(I, pv=28.), [(.03, dict(sc=.02)), (.17, dict(sc=1.05, sq=1.12, wy=-6., gl=22., cs=1.2), 'hit'), (.22, dict(py=-4., sq=.95, wy=0.))], fx=[rift(0., .07, .14, .27, .8), wind(.04, .12, .2, .3, .5, 1.5, 600., 0., 1.)])
    bk = {**low, 'sc': 0., 'sq': 1.4, 'pv': 28., 'wy': 0., 'gl': 30.}
    add('backstab', .9, bk, dict(I, pv=28.), [(.06, dict(sc=.02)), (.22, dict(sc=1., sq=1.), 'hit'), (.4, dict(low, py=-10.4, pz=5., gl=6.)), (.5, {**go_, 'pz': -5., 'la': V(-4., 2.75, -11.6), 'lo': V(0, 2), 'ra': V(4.6, 3.6, 10.6), 'ro': V(34, 16), 'hl': 30., 'cl': 14., 'nd': -22., 'sq': 1., 'rh': V(3.6, 28.6, -22.), 'bel': 4., 'gl': 32.}, 'hit'), (.64, dict(rh=V(3.8, 28., -21.), gl=18., cb=0.))], fx=[rift(0., .1, .26, .42, .85, 5.), wind(.47, .5, .56, .68, .3, .8, 900., 4., .6)])
    # ---- 分身: 腕を交差して、開く
    cross = dict(py=-7., pz=1., hl=14., hy=0., cl=22., cy=0., nd=16., ny=0., gl=-8., rh=V(-4.6, 30., -10.5), rp=V(1, -.6, .1), baz=-52., bel=62., bro=20., lh=V(4.8, 27.6, -9.), lp=V(-1, -.6, .1), lf=V(.6, .75, -.2), ln=V(.1, .1, -1), lc=.5, ra=V(5.2, 2.75, 2.), la=V(-5.2, 2.75, 1.), ro=V(0, 24), lo=V(0, 24), rk=V(.6, 0, -1), lk=V(-.6, 0, -1), cs=.8, sq=.96); openp = dict(py=-3., pz=-1., hl=-2., cl=-14., nd=-12., gl=36., rh=V(18.4, 33.5, -1.), rp=V(.4, -1, .6), baz=84., bel=14., bro=0., lh=V(-18.2, 33.5, -1.5), lp=V(-.4, -1, .6), lf=V(-.95, .25, -.2), ln=V(-.2, 0, 1), lc=.05, ls=13., pe=66., cs=1.35, cx=7., sq=1.05, ra=V(6.4, 2.75, 2.), la=V(-6.4, 2.75, 1.))
    add('split', 1.4, I, I, [(.3, cross), (.56, dict(cross, py=-8.4, cl=26., cx=-1., co=-20.)), (.7, openp, 'hit'), (.92, dict(openp, py=-3.6, cl=-11., sq=1., gl=24., cs=1.2, cx=4., co=30.))], fx=[orb(.3, .5, .62, .72, 1.1), wind(.62, .7, .85, 1.1, .4, 1.7, 500., 4., 1.4), rift(.6, .7, .76, .95, .9, 3.)])
    # ---- 返しの構えと、返しの一閃
    G_ = dict(py=-4.4, pz=1.4, hl=5., hy=-6., cl=5., cy=-2., nd=6., ny=2., gl=0., rh=V(3.4, 24.5, -11.), rp=V(1, -.5, .2), baz=0., bel=90., bro=0., lh=V(-5.2, 32.5, -10.5), lp=V(-1, -.7, .1), lf=V(.18, .98, -.05), ln=V(-.1, 0, 1), lc=.04, ls=9., lt=0., ra=V(5.6, 2.75, 5.), la=V(-4.8, 2.75, -4.6), ro=V(0, 34), lo=V(0, 6))
    add('counter', 2.2, I, I, [(.18, dict(G_, py=-5.2)), (.24, dict(G_, pe=0.), 'hit'), (.3, dict(pe=70.)), (1.8, dict(G_, pe=70.)), (1.9, dict(pe=0.))], fx=[orb(.26, .3, .36, .5, .7, V(-5., 1., -7.5))])
    ks = [(.09, dict(pe=0., py=-8., hl=12., hy=-34., cl=14., cy=-34., ny=42., gl=20., rh=V(13., 26., 5.), baz=146., bel=2., bro=90., lh=V(-6., 27., -11.), lf=V(.5, .1, -.9), lc=.2, ra=V(5.4, 2.75, 7.), la=V(-4.4, 2.75, -7.))), (.2, dict(py=-9., pz=-7., hl=20., hy=8., cl=16., cy=14., nd=-10., ny=-6., gl=38., rh=V(6., 28.6, -21.), baz=8., bel=0., bro=90., lh=V(-15., 27., 7.), lf=V(-.8, 0, .5), la=V(-4., 2.75, -15.6), lo=V(0, 2), ra=V(5., 4., 8.), ro=V(40, 20), cx=6.), 'lin'), (.27, dict(hy=16., cy=40., ny=-32., rh=V(-6.6, 28., -17.), baz=-108., bel=4., cx=5.), 'hit'), (.45, dict(cy=42., baz=-114., gl=20.))]
    add('counter_hit', .8, {**G_, 'pe': 70.}, I, ks, fx=[arc(.2, .06, .24, 1.12), wind(.17, .22, .32, .5, .6, 1.8, 700., 4., .8)])
    # ---- 目を向ける
    ks = [(.25, dict(py=-3.6, hy=10., cl=6., cy=24., ny=-26., lh=V(-10.5, 25., 5.), lp=V(-1, 0, 1), lf=V(-.2, .3, -.9), ln=V(-.8, .4, .2), lc=.8, rh=V(12., 22., 0.), baz=40., bel=-20.)), (.5, dict(cy=28., gl=-2., pe=0.)), (.66, dict(pe=20.)), (.7, dict(py=-5.4, pz=-2.6, hl=10., hy=-24., cl=8., cy=-22., nd=-2., ny=34., gl=26., lh=V(-10.6, 31.2, -15.2), lp=V(-1, -.7, .3), lf=V(-.1, 1, .12), ln=V(0, .1, 1), lc=.02, ls=14., lt=0., pe=72., rh=V(13., 23., 5.), baz=62., bel=-18., la=V(-4.4, 2.75, -7.4), cx=5., cs=1.15), 'hit'), (1.0, dict(pe=72., gl=20., lh=V(-10.6, 30.8, -14.8), cx=3.)), (1.12, dict(pe=0.))]
    def palm_orb(t, o, W, c):
        w = bump(.3, .62, .8, 1.02, t)
        if w > .001: R, p = W['palm_eye']; q = p + R @ V(0, 0, -5.5 - 5 * ease(.64, .74, t)); Rc, pc = W['chest']; o['fx_charge'] = (Rc.T @ R @ rz(300 * t), Rc.T @ (q - pc) - c.a.off['fx_charge'], ONE * w * (.3 + .55 * bump(.64, .72, .78, .95, t)) * (1 + .15 * math.sin(40 * t)))
    add('cast', 1.4, I, I, ks, fx=[palm_orb])
    # ---- 必殺技: 浮き上がる・回る冠・爆発・落ちる
    ks = [(.4, dict(py=-9., hl=18., hy=0., cl=24., cy=0., nd=20., gl=-8., rh=V(9., 19., -6.), baz=20., bel=-14., lh=V(-9., 19., -6.), lc=.7, cs=.8, ch=-1., ra=V(4.6, 2.75, 3.), la=V(-4.4, 2.75, -2.), ry=0.)), (.62, dict(ry=0., ra=V(4.6, 2.75, 3.), la=V(-4.4, 2.75, -2.), ro=V(0, 20), lo=V(0, 14))), (1.05, dict(ry=20., cl=10., nd=6., rh=V(9., 29., -10.), baz=30., bel=40., lh=V(-9., 30., -10.), lf=V(.1, .6, -.8), lc=.5)), (1.2, dict(S, ry=24.5, cl=-15., nd=-15., gl=42., cx=9., cs=2., co=60.), 'hit'), (1.5, dict(ry=23., co=100.))]
    add('storm_rise', 1.8, I, {**S, 'co': 120.}, ks, fx=[dust(.72, 0, 0, 2.2, .7), wind(1.1, 1.2, 1.4, 1.78, .5, 2.5, 420., 22., 1.8), orb(.35, .8, 1.1, 1.25, 1.)])
    def st(t, v): q = math.pi * t; v['co'] += 0; v['ry'] += 1.1 * math.sin(q); v['cl'] += 1.6 * math.sin(q - .8); v['nd'] += 1.2 * math.sin(q - .6); v['rh'] = v['rh'] + V(0, .9 * math.sin(q - .7), .6 * math.cos(q)); v['lh'] = v['lh'] + V(0, .9 * math.sin(q - .9), .6 * math.cos(q)); v['bel'] += 3 * math.sin(q - .6); v['ra'] = v['ra'] + V(0, .5 * math.sin(q - 1.2), .5 * math.sin(q)); v['la'] = v['la'] + V(0, .5 * math.sin(q - 1.5), -.5 * math.sin(q)); v['cs'] += .06 * math.sin(2 * q); v['cx'] += 1. * math.sin(q); v['gl'] += 2 * math.sin(3 * q)
    add('storm_idle', 2., {**S, 'co': 120.}, {**S, 'co': 480.}, [(1., dict(co=300.), 'lin')], loop=True, wob=st)
    curl = dict(ry=22., hl=34., cl=44., nd=36., gl=-8., pe=0., rh=V(-1.5, 27., -10.5), rp=V(1, -.4, 0), baz=-30., bel=66., bro=10., lh=V(1.5, 25., -10.), lp=V(-1, -.4, 0), lf=V(1, .1, -.1), ln=V(0, 0, -1), lc=.9, ra=V(3., 14.5, 1.5), la=V(-3., 15.5, .5), ro=V(40, 0), lo=V(40, 0), rk=V(.3, .9, -1), lk=V(-.3, .9, -1), cs=.7, cx=-1.5)
    ks = [(.7, dict(curl, co=300.)), (1.6, dict(curl, sc=.94, ry=23.)), (2.04, dict(curl, sc=.82, cs=.55, co=560., ry=23.)), (2.2, dict(S, ry=26., sc=1.12, cl=-24., hl=-10., nd=-26., gl=54., rh=V(20., 38.5, 1.), lh=V(-20., 39., 1.), bel=18., cs=2.3, cx=16., co=620., ra=V(5.6, 1.6, 4.), la=V(-5.4, 2.4, 3.)), 'hit'), (2.45, dict(S, ry=25., sc=1.02, cl=-14., gl=40., cs=2., cx=10., co=690.))]
    add('storm_burst', 3., {**S, 'co': 120., 'sc': 1.}, {**S, 'co': 840.}, ks, wob=lambda t, v: v.update(cr=v['cr'] + 2.4 * bump(.8, 1.9, 2.1, 2.2, t) * math.sin(52 * t), ry=v['ry'] + .7 * bump(.8, 1.9, 2.1, 2.2, t) * math.sin(61 * t)), fx=[orb(.4, 1.9, 2.12, 2.22, 3.6, V(0, -3, -4)), wind(.5, .9, 1.9, 2.16, 2.1, .5, -520., 22., 1.6), leak(1.2, 1.7, 2.1, 2.24), ])
    C[-1].fx.append(wind(2.16, 2.22, 2.4, 2.75, .5, 3., 380., 26., 2.)); C[-1].run()
    ks = [(.2, dict(ry=25., cl=6., nd=22., gl=-8., pe=0., cs=1.4, rh=V(15., 32., -4.), bel=-20., baz=60., lh=V(-15., 31., -4.), lc=.4)), (.7, dict(ry=4., cs=1., cl=14., hl=8., ra=V(4.6, 5., 5.), la=V(-4.6, 5., -3.), ro=V(20, 10), lo=V(10, 8), rh=V(8., 34., -9.), baz=-6., bel=-46., bf=0.)), (.75, dict(bf=1.)), (.8, {**T, 'ry': 0., 'py': -12.6, 'cl': 27., 'nd': 26., 'cs': 1., 'rh': V(5.6, 29., -10.8), 'sq': .94}, 'hit'), (.95, dict(sq=1., py=-11., cl=18., nd=14.))]
    add('storm_end', 1.2, {**S, 'co': 120.}, {**T, 'co': 366.}, ks, fx=[dust(.8, 0, 0, 2., .4)])
    def pant(t, v): breath(2., 2.2)(t, v); q = math.pi * t; v['ch'] += -.5 * math.sin(q); v['nr'] += 2 * math.sin(q - 1); v['rh'] = v['rh'] + V(0, .35 * math.sin(q), 0); v['lh'] = v['lh'] + V(0, .5 * math.sin(q - .4), 0); v['gl'] += 2 * math.sin(q - .4); v['co'] += 3 * math.sin(q - .5)
    add('tired', 2., T, T, loop=True, wob=pant)
    add('hurt', .3, I, I, [(.06, dict(py=-3.4, pz=3., hl=-4., cl=-8., cy=10., cr=-8., nd=-10., ny=14., nr=-9., gl=-9., rh=V(12.4, 23., 0.), lh=V(-11.5, 25., 0.), lc=.6, cx=3.), 'hit')])
    # ---- 倒れる
    D1 = dict(py=-3., pz=2., hl=-4., hy=-8., cl=-12., cy=0., nd=-20., ny=0., gl=20., rh=V(12., 23., -2.), rg=1., baz=50., bel=-20., lh=V(-8., 31., -5.5), lf=V(.9, .2, -.4), ln=V(-.3, .3, -1), lc=.5); kn = dict(py=-10.8, pz=2., hl=2., hy=0., cl=8., cy=0., nd=8., ny=0., gl=12., ra=V(3.6, 5.8, 9.5), la=V(-3.6, 5.8, 9.), ro=V(56, 4), lo=V(56, 4), rk=V(.3, -.8, -1), lk=V(-.3, -.8, -1), rh=V(9.6, 14.5, -3.), rp=V(1, .3, .7), lh=V(-9.6, 14.5, -3.), lf=V(-.1, -.9, -.4), ln=V(-.9, .1, -.4), lc=.25)
    up_ = dict(py=-10., hl=-6., cl=-18., nd=-30., gl=30., rh=V(13.4, 18., 3.), lh=V(-13.4, 18., 3.), lf=V(-.5, -.7, .3), ln=V(-.7, .4, -.6), lc=.05, ls=12.)
    ks = [(.12, D1, 'hit'), (.6, dict(D1, py=-4.4, cl=-4., nd=-6., cr=5.)), (.8, dict(rg=1.)), (.95, dict(rg=0., rh=V(12., 21., -4.))), (1.25, dict(kn, py=-11.4), 'hit'), (1.7, dict(kn, cl=12., nd=14., gl=8.)), (2.6, up_), (3.9, dict(up_, cl=-21., nd=-34., gl=2., cx=8.)), (4.3, dict(up_, cl=-22., nd=-35., gl=-9., cx=12., sc=1.)), (4.44, dict(sc=1.06)), (4.6, dict(sc=0., cs=.5))]
    MID = A.mid; PZ = sorted(MID); swd = {}
    def drop(t, o, W, c):
        """落とした剣: 手を離れて床に倒れる"""
        t0 = .88
        if t <= t0: return
        if 'p' not in swd: swd['R'], swd['p'] = c.at(t0)['blade']; d = -swd['R'][:, 2]; h = unit(V(d[0], 0, d[2])); swd['E'] = np.stack([V(0, -1, 0), unit(np.cross(-h, V(0, -1, 0))), -h], 1)
        u = min(1, (t - t0) / .34); y = 1.1 + (swd['p'][1] - 1.1) * (1 - u * u); bnc = 1.5 * math.sin(math.pi * min(1, max(0, (t - t0 - .34) / .2))); R = frac(swd['E'] @ swd['R'].T, min(1, u ** 1.4)) @ swd['R']; p = V(swd['p'][0], y + bnc, swd['p'][2]); R = R if u >= 1 else R; PR, pt = W['right_hand']; k = 1 - ease(4.3, 4.6, t); o['blade'] = (PR.T @ R, PR.T @ (p - pt) - c.a.off['blade'], ONE * k)
    def shatter(t, o, W, c):
        """外殻が砕けて舞い、体の中心へ消える"""
        cen = W['chest'][1] + V(0, 2, 0)
        for i, b in enumerate(PZ):
            t0 = 2.5 + 1.5 * ((i * .618) % 1); u = max(0, t - t0)
            if u <= 0: continue
            R, p = W[b]; q = p + R @ MID[b]; d = unit(q - cen + V(.02, .01, .01)); k = 1 - math.exp(-1.7 * u); a = 1 - ease(4.2, 4.6, t); s = max(0., 1 - .5 * k) * a; w = q + d * (5 + 3 * (i % 3)) * k + V(0, 5 * u, 0); Rn = around(unit(np.cross(d, V(.3, 1, .2 * (i % 3)))), 1.6 * u) @ R; PR, pt = W[c.a.B[b]['parent']]; o[b] = (PR.T @ Rn, PR.T @ (w - Rn @ MID[b] * s - pt) - c.a.off[b], ONE * s)
    def end(t, o, W, c):
        if t >= 4.6: o['root'] = (o['root'][0], o['root'][1], ONE * 0.)
    add('death', 6., I, {**kn, **up_, 'gl': -9., 'cl': -22., 'nd': -35., 'cx': 12., 'sc': 0., 'cs': .5, 'rg': 0., 'pv': 16.}, [(.05, dict(pv=16.))] + ks, wob=lambda t, v: v.update(cr=v['cr'] + 1.6 * bump(2.7, 4., 4.4, 4.6, t) * math.sin(47 * t), px=v['px'] + .25 * bump(2.7, 4., 4.4, 4.6, t) * math.sin(61 * t)), fx=[drop, shatter, leak(1.9, 3.2, 4.4, 4.58, 1.2), dust(1.25, 0, 3, 1.6, .5), orb(3.4, 4.3, 4.5, 4.6, 2.2), wind(4.4, 4.5, 4.52, 4.6, .4, 1.4, 500., -6., 1.), end])
    return C
SAME = 'emerge:1=idle:0 idle:0=idle:1 run:0=run:1 slash:0=idle:0 slash:1=idle:0 delay_slash:0=idle:0 delay_slash:1=idle:0 combo:0=idle:0 combo:1=idle:0 dash:0=idle:0 dash:1=idle:0 vanish:0=idle:0 appear:1=idle:0 backstab:1=idle:0 split:0=idle:0 split:1=idle:0 counter:0=idle:0 counter:1=idle:0 counter_hit:1=idle:0 cast:0=idle:0 cast:1=idle:0 storm_rise:0=idle:0 storm_rise:1=storm_idle:0 storm_idle:0=storm_idle:1 storm_burst:0=storm_idle:0 storm_burst:1=storm_idle:0 storm_end:0=storm_idle:0 storm_end:1=tired:0 tired:0=tired:1 hurt:0=idle:0 hurt:1=idle:0 death:0=idle:0'
def king(M):
    A = King(M); A.mid = {b: np.mean([(np.array(c['a']) + c['z']) / 2 for c in M.cubes if c['bone'] == b], 0) - M.bones[b]['origin'] for b in M.bones if b.startswith('shell_') and any(c['bone'] == b for c in M.cubes)}; C = clips(A); names = {c.name for c in C}
    a, b = ({c.name: c for c in C}[n] for n in ('slash', 'delay_slash')); d = max(np.abs(a.W[i][n][k] - b.W[i][n][k]).max() for i in range(19) for n in a.W[i] for k in (0, 1) if not n.startswith('fx_')); print('slash と delay_slash の 0.30 までの差', round(float(d), 5))
    g = {c.name: c for c in C}; d = max(np.abs(g['counter'].W[i][n][k] - g['counter_hit'].W[0][n][k]).max() for i in range(19, 108) for n in A.B for k in (0, 1) if not n.startswith(('fx_', 'veil', 'chain'))); print('counter の構えと counter_hit の始めの差', round(float(d), 5)); same = [(p.split(':')[0], int(p[-1]), q.split(':')[0], int(q[-1])) for p, q in (x.split('=') for x in SAME.split())]; make_ = rig.make; return make_(A, C, tol=(1., .06, .02), same=same)
