"""前衛・射手・重装・支援のアニメーション。向きは胴基準で (右+ 上+ 前-)。腕の向きだけは左右とも外側が +。"""
from motion import *

def soldier(M):
    A = Actor(M, weapons=dict(sword=('right_arm', (1, 1, 0), (1, -1, 0)), shield=('left_arm', (-1, 0, 0), (0, 1, 0))), hang={}); r, l = A.rest('right_arm'), A.rest('left_arm'); sw, sh = A.rest('sword'), A.rest('shield'); out = []
    w = lambda *a, **k: wave(2.0, *a, **k)
    out.append(Clip(A, 'idle', 2.0, True, lean=w(1.2), hd=w(1.8, ph=-.6), hy=w(3, ph=.8), mats=dict(right_arm=lambda t: rz(w(1.8, ph=-.5)(t)) @ rx(w(2)(t)) @ r, left_arm=lambda t: rz(-w(1.6, ph=-.5)(t)) @ rx(-w(1.5)(t)) @ l)))
    L = .8; s = lambda *a, **k: wave(L, *a, **k)
    out.append(Clip(A, 'walk', L, True, fr=swing(0, 2.5, L), fl=swing(.5, 2.5, L), lr=lift(0, .7, L), ll=lift(.5, .7, L), lean=s(1.2, 2, 0, 5), yaw=s(6, 1, 1.3), roll=s(2, 1, 0), hd=s(1.5, 2, 1, -3), hy=s(-5, 1, 1.3),
        mats=dict(right_arm=lambda t: rx(s(20, 1, 1.4, 6)(t)) @ r, left_arm=lambda t: rx(s(-9, 1, 1.4, 14)(t)) @ l, shield=lambda t: rx(s(-4, 1, 1.4, 4)(t)) @ sh)))
    aim = lambda d, e: A.aim('sword', d, e)
    out.append(Clip(A, 'attack', .7, yaw=T((0, 0), (.2, -34), (.25, -36), (.36, 24, 'hit'), (.46, 27), (.7, 0)), lean=T((0, 0), (.2, -7), (.35, 17, 'hit'), (.46, 15), (.7, 0)), roll=T((0, 0), (.22, 4), (.36, -5), (.7, 0)),
        z=T((0, 0), (.22, .9), (.35, -3), (.47, -3), (.7, 0)), fr=T((0, 0), (.7, 0)), fl=T((0, 0), (.16, 0), (.33, -4.6), (.48, -4.6), (.64, 0), (.7, 0)), ll=T((0, 0), (.16, 0), (.24, 1), (.33, 0), (.48, 0), (.56, .6), (.64, 0), (.7, 0)),
        hy=T((0, 0), (.22, 28), (.36, -16), (.48, -16), (.7, 0)), hd=T((0, 0), (.22, 2), (.36, -8), (.7, 0)),
        mats=dict(right_arm=QT((0, r), (.2, A.arm('right', (.5, .75, .45))), (.25, A.arm('right', (.5, .8, .5))), (.31, A.arm('right', (.1, .35, -1)), 'lin'), (.36, A.arm('right', (-.45, -.35, -.9)), 'hit'), (.46, A.arm('right', (-.5, -.5, -.8))), (.7, r)),
                  sword=QT((0, sw), (.1, aim((.4, .9, -.1), (.6, -.3, -.7))), (.2, aim((.35, .8, .5), (0, .5, -.8))), (.25, aim((.35, .7, .65), (0, .65, -.7))), (.31, aim((.15, .5, -1), (-.3, -.8, -.4)), 'lin'), (.36, aim((-.55, -.45, -.8), (-.6, -.5, .7)), 'hit'), (.46, aim((-.7, -.42, -.7), (-.5, -.5, .8))), (.58, aim((.2, .3, -1), (.3, -.9, -.2))), (.7, sw)),
                  left_arm=QT((0, l), (.22, A.arm('left', (.45, -.8, -.5))), (.36, A.arm('left', (.6, -.8, .35))), (.5, A.arm('left', (.55, -.85, .2))), (.7, l)))))
    out.append(Clip(A, 'hurt', .35, lean=T((0, 0), (.07, -16), (.2, 4), (.35, 0)), yaw=T((0, 0), (.07, 12), (.22, -2), (.35, 0)), roll=T((0, 0), (.07, 5), (.35, 0)), z=T((0, 0), (.08, 1.6), (.2, 1.2), (.35, 0)), hd=T((0, 0), (.07, -14), (.2, 7), (.35, 0)), hy=T((0, 0), (.07, -10), (.35, 0)),
        fr=T((0, 0), (.35, 0)), fl=T((0, 0), (.08, .6), (.35, 0)), mats=dict(right_arm=QT((0, r), (.08, A.arm('right', (.7, -.75, -.4))), (.35, r)), left_arm=QT((0, l), (.08, A.arm('left', (.65, -.7, -.5))), (.35, l)))))
    return make(M, out)

def archer(M):
    A = Actor(M, weapons=dict(bow=('left_arm', (0, 1, 0), (0, 0, 1))), hang=dict(quiver=('free', .25))); r, l, bw = A.rest('right_arm'), A.rest('left_arm'), A.rest('bow'); out = []; B = M.bones
    w = lambda *a, **k: wave(2.0, *a, **k)
    out.append(Clip(A, 'idle', 2.0, True, lean=w(1.1), hd=w(1.8, ph=-.6), hy=w(5, ph=.6), yaw=w(1.5, ph=.4), mats=dict(right_arm=lambda t: rz(w(2, ph=-.5)(t)) @ rx(w(2.5)(t)) @ r, left_arm=lambda t: rx(w(2, ph=-.7)(t)) @ l)))
    L = .8; s = lambda *a, **k: wave(L, *a, **k)
    out.append(Clip(A, 'walk', L, True, fr=swing(0, 2.4, L), fl=swing(.5, 2.4, L), lr=lift(0, .7, L), ll=lift(.5, .7, L), lean=s(1.2, 2, 0, 6), yaw=s(5, 1, 1.3), roll=s(2, 1, 0), hd=s(1.5, 2, 1, -4), hy=s(-4, 1, 1.3),
        mats=dict(right_arm=lambda t: rx(s(24, 1, 1.4, 4)(t)) @ r, left_arm=lambda t: rx(s(-7, 1, 1.4, 2)(t)) @ l)))
    # ---- 射る: 矢筒から抜く -> つがえる -> 引く -> 放つ (0.95 秒) -> 戻る
    REL = .95; ry_ = T((0, 0), (.3, -18), (.55, -28), (1.02, -28), (1.3, 0)); yw = T((0, 0), (.28, -8), (.55, -30), (.9, -34), (REL + .03, -31), (1.3, 0)); tot = lambda t: num(ry_(t)) + num(yw(t)); ln = T((0, 0), (.25, 3), (.6, -2), (.95, -3), (1.04, 1), (1.3, 0))
    SH = {n: np.array(B[f'{n}_arm']['origin'], float) for n in ('right', 'left')}; HAND = {'right': np.array([4.4, 5.1, 0]) - SH['right'], 'left': np.array(B['bow']['origin']) - SH['left']}
    BODY = lambda t: ry(tot(t)) @ rx(-num(ln(t))); fw = lambda t: BODY(t).T @ np.array([0, 0, -1.]); up = lambda t: BODY(t).T @ np.array([.16, 1, 0.])
    la0 = QT((0, l), (.2, A.arm('left', (.35, -.75, -.6))), (.5, A.arm('left', (.8, -.15, -.6))), (1.3, l)); wl = lambda t: bump(.3, .6, 1.04, 1.3, t)
    def larm(t): return q2m(slerp(m2q(la0(t)), m2q(turn(unit(HAND['left']), unit(fw(t) + .03 * up(t)))), wl(t)))
    def bow(t): return q2m(slerp(m2q(bw), m2q(frame(up(t), -fw(t)) @ frame((0, 1, 0), (0, 0, 1)).T), bump(.16, .5, 1.05, 1.3, t)))
    tipz = np.array(B['string_a']['origin'], float) - B['bow']['origin']; mid = np.array([0, 0, tipz[2]])                     # 弦の真ん中 (弓のローカル)
    grip = lambda t: SH['left'] + larm(t) @ HAND['left']; nock0 = lambda t: grip(t) + bow(t) @ mid
    reach = QT((0, r), (.12, A.arm('right', (.9, .1, -.3))), (.24, A.arm('right', (.42, .8, .5))), (.3, A.arm('right', (.42, .85, .42))), (.42, A.arm('right', (.5, .55, -.65))), (.5, A.arm('right', (-.2, .05, -1))), (1.3, A.arm('right', (-.2, .05, -1))))
    pull = T((0, 0), (.58, 0), (.82, 1), (REL, 1.04), (1.3, 1.04))
    def rarm(t):
        if t < .4: return reach(t)
        k = num(pull(t)); d = nock0(t) + -fw(t) * (4.6 * k) - SH['right'] + np.array([0, .4 * k, 0]); m = turn(unit(HAND['right']), unit(d)); u = ease(.4, .56, t)
        m = q2m(slerp(m2q(reach(t)), m2q(m), u)); bk = ease(REL, REL + .06, t); m = q2m(slerp(m2q(m), m2q(A.arm('right', (.95, -.2, -.35))), bk * .85)); return q2m(slerp(m2q(m), m2q(r), ease(REL + .1, 1.3, t)))
    hand = lambda t: SH['right'] + rarm(t) @ HAND['right']; NO = np.array(B['arrow']['origin']); AR = rot(B['arrow']['rot'])
    def shot(t, out_, v):
        g, W = grip(t), bow(t); h = hand(t); k = ease(.5, .58, t)                          # k: 弦にかかった
        if t < REL: n = W.T @ (h - g); n = mid * (1 - k) + n * k
        else: n = mid + np.array([0, 0, 1]) * .9 * math.sin((t - REL) * 60) * math.exp(-(t - REL) * 14)
        for q, sg in (('a', 1), ('b', -1)):
            o = tipz * [1, sg, 1]; d = n - o; out_[f'string_{q}'] = (turn(np.array([0, -sg, 0.]), unit(d)), None, np.array([1, np.linalg.norm(d) / abs(tipz[1]), 1]))
        # 矢: 矢筒の中 -> 手 -> 弦 -> 飛び出して消える
        q = ease(.24, .3, t); p = NO * (1 - q) + (h + rarm(t) @ np.array([0, .3, -.6])) * q; nk = g + W @ n; p = p * (1 - k) + nk * k; to = unit(g + W @ np.array([0, .3, 0]) - nk)
        R = q2m(slerp(m2q(AR), m2q(turn(np.array([0, -1., 0]), unit(fw(t) + [0, -.25, 0]))), ease(.3, .5, t))); R = q2m(slerp(m2q(R), m2q(turn(np.array([0, -1., 0]), to)), k)); s = 1.
        if t > REL + 1e-6: p, R = nock0(REL) + fw(REL) * min(26, (t - REL) * 420), turn(np.array([0, -1., 0]), fw(REL)); s = 1. if t < REL + .055 else 0.
        if t > REL + .1: p, R, s = NO, AR, 0. if t < 1.27 else 1.
        out_['arrow'] = (R, p - NO, np.ones(3) * s)
    out.append(Clip(A, 'shoot', 1.3, more=shot, ryaw=ry_, yaw=yw, lean=ln, hy=lambda t: -tot(t) * (1 - .0 * t), hd=T((0, 0), (.25, 4), (.6, 0), (1.3, 0)), hr=T((0, 0), (.6, -4), (.95, -5), (1.3, 0)), z=T((0, 0), (.95, 0), (1.0, .6), (1.3, 0)),
        fr=T((0, 0), (.3, 0), (.5, 1.9), (1.05, 1.9), (1.25, 0), (1.3, 0)), fl=T((0, 0), (.2, 0), (.45, -1.9), (1.05, -1.9), (1.25, 0), (1.3, 0)), mats=dict(right_arm=rarm, left_arm=larm, bow=bow)))
    out.append(Clip(A, 'hurt', .35, lean=T((0, 0), (.07, -16), (.2, 4), (.35, 0)), yaw=T((0, 0), (.07, -13), (.22, 2), (.35, 0)), roll=T((0, 0), (.07, -5), (.35, 0)), z=T((0, 0), (.08, 1.7), (.2, 1.3), (.35, 0)), hd=T((0, 0), (.07, -14), (.2, 7), (.35, 0)), hy=T((0, 0), (.07, 11), (.35, 0)),
        fl=T((0, 0), (.08, .6), (.35, 0)), mats=dict(right_arm=QT((0, r), (.08, A.arm('right', (.75, -.65, -.45))), (.35, r)), left_arm=QT((0, l), (.08, rx(-18) @ l), (.35, l)))))
    return make(M, out)

def slerp(a, b, u):
    d = float(a @ b)
    if d < 0: b, d = -b, -d
    if d > .9995: return a + (b - a) * u
    w = math.acos(d); return (math.sin((1 - u) * w) * a + math.sin(u * w) * b) / math.sin(w)

def golem(M):
    A = Actor(M, weapons=dict(right_forearm=('right_arm', (0, -1, 0), (0, 0, -1)), left_forearm=('left_arm', (0, -1, 0), (0, 0, -1)))); r, l = A.rest('right_arm'), A.rest('left_arm'); out = []; up = lambda n, d, tw=0: A.arm(n, d, tw)
    w = lambda *a, **k: wave(2.4, *a, **k)
    out.append(Clip(A, 'idle', 2.4, True, lean=w(1.3, c=1), roll=w(.8, ph=.9), mats=dict(right_arm=lambda t: rz(w(1.6, ph=-.5, c=1)(t)) @ rx(w(2)(t)), left_arm=lambda t: rz(-w(1.6, ph=-.5, c=1)(t)) @ rx(w(2)(t)), right_forearm=lambda t: rx(w(3, ph=-.8, c=5)(t)), left_forearm=lambda t: rx(w(3, ph=-.8, c=5)(t)), crown=lambda t: I3)))
    L = 1.1; s = lambda *a, **k: wave(L, *a, **k)
    out.append(Clip(A, 'walk', L, True, fr=swing(0, 2.7, L, .56), fl=swing(.5, 2.7, L, .56), lr=lift(0, 1.3, L, .56), ll=lift(.5, 1.3, L, .56), x=s(-.9, 1, .2), lean=s(2, 2, .4, 6), yaw=s(9, 1, 1.3), roll=s(5, 1, 0),
        mats=dict(right_arm=lambda t: rz(5) @ rx(s(20, 1, 1.5, 2)(t)), left_arm=lambda t: rz(-5) @ rx(s(-20, 1, 1.5, 2)(t)), right_forearm=lambda t: rz(3) @ rx(s(26, 1, 1.1, 18)(t)), left_forearm=lambda t: rz(-3) @ rx(s(-26, 1, 1.1, 18)(t)))))
    k = dict(lean=T((0, 0), (.3, -14), (.4, -16), (.52, 34, 'hit'), (.68, 32), (.95, 0)), z=T((0, 0), (.36, 1), (.52, -2.6), (.7, -2.6), (.95, 0)), fr=T((0, 0), (.18, 0), (.34, 1), (.7, 1), (.88, 0), (.95, 0)), fl=T((0, 0), (.3, 0), (.5, -4), (.7, -4), (.88, 0), (.95, 0)), ll=T((0, 0), (.3, 0), (.4, 1.4), (.5, 0), (.7, 0), (.8, .8), (.88, 0), (.95, 0)))
    m = {}
    for n in ('right', 'left'):
        m[f'{n}_arm'] = QT((0, I3), (.16, up(n, (.3, -.15, -.95))), (.3, up(n, (.65, .8, -.35))), (.4, up(n, (.65, .85, -.15))), (.46, up(n, (.2, .45, -.87)), 'lin'), (.52, up(n, (-.02, -.5, -.9)), 'hit'), (.68, up(n, (0, -.55, -.85))), (.95, I3))
        m[f'{n}_forearm'] = QT((0, I3), (.16, up(n, (-.05, .5, -.85))), (.3, up(n, (-.25, .95, .1))), (.4, up(n, (-.25, .9, .35))), (.46, up(n, (-.18, .55, -.8)), 'lin'), (.52, up(n, (-.12, -.78, -.62)), 'hit'), (.68, up(n, (-.1, -.8, -.6))), (.95, I3))
    out.append(Clip(A, 'attack', .95, mats=m, **k))
    out.append(Clip(A, 'hurt', .4, lean=T((0, 0), (.08, -10), (.24, 4), (.4, 0)), yaw=T((0, 0), (.08, 10), (.26, -2), (.4, 0)), roll=T((0, 0), (.08, 4), (.4, 0)), z=T((0, 0), (.1, 1.1), (.4, 0)), fl=T((0, 0), (.1, .5), (.4, 0)),
        mats=dict(right_arm=QT((0, I3), (.09, up('right', (.4, -.85, -.3))), (.4, I3)), left_arm=QT((0, I3), (.09, up('left', (.45, -.85, -.35))), (.4, I3)), right_forearm=QT((0, I3), (.09, up('right', (.2, -.7, -.75))), (.4, I3)), left_forearm=QT((0, I3), (.09, up('left', (.2, -.7, -.75))), (.4, I3)))))
    return make(M, out)

def acolyte(M):
    A = Actor(M, weapons=dict(staff=('right_arm', (0, 1, 0), (0, 0, -1))), hang=dict(robe_front=('front', .8), robe_back=('back', .8), robe_right=('side', .8), robe_left=('side', .8))); r, l, st = A.rest('right_arm'), A.rest('left_arm'), A.rest('staff'); out = []
    LR = rot(M.bones['lantern']['rot'])
    def lamp(sway):                                                                      # 灯籠はいつも真下へ下がる
        def f(t, o, v): o['lantern'] = ((o['body'][0] @ o['left_arm'][0]).T @ sway(t), None, None)
        return f
    def deco(sway, light, spin, big, face):
        g = lamp(sway)
        def f(t, o, v): g(t, o, v); o['staff_light'] = (ry(light(t) * 0), None, np.ones(3) * light(t)); o['motes'] = (ry(spin(t)), None, np.ones(3) * big(t)); o['face_light'] = (I3, None, np.ones(3) * face(t))
        return f
    w = lambda *a, **k: wave(2.0, *a, **k)
    base = (A.W0['body'][0] @ l @ LR)
    out.append(Clip(A, 'idle', 2.0, True, lean=w(1, c=1), hd=w(2, ph=-.6), hy=w(3, ph=.7), more=deco(lambda t: rx(w(3, ph=-1)(t)) @ base, w(.06, c=1), w(9), w(.06, ph=.6, c=1), w(.05, ph=1.2, c=1)),
        mats=dict(right_arm=lambda t: rx(w(1.2, ph=-.4)(t)) @ r, left_arm=lambda t: rx(w(3, ph=-.4)(t)) @ l, staff=lambda t: rz(w(.8)(t)) @ st)))
    L = 1.0; s = lambda *a, **k: wave(L, *a, **k)
    out.append(Clip(A, 'move', L, True, wind=lambda t: 7, fr=swing(0, 2.6, L), fl=swing(.5, 2.6, L), lr=lift(0, .7, L), ll=lift(.5, .7, L), lean=s(1, 2, 0, 6), yaw=s(4, 1, 1.3), roll=s(1.6, 1, 0), hd=s(1.5, 2, 1, -3), hy=s(-3, 1, 1.3), more=deco(lambda t: rx(s(12, 1, .4, -6)(t)) @ base, lambda t: 1, s(12), lambda t: 1, lambda t: 1),
        mats=dict(right_arm=lambda t: rx(s(7, 1, 1.4, 14)(t)) @ r, left_arm=lambda t: rx(s(-16, 1, 1.4, 4)(t)) @ l, staff=lambda t: rx(s(6, 1, 1.4, 5)(t)) @ st)))
    # ---- 回復: 杖を掲げ (0.35 秒)、灯が大きく光って結晶片が回る
    glow = lambda t: bump(.2, .42, .72, .96, t); ln = T((0, 0), (.18, 7), (.4, -8), (.68, -8), (1, 0)); up = lambda t: rx(num(ln(t)))
    out.append(Clip(A, 'heal', 1.0, lean=ln, z=T((0, 0), (.4, -.6), (.7, -.6), (1, 0)), hd=T((0, 0), (.18, 8), (.42, -14), (.7, -14), (1, 0)), roll=T((0, 0), (.4, 3), (.7, 3), (1, 0)), fl=T((0, 0), (.4, -1.4), (.7, -1.4), (1, 0)),
        more=deco(lambda t: rx(10 * math.sin(t * 2 * math.pi * 1.5) * (1 - t)) @ base, lambda t: 1 + .55 * glow(t) * (1 + .1 * math.sin(t * 40)), lambda t: 360 * ease(.12, .95, t), lambda t: 1 + .55 * glow(t), lambda t: 1 + .22 * glow(t)),
        mats=dict(right_arm=QT((0, r), (.16, rx(-6) @ r), (.36, turn(unit(r @ np.array([0, -1., 0])), unit([.55, .6, -.6])) @ r), (.7, turn(unit(r @ np.array([0, -1., 0])), unit([.55, .62, -.58])) @ r), (1, r)),
                  staff=QT((0, st), (.16, rx(6) @ st), (.38, rx(-8) @ rot((-4, 0, -4))), (.7, rx(-8) @ rot((-4, 0, -4))), (1, st)),
                  left_arm=QT((0, l), (.2, A.arm('left', (.25, -.9, .2))), (.42, A.arm('left', (.65, -.25, -.7))), (.7, A.arm('left', (.65, -.2, -.7))), (1, l)))))
    out.append(Clip(A, 'hurt', .35, lean=T((0, 0), (.07, -14), (.2, 4), (.35, 0)), yaw=T((0, 0), (.07, 9), (.22, -2), (.35, 0)), z=T((0, 0), (.08, 1.4), (.2, 1), (.35, 0)), hd=T((0, 0), (.07, -13), (.2, 7), (.35, 0)), hy=T((0, 0), (.07, -9), (.35, 0)), fl=T((0, 0), (.08, .6), (.35, 0)),
        more=lamp(lambda t: rx(16 * math.sin(t / .35 * 2 * math.pi) * (1 - t / .35)) @ base), mats=dict(right_arm=QT((0, r), (.08, rx(9) @ r), (.35, r)), staff=QT((0, st), (.08, rx(-7) @ st), (.35, st)), left_arm=QT((0, l), (.08, A.arm('left', (.6, -.75, -.4))), (.35, l)))))
    return make(M, out)
