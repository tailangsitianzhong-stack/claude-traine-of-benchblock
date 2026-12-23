"""前衛・射手・重装・支援のアニメーション。向きは胴基準で (右+ 上+ 前-)。腕の向きだけは左右とも外側が +。"""
from motion import *
from motion import m2q, q2m
import ember_small
from ember_small import blend

def sparks(names, L, loop, n=2, boost=None):
    """稲妻の明滅: 途切れる瞬間を決めて、大きさを一瞬だけ 0 にする。boost(t): 技の間の大きさ。始めと終わりは必ず 1"""
    def f(t, o, v):
        g = boost(t) if boost else 1
        for i, b in enumerate(names):
            s = 1.
            for k in range(n): c = (k + .3 + .37 * ((i * .618) % 1)) * L / n; w = min(.09, .16 * L / n); s *= 1 - bump(c - w, c - w + .03, c + w - .03, c + w, t)
            o[b] = (I3, None, np.ones(3) * max(.01, s * g))
    return f
def both(*fs): return lambda t, o, v: [f(t, o, v) for f in fs if f]

def soldier(M):
    A = Actor(M, weapons=dict(sword=('right_arm', (0, 1, 0), (0, 0, -1))), hang=dict(cloth_front=('front', .6), cloth_back=('back', .6), cloth_right=('side', .5), cloth_left=('side', .5), scabbard=('free', .3))); r, l, sw = (A.rest(b) for b in ('right_arm', 'left_arm', 'sword')); out = []; SP = ('spark_a', 'spark_b')
    RB = {b: rot(M.bones[b]['rot']) for b in ('ribbon_a', 'ribbon_a2', 'ribbon_b', 'ribbon_b2')}
    def rib(L, loop, k=1, amp=9, lift=0):
        def f(t, o, v):
            e = 1 if loop else math.sin(math.pi * min(1, t / L))
            for i, (b, R) in enumerate(RB.items()): p = 2 * math.pi * k * t / L - 1.1 * i; o[b] = (ry(amp * e * math.sin(p)) @ rx(amp * .5 * e * math.sin(p + 1) - (0 if '2' in b else v['lean'] * .7 + v['hd'] * -.6) + lift * e) @ R, None, None)
        return f
    w = lambda *a, **k: wave(2.0, *a, **k)
    out.append(Clip(A, 'idle', 2.0, True, lean=w(1.2), hd=w(1.6, ph=-.6), hy=w(3, ph=.8), more=both(sparks(SP, 2.0, True), rib(2.0, True)), mats=dict(right_arm=lambda t: rz(w(1.6, ph=-.5)(t)) @ rx(w(2)(t)) @ r, left_arm=lambda t: rz(-w(1.4, ph=-.5)(t)) @ l)))
    L = .8; s = lambda *a, **k: wave(L, *a, **k)
    out.append(Clip(A, 'walk', L, True, wind=lambda t: 8, fr=swing(0, 2.9, L), fl=swing(.5, 2.9, L), lr=lift(0, .9, L), ll=lift(.5, .9, L), lean=s(1.2, 2, 0, 9), yaw=s(6, 1, 1.3), roll=s(2.2, 1, 0), hd=s(1.5, 2, 1, -6), hy=s(-5, 1, 1.3), more=both(sparks(SP, L, True, 1), rib(L, True, 1, 12, 6)),
        mats=dict(right_arm=lambda t: rx(s(12, 1, 1.4, -6)(t)) @ r, sword=lambda t: rx(s(5, 1, 1.4, 13)(t)) @ sw, left_arm=lambda t: rx(s(-18, 1, 1.4, 4)(t)) @ l)))
    # ---- 袈裟斬り: 右肩の上へ振りかぶり、踏み込んで左下まで斬り抜く (0.36 秒)
    aim = lambda d, e: A.aim('sword', d, e); H = .36; E = .8
    out.append(Clip(A, 'attack', E, yaw=T((0, 0), (.2, -34), (.26, -37), (H, 20, 'hit'), (.48, 30), (E, 0)), lean=T((0, 0), (.2, -7), (.26, -8), (H, 22, 'hit'), (.48, 22), (E, 0)), roll=T((0, 0), (.24, 6), (H, -5), (.5, -5), (E, 0)), z=T((0, 0), (.24, 1), (H, -4), (.52, -4), (E, 0)),
        fl=T((0, 0), (.16, 0), (H - .03, -5), (.52, -5), (.7, 0), (E, 0)), ll=T((0, 0), (.16, 0), (.25, 1.3), (H - .03, 0), (.52, 0), (.61, .8), (.7, 0), (E, 0)), hy=T((0, 0), (.24, 30), (H, -14), (.5, -20), (E, 0)), hd=T((0, 0), (.24, 3), (H, -11), (E, 0)),
        more=both(sparks(SP, E, False, 2, lambda t: 1 + .7 * bump(.18, .3, .44, .64, t)), rib(E, False, 2, 20)),
        mats=dict(right_arm=QT((0, r), (.1, A.arm('right', (.85, -.1, -.45))), (.2, A.arm('right', (.8, .6, .2))), (.26, A.arm('right', (.78, .66, .3))), (.31, A.arm('right', (.25, .45, -.9)), 'lin'), (H, A.arm('right', (-.25, -.25, -.93)), 'hit'), (.48, A.arm('right', (-.6, -.55, -.6))), (E, r)),
                  sword=QT((0, sw), (.1, aim((.75, .6, -.3), (.3, -.3, -.9))), (.2, aim((.3, .85, .45), (.2, .5, -.9))), (.26, aim((.3, .65, .7), (.1, .7, -.7))), (.31, aim((.35, .75, -.75), (-.5, -.5, -.7)), 'lin'), (H, aim((-.35, -.25, -.95), (-.6, -.75, .2)), 'hit'), (.48, aim((-.85, -.22, -.4), (-.4, -.3, .85))), (.64, aim((.35, .15, -.95), (-.3, -.95, .1))), (E, sw)),
                  left_arm=QT((0, l), (.22, A.arm('left', (.15, -.75, -.65))), (H, A.arm('left', (.75, -.65, .3))), (.52, A.arm('left', (.7, -.7, .3))), (E, l)))))
    out.append(Clip(A, 'hurt', .35, lean=T((0, 0), (.07, -16), (.2, 4), (.35, 0)), yaw=T((0, 0), (.07, 12), (.22, -2), (.35, 0)), roll=T((0, 0), (.07, 5), (.35, 0)), z=T((0, 0), (.08, 1.6), (.2, 1.2), (.35, 0)), hd=T((0, 0), (.07, -14), (.2, 7), (.35, 0)), hy=T((0, 0), (.07, -10), (.35, 0)), fl=T((0, 0), (.08, .6), (.35, 0)), more=rib(.35, False, 1, 18),
        mats=dict(right_arm=QT((0, r), (.08, A.arm('right', (.75, -.7, -.35))), (.35, r)), left_arm=QT((0, l), (.08, A.arm('left', (.65, -.7, -.45))), (.35, l)))))
    return make(M, out)

def archer(M):
    """弓の扱いは熾火の射手と同じ仕組み。稲妻の明滅を足し、引き絞る間だけ弓の稲妻を大きくする"""
    def mk(M, clips, **k):
        for c in clips: c.more = both(c.more, sparks(('spark_a', 'spark_b'), c.L, c.loop, 2 if c.L > 1 else 1, (lambda t: 1 + .8 * bump(.3, .7, .74, .95, t)) if c.name == 'shoot' else None))
        return make(M, clips, **k)
    keep = ember_small.make; ember_small.make = mk
    try: return ember_small.archer(M)
    finally: ember_small.make = keep

def golem(M):
    W = {f'{n}_forearm': (f'{n}_arm', (0, -1, 0), (0, 0, -1)) for n in ('right', 'left')}; A = Actor(M, weapons=W); up = lambda n, d, tw=0: A.arm(n, d, tw); R = {b: A.rest(b) for n in ('right', 'left') for b in (f'{n}_arm', f'{n}_forearm')}; out = []; SP = ('spark_r', 'spark_l')
    def heart(spin, big): return lambda t, o, v: o.__setitem__('heart', (I3, None, np.array([1, 1, 1]) * big(t)))
    w = lambda *a, **k: wave(2.4, *a, **k); sg = dict(right=1, left=-1); m = {}
    for n, s in sg.items(): m[f'{n}_arm'] = (lambda n, s: lambda t: rz(s * w(1.5, ph=-.5, c=1)(t)) @ rx(w(2)(t)) @ R[f'{n}_arm'])(n, s); m[f'{n}_forearm'] = (lambda n: lambda t: rx(w(3, ph=-.8, c=1)(t)) @ R[f'{n}_forearm'])(n)
    out.append(Clip(A, 'idle', 2.4, True, lean=w(1.3, c=1), roll=w(.8, ph=.9), hd=w(1.5, ph=-.8), hy=w(4, ph=.4), more=both(heart(None, w(.03, 2, c=1.01)), sparks(SP, 2.4, True, 3)), mats=m))
    L = 1.1; q = lambda *a, **k: wave(L, *a, **k); m = {}
    for n, s in sg.items(): m[f'{n}_arm'] = (lambda n, s: lambda t: rz(s * 3) @ rx(q(17 * s, 1, 1.5, 4)(t)) @ R[f'{n}_arm'])(n, s); m[f'{n}_forearm'] = (lambda n, s: lambda t: rx(q(22 * s, 1, 1.1, 14)(t)) @ R[f'{n}_forearm'])(n, s)
    out.append(Clip(A, 'walk', L, True, fr=swing(0, 3, L, .56), fl=swing(.5, 3, L, .56), lr=lift(0, 1.6, L, .56), ll=lift(.5, 1.6, L, .56), x=q(-1.1, 1, .2), lean=q(2, 2, .4, 7), yaw=q(9, 1, 1.3), roll=q(5, 1, 0), hd=q(2, 2, 1.4, -4), hy=q(-6, 1, 1.3), more=sparks(SP, L, True, 2), mats=m))
    # ---- 両の拳を頭上で合わせ、避雷針に雷を集めて叩き落とす (0.60 秒)。足元に稲妻が走る
    H, E = .6, 1.2; k = dict(lean=T((0, 0), (.3, -12), (.46, -14), (H, 32, 'hit'), (.78, 30), (E, 0)), z=T((0, 0), (.4, 1.2), (H, -3), (.8, -3), (E, 0)), fr=T((0, 0), (.14, 0), (.32, 1.4), (.88, 1.4), (1.08, 0), (E, 0)), fl=T((0, 0), (.36, 0), (H - .03, -4.4), (.84, -4.4), (1.08, 0), (E, 0)), ll=T((0, 0), (.36, 0), (.47, 1.8), (H - .03, 0), (.84, 0), (.97, 1), (1.08, 0), (E, 0)), hd=T((0, 0), (.4, -6), (H, -16), (.78, -14), (E, 0)))
    m = {}
    for n in sg:
        a, f = R[f'{n}_arm'], R[f'{n}_forearm']
        m[f'{n}_arm'] = QT((0, a), (.18, up(n, (.6, -.2, -.8))), (.36, up(n, (.86, .5, -.42))), (.46, up(n, (.88, .56, -.3))), (.53, up(n, (.3, .45, -.87)), 'lin'), (H, up(n, (.12, -.45, -.9)), 'hit'), (.78, up(n, (.12, -.5, -.86))), (E, a))
        m[f'{n}_forearm'] = QT((0, f), (.18, up(n, (.05, .4, -.9))), (.36, up(n, (-.42, .9, .0))), (.46, up(n, (-.42, .9, .18))), (.53, up(n, (-.28, .55, -.8)), 'lin'), (H, up(n, (-.18, -.72, -.66)), 'hit'), (.78, up(n, (-.18, -.75, -.62))), (E, f))
    def fx(t, o, v): o['fx_quake'] = flash(M, 'fx_quake', 3, (0, 0, -17), H, .3, t)
    out.append(Clip(A, 'attack', E, more=both(heart(None, lambda t: 1 + .13 * bump(.1, .44, .66, 1.0, t)), sparks(SP, E, False, 4, lambda t: 1 + .9 * bump(.15, .42, .58, .8, t)), fx), mats=m, **k))
    r, f, l, g = (R[b] for b in ('right_arm', 'right_forearm', 'left_arm', 'left_forearm'))
    out.append(Clip(A, 'hurt', .4, lean=T((0, 0), (.08, -10), (.24, 4), (.4, 0)), yaw=T((0, 0), (.08, 10), (.26, -2), (.4, 0)), roll=T((0, 0), (.08, 4), (.4, 0)), z=T((0, 0), (.1, 1.1), (.4, 0)), fl=T((0, 0), (.1, .5), (.4, 0)), hd=T((0, 0), (.08, -12), (.24, 6), (.4, 0)), more=heart(None, lambda t: 1 + .1 * math.sin(math.pi * t / .4) ** 2),
        mats=dict(right_arm=QT((0, r), (.09, up('right', (.4, -.85, -.3))), (.4, r)), left_arm=QT((0, l), (.09, up('left', (.45, -.85, -.35))), (.4, l)), right_forearm=QT((0, f), (.09, up('right', (.25, -.75, -.7))), (.4, f)), left_forearm=QT((0, g), (.09, up('left', (.25, -.75, -.7))), (.4, g)))))
    return make(M, out)

def flash(M, b, K, at, on, dur, t, again=.1):
    """落雷: on で一瞬に立ち、1度途切れてもう1度光り、細りながら消える。K: 隠している縮尺の逆数"""
    o = np.array(M.bones[b]['origin']); u = t - on; w = 0 if u < 0 or u > dur else min(1, u / .03) * (1 - .85 * bump(again - .03, again, again + .01, again + .04, u)) * (1 - ease(dur * .55, dur, u)); s = K * w
    y = K * (min(1, u / .03) if u >= 0 else 0) * (1 if u < dur else 0); return (I3, np.array(at, float) - o, np.array([s, y, s]) if s > 1e-3 else np.zeros(3))

def acolyte(M):
    A = Actor(M, weapons=dict(staff=('right_arm', (0, 1, 0), (0, 0, -1))), hang=dict(robe_front=('front', .8), robe_back=('back', .8), robe_right=('side', .8), robe_left=('side', .8), cape=('back', 1.1))); r, l, st = A.rest('right_arm'), A.rest('left_arm'), A.rest('staff'); out = []; SP = ('spark_staff', 'spark_cell', 'spark_hand'); body = np.array(M.bones['body']['origin'], float); G = {b: np.array(M.bones[b]['origin'], float) for b in ('gem_a', 'gem_b')}
    def deco(L, loop, spin, light, orbit, bob=.8, boost=None, fall=lambda t: 0):
        """杖の宝石の回転、浮く宝石 (orbit: まわりを回る角度)、頭巾の先、稲妻の角"""
        sp = sparks(SP, L, loop, 2 if L > 1.5 else 1, boost); cyc = lambda k, p: math.sin(2 * math.pi * k * t_[0] / L + p) if loop else math.sin(math.pi * min(1, t_[0] / L) * 2 * k); t_ = [0]
        def f(t, o, v):
            t_[0] = t; sp(t, o, v); o['staff_light'] = (ry(spin(t)), None, np.ones(3) * light(t)); o['hood_tip'] = (rz(3 * cyc(1, -.8)) @ rx(-.5 * v['lean'] - .5 * v['hd'] + 3 * cyc(1, 0) + v['wind'] * -.8), None, None); o['spark_horn'] = (I3, None, np.array([1, 1 + .06 * cyc(2, 1), 1]))
            for i, (b, p) in enumerate(G.items()): R = ry(orbit(t)); q = R @ (p - body) + body - p; o[b] = (ry(-orbit(t)) @ ry(12 * cyc(1, i)) if orbit(t) == 0 or loop else ry(0), q + [0, bob * cyc(1, 1.7 * i), 0], np.ones(3) * (1 + .5 * (light(t) - 1)))
        return f
    L = 2.4; w = lambda *a, **k: wave(2.4, *a, **k); n0 = lambda t: 0
    out.append(Clip(A, 'idle', L, True, floor=False, y=w(.6, ph=.3), lean=w(1, c=1), hd=w(1.8, ph=-.6), hy=w(3, ph=.7), more=deco(L, True, w(16), w(.05, c=1), n0),
        mats=dict(right_arm=lambda t: rx(w(1.2, ph=-.4)(t)) @ r, left_arm=lambda t: rx(w(3, ph=-.4)(t)) @ rz(-w(2, ph=.3)(t)) @ l, staff=lambda t: rz(w(.8)(t)) @ st)))
    L = 1.0; s = lambda *a, **k: wave(L, *a, **k)
    out.append(Clip(A, 'move', L, True, floor=False, wind=lambda t: 11, y=s(.6, 1, 2, .3), lean=s(1.2, 1, 0, 11), roll=s(1.6, 1, 0), hd=s(1.5, 1, 1, -7), more=deco(L, True, s(18), lambda t: 1, s(7)),
        mats=dict(right_arm=lambda t: rx(s(3, 1, 1.4, 9)(t)) @ r, left_arm=lambda t: rx(s(-7, 1, 1.4, -10)(t)) @ l, staff=lambda t: rx(s(4, 1, 1.4, -4)(t)) @ st)))
    # ---- 回復: 杖を掲げ (0.42 秒で発動)、宝石が大きく光って、浮く宝石がまわりを1周する
    E = 1.0; glow = lambda t: bump(.2, .42, .7, .95, t); ln = T((0, 0), (.16, 7), (.4, -8), (.7, -8), (E, 0)); lifted = lambda t: 2.2 * bump(.14, .42, .68, .98, t); toward = lambda d, m: turn(unit(m @ np.array([0, -1., 0])), unit(d)) @ m
    out.append(Clip(A, 'heal', E, floor=False, y=lambda t: lifted(t) - .8 * bump(0, .14, .15, .3, t), lean=ln, hd=T((0, 0), (.18, 8), (.42, -14), (.7, -14), (E, 0)), roll=T((0, 0), (.4, 3), (.7, 3), (E, 0)),
        more=deco(E, False, lambda t: 360 * ease(.1, .95, t), lambda t: 1 + .45 * glow(t) * (1 + .1 * math.sin(t * 40)), lambda t: 360 * ease(.1, .95, t), .5, lambda t: 1 + .55 * glow(t)),
        mats=dict(right_arm=QT((0, r), (.16, rx(-6) @ r), (.38, toward((.6, .5, -.6), r)), (.7, toward((.6, .52, -.58), r)), (E, r)), staff=QT((0, st), (.16, rx(6) @ st), (.38, rx(-8) @ rot((-4, 0, -4))), (.7, rx(-8) @ rot((-4, 0, -4))), (E, st)),
                  left_arm=QT((0, l), (.18, toward((-.2, -.9, -.3), l)), (.42, toward((-.75, .3, -.6), l)), (.7, toward((-.75, .35, -.58), l)), (E, l)))))
    E = .35; out.append(Clip(A, 'hurt', E, floor=False, y=T((0, 0), (.09, .9), (E, 0)), lean=T((0, 0), (.07, -14), (.2, 4), (E, 0)), yaw=T((0, 0), (.07, 9), (.22, -2), (E, 0)), z=T((0, 0), (.08, 1.6), (.2, 1), (E, 0)), hd=T((0, 0), (.07, -13), (.2, 7), (E, 0)), hy=T((0, 0), (.07, -9), (E, 0)), more=deco(E, False, n0, lambda t: 1, n0, .6),
        mats=dict(right_arm=QT((0, r), (.08, rx(9) @ r), (E, r)), staff=QT((0, st), (.08, rx(-7) @ st), (E, st)), left_arm=QT((0, l), (.08, toward((-.7, -.5, -.6), l)), (E, l)))))
    return make(M, out)
