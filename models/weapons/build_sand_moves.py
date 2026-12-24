"""砂王の双剣の動き (左右交互の斬り4種・背後への回り込み・乱れ斬り・砂煙・両手の刃を投げて戻す)。使い方: python3 build_sand_moves.py 出力.bbmodel
右手 weapon = 金の太陽の剣、左手 weapon_left = 石の翼の剣。刃は握りから前へ 20.6、斬る側へ 2.8 張り出す。"""
import sys
from dualkit import *
RIG = HERE + '/sand_king_moves/src/rig_sand_king_blank.bbmodel'
if not os.path.exists(RIG): make_rig(HERE + '/prism_hammer_moves/src/rig_player_original.bbmodel', RIG, 'rig_sand_king')
SRC = Src(RIG); M = Dual(SRC); P = lambda base, **k: dict(base, **k); TIP = 20.6
OUT = dict(throw=(.30, 9), throw_wait=(0, 9), catch=(0, .10))                                     # 手元に刃が無い時間
def swap(k):
    """左右を入れ替えた姿勢"""
    o = dict(k); fl = lambda v: (-v[0], *v[1:]); o.update(h=fl(k['lh']), lh=fl(k['h']), b=fl(k['lb']), lb=fl(k['b']), rho=-k['lrho'], lrho=-k['rho'])
    if 'ra' in k: o.update(ra=fl(k['la']), la=fl(k['ra']))
    else: o.update(ry=-k['ry'], yaw=-k['yaw'], roll=-k['roll'], hy=-k['hy'], lr=k['ll'], ll=k['lr'], pos=fl(k['pos']), step=fl(k['step']))
    return o
# ---------------- 全身。I = 低く構え、左の刃を前に、右の刃を脇に引いた姿勢
I = dict(pos=(0, -2.0, 0), ry=0, yaw=-22, lean=20, roll=0, hy=0, hp=4, h=(-9.6, 15.4, -4.6), b=(-16, 4), rho=-14, lh=(5.4, 17.2, -8.6), lb=(-30, 24), lrho=14, lr=0, ll=0, step=(0, 0, 0))
M.body('idle', 2.0, [(0, I), (1.0, P(I, pos=(0, -2.5, 0), lean=22, hp=5, h=(-9.7, 15.0, -4.8), b=(-17, 1), lh=(5.6, 16.8, -8.7), lb=(-31, 21))), (2.0, I)], loop=True, lead=0, legs=False)
# 左右交互の斬り。1・3 が右 (金)、2・4 が左 (石)。片方が斬る間にもう片方が引かれて次に備える
W1 = P(I, yaw=-56, lean=14, roll=-4, h=(-10.6, 20.0, -1), b=(-128, 14), rho=84, lh=(4, 18, -8.8), lb=(-24, 30), lr=-18, ll=20, step=(0, 0, .8))
H1 = P(I, yaw=20, lean=24, roll=3, h=(-5.0, 18.4, -10.2), b=(-10, 0), rho=90, lh=(10.4, 17, -1.6), lb=(60, 16), lrho=-40, lr=32, ll=-32, step=(0, 0, -2.8))
T1 = P(H1, yaw=50, lean=22, roll=6, hy=4, h=(1.0, 17.6, -9.8), b=(92, -8), lh=(10.8, 18, 1.6), lb=(100, 14), lrho=-70, lr=36, ll=-34, step=(0, 0, -3.4))
def cut(name, W, H, T, L=.32): M.body(name, L, [(0, I), (.07, W), (.12, H, 'hit'), (.135, P(H, yaw=H['yaw'] * 1.15)), (.175, T, 'hit'), (.205, P(T, lean=T['lean'] + 1, yaw=T['yaw'] * 1.04)), (L, I)])
cut('slash1', W1, H1, T1)
W2 = P(swap(W1), h=(-6, 17.4, -8), b=(24, 26), yaw=44); cut('slash2', W2, swap(H1), swap(T1))
W3 = P(W1, yaw=-44, lean=6, h=(-9.4, 27, -4.6), b=(-60, 98), rho=36, hp=0); H3 = P(H1, yaw=22, lean=28, h=(-4.4, 18, -10.2), b=(0, 8), rho=42); T3 = P(T1, yaw=42, lean=32, h=(2.0, 15.2, -9.4), b=(58, -22), rho=56)
cut('slash3', W3, H3, T3); cut('slash4', P(swap(W3), h=(-6, 17.4, -8), b=(24, 26)), swap(H3), swap(T3))
# 背後へ回り込む: 刃を胸の前で交差させて沈み、砂になって消える -> (ゲーム側で背後へ移す) -> 低い姿勢で現れ、両方の刃で挟み斬り
X = P(I, pos=(0, -4.2, 0), yaw=0, lean=34, hp=12, h=(-2.4, 17.6, -9.6), b=(48, 30), rho=30, lh=(2.4, 16.4, -9.2), lb=(-48, 30), lrho=-30, lr=26, ll=-34, step=(0, 0, 1))
GO = P(X, pos=(0, -5.0, 0), lean=46, yaw=26, roll=8, h=(-1.6, 15.6, -9.4), b=(62, 14), lh=(3.4, 14.6, -9), lb=(-60, 14), lr=-50, ll=46, step=(0, 0, -4.6))
M.body('vanish', .18, [(0, I), (.09, X), (.18, GO)])
AR = P(I, pos=(0, -4.6, 0), yaw=0, lean=38, hp=-4, h=(-11.4, 19, 2), b=(-122, 20), rho=80, lh=(11.4, 19, 2), lb=(122, 20), lrho=-80, lr=44, ll=-50, step=(0, 0, 3.6))
SC = P(I, pos=(0, -2.6, 0), yaw=0, lean=28, hp=2, h=(-4.6, 19.4, -10.2), b=(-14, 4), rho=88, lh=(4.6, 17.2, -10.2), lb=(14, -4), lrho=-88, lr=-40, ll=38, step=(0, 0, -5))
SX = P(SC, lean=32, h=(3.4, 19.6, -9.4), b=(64, 10), lh=(-3.4, 15.4, -9.2), lb=(-64, -10), step=(0, 0, -5.8))
M.body('backstab', .55, [(0, GO), (.05, AR), (.08, P(AR, yaw=-3, b=(-126, 21), lb=(126, 21))), (.12, SC, 'hit'), (.14, P(SC, b=(-6, 5), lb=(6, -5))), (.19, SX, 'hit'), (.29, P(SX, lean=33.5, b=(68, 10), lb=(-68, -10))), (.43, P(I, yaw=-6, lean=25, h=(-6.6, 17.4, -8), b=(10, 10), lh=(5, 17.2, -8.8), lb=(-28, 16), lr=-16, ll=15, step=(0, 0, -2.4))), (.55, I)])
# 乱れ斬り: 8回の交互の斬り (だんだん速い) -> 一瞬ためて、頭の上から両方で X に斬り下ろす
R = [(0, I)]; t = .10; q = 0; SEQ = [(W1, H1, T1), (W3, H3, T3), (P(W1, h=(-10, 15, -2), b=(-120, -12)), P(H1, h=(-4.6, 19.4, -10.2), b=(-4, 14), rho=128), P(T1, h=(1.6, 24, -9), b=(70, 48), rho=130)), (W1, H1, T1)]; HITS = []; GAP = [.12, .115, .11, .105, .10, .095, .09, .085]; mid = lambda a, b: tuple((np.array(a, float) + np.array(b, float)) / 2) if np.ndim(a) else (a + b) / 2; last = None
for k in range(8):                                                                               # 一方の振り切りが、もう一方の振りかぶりになる
    w, h, e = SEQ[(k // 2) % 4]; f = (lambda v: v) if k % 2 == 0 else swap; w2, h2, e2 = SEQ[((k + 1) // 2) % 4]; nx = swap if k % 2 == 0 else (lambda v: v); g = GAP[k]; side = ('h', 'b', 'rho') if k % 2 == 0 else ('lh', 'lb', 'lrho'); oth = ('lh', 'lb', 'lrho') if k % 2 == 0 else ('h', 'b', 'rho')
    low = dict(pos=(0, -2.6, 0), hy=0, hp=3, lr=(30, -30)[(k // 2) % 2], ll=(-30, 30)[(k // 2) % 2], step=(0, 0, -2 - .55 * k)); HH = P(f(h), **low); EE = P(f(e), **low); back = nx(w2)
    if k == 0: R.append((t - .035, P(w, **low)))
    for c in oth: EE[c] = back[c]; HH[c] = mid(last[c], back[c]) if k else HH[c]                  # 引き戻しは、次の相手の斬りの間にゆっくり
    last = EE; R += [(t, HH, 'hit'), (t + g * .5, EE)]; HITS.append(round(t, 3)); t += g
UPX = P(I, pos=(0, -.6, 0), yaw=0, lean=-14, hp=-6, h=(-8, 28.4, -5.4), b=(-46, 104), rho=30, lh=(8, 28.4, -5.4), lb=(46, 104), lrho=-30, lr=-30, ll=34, step=(0, 5, -5)); DNX = P(I, pos=(0, -3.4, 0), yaw=0, lean=36, hp=8, h=(-3, 19.4, -10), b=(6, -2), rho=40, lh=(3, 17.6, -10), lb=(-6, -6), lrho=-40, lr=46, ll=-46, step=(0, 0, -9)); ENX = P(DNX, lean=42, h=(4, 15.6, -9), b=(58, -12), lh=(-4, 13.6, -8.8), lb=(-58, -13), step=(0, 0, -9.6))
FIN = 1.14; HITS.append(FIN); R += [(FIN - .16, UPX), (FIN - .09, P(UPX, lean=-17, b=(-50, 110), lb=(50, 110), step=(0, 6, -5))), (FIN, DNX, 'hit'), (FIN + .02, P(DNX, b=(10, -4), lb=(-10, -8))), (FIN + .07, ENX, 'hit'), (FIN + .22, P(ENX, lean=43.5)), (FIN + .36, P(I, yaw=-8, lean=26, lr=16, ll=-16, step=(0, 0, -3))), (1.64, I)]
M.body('flurry', 1.64, R, lead=.006)
# 砂煙: 両方の刃を低く垂らして床の砂をすくい、体ごと一回転して巻き上げる。最後に刃を顔の前で交差させて隠れる
Z0 = P(I, pos=(0, -4.4, 0), ry=-26, yaw=-20, lean=36, hp=10, h=(-9.8, 14.2, -4.6), b=(-60, -17), rho=70, lh=(8.6, 14.6, -5.6), lb=(-40, -17), lrho=60, lr=34, ll=-30)
def spin(a, **k): return P(I, **dict(dict(pos=(0, -2.6, 0), ry=a, yaw=a, lean=12, hy=a, hp=0, h=(-12.2, 18.4, -3.6), b=(a - 76, 4), rho=86, lh=(12.2, 19.6, -1.6), lb=(a + 100, 10), lrho=86, lr=20, ll=-20), **k))
HD = P(I, pos=(0, -2.8, 0), ry=360, yaw=350, lean=18, hy=360, hp=4, h=(-3.4, 20.2, -9.6), b=(414, 40), rho=20, lh=(2.8, 18.6, -9.8), lb=(306, 40), lrho=-20, lr=22, ll=-24, step=(0, 0, 1.6)); I360 = P(I, ry=360, yaw=I['yaw'] + 360, hy=360, b=(I['b'][0] + 360, I['b'][1]), lb=(I['lb'][0] + 360, I['lb'][1]))
M.body('sandstorm', .9, [(0, I), (.16, Z0), (.20, P(Z0, ry=-30, lean=37)), (.28, spin(70, lean=24, b=(0, -14), lb=(130, -16), h=(-11.6, 15.4, -4), lh=(11.8, 16, -3)), 'lin'), (.36, spin(190), 'hit'), (.44, spin(300, b=(232, 20), lb=(396, 26), h=(-11.6, 21, -4.4), lh=(11.6, 22, -3.6)), 'lin'), (.54, HD), (.70, P(HD, pos=(0, -3.1, 0), lean=19)), (.9, I360)], lead=0)
# 投げる: 両腕を外へ引き、腕を交差させるように左右の刃を放つ -> 両手を広げて待つ -> 受け止めて半回転ぶん流す
A0 = P(I, pos=(0, -2.4, 0), yaw=-6, lean=-6, hp=-2, h=(-11.6, 22, 3.4), b=(-140, 30), rho=84, lh=(11.6, 22, 3.4), lb=(140, 30), lrho=-84, lr=-30, ll=30, step=(0, 0, 2.6))
A1 = P(I, pos=(0, -2.2, 0), yaw=0, lean=26, hp=0, h=(-5.4, 20.6, -10.4), b=(-8, 4), rho=90, lh=(5.4, 19.2, -10.4), lb=(8, 4), lrho=-90, lr=40, ll=-38, step=(0, 0, -4.6))
A2 = P(A1, lean=34, h=(2.6, 18.4, -9.6), b=(60, 0), lh=(-2.6, 15.8, -9.6), lb=(-60, 0), step=(0, 0, -5.2))
WT = P(I, pos=(0, -1.8, 0), yaw=0, lean=14, hp=0, h=(-10.6, 20.4, -7.4), b=(-20, 30), rho=80, lh=(10.6, 20.4, -7.4), lb=(20, 30), lrho=-80, lr=20, ll=-20, step=(0, 0, -1.6))
M.body('throw', .6, [(0, I), (.17, A0), (.22, P(A0, lean=-8, b=(-146, 31), lb=(146, 31))), (.30, A1, 'hit'), (.37, A2), (.44, P(A2, lean=35)), (.6, WT)])
M.body('throw_wait', .8, [(0, WT), (.4, P(WT, pos=(0, -2.1, 0), lean=15.5, h=(-10.8, 20.8, -7.3), b=(-21, 32), lh=(10.8, 20.8, -7.3), lb=(21, 32))), (.8, WT)], loop=True, lead=0)
CT = P(WT, pos=(0, -2.6, 0), lean=4, h=(-11.6, 20.6, .6), b=(-100, 14), lh=(11.6, 20.6, .6), lb=(100, 14), lr=-22, ll=20, step=(0, 0, 2.6))
M.body('catch', .5, [(0, WT), (.08, P(WT, lean=17, h=(-10.2, 21, -8))), (.10, P(WT, lean=15, b=(-26, 28), lb=(26, 28))), (.19, CT, 'hit'), (.27, P(CT, lean=2.5, b=(-108, 12), lb=(108, 12), step=(0, 0, 3.2))), (.40, P(I, yaw=-14, lean=17, h=(-10.4, 16.6, -4), b=(-40, 8), lh=(7.6, 17.6, -7.6), lb=(6, 22), lrho=0, lr=-8, ll=8, step=(0, 0, 1))), (.5, I)])
# ---------------- 一人称
V = dict(h=(-10, -10.6, 14.5), b=(14, 44), rho=-8, ra=(24, 42), lh=(10.6, -11.4, 14), lb=(-18, 40), lrho=8, la=(-26, 40))
M.first('idle_fp', 2.0, [(0, V), (1.0, P(V, h=(-10.1, -11.1, 14.5), b=(14, 42), lh=(10.7, -11.9, 14), lb=(-18, 38))), (2.0, V)], loop=True)
Vw = P(V, h=(-15.5, -7, 11.5), b=(-88, 28), rho=84, ra=(4, 42)); Vh = P(V, h=(-4.4, -7.6, 16.5), b=(-14, 10), rho=90, ra=(26, 34), lh=(13, -13, 12.4), lb=(16, 36)); Vt = P(Vh, h=(7, -9.4, 14.5), b=(70, 4), rho=88, ra=(54, 34), lh=(14.6, -13.6, 11), lb=(40, 34))
def cutv(name, W, H, T, L=.32): M.first(name + '_fp', L, [(0, V), (.07, W), (.12, H, 'hit'), (.135, P(H)), (.175, T, 'hit'), (.205, P(T)), (L, V)])
cutv('slash1', Vw, Vh, Vt); cutv('slash2', swap(Vw), swap(Vh), swap(Vt))
Vw3 = P(V, h=(-13, 1, 14), b=(-40, 92), rho=36, ra=(14, 62)); Vh3 = P(Vh, h=(-4, -6.6, 16.5), b=(-2, 16), rho=42); Vt3 = P(Vt, h=(6, -15, 14), b=(40, -20), rho=48, ra=(46, 26)); cutv('slash3', Vw3, Vh3, Vt3); cutv('slash4', swap(Vw3), swap(Vh3), swap(Vt3))
Vx = P(V, h=(-5.5, -9, 16), b=(46, 36), rho=30, ra=(30, 38), lh=(5.5, -10.4, 15.4), lb=(-46, 36), lrho=-30, la=(-30, 38)); Vg = P(Vx, h=(-3.4, -10.4, 15), b=(62, 16), lh=(3.4, -11.8, 14.4), lb=(-62, 16))
M.first('vanish_fp', .18, [(0, V), (.09, Vx), (.18, Vg)])
Vr = P(V, h=(-16, -6.4, 11.5), b=(-84, 24), rho=82, ra=(2, 42), lh=(16, -6.4, 11.5), lb=(84, 24), lrho=-82, la=(-2, 42)); Vs = P(V, h=(-6, -6.4, 17.5), b=(-16, 12), rho=88, ra=(24, 32), lh=(6, -8.6, 17.5), lb=(16, 4), lrho=-88, la=(-24, 32)); Vq = P(Vs, h=(3.6, -6.6, 15.6), b=(56, 14), ra=(48, 34), lh=(-3.6, -10.8, 15), lb=(-56, 2), la=(-48, 34))
M.first('backstab_fp', .55, [(0, Vg), (.05, Vr), (.08, P(Vr, h=(-16.4, -6.2, 11))), (.12, Vs, 'hit'), (.14, P(Vs, b=(-8, 12), lb=(8, 4))), (.19, Vq, 'hit'), (.29, P(Vq, b=(60, 14), lb=(-60, 2))), (.43, P(V, h=(-7, -11, 15), b=(26, 34), lh=(7, -12, 14.6), lb=(-28, 32))), (.55, V)])
K = [(0, V), (.065, Vw)]; SQ = [(Vw, Vh, Vt), (Vw3, Vh3, Vt3), (P(Vw, h=(-15, -13, 12), b=(-70, -4)), P(Vh, h=(-4, -6, 16.5), b=(-4, 24), rho=126), P(Vt, h=(7, -4, 15), b=(50, 46), rho=128, ra=(52, 38))), (Vw, Vh, Vt)]
for k in range(8):
    w, h, e = SQ[(k // 2) % 4]; f = (lambda v: v) if k % 2 == 0 else swap; back = (swap if k % 2 == 0 else (lambda v: v))(SQ[((k + 1) // 2) % 4][0]); HH, EE = P(f(h)), P(f(e))
    for c in (('lh', 'lb', 'lrho', 'la') if k % 2 == 0 else ('h', 'b', 'rho', 'ra')): EE[c] = back[c]; HH[c] = mid(last[c], back[c]) if k else HH[c]
    last = EE
    K += [(HITS[k], HH, 'hit'), (HITS[k] + GAP[k] * .5, EE)]
Vu = P(V, h=(-10, 2, 14.6), b=(-34, 96), rho=30, ra=(20, 56), lh=(10, 2, 14.6), lb=(34, 96), lrho=-30, la=(-20, 56)); Vd = P(V, h=(-4, -7, 16.8), b=(2, 8), rho=40, ra=(24, 32), lh=(4, -8.6, 16.8), lb=(-2, 4), lrho=-40, la=(-24, 32)); Ve = P(Vd, h=(4.6, -13.4, 14.4), b=(46, -12), ra=(44, 28), lh=(-4.6, -15, 14), lb=(-46, -16), la=(-44, 28))
M.first('flurry_fp', 1.64, K + [(FIN - .16, Vu), (FIN - .09, P(Vu, h=(-10.2, 2.8, 14.2), lh=(10.2, 2.8, 14.2))), (FIN, Vd, 'hit'), (FIN + .02, P(Vd, b=(5, 7), lb=(-5, 3))), (FIN + .07, Ve, 'hit'), (FIN + .22, P(Ve, h=(4.6, -13.8, 14.4))), (FIN + .36, P(V, h=(-9, -12.4, 14.4), b=(18, 36), lh=(9.6, -13, 14), lb=(-22, 34))), (1.64, V)])
Vz = P(V, h=(-14, -14.5, 12.5), b=(-50, 2), rho=70, ra=(8, 34), lh=(4, -15, 14), lb=(-50, 4), lrho=60, la=(-44, 34)); Vy = P(V, h=(4, -9, 15), b=(56, 14), rho=86, ra=(48, 36), lh=(15.4, -9, 11.6), lb=(76, 18), lrho=80, la=(-6, 40)); Vv = P(Vx, h=(-6, -7, 16), b=(40, 46), lh=(6, -8.6, 15.4), lb=(-40, 46))
M.first('sandstorm_fp', .9, [(0, V), (.16, Vz), (.20, P(Vz, h=(-14.4, -14.8, 12.2))), (.36, Vy, 'hit'), (.44, P(Vy, h=(5, -8, 14.6), b=(64, 22), lh=(15.8, -8, 11), lb=(84, 26))), (.54, Vv), (.70, P(Vv, h=(-6, -7.4, 16), lh=(6, -9, 15.4))), (.9, V)])
Vf = P(V, h=(-9.6, -9, 17.5), b=(-6, 40), rho=80, ra=(18, 30), lh=(9.6, -9, 17.5), lb=(6, 40), lrho=-80, la=(-18, 30))
M.first('throw_fp', .6, [(0, V), (.17, Vr), (.22, P(Vr, h=(-16.6, -6, 10.8), lh=(16.6, -6, 10.8))), (.30, P(Vs, h=(-6, -6, 20), lh=(6, -7.6, 20)), 'hit'), (.37, P(Vq, h=(2.6, -7.4, 18), lh=(-2.6, -10, 17.6))), (.44, P(Vq, h=(3, -7.8, 17.8), lh=(-3, -10.4, 17.4))), (.6, Vf)])
M.first('throw_wait_fp', .8, [(0, Vf), (.4, P(Vf, h=(-9.7, -8.6, 17.6), b=(-6, 42), lh=(9.7, -8.6, 17.6), lb=(6, 42))), (.8, Vf)], loop=True)
Vc = P(V, h=(-14.4, -9, 12), b=(-60, 24), rho=76, ra=(6, 42), lh=(14.4, -9, 12), lb=(60, 24), lrho=-76, la=(-6, 42))
M.first('catch_fp', .5, [(0, Vf), (.08, P(Vf, h=(-9.2, -8.4, 18.4), lh=(9.2, -8.4, 18.4))), (.10, P(Vf, b=(-10, 38), lb=(10, 38))), (.19, Vc, 'hit'), (.27, P(Vc, h=(-14.8, -9.6, 11.6), b=(-66, 22), lh=(14.8, -9.6, 11.6), lb=(66, 22))), (.5, V)])
LINKS = [['idle', 'slash1', 'slash2', 'slash3', 'slash4', 'idle', 'vanish', 'backstab', 'idle', 'flurry', 'idle', 'sandstorm', 'idle', 'throw', 'throw_wait', 'throw_wait', 'catch', 'idle']]
if __name__ == '__main__':
    for n, t in (('slash1', .12), ('slash2', .12), ('backstab', .12), ('flurry', FIN), ('sandstorm', .36), ('throw', .30), ('catch', .10)):
        W = M.world(n, t); print('  照合', n, t, *(f'{x} 手 {W[b][1].round(1)} 切っ先 {(W[b][1] - W[b][0][:, 2] * TIP).round(1)} 回転の芯 {(W[b][1] - W[b][0][:, 2] * 9).round(1)}' for x, b in (('右', 'weapon'), ('左', 'weapon_left'))))
    M.save(sys.argv[1]); print('当たる瞬間', HITS, '\nつながり')
    for s in ('', '_fp'): M.chain(*[n + s for n in LINKS[0]])
    print('検査')
    for n in M.len: M.screen(n) if n.endswith('_fp') else M.clip(n, OUT.get(n))
