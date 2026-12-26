"""謎解きの置物の動き: 問いの像、順番の台座、運命の扉、灯り皿"""
from gaol_move import *
import gaol as Z
rnd = Z.rnd
wht = lambda v: Z.lit((int(v), int(v), int(v)))
def statue_fx(M):
    M.bone('fx_halo', 'head', (0, 33, 4)); M.C('fx_halo', 'fh', (-4.25, 28.75, 3.75), (4.25, 37.25, 4.25), Z.pix(Z.star(17, 4, 5.4, 8), Z.IRN, pal={'#': lambda q: wht(255), 'o': lambda q: wht(190)}))
def button_fx(M):
    M.bone('fx_glow', 'cap', (0, 15.25, 0)); P = Z.circ(17, 2.2); H = Z.HOLE[5]
    def f(q):
        if q.face not in ('up', 'down'): return None
        i, j = q.i, q.j; h = 0 <= i - 6 < 5 and 0 <= j - 5 < 8 and H[j - 5][i - 6] == '#'; return wht(255) if P[j][i] == '#' or h else None
    M.C('fx_glow', 'gl_t', (-4.25, 15.35, -4.25), (4.25, 15.85, 4.25), Z.cut(f))
    def beam(q): u = (q.j + .5) / q.h; return None if q.face in ('up', 'down') or q.w <= 1 or rnd(q.i, 7, 3) * .55 + .012 * (q.i - 7.5) ** 2 > u + .1 else wht(90 + 165 * u)
    for k in range(4): a = 90. * k; M.C('fx_glow', f'gl_b{k + 1}', (-4, 14.6, -5.4), (4, 20.1, -4.9), Z.cut(beam), (0, a, 0), (0, 15, 0)); Z.share(M, 'gb')
def door_fx(M):
    M.bone('fx_seal', 'seal', (0, 22, -2.2)); M.C('fx_seal', 'fs', (-4.25, 17.75, -2.45), (4.25, 26.25, -1.95), Z.pix(Z.star(17, 3, 5, 12), Z.IRN, pal={'#': lambda q: Z.glowc(5.2), 'o': lambda q: Z.glowc(3)}))
def lamp_fx(M):
    M.bone('fx_flame', 'root', (0, 11.5, 0))
    for k, (x, z, w, h) in enumerate(((0, 0, 6, 8.5), (2, 1, 3.5, 5), (-1.8, 1.4, 3.5, 5.5), (.2, -2.2, 3.5, 4.5))): b = f'flame_{k + 1}'; M.bone(b, 'fx_flame', (x, 11.5, z)); Z.wisp(M, b, f'f{k + 1}', (x, 11.5 + .05 * k, z), w, h, 2 * k)
n_ = lambda f: (lambda t: num(f(t)))
def Tn(*k): return n_(T(*k))
EY = ('eyes_blue', 'eyes_gold', 'eyes_violet')
def statue(M):
    P = Prop(M); E = .8; e = Tn((0, 1), (.12, .7), (.26, 2.1), (.5, 1.7), (E, 1)); h = Tn((0, 0), (.12, -4), (.3, 5), (.55, 3), (E, 0))
    def right(t, st, o):
        st('head', rx(h(t))); u = ease(.14, .6, t); s = (1.5 + 1.3 * u) * bump(.14, .26, .5, .78, t); st('fx_halo', rz(50 * u), (0, 0, 3.6), V(s, s, 1 if s > 0 else 0)); st('halo', None, (0, 0, 0), 1 + .06 * bump(.14, .28, .4, .7, t))
        for n in EY: st(n, None, (0, 0, -.25 * bump(.12, .26, .5, .78, t)), V(1 + .16 * (e(t) - 1), e(t) ** .8, 1))
    P.clip('right', E, right); E = .6
    def wrong(t, st, o):
        a = bump(0, .06, .2, E, t); st('body', rz(1.7 * a * math.sin(2 * math.pi * 9 * t)), (.35 * a * math.sin(2 * math.pi * 11 * t), 0, 0)); st('head', ry(9 * a * math.sin(2 * math.pi * 5 * t)) @ rx(-5 * a)); st('halo', rz(5 * a * math.sin(2 * math.pi * 8 * t + 1)))
        for n in EY: st(n, None, (0, 0, 0), V(1, 1 - .75 * a, 1))
    P.clip('wrong', E, wrong); return P.done((.8, .05, .02))
def button(M):
    P = Prop(M); E = .5
    def light(t, st, o): s = Tn((0, 0), (.09, 1.12), (.16, 1), (.3, 1), (E, 0))(t); st('fx_glow', None, (0, 0, 0), V(1 if s > 0 else 0, s * (1 + .1 * math.sin(40 * t)), 1 if s > 0 else 0)); st('cap', None, (0, .25 * bump(0, .08, .14, .4, t), 0))
    P.clip('light', E, light); E = .4; P.clip('press', E, lambda t, st, o: st('cap', None, (0, Tn((0, 0), (.1, -2.6, 'hit'), (.17, -2.4), (.3, .25), (E, 0))(t), 0))); return P.done((.8, .05, .02))
def door(M):
    P = Prop(M); E = 1.2; sr = Tn((0, 0), (.06, 8), (.34, -360, 'hit'), (E, -360)); sy = Tn((0, 0), (.34, 0), (.62, 20.2, 'hit'), (E, 20.2)); ss = Tn((0, 1), (.3, 1), (.62, .62), (E, .62)); a = Tn((0, 0), (.5, 0), (.56, 1.5), (.98, 101), (1.08, 96), (E, 98))
    def open_(t, st, o):
        st('seal', rz(sr(t)), (0, sy(t), -2.9 * ease(.34, .5, t)), ss(t)); st('door_right', ry(a(t))); st('door_left', ry(-a(t))); u = ease(.26, .5, t); s = (1.1 + .7 * u) * bump(.26, .31, .4, .56, t); st('fx_seal', rz(40 * u), (0, 0, -2.4), V(s, s, 1 if s > 0 else 0))
    P.clip('open', E, open_); E = .5
    def shake(t, st, o): e = bump(0, .05, .2, E, t); w = math.sin(2 * math.pi * 10 * t); st('door_right', ry(2.6 * e * max(0, w))); st('door_left', ry(-2.6 * e * max(0, math.sin(2 * math.pi * 10 * t + 1.2)))); st('seal', rz(9 * e * w), (0, 0, -.3 * e)); s = .9 * bump(0, .06, .12, .4, t); st('fx_seal', None, (0, 0, -2.4), V(s, s, 1 if s > 0 else 0))
    P.clip('shake', E, shake); return P.done((.8, .05, .02))
def lamp(M):
    P = Prop(M); L = 2.
    def fl(st, t, k, w=1., h=1., sway=0.):
        st('fx_flame', ry(8 * sn(t, L)), (0, 0, 0), V(w, h, w) * (1 if h > 1e-3 else 0))
        for i in range(4): st(f'flame_{i + 1}', ry(10 * sn(t, L, 1, 1.6 * i)) @ rz(4 * sn(t, L, 2, 2.1 * i) + sway), (0, 0, 0), V(1 + .05 * sn(t, L, 3, i), 1 + .13 * sn(t, L, 4 + i % 2, 1.9 * i) + .06 * sn(t, L, 7, i), 1 + .05 * sn(t, L, 3, i)))
    E = .5; h = Tn((0, 0), (.06, .3), (.18, 1.4), (.32, .9), (E, 1)); w = Tn((0, .3), (.12, 1.25), (.3, .97), (E, 1)); P.clip('light', E, lambda t, st, o: fl(st, t * (1 - ease(.2, E, t)), 0, w(t), h(t) if t > 0 else 0))
    h2 = Tn((0, 1), (.1, 1.25), (.3, .3), (.42, .1), (E, 0)); w2 = Tn((0, 1), (.1, .8), (.3, .6), (E, .3)); P.clip('douse', E, lambda t, st, o: fl(st, t * ease(0, E, t), 0, w2(t), h2(t) if t < E - 1e-6 else 0, 14 * bump(.05, .2, .3, E, t))); P.clip('lit', L, lambda t, st, o: fl(st, t, 0), True); return P.done((1.5, .06, .025))
