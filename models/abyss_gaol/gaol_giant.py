"""巨大化の部品の動き: 頭・手・壁の目"""
from gaol_move import *
import gaol as Z
E3 = np.zeros(3)
def head_fx(M):
    M.bone('fx_breath', 'head', (0, 12, -10))
    for k, (x, y, s) in enumerate(((0, 0, 0), (-3.4, -.6, 1), (3.4, -.6, 2), (-1.8, 1.4, 3), (1.8, 1.4, 4))): p = np.array([x, 12 + y, -10.]); Z.wisp(M, 'fx_breath', f'br{k}', p, 4, 8, 2 * k); [c.update(rot=[float(v) for v in Z.euler(rx(-90 + 6 * y) @ rz(-2.5 * x) @ rot(c['rot']))]) for c in M.cubes[-2:]]
    for n, s in (('right', 1), ('left', -1)): Z.fxflame(M, f'fx_flare_{n}', (13.5 * s, 34, -15), 2, 4, 7, .6, 'head')
    Z.fxflame(M, 'fx_soul', (0, 30, -4), 4, 5, 9, 2.5, 'head')
def hand_fx(M, sg):
    Z.fxring(M, 'fx_ring', (2 * sg, 8, -20), 6, 10, 4, 1.5)
def eye_fx(M):
    M.bone('fx_charge', 'root', (0, 0, -1)); P = {'#': lambda q: Z.glowc(5.2), 'o': lambda q: Z.glowc(3.6)}; M.C('fx_charge', 'chg', (-4.25, -4.25, -1.25), (4.25, 4.25, -.75), Z.pix(Z.star(17, 5, 6.3, 6), Z.IRN, pal=P))
    M.bone('fx_flare', 'root', (0, 0, -1)); M.C('fx_flare', 'flr', (-4.25, -4.25, -1.25), (4.25, 4.25, -.75), Z.pix(Z.star(17, 0, 1.9, 8), Z.IRN, pal=P)); M.C('fx_flare', 'flr2', (-3.25, -3.25, -2.2), (3.25, 3.25, -1.7), Z.pix(Z.star(13, 0, 1.6, 8), Z.IRN, pal=P), (0, 0, 22.5), (0, 0, -1))
n_ = lambda f: (lambda t: num(f(t)))
def Tn(*k): return n_(T(*k))
# ================================================================ 頭
def head(M):
    P = Prop(M); L = 3.
    def pose(st, o, t, hp=0, hy=0, hr=0, pos=(0, 0, 0), root=(0, 0, 0), sh=(0, 0, 0), jaw=0, jr=0, look=(0, 0), eye=1., brow=0., soul=1., fl=1., gap=0., sway=0., fall=(0, 0), crown=0.):
        """hp: 上を向く hy: 左右 hr: かしげる / jaw: 口の開き / brow: 眉を下げる / gap: 仮面のすき間 / fall: 仮面の右・左が外れる割合"""
        H = ry(hy) @ rx(hp) @ rz(hr); st('root', None, root); st('head', H, pos); st('shoulders', None, sh); st('jaw', rx(-jaw) @ rz(jr))
        f = 1 + .06 * math.sin(2 * math.pi * 5 * t / L) * fl; z = lambda s: max(0, s)
        for n, s in (('right', 1), ('left', -1)):
            st(f'eye_{n}', None, (look[0], look[1], 0), V(1, .85 + .15 * f, 1) * z(eye)); st(f'brow_{n}', rz(-brow * s), (0, -abs(brow) * .06, 0)); st(f'chain_{n}', H.T @ rx(4 * math.sin(2 * math.pi * t / L + s) * fl + sway) @ rz(3 * math.sin(2 * math.pi * t / L + 2 * s) * fl + .4 * sway * s))
        a, b = fall; q = ease(0, 1, a); st('mask_right', ry(-34 * q - 3 * gap) @ rz(-13 * q), (gap * .8 + 3 * q, -5 * q, -2 * q)); d = b * b
        st('mask_left', ry(3 * gap + 26 * ease(0, .35, b)) @ rx(-70 * d) @ rz(34 * d), (-gap * .8 - 5 * b, -78 * d, -14 * b), 1 if b < .97 else 0)
        st('soul', None, (0, 0, 0), V(1, f, 1) * z(soul)); st('throat', None, (0, 0, 0), V(1, .92 + .08 * f, 1) * z(soul)); st('jaw_fire', None, (0, 0, 0), z(min(1, soul))); st('crown', rx(-9 * crown) @ rz(8 * crown), (3 * crown, -1.2 * crown, -2 * crown))
    lk = T((0, (0, 0)), (.3, (0, 0)), (.48, (-3.4, .5)), (1.05, (-3.2, .3)), (1.24, (3.3, -.3)), (1.95, (3.4, .2)), (2.15, (1.2, -1.2)), (2.55, (.8, -1.1)), (2.75, (0, 0)), (L, (0, 0)))
    P.clip('idle', L, lambda t, st, o: pose(st, o, t, pos=(0, .5 * math.sin(2 * math.pi * t / L), 0), sh=(0, .35 * math.sin(2 * math.pi * t / L - .6), 0), jaw=2.2 + 2.2 * math.sin(2 * math.pi * t / L - .4), look=lk(t), brow=3 * bump(.35, .5, .9, 1.1, t) + 4 * bump(1.95, 2.15, 2.5, 2.8, t)), True)
    E = 1.6; rz_ = Tn((0, 96), (.16, 92), (.62, -10, 'hit'), (.78, -7), (1.1, -2), (E, 0)); hp = Tn((0, -26), (.5, -30), (.74, 9), (.96, 7), (1.2, -3), (E, 0)); jw = Tn((0, 0), (.6, 0), (.78, 26), (1.05, 20), (1.35, 0), (E, 0)); hr = Tn((0, 10), (.5, 8), (.74, -7), (.92, 5), (1.1, -2.5), (1.3, 0), (E, 0)); ey = Tn((0, .2), (.45, .25), (.68, 1.35), (1., 1.1), (E, 1)); sw = Tn((0, 0), (.4, -28), (.66, 30), (.9, -16), (1.15, 9), (1.4, -3), (E, 0)); sz = Tn((0, 14), (.55, 16), (.8, -2), (1.1, 0), (E, 0))
    def emerge(t, st, o):
        k = 1 - ease(0, .3, t); pose(st, o, t, hp(t), 0, hr(t), (0, jolt(t, .62, .8, 60, .4), 0), (0, 0, rz_(t)), (0, 0, sz(t)), jw(t), eye=ey(t), brow=9 * bump(.5, .7, 1.0, 1.4, t), sway=sw(t), fl=1 - math.cos(math.pi * t / E) * 0)
        for n in ('right', 'left'): st(f'fx_flare_{n}', None, (0, 1, -4), V(1.5, 1.8, 1.2) * bump(.5, .66, .75, 1.2, t))
    P.clip('emerge', E, emerge)
    E2 = 2.; hp2 = Tn((0, 0), (.42, -9), (.62, -14), (.7, -14), (.8, 15, 'hit'), (1.35, 13), (1.7, 2), (E2, 0)); z2 = Tn((0, 0), (.45, 9), (.7, 11), (.8, -9, 'hit'), (1.35, -6), (1.7, 0), (E2, 0)); j2 = Tn((0, 0), (.45, 0), (.7, -3), (.8, 40, 'hit'), (1.4, 36), (1.75, 5), (E2, 0)); s2 = Tn((0, 0), (.6, 12), (.86, -30), (1.1, 18), (1.35, -12), (1.6, 6), (E2, 0))
    def roar(t, st, o):
        a = bump(.78, .84, 1.35, 1.65, t); w = math.sin(62 * t) * a; b = ease(.8, 1.2, t)
        pose(st, o, t, hp2(t) + .7 * w, 0, .8 * math.sin(47 * t) * a, (0, -2.5 * bump(.2, .6, .7, .8, t), 0), (0, 0, z2(t)), (0, 2.5 * bump(.76, .84, 1.3, 1.7, t), 0), j2(t) + 1.6 * w, eye=1 - .5 * bump(.2, .55, .68, .8, t) + .35 * a, brow=8 * bump(.2, .55, .7, .8, t) + 13 * a, sway=s2(t), gap=.5 * a, soul=1 + .15 * a)
        st('fx_breath', rx(-3), (0, -2, -15 - 7 * b), V(3.4, 3., 3.2 + 1.6 * b + .25 * math.sin(50 * t)) * bump(.77, .84, 1.2, 1.55, t))
        for n in ('right', 'left'): st(f'fx_flare_{n}', None, (0, 1.5, -5), V(1.6, 2.4 + .3 * math.sin(41 * t), 1.2) * a)
    P.clip('roar', E2, roar)
    E3_ = .5; q = Tn((0, 0), (.08, 1), (.2, .35), (.32, -.12), (E3_, 0)); s3 = Tn((0, 0), (.12, 20), (.28, -11), (.4, 4), (E3_, 0))
    P.clip('hurt', E3_, lambda t, st, o: pose(st, o, t, 10 * q(t), -5 * q(t), 7 * q(t), (0, 0, 5 * q(t)), (0, 0, 2 * q(t)), jaw=16 * q(t), eye=1 - .45 * bump(0, .06, .16, .4, t), brow=-9 * q(t), sway=s3(t), gap=1.2 * bump(0, .07, .14, .4, t), fl=0))
    E4 = 3.; h4 = Tn((0, 0), (.3, 14), (.75, 11), (1.1, 6), (1.7, -10), (2.3, -21), (2.6, -19), (E4, -20)); y4 = Tn((0, 0), (.3, 2), (1.2, 0), (2.25, -15), (2.45, -13.6), (E4, -14)); j4 = Tn((0, 0), (.22, 24), (.8, 14), (1.2, 12), (2.0, 30), (2.35, 24), (E4, 26)); e4 = Tn((0, 1), (.18, 1.35), (.36, .3), (.46, 1.), (.6, .25), (.7, .7), (.86, 0), (E4, 0)); r4 = Tn((0, 0), (.3, -5), (1.2, 2), (2.2, 9), (E4, 8)); so = Tn((0, 1), (.3, 1.2), (.8, .75), (1.2, 0), (E4, 0)); s4 = Tn((0, 0), (.35, 18), (.7, -10), (1.3, 6), (2.25, -14), (2.55, 6), (2.8, -2), (E4, 0)); fr, fl_ = Tn((0, 0), (1.15, 0), (1.7, .75), (2.0, 1.), (E4, 1)), Tn((0, 0), (1.05, 0), (1.25, .28), (2.0, 1, 'lin'), (E4, 1)); cr = Tn((0, 0), (1.3, 0), (2.1, .8), (2.35, 1.1), (E4, 1)); z4 = Tn((0, 0), (.3, 5), (1.2, 2), (2.3, -4), (E4, -4))
    def death(t, st, o):
        k = bump(.05, .2, .8, 1.1, t); pose(st, o, t, h4(t) + .6 * k * math.sin(57 * t), 0, r4(t), (0, y4(t), 0), (0, 0, z4(t)), (0, y4(t) * .55, 0), j4(t), 5 * ease(1.6, 2.4, t), (0, -1.2 * ease(.2, .8, t)), e4(t), 8 * bump(0, .2, .6, .9, t) - 7 * ease(.8, 1.2, t), so(t), 1 - ease(0, 1, t), 2.2 * ease(.5, .95, t) * (1 - ease(1.1, 1.5, t)), s4(t), (fr(t), fl_(t)), cr(t))
        for i, (n, h) in enumerate((('shard_1', .5), ('shard_2', .78))): u = max(0, t - h); st(n, rx(-260 * min(u, .7)) @ rz(120 * min(u, .7)), (-9 * min(u, .7), 6 * min(u, .7) - 160 * min(u, .7) ** 2, -16 * min(u, .7)), 1 if u < .68 else 0)
        g = ease(.75, 2., t); st('fx_soul', ry(150 * g), (0, 6 + 62 * g, -2), V(2.6, 3., 2.6) * bump(.72, 1., 1.5, 2.05, t))
    P.clip('death', E4, death); return P.done((1., .15, .02))
# ================================================================ 手
FN = ('index', 'middle', 'ring', 'little')
def hand(M, sg):
    P = Prop(M, sg); A = P.A; c0 = M.bones['chain']['origin'][1]
    def pose(st, o, a=0, ay=0, ar=0, p=(0, 0, 0), h=0, hr=0, hy=0, cu=(0, 0, 0, 0), sp=0, th=0, ts=0, root=(0, 0, 0), sw=0):
        """a: 腕を上げる ay: 横へ振る (+ が内側) ar: ひねる (- で手のひらが内側) / h: 手首を反らす / cu: 指の握り (0 = 床に置いた形, 1 = 握りこぶし, 負 = 伸ばす) / sp: 指を広げる / th: 親指の握り ts: 親指を開く"""
        st('root', None, root); st('arm', ry(ay) @ rx(a) @ rz(ar), p); st('hand', ry(hy) @ rx(h) @ rz(hr))
        for i, n in enumerate(FN):
            c = cu[i]; g = (-66, -84, -46) if c > 0 else (-10, -17, -15)
            for k in range(3): st(f'{n}_{k + 1}', (ry(sp * (7, 2, -3.5, -9)[i]) if k == 0 else I3) @ rx(g[k] * c))
        g = (-20, -40, -40) if th > 0 else (-6, -8, -8); [st(f'thumb_{k + 1}', (ry(12 * ts - 46 * max(0, th)) @ rz(-30 * max(0, th)) if k == 0 else I3) @ rx(g[k] * th)) for k in range(3)]
        R, q = near_pose(A, o, 'chain'); y = q[1]; w = math.degrees(math.asin(min(.985, max(0, (y - c0 - 1.2) / 33)))); Rp, _ = near_pose(A, o, 'arm'); o['chain'] = (Rp.T @ rx(-w + sw * min(1, w / 30)), o['chain'][1], None)
    al = lambda v: (v,) * 4
    L = 3.; tw = lambda t, a, w=.09: bump(a, a + w, a + w + .03, a + w + .28, t)
    def rest(t, st, o): b = math.sin(2 * math.pi * t / L); pose(st, o, .45 * (1 - math.cos(2 * math.pi * t / L)), h=-.45 * (1 - math.cos(2 * math.pi * t / L)), cu=(-1.1 * tw(t, .55) - .8 * tw(t, .85, .06), -.35 * tw(t, .62), -.5 * tw(t, 1.85), -1.2 * tw(t, 1.75)), th=-1.6 * tw(t, 2.2), sp=.12 * (1 - math.cos(2 * math.pi * t / L)))
    P.clip('rest', L, rest, True)
    E = .8; ez = Tn((0, 100), (.12, 96), (.42, -4), (.56, -2), (.64, 0), (E, 0)); ea = Tn((0, 4), (.3, 9), (.44, 13), (.6, 0, 'hit'), (.65, 1), (.7, 0), (E, 0)); eh = Tn((0, 0), (.3, 4), (.46, 16), (.6, 0, 'hit'), (E, 0)); ec = Tn((0, .5), (.2, .35), (.42, -1.4), (.6, -1.), (E, 0)); ey = Tn((0, 9), (.42, 5), (.6, 0, 'hit'), (E, 0))
    P.clip('emerge', E, lambda t, st, o: pose(st, o, ea(t), h=eh(t), root=(0, ey(t), ez(t)), cu=al(ec(t)), sp=1.2 * bump(.2, .45, .6, E, t), ts=bump(.2, .45, .6, E, t), sw=30 * bump(.1, .3, .4, .6, t)))
    E = 2.; a = Tn((0, 0), (.16, 1.5), (.82, 44), (1.05, 48), (1.2, 0, 'hit'), (1.26, 1.4), (1.33, 0), (E, 0)); h = Tn((0, 0), (.2, 2), (.8, 20), (1.06, 30), (1.2, 0, 'hit'), (1.26, -1.4), (1.33, 0), (E, 0)); c = Tn((0, 0), (.24, .12), (.8, -1.2), (1.06, -1.7), (1.2, -1.05, 'hit'), (1.45, -1), (1.8, 0), (E, 0)); sp = Tn((0, 0), (.4, 0), (.9, 1.3), (1.2, 1.5), (1.5, 1.3), (1.85, 0), (E, 0)); sw = Tn((0, 0), (.6, 14), (1.0, -10), (1.15, 40), (1.3, 0), (E, 0))
    def slam(t, st, o):
        pose(st, o, a(t), h=h(t), hr=3 * bump(.3, .7, 1., 1.2, t), cu=al(c(t)), sp=sp(t), ts=1.4 * sp(t) / 1.5, sw=sw(t), p=(0, 0, 4 * bump(.2, .8, 1.05, 1.2, t))); u = ease(1.2, 1.55, t)
        st('fx_ring', ry(30 * u), (0, -7.2, 0), V(2.8 + 4.4 * u, 2.5, 2.8 + 4.4 * u) * (0 if t < 1.19 else 1 - ease(1.42, 1.72, t)))
    P.clip('slam', E, slam)
    E = 2.2; r = Tn((0, 0), (.5, -84), (.9, -90), (1.5, -90), (1.7, -78), (2.1, 0), (E, 0)); y = Tn((0, 0), (.5, -20), (.86, -29), (.98, -31), (1.24, 6, 'lin'), (1.5, 30), (1.68, 33), (2.1, 0), (E, 0)); up = Tn((0, 0), (.4, 19), (.8, 14.5), (1.0, 12.6), (1.5, 12.6), (1.8, 20), (2.1, 1), (E, 0)); hy = Tn((0, 0), (.5, -12), (.95, -20), (1.12, -10), (1.4, 14), (1.7, 10), (2.1, 0), (E, 0)); c = Tn((0, 0), (.5, -.6), (.95, -1.3), (1.2, -.4), (1.5, .16), (1.75, .05), (2.1, 0), (E, 0))
    P.clip('sweep', E, lambda t, st, o: pose(st, o, 2 * bump(.2, .5, 1.6, 2.1, t), y(t), r(t), (0, up(t), 0), hy=0, h=-hy(t), cu=al(c(t)), sp=.8 * bump(.3, .8, 1.5, 2.1, t), ts=bump(.3, .8, 1.5, 2.1, t), sw=-.35 * y(t)))
    a = Tn((0, 0), (.55, 27), (.98, 31), (1.2, 11, 'hit'), (1.8, 13), (2.14, 0), (E, 0)); h = Tn((0, 0), (.5, 34), (.98, 46), (1.2, 12, 'hit'), (1.36, 4), (1.75, 6), (2.14, 0), (E, 0)); z = Tn((0, 0), (.55, 9), (.98, 15), (1.2, -6, 'hit'), (1.42, -2), (1.8, 0), (E, 0)); hu = Tn((0, 0), (.6, 6), (1.2, 9, 'hit'), (1.8, 9), (2.14, 0), (E, 0)); c = Tn((0, 0), (.45, -1.2), (.8, -1.5), (1.02, -1.7), (1.2, .42, 'hit'), (1.34, .86), (1.74, .9), (1.98, -.4), (E, 0)); sp = Tn((0, 0), (.5, 1.6), (1.02, 2.1), (1.2, .6, 'hit'), (1.34, 0), (E, 0)); th = Tn((0, 0), (.5, -1), (1.02, -1.5), (1.2, .35, 'hit'), (1.36, 1), (1.74, 1), (2.0, 0), (E, 0))
    def grab(t, st, o): k = bump(1.34, 1.4, 1.7, 1.8, t); j = .035 * k * math.sin(70 * t); w = bump(.55, .7, .9, 1.02, t); pose(st, o, a(t) + .5 * k * math.sin(52 * t), 0, 0, (0, hu(t), z(t)), h(t), cu=tuple(c(t) + j + (.09 * w * math.sin(19 * t + 1.3 * i)) for i in range(4)), sp=sp(t), th=th(t) + j, ts=max(0, sp(t)), sw=12 * bump(1.15, 1.25, 1.35, 1.7, t))
    P.clip('grab', E, grab)
    E = .4; q = Tn((0, 0), (.07, 1), (.18, .4), (.28, -.05), (E, 0)); P.clip('hurt', E, lambda t, st, o: pose(st, o, 13 * max(0, q(t)), -4 * q(t), -5 * max(0, q(t)), (0, 1.5 * max(0, q(t)), 4 * q(t)), h=5 * max(0, q(t)), cu=(.32 * max(0, q(t)), .5 * max(0, q(t)), .42 * max(0, q(t)), .28 * max(0, q(t))), sp=1.2 * max(0, q(t)), ts=max(0, q(t))))
    E = .8; z = Tn((0, 0), (.16, -3), (.3, 4), (.7, 98), (E, 100)); a = Tn((0, 0), (.16, 0), (.4, 6), (E, 4)); c = Tn((0, 0), (.16, -.7), (.36, .35), (E, .5)); y = Tn((0, 0), (.16, 0), (.4, 7), (E, 9))
    P.clip('retreat', E, lambda t, st, o: pose(st, o, a(t), root=(0, y(t), z(t)), cu=al(c(t)), th=.3 * ease(.2, .5, t), sp=.6 * bump(0, .14, .2, .4, t), sw=0))
    return P.done((1., .12, .02))
# ================================================================ 壁の目
def eye(M):
    P = Prop(M); CL = 84
    def pose(st, o, lid=0., look=(0, 0), pu=(1, 1), ir=1., back=0., lt=0.):
        """lid: 瞼の閉じ (1 = 閉じる) pu: 瞳の幅と高さ ir: 虹彩の大きさ back: 奥へ引く"""
        st('lid_top', rx(-CL * lid - lt)); st('lid_bottom', rx(CL * lid + lt)); st('eyeball', ry(-look[0] * 3) @ rx(look[1] * 3), (0, 0, back + .9 * lid)); st('iris', None, (look[0], look[1], 0), V(ir, ir, 1)); st('pupil', None, (look[0] * 1.15, look[1] * 1.15, 0), V(pu[0], pu[1], 1))
    E = .6; l = Tn((0, 1), (.1, 1.), (.16, .9), (.22, .96), (.42, -.04), (E, 0)); P.clip('open', E, lambda t, st, o: pose(st, o, l(t), (0, 0), (Tn((0, .5), (.3, .4), (.46, 1.25), (E, 1))(t),) * 2, Tn((0, .8), (.3, .8), (.46, 1.08), (E, 1))(t)))
    L = 2.; lk = T((0, (0, 0)), (.25, (0, 0)), (.38, (.75, .2)), (.85, (.7, .3)), (.98, (-.75, -.1)), (1.45, (-.7, -.3)), (1.62, (0, 0)), (L, (0, 0))); P.clip('idle', L, lambda t, st, o: pose(st, o, .035 * (1 - math.cos(2 * math.pi * t / L)), lk(t), (1 + .06 * math.sin(4 * math.pi * t / L), 1), 1 + .03 * math.sin(4 * math.pi * t / L)), True)
    E = 1.2; px = Tn((0, 1), (.3, .55), (1., .22), (E, .2))
    def charge(t, st, o):
        k = ease(.1, 1.1, t); pose(st, o, .13 * ease(0, .4, t) + .004 * k * math.sin(80 * t), (.12 * k * math.sin(66 * t), .1 * k * math.sin(53 * t)), (px(t), 1 + .25 * k), 1 + .16 * k, .5 * k); u = (t / .4) % 1; i = int(t / .4 - 1e-6); s = (2.3 - 1.05 * u) if t < E - 1e-6 else 1.25; st('fx_charge', rz(60 * t / E * 3), (0, 0, -4.2), V(s, s, 1) * (.6 + .4 * k) * (ease(0, .15, u) if t < E - .02 else 0))
    P.clip('charge', E, charge)
    E = .8; px = Tn((0, .2), (.05, .15), (.1, 1.9, 'hit'), (.3, 1.7), (E, 1)); py = Tn((0, 1.25), (.05, 1.25), (.1, 1.45, 'hit'), (.3, 1.35), (E, 1)); ir = Tn((0, 1.16), (.05, 1.1), (.1, 1.45, 'hit'), (.35, 1.3), (E, 1)); l = Tn((0, .13), (.05, .16), (.1, -.07, 'hit'), (.4, -.05), (E, 0)); b = Tn((0, .5), (.1, -.8, 'hit'), (.16, 1.2), (.4, .6), (E, 0))
    def fire(t, st, o): pose(st, o, l(t), (0, 0), (px(t), py(t)), ir(t), b(t)); u = ease(.08, .5, t); s = (1.7 + 1.5 * u + .15 * math.sin(60 * t)) * bump(.06, .1, .18, .45, t); st('fx_flare', rz(35 * u), (0, 0, -4.4), V(s, s, 1 if s > 0 else 0))
    P.clip('fire', E, fire)
    E = .6; l = Tn((0, 0), (.1, -.05), (.34, 1.02, 'hit'), (.42, .93), (.5, 1), (E, 1)); P.clip('close', E, lambda t, st, o: pose(st, o, l(t), (0, 0), (1 - .4 * ease(.1, .3, t),) * 2, 1 - .15 * ease(.1, .34, t))); return P.done((1., .06, .02))
