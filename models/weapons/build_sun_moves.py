"""陽鉄の大剣 (両手持ち) の動き。使い方: python3 build_sun_moves.py 出力.bbmodel"""
import sys
from movekit import *
SRC = Src(HERE + '/sun_greatsword_moves/src/rig_sun_greatsword_original.bbmodel'); M = Moves(SRC); P = lambda base, **k: dict(base, **k)
# ---------------- 全身。I = 切っ先を右斜め下へ落とした下段。E = swing1 の終わり (左の下段) で、swing2 の始まり
I = dict(pos=(0, -1.2, 0), ry=0, yaw=12, lean=14, roll=0, hy=0, hp=4, h=(-1.5, 16.5, -9), b=(-50, -16), rho=0, lr=0, ll=0, step=(0, 0, 0))
M.two('idle', 2.4, [(0, I), (1.2, P(I, pos=(0, -1.6, 0), lean=17, hp=5, b=(-50.5, -17))), (2.4, I)], loop=True, lead=0, legs=False)
E = P(I, yaw=-12, lean=14, h=(1, 16.5, -9), b=(46, -16))
W1 = P(I, pos=(0, -1.6, 0), ry=-16, yaw=-74, lean=7, roll=-5, hy=-12, h=(-5, 18, -7), b=(-160, 16), rho=90, lr=-24, ll=22, step=(0, 0, 1.5))
H1 = P(I, pos=(0, -1.6, 0), ry=6, yaw=34, lean=19, roll=2, h=(-1, 18.5, -9.5), b=(-10, -3), rho=90, lr=30, ll=-30, step=(0, 0, -3))
T1 = P(H1, ry=22, yaw=66, lean=20, roll=6, hy=10, h=(0, 18, -9.5), b=(112, -7), lr=32, ll=-32, step=(0, 0, -3.5))
M.two('swing1', .9, [(0, I), (.26, W1), (.315, P(W1, yaw=-78, b=(-166, 18))), (.40, H1, 'hit'), (.445, P(H1, yaw=37, b=(-4, -3))), (.545, T1, 'hit'), (.65, P(T1, yaw=69, lean=22, b=(118, -10))), (.9, E)])
W2 = P(I, pos=(0, -1.6, 0), ry=16, yaw=74, lean=7, roll=5, hy=12, h=(2, 18, -7), b=(152, 16), rho=-90, lr=22, ll=-24, step=(0, 0, 1.5))
H2 = P(H1, ry=-6, yaw=-34, roll=-2, h=(1, 18.5, -9.5), b=(10, -3), rho=-90, lr=-30, ll=30); T2 = P(H2, ry=-22, yaw=-62, lean=20, roll=-6, hy=-10, h=(-2, 18, -9.5), b=(-112, -7), lr=-32, ll=32, step=(0, 0, -3.5))
M.two('swing2', .9, [(0, E), (.26, W2), (.315, P(W2, yaw=78, b=(158, 18))), (.40, H2, 'hit'), (.445, P(H2, yaw=-37, b=(4, -3))), (.545, T2, 'hit'), (.65, P(T2, yaw=-65, lean=22, b=(-118, -10))), (.9, I)])
UP = P(I, pos=(0, -.4, 0), yaw=-6, lean=-14, hy=0, hp=-8, h=(-1.5, 28, -9.5), b=(-4, 104), lr=20, ll=-20, step=(0, 0, 1.2)); UP2 = P(UP, lean=-20, b=(-4, 114), hp=-12)
SL = P(I, pos=(0, -1.8, 0), yaw=20, lean=42, hp=14, h=(-1, 17, -9.5), b=(0, -12.5), lr=44, ll=-46, step=(0, 0, -5)); SL2 = P(SL, lean=43.5, b=(0, -13))
M.two('slam', 1.1, [(0, I), (.34, UP), (.46, UP2), (.55, SL, 'hit'), (.62, SL2), (.70, SL), (.90, P(I, pos=(0, -1.7, 0), yaw=20, lean=28, hp=8, b=(-26, -15), lr=18, ll=-18, step=(0, 0, -2))), (1.1, I)])
GA = P(I, pos=(0, -1.9, 0), yaw=16, lean=24, hp=8, h=(-1.5, 17, -9), b=(-40, 34), lr=14, ll=-16); IG = P(I, pos=(0, 0, 0), yaw=0, lean=-20, hp=-24, h=(-1, 28.5, -9), b=(0, 86), lr=16, ll=-14, step=(0, .0, 0))
M.two('ignite', .8, [(0, I), (.25, GA), (.40, IG, 'hit'), (.55, P(IG, lean=-23, b=(0, 88))), (.68, P(I, lean=6, yaw=10, h=(-1.5, 19, -9), b=(-34, 30), lr=6, ll=-6)), (.8, I)])
# ---------------- 一人称
R = dict(h=(-9.5, -11, 14), b=(-26, 34), rho=52, ra=(22, 42), la=(-38, 34))
M.two_first('idle_fp', 2.4, [(0, R), (1.2, P(R, h=(-9.6, -11.5, 14), b=(-26.5, 32.5))), (2.4, R)], loop=True)
L0 = P(R, h=(7, -11.5, 14), b=(30, 30), rho=-52, ra=(48, 40), la=(-12, 40))
Fw = P(R, h=(-14, -7.5, 11), b=(-112, 28), rho=90, ra=(4, 40), la=(-62, 24)); Fh = P(R, h=(-2, -9, 14), b=(-12, 13), rho=90, ra=(28, 40), la=(-34, 36)); Ft = P(R, h=(11, -9.5, 12), b=(74, 8), rho=90, ra=(62, 34), la=(-6, 42))
M.two_first('swing1_fp', .9, [(0, R), (.26, Fw), (.315, P(Fw, h=(-15, -7.2, 10.5), b=(-118, 30))), (.40, Fh, 'hit'), (.445, P(Fh, h=(-1, -9.1, 14), b=(-6, 13))), (.545, Ft, 'hit'), (.65, P(Ft, h=(12, -10.3, 12), b=(78, 6))), (.9, L0)])
Gw = P(L0, h=(14, -8, 11), b=(108, 28), rho=-90, ra=(66, 30), la=(-4, 42)); Gh = P(Fh, h=(1, -9, 14), b=(12, 13), rho=-90); Gt = P(R, h=(-12, -9.5, 12), b=(-72, 10), rho=-90, ra=(6, 42), la=(-58, 32))
M.two_first('swing2_fp', .9, [(0, L0), (.26, Gw), (.315, P(Gw, h=(15, -7.7, 10.5), b=(114, 30))), (.40, Gh, 'hit'), (.445, P(Gh, h=(0, -9.1, 14), b=(6, 13))), (.545, Gt, 'hit'), (.65, P(Gt, h=(-12.6, -10.3, 12), b=(-76, 8))), (.9, R)])
Su = P(R, h=(-7, .5, 15.5), b=(-4, 96), rho=0, ra=(18, 64), la=(-10, 66)); Sd = P(R, h=(-2, -9, 12.5), b=(1, -6), rho=0, ra=(18, 34), la=(-26, 32))
M.two_first('slam_fp', 1.1, [(0, R), (.34, Su), (.46, P(Su, h=(-7, 1.6, 15), b=(-4, 108))), (.55, Sd, 'hit'), (.62, P(Sd, h=(-2, -9.5, 12.5), b=(1, -6.5))), (.70, Sd), (.90, P(R, h=(-5, -13, 13.5), b=(-14, 6), rho=20, ra=(20, 36), la=(-30, 32))), (1.1, R)])
Ig = P(R, h=(-9, -13.5, 14), b=(-20, 48), rho=70); Iu = P(R, h=(-9.5, -6.5, 18), b=(-3, 84), rho=90, ra=(14, 52), la=(-26, 48))
M.two_first('ignite_fp', .8, [(0, R), (.25, Ig), (.40, Iu, 'hit'), (.55, P(Iu, h=(-9.5, -6, 18), b=(-3, 86))), (.8, R)])
if __name__ == '__main__':
    M.save(sys.argv[1]); print('つながり'); M.chain('idle', 'swing1', 'swing2', 'idle', 'slam', 'idle', 'ignite', 'idle'); M.chain('idle_fp', 'swing1_fp', 'swing2_fp', 'idle_fp', 'slam_fp', 'idle_fp', 'ignite_fp', 'idle_fp'); print('検査')
    for n in M.len:
        M.holding(n); M.screen(n) if n.endswith('_fp') else M.clip(n, two=True)
