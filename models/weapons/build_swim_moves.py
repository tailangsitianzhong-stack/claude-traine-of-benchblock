"""全武器の、泳ぐ姿勢の動き (swim_*) を作る。使い方: python3 build_swim_moves.py 武器名 出力.bbmodel
立ち姿の動きは各 build_*_moves.py のまま。長さと当たる瞬間は立ち姿と同じ。"""
import contextlib, importlib, io, sys
from swimkit import *
S = lambda p, k=1, ph=0: math.sin(2 * math.pi * (k * p) + ph) - math.sin(ph)                       # 0 で始まり 0 で終わる揺れ
def load(mod):
    with contextlib.redirect_stdout(io.StringIO()): return importlib.import_module(mod)
def thunder():
    M = load('build_thunder_moves').M; Z = Swim(M, dict(h=(-6.5, -5.5, -8), b=(-170, -2), rho=0, lh=(7, -2.5, 8.5), ty=-8), two=False)
    Z.idle(lambda p: dict(tx=2 * S(p), pitch=1.5 * S(p, 1, 1), spin=5 * S(p), h=np.array([0, .4 * S(p), 0]), lh=np.array([.5 * S(p, 1, 2), 0, .7 * S(p)])))
    Z.move('slash', .085, .13); D = dict(lunge=1.6, dive=.12, bend=.3, legs=.35); Z.move('dash_out', .06, **D); Z.move('dash_slash', **D); Z.move('dash_return', 0, .07, **D); Z.move('surge', .17, .08); Z.move('blink1', .06, .1, dive=.2, bend=.35); Z.move('blink2', .06, .1, dive=.2, bend=.35); Z.move('flurry', .16, .2, rise=1, lunge=1); return Z
def sun():
    M = load('build_sun_moves').M; Z = Swim(M, dict(h=(-2.5, -8.5, -3.5), b=(-152, -10), rho=0, g=1, sep=-M.SEP, ty=-10), clear=9)
    Z.idle(lambda p: dict(tx=2 * S(p), pitch=1.5 * S(p, 1, 1), spin=4 * S(p), h=np.array([0, 0, .5 * S(p)])))
    Z.move('swing1', .26); Z.move('swing2', 0, .25); Z.move('slam', .32, .3); Z.move('ignite', .25, .22); Z.move('charge', .4, cap=46); Z.move('charge_loop', kick=1, cap=46); Z.move('sun_break', 0, .4, cap=46); Z.move('fissure', .3, .4); return Z
def umbral():
    M = load('build_umbral_moves').M; Z = Swim(M, dict(h=(-4, -8, -2), b=(-148, -8), rho=60, g=1, sep=-M.SEP, ty=-10))
    Z.idle(lambda p: dict(tx=2 * S(p), pitch=1.5 * S(p, 1, 1), spin=4 * S(p), h=np.array([0, 0, .5 * S(p)])))
    Z.move('reap', .14); Z.move('reap_back', 0, .22); Z.move('whirl_start', .2, along=lambda t: ease(.05, .3, t)); Z.move('whirl', along=lambda t: 1); Z.move('whirl_throw', along=lambda t: 1 - ease(.2, .34, t)); Z.move('throw_wait', kick=2); Z.move('catch', 0, .34); Z.move('charge', .4); Z.move('charge_loop', kick=1); Z.move('great_reap', 0, .4); return Z
def trident():
    M = load('build_trident_moves').M; Z = Swim(M, dict(h=(-5, -7.5, .5), b=(8, 2), rho=20, g=1, sep=7.4, ty=-12))
    Z.idle(lambda p: dict(tx=2 * S(p), pitch=1.5 * S(p, 1, 1), spin=5 * S(p), h=np.array([0, .4 * S(p), 0])))
    Z.move('thrust', .11, .16); Z.move('throw', .2, .24); Z.move('catch', .12, .16); D = dict(dive=.08, bend=.25, legs=.2); Z.move('dash_start', .12, **D); Z.move('dash_loop', kick=1, **D); Z.move('dash_end', 0, .24, **D); return Z
def hammer():
    M = load('build_hammer_moves').M; Z = Swim(M, dict(h=(-3, -8.5, -3), b=(-142, -22), rho=0, g=1, sep=-M.SEP, ty=-10))
    Z.idle(lambda p: dict(tx=2 * S(p), pitch=1.5 * S(p, 1, 1), spin=4 * S(p), h=np.array([0, 0, .5 * S(p)])))
    for n, a, b in (('sweep', .25, .3), ('slam', .3, .35), ('throw', .2, 0), ('catch', 0, .35), ('charge', .3, 0), ('charge_swing', 0, .35)): Z.move(n, a, b)
    Z.move('throw_wait', kick=2); Z.move('charge_loop', kick=1); return Z
def sand():
    M = load('build_sand_moves').M; Z = SwimDual(M, dict(h=(-7.2, -5.2, -6.5), b=(-164, 0), rho=0, lh=(7.2, -5.2, -6.5), lb=(164, 0), lrho=0), two=False, blade=(2, 21))      # 両方の刃を体の横から後ろへ流す
    Z.idle(lambda p: dict(tx=2 * S(p), pitch=1.5 * S(p, 1, 1), spin=5 * S(p), h=np.array([0, .4 * S(p), 0]), lh=np.array([0, .4 * S(p, 1, 1), 0])))
    for n in ('slash1', 'slash2', 'slash3', 'slash4'): Z.move(n, .07, .12, dive=.2, legs=.4)
    Z.move('vanish', .09, dive=.2, bend=.35); Z.move('backstab', 0, .2, dive=.2, bend=.35); Z.move('flurry', .095, .3, dive=.2, bend=.35, legs=.4); Z.move('sandstorm', .16, .3, along=lambda t: ease(.08, .26, t) * (1 - ease(.46, .64, t)))
    Z.move('throw', .17, dive=.3); Z.move('throw_wait', kick=2); Z.move('catch', 0, .24); return Z
def bow():
    M = load('build_mist_moves').M; Z = SwimBow(M, dict(h=(-7.4, -4.6, -7.4), b=(-150, 8), rho=0, lh=(7, -2.5, 8.5), ty=-8), two=False, blade=(11, 16), clear=6)                  # 弓を体の横から後ろへ寝かせ、左手は体に添える
    Z.idle(lambda p: dict(tx=2 * S(p), pitch=1.5 * S(p, 1, 1), spin=5 * S(p), h=np.array([0, .4 * S(p), 0]), lh=np.array([.5 * S(p, 1, 2), 0, .7 * S(p)])))
    for n in ('swipe1', 'swipe2'): Z.move(n, .09, .16, dive=.2, legs=.4)
    A = dict(dive=.15, bend=.2, legs=.35, twist=.7, rear=0, cap=180);          # 弓は立てて持つのが普通なので、上向きの補正は掛けない
    Z.move('draw', .19, **A); Z.move('draw_hold', kick=2, **A); Z.move('shoot', 0, .3, **A); Z.move('rain', .19, .5, **A); Z.move('backstep', .13, .3, lunge=1, rise=0, **A); Z.move('mist_shot', .17, .35, **A); return Z
def axe():
    M = load('build_axe_moves').M; Z = Swim(M, dict(h=(-3, -8.5, -3), b=(-142, -20), rho=0, g=1, sep=-4.6, ty=-10), blade=(12.6, 26.9), clear=9)
    Z.idle(lambda p: dict(tx=2 * S(p), pitch=1.5 * S(p, 1, 1), spin=4 * S(p), h=np.array([0, 0, .5 * S(p)])))
    for n, a, b in (('cleave1', .28, .38), ('cleave2', .26, .36), ('root_bind', .32, .42), ('guard_break', .36, .42), ('throw', .28, 0), ('catch', 0, .42)): Z.move(n, a, b)
    Z.move('throw_wait', kick=2); Z.move('spin_start', .22, along=lambda t: ease(.12, .5, t)); Z.move('spin_loop', along=lambda t: 1); Z.move('spin_end', 0, .4, along=lambda t: 1 - ease(.45, .75, t)); return Z
def staff():
    M = load('build_staff_moves').M; Z = Swim(M, dict(h=(-8.2, -4.2, -6.5), b=(-10, 24), rho=0, lh=(7, -2.5, 8.5), ty=-8), two=False, blade=(8, 24), clear=9)      # 炎を前に掲げ、たいまつのように行く先を照らす
    Z.idle(lambda p: dict(tx=2 * S(p), pitch=1.5 * S(p, 1, 1), spin=5 * S(p), h=np.array([0, .4 * S(p), 0]), lh=np.array([.5 * S(p, 1, 2), 0, .7 * S(p)])))
    for n, a, b in (('bolt1', .1, .2), ('bolt2', .1, .2), ('pillar', .3, .3), ('empower', .28, .36)): Z.move(n, a, b, dive=.25, cap=80)
    def open_(a, b):                                                                               # 泳ぐ間は両手で立てると左腕が顔に当たるので、右手だけで立て、左手は横へ開く
        def f(t, s): w = ease(a, a + .2, t) * (1 - ease(b, b + .25, t)); s['h'] = s['h'] + np.array([0, -2, -3.]) * w; s['lh'] = s['lh'] * (1 - w) + np.array([11.5, 24, -6.5]) * w
        return f
    Z.move('heal', .4, .4, dive=.25, cap=80, extra=open_(.05, 1.6))
    Z.move('flame_ring', .2, .4, extra=open_(.6, 1.7), along=lambda t: ease(.12, .28, t) * (1 - ease(.74, .9, t))); return Z
def whip():
    B = load('build_whip_moves'); M = B.M; Z = Swim(M, dict(h=(-6.5, -7, -3), b=(-165, -6), rho=0, lh=(6, -2, -9), ty=-10), two=False, blade=(1, 5)); Z.rope = B; wave = lambda t: [(f, -172 + 24 * math.sin(2 * math.pi * (t / 2.4 - 1.1 * f)) * min(1, f * 3), -6 + 9 * math.sin(2 * math.pi * (t / 2.4 - 1.1 * f) + 1.2) * min(1, f * 3)) for f in np.linspace(0, 1, 11)]; LIE = wave(0)
    Z.idle(lambda p: dict(tx=2 * S(p), pitch=1.5 * S(p, 1, 1), spin=5 * S(p), h=np.array([0, .4 * S(p), 0]), lh=np.array([.5 * S(p, 1, 2), .4 * S(p), 0])))
    for n, a, b in (('lash', .14, .24), ('sweep', .14, .25), ('flurry', .14, .33), ('slam', .14, .28)): Z.move(n, a, b)
    old = B.LIE; same = lambda sh: LIE if sh is old else [(f, a, max(e, -20)) for f, a, e in sh]                       # 水中なので、床へ垂れる形は浅くする
    for n in ('lash', 'sweep', 'flurry', 'slam'): B.ROPE['swim_' + n] = tuple((t, lag, same(sh), *m) for t, lag, sh, *m in B.ROPE[n])
    B.ROPE['swim_idle'] = tuple((t, 0, wave(t), 'lin') for t in np.linspace(0, 2.4, 25)); class_points = B.Rope.points
    def points(self, t):
        if not self.name.startswith('swim_'): return class_points(self, t)
        W, o = M.world(self.name, t)['weapon']; X = W @ B.BASE; p = o + X[:, 1] * B.PIV[0]; prev = X[:, 1]; pts, D = [p], []
        for f, l in zip(self.tr, B.LEN):
            d = Q @ vec(*f(t)); c = float(prev @ d)
            if c < math.cos(math.radians(B.BEND)): n = np.cross(prev, d); n = unit(n) if np.linalg.norm(n) > 1e-3 else unit(np.cross(prev, [1, .01, 0])); d = around(n, math.radians(B.BEND)) @ prev
            p = p + d * l; pts.append(p); D.append(d); prev = d
        return X, np.array(pts), D
    B.Rope.points = points; return Z
ALL = dict(verdant_whip=whip, thunder_sword=thunder, sun_greatsword=sun, umbral_scythe=umbral, poseidon_trident=trident, prism_hammer=hammer, sand_king=sand, mist_longbow=bow, withered_king_axe=axe, soulfire_staff=staff)
LINK = dict(soulfire_staff=['idle idle', 'idle bolt1 bolt2 bolt1 idle', 'idle bolt2 idle', 'idle pillar idle', 'idle heal idle', 'idle empower idle', 'idle flame_ring idle'],
            withered_king_axe=['idle idle', 'idle cleave1 cleave2 idle', 'idle spin_start spin_loop spin_loop spin_end idle', 'idle root_bind idle', 'idle guard_break idle', 'idle throw throw_wait throw_wait catch idle'],
            mist_longbow=['idle idle', 'idle swipe1 idle', 'idle swipe2 idle', 'idle draw draw_hold draw_hold shoot idle', 'idle rain idle', 'idle backstep idle', 'idle mist_shot idle'],
            sand_king=['idle idle', 'idle slash1 slash2 slash3 slash4 idle', 'idle vanish backstab idle', 'idle flurry idle', 'idle sandstorm idle', 'idle throw throw_wait throw_wait catch idle'],
            thunder_sword=['idle idle', 'idle slash idle', 'idle dash_out dash_slash dash_return idle', 'idle surge blink1 blink2 blink1 idle', 'idle flurry idle'], sun_greatsword=['idle idle', 'idle swing1 swing2 idle', 'idle slam idle', 'idle ignite idle', 'idle charge charge_loop charge_loop sun_break idle', 'idle fissure idle'],
    umbral_scythe=['idle idle', 'idle reap reap_back idle', 'idle whirl_start whirl whirl whirl_throw throw_wait throw_wait catch idle', 'idle charge charge_loop charge_loop great_reap idle'], poseidon_trident=['idle idle', 'idle thrust idle', 'idle throw idle', 'idle catch idle', 'idle dash_start dash_loop dash_loop dash_end idle'],
    prism_hammer=['idle idle', 'idle sweep idle', 'idle slam idle', 'idle throw throw_wait throw_wait catch idle', 'idle charge charge_loop charge_loop charge_swing idle'], verdant_whip=['idle idle', 'idle lash idle', 'idle sweep idle', 'idle flurry idle', 'idle slam idle'])
HIT = dict(soulfire_staff=dict(bolt1=[.22], bolt2=[.22], pillar=[.52], heal=[.70], empower=[.58], flame_ring=[.51, 1.02]),
           withered_king_axe=dict(cleave1=[.52], cleave2=[.48], spin_start=[.5], root_bind=[.66], guard_break=[.76, .92], throw=[.46], catch=[.14]),
           mist_longbow=dict(swipe1=[.16], swipe2=[.16], draw=[1.0], rain=[.65], backstep=[.43], mist_shot=[.71]),
           sand_king=dict(slash1=[.12], slash2=[.12], slash3=[.12], slash4=[.12], backstab=[.12], flurry=[.10, .22, .335, .55, 1.14], sandstorm=[.36], throw=[.30], catch=[.10]),
           thunder_sword=dict(slash=[.15], dash_slash=[.10], surge=[.30], blink1=[.14], blink2=[.14], flurry=[.20, .32, .44, .56, .68, .98]), sun_greatsword=dict(swing1=[.40], swing2=[.40], slam=[.55], ignite=[.40], sun_break=[.30], fissure=[.62, .78]), umbral_scythe=dict(reap=[.25], reap_back=[.25], whirl_throw=[.36], catch=[.12], great_reap=[.25]),
    poseidon_trident=dict(thrust=[.20], throw=[.40], catch=[.15], dash_end=[.10]), prism_hammer=dict(sweep=[.40], slam=[.60], throw=[.36], catch=[.12], charge_swing=[.24]), verdant_whip=dict(lash=[.35], sweep=[.32], flurry=[.26, .42, .60, .75, 1.14], slam=[.50]))
def _run(a): return _look(a)
if __name__ == '__main__':
    n = sys.argv[1]; Z = ALL[n]()
    if hasattr(Z, 'rope'):                                                                         # 鞭: 節ごとの本体にも同じ名前の動きを付ける
        import os; f = sys.argv[2] + '_parts'; os.makedirs(f, exist_ok=True); Z.rope.make(f); os.replace(f + '/rig_verdant_whip.bbmodel', sys.argv[2])
    else: Z.M.save(sys.argv[2])
    print('検査')
    from multiprocessing import get_context
    def look(a):
        b = io.StringIO()
        with contextlib.redirect_stdout(b): Z.check(a)
        return b.getvalue()
    globals()['_look'] = look
    with get_context('fork').Pool(4) as pool: [print(x, end='') for x in pool.imap(_run, Z.names)]
    if hasattr(Z.M, 'pinch'): print('弦と左手の離れ', *(f'{a} {Z.M.pinch(a)}' for a in Z.names))
    print('つながり (0 ならぴったり続く)'); D = lambda a, b: max(float(np.abs(Z.M.world('swim_' + a, Z.M.len[a])[k][i] - Z.M.world('swim_' + b, 0)[k][i]).max()) for k in Z.M.src.bones if not (k.endswith('_leg') and b in ('idle', 'throw_wait')) for i in (0, 1))
    for c in LINK[n]: q = c.split(); print('  ', c.replace(' ', ' → '), *(round(D(a, b), 3) for a, b in zip(q, q[1:])))
    if hasattr(Z, 'rope'):
        B = Z.rope; print('鞭と体の重なり')
        for a in Z.names:
            bad = {}
            for k in range(round(Z.M.len[a] * 60) + 1):
                w = B.RB.fast(B.baked(a, k / 60), B.NAMES[1:]); X = Z.M.world(a, k / 60)
                for b in ('body', 'head', 'right_leg', 'left_leg', 'left_arm', 'right_arm'):
                    d = float(depth(Z.M.rig.fast(X, [b]), w).max())
                    if d > bad.get(b, (.4,))[0]: bad[b] = (round(d, 1), round(k / 60, 2))
            print('  ', a, bad or 'なし')
