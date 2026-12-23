"""前衛・射手・重装・支援のアニメーション。向きは胴基準で (右+ 上+ 前-)。腕の向きだけは左右とも外側が +。"""
from motion import *
from motion import m2q, q2m
from anim_small import slerp                                                            # 晶石の霊廟と共通

def blend(a, b, u): return q2m(slerp(m2q(a), m2q(b), u))
def flick(L, loop, names, amp=.12, k=2, sway=5, boost=None):
    """炎のゆらぎ。boost(t): 技の間の大きさ"""
    def f(t, o, v):
        e = 1 if loop else math.sin(math.pi * min(1, t / L))
        for i, n in enumerate(names):
            p = 2 * math.pi * k * t / L + 2.1 * i; g = boost(t) if boost else 1
            o[n] = (rz(sway * e * math.sin(p)) @ rx(-.35 * v['lean'] - .5 * v['wind']), None, np.array([1 + (g - 1) * .5, g * (1 + amp * e * math.sin(2 * p + 1) - (0 if not loop else 0)), 1 + (g - 1) * .5]))
    return f

def soldier(M):
    A = Actor(M, weapons=dict(mace=('right_arm', (0, 1, 0), (0, 0, -1)), shield=('left_arm', (0, 0, -1), (0, 1, 0)))); r, l, mc, sh = (A.rest(b) for b in ('right_arm', 'left_arm', 'mace', 'shield')); out = []; FL = ('flame_head', 'flame_right', 'flame_left')
    w = lambda *a, **k: wave(2.0, *a, **k)
    out.append(Clip(A, 'idle', 2.0, True, lean=w(1.2), hd=w(1.6, ph=-.6), hy=w(3, ph=.8), more=flick(2.0, True, FL, k=2), mats=dict(right_arm=lambda t: rz(w(1.6, ph=-.5, c=1.5)(t)) @ rx(w(2)(t)) @ r, left_arm=lambda t: rz(-w(1.2, ph=-.5)(t)) @ l)))
    L = .8; s = lambda *a, **k: wave(L, *a, **k)
    out.append(Clip(A, 'walk', L, True, wind=lambda t: 14, fr=swing(0, 2.5, L), fl=swing(.5, 2.5, L), lr=lift(0, .8, L), ll=lift(.5, .8, L), lean=s(1.2, 2, 0, 6), yaw=s(6, 1, 1.3), roll=s(2.4, 1, 0), hd=s(1.5, 2, 1, -4), hy=s(-5, 1, 1.3), more=flick(L, True, FL, k=1),
        mats=dict(right_arm=lambda t: rz(9) @ rx(s(16, 1, 1.4, 10)(t)) @ r, left_arm=lambda t: rx(s(-6, 1, 1.4, 8)(t)) @ l, shield=lambda t: rx(s(-3, 1, 1.4, 5)(t)) @ sh)))
    # ---- 槌を頭上へ振りかぶり、踏み込んで叩き落とす (0.40 秒)。盾は脇へ開く
    aim = lambda d, e: A.aim('mace', d, e); H = .4
    out.append(Clip(A, 'attack', .8, yaw=T((0, 0), (.22, -26), (.28, -28), (H, 20, 'hit'), (.52, 22), (.8, 0)), lean=T((0, 0), (.22, -10), (.28, -11), (H, 24, 'hit'), (.52, 22), (.8, 0)), roll=T((0, 0), (.24, 6), (H, -4), (.8, 0)), z=T((0, 0), (.26, 1), (H, -3), (.54, -3), (.8, 0)),
        fr=T((0, 0), (.8, 0)), fl=T((0, 0), (.18, 0), (H - .03, -4.4), (.54, -4.4), (.72, 0), (.8, 0)), ll=T((0, 0), (.18, 0), (.28, 1.2), (H - .03, 0), (.54, 0), (.63, .7), (.72, 0), (.8, 0)), hy=T((0, 0), (.26, 22), (H, -12), (.8, 0)), hd=T((0, 0), (.26, 4), (H, -12), (.8, 0)), more=flick(.8, False, FL, k=3, sway=8),
        mats=dict(right_arm=QT((0, r), (.12, A.arm('right', (.8, -.1, -.5))), (.24, A.arm('right', (.55, .85, .15))), (.28, A.arm('right', (.5, .9, .25))), (.34, A.arm('right', (.2, .5, -.9)), 'lin'), (H, A.arm('right', (-.1, -.3, -.95)), 'hit'), (.52, A.arm('right', (-.12, -.36, -.92))), (.8, r)),
                  mace=QT((0, mc), (.12, aim((.7, .5, -.4), (0, 1, 0))), (.24, aim((.2, .75, .7), (0, .7, -.7))), (.28, aim((.15, .6, .85), (0, .85, -.6))), (.34, aim((.05, .8, -.7), (0, -.7, -.8)), 'lin'), (H, aim((-.2, -.18, -.97), (0, -.97, .18)), 'hit'), (.52, aim((-.22, -.24, -.95), (0, -.95, .24))), (.8, mc)),
                  shield=QT((0, sh), (.26, rx(4) @ ry(-14) @ sh), (H, rx(-14) @ ry(28) @ sh), (.54, rx(-14) @ ry(26) @ sh), (.8, sh)),
                  left_arm=QT((0, l), (.26, A.arm('left', (.2, -.85, -.5))), (H, A.arm('left', (.7, -.75, .15))), (.54, A.arm('left', (.65, -.8, .1))), (.8, l)))))
    out.append(Clip(A, 'hurt', .35, lean=T((0, 0), (.07, -16), (.2, 4), (.35, 0)), yaw=T((0, 0), (.07, 12), (.22, -2), (.35, 0)), roll=T((0, 0), (.07, 5), (.35, 0)), z=T((0, 0), (.08, 1.6), (.2, 1.2), (.35, 0)), hd=T((0, 0), (.07, -14), (.2, 7), (.35, 0)), hy=T((0, 0), (.07, -10), (.35, 0)), fl=T((0, 0), (.08, .6), (.35, 0)), more=flick(.35, False, FL, k=1, sway=12),
        mats=dict(right_arm=QT((0, r), (.08, A.arm('right', (.75, -.75, -.4))), (.35, r)), left_arm=QT((0, l), (.08, A.arm('left', (.65, -.75, -.3))), (.35, l)))))
    return make(M, out)

def archer(M):
    B = M.bones; A = Actor(M, weapons=dict(bow=('left_arm', (0, 1, 0), (0, 0, 1))), hang=dict(quiver=('free', .25), cloak=('back', .8))); r, l, bw = A.rest('right_arm'), A.rest('left_arm'), A.rest('bow'); out = []
    SH = {n: np.array(B[f'{n}_arm']['origin'], float) for n in ('right', 'left')}; GR = np.array(B['bow']['origin'], float); HAND = dict(right=GR * [-1, 1, 1] - SH['right'], left=GR - SH['left']); tip = np.array(B['string_a']['origin'], float) - GR; mid = np.array([0, 0, tip[2]])
    NO = np.array(B['arrow']['origin'], float); AR = rot(B['arrow']['rot']); L0 = {q: max(c['z'][1] - c['a'][1] for c in M.cubes if c['bone'] == 'string_' + q) for q in 'ab'}
    def link(larm, bow, rarm, hold=lambda t: 1, arrow=None):
        """弦と矢を両手に合わせる。hold: 右手が弦を持っている度合い"""
        def f(t, o, v):
            W, k = bow(t), hold(t); g = SH['left'] + larm(t) @ HAND['left']; h = SH['right'] + rarm(t) @ HAND['right']; n = mid * (1 - k) + (W.T @ (h - g)) * k
            if arrow and arrow.get('twang'): n = n + np.array([0, 0, 1]) * (1 - k) * arrow['twang'](t)
            for q, s in (('a', 1), ('b', -1)): d = n - tip * [1, s, 1]; o[f'string_{q}'] = (turn(np.array([0, -s, 0.]), unit(d)), None, np.array([1, np.linalg.norm(d) / L0[q], 1]))
            nk = g + W @ n; R = turn(np.array([0, -1., 0]), unit(g + W @ np.array([0, .5, 0]) - nk)); p, s = nk, 1.
            if arrow: p, R, s = arrow['at'](t, nk, R, h, W, g)
            o['arrow'] = (R, p - NO, np.ones(3) * s)
        return f
    def simple(name, L, ra, la, bo, loop=False, **k): return Clip(A, name, L, loop, more=link(la, bo, ra), mats=dict(right_arm=ra, left_arm=la, bow=bo), **k)
    w = lambda *a, **k: wave(2.0, *a, **k); same = lambda f: (lambda t: f(t) @ r, lambda t: f(t) @ l, lambda t: f(t) @ bw)            # 両腕と弓をいっしょに動かす
    out.append(simple('idle', 2.0, *same(lambda t: rx(w(1.6, ph=-.5)(t))), loop=True, lean=w(1.1), hd=w(1.6, ph=-.6), hy=w(6, ph=.6), yaw=w(1.5, ph=.4)))
    L = .8; s = lambda *a, **k: wave(L, *a, **k)
    out.append(simple('walk', L, *same(lambda t: rz(s(1.5, 1, .5)(t)) @ rx(s(2.5, 2, 1, -3)(t))), loop=True, wind=lambda t: 8, fr=swing(0, 2.4, L), fl=swing(.5, 2.4, L), lr=lift(0, .8, L), ll=lift(.5, .8, L), lean=s(1.2, 2, 0, 7), yaw=s(5, 1, 1.3), roll=s(2, 1, 0), hd=s(1.5, 2, 1, -5), hy=s(-4, 1, 1.3)))
    # ---- 射る: 構えを起こす -> 引き絞る -> 放つ (0.75 秒) -> 矢筒から次の矢 -> つがえて元の構え
    REL, E = .75, 1.6; ry_ = T((0, 0), (.32, -28), (.82, -28), (1.2, 0), (E, 0)); yw = T((0, 0), (.32, -30), (.7, -34), (.82, -31), (1.2, 0), (E, 0)); ln = T((0, 0), (.3, -2), (.72, -3), (.82, 1), (1.1, 3), (E, 0)); tot = lambda t: num(ry_(t)) + num(yw(t))
    BODY = lambda t: ry(tot(t)) @ rx(-num(ln(t))); fw = lambda t: BODY(t).T @ np.array([0, 0, -1.]); up = lambda t: BODY(t).T @ np.array([.16, 1, 0.]); wl = lambda t: bump(0, .32, .84, 1.2, t)
    larm = lambda t: blend(l, turn(unit(HAND['left']), unit(fw(t) + .03 * up(t))), wl(t)); bow = lambda t: blend(bw, frame(up(t), -fw(t)) @ frame((0, 1, 0), (0, 0, 1)).T, wl(t)); g_ = lambda t: SH['left'] + larm(t) @ HAND['left']; nock0 = lambda t: g_(t) + bow(t) @ mid
    pull = T((0, .75), (.35, .6), (.62, 1), (REL, 1.05), (E, 1.05)); draw = lambda t: turn(unit(HAND['right']), unit(nock0(t) - fw(t) * 4.6 * num(pull(t)) + [0, .4, 0] - SH['right'])); to0 = turn(unit(HAND['right']), unit(nock0(1.36) - SH['right'])); side = A.arm('right', (.95, -.15, -.35))
    back = QT((REL, draw(REL)), (REL + .08, side), (.98, A.arm('right', (.42, .8, .5))), (1.06, A.arm('right', (.42, .85, .42))), (1.2, A.arm('right', (.5, .5, -.7))), (1.36, to0), (E, r)); rarm = lambda t: blend(r, draw(t), ease(0, .28, t)) if t <= REL else back(t)
    QN = SH['right'] + A.arm('right', (.42, .85, .42)) @ HAND['right']; QR = rot(B['quiver']['rot'])
    def at(t, nk, R, h, W, g):
        if t <= REL: return nk, R, 1.
        if t < REL + .06: return nock0(REL) + fw(REL) * min(26, (t - REL) * 420), turn(np.array([0, -1., 0]), fw(REL)), 1.
        if t < 1.03: return QN, QR, 0.
        k = ease(1.3, 1.36, t); return h * (1 - k) + nk * k, blend(blend(QR, turn(np.array([0, -1., 0]), unit([-.5, -.3, -.8])), ease(1.08, 1.26, t)), R, ease(1.24, 1.36, t)), 1.
    hold = lambda t: 1. if t <= REL else 0. if t < 1.36 else 1.; tw = lambda t: .9 * math.sin((t - REL) * 60) * math.exp(-(t - REL) * 14) if t > REL else 0
    out.append(Clip(A, 'shoot', E, more=link(larm, bow, rarm, hold, dict(at=at, twang=tw)), ryaw=ry_, yaw=yw, lean=ln, hy=lambda t: -tot(t), hd=T((0, 0), (.3, 2), (.9, 0), (1.06, 5), (E, 0)), hr=T((0, 0), (.35, -4), (.75, -5), (1.0, 0), (E, 0)), z=T((0, 0), (REL, 0), (.8, .6), (1.1, 0), (E, 0)),
        fr=T((0, 0), (.08, 0), (.28, 1.9), (.95, 1.9), (1.2, 0), (E, 0)), fl=T((0, 0), (.05, 0), (.25, -1.9), (.95, -1.9), (1.2, 0), (E, 0)), mats=dict(right_arm=rarm, left_arm=larm, bow=bow)))
    j = QT((0, I3), (.08, rx(-14) @ rz(4)), (.35, I3)); out.append(simple('hurt', .35, *same(j), lean=T((0, 0), (.07, -16), (.2, 4), (.35, 0)), yaw=T((0, 0), (.07, -13), (.22, 2), (.35, 0)), roll=T((0, 0), (.07, -5), (.35, 0)), z=T((0, 0), (.08, 1.7), (.2, 1.3), (.35, 0)), hd=T((0, 0), (.07, -14), (.2, 7), (.35, 0)), hy=T((0, 0), (.07, 11), (.35, 0)), fl=T((0, 0), (.08, .6), (.35, 0))))
    return make(M, out)

def golem(M):
    W = {f'{n}_forearm': (f'{n}_arm', (0, -1, 0), (0, 0, -1)) for n in ('right', 'left')}; A = Actor(M, weapons=W); up = lambda n, d, tw=0: A.arm(n, d, tw); R = {b: A.rest(b) for n in ('right', 'left') for b in (f'{n}_arm', f'{n}_forearm')}; out = []
    def glow(f): return lambda t, o, v: o.__setitem__('heart', (I3, None, np.array([1, 1, 1]) * f(t)))
    w = lambda *a, **k: wave(2.4, *a, **k); sg = dict(right=1, left=-1)
    m = {}
    for n, s in sg.items(): m[f'{n}_arm'] = (lambda n, s: lambda t: rz(s * w(1.5, ph=-.5, c=1)(t)) @ rx(w(2)(t)) @ R[f'{n}_arm'])(n, s); m[f'{n}_forearm'] = (lambda n: lambda t: rx(w(3, ph=-.8, c=1)(t)) @ R[f'{n}_forearm'])(n)
    out.append(Clip(A, 'idle', 2.4, True, lean=w(1.3, c=1), roll=w(.8, ph=.9), hd=w(1.5, ph=-.8), hy=w(4, ph=.4), more=glow(w(.04, 2, c=1.02)), mats=m))
    L = 1.1; q = lambda *a, **k: wave(L, *a, **k); m = {}
    for n, s in sg.items(): m[f'{n}_arm'] = (lambda n, s: lambda t: rx(q(18 * s, 1, 1.5, 4)(t)) @ R[f'{n}_arm'])(n, s); m[f'{n}_forearm'] = (lambda n, s: lambda t: rx(q(24 * s, 1, 1.1, 16)(t)) @ R[f'{n}_forearm'])(n, s)
    out.append(Clip(A, 'walk', L, True, fr=swing(0, 2.8, L, .56), fl=swing(.5, 2.8, L, .56), lr=lift(0, 1.5, L, .56), ll=lift(.5, 1.5, L, .56), x=q(-1, 1, .2), lean=q(2, 2, .4, 7), yaw=q(9, 1, 1.3), roll=q(5, 1, 0), hd=q(2, 2, 1.4, -4), hy=q(-6, 1, 1.3), mats=m))
    # ---- 右の拳を大きく引き、体ごと打ち下ろす (0.55 秒)。胸の炉が明るくなる
    H, E = .55, 1.1; k = dict(yaw=T((0, 0), (.32, -38), (.42, -42), (H, 30, 'hit'), (.7, 33), (E, 0)), lean=T((0, 0), (.32, -6), (.42, -8), (H, 28, 'hit'), (.7, 27), (E, 0)), roll=T((0, 0), (.4, 8), (H, -8), (.7, -8), (E, 0)), z=T((0, 0), (.4, 1.4), (H, -4), (.72, -4), (E, 0)),
        fr=T((0, 0), (.1, 0), (.3, 2), (.8, 2), (1.0, 0), (E, 0)), fl=T((0, 0), (.32, 0), (H - .03, -4.6), (.78, -4.6), (1.0, 0), (E, 0)), ll=T((0, 0), (.32, 0), (.43, 1.8), (H - .03, 0), (.78, 0), (.9, 1), (1.0, 0), (E, 0)), hy=T((0, 0), (.4, 30), (H, -20), (.7, -20), (E, 0)), hd=T((0, 0), (.4, 4), (H, -14), (.7, -12), (E, 0)))
    r, f, l, g = R['right_arm'], R['right_forearm'], R['left_arm'], R['left_forearm']
    out.append(Clip(A, 'attack', E, more=glow(lambda t: 1 + .14 * bump(.1, .4, .62, .95, t)), mats=dict(right_arm=QT((0, r), (.2, up('right', (.85, -.3, .2))), (.36, up('right', (.75, .5, .45))), (.42, up('right', (.7, .6, .5))), (.49, up('right', (.4, .2, -.9)), 'lin'), (H, up('right', (-.15, -.45, -.88)), 'hit'), (.7, up('right', (-.18, -.5, -.85))), (E, r)),
        right_forearm=QT((0, f), (.2, up('right', (.4, .1, -.9))), (.36, up('right', (-.1, .95, -.3))), (.42, up('right', (-.1, .98, -.1))), (.49, up('right', (0, .4, -.9)), 'lin'), (H, up('right', (-.25, -.62, -.75)), 'hit'), (.7, up('right', (-.25, -.65, -.7))), (E, f)),
        left_arm=QT((0, l), (.4, up('left', (.35, -.6, -.7))), (H, up('left', (.7, -.65, .35))), (.72, up('left', (.65, -.7, .3))), (E, l)), left_forearm=QT((0, g), (.4, up('left', (-.2, .2, -.95))), (H, up('left', (.45, -.85, -.1))), (.72, up('left', (.4, -.9, -.1))), (E, g))), **k))
    out.append(Clip(A, 'hurt', .4, lean=T((0, 0), (.08, -10), (.24, 4), (.4, 0)), yaw=T((0, 0), (.08, 10), (.26, -2), (.4, 0)), roll=T((0, 0), (.08, 4), (.4, 0)), z=T((0, 0), (.1, 1.1), (.4, 0)), fl=T((0, 0), (.1, .5), (.4, 0)), hd=T((0, 0), (.08, -12), (.24, 6), (.4, 0)), more=glow(lambda t: 1 + .1 * math.sin(math.pi * t / .4) ** 2),
        mats=dict(right_arm=QT((0, r), (.09, up('right', (.4, -.85, -.3))), (.4, r)), left_arm=QT((0, l), (.09, up('left', (.45, -.85, -.35))), (.4, l)), right_forearm=QT((0, f), (.09, up('right', (.2, -.7, -.75))), (.4, f)), left_forearm=QT((0, g), (.09, up('left', (.2, -.7, -.75))), (.4, g)))))
    return make(M, out)

from anim_small import acolyte                                                          # 骨組みと名前が同じなので、動きは共通
