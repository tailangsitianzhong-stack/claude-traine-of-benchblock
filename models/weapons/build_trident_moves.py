"""ポセイドンの三叉槍の動き (突き・投げ・突進)。使い方: python3 build_trident_moves.py 出力.bbmodel
構えは両手 (左手が前)、突きの伸び切り・投げ・突進は右手だけ。g: 左手が柄を握っている割合、sep: 右手から前へどれだけ離れた所を左手が握るか。"""
import sys
from movekit import *
SRC = Src(HERE + '/poseidon_trident_moves/src/rig_player_original.bbmodel'); P = lambda base, **k: dict(base, **k)
class Spear(Moves):
    def hands(self, h, d, v):
        """両手の位置を腕の届く範囲に収める。h: 右手の目安 (胴の座標), d: 穂先の向き (胴の座標)"""
        Sr, Sl = np.array([-5., 22, 0]), np.array([5., 22, 0]); g, sep = float(v['g'][0]), float(v['sep'][0]); out = lambda q, a, b: q - min(b, max(a, q)); left = lambda x: g * (x + d * sep) + (1 - g) * v['lh']
        def res(x): return np.array([*(x - h) * .25, 2 * out(self.arm(Sr, x, -1)[1], 8.3, 11.2), 2 * g * out(self.arm(Sl, left(x), 1)[1], 7.6, 11.4)])
        x = np.array(h, float)
        for _ in range(14):
            r = res(x); J = np.stack([(res(x + e) - r) / 1e-3 for e in np.eye(3) * 1e-3], 1); x = x + np.linalg.solve(J.T @ J + 1e-3 * np.eye(3), -J.T @ r)
        A, _ = self.arm(Sr, x, -1); L, dl = self.arm(Sl, left(x), 1); c = min(9.4, max(7.4, dl)); p, q = x - Sr - A @ [-1, -9, 0], left(x) - Sl - L @ [1, -c, 0]; self.gap = max(self.gap, np.linalg.norm(p), np.linalg.norm(q)); return A, p, L, q
    def full(self, name, length, keys, loop=False, lead=.02, legs=True):
        """全身。pos 胴のずれ, ry 全体の向き, yaw/lean/roll 胴, hy/hp 頭, h 右手, b 穂先の向き (az,el), rho 柄のひねり (0=三つの穂先が縦に並ぶ, 90=横), g/sep/lh 左手, lr/ll 脚, step 全体のずれ"""
        T = self._tracks(keys, lead); self.gap = 0
        def fn(t):
            v = {k: f(t) for k, f in T.items()}; n = lambda k: float(v[k][0]); R0 = rot((0, -n('ry'), 0)); Rb = rot((0, -n('yaw'), 0)) @ rot((-n('lean'), 0, 0)) @ rot((0, 0, n('roll'))); d, W = self.aim(v['b'], n('rho')); A, p, L, q = self.hands(v['h'], Rb.T @ d, v)
            o = dict(body=(R0.T @ Rb, v['pos'], None), head=(Rb.T @ rot((0, -n('hy'), 0)) @ rot((-n('hp'), 0, 0)), None, None), right_arm=(A, p, None), weapon=((Rb @ A).T @ W, None, None), left_arm=(L, q, None))
            if legs: low = max(12 * math.cos(math.radians(a)) + 2 * abs(math.sin(math.radians(a))) for a in (n('lr'), n('ll'))); o['right_leg'] = (rot((n('lr'), 0, 0)), None, None); o['left_leg'] = (rot((n('ll'), 0, 0)), None, None); o['root'] = (R0, v['step'] + [0, low - 12, 0], None)
            return o
        self._bake(name, length, loop, fn); print(f'   腕を肩から伸ばした量 最大 {self.gap:.2f}')
    def eye(self, name, length, keys, loop=False):
        """一人称。h 右手・lh 左手を離した時の位置 (カメラから x, y, 奥行き。右は -x), ra / la 腕の向き"""
        T = self._tracks(keys, 0); cam = np.array([0, 25.9, 0])
        def fn(t):
            v = {k: f(t) for k, f in T.items()}; d, W = self.aim(v['b'], float(v['rho'][0])); g = float(v['g'][0]); at = lambda k: cam + v[k] * [1, 1, -1]; h = at('h'); o = {}
            for n, a, s, p in (('right_arm', 'ra', -1, h), ('left_arm', 'la', 1, g * (h + d * v['sep'][0]) + (1 - g) * at('lh'))): Y = -vec(*v[a]); X = unit(np.array([1., 0, 0]) - Y[0] * Y); A = np.stack([X, Y, np.cross(X, Y)], 1); o[n] = (A, p - A @ [s, -9, 0] - self.src.bones[n]['origin'], None)
            o['weapon'] = (o['right_arm'][0].T @ W, None, None); return o
        self._bake(name, length, loop, fn)
    def grips(self, name, keys):
        """左手が握っているはずの時刻での、左手と柄の離れ。穂先と石突の最低点"""
        G = self._tracks(keys, 0); gap = 0; low = (99, 0)
        for k in range(round(self.len[name] * 120) + 1):
            t = k / 120; W = self.world(name, t); R, o = W['weapon']; L, s = W['left_arm']; f = -R[:, 2]
            if float(G['g'](t)[0]) > .999: a, u = s + L @ [1, 0, 0], -L[:, 1]; p = o + f * float(G['sep'](t)[0]); w = p - a; c = min(9.8, max(7.2, w @ u)); gap = max(gap, np.linalg.norm(w - c * u))
            if name not in ('throw', 'catch') or OUT[name](t): low = min(low, *((round(float((o + f * q)[1]), 1), round(t, 2)) for q in (TIP, -11.5)))
        print(f'  {name}: 左手と柄の離れ 最大 {gap:.2f}  槍の最低点 {low}')
TIP = 28.4; OUT = dict(throw=lambda t: t < .40, catch=lambda t: t >= .15)                          # 穂先は握りから前へ 28.4。投げている間は手元に無い
M = Spear(SRC); K = {}
def F(name, L, keys, **k): M.full(name, L, keys, **k); K[name] = keys
def E(name, L, keys, **k): M.eye(name, L, keys, **k)
# ---------------- 全身
I = dict(pos=(0, -1.5, 0), ry=0, yaw=-26, lean=13, roll=0, hy=2, hp=2, h=(-7, 13.6, -2), b=(12, 6), rho=20, g=1, sep=7.4, lh=(1, 16, -8), lr=0, ll=0, step=(0, 0, 0))
F('idle', 2.4, [(0, I), (1.2, P(I, pos=(0, -1.95, 0), yaw=-28, lean=15, hp=4, b=(11, 4), rho=23)), (2.4, I)], loop=True, lead=0, legs=False)
W1 = P(I, pos=(0, -2.4, 0), yaw=-62, lean=10, roll=-3, hy=-6, h=(-9.4, 15.6, 3.2), b=(-5, 3), rho=-10, sep=7.8, lr=-26, ll=24, step=(0, 0, 1.6))
H1 = P(I, pos=(0, -2.4, 0), yaw=36, lean=22, roll=3, hy=0, hp=0, h=(-7.8, 25.6, -10.4), b=(7, 0), rho=62, g=0, sep=3, lh=(13, 17, 5), lr=38, ll=-40, step=(0, 0, -5))
F('thrust', .5, [(0, I), (.12, W1), (.145, P(W1, yaw=-65, h=(-9.6, 15.8, 3.6), b=(-5, 2.5), rho=-14, g=.98)), (.20, H1, 'hit'), (.235, P(H1, yaw=38, lean=23, rho=68)), (.30, P(H1, yaw=30, lean=20, rho=66, h=(-7.8, 23, -9.8), step=(0, 0, -4.4))), (.42, P(I, yaw=-16, lean=15, h=(-7, 14.6, -3.4), rho=34, lr=14, ll=-14, step=(0, 0, -1.4))), (.5, I)])
A1 = P(I, pos=(0, -1.0, 0), yaw=-58, lean=-6, roll=-6, hy=-4, hp=4, h=(-11, 26.8, 4.6), b=(-13, 9), rho=0, g=0, sep=7, lh=(10.5, 22.5, -8), lr=-26, ll=30, step=(0, 0, 2.2))
R1 = P(I, pos=(0, -2.2, 0), yaw=24, lean=26, roll=4, hy=0, hp=0, h=(-7, 27.6, -9.2), b=(0, 1), rho=0, g=0, sep=7, lh=(12, 15, 3), lr=38, ll=-38, step=(0, 0, -4.4))
F('throw', .8, [(0, I), (.20, P(A1, yaw=-50, lean=-2, h=(-11, 24.6, 3), b=(-12, 14))), (.33, P(A1, yaw=-64, lean=-9)), (.40, R1, 'lin'), (.47, P(R1, yaw=56, lean=36, roll=8, h=(-2.5, 14.8, -8.6), b=(20, -44), hy=4, lh=(13, 16, 5), step=(0, 0, -5))), (.55, P(R1, yaw=58, lean=36, roll=8, h=(-2.2, 14.4, -8.3), b=(22, -46), hy=4, lh=(13, 16, 5.4), step=(0, 0, -5))), (.8, I)])
C1 = P(I, pos=(0, -.8, 0), yaw=22, lean=2, roll=0, hy=-2, hp=6, h=(-9, 25.4, -9), b=(-4, 14), rho=60, g=0, sep=7, lh=(10, 14, -3), lr=16, ll=-14, step=(0, 0, -1))
F('catch', .45, [(0, I), (.13, P(C1, h=(-9, 24.8, -9.6))), (.15, C1, 'hit'), (.22, P(C1, pos=(0, -1.4, 0), yaw=-34, lean=-4, h=(-9.5, 22.5, 7), b=(-10, 44), rho=150, lh=(8, 16, -7), lr=-16, ll=18, step=(0, 0, 1.2))), (.36, P(I, yaw=-30, lean=14, h=(-7.4, 14.6, -1), b=(11, 9), rho=380, g=1)), (.45, P(I, rho=380))])
S1 = P(I, pos=(0, -3, 0), yaw=-54, lean=34, roll=-3, hy=0, hp=-4, h=(-9.4, 16, 3), b=(-5, 2), rho=-10, sep=7.8, lr=-34, ll=44, step=(0, 0, 1.4))
D1 = P(I, pos=(0, -1, 0), yaw=30, lean=58, roll=4, hy=0, hp=0, h=(-7, 30.4, -7.6), b=(4, -1), rho=66, g=0, sep=4, lh=(9.5, 13.6, 4.4), lr=-58, ll=-34, step=(0, 3.4, -5))
F('dash_start', .25, [(0, I), (.13, S1), (.165, P(S1, yaw=-57, lean=36, h=(-9.6, 16.2, 3.4), g=.98)), (.25, D1)])
F('dash_loop', .3, [(0, D1), (.075, P(D1, pos=(0, -.8, .15), roll=6, lh=(9.8, 14.2, 4.6), lr=-55, ll=-38, b=(4.6, -1.4))), (.15, P(D1, pos=(0, -.7, 0), rho=72, lh=(9.3, 13.2, 4.2), lr=-52, ll=-40, step=(0, 3.7, -5))), (.225, P(D1, pos=(0, -.8, -.15), roll=2, lh=(9.2, 13.9, 4.8), lr=-55, ll=-37, b=(3.4, -.6))), (.3, D1)], loop=True, lead=0)
B1 = P(H1, pos=(0, -2.8, 0), yaw=38, lean=28, roll=2, h=(-7.8, 26, -10), rho=76, lh=(13, 18, 5), lr=44, ll=-46, step=(0, 0, -5.4))
F('dash_end', .5, [(0, D1), (.10, B1, 'hit'), (.15, P(B1, yaw=40, lean=30, rho=80)), (.24, P(B1, yaw=34, lean=16, roll=0, h=(-7.4, 19.6, -9.6), rho=70, lh=(10, 16, -1), lr=40, ll=-22, step=(0, 0, -4))), (.40, P(I, yaw=-14, lean=14, h=(-7, 14.6, -3.4), rho=40, lr=12, ll=-12, step=(0, 0, -1.2))), (.5, I)])
# ---------------- 一人称
V = dict(h=(-10.4, -11.4, 12), b=(8, 21.5), rho=62, ra=(16, 44), la=(-34, 46), g=1, sep=7.4, lh=(12, -18, 9))
E('idle_fp', 2.4, [(0, V), (1.2, P(V, h=(-10.5, -11.9, 12), b=(7.6, 20), rho=65)), (2.4, V)], loop=True)
Vw = P(V, h=(-11.5, -9, 5), b=(6, 10), rho=36, sep=7.8, ra=(12, 40), la=(-38, 44)); Vh = P(V, h=(-6, -7.8, 21), b=(8, 5), rho=84, ra=(10, 34), la=(-10, 40), g=0, lh=(17, -16, 8))
E('thrust_fp', .5, [(0, V), (.12, Vw), (.145, P(Vw, h=(-11.6, -9, 4.4), rho=32, g=.98)), (.20, Vh, 'hit'), (.235, P(Vh, h=(-5.8, -7.6, 21.6), rho=88)), (.30, P(Vh, h=(-6.4, -8, 19.5), rho=84)), (.42, P(V, h=(-9, -10.6, 13.4), b=(8, 20), rho=76)), (.5, V)])
Va = P(V, h=(-10.5, 1.5, 5), b=(4, 6), rho=0, ra=(-8, 72), la=(-10, 24), g=0, lh=(7.5, -9.5, 17)); Vr = P(V, h=(-6.5, 1.5, 19), b=(1, 1), rho=0, ra=(8, 44), la=(-20, 34), g=0, lh=(15, -17, 9))
E('throw_fp', .8, [(0, V), (.20, P(Va, h=(-11, -1.5, 7), b=(5, 11))), (.33, P(Va, h=(-10.8, 1.8, 3.6))), (.40, Vr, 'lin'), (.47, P(Vr, h=(1, -11, 15), b=(20, -30), ra=(32, 24))), (.55, P(Vr, h=(1.6, -12, 14.4), b=(22, -32), ra=(34, 24))), (.8, V)])
Vc = P(V, h=(-7.5, -3, 18), b=(-4, 16), rho=60, ra=(6, 34), g=0, lh=(14, -18, 9))
E('catch_fp', .45, [(0, V), (.13, P(Vc, h=(-7.5, -3.4, 18.6))), (.15, Vc, 'hit'), (.22, P(Vc, h=(-11, -7, 9), b=(-6, 44), rho=150)), (.36, P(V, h=(-10.2, -10.8, 11.4), b=(8, 27), rho=422)), (.45, P(V, rho=422))])
Vs = P(Vw, h=(-11.5, -10.5, 5), b=(6, 9), rho=40); Vd = P(V, h=(-5.5, -7.8, 20), b=(2.5, 4), rho=84, ra=(9, 34), la=(-20, 40), g=0, lh=(17, -17, 6))
E('dash_start_fp', .25, [(0, V), (.13, Vs), (.165, P(Vs, h=(-11.6, -10.6, 4.4), g=.98)), (.25, Vd)])
E('dash_loop_fp', .3, [(0, Vd), (.075, P(Vd, h=(-5.3, -7.6, 20.2))), (.15, P(Vd, h=(-5.6, -7.5, 20.3), b=(2.8, 3.6))), (.225, P(Vd, h=(-5.7, -7.8, 20.1))), (.3, Vd)], loop=True)
Vb = P(Vd, h=(-5, -7.2, 23), rho=98)
E('dash_end_fp', .5, [(0, Vd), (.10, Vb, 'hit'), (.15, P(Vb, h=(-4.8, -7.4, 23.4), rho=102)), (.24, P(Vb, h=(-6.4, -9, 18), rho=92)), (.40, P(V, h=(-9.2, -10.8, 13.2), b=(8, 20), rho=70)), (.5, V)])
if __name__ == '__main__':
    M.save(sys.argv[1]); print('つながり')
    for s in ('', '_fp'): M.chain(*[n + s for n in ('idle', 'thrust', 'idle', 'throw', 'idle', 'catch', 'idle', 'dash_start', 'dash_loop', 'dash_loop', 'dash_end', 'idle')])
    for n, t in (('thrust', .2), ('throw', .4), ('catch', .15), ('dash_loop', 0), ('dash_end', .1)):
        for x in ('', '_fp'): R, o = M.world(n + x, t)['weapon']; print('  照合', n + x, t, '右手', o.round(1), '穂先', (o - R[:, 2] * TIP).round(1))
    print('検査')
    for n in M.len:
        if n.endswith('_fp'): M.screen(n)
        else: M.grips(n, K[n]); M.clip(n, two=True)
