"""遺跡の大番人のアニメーション。名前・長さ・当たる瞬間は計画書のとおり。"""
from forgotten_move import *

def colossus(M):
    K = kin(M, 'hammer', ((0, 1, 0), (0, 0, 1)), hang=dict(cloth_front=('front', .4), cloth_back=('back', .4))); K.FOOT = (12, 8); A = K.A; R0, L0 = K.arm['right']['hand'], K.arm['left']['hand']; B0 = K.AX; aim = lambda d, e=(0, 1, 0): A.aim('hammer', d, e); out = Out(); fx = hide(M); G0 = A.rel('shield'); RB = [b for b in M.bones if b.startswith('rubble_')]; SW = ('right_lantern', 'left_lantern', 'right_chain', 'left_chain')
    def shield(R): return lambda t, o, v: o.__setitem__('shield', ((o['body'][0] @ o['chest'][0] @ o['left_arm'][0] @ o['left_forearm'][0]).T @ R(t), None, None))
    def hangs(L, loop, a=1., mix=.1):
        """灯籠と鎖は、体が傾いても真下へ垂れ、遅れて揺れる"""
        def f(t, o, v):
            pads(K, o, mix); e = 1 if loop else math.sin(math.pi * t / L); p = 2 * math.pi * t / L
            for i, b in enumerate(SW):
                D = rx(6 * a * e * math.sin(p - .9 + i * .4)) @ rz(4 * a * e * math.sin(p + .8 * i)); pa = A.B[b]['parent']; R, _ = near_pose(A, o, pa); full = R.T @ D @ A.W0[b][0]; o[b] = (full, None, None)
            for i, b in enumerate(RB): o[b] = (ry(30 * e * math.sin(p + i)) @ A.local(b), (0, .8 * e * math.sin(p + 2 * i), 0), None)
        return f
    core = lambda f: glow1('core', f); ry_ = lambda y: ry(y)
    L = 3.0; w = lambda *a, **k: wave(L, *a, **k); br = lambda t: math.sin(2 * math.pi * t / L)
    out.append(K.clip('idle', L, True, bl=lambda t: .4, py=lambda t: -.8 + .6 * br(t), lean=lambda t: 3 - 1.6 * br(t), roll=w(.8, ph=1), hd=lambda t: -1 + 2 * br(t - .25), hy=w(7, ph=2), rh=lambda t: R0 + [.4 * br(t), .7 * br(t) + 1.5, 0], lh=lambda t: L0 + [-.4 * br(t), .7 * br(t) + 1, 0], axe=lambda t: rx(1.2 * br(t - .3)) @ B0, more=both(hangs(L, True, .7), shield(lambda t: rx(1.2 * br(t - .3)) @ G0), core(lambda t: 1.03 + .03 * br(2 * t)), fx)))
    L = 1.2; s = lambda *a, **k: wave(L, *a, **k)
    out.append(K.clip('walk', L, True, wf=lambda t: .7, bl=lambda t: .5, py=lambda t: -1.8 + .9 * math.cos(4 * math.pi * t / L + .8), px=s(1.6, 1, 2.2), lean=s(1.5, 2, .4, 9), yaw=s(6, 1, 1.2), roll=s(3.5, 1, 2.4), hd=s(1.5, 2, 1, -6), hy=s(-5, 1, 1.2), **legs(L, 7.5, 3.6, toe=12), rh=lambda t: R0 + [.5, 4 + s(.8, 2, .4)(t), s(3, 1, 1.5, -1)(t)], lh=lambda t: L0 + [0, 3.5 + s(.8, 2, .4)(t), s(3, 1, 1.5 + math.pi)(t)], axe=lambda t: rx(s(4, 1, 1)(t)) @ B0, more=both(hangs(L, True, 1.3), shield(lambda t: rx(s(3, 1, 4)(t)) @ G0), core(s(.03, 2, c=1.03)), fx)))
    # ---- 薙ぎ払い: 大槌を右の後ろへ大きく引き (0.50)、前を右から左へ薙ぐ (0.65 秒)
    E, h = 1.20, .65; H = np.array(M.bones['hammer']['origin'], float)
    def mk(m): return K.clip('attack', E, wf=lambda t: 1, bl=lambda t: .5, py=T((0, 0), (.36, -2.2), (.52, -2.4), (h, -2.4), (.85, -2.2), (E, 0)), pz=T((0, 0), (.38, 2.5), (.52, 3), (h, -2, 'hit'), (.86, -2), (E, 0)), lean=T((0, 0), (.36, 4), (.52, 5), (h, 15, 'hit'), (.84, 14), (E, 0)), yaw=T((0, 0), (.36, -46), (.52, -50), (h, 12, 'hit'), (.76, 40), (.88, 42), (E, 0)), roll=T((0, 0), (.4, -5), (h, 5), (E, 0)), hd=T((0, 0), (.4, -3), (h, -11), (E, 0)), hy=T((0, 0), (.36, 42), (.52, 44), (h, -6), (.8, -32), (E, 0)),
        fl=T((0, 0), (.36, 0), (.6, -8), (.88, -8), (1.12, 0), (E, 0)), ll=lambda t: 3.4 * bump(.36, .46, .52, .61, t) + 1.6 * bump(.88, .97, 1.02, 1.12, t), fr=T((0, 0), (.14, 0), (.3, 3), (.9, 3), (1.1, 0), (E, 0)), lr=lambda t: 1.6 * bump(.14, .2, .24, .3, t) + 1. * bump(.92, .98, 1.02, 1.1, t), fxr=T((0, 0), (.14, 0), (.3, -18), (.9, -18), (1.1, 0), (E, 0)),
        rh=P3((0, R0), (.2, (24, 27, -4)), (.36, (27, 31, 9)), (.52, (26.5, 32, 11)), (.585, (30, 31, -7)), (h, (12, 31, -18.5), 'hit'), (.76, (7, 31, -18)), (.88, (8, 32, -17)), (1.04, (14, 27, -13)), (E, R0)), rp=pole(K, 'right', (1, -.5, .3), E), axe=QT((0, B0), (.2, aim((.95, .1, -.2))), (.36, aim((.72, .1, .7))), (.52, aim((.55, .12, .82))), (.585, aim((.95, .0, -.3))), (h, aim((-.02, -.12, -1)), 'hit'), (.76, aim((-.85, -.06, -.5))), (.88, aim((-.92, -.02, -.4))), (1.04, aim((-.05, .02, -1))), (E, B0)),
        lh=P3((0, L0), (.4, (-15, 28, -15)), (h, (-27, 29, 2)), (.88, (-27, 28, 5)), (E, L0)), lp=pole(K, 'left', (-1, -.4, .4), E), more=both(hangs(E, False, 1.6), shield(QT((0, G0), (.4, ry(-18) @ G0), (h, ry(24) @ G0), (.88, ry(36) @ G0), (E, G0))), core(lambda t: 1 + .1 * bump(.1, .5, h, 1., t)), m, fx))
    out.append(mk(trail(K, mk, 'hammer', H + [0, 23, 0], h, 9, 46, back=.07, off=.2)))
    # ---- 叩きつけ: 両腕で高く振り上げ (0.75 - 0.98)、足元の前へ叩きつける (1.10 秒)
    E, h = 1.90, 1.10; k = lambda t: ease(0, .3, t) * (1 - ease(1.55, 1.88, t)); IM = np.array([2, 0, -38])
    shake = lambda t: (.5 * math.sin(75 * t) * bump(h, h + .01, h + .06, h + .24, t))
    out.append(K.clip('slam', E, wf=lambda t: 1, hw=k, bl=lambda t: .5, py=lambda t: num(T((0, 0), (.3, -3.4), (.7, .6), (.98, 1), (h, -4.4, 'hit'), (1.4, -4.4), (E, 0))(t)) + shake(t), pz=T((0, 0), (.3, 1), (.75, 2.6), (.98, 3), (h, -5, 'hit'), (1.4, -5), (E, 0)), lean=T((0, 0), (.3, 13), (.72, -13), (.98, -17), (h, 34, 'hit'), (1.16, 36), (1.4, 34), (E, 0)), yaw=T((0, 0), (.3, -7), (.75, 0), (h, 2), (E, 0)), hd=T((0, 0), (.3, -10), (.75, 9), (.98, 10), (h, -24), (1.4, -22), (E, 0)),
        fl=T((0, 0), (.7, 0), (1.04, -7), (1.5, -7), (1.8, 0), (E, 0)), ll=lambda t: 4 * bump(.76, .9, .97, 1.07, t) + 1.6 * bump(1.52, 1.62, 1.68, 1.8, t), sl=T((0, 0), (.7, 0), (1.04, -1.5), (1.5, -1.5), (1.8, 0), (E, 0)), fr=T((0, 0), (.12, 0), (.3, 2.5), (1.55, 2.5), (1.78, 0), (E, 0)), lr=lambda t: 1.4 * bump(.12, .19, .23, .3, t) + 1. * bump(1.57, 1.65, 1.69, 1.78, t),
        tr=lambda t: 16 * bump(1.02, h, 1.42, 1.56, t),
        rh=P3((0, R0), (.3, (22, 23, -13)), (.5, (20, 42, -17)), (.72, (12, 62, -5)), (.98, (11, 64, -2)), (1.045, (10, 52, -20)), (h, (6, 19.5, -21.5), 'hit'), (1.4, (6, 19.5, -21.5)), (1.62, (15, 22, -16)), (E, R0)), rp=pole(K, 'right', (1, -.3, .3), E), lh=P3((0, L0), (.3, (-20, 26.5, -13)), (.5, (-20, 42, -17)), (.72, (-21, 55, -14)), (.98, (-21, 57, -13)), (1.045, (-18, 48, -19)), (h, (-17, 32, -17), 'hit'), (1.4, (-17, 32, -17)), (1.62, (-20, 26, -12)), (E, L0)), lp=pole(K, 'left', (-1, -.3, .3), E),
        axe=QT((0, B0), (.3, aim((.5, .05, -.86))), (.5, aim((.25, .6, -.75), (0, .75, .6))), (.72, aim((.05, .9, .4), (0, -.4, .9))), (.98, aim((.02, .8, .6), (0, -.6, .8))), (1.045, aim((0, .55, -.83), (0, .83, .55))), (h, aim((-.06, -.2, -1), (0, 1, -.2)), 'hit'), (1.4, aim((-.06, -.2, -1), (0, 1, -.2))), (1.62, aim((.45, .1, -.88))), (E, B0)),
        more=both(hangs(E, False, 1.8, .3), shield(QT((0, G0), (.3, G0), (.72, rx(16) @ ry(-20) @ G0), (.98, rx(20) @ ry(-20) @ G0), (h, rx(38) @ ry(-26) @ G0), (1.4, rx(38) @ ry(-26) @ G0), (E, G0))), core(lambda t: 1 + .16 * bump(.3, .95, h, 1.5, t)), spray(M, 'fx_shock', IM, 10, h, off=.5, over=.3), fx)))
    E = .48; out.append(K.clip('hurt', E, bl=lambda t: .4, py=T((0, 0), (.1, -1.4), (E, 0)), pz=T((0, 0), (.1, 1.8), (E, 0)), lean=T((0, 0), (.09, -8), (.27, 3), (E, 0)), yaw=T((0, 0), (.1, 7), (E, 0)), roll=T((0, 0), (.1, -4), (E, 0)), hd=T((0, 0), (.09, -8), (.25, 5), (E, 0)), hr=T((0, 0), (.09, -7), (E, 0)), rh=P3((0, R0), (.11, R0 + [1, 2, 1]), (E, R0)), lh=P3((0, L0), (.11, L0 + [-1, 3, -2]), (E, L0)), more=both(hangs(E, False, 1.6), shield(lambda t: G0), core(T((0, 1), (.08, .85), (.18, 1.12), (E, 1))), fx)))
    return done(K, M, out, dict(attack=.65, slam=1.10), 'hammer')
