"""雷晶の剣 (逆手) の動き。使い方: python3 build_thunder_moves.py 出力.bbmodel"""
import sys
from movekit import *
SRC = Src(HERE + '/thunder_sword_moves/src/rig_thunder_sword_original.bbmodel'); M = Moves(SRC)
P = lambda base, **k: dict(base, **k)
# ---------------- 全身
I = dict(pos=(0, -1.4, 0), yaw=-20, lean=16, roll=0, hy=0, hp=2, a=(-14, -42), b=(-168, 6), s=(0, 0, 0), l=(12, -38), lr=0, ll=0, step=(0, 0, 0))
I2 = P(I, pos=(0, -1.75, 0), lean=17.5, hp=3, a=(-15, -39.5), b=(-168, 3), l=(13, -35))
M.body('idle', 2.0, [(0, I), (1.0, I2), (2.0, I)], loop=True, lead=0, legs=False)
WIND = P(I, pos=(0, -1.2, 0), yaw=-58, lean=6, roll=-4, hy=-6, a=(-104, -4), b=(-196, 10), l=(-18, -12), lr=-14, ll=16, step=(0, 0, .8))
HIT = P(I, pos=(0, -1.3, 0), yaw=26, lean=17, roll=3, hy=0, a=(38, -9), b=(-42, 2), s=(0, 0, -1.6), l=(110, -40), lr=30, ll=-30, step=(0, 0, -2.4))
THRU = P(HIT, yaw=50, lean=20, roll=5, hy=6, a=(74, -16), b=(12, -8), s=(0, 0, -2.6), l=(150, -38), lr=34, ll=-33, step=(0, 0, -3))
BACK = P(I, yaw=22, lean=17, hy=3, a=(36, -48), b=(-62, -40), s=(0, 0, -1.4), l=(80, -45), lr=18, ll=-18, step=(0, 0, -1.6))
M.body('slash', .4, [(0, I), (.085, WIND), (.15, HIT, 'hit'), (.17, P(HIT, yaw=28, a=(42, -9), b=(-36, 1))), (.215, THRU, 'hit'), (.25, P(THRU, yaw=51, a=(76, -17), b=(14, -10))), (.33, BACK), (.4, I)])
SINK = P(I, pos=(0, -1.6, 0), yaw=14, lean=30, hp=0, a=(28, -34), b=(-120, -4), s=(0, 0, -1), l=(60, -50), lr=-24, ll=34, step=(0, 0, .6))
FLY = P(I, pos=(0, -.8, 0), yaw=44, lean=48, roll=4, hy=0, hp=0, a=(70, -22), b=(-62, 4), s=(0, 0, -2.4), l=(158, -12), lr=-62, ll=44, step=(0, .4, -4))
M.body('dash_out', .15, [(0, I), (.06, SINK), (.15, FLY)])
COIL = P(FLY, yaw=52, a=(78, -20), b=(-48, 4))
CUT = P(FLY, yaw=-16, lean=36, roll=-2, a=(-46, -6), b=(-118, 3), s=(0, 0, 0), l=(100, -30), lr=-44, ll=44, step=(0, 0, -4))
END = P(FLY, yaw=-52, lean=30, roll=-6, hy=-8, hp=-2, a=(-116, 4), b=(-206, 14), s=(0, 0, 0), l=(52, -24), lr=-42, ll=46, step=(0, 0, -4))
M.body('dash_slash', .25, [(0, FLY), (.045, COIL), (.10, CUT, 'hit'), (.112, P(CUT, yaw=-18, a=(-50, -6), b=(-122, 3))), (.15, END, 'hit'), (.25, P(END, yaw=-55, lean=31, a=(-119, 3), b=(-210, 13)))])
END2 = P(END, yaw=-55, lean=31, a=(-119, 3), b=(-210, 13))
HOP = P(I, pos=(0, -.4, 0), yaw=-34, lean=-4, roll=-2, hp=4, a=(-58, -22), b=(-186, 12), l=(20, -8), lr=16, ll=40, step=(0, 2.6, -1.4))
M.body('dash_return', .15, [(0, END2), (.07, HOP), (.125, P(I, pos=(0, -1.9, 0), lean=18, a=(-16, -36), b=(-170, 2), l=(12, -30), lr=2, ll=4)), (.15, I)])
# ---------------- 一人称 (h = 手の位置: 右は -x, 下は -y, 奥行き)
R = dict(h=(-7.6, -9.2, 12.5), a=(46, 46), b=(-62, 20), lh=(12, -19, 8), l=(-20, 40))
M.first('idle_fp', 2.0, [(0, R), (1.0, P(R, h=(-7.7, -9.6, 12.5), a=(46, 44.5), b=(-63, 22))), (2.0, R)], loop=True)
Fw = P(R, h=(-14.5, -6.8, 11), a=(14, 42), b=(-104, 30)); Fh = P(R, h=(-3.4, -7.4, 12.5), a=(40, 40), b=(-26, 22)); Ft = P(R, h=(8.5, -9.4, 12), a=(58, 40), b=(22, 14)); Fb = P(R, h=(-1, -17, 12), a=(50, 48), b=(-30, 0))
M.first('slash_fp', .4, [(0, R), (.085, Fw), (.15, Fh, 'hit'), (.17, P(Fh, h=(-2.6, -7.5, 12.5), a=(41, 40), b=(-22, 21))), (.215, Ft, 'hit'), (.25, P(Ft, h=(9, -9.9, 12), b=(24, 13))), (.33, Fb), (.4, R)])
Fs = P(R, h=(-3, -11.5, 11.5), a=(54, 44), b=(-58, 14), lh=(12, -14, 10)); Ff = P(R, h=(5.5, -8.4, 11.5), a=(64, 38), b=(-50, 14), lh=(15.5, -10.5, 12), l=(-26, 44))
M.first('dash_out_fp', .15, [(0, R), (.06, Fs), (.15, Ff)])
Fc = P(Ff, h=(7.5, -8.2, 11.2), a=(66, 37), b=(-36, 16)); Fx = P(R, h=(-6, -6.6, 12.5), a=(34, 40), b=(-50, 24), lh=(17, -16, 9), l=(-26, 44)); Fe = P(R, h=(-11.4, -8.2, 13), a=(10, 44), b=(-76, 40))
Fe2 = P(Fe, h=(-11.8, -8.6, 13), a=(9, 44), b=(-78, 41))
M.first('dash_slash_fp', .25, [(0, Ff), (.045, Fc), (.10, Fx, 'hit'), (.112, P(Fx, h=(-6.6, -6.6, 12.5), a=(33, 40), b=(-52, 24))), (.15, Fe, 'hit'), (.25, Fe2)])
M.first('dash_return_fp', .15, [(0, Fe2), (.07, P(R, h=(-10.2, -12, 12.4), a=(28, 48), b=(-72, 32))), (.125, P(R, h=(-7.6, -10.2, 12.3))), (.15, R)])
# ================ 追加の技 1: 15秒間の連続瞬間移動。surge = 発動、blink1 / blink2 = 5マス先へ現れて斬る (交互に使う)。どれも idle の構えで始まり idle の構えで終わる
CR = P(I, pos=(0, -2.6, 0), yaw=-34, lean=30, hp=6, a=(-30, -30), b=(-176, 0), l=(40, -30), lr=16, ll=-18)
SKY = P(I, pos=(0, -.2, 0), yaw=10, lean=-12, roll=-2, hp=-22, a=(-10, 76), b=(96, 14), s=(0, .6, -.4), l=(140, -48), lr=18, ll=-18)
M.body('surge', .7, [(0, I), (.17, CR), (.30, SKY, 'hit'), (.44, P(SKY, lean=-14, hp=-25, a=(-10, 79), b=(98, 16))), (.56, P(I, yaw=-4, lean=20, hp=4, a=(10, -20), b=(-120, 0), l=(60, -40), lr=10, ll=-10)), (.7, I)])
LOW = dict(pos=(0, -2.2, 0), lean=44, hp=0, hy=0)
B0 = P(WIND, **LOW, yaw=-46, roll=-4, l=(60, -8), lr=-54, ll=40, step=(0, .3, -4)); B1 = P(HIT, **P(LOW, lean=36), l=(150, -22), lr=46, ll=-48, step=(0, 0, -5)); B2 = P(THRU, **P(LOW, lean=34), l=(166, -20), lr=48, ll=-50, step=(0, 0, -6))
M.body('blink1', .3, [(0, I), (.05, P(B0, step=(0, 0, 0), lean=30, lr=-20, ll=24)), (.083, B0), (.14, B1, 'hit'), (.185, B2, 'hit'), (.215, P(B2, yaw=52, a=(76, -17), b=(14, -10))), (.3, I)], lead=0)
M.body('blink2', .3, [(0, I), (.05, P(COIL, step=(0, 0, 0), lean=30, lr=20, ll=-24)), (.083, P(COIL, pos=(0, -2.2, 0), lr=40, ll=-54)), (.14, P(CUT, pos=(0, -2.2, 0), lr=-48, ll=46, step=(0, 0, -5)), 'hit'), (.185, P(END, pos=(0, -2.2, 0), lr=-50, ll=48, step=(0, 0, -6)), 'hit'), (.215, P(END, pos=(0, -2.2, 0), lr=-48, ll=46, yaw=-54, a=(-118, 3), b=(-209, 13))), (.3, I)], lead=0)
# ================ 追加の技 2: 前方の空間を瞬間移動しながら切り刻む。体の移動も動きの中 (root) に入っている
FC = np.array([0, 0, -48.]); CUTS = [(65, 0), (-115, 0), (150, 0), (-35, 0), (-100, 0)]; T0, TC = .20, .12    # 斬る中心、進む向き (0=前, +=左)
def flurry_at(t):
    k = int((t - T0) / TC + 1e-6) if t > T0 - 1e-6 else -1
    if k < 0 or t > 1.12 - 1e-6: return np.zeros(3), 0
    if k < 5: d = vec(CUTS[k][0], 0); u = (t - T0) / TC - k; return FC + d * (-34 + 62 * u), CUTS[k][0]                   # 中心を突き抜ける
    u = min(1, max(0, (t - .84) / .14)); return FC + [0, 40 * (1 - u ** 1.6), 10], 0
QR, QL = P(B0, step=(0, 0, 0)), P(COIL, pos=(0, -2.2, 0), step=(0, 0, 0)); CA, CB = P(B1, step=(0, 0, 0)), P(CUT, pos=(0, -2.2, 0), step=(0, 0, 0)); K = [(0, I), (.13, P(CR, lean=34)), (T0 - .017, P(QR, lr=-30, ll=30))]
for k in range(5): t = T0 + TC * k; K += [(t, QL if k % 2 else QR), (t + .06, CB if k % 2 else CA, 'hit')]
DIVE = P(I, pos=(0, 0, 0), yaw=14, lean=10, hp=30, a=(-6, 70), b=(4, 62), l=(150, 20), lr=30, ll=-44); STAB = P(I, pos=(0, -3.4, 0), yaw=24, lean=48, hp=10, a=(16, -46), b=(30, -28), s=(0, 0, -1.4), l=(160, 4), lr=48, ll=-52)
K += [(.80, DIVE), (.86, DIVE), (.98, STAB, 'hit'), (1.10, P(STAB, lean=50)), (1.133, P(END, pos=(0, -2.4, 0), lean=18, yaw=-40, hp=8, lr=-26, ll=26, step=(0, 0, 0))), (1.26, P(END, pos=(0, -2.2, 0), lean=16, yaw=-44, hp=4, lr=-24, ll=24, step=(0, 0, 0))), (1.5, I)]
M.body('flurry', 1.5, K, lead=0, jump=flurry_at)
# ---- 一人称
Fu = P(R, h=(-6.5, -1.5, 14), a=(24, 62), b=(70, 24), lh=(12, -17, 9))
M.first('surge_fp', .7, [(0, R), (.17, P(R, h=(-8.6, -12.5, 11.5), b=(-74, 10))), (.30, Fu, 'hit'), (.44, P(Fu, h=(-6.5, -1.1, 14), b=(72, 26))), (.7, R)])
M.first('blink1_fp', .3, [(0, R), (.05, P(Fw, h=(-13.4, -8, 11))), (.083, Fw), (.14, Fh, 'hit'), (.185, Ft, 'hit'), (.215, P(Ft, h=(9, -9.9, 12), b=(24, 13))), (.3, R)])
M.first('blink2_fp', .3, [(0, R), (.05, Ff), (.083, Fc), (.14, Fx, 'hit'), (.185, Fe, 'hit'), (.215, Fe2), (.3, R)])
K = [(0, R), (.13, P(R, h=(-9, -12, 11.5), b=(-76, 12))), (T0 - .017, Fw)]
for k in range(5): t = T0 + TC * k; K += [(t, Fc if k % 2 else Fw), (t + .06, P(Fx if k % 2 else Fh, h=((-6, -5, 14) if k % 2 else (-3, -5 - k, 14))), 'hit')]
M.first('flurry_fp', 1.5, K + [(.80, Fc), (.86, P(R, h=(-6, 1, 14), a=(24, 60), b=(-10, 60))), (.98, P(R, h=(-3, -9, 15), a=(30, 26), b=(-16, -6)), 'hit'), (1.10, P(R, h=(-3, -9.6, 15), a=(30, 26), b=(-16, -8))), (1.2, P(Fe, h=(-11, -9, 13))), (1.5, R)])
if __name__ == '__main__':
    M.save(sys.argv[1]); print('つながり')
    M.chain('idle', 'slash', 'idle', 'dash_out', 'dash_slash', 'dash_return', 'idle', 'surge', 'idle', 'blink1', 'blink2', 'blink1', 'idle', 'flurry', 'idle'); M.chain('idle_fp', 'slash_fp', 'idle_fp', 'dash_out_fp', 'dash_slash_fp', 'dash_return_fp', 'idle_fp', 'surge_fp', 'idle_fp', 'blink1_fp', 'blink2_fp', 'blink1_fp', 'idle_fp', 'flurry_fp', 'idle_fp'); print('検査')
    for n in M.len: (M.screen if n.endswith('_fp') else M.clip)(n)
