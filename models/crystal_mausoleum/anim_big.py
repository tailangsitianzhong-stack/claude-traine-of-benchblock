"""守護者とボスのアニメーション。"""
from motion import *

def rise(M, b, K, at, on, off, t, over=.18, xz=None):
    """床から突き出す結晶: on で一気に伸び、off で沈む。at: 出る場所"""
    o = np.array(M.bones[b]['origin']); up = ease(on, on + .09, t); g = up * (1 + over * math.sin(math.pi * ease(on + .05, on + .3, t)) * (1 - ease(on + .05, on + .3, t))) * (1 - ease(off, off + .3, t)); s = K * max(0, g)
    return (I3, np.array(at, float) - o, np.array([K * (xz or 1) if s > 1e-3 else 0, s, K * (xz or 1) if s > 1e-3 else 0]))

def seraph(M):
    A = Actor(M, weapons=dict(greatsword=('right_arm', (0, 1, 0), (1, 0, 0))), hang=dict(robe_front=('front', .55), robe_back=('back', .55), robe_right=('side', .55), robe_left=('side', .55)))
    r, l, sw = A.rest('right_arm'), A.rest('left_arm'), A.rest('greatsword'); out = []; aim = lambda d, e: A.aim('greatsword', d, e); HALO = rot(M.bones['halo']['rot'])
    def deco(flap, sweep, late=.12, halo=lambda t: (0, 0), motes=lambda t: (0, 0, 1), L=1, loop=False, fx=None):
        """flap: 翼の上下 (上が +) sweep: 前後 (前が +)。下の翼は少し遅れる"""
        def f(t, o, v):
            q = (t - late) % L if loop else max(0, t - late)
            for s, n in ((1, 'right'), (-1, 'left')):
                a, b = num(flap(t)), num(sweep(t)); c, d = num(flap(q)), num(sweep(q)); o[f'wing_{n}'] = (ry(s * (24 + b)) @ rz(s * a), None, None); o[f'pinion_{n}'] = (ry(s * (16 + d * .8)) @ rz(s * c * .8), None, None)
            y, sp = halo(t); o['halo'] = (HALO @ ry(sp), (0, y, 0), None); h, sp, k = motes(t); o['motes'] = (ry(sp), (0, h, 0), np.ones(3) * k)
            if fx: fx(t, o)
        return f
    L = 2.4; w = lambda *a, **k: wave(L, *a, **k)
    out.append(Clip(A, 'idle', L, True, floor=False, y=w(1.1, ph=.3, c=1), lean=w(1, c=1), hd=w(1.8, ph=-.8), hy=w(2.5, ph=.6), more=deco(w(6, ph=-.4), w(4, ph=.8), .25, lambda t: (w(.6, ph=-1)(t), w(14, ph=.4)(t)), lambda t: (w(.9, ph=1.4)(t), w(16)(t), 1), L, True),
        mats=dict(right_arm=lambda t: rx(w(2, ph=-.7)(t)) @ r, left_arm=lambda t: rz(-w(2, ph=-.7, c=1)(t)) @ rx(w(2.5, ph=-.4)(t)) @ l)))
    L2 = 1.2; s = lambda *a, **k: wave(L2, *a, **k)
    out.append(Clip(A, 'move', L2, True, floor=False, wind=lambda t: 13, y=s(1.4, ph=2.2, c=2), lean=s(1.5, ph=.5, c=13), hd=s(1.2, ph=1, c=-9), roll=s(1.2, ph=0), more=deco(s(17, ph=0, c=3), s(7, ph=-1.4, c=-6), .13, lambda t: (s(.5, ph=1)(t), s(10)(t)), lambda t: (s(1, ph=1)(t), s(14)(t), 1), L2, True),
        mats=dict(right_arm=lambda t: rx(s(4, ph=1, c=4)(t)) @ r, greatsword=lambda t: rx(s(4, ph=.4, c=12)(t)) @ sw, left_arm=lambda t: rx(s(4, ph=1, c=8)(t)) @ rz(2) @ l)))
    # ---- なぎ払い: 右後ろへ引き、正面を通して左へ (当たりは 0.40 秒ごろ)
    out.append(Clip(A, 'slash', .9, floor=False, y=T((0, 0), (.28, 2.5), (.42, 0), (.6, .4), (.9, 0)), z=T((0, 0), (.3, 3), (.46, -9), (.6, -9), (.9, 0)), yaw=T((0, 0), (.26, -40), (.32, -43), (.48, 36, 'hit'), (.6, 40), (.9, 0)), lean=T((0, 0), (.3, -5), (.44, 13), (.6, 10), (.9, 0)), roll=T((0, 0), (.3, 5), (.46, -6), (.9, 0)),
        hy=T((0, 0), (.3, 34), (.46, -24), (.6, -26), (.9, 0)), hd=T((0, 0), (.3, 2), (.46, -6), (.9, 0)),
        more=deco(T((0, 0), (.28, 20), (.46, -16), (.62, -8), (.9, 0)), T((0, 0), (.28, -14), (.46, 1), (.9, 0)), .05, lambda t: (0, 0), lambda t: (0, 90 * ease(.2, .8, t) * (1 if t < .85 else 1) - 90 * ease(.2, .8, t), 1)),
        mats=dict(right_arm=QT((0, r), (.14, A.arm('right', (.85, -.35, -.3))), (.28, A.arm('right', (.85, .05, .3))), (.33, A.arm('right', (.85, .05, .3))), (.4, A.arm('right', (.15, -.1, -1)), 'lin'), (.47, A.arm('right', (-.55, -.25, -.8)), 'hit'), (.6, A.arm('right', (-.6, -.35, -.7))), (.9, r)),
                  greatsword=QT((0, sw), (.14, aim((.9, .05, -.4), (-.35, -.3, -.8))), (.28, aim((.72, .3, .62), (.6, 0, -.75))), (.33, aim((.72, .3, .62), (.6, 0, -.75))), (.4, aim((.1, -.02, -1), (-1, -.1, -.1)), 'lin'), (.47, aim((-.85, -.2, -.5), (-.5, 0, .85)), 'hit'), (.6, aim((-.9, -.22, -.35), (-.35, 0, .9))), (.75, aim((-.1, -.3, -1), (-1, -.1, .1))), (.9, sw)),
                  left_arm=QT((0, l), (.28, A.arm('left', (.35, -.6, -.75))), (.46, A.arm('left', (.85, -.5, -.1))), (.6, A.arm('left', (.8, -.55, -.1))), (.9, l)))))
    # ---- 裁き: 舞い上がって剣を天へ (0.5 秒)、急降下して地面を突くと結晶が噴き出す (0.84 秒)
    HIT = .84; ar = lambda d: A.arm('right', d)
    def fx(t, o): o['fx_burst'] = rise(M, 'fx_burst', 5, (3, 0, -44), HIT, 1.12, t)
    out.append(Clip(A, 'judgment', 1.4, floor=False, y=T((0, 0), (.12, -1.5), (.5, 13), (.7, 14), (HIT, -1.4, 'hit'), (1.02, -1), (1.4, 0)), z=T((0, 0), (.5, 2), (.7, 3), (HIT, -8), (1.05, -8), (1.4, 0)), lean=T((0, 0), (.12, 6), (.5, -9), (.7, -11), (HIT, 30, 'hit'), (1.02, 28), (1.4, 0)), hd=T((0, 0), (.12, 6), (.5, -12), (.7, -10), (HIT, -8), (1.4, 0)),
        more=deco(T((0, 0), (.14, -20), (.34, 16), (.55, 17), (.7, 21), (HIT, -24, 'hit'), (1.05, -16), (1.4, 0)), T((0, 0), (.14, 0), (.5, -8), (.7, -12), (HIT, 0), (1.4, 0)), .05, lambda t: (3 * bump(.2, .5, .74, 1.0, t), 360 * ease(.15, 1.2, t)), lambda t: (2 * bump(.2, .55, .7, .84, t), 360 * ease(.1, 1.3, t), 1 + 1.1 * bump(.2, .5, .74, .9, t)), fx=fx),
        mats=dict(right_arm=QT((0, r), (.18, ar((.8, -.1, -.6))), (.42, ar((.3, .92, -.3))), (.7, ar((.3, .95, -.12))), (.77, ar((.1, .4, -.95)), 'lin'), (HIT, ar((-.25, -.4, -.9)), 'hit'), (1.04, ar((-.25, -.45, -.88))), (1.4, r)),
                  greatsword=QT((0, sw), (.18, aim((.6, .5, -.7), (-.5, -.4, -.7))), (.42, aim((-.05, 1, -.1), (-1, -.05, 0))), (.7, aim((-.05, .97, .25), (-1, -.05, 0))), (.77, aim((-.05, .35, -1), (-1, 0, .05)), 'lin'), (HIT, aim((.02, -.16, -.98), (-1, 0, 0)), 'hit'), (1.04, aim((.02, -.16, -.98), (-1, 0, 0))), (1.4, sw)),
                  left_arm=QT((0, l), (.45, A.arm('left', (.9, -.3, -.2))), (.7, A.arm('left', (.9, -.15, -.2))), (HIT, A.arm('left', (.85, -.45, .05))), (1.05, A.arm('left', (.8, -.5, .05))), (1.4, l)))))
    out.append(Clip(A, 'hurt', .4, floor=False, y=T((0, 0), (.1, 1.5), (.4, 0)), z=T((0, 0), (.1, 4), (.24, 3), (.4, 0)), lean=T((0, 0), (.08, -15), (.24, 4), (.4, 0)), yaw=T((0, 0), (.08, 11), (.26, -2), (.4, 0)), hd=T((0, 0), (.08, -13), (.24, 7), (.4, 0)), hy=T((0, 0), (.08, -9), (.4, 0)),
        more=deco(T((0, 0), (.1, 16), (.25, -5), (.4, 0)), T((0, 0), (.1, 1), (.4, 0)), .03, lambda t: (1.5 * bump(0, .1, .15, .4, t), 0)), mats=dict(right_arm=QT((0, r), (.09, A.arm('right', (.7, -.65, -.45))), (.4, r)), left_arm=QT((0, l), (.09, A.arm('left', (.75, -.55, -.5))), (.4, l)))))
    return make(M, out, tol=(1.5, .15, .03))

# ================================================================ ボス
BD = dict(px=0, py=0, pz=0, bl=.3, fxr=0, fxl=0, tr=0, tl=0, sr=0, sl=0, wl=0, wf=0, hw=0, hip=.45, cr=1, ht=1)
class Lord:
    """2関節の腕と脚を逆算で解く。手の位置は胸基準 (静止時の座標からのずれではなく絶対値)、hw=1 で世界基準。wl=1 で左手が斧の柄 (右手から LX) を握る"""
    LX = -14
    def __init__(self, M):
        self.M = M; self.A = A = Actor(M, base='chest', weapons=dict(axe=('right_forearm', (1, 0, 0), (0, -1, 0))), hang=dict(cloth_front=('front', .5), cloth_back=('back', .5), cloth_right=('side', .5), cloth_left=('side', .5)))
        W = A.W0; self.cp = np.array(M.bones['chest']['origin'], float); self.bp = np.array(M.bones['body']['origin'], float); H = np.array(M.bones['axe']['origin'], float); self.arm = {}; self.leg = {}; self.short = 0
        for s, n in ((1, 'right'), (-1, 'left')):
            q = A.two[n]; f0 = W[f'{n}_forearm'][0]; hand = q['el'] + f0 @ (H * [s, 1, 1] - M.bones[f'{n}_forearm']['origin']); u = unit(hand - q['sh'])
            self.arm[n] = dict(q, hand=hand, L1=np.linalg.norm(q['el'] - q['sh']), L2=np.linalg.norm(hand - q['el']), a0=unit(q['el'] - q['sh']), f0=unit(hand - q['el']), pole=unit((q['el'] - q['sh']) - u * ((q['el'] - q['sh']) @ u)))
            hip, kn, an = W[f'{n}_leg'][1], W[f'{n}_shin'][1], W[f'{n}_foot'][1]
            self.leg[n] = dict(hip=hip, L1=np.linalg.norm(kn - hip), L2=np.linalg.norm(an - kn), an=an, S0=W[f'{n}_shin'][0], T0=W[f'{n}_leg'][0], d0=unit(kn - hip), e0=unit(an - kn), s=s, D=np.linalg.norm(an - hip), pole=unit((kn - hip) - unit(an - hip) * ((kn - hip) @ unit(an - hip))))
        self.AX = A.rest('axe')
    def clip(self, name, L, loop=False, axe=None, rh=None, lh=None, rp=None, lp=None, more=None, **k):
        c = Clip.__new__(Clip); self.cur = c; R, Q = self.arm['right'], self.arm['left']
        for f, d in BD.items(): BASE.setdefault(f, d)
        c.hands = (axe or (lambda t: self.AX), rh or (lambda t: R['hand']), lh or (lambda t: Q['hand']), rp or (lambda t: R['pole']), lp or (lambda t: Q['pole'])); Clip.__init__(c, self.A, name, L, loop, more=more, solver=self.solve, **k); return c
    def solve(self, c, t, v, out):
        a, b = v['bl'], 1 - v['bl']; pos = np.array([v['px'], v['py'], v['pz']])
        B = ry(v['yaw'] * a) @ rx(-v['lean'] * a) @ rz(v['roll'] * a); Rc = ry(v['yaw']) @ rx(-v['lean']) @ rz(v['roll']); O = self.bp + pos; Oc = O + B @ (self.cp - self.bp); w = lambda p: Oc + Rc @ (np.asarray(p, float) - self.cp)
        out['body'] = (B, pos, None); out['chest'] = (B.T @ Rc, None, None); out['crown'] = (I3, None, np.ones(3) * v['cr']); out['heart'] = (I3, None, np.ones(3) * v['ht'])
        axe, rh, lh, rp, lp = [f(t) for f in c.hands]; X = Rc @ axe * (1 - v['wf']) + axe * v['wf']; u_, _, vt = np.linalg.svd(X); X = u_ @ vt; hands = {}
        g = w(rh) * (1 - v['hw']) + np.asarray(rh) * v['hw']; hands['right'] = g; free = w(lh); hands['left'] = free * (1 - v['wl']) + (g + X @ np.array([self.LX, 0, 0])) * v['wl']; self.dbg = dict(hand=g, X=X)
        for n, q in self.arm.items():
            sh = w(q['sh']); P = Rc @ np.asarray(rp if n == 'right' else lp, float); el, short = ik(sh, hands[n], q['L1'], q['L2'], P)
            if short > self.short: self.short = short; self.at = (c.name, round(t, 2), n)
            Aa = turn(q['a0'], Rc.T @ unit(el - sh)) @ q['A0']; Fa = turn(q['f0'], Rc.T @ unit(hands[n] - el)) @ q['F0']
            out[f'{n}_arm'] = (Aa, None, None); out[f'{n}_forearm'] = (Aa.T @ Fa, None, None)
            if n == 'right': out['axe'] = ((Rc @ Fa).T @ X, None, None)
        hp = ry(v['yaw'] * a * v['hip']); th = {}
        for n, q in self.leg.items():
            k = n[0]; hip = hp @ (q['hip'] * [1, 0, 1]) + [0, q['hip'][1], 0] + pos; tip = v['t' + k]; Ft = ry(v['fx' + k]) @ rx(-tip)
            an = q['an'] + [v['s' + k], v['l' + k] + (13 if tip > 0 else -10) * math.sin(math.radians(tip)) * .85, v['f' + k]]
            m = min(1, abs(q['D'] - np.linalg.norm(an - hip)) / 1.5); kn, short = ik(hip, an, q['L1'], q['L2'], hp @ (q['pole'] * (1 - m) + np.array([.35 * q['s'], 0, -1.]) * m))
            if short > self.short: self.short = short; self.at = (c.name, round(t, 2), n + '_leg')
            Tm = turn(q['d0'], unit(kn - hip)) @ q['T0']; Sm = turn(q['e0'], unit(an - kn)) @ q['S0']; d = unit(kn - hip); r0 = q['d0']; th[n] = math.degrees(math.atan2(-d[2], -d[1]) - math.atan2(-r0[2], -r0[1]))
            out[f'{n}_leg'] = (Tm, hip - q['hip'], None); out[f'{n}_shin'] = (Tm.T @ Sm, None, None); out[f'{n}_foot'] = (Sm.T @ Ft, None, None)
        c.th = th

def boss(M):
    B = Lord(M); A = B.A; R, Q = B.arm['right'], B.arm['left']; RH, LH = R['hand'], Q['hand']; ax0 = B.AX; aim = lambda h, e: A.aim('axe', h, e); out = []; print('静止時の手', RH.round(1), LH.round(1))
    L0 = 3.0; w = lambda *a, **k: wave(L0, *a, **k); beat = lambda t, L: 1 + .05 * math.sin(2 * math.pi * 2 * t / L)
    out.append(B.clip('idle', L0, True, py=w(.5, ph=1.2, c=-.6), lean=w(1.2, ph=.3, c=.6), hd=w(1.6, ph=-.6), hy=w(3, ph=.8), ht=lambda t: beat(t, L0), cr=lambda t: 1, rh=lambda t: RH + [0, w(.7, ph=-.3)(t), 0], lh=lambda t: LH + [w(-.6, ph=-.4)(t), w(.7, ph=-.4)(t), 0], axe=lambda t: rx(w(1, ph=-.5)(t)) @ ax0))
    # ---- 移動: 一歩ごとに沈み込む重い歩き
    L = 1.6; s = lambda *a, **k: wave(L, *a, **k)
    def tip(ph): return lambda t: (lambda u: 20 * ease(.48, .62, u) * (1 - ease(.64, .86, u)) - 9 * ease(.84, .95, u) + 9 * (-1 if u < .06 else 0) * (1 - ease(0, .06, u)))((t / L + ph) % 1)
    out.append(B.clip('move', L, True, px=s(2.2, 1, 0), py=s(1.2, 2, .5, -3.2), lean=s(1.5, 2, 1, 8), yaw=s(9, 1, 1.35), roll=s(-3, 1, 0), hd=s(1.4, 2, 2, -4), hy=s(-7, 1, 1.35), fr=swing(0, 12, L, .58), fl=swing(.5, 12, L, .58), lr=lift(0, 6, L, .58), ll=lift(.5, 6, L, .58), tr=tip(0), tl=tip(.5), wind=lambda t: 5, ht=lambda t: beat(t, L),
        rh=lambda t: RH + [4, 5.5 + s(1, 2)(t), s(5, 1, 1.35 + math.pi, -4)(t)], lh=lambda t: LH + [-3, 4 + s(1, 2)(t), s(9, 1, 1.35, -4)(t)], axe=lambda t: rx(s(3, 1, 1.2, 10)(t)) @ ry(s(4, 1, 1.35, 20)(t)) @ ax0))
    # ---- なぎ払い: 斧を右後ろへ溜め、腰の高さで左まで振り抜く (当たりは 0.80 秒ごろ)
    rh = T((0, RH), (.2, (30, 36, -14)), (.5, (36, 46, 8)), (.66, (36, 47, 10)), (.8, (19, 47, -31), 'lin'), (.92, (4, 48, -31), 'hit'), (1.12, (3, 48, -31)), (1.45, (17, 42, -28)), (1.8, RH))
    out.append(B.clip('slash', 1.8, yaw=T((0, 0), (.5, -44), (.66, -50), (.8, 4, 'lin'), (.94, 42, 'hit'), (1.14, 45), (1.6, 2), (1.8, 0)), lean=T((0, 0), (.5, -4), (.66, -6), (.82, 15), (1.0, 11), (1.5, 4), (1.8, 0)), roll=T((0, 0), (.6, 5), (.84, -5), (1.2, -2), (1.8, 0)),
        px=T((0, 0), (.55, 4), (.66, 4), (.86, -2), (1.15, -2), (1.8, 0)), py=T((0, 0), (.5, -4), (.66, -5), (.86, -7), (1.1, -6), (1.8, 0)), pz=T((0, 0), (.55, 5), (.66, 5), (.86, -7), (1.15, -7), (1.6, 0), (1.8, 0)), hy=T((0, 0), (.5, 34), (.66, 38), (.86, -14), (1.1, -28), (1.8, 0)), hd=T((0, 0), (.6, 3), (.86, -7), (1.8, 0)),
        fr=T((0, 0), (.18, 0), (.42, 9), (1.2, 9), (1.5, 0), (1.8, 0)), lr=T((0, 0), (.18, 0), (.3, 3), (.42, 0), (1.2, 0), (1.35, 3), (1.5, 0), (1.8, 0)), sr=T((0, 0), (.18, 0), (.42, 3), (1.2, 3), (1.5, 0), (1.8, 0)), fl=T((0, 0), (.58, 0), (.78, -14), (1.4, -14), (1.68, 0), (1.8, 0)), ll=T((0, 0), (.58, 0), (.68, 4.5), (.78, 0), (1.4, 0), (1.54, 3), (1.68, 0), (1.8, 0)),
        rh=rh, axe=QT((0, ax0), (.2, aim((.85, .1, -.5), (-.1, -1, -.2))), (.5, aim((.72, .22, .66), (.62, -.3, -.7))), (.66, aim((.68, .24, .7), (.66, -.25, -.7))), (.8, aim((.18, .1, -1), (-1, -.15, -.2)), 'lin'), (.92, aim((-.9, -.02, -.42), (-.4, -.05, .9)), 'hit'), (1.12, aim((-.93, -.02, -.32), (-.32, -.05, .93))), (1.4, aim((-.1, -.05, -1), (-.8, -.6, .1))), (1.8, ax0)),
        lh=T((0, LH), (.5, (-24, 42, -26)), (.66, (-22, 44, -28)), (.86, (-38, 36, 6)), (1.12, (-38, 34, 8)), (1.8, LH)), rp=T((0, R['pole']), (.5, (.6, -.6, .5)), (.8, (1, -.2, .3)), (.95, (.8, -.4, -.4)), (1.4, (1, -.2, .3)), (1.8, R['pole']))))
    # ---- 叩きつけ: 両手で頭上へ、振り下ろすと前の地面から結晶が噴き出す (当たりは 1.00 秒)
    HIT = 1.0; ho = B.dbg = {}; r0 = RH
    def fx(t, o, v): o['fx_burst_a'] = rise(M, 'fx_burst_a', 4, (2, 0, -72), HIT, 1.62, t); o['fx_burst_b'] = rise(M, 'fx_burst_b', 4, (2, 0, -72), HIT + .1, 1.55, t)
    out.append(B.clip('slam', 2.2, more=fx, hw=T((0, 0), (.45, 0), (.9, 1), (1.4, 1), (1.9, 0), (2.2, 0)), wf=T((0, 0), (.45, 0), (.9, 1), (1.4, 1), (1.9, 0), (2.2, 0)), wl=T((0, 0), (.32, 0), (.64, 1), (1.42, 1), (1.62, 0), (2.2, 0)),
        lean=T((0, 0), (.3, 7), (.7, -9), (.86, -11), (HIT, 33, 'hit'), (1.14, 35), (1.45, 32), (2.0, 3), (2.2, 0)), py=T((0, 0), (.3, -5), (.7, -.8), (.86, -.8), (HIT, -8.5, 'hit'), (1.14, -9.2), (1.45, -8.5), (2.0, -1), (2.2, 0)), pz=T((0, 0), (.7, 4), (.86, 5), (HIT, -4), (1.45, -4), (2.0, 0), (2.2, 0)),
        hd=T((0, 0), (.3, 5), (.75, -8), (.88, -8), (HIT, -12), (1.4, -8), (2.2, 0)), fr=T((0, 0), (.5, 0), (.72, 8), (1.6, 8), (1.85, 0), (2.2, 0)), lr=T((0, 0), (.5, 0), (.61, 3), (.72, 0), (1.6, 0), (1.72, 2.5), (1.85, 0), (2.2, 0)), fl=T((0, 0), (.78, 0), (.97, -13), (1.7, -13), (1.98, 0), (2.2, 0)), ll=T((0, 0), (.78, 0), (.87, 6), (.97, 0), (1.7, 0), (1.84, 3), (1.98, 0), (2.2, 0)),
        ht=T((0, 1), (.5, 1), (.85, 1.18), (HIT + .05, 1.25), (1.6, 1), (2.2, 1)), cr=T((0, 1), (.6, 1), (.88, 1.15), (1.6, 1), (2.2, 1)),
        rh=T((0, RH), (.28, (17, 36, -30)), (.5, (12, 62, -34)), (.72, (6, 85, -20)), (.87, (6, 87, -17)), (.94, (6, 66, -40), 'lin'), (HIT, (5, 29, -41), 'hit'), (1.42, (5, 29, -41)), (1.7, (17, 44, -32)), (2.2, RH)),
        axe=QT((0, ax0), (.28, aim((.35, -.1, -.95), (0, -1, .1))), (.5, aim((.12, .65, -.75), (0, -.75, -.65))), (.72, aim((.04, .97, .2), (0, .2, -.97))), (.87, aim((.04, .94, .33), (0, .33, -.94))), (.94, aim((.02, .55, -.85), (0, -.85, -.55)), 'lin'), (HIT, aim((0, -.22, -.97), (0, -.97, .22)), 'hit'), (1.42, aim((0, -.22, -.97), (0, -.97, .22))), (1.7, aim((.35, .12, -.93), (0, -1, -.1))), (2.2, ax0)),
        lh=T((0, LH), (.3, (-28, 42, -26)), (.5, (-20, 64, -36)), (1.2, (-20, 64, -36)), (1.55, (-24, 52, -34)), (1.8, (-33, 40, -20)), (2.2, LH)), rp=T((0, R['pole']), (.7, (1, -.3, -.2)), (.9, (1, -.3, -.2)), (HIT, (1, .1, .4)), (1.5, (1, 0, .4)), (2.2, R['pole'])), lp=T((0, Q['pole']), (.7, (-1, -.3, -.2)), (.9, (-1, -.3, -.2)), (HIT, (-1, .1, .4)), (1.5, (-1, 0, .4)), (2.2, Q['pole']))))
    # ---- 召喚: 斧の石突きで地を打ち (0.62 秒)、胸と冠の結晶が膨らむと左右に結晶の柱が立つ (0.95 秒)
    def fx2(t, o, v):
        for s, n in ((1, 'r'), (-1, 'l')): o['fx_gate_' + n] = rise(M, 'fx_gate_' + n, 4, (60 * s, 0, -18), .95 + (.1 if s < 0 else 0), 1.95, t)
    g = lambda t: bump(.62, .95, 1.75, 2.1, t); pul = lambda t: g(t) * (1 + .18 * math.sin((t - .62) * 14))
    out.append(B.clip('summon', 2.4, more=fx2, hw=T((0, 0), (.4, 1), (1.9, 1), (2.25, 0), (2.4, 0)), wf=T((0, 0), (.4, 1), (1.9, 1), (2.25, 0), (2.4, 0)), lean=T((0, 0), (.42, -8), (.5, -9), (.62, 8, 'hit'), (.95, -2), (1.75, -3), (2.2, 0), (2.4, 0)), py=T((0, 0), (.42, -.6), (.5, -.6), (.62, -5.5, 'hit'), (.95, -4.5), (1.75, -4.5), (2.4, 0)), hd=T((0, 0), (.45, -4), (.62, 10), (.95, -12), (1.75, -14), (2.3, 0), (2.4, 0)), yaw=T((0, 0), (.5, -6), (.95, 0), (2.4, 0)),
        fr=T((0, 0), (.1, 0), (.3, 5), (2.0, 5), (2.2, 0), (2.4, 0)), lr=T((0, 0), (.1, 0), (.2, 2.5), (.3, 0), (2.0, 0), (2.1, 2), (2.2, 0), (2.4, 0)), ht=lambda t: 1 + .3 * pul(t), cr=lambda t: 1 + .3 * pul(t),
        rh=T((0, RH), (.16, (31, 35, -20)), (.4, (32, 43, -13)), (.5, (32, 45, -13)), (.62, (32, 25, -13), 'hit'), (1.85, (32, 25, -13)), (2.1, (32, 34, -20)), (2.4, RH)), axe=QT((0, ax0), (.2, aim((.5, .55, -.65), (.6, -.75, -.2))), (.42, aim((.04, 1, -.04), (.75, 0, -.65))), (1.8, aim((.04, 1, -.04), (.75, 0, -.65))), (2.1, aim((.5, .55, -.65), (.6, -.75, -.2))), (2.4, ax0)),
        lh=T((0, LH), (.45, (-30, 34, -14)), (.62, (-30, 32, -14)), (.95, (-48, 66, -18)), (1.75, (-49, 69, -17)), (2.15, (-34, 36, -12)), (2.4, LH)), rp=T((0, R['pole']), (.4, (1, -.2, .4)), (1.8, (1, 0, .4)), (2.4, R['pole'])), lp=T((0, Q['pole']), (.9, (-.4, -1, .1)), (1.75, (-.4, -1, .1)), (2.4, Q['pole']))))
    out.append(B.clip('hurt', .5, lean=T((0, 0), (.09, -11), (.27, 4), (.5, 0)), yaw=T((0, 0), (.09, 11), (.3, -2), (.5, 0)), roll=T((0, 0), (.09, 3), (.5, 0)), pz=T((0, 0), (.1, 3), (.28, 2), (.5, 0)), py=T((0, 0), (.1, -1.8), (.28, -2.2), (.5, 0)), hd=T((0, 0), (.09, -13), (.26, 7), (.5, 0)), hy=T((0, 0), (.09, -12), (.5, 0)), ht=T((0, 1), (.08, 1.15), (.5, 1)),
        rh=T((0, RH), (.1, RH + [3, 4, -4]), (.5, RH)), lh=T((0, LH), (.1, LH + [-5, 7, -6]), (.5, LH)), axe=QT((0, ax0), (.1, rx(8) @ ax0), (.5, ax0))))
    res = make(M, out, tol=(1.7, .3, .03), fine=(.55, .9))      # 1クラス 64KB の上限に収める
    if B.short > .2: print('   届かない', round(B.short, 2), B.at)
    return res
