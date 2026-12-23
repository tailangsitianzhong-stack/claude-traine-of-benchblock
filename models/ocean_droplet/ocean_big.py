"""守護者 (六翼の竜) とボス (海竜) のアニメーション。"""
from motion import *
from ocean_small import toward, sway, scale

def seraph(M):
    A = Actor(M); B = M.bones; out = []; b_ = ('right_arm', 'left_arm', 'right_forearm', 'left_forearm', 'spear'); r, l, rf, lf, sp = (A.rest(b) for b in b_); RA, LA, RF, LF = (toward(A, b) for b in b_[:4]); S = lambda d, e=(0, 1, 0): basis_(d, e); WING = [('wing_a', 0), ('wing_b', .07), ('wing_c', .14)]; RW = {n: rot(b['rot']) for n, b in B.items() if n.startswith('wing')}
    def basis_(y, z): y = unit(y); z = np.array(z, float); z = unit(z - y * (z @ y)); return np.stack([np.cross(y, z), y, z], 1)
    def clip(name, L, loop=False, flap=lambda t: 0, sweep=lambda t: 0, bend=lambda t: 0, amp=1, motes=lambda t: (0, 0, 1), jw=lambda t: 0, heart=lambda t: 1, fore=None, spear=None, fx=None, k=1, **kw):
        """flap: 翼の上下 (上が +) sweep: 前後 (前が +) bend: 尾の前後 (後ろが +)。fore: (右, 左) の前腕、spear: 槍の向き [胴基準]"""
        fr, fl = fore or (lambda t: rf, lambda t: lf); sq = spear or (lambda t: sp)
        def more(t, o, v):
            lag = lambda f, d: num(f((t - d) % L if loop else max(0, t - d * (1 - ease(.6 * L, .95 * L, t))))); e = 1 if loop else math.sin(math.pi * min(1, t / L)); p = 2 * math.pi * k * t / L
            for n, d in WING:
                for s, q in ((1, 'right'), (-1, 'left')): i = 'abc'.index(n[-1]); o[f'{n}_{q}'] = (ry(s * lag(sweep, d)) @ RW[f'{n}_{q}'] @ rz(s * lag(flap, d) * (1, .85, .7)[i]), None, None)
            for i, n in enumerate(('tail_a', 'tail_b', 'tail_c', 'tail_d', 'tail_fin')): o[n] = (rz(amp * e * (3, 4, 5, 6, 9)[i] * math.sin(p - .7 * i)) @ ry(amp * e * (0, 3, 5, 6, 12)[i] * math.sin(p - .7 * i + .8)) @ rx(-lag(bend, .04 * i) * (.5, .3, .2, .1, .1)[i] + (.5 * v['lean'] if i == 0 else 0)), None, None)
            for s, q in ((1, 'right'), (-1, 'left')):
                for i, n in enumerate((f'ribbon_{q}_a', f'ribbon_{q}_b', f'whisker_{q}_a')): o[n] = (ry(s * amp * e * 8 * math.sin(p - i * .9)) @ rx(amp * e * 9 * math.sin(p - i * .9 + 1) - .3 * v['hd']), None, None)
            o['neck'] = (ry(v['hy'] * .4) @ rx(-v['hd'] * .4), None, None); o['head'] = (ry(v['hy'] * .6) @ rx(-v['hd'] * .6) @ rz(v['hr']), None, None); o['jaw'] = (rx(-num(jw(t))), None, None); o['heart'] = (I3, None, scale(num(heart(t)))); y, a, g = motes(t); o['motes'] = (ry(a), (0, y, 0), scale(g))
            ra, la = o['right_arm'][0], o['left_arm'][0]; F = fr(t); o['right_forearm'] = (ra.T @ F, None, None); o['left_forearm'] = (la.T @ fl(t), None, None); o['spear'] = (F.T @ sq(t), None, None)
            if fx: fx(t, o)
        return Clip(A, name, L, loop, floor=False, more=more, **kw)
    L = 2.6; w = lambda *a, **k: wave(L, *a, **k)
    out.append(clip('idle', L, True, w(8, ph=-.4), w(4, ph=.8), w(3, ph=1), 1, lambda t: (w(1, ph=1.4)(t), w(18)(t), 1), w(2, ph=.4, c=2), w(.05, 2, c=1), (lambda t: rx(w(3, ph=-.9)(t)) @ rf, lambda t: rx(w(4, ph=-.9)(t)) @ lf), lambda t: rx(w(2, ph=-1)(t)) @ sp, y=w(1.3, ph=.3, c=1.3), lean=w(1.2, c=1), hd=w(2.4, ph=-.8), hy=w(4, ph=.6),
        mats=dict(right_arm=lambda t: rx(w(2, ph=-.7)(t)) @ r, left_arm=lambda t: rz(-w(2, ph=-.7, c=1)(t)) @ rx(w(2.5, ph=-.4)(t)) @ l)))
    L2 = 1.2; s = lambda *a, **k: wave(L2, *a, **k)
    out.append(clip('move', L2, True, s(19, ph=0, c=2), s(7, ph=-1.4, c=-7), s(5, ph=.4, c=26), 1.1, lambda t: (s(1, ph=1)(t), s(14)(t), 1), lambda t: 2, lambda t: 1, (lambda t: rx(s(5, ph=.3, c=10)(t)) @ rf, lambda t: rx(s(6, ph=.3, c=12)(t)) @ lf), lambda t: rx(s(3, ph=.2, c=14)(t)) @ sp, wind=lambda t: 13, y=s(1.6, ph=2.2, c=2.4), lean=s(1.5, ph=.5, c=14), hd=s(1.4, ph=1, c=-12), roll=s(1.4),
        mats=dict(right_arm=lambda t: rx(s(4, ph=1, c=7)(t)) @ r, left_arm=lambda t: rx(s(4, ph=1, c=9)(t)) @ l)))
    # ---- 槍突き: 右後ろへ引き絞り、羽ばたいて突っ込む (当たりは 0.42 秒)
    H, E = .42, .95; fw = (-.04, -.1, -1)
    out.append(clip('thrust', E, False, T((0, 0), (.28, 24), (H, -18, 'hit'), (.6, -10), (E, 0)), T((0, 0), (.28, -16), (H, -8), (E, 0)), T((0, 0), (.28, -8), (H + .04, 22), (.62, 16), (E, 0)), .8, lambda t: (0, 90 * bump(.15, .5, .55, .95, t), 1), T((0, 0), (.3, 4), (H, 22), (.6, 14), (E, 0)), lambda t: 1 + .15 * bump(.1, .35, .5, .8, t),
        (QT((0, rf), (.16, RF((.5, -.45, -.75))), (.27, RF((.45, -.2, -.85))), (.32, RF((.45, -.2, -.85))), (.38, RF((.15, -.12, -1)), 'lin'), (H, RF((-.1, -.05, -1)), 'hit'), (.6, RF((-.1, -.08, -1))), (E, rf)), QT((0, lf), (.28, LF((.2, -.1, -.95))), (H, LF((-.5, -.75, .3))), (.6, LF((-.48, -.78, .25))), (E, lf))),
        QT((0, sp), (.16, S((.35, -.15, -.9), (-.3, .8, -.2))), (.27, S((.1, -.04, -1), (0, 1, 0))), (.32, S((.1, -.04, -1), (0, 1, 0))), (H, S((-.24, -.1, -1), (0, 1, 0)), 'hit'), (.6, S((-.26, -.12, -1), (0, 1, 0))), (E, sp)),
        y=T((0, 0), (.28, 3), (H, .4), (.62, .6), (E, 0)), z=T((0, 0), (.3, 5), (H, -13, 'hit'), (.6, -12.5), (E, 0)), yaw=T((0, 0), (.27, -30), (.32, -32), (H, 16, 'hit'), (.6, 18), (E, 0)), lean=T((0, 0), (.3, -7), (H, 18, 'hit'), (.6, 16), (E, 0)), roll=T((0, 0), (.3, 5), (H, -5), (E, 0)), hy=T((0, 0), (.3, 28), (H, -14), (.6, -16), (E, 0)), hd=T((0, 0), (.3, 4), (H, -14), (.6, -12), (E, 0)),
        mats=dict(right_arm=QT((0, r), (.16, RA((.75, -.6, .25))), (.27, RA((.6, -.45, .75))), (.32, RA((.6, -.45, .75))), (.38, RA((.35, -.3, -.8)), 'lin'), (H, RA((.05, -.15, -1)), 'hit'), (.6, RA((.02, -.2, -1))), (E, r)), left_arm=QT((0, l), (.28, LA((-.5, -.55, -.7))), (H, LA((-.85, -.45, .35))), (.6, LA((-.82, -.5, .32))), (E, l)))))
    # ---- 大波: 舞い上がって槍を天へ (0.5 秒)、急降下して突き立てると水柱が噴き上がる (0.84 秒)
    H, E = .84, 1.5
    def fx(t, o): o['fx_burst'] = rise(M, 'fx_burst', 5, (3, 0, -44), H, 1.18, t)
    out.append(clip('tide', E, False, T((0, 0), (.14, -20), (.34, 18), (.52, 14), (.7, 24), (H, -24, 'hit'), (1.08, -14), (E, 0)), T((0, 0), (.14, 0), (.5, -10), (.7, -14), (H, 0), (E, 0)), T((0, 0), (.14, 8), (.5, -4), (.7, -14), (H + .04, 30), (1.08, 24), (E, 0)), .8, lambda t: (3 * bump(.2, .55, .7, H, t), 360 * ease(.1, 1.35, t), 1 + .5 * bump(.2, .5, .74, .95, t)), T((0, 0), (.45, 4), (.6, 24), (H, 20), (1.1, 6), (E, 0)), lambda t: 1 + .3 * bump(.3, .6, .84, 1.2, t),
        (QT((0, rf), (.18, RF((.5, -.2, -.85))), (.42, RF((-.15, 1, -.25))), (.7, RF((-.2, 1, -.05))), (.77, RF((-.05, .3, -1)), 'lin'), (H, RF((-.2, -.75, -.7)), 'hit'), (1.08, RF((-.2, -.75, -.7))), (E, rf)), QT((0, lf), (.45, LF((-.4, .5, -.7))), (.7, LF((-.35, .7, -.6))), (H, LF((-.7, -.4, -.4))), (1.08, LF((-.65, -.5, -.4))), (E, lf))),
        QT((0, sp), (.18, S((.45, .35, -.8), (-.3, .8, .2))), (.42, S((-.1, .75, -.65), (0, .6, .75))), (.7, S((-.06, .3, -1), (0, 1, .3))), (H, S((-.1, -.5, -.86), (0, .85, -.5)), 'hit'), (1.08, S((-.1, -.5, -.86), (0, .85, -.5))), (E, sp)), fx,
        y=T((0, 0), (.13, -1), (.5, 13), (.7, 14), (H, -.5, 'hit'), (1.06, -.3), (E, 0)), z=T((0, 0), (.5, 3), (.7, 4), (H, -10), (1.08, -10), (E, 0)), lean=T((0, 0), (.12, 6), (.5, -10), (.7, -12), (H, 28, 'hit'), (1.06, 26), (E, 0)), hd=T((0, 0), (.12, 6), (.5, -14), (.7, -12), (H, -8), (E, 0)),
        mats=dict(right_arm=QT((0, r), (.18, RA((.85, -.3, -.4))), (.42, RA((.7, .7, -.1))), (.7, RA((.7, .72, .05))), (.77, RA((.4, .3, -.85)), 'lin'), (H, RA((0, -.45, -.9)), 'hit'), (1.08, RA((0, -.48, -.88))), (E, r)), left_arm=QT((0, l), (.45, LA((-.9, -.1, -.3))), (.7, LA((-.92, .05, -.3))), (H, LA((-.85, -.45, .2))), (1.08, LA((-.82, -.5, .2))), (E, l)))))
    E = .4; out.append(clip('hurt', E, False, T((0, 0), (.1, 17), (.25, -5), (E, 0)), T((0, 0), (.1, 2), (E, 0)), T((0, 0), (.1, -18), (.25, 6), (E, 0)), .5, jw=T((0, 0), (.08, 20), (E, 0)), y=T((0, 0), (.1, 1.5), (E, 0)), z=T((0, 0), (.1, 4.5), (.24, 3), (E, 0)), lean=T((0, 0), (.08, -15), (.24, 4), (E, 0)), yaw=T((0, 0), (.08, 11), (.26, -2), (E, 0)), hd=T((0, 0), (.08, -16), (.24, 8), (E, 0)), hy=T((0, 0), (.08, -11), (E, 0)),
        fore=(QT((0, rf), (.09, RF((.5, -.4, -.75))), (E, rf)), QT((0, lf), (.09, LF((-.45, -.2, -.85))), (E, lf))), spear=QT((0, sp), (.09, rx(10) @ sp), (E, sp)), mats=dict(right_arm=QT((0, r), (.09, RA((.75, -.65, -.3))), (E, r)), left_arm=QT((0, l), (.09, LA((-.8, -.55, -.35))), (E, l)))))
    return make(M, out, tol=(2.4, .25, .05), fine=(.5, .8))

# ================================================================ ボス
SP = dict(px=0, pz=0, cv=0, jw=0, hrt=1, tt=0, tl_=0, spl=1, hw=0, lw=0, wf=0)
class Levi:
    """胴 body -> belly -> chest を曲げ、手首の位置から腕を逆算する。手首は胸基準 (hw / lw = 1 で世界基準)、錨の向きも胸基準 (wf = 1 で世界基準)。
    cv: 胴の S 字 (下が後ろ、上が前へ曲がって低くなる)  tt: 触手の持ち上がり  tl_: 尾の振り"""
    def __init__(self, M):
        for k, d in SP.items(): BASE.setdefault(k, d)
        self.M = M; self.A = A = Actor(M, base='chest'); W = A.W0; o = lambda b: np.array(M.bones[b]['origin'], float); self.O = {b: o(b) for b in ('body', 'belly', 'chest')}; self.short = 0; self.q = {}; self.J = rot(M.bones['jaw']['rot'])
        for n in ('right', 'left'): sh, el, wr = (W[f'{n}_{s}'][1] for s in ('arm', 'forearm', 'hand')); u = unit(wr - sh); self.q[n] = dict(sh=sh, el=el, wr=wr, L1=np.linalg.norm(el - sh), L2=np.linalg.norm(wr - el), a0=unit(el - sh), f0=unit(wr - el), A0=A.rest(f'{n}_arm'), F0=A.rest(f'{n}_forearm'), H0=A.rest(f'{n}_hand'), pole=unit((el - sh) - u * ((el - sh) @ u)))
        self.AN = A.rest('anchor')
    def clip(self, name, L, loop=False, rh=None, lh=None, ro=None, lo=None, anc=None, rp=None, lp=None, fx=None, k=1, **kw):
        """rh lh: 手首  ro lo: 手の向き (胸基準の行列)  anc: 錨  rp lp: ひじを張る向き"""
        R, Q = self.q['right'], self.q['left']; P = dict(right=(rh or (lambda t: R['wr']), ro, rp or (lambda t: R['pole'])), left=(lh or (lambda t: Q['wr']), lo, lp or (lambda t: Q['pole']))); anc = anc or (lambda t: self.AN)
        def solve(c, t, v, out):
            O, pos = self.O, np.array([v['px'], 0, v['pz']]); f = lambda a, cv: ry(v['yaw'] * a) @ rx(-v['lean'] * a - cv) @ rz(v['roll'] * a); R1, R2, R3 = f(.25, -v['cv']), f(.55, v['cv'] * .5), f(1, 0); p1 = O['body'] + pos; p2 = p1 + R1 @ (O['belly'] - O['body']); p3 = p2 + R2 @ (O['chest'] - O['belly']); w = lambda p: p3 + R3 @ (np.asarray(p, float) - O['chest'])
            out['body'] = (R1, pos, None); out['belly'] = (R1.T @ R2, None, None); out['chest'] = (R2.T @ R3, None, None); out['jaw'] = (rx(-v['jw']) @ self.J, None, None); out['heart'] = (I3, None, scale(v['hrt'])); X = anc(t); X = R3 @ X * (1 - v['wf']) + X * v['wf']; a, _, b = np.linalg.svd(X); X = a @ b
            for n, q in self.q.items():
                hf, of, pf = P[n]; g = v['hw' if n == 'right' else 'lw']; h = np.asarray(hf(t), float); h = w(h) * (1 - g) + h * g; sh = w(q['sh']); el, s = ik(sh, h, q['L1'], q['L2'], R3 @ np.asarray(pf(t), float))
                if s > self.short: self.short = s; self.at = (name, round(t, 2), n)
                Aa = turn(q['a0'], R3.T @ unit(el - sh)) @ q['A0']; Fa = turn(q['f0'], R3.T @ unit(h - el)) @ q['F0']; Ha = of(t) if of else Fa @ q['F0'].T @ q['H0']; out[f'{n}_arm'] = (Aa, None, None); out[f'{n}_forearm'] = (Aa.T @ Fa, None, None); out[f'{n}_hand'] = (Fa.T @ Ha, None, None)
                if n == 'right': out['anchor'] = ((R3 @ Ha).T @ X, None, None)
            e = 1 if loop else math.sin(math.pi * min(1, t / L)); p = 2 * math.pi * k * t / L
            for i, (n, s) in enumerate((('tent_r', 1), ('tent_l', -1), ('tent_b', 1))):
                for j in range(3): u = p - .8 * j + 2.1 * i; up = v['tt'] * (1, 1.6, 1.2)[j] + e * (1.2, 3.5, 6)[j] * (1 + math.sin(u)); out[f'{n}_{"abc"[j]}'] = (ry(s * e * (5, 7, 4)[j] * math.sin(u + 1)) @ rz(s * up), pos if j == 0 else None, None)
            for j in range(3): out[f'tail_{"abc"[j]}'] = (ry(v['tl_'] * (.5, .8, .5)[j] + e * (3, 5, 4)[j] * math.sin(p - .8 * j)) @ rz(-abs(v['tl_']) * (.12, .1, 0)[j]), pos if j == 0 else None, None)
            out['tail_fin'] = (ry(v['tl_'] * .8 + e * 9 * math.sin(p - 2.4)) @ rx(e * 6 * math.sin(p - 1.8)), None, None); out['splash'] = (ry(e * 7 * math.sin(p)), pos, np.array([1, v['spl'] * (1 + e * .12 * math.sin(2 * p)), 1])); out['drops'] = (I3, (0, e * 1.2 * math.sin(p + .7), 0), None); out['falls'] = (rx(v['lean'] * .8), None, None)
        return Clip(self.A, name, L, loop, solver=solve, more=(lambda t, o, v: fx(t, o)) if fx else None, **kw)

def boss(M):
    B = Levi(M); R, Q = B.q['right'], B.q['left']; RH, LH = R['wr'], Q['wr']; PR, PL = R['pole'], Q['pole']; AN = B.AN; RO, LO = R['H0'], Q['H0']; out = []; print('手首', RH.round(1), LH.round(1))
    def basis_(y, z): y = unit(y); z = np.array(z, float); z = unit(z - y * (z @ y)); return np.stack([np.cross(y, z), y, z], 1)
    an = lambda d, e=(0, 0, 1): basis_([-c for c in d], e)                                   # 錨の先を d へ
    hd_ = lambda d, e=(0, 0, 1): basis_([-c for c in d], e)                                  # 指先を d へ (手の甲側が e の反対)
    L = 3.0; w = lambda *a, **k: wave(L, *a, **k)
    out.append(B.clip('idle', L, True, cv=w(1.2, ph=1.2, c=1), lean=w(1.4, ph=.3), hd=w(2.4, ph=-.6), hy=w(4, ph=.8), roll=w(.8, ph=1), jw=w(5, ph=.2, c=-3), hrt=w(.035, 2, c=1.0), rh=lambda t: RH + [0, w(.8, ph=-.3, c=1)(t), 0], lh=lambda t: LH + [w(-.7, ph=-.3)(t), w(1.8, ph=-.4, c=1)(t), w(.8, ph=.6)(t)], anc=lambda t: rx(w(2, ph=-.9)(t)) @ rz(w(1.5, ph=.4)(t)) @ AN))
    # ---- 移動: 左右に体をくねらせ、手で水をかくように進む
    L2 = 1.6; s = lambda *a, **k: wave(L2, *a, **k)
    out.append(B.clip('move', L2, True, px=s(2.5, 1, 0), cv=s(2, 2, .5, 3), lean=s(2, 2, 1, 7), yaw=s(8, 1, 1.35), roll=s(-4, 1, .3), hd=s(2, 2, 2, -5), hy=s(-7, 1, 1.35), jw=s(4, 2, 0, -2), hrt=s(.03, 2, c=1.0), tl_=s(9, 1, .4), spl=s(.2, 2, .6, 1.3), wf=lambda t: 1,
        rh=lambda t: RH + [2, 7 + s(2, 1, .6)(t), s(5, 1, 1.35 + math.pi)(t)], lh=lambda t: LH + [-3, 9 + s(6, 1, 0)(t), s(7, 1, 1.35, 3)(t)], anc=lambda t: rx(s(9, 1, 1, -10)(t)) @ rz(s(4, 1, .2)(t)) @ AN))
    # ---- なぎ払い: 錨を右後ろへ引き、低く左まで振り抜く (当たりは 0.90 秒ごろ)
    E = 2.0
    out.append(B.clip('slash', E, yaw=T((0, 0), (.55, -38), (.74, -44), (.9, 4, 'lin'), (1.05, 40, 'hit'), (1.28, 44), (1.8, 2), (E, 0)), lean=T((0, 0), (.55, -5), (.74, -7), (.92, 14), (1.12, 11), (1.7, 3), (E, 0)), roll=T((0, 0), (.66, 6), (.95, -6), (1.35, -2), (E, 0)), cv=T((0, 0), (.6, 7), (.74, 8), (.95, 4), (1.4, 4), (E, 0)), hy=T((0, 0), (.55, 30), (.74, 34), (.96, -12), (1.25, -24), (E, 0)), hd=T((0, 0), (.66, 3), (.96, -6), (E, 0)), jw=T((0, 0), (.6, -10), (.9, 5), (1.2, 4), (E, 0)), hrt=lambda t: 1 + .05 * bump(.4, .8, 1.0, 1.5, t),
        tl_=T((0, 0), (.7, 12), (1.05, -10), (1.4, -5), (E, 0)), tt=T((0, 0), (.6, 4), (.95, 0), (E, 0)), spl=T((0, 1), (.7, 1.1), (1.0, 1.7), (1.5, 1.1), (E, 1)),
        rh=T((0, RH), (.24, (40, 42, -14)), (.55, (46, 50, 6)), (.74, (46, 51, 9)), (.9, (33, 44, -28), 'lin'), (1.05, (12, 39, -31), 'hit'), (1.28, (10, 39, -31)), (1.64, (24, 44, -32)), (E, RH)), ro=QT((0, RO), (.24, hd_((.7, -.5, -.4))), (.55, hd_((.8, -.25, .5))), (.74, hd_((.75, -.25, .6))), (.9, hd_((.3, -.3, -1)), 'lin'), (1.05, hd_((-.75, -.3, -.6)), 'hit'), (1.28, hd_((-.8, -.3, -.5))), (1.64, hd_((0, -.7, -.7))), (E, RO)),
        anc=QT((0, AN), (.24, an((.5, -.8, -.1))), (.55, an((.75, -.25, .65), (0, 1, .2))), (.74, an((.65, -.22, .75), (0, 1, .2))), (.9, an((.5, -.3, -.85), (0, 1, 0)), 'lin'), (1.05, an((-.75, -.32, -.6), (0, 1, 0)), 'hit'), (1.28, an((-.9, -.34, -.35), (0, 1, 0))), (1.6, an((-.15, -.9, -.3))), (E, AN)),
        lh=T((0, LH), (.55, (-24, 40, -30)), (.74, (-22, 41, -31)), (.96, (-41, 42, -12)), (1.28, (-41, 41, -11)), (E, LH)), rp=T((0, PR), (.55, (.6, -.6, .5)), (.9, (1, -.2, .3)), (1.07, (.8, -.4, -.4)), (1.6, (1, -.2, .3)), (E, PR))))
    # ---- 叩きつけ: 錨を頭上へ振り上げ、床へ落とすと水柱が噴き上がる (1.10 秒)
    H, E = 1.1, 2.4
    def fx(t, o): o['fx_burst_a'] = rise(M, 'fx_burst_a', 4, (4, 0, -74), H, 1.76, t); o['fx_burst_b'] = rise(M, 'fx_burst_b', 4, (4, 0, -74), H + .1, 1.68, t)
    out.append(B.clip('slam', E, fx=fx, hw=T((0, 0), (.45, 0), (.98, 1), (1.6, 1), (2.1, 0), (E, 0)), wf=T((0, 0), (.45, 0), (.98, 1), (1.6, 1), (2.1, 0), (E, 0)), lean=T((0, 0), (.32, 7), (.76, -12), (.96, -14), (H, 28, 'hit'), (1.28, 30), (1.62, 27), (2.15, 3), (E, 0)), cv=T((0, 0), (.32, 7), (.76, -1), (.96, -1), (H, 8, 'hit'), (1.6, 8), (E, 0)), yaw=T((0, 0), (.7, -8), (H, 8), (1.6, 8), (E, 0)), hd=T((0, 0), (.32, 5), (.82, -6), (.97, -4), (H, -14), (1.55, -10), (E, 0)), jw=T((0, 0), (.32, -14), (.8, 12), (.97, 14), (H, -4), (1.4, -12), (E, 0)),
        hrt=lambda t: 1 + .06 * bump(.4, .9, 1.12, 1.6, t), tl_=T((0, 0), (.8, 14), (H + .05, -12), (E, 0)), tt=T((0, 0), (.4, 0), (.9, 9), (H + .04, 0, 'hit'), (E, 0)), spl=T((0, 1), (.9, 1.15), (H + .1, 2.1), (1.7, 1.2), (E, 1)),
        rh=T((0, RH), (.3, (36, 47, -24)), (.55, (31, 72, -24)), (.78, (34, 95, -4)), (.97, (34, 97, 0)), (1.04, (29, 74, -46), 'lin'), (H, (23, 41, -51), 'hit'), (1.6, (23, 41, -51)), (1.9, (34, 52, -34)), (E, RH)), ro=QT((0, RO), (.3, hd_((.2, -.9, -.4))), (.55, hd_((.1, .5, -.85), (0, .85, .5))), (.78, hd_((0, 1, .15), (0, -.1, 1))), (.97, hd_((0, .95, .35), (0, -.3, 1))), (1.04, hd_((0, .2, -1), (0, 1, .2)), 'lin'), (H, hd_((-.05, -.6, -.8), (0, .8, -.6)), 'hit'), (1.6, hd_((-.05, -.6, -.8), (0, .8, -.6))), (1.9, hd_((.1, -.9, -.4))), (E, RO)),
        anc=QT((0, AN), (.3, an((.05, -1, -.1))), (.55, an((.1, -.4, -.9), (0, .9, -.4))), (.78, an((.05, .85, -.5), (0, .5, .85))), (.97, an((0, .75, .65), (0, -.65, .75))), (1.04, an((0, .45, -.9), (0, .9, .45)), 'lin'), (H, an((-.1, -.8, -.58), (0, .58, -.8)), 'hit'), (1.6, an((-.1, -.8, -.58), (0, .58, -.8))), (1.9, an((.02, -1, -.12))), (E, AN)),
        lh=T((0, LH), (.34, (-30, 36, -22)), (.8, (-36, 56, -26)), (.97, (-36, 58, -26)), (H + .04, (-36, 42, -10)), (1.6, (-36, 41, -10)), (E, LH)), rp=T((0, PR), (.76, (1, -.1, .1)), (.98, (1, -.1, .1)), (H, (1, .1, .3)), (1.65, (1, 0, .4)), (E, PR))))
    # ---- 水流: のけぞって息をため (0.95 秒まで)、口から水流を吐いて左右へ首を振る (0.95-1.75 秒)
    ON, OF, E = .95, 1.75, 2.4
    def jet(t, o, ON=ON, OF=OF):
        a = ease(ON, ON + .12, t); b = 1 - ease(OF, OF + .2, t); g = a * b; fl = 1 + .1 * math.sin(t * 47); th = 3.1 * g * fl if g > .01 else 0; o['fx_beam'] = (rx(-5) @ rz(500 * max(0, t - ON) * (g > 0)), np.array([0, -5.2, 2.]) * ease(ON - .3, ON - .1, t) * (1 - ease(OF + .25, OF + .5, t)), np.array([th, th, 6.4 * a if g > .01 else 0]) if ON - .02 < t < OF + .22 else scale(1. if t < ON - .35 or t > OF + .55 else 0))
    out.append(B.clip('breath', E, fx=jet, lean=T((0, 0), (.6, -14), (.86, -17), (ON + .06, 20, 'hit'), (OF, 21), (2.15, 2), (E, 0)), cv=T((0, 0), (.6, 6), (ON, 3), (OF, 3), (E, 0)), hd=T((0, 0), (.6, -12), (.86, -15), (ON + .06, 7, 'hit'), (OF, 6), (E, 0)), yaw=T((0, 0), (.86, 0), (ON + .1, -9), (OF, 11), (2.15, 2), (E, 0)), hy=T((0, 0), (.86, 0), (ON + .1, -13), (OF, 15), (2.15, 2), (E, 0)), jw=T((0, 0), (.5, -18), (.82, -20), (ON + .03, 10, 'hit'), (OF, 9), (2.1, -4), (E, 0)),
        hrt=lambda t: 1 + .07 * bump(.2, .85, OF, 2.1, t), tl_=T((0, 0), (.86, 9), (1.4, 5), (E, 0)), tt=T((0, 0), (.8, 7), (1.1, 1), (E, 0)), spl=T((0, 1), (.8, 1.5), (1.2, 1.3), (E, 1)), rh=T((0, RH), (.7, RH + [6, 10, 4]), (1.1, RH + [2, 12, 4]), (OF, RH + [2, 12, 4]), (E, RH)), lh=T((0, LH), (.7, LH + [-8, 14, 8]), (1.1, LH + [-7, 12, 8]), (OF, LH + [-7, 12, 8]), (E, LH)), wf=T((0, 0), (.4, 1), (2.0, 1), (E, 0)), anc=lambda t: AN))
    # ---- 召喚: 錨を床へ突き (0.55 秒)、左手を掲げて咆えると、左右に水柱が立つ (1.10 秒)
    ON, E = 1.1, 2.6; g = lambda t: bump(.7, ON, 1.85, 2.2, t); down = an((.02, -1, -.02))
    def fx2(t, o):
        for q, n in ((1, 'r'), (-1, 'l')): o['fx_gate_' + n] = rise(M, 'fx_gate_' + n, 4, (66 * q, 0, -20), ON + (.1 if q < 0 else 0), 2.1, t)
    wr0 = B.A.W0['right_hand'][1]; hk = B.A.W0['anchor'][1]
    out.append(B.clip('summon', E, fx=fx2, hw=T((0, 0), (.4, 1), (2.05, 1), (2.4, 0), (E, 0)), wf=T((0, 0), (.4, 1), (2.05, 1), (2.4, 0), (E, 0)), lean=T((0, 0), (.38, -5), (.55, 6, 'hit'), (ON, -6), (1.9, -6), (2.35, 0), (E, 0)), cv=T((0, 0), (.4, -1), (.55, 5, 'hit'), (ON, -1), (1.9, -1), (E, 0)), hd=T((0, 0), (.45, 2), (.6, 8), (ON, -20), (1.9, -21), (2.45, 0), (E, 0)), hy=T((0, 0), (.6, 0), (ON, 8), (1.9, 8), (E, 0)), yaw=T((0, 0), (.45, -4), (ON, -6), (1.9, -6), (E, 0)), jw=T((0, 0), (.6, -16), (ON, 16, 'hit'), (1.85, 13), (2.3, -4), (E, 0)),
        hrt=lambda t: 1 + .08 * g(t) * (1 + .15 * math.sin((t - .7) * 13)), tt=lambda t: 10 * g(t), tl_=T((0, 0), (.6, 0), (ON, 10), (1.6, -8), (E, 0)), spl=lambda t: 1 + .8 * g(t), rh=T((0, RH), (.36, wr0 + [-4, 9, 8]), (.42, wr0 + [-4, 9, 8]), (.55, wr0 + [-4, 0, 8], 'hit'), (2.0, wr0 + [-4, 0, 8]), (2.25, RH + [0, 5, 0]), (E, RH)),
        anc=lambda t: AN, lh=T((0, LH), (.55, (-32, 38, -18)), (ON, (-46, 88, -14)), (1.85, (-46, 90, -14)), (2.3, (-34, 50, -18)), (E, LH)), lo=QT((0, LO), (.55, hd_((-.2, -.8, -.5))), (ON, hd_((-.25, 1, -.2), (0, .1, 1))), (1.85, hd_((-.25, 1, -.1), (0, .1, 1))), (2.3, hd_((-.4, -.4, -.8))), (E, LO)), lp=T((0, PL), (ON, (-1, -.3, .1)), (1.85, (-1, -.3, .1)), (E, PL))))
    E = .5; out.append(B.clip('hurt', E, lean=T((0, 0), (.09, -10), (.27, 4), (E, 0)), yaw=T((0, 0), (.09, 10), (.3, -2), (E, 0)), roll=T((0, 0), (.09, 3), (E, 0)), cv=T((0, 0), (.1, 5), (E, 0)), hd=T((0, 0), (.09, -15), (.26, 8), (E, 0)), hy=T((0, 0), (.09, -12), (E, 0)), jw=T((0, 0), (.08, 12), (.3, -5), (E, 0)), tl_=T((0, 0), (.1, 16), (.28, -5), (E, 0)), tt=T((0, 0), (.1, 5), (E, 0)), spl=T((0, 1), (.1, 1.5), (E, 1)),
        rh=T((0, RH), (.1, RH + [3, 6, -3]), (E, RH)), lh=T((0, LH), (.1, LH + [-4, 7, 3]), (E, LH)), wf=T((0, 0), (.1, 1), (.35, 1), (E, 0)), anc=QT((0, AN), (.12, rx(8) @ AN), (E, AN))))
    res = make(M, out, tol=(3, .5, .06), fine=(.6, .85))
    if B.short > .2: print('   届かない', round(B.short, 2), B.at)
    return res
