#!/usr/bin/env python3
"""吊り香炉の司祭長 censer_canon: 前の立てが割れた高い司教冠、片目だけの白磁の仮面。色ガラスの窓を裾に並べた長い外套。右手から長い鎖、先に小さな聖堂の形をした香炉。余った鎖は左手へたるむ。"""
from cathedral import *
M = Model('censer_canon', 256, 2, SH, uvh=160); C, S, bone = M.C, M.S, M.bone; rb = lambda l=0., k=6., **kw: robe(l, k, **kw)
base(M, (0, 18, 0), (0, 22.5, 0), (0, 31, -.75), (6.25, 29, 0), (7.25, 22.5, 0), (2.75, 18, 0), (2.75, 10, -.4), (2.75, 2.5, 0), (6, 30, 0))
for n, z, r in (('front', -3.5, 5), ('back', 3.5, -4)): bone(f'cloth_{n}', 'body', (0, 19.5, z), (r, 0, 0))
RH, LH = np.array([10.5, 26.5, -9]), np.array([-7, 21.5, -8.5]); limb(M, 'right_arm', 'right_forearm', (7.5, 15, 0), RH, (1, -.6, .5)); limb(M, 'left_arm', 'left_forearm', (-7.5, 15, 0), LH, (-1, -.6, .4)); feet(M, 2.75, 2.5, lambda s: (3.4 * s, 2.5, -.9 * s), 10)
# ---- 仮面: 左右で割れ、右 (画面の左) は空洞に赤と黄の光
def inner(q):
    if q.face != 'north': return VOID
    d = math.hypot((q.x - 1.7) * .95, (q.y - 34.4) * 1.1); r = math.hypot(q.x * .7, q.y - 32.2); return gc('y', 6.6 - 1.6 * d) if d < 1. else gc('r', 5.6 - 1.5 * d) if d < 2. else gc('r', 2.4 - .6 * r) if r < 2.6 else VOID
C('head', 'void', (-3, 31, -3.25), (3, 37.5, 2.75), inner)
def mask(q):
    if q.face not in ('north', 'south'): return None
    x, y = q.x, q.y; e = -.1 + .5 * (int(y * 2) % 5 in (1, 2)) + .3 * math.sin(y * 1.7); ed = 3.4 - max(0, 33 - y) * .55
    if abs(x) > ed or x > e and y > 31.9: return None
    if x > e - .55 and y > 31.9: return ramp(AU, 4.8)
    if abs(x + 1.8) < 1.15 and abs(y - 34.4 - .1 * (x + 1.8)) < .55: return gc('y', 4.8) if y < 34.5 else ramp(LD, .8)
    if abs(x + 1.8) < .3 and 32.2 < y < 33.9: return gc('r', 3.4)
    if -1.6 < x < .6 and abs(y - 32.1) < .26: return ramp(LD, 1.)
    return ramp(WH, 6.7 - .25 * abs(x + 1) - .12 * (37 - y))
C('head', 'mask', (-3.5, 30.75, -4.1), (3.5, 37.5, -3.6), cut(mask)); C('head', 'nape', (-3.5, 30.5, 1.), (3.5, 37, 3.75), rb(-.6, 4)); S('head', 'cheek', (2.75, 31, -3.4), (3.9, 37, 2), rb(-.4, 4))
# ---- 司教冠: 前後2枚の尖った立て。前は右上が欠け、割れ目から中の光がもれる
mt = lancet(0, 36.75, 9, 13, 'ryr', 'bar', rim='G', rw=.55, k=.95, v=3.3, seed=1)
def crown(q):
    c = mt(q); x, y = q.x, q.y
    if c is None: return None
    if y > 41 and x > .4 + .5 * (int(y * 2) % 3 == 0) + (46.5 - y) * .28: return None
    if y > 41 and x > .4 + (46.5 - y) * .28 - .6: return ramp(AU, 4.7)
    if abs(x) < .75 and 38.5 < y < 47 or abs(x) < 2.75 and abs(y - 43.2) < .6: return ramp(AU, 4.2 - .4 * (x > 0))
    if y < 38.6: return ramp(WH, 5.4) if (q.i + 1) % 4 else ramp(AU, 4)
    return c if abs(x) > 1 else ramp(LD, 1)
C('head', 'mit_f', (-4.5, 36.75, -4.6), (4.5, 49.75, -3.9), cut(crown)); C('head', 'mit_b', (-4.25, 36.75, 2.9), (4.25, 48.25, 3.5), lancet(0, 36.75, 8.5, 11.5, 'yr', 'latt', k=.95, v=3., n=7)); C('head', 'mit_in', (-3.75, 37, -3.95), (3.75, 41, 3), lambda q: rb(.2, 4)(q) if not flat_(q) else gc('r', 3. - .3 * math.hypot(q.x, q.z)))
C('head', 'mit_band', (-4.6, 36.5, -4.9), (4.6, 38.25, 3.9), panes('ry', 4, 3.6)); C('head', 'mit_gem', (-1, 36.4, -5.5), (1, 38.4, -4.7), glassbox('y', 4.4), (0, 0, 45), (0, 37.4, -5)); S('head', 'mit_s', (3.6, 38, -3.4), (4.2, 41.25, 2.6), gi(rb(.1, 4), 1, 't')); archrim(M, 'head', 'mb', 0, 40.7, 3.25, 9, 1.1, .8, au(.1), 3, k=.95)
for s, m in side2(): bone(f'lappet_{m[0]}', 'head', (2 * s, 37.5, 4), (6, 0, 3 * s)); C(f'lappet_{m[0]}', f'lap_{m[0]}', *mm(s, (1, 24.5, 3.9), (3, 37.75, 4.4)), rags(dash(rb(.6, 5), AU, 4., at=(0,)), 24.5, 1, 3, .5, GL['r']))
twin(M, 'lap_r', 'lap_l')
# ---- 胴: 白い祭服、赤と黄のストラ、肩から前へ下がる幅広の帯
C('chest', 'torso', (-5, 22, -3), (5, 30, 3), rb(-.4)); C('body', 'waist', (-4.25, 17.5, -2.75), (4.25, 23, 2.75), rb(-.7)); C('body', 'cinct', (-4.75, 18.75, -3.25), (4.75, 20.5, 3.25), au(.1)); C('chest', 'neck', (-3, 29.5, -2.75), (3, 31.25, 2.75), rb(-1.4))
S('chest', 'stole', (.75, 20, -4), (3.25, 30, -3), lambda q: panes('ry', 6, 3.3)(q))
for s, n in side2(): bone(f'tab_{n[0]}', 'body', (2 * s, 19.75, -3.75), (4, 0, 2 * s)); C(f'tab_{n[0]}', f'tb_{n[0]}', *mm(s, (.75, 6.5, -4.25), (3.25, 20.25, -3.75)), rags(panes('ry', 6, 3.3), 6.5, .75, 3, .5, AU))
twin(M, 'tb_r', 'tb_l'); C('cloth_front', 'alb_f', (-4, 2.25, -3.9), (4, 19.5, -3.4), rags(rb(-.2, 5), 2.25, 1.25, 5, .7, AU)); C('body', 'alb', (-4, 10, -3), (4, 18.5, 3), rb(-1.1))
# ---- 外套: なで肩の上掛け、前は左右に開き、後ろは引きずる長さ。裾に尖頭アーチの窓が並ぶ
def arcade(p, cs, y0, w, h, cols='ry', axis='x', v=3.4):
    W = [lancet(c, y0, w, h, cols[k % len(cols)] * 2, 'bar', under=p, faces=('north', 'south', 'east', 'west'), axis=axis, v=v, seed=k) for k, c in enumerate(cs)]
    def f(q): x = q.x if axis == 'x' else q.z; return W[min(range(len(cs)), key=lambda i: abs(cs[i] - x))](q) if (q.face in ('north', 'south')) == (axis == 'x') else p(q)
    return f
C('chest', 'cope_1', (-7.5, 26.75, -4.25), (7.5, 30.25, 4.25), rb(.3, 5)); C('chest', 'cope_2', (-5.5, 29.75, -3.6), (5.5, 31.5, 3.6), rb(.6, 5)); C('chest', 'morse', (-2.25, 27.25, -5.4), (2.25, 30.5, -4.1), rosep(0, 28.9, 1.6, 'y', 6, faces=('north',), under=au(.3, 0), rim=.3)); C('chest', 'morse_g', (-.75, 28.1, -5.8), (.75, 29.6, -5.2), glassbox('r', 4.4), (0, 0, 45), (0, 28.9, -5.4))
for s, m in side2(): C('chest', f'col_{m[0]}', *mm(s, (3.25, 30.5, -3.9), (4.75, 35, 3.5)), lambda q: ramp(AU, 4.4) if q.j < 1 and not flat_(q) else latt('r', 6, 2.8, rim=au(0))(q) if q.face == ('east' if 1 else 'west') else rb(.4, 4)(q), (0, 0, -16 * s), (4 * s, 30.5, 0))
twin(M, 'col_r', 'col_l'); C('chest', 'col_b', (-4.25, 30.5, 2.9), (4.25, 35.5, 4.2), lambda q: ramp(AU, 4.4) if q.j < 1 and not flat_(q) else latt('r', 6, 2.8, rim=au(0))(q) if q.face == 'south' else rb(.4, 4)(q), (-12, 0, 0), (0, 30.5, 3.5))
for s, n in side2(): bone(f'cope_{n[0]}', 'chest', (6.5 * s, 28.5, 0), (0, 0, 8 * s)); C(f'cope_{n[0]}', f'cp_{n[0]}', *mm(s, (6.25, 4.5, -4), (6.85, 28.75, 4.75)), rags(arcade(rb(.1, 6), (-2, 2.5), 5.75, 3.5, 6.5, 'ry', 'z'), 4.5, .75, 6, .6, AU)); C(f'cope_{n[0]}', f'cpf_{n[0]}', *mm(s, (3.75, 4.5, -4.6), (6.6, 28.5, -4)), rags(lambda q: ramp(AU, 4.2) if q.face == 'north' and abs(abs(q.x) - 4) < .3 else rb(.5, 6)(q), 4.5, .75, 6, .6, AU))
twin(M, 'cp_r', 'cp_l'); twin(M, 'cpf_r', 'cpf_l')
back = arcade(rb(.2, 6), (-4.5, 0, 4.5), 4.5, 3.75, 7, 'ryr'); big = rosep(0, 22, 4.6, 'ryry', 8, faces=('south',), under=rb(.2, 6), v=3.3)
bone('train_1', 'chest', (0, 28.5, 4.25), (-7, 0, 0)); C('train_1', 'tr_1', (-7, 15.5, 4.1), (7, 29, 4.7), cut(lambda q: None if q.face == 'down' else big(q))); bone('train_2', 'train_1', (0, 15.75, 4.4), (-7, 0, 0)); C('train_2', 'tr_2', (-7.75, 2.5, 4.05), (7.75, 15.75, 4.65), rags(back, 2.5, 1, 9, .7, AU))
# ---- 腕: 広い袖
S('right_arm', 'arm', (4.75, 21.5, -2.4), (9.25, 29.5, 2.4), rb(.2, 5)); S('right_forearm', 'sleeve', (5, 17.75, -2.75), (9.75, 24, 2.75), rb(.3, 5)); S('right_forearm', 'cuff', (4.6, 16.25, -3.25), (10.15, 18.5, 3.25), lambda q: (VOID if q.face == 'down' and min(edge(q)) > 0 else panes('ry', 5, 3.4)(q))); S('right_forearm', 'hand', (5.9, 13.5, -1.6), (9.1, 16.75, 1.6), ld(.7)); S('right_forearm', 'ring', (6.6, 14, -2.1), (8.4, 15.25, -1.4), au(.4, 0))
S('right_leg', 'thigh', (.75, 9.5, -2), (4.75, 18, 2), rb(-1.6)); S('right_shin', 'shin', (.9, 2.25, -1.9), (4.6, 10.5, 1.9), rb(-1.6)); S('right_foot', 'boot', (.8, 0, -4), (4.7, 2.75, 2), gi(ld(.4), 1, 'b'))
# ---- 香炉: 小さな聖堂。四方に窓、切妻と尖塔。骨 censer の原点は吊り輪の上
q = hang(M, 'grip', 'right_forearm', RH); B = np.array([10.5, 17.25, -9.]); bone('censer', 'root', fl(B)); A = lambda n, a, z, p, *r, **k: C('censer', n, B + a, B + z, p, *r, **k)
def nave(q):
    if flat_(q): return au(0, 0)(q)
    x, y = (q.z - B[2] if q.face in ('east', 'west') else q.x - B[0]), q.y - B[1]; d = archd(x, y, 5.5, -10., -12.6)
    if d < 0: return au(0, .1)(q)
    if d < .5 or abs(x) < .3 and y < -8.6: return ramp(LD, 1.6)
    return gc('y' if y < -10.6 + .8 * math.sin(x * 2.4) else 'r', 5.2 - .35 * (y + 12.6) + (rnd(q.i, q.j, q.n) - .5) * .8)
A('cn_ring', (-1.25, -2.25, -.4), (1.25, .25, .4), pix(circ(5, 1.4), AU, 1.)); A('cn_tip', (-.5, -3.5, -.5), (.5, -1.75, .5), au(.6, 0)); [A(f'cn_sp{k + 1}', (-w / 2, y0, -w / 2), (w / 2, y1, w / 2), gi(ld(1.), 1, 'b', gap=0)) for k, (w, y0, y1) in enumerate(((1.5, -4.75, -3.25), (2.5, -6, -4.6), (4, -7.25, -5.9)))]
A('cn_roof', (-3, -8.25, -3), (3, -7.1, 3), au(.2)); A('cn_nave', (-3.5, -13, -3.5), (3.5, -8, 3.5), nave); A('cn_gb1', (-2, -8.4, -3.9), (2, -6.5, 3.9), au(.3)); A('cn_gb2', (-3.95, -8.35, -2), (3.95, -6.55, 2), au(.3))
for k, (a, b) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1))): A(f'cn_pn{k + 1}', (3.6 * a - .75, -13.25, 3.6 * b - .75), (3.6 * a + .75, -7.25, 3.6 * b + .75), ld(1.2)); share(M, 'pn'); A(f'cn_pt{k + 1}', (3.6 * a - .4, -7.4, 3.6 * b - .4), (3.6 * a + .4, -5.6, 3.6 * b + .4), au(.6, 0)); share(M, 'pt')
A('cn_base', (-4.5, -14.25, -4.5), (4.5, -12.9, 4.5), gi(ld(.6), 1, 'tb', gap=.04)); A('cn_bowl', (-3.25, -15.75, -3.25), (3.25, -14.1, 3.25), au(0)); A('cn_foot', (-1.5, -16.75, -1.5), (1.5, -15.6, 1.5), ld(.8)); bone('ember', 'censer', fl(B + [0, -8, 0])); flame(M, 'ember', 'em', B + [0, -8.5, 0], 3.5, 4.5, 'r', 2)
# ---- 鎖: 香炉の輪から右手を通り、左手までの1本。輪1つが1つの骨
NL, LK = 13, 2.75
for k in range(NL): b = f'chain_{k + 1}'; p = B + [0, LK * k * .1, 0]; bone(b, 'root', fl(p)); C(b, f'ch_{k + 1}', p + [-.75, -.375, -.25], p + [.75, LK + .375, .25], linkf(AU if 0 else IRN, .9), (0, 45 + 90 * (k % 2), 0), fl(p)); share(M, 'chain')
import cath_big as Z; Z.canon_rest(M, NL, LK, RH, LH, B); Z.canon_fx(M)
if __name__ == '__main__': finish(M, getattr(Z, 'canon', None))
