"""冥晶の大鎌 (両手持ち) の動き。使い方: python3 build_umbral_moves.py 出力.bbmodel
刃は柄から横へ 18 張り出すので、刃を下へ向ける時 (rho が 0 に近い) は必ず柄の先を上げる (el を大きく)。"""
import sys
from movekit import *
SRC = Src(HERE + '/umbral_scythe_moves/src/rig_umbral_scythe_original.bbmodel'); M = Moves(SRC); M.SEP = 5.2; P = lambda base, **k: dict(base, **k)
TIP = dict(tip=9.5, drop=18.5)                                                                    # 切っ先の位置 (右手から)
# ---------------- 全身。I = 刃を右後ろへ引いた低い構え。E = reap の終わり (左後ろ、刃は下向き) で、reap_back の始まり
I = dict(pos=(0, -1.6, 0), ry=0, yaw=-28, lean=16, roll=0, hy=4, hp=4, h=(-5.8, 14.4, -6), b=(-126, 2), rho=64, lr=0, ll=0, step=(0, 0, 0))
M.two('idle', 2.4, [(0, I), (1.2, P(I, pos=(0, -2.0, 0), yaw=-31, lean=19, hp=6, b=(-129, 1), rho=63)), (2.4, I)], loop=True, lead=0, legs=False)
E = P(I, yaw=30, lean=14, hy=-4, h=(.6, 19, -9), b=(101, 24), rho=18)
W1 = P(I, pos=(0, -2.2, 0), ry=-14, yaw=-62, lean=12, roll=-4, hy=-10, h=(-6.6, 15.4, -5.2), b=(-167, 6), rho=88, lr=-24, ll=24, step=(0, 0, 1.2))
H1 = P(I, pos=(0, -2.2, 0), ry=8, yaw=24, lean=24, roll=2, hy=0, h=(-2.9, 17.2, -9.7), b=(-38, -6), rho=88, lr=32, ll=-32, step=(0, 0, -3.5))
T1 = P(H1, ry=22, yaw=64, lean=22, roll=6, hy=10, h=(-1.7, 17.6, -10.1), b=(80, -2), rho=84, lr=34, ll=-34, step=(0, 0, -4))
M.two('reap', .6, [(0, I), (.14, W1), (.175, P(W1, yaw=-66, b=(-173, 8))), (.25, H1, 'hit'), (.275, P(H1, yaw=27, b=(-32, -6))), (.335, T1, 'hit'), (.40, P(T1, yaw=67, b=(91, 4), rho=70)), (.60, E)])
W2 = P(I, pos=(0, -2.2, 0), ry=14, yaw=66, lean=12, roll=4, hy=10, h=(1.3, 20, -7.8), b=(147, 14), rho=-80, lr=24, ll=-24, step=(0, 0, 1.2))
H2 = P(H1, ry=-8, yaw=-24, roll=-2, h=(.8, 18.5, -10.3), b=(36, -6), rho=-88, lr=-32, ll=32); T2 = P(H2, ry=-22, yaw=-62, lean=22, roll=-6, hy=-10, h=(-2.4, 18.4, -8.3), b=(-96, 0), rho=-84, lr=-34, ll=34, step=(0, 0, -4))
M.two('reap_back', .6, [(0, E), (.14, W2), (.175, P(W2, yaw=70, b=(153, 16), rho=-88)), (.25, H2, 'hit'), (.275, P(H2, yaw=-27, b=(30, -6))), (.335, T2, 'hit'), (.40, P(T2, yaw=-64, b=(-104, 12), rho=-64)), (.50, P(I, yaw=-46, lean=17, h=(-4.6, 16, -7), b=(-117, 32), rho=6, lr=-14, ll=14, step=(0, 0, -1.5))), (.60, I)])
# ---------------- 一人称
R = dict(h=(-10, -10, 15), b=(-14, 46), rho=24, ra=(20, 42), la=(-40, 30))
M.two_first('idle_fp', 2.4, [(0, R), (1.2, P(R, h=(-10.1, -10.5, 15), b=(-15, 44.5), rho=26)), (2.4, R)], loop=True)
L0 = P(R, h=(9, -10, 14), b=(16, 46), rho=-24, ra=(52, 36), la=(-8, 40))
Fw = P(R, h=(-15, -7, 11), b=(-118, 26), rho=88, ra=(0, 40), la=(-66, 24)); Fh = P(R, h=(-4, -9, 15), b=(-38, 4), rho=88, ra=(24, 38), la=(-30, 34)); Ft = P(R, h=(11, -9, 12), b=(74, 6), rho=84, ra=(62, 34), la=(-6, 42))
M.two_first('reap_fp', .6, [(0, R), (.14, Fw), (.175, P(Fw, h=(-16, -6.7, 10.5), b=(-124, 28))), (.25, Fh, 'hit'), (.275, P(Fh, h=(-3, -9.1, 15), b=(-32, 4))), (.335, Ft, 'hit'), (.40, P(Ft, h=(12, -9.6, 12), b=(78, 10), rho=70)), (.60, L0)])
Gw = P(L0, h=(14, -8, 11), b=(108, 26), rho=-88, ra=(66, 30), la=(-4, 42)); Gh = P(Fh, h=(4, -9, 15), b=(38, 4), rho=-88, ra=(34, 38), la=(-22, 36)); Gt = P(R, h=(-12, -9, 12), b=(-74, 8), rho=-84, ra=(6, 42), la=(-58, 32))
M.two_first('reap_back_fp', .6, [(0, L0), (.14, Gw), (.175, P(Gw, h=(15, -7.7, 10.5), b=(114, 28))), (.25, Gh, 'hit'), (.275, P(Gh, h=(3, -9.1, 15), b=(32, 4))), (.335, Gt, 'hit'), (.40, P(Gt, h=(-13, -9.6, 12), b=(-78, 14), rho=-64)), (.60, R)])
if __name__ == '__main__':
    M.save(sys.argv[1]); print('つながり'); M.chain('idle', 'reap', 'reap_back', 'idle'); M.chain('idle_fp', 'reap_fp', 'reap_back_fp', 'idle_fp'); print('検査')
    for n in M.len:
        M.holding(n, **TIP); M.screen(n) if n.endswith('_fp') else M.clip(n, two=True)
