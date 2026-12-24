"""冥晶の大鎌 (両手持ち) の動き。使い方: python3 build_umbral_moves.py 出力.bbmodel
刃は柄から横へ 18 張り出すので、刃を下へ向ける時 (rho が 0 に近い) は必ず柄の先を上げる (el を大きく)。"""
import sys
from movekit import *
SRC = Src(HERE + '/umbral_scythe_moves/src/rig_umbral_scythe_original.bbmodel'); 
class Scythe(Free):
    def hands(self, h, d, v):
        """左手が柄にある間は two() と同じ解き方に寄せる (idle などと姿勢を完全につなぐため)"""
        w = (float(v['g'][0]) - .9) / .1
        if w <= 0: return super().hands(h, d, v)
        a = self.grip(h, d)
        if w >= 1: return a
        b = super().hands(h, d, v); f = lambda p, q: (lambda u, _, t: u @ t)(*np.linalg.svd(p * w + q * (1 - w))); return f(a[0], b[0]), a[1] * w + b[1] * (1 - w), f(a[2], b[2]), a[3] * w + b[3] * (1 - w)
M = Scythe(SRC); M.SEP = 5.2; P = lambda base, **k: dict(base, **k)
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
# ================ 追加の技 1: 体ごと回って振り回し、そのまま投げてブーメランにする。whirl は1周 (何周でも続けられる)
def F(name, L, keys, **k): M.full(name, L, [(t, dict(p, g=p.get('g', 1), sep=-M.SEP, lh=p.get('lh', (8, 15, -6))), *z) for t, p, *z in keys], **k)
S0 = P(I, pos=(0, -2.4, 0), ry=0, yaw=6, lean=12, roll=0, hy=0, hp=2, h=(-.8, 18.4, -10.4), b=(-42, 1), rho=88, lr=22, ll=-24)
M.two('whirl_start', .3, [(0, I), (.15, P(W1, yaw=-68, ry=-18, b=(-172, 6))), (.30, S0)], lead=0)
M.two('whirl', .4, [(0, S0, 'lin')] + [(.1 * k, P(S0, ry=90 * k, yaw=6 + 90 * k, hy=90 * k, b=(-42 + 90 * k, 1 + (3 if k == 2 else 0)), pos=(0, -2.4 - .5 * (k % 2), 0), lr=(22, -12, -24, 12)[k % 4], ll=(-24, 12, 22, -12)[k % 4]), 'lin') for k in (1, 2, 3, 4)], loop=True, lead=0)
TR = P(S0, ry=366, yaw=390, hy=360, lean=20, h=(-4.6, 20.4, -10.4), b=(354, 2), g=0, lh=(12, 16, 3), lr=36, ll=-36, step=(0, 0, -4)); TF = P(TR, ry=384, yaw=416, roll=6, h=(1.5, 18.6, -9.8), b=(420, 2), lh=(12.6, 17, 5), lr=38, ll=-36, step=(0, 0, -5))
WT = P(I, pos=(0, -1.0, 0), yaw=22, ry=0, lean=6, roll=0, hy=0, hp=0, h=(-7.4, 24, -10), b=(-2, 36), rho=88, g=0, lh=(10, 14.5, -2), lr=18, ll=-18, step=(0, 0, -1.4))
F('whirl_throw', .8, [(0, S0, 'lin'), (.1, P(S0, ry=90, yaw=96, hy=90, b=(48, 1), lr=-12, ll=12), 'lin'), (.2, P(S0, ry=184, yaw=190, hy=184, b=(142, 3), lr=-24, ll=22, g=.98), 'lin'), (.36, TR, 'hit'), (.46, TF), (.54, P(TF, ry=386, yaw=418)), (.8, P(WT, ry=360, yaw=382, hy=360, b=(358, 36)))], lead=0)
F('throw_wait', 1.2, [(0, WT), (.6, P(WT, pos=(0, -1.3, 0), lean=8, h=(-7.4, 24.4, -10.1), b=(-2, 38), lh=(10.2, 14.1, -1.6))), (1.2, WT)], loop=True, lead=0)
C2 = P(I, pos=(0, -2.4, 0), yaw=-54, lean=-4, roll=-6, hy=-4, hp=4, h=(-7, 20, -4.4), b=(-80, 8), rho=80, g=0, lh=(3, 18, -9), lr=-26, ll=26, step=(0, 0, 3.4))
F('catch', .7, [(0, WT), (.10, P(WT, yaw=26, lean=9, h=(-7, 24, -10.6))), (.12, P(WT, yaw=24, h=(-7, 23.6, -10.4), b=(-8, 34))), (.24, C2, 'hit'), (.34, P(C2, yaw=-60, b=(-100, 6), h=(-6.4, 18.4, -5.4), step=(0, 0, 4))), (.50, P(I, yaw=-34, lean=13, b=(-118, 5), rho=70, lr=-10, ll=10, step=(0, 0, 1.6), g=1)), (.7, I)], lead=.02)
# ================ 追加の技 2: 刃をうしろ高くに構えて溜め、巨大な斬撃を飛ばす (飛んだ先で5つに分かれる)
G1 = P(I, pos=(0, -3.0, 0), ry=-20, yaw=-58, lean=10, roll=-4, hy=-6, hp=2, h=(-5.8, 20.4, -6.4), b=(-146, 40), rho=74, lr=-26, ll=28, step=(0, 0, 2))
M.two('charge', .7, [(0, I), (.20, P(I, pos=(0, -3, 0), yaw=-14, lean=24, h=(-5, 14.6, -8), b=(-104, 6), lr=10, ll=-10)), (.48, P(G1, pos=(0, -2, 0), yaw=-52, b=(-138, 46))), (.7, G1)])
M.two('charge_loop', .4, [(0, G1), (.05, P(G1, h=(-5.6, 20.6, -6.3), b=(-147, 41), yaw=-58.8)), (.1, P(G1, h=(-5.9, 20.3, -6.5), b=(-145, 39.4), roll=-4.6)), (.2, P(G1, pos=(0, -3.4, 0), h=(-5.7, 20.2, -6.4), b=(-147, 39), yaw=-59.4)), (.25, P(G1, pos=(0, -3.35, 0), h=(-5.9, 20.5, -6.3), b=(-145.4, 40.6))), (.3, P(G1, h=(-5.7, 20.5, -6.5), b=(-146.8, 39.6), roll=-3.6)), (.4, G1)], loop=True, lead=0)
GH = P(H1, pos=(0, -3.2, 0), ry=16, yaw=34, lean=20, roll=5, h=(-2.2, 18.2, -10), b=(-20, 1), lr=42, ll=-44, step=(0, 0, -6.5)); GT = P(GH, ry=32, yaw=74, lean=12, roll=6, hy=8, h=(1, 21.4, -8.8), b=(112, 16), rho=80, lr=38, ll=-40, step=(0, 0, -7))
M.two('great_reap', 1.1, [(0, G1), (.11, P(G1, pos=(0, -2.4, 0), yaw=-68, b=(-160, 34), lr=-20, ll=42, step=(0, .8, .4))), (.145, P(G1, pos=(0, -2.4, 0), yaw=-72, b=(-166, 32), lr=-20, ll=36, step=(0, .4, .2))), (.25, GH, 'hit'), (.275, P(GH, yaw=37, b=(-14, 2))), (.38, GT, 'hit'), (.50, P(GT, ry=36, yaw=80, b=(130, 26), h=(1.2, 22.2, -8.2))), (.66, P(GT, ry=35, yaw=78, b=(127, 25))), (.88, P(I, yaw=10, lean=14, h=(-2.4, 18, -8.8), b=(10, 32), rho=30, lr=16, ll=-14, step=(0, 0, -2.4))), (1.1, P(I, b=(-126, 2)))])
# ---- 一人称
E = lambda name, L, keys, **k: M.eye(name, L, [(t, dict(p, g=p.get('g', 1), sep=-M.SEP, lh=p.get('lh', (14, -19, 9))), *z) for t, p, *z in keys], **k)
Vs = P(Fh, h=(-3, -9, 15), b=(-12, 3)); turn_fp = [(0, Vs, 'lin'), (.07, P(Ft, h=(9, -9, 12), b=(72, 5)), 'lin'), (.14, P(Ft, h=(14, -10, 0), b=(150, 8), ra=(100, 20), la=(60, 20)), 'lin'), (.24, P(Ft, h=(0, -11, -14), b=(180, 8), ra=(180, 10), la=(180, 10)), 'lin'), (.31, P(Fw, h=(-16, -8, 2), b=(258, 16), ra=(330, 34), la=(290, 24)), 'lin')]
M.two_first('whirl_start_fp', .3, [(0, R), (.15, Fw), (.30, Vs)])
M.two_first('whirl_fp', .4, turn_fp + [(.4, P(Vs, b=(348, 3), ra=(384, 38), la=(330, 34)), 'lin')], loop=True)
Vo = P(R, h=(-6, -7, 21), b=(0, 4), rho=88, ra=(6, 14), g=0, lh=(15, -18, 9)); Vf = P(Vo, h=(3, -9, 19), b=(60, 4), ra=(40, 14)); Vx = P(Vo, h=(-8, -8.6, 20), b=(-4, 34), ra=(6, 20)); up = lambda p: P(p, b=(p['b'][0] + 360, p['b'][1]), ra=(p['ra'][0] + 360, p['ra'][1]), la=(p['la'][0] + 360, p['la'][1]))
E('whirl_throw_fp', .8, [(t * .9, P(p, g=1 if t < .1 else .98 if t < .2 else 0), *z) for t, p, *z in turn_fp] + [(.36, up(Vo), 'hit'), (.45, up(Vf)), (.54, up(P(Vf, h=(3.6, -9.6, 18.6)))), (.8, up(Vx))])
E('throw_wait_fp', 1.2, [(0, Vx), (.6, P(Vx, h=(-7.9, -8.1, 20.2), b=(-4, 36))), (1.2, Vx)], loop=True)
Vc = P(R, h=(-13.5, -9.5, 11.5), b=(-64, 18), rho=80, ra=(4, 42), g=0, lh=(5, -14, 15))
E('catch_fp', .7, [(0, Vx), (.10, P(Vx, h=(-7.4, -8.2, 21))), (.12, P(Vx, h=(-7.6, -8.4, 20.6), b=(-8, 34))), (.24, Vc, 'hit'), (.34, P(Vc, h=(-14, -10.4, 11), b=(-74, 16))), (.50, P(R, h=(-12, -11, 14), b=(-28, 38), rho=40, g=1)), (.7, R)])
Vb = P(R, h=(-12.5, -5.5, 12), b=(-60, 58), rho=60, ra=(6, 50), la=(-52, 34))
M.two_first('charge_fp', .7, [(0, R), (.20, P(R, h=(-10.5, -13, 14.6), b=(-18, 36))), (.48, P(Vb, h=(-12.2, -6.2, 12.4), b=(-54, 62))), (.7, Vb)])
M.two_first('charge_loop_fp', .4, [(0, Vb), (.05, P(Vb, h=(-12.4, -5.35, 12), b=(-60.5, 58.6))), (.1, P(Vb, h=(-12.6, -5.6, 12), b=(-59.4, 57.5))), (.2, P(Vb, h=(-12.4, -5.75, 12), b=(-60.6, 57.4))), (.25, P(Vb, h=(-12.6, -5.6, 12), b=(-59.6, 58.4))), (.3, P(Vb, h=(-12.4, -5.4, 12), b=(-60.4, 57.8))), (.4, Vb)], loop=True)
Vg = P(Fw, h=(-15.5, -7, 10.5), b=(-122, 30), rho=80)
M.two_first('great_reap_fp', 1.1, [(0, Vb), (.11, Vg), (.145, P(Vg, h=(-16, -6.8, 10), b=(-126, 29))), (.25, P(Fh, h=(-4, -8.6, 16.5), b=(-24, 6)), 'hit'), (.275, P(Fh, h=(-3, -8.7, 16.5), b=(-18, 6))), (.38, P(Ft, h=(12, -8, 12), b=(88, 18)), 'hit'), (.50, P(Ft, h=(13, -7.2, 11.5), b=(98, 24))), (.66, P(Ft, h=(13, -7.5, 11.5), b=(96, 23))), (.88, P(R, h=(1, -13, 15), b=(14, 42), rho=6, ra=(36, 40), la=(-24, 36))), (1.1, R)])
BLADE = lambda R_, o: o - R_[:, 2] * 18 - R_[:, 1] * 8                                             # 溜めの闇を置く所 (刃のまんなか)
if __name__ == '__main__':
    json.dump({n: [[round(float(v), 2) for v in BLADE(*M.world(n, min(k / 60, M.len[n]))['weapon'])] for k in range(round(M.len[n] * 60) + 1)] for n in M.len if 'charge' in n or 'great' in n}, open(HERE + '/umbral_scythe_moves/src/blade_track.json', 'w'))
    for n, t in (('whirl_throw', .36), ('catch', .12), ('great_reap', .25)):
        for x in ('', '_fp'): R_, o = M.world(n + x, t)['weapon']; print('  照合', n + x, t, '右手', o.round(1), '回転の中心', (o - R_[:, 2] * 9).round(1), '付け根', (o - R_[:, 2] * 21.7).round(1))
    M.save(sys.argv[1]); print('つながり'); M.chain('idle', 'reap', 'reap_back', 'idle', 'whirl_start', 'whirl', 'whirl', 'whirl_throw', 'throw_wait', 'throw_wait', 'catch', 'idle', 'charge', 'charge_loop', 'charge_loop', 'great_reap', 'idle'); M.chain('idle_fp', 'reap_fp', 'reap_back_fp', 'idle_fp', 'whirl_start_fp', 'whirl_fp', 'whirl_fp', 'whirl_throw_fp', 'throw_wait_fp', 'throw_wait_fp', 'catch_fp', 'idle_fp', 'charge_fp', 'charge_loop_fp', 'charge_loop_fp', 'great_reap_fp', 'idle_fp'); print('検査')
    for n in M.len:
        M.holding(n, **TIP); M.screen(n) if n.endswith('_fp') else M.clip(n, two=True)
