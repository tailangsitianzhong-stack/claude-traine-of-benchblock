"""霧の長弓の動き (弓で払う2種・引き絞って撃つ・矢の雨・後ろへ跳びながら撃つ・鈍足の霧の矢)。使い方: python3 build_mist_moves.py 出力.bbmodel
右手が弓、左手が弦。引いた量は bow_string ボーンの位置 (0〜6)。段階のモデルの切り替えは src/bow_stage.json (0 = 矢なし, 1〜6 = pull_0〜5)"""
import sys
from bowkit import *
RIG = HERE + '/mist_longbow_moves/src/rig_mist_longbow_blank.bbmodel'
if not os.path.exists(RIG): make_rig(HERE + '/prism_hammer_moves/src/rig_player_original.bbmodel', RIG, 'rig_mist_longbow')
SRC = Src(RIG); M = Bow(SRC); P = lambda base, **k: dict(base, **k)
REL = dict(shoot=.02, rain=.68, backstep=.46, mist_shot=.74); NOCK_ON = dict(draw=.20, rain=.20, backstep=.14, mist_shot=.18)        # 矢を放つ時刻、矢が現れる時刻
# ---------------- 全身。I = 弓を右前に立てて持つ
I = dict(pos=(0, -1.2, 0), ry=0, yaw=14, lean=7, roll=0, hy=0, hp=2, h=(-8.6, 14.6, -9.0), **aimed(10, -12, 0), n=0, pull=0, lh=(7.4, 13.4, -2.4), lr=0, ll=0, step=(0, 0, 0))
M.body('idle', 2.0, [(0, I), (1.0, P(I, pos=(0, -1.6, 0), lean=8.5, h=(-8.7, 14.0, -9.1), **aimed(11, -14, 0), lh=(7.6, 13.1, -2.2))), (2.0, I)], loop=True, lead=0, legs=False)
# 弓で払う: 上の腕で右から左へ、次は返して左から右へ
SW = dict(cant=0, n=0, pull=0)
def sweep(name, W, H, T): M.body(name, .45, [(0, I), (.09, W), (.115, P(W, b=(W['b'][0] * 1.05, W['b'][1]))), (.16, H, 'hit'), (.17, P(H)), (.23, T, 'hit'), (.29, P(T, b=(T['b'][0] * 1.06, T['b'][1] - 1))), (.45, I)])
sweep('swipe1', P(I, **SW, yaw=-38, lean=6, roll=-3, h=(-13.0, 20.4, 1.5), b=(-104, 44), rho=78, lh=(6.6, 17.4, -8), lr=-22, ll=22, step=(0, 0, 1)), P(I, **SW, yaw=24, lean=17, h=(-3.4, 18.4, -12.0), b=(-14, 26), rho=90, lh=(10.4, 17, -1), lr=32, ll=-32, step=(0, 0, -2.6)), P(I, **SW, yaw=48, lean=15, roll=4, h=(6.0, 18.2, -9.6), b=(66, 20), rho=92, lh=(10.8, 17.4, 2), lr=34, ll=-33, step=(0, 0, -3)))
sweep('swipe2', P(I, **SW, yaw=46, lean=10, roll=3, h=(4.6, 19.6, -10.4), b=(88, 40), rho=-78, lh=(9.8, 15.6, 3), lr=22, ll=-22, step=(0, 0, .6)), P(I, **SW, yaw=-4, lean=16, h=(-6.0, 18.8, -11.6), b=(10, 26), rho=-90, lh=(8.8, 15.4, -4), lr=-32, ll=32, step=(0, 0, -2.4)), P(I, **SW, yaw=-34, lean=12, roll=-4, h=(-13.6, 19.0, -2.4), b=(-74, 22), rho=-92, lh=(7, 17, -7.4), lr=-34, ll=33, step=(0, 0, -2.8)))
# 引き絞る: 左手に霧の矢が現れ、弦につがえ、胸を開きながら頬まで引く
N0 = P(I, pos=(0, -1.4, 0), yaw=6, lean=8, hp=6, h=(-4.6, 18.0, -10.8), **aimed(5, -12, 14), n=1, pull=0, lh=(2.4, 15.6, -9.4), lr=14, ll=-14)
MID = P(N0, pos=(0, -1.6, 0), yaw=24, lean=4, hp=3, h=(-4.8, 19.8, -12.3), **aimed(2, -4, 9), pull=2.8, lr=20, ll=-19, step=(0, 0, -.6))
F = P(N0, pos=(0, -1.8, 0), yaw=56, lean=0, hp=2, h=(-5.0, 20.4, -14.6), **aimed(0, 0, 6), pull=FULL, lr=24, ll=-23, step=(0, 0, -.8))
def pinned(v):
    """その姿勢で弦をつまんでいる所 (胴の座標)。放した直後の左手はここから始まる"""
    Rb = rot((0, -v['yaw'], 0)) @ rot((-v['lean'], 0, 0)) @ rot((0, 0, v['roll'])); return tuple(M.O + Rb.T @ (np.array(v['h'], float) + M.W({k: np.atleast_1d(np.array(v[k], float)) for k in ('b', 'rho', 'cant')}) @ (REST + [0, v['pull'], 0]) - M.O - v['pos']))
def ready(t0, N): return [(0, I), (t0 * .55, P(N, h=tuple((np.array(I['h']) + 2 * np.array(N['h'])) / 3), n=0, lh=(5.4, 15.2, -7.4), yaw=(N['yaw'] + I['yaw']) / 2)), (t0, N)]
def loose(t, f, **k):
    """放つ: 弦が戻り、左手は頬の横から後ろへ流れる"""
    f = P(f, lh=pinned(f)); z = P(f, pull=0, n=0); g = P(z, **dict(dict(lh=tuple(np.array(pinned(f)) + [3.2, .3, 4.4]), yaw=f['yaw'] + 5, h=tuple(np.array(f['h']) + [0, .6, -.5])), **k)); return [(t - .02, f, 'lin'), (t, P(z, n=0), 'lin'), (t + .06, g, 'hit'), (t + .17, P(g, lh=tuple(np.array(g['lh']) + [.8, -1.2, .8])))]
M.body('draw', 1.0, ready(.20, N0) + [(.26, P(N0, pull=.3)), (.58, MID), (.92, F), (1.0, F)])
M.body('draw_hold', .8, [(0, F), (.2, P(F, h=(-4.95, 20.52, -14.6), lean=.5)), (.4, P(F, pos=(0, -1.95, 0), h=(-5.0, 20.3, -14.6), hp=2.4)), (.6, P(F, h=(-5.07, 20.48, -14.6), lean=.4)), (.8, F)], loop=True, lead=0)
M.body('shoot', .5, loose(REL['shoot'], F) + [(.34, P(I, yaw=30, lean=4, h=(-6.4, 17.6, -11.4), **aimed(6, -7, 3), lh=(9, 16, 1), lr=12, ll=-12)), (.5, I)], lead=0)
# 矢の雨: 腰を落として反り、真上近くへ放つ。放ったあとは空を見上げてから構えへ
RN = P(N0, pos=(0, -2.6, 0), lean=0, hp=-14, h=(-5.4, 18.2, -9.8), **aimed(5, 22, 10), lr=22, ll=-22)
RF = P(F, pos=(0, -2.8, .6), yaw=58, lean=-13, hp=-34, h=(-6.8, 30.0, -10.8), **aimed(0, 60, 4), lr=30, ll=-28, step=(0, 0, .8))
M.body('rain', 1.7, ready(.20, RN) + [(.34, P(RN, yaw=20, lean=-6, h=(-6.7, 23.6, -10.4), **aimed(2, 42, 7), pull=3.2, hp=-24)), (.52, RF), (.60, P(RF, lean=-14, h=(-6.8, 30.1, -10.7)))] + loose(REL['rain'], P(RF, lean=-14, h=(-6.8, 30.1, -10.7)), h=(-6.8, 30.8, -11.0)) + [(1.08, P(I, pos=(0, -1.6, 0), yaw=40, lean=-6, hp=-30, h=(-7.4, 25.0, -11.4), **aimed(4, 34, 2), lh=(9.6, 15.6, 1.6), lr=20, ll=-20)), (1.3, P(I, pos=(0, -1.4, 0), yaw=34, lean=-2, hp=-20, h=(-7.8, 21, -11.2), **aimed(5, 20, 2), lh=(9, 14.6, 0), lr=14, ll=-14)), (1.7, I)])
# 後ろへ跳びながら撃つ (体の移動はゲーム側): 踏み込んで沈み、宙で足をたたんで放ち、膝をついて着地
BN = P(N0, pos=(0, -4.0, 0), yaw=8, lean=24, hp=0, h=(-4.6, 16.2, -12.6), **aimed(4, -8, 22), lr=40, ll=-36)
BA = P(F, pos=(0, -.8, 0), yaw=32, lean=-8, hp=4, h=(-5.0, 20.4, -13.2), **aimed(1, -9, 20), pull=4, lr=48, ll=14, step=(0, 3, 0)); BF = P(BA, yaw=58, lean=-14, hp=8, h=(-5.0, 20.6, -14.2), **aimed(0, -12, 18), pull=FULL, lr=56, ll=26, step=(0, 4, 0))
LD = P(I, pos=(0, -4.6, 0), yaw=34, lean=22, hp=-2, h=(-8.0, 13.8, -12.0), **aimed(6, -10, 14), lh=(9.6, 14.4, 1.6), lr=44, ll=-42, step=(0, 0, 1))
M.body('backstep', 1.0, ready(.14, BN) + [(.17, P(BN, pos=(0, -4.3, 0), lean=26)), (.30, BA), (.40, BF)] + loose(REL['backstep'], BF, step=(0, 4, 0)) + [(.74, LD), (.80, P(LD, pos=(0, -4.9, 0), lean=23.5)), (1.0, I)])
# 鈍足の霧の矢: 足を開いて低く構え、長めに溜めて、少し上へ放つ
MN = P(N0, pos=(0, -3.4, 0), lean=14, h=(-5.2, 16.4, -11.4), **aimed(5, -14, 26), lr=32, ll=-32); MF = P(F, pos=(0, -4.2, 0), yaw=56, lean=5, hp=-2, h=(-5.2, 18.6, -14.4), **aimed(0, 9, 24), lr=42, ll=-42, step=(0, 0, -.4))
M.body('mist_shot', 1.2, ready(.18, MN) + [(.36, P(MN, pos=(0, -3.8, 0), yaw=24, lean=9, h=(-5.0, 17.6, -12.6), **aimed(2, -2, 25), pull=3.2, lr=38, ll=-38)), (.56, MF), (.66, P(MF, pos=(0, -4.5, 0), lean=4))] + loose(REL['mist_shot'], P(MF, pos=(0, -4.5, 0), lean=4), step=(0, 0, .6)) + [(1.0, P(I, pos=(0, -2.4, 0), yaw=34, lean=8, h=(-7, 16.8, -12), **aimed(6, -4, 10), lh=(9.4, 15, 1), lr=20, ll=-20)), (1.2, I)])
# ---------------- 一人称
V = dict(h=(-9.6, -9.4, 19), **aimed(8, -6, -6), n=0, pull=0, ra=(16, 40), lh=(11, -17, 11), la=(-26, 44))
M.first('idle_fp', 2.0, [(0, V), (1.0, P(V, h=(-9.7, -9.9, 19), **aimed(9, -8, -6))), (2.0, V)], loop=True)
VW = dict(cant=0)
M.first('swipe1_fp', .45, [(0, V), (.09, P(V, **VW, h=(-14, -6, 16), b=(-60, 56), rho=80, ra=(2, 42))), (.115, P(V, **VW, h=(-14.6, -5.8, 15.6), b=(-64, 56), rho=80, ra=(1, 42))), (.16, P(V, **VW, h=(-3.4, -8.2, 17), b=(-16, 28), rho=90, ra=(28, 34)), 'hit'), (.17, P(V, **VW, h=(-2.4, -8.2, 17), b=(-10, 28), rho=90, ra=(29, 34))), (.23, P(V, **VW, h=(8, -9, 14.5), b=(56, 24), rho=92, ra=(56, 34)), 'hit'), (.29, P(V, **VW, h=(8.6, -9.2, 14.2), b=(60, 23), rho=92, ra=(57, 34))), (.45, V)])
M.first('swipe2_fp', .45, [(0, V), (.09, P(V, **VW, h=(7, -7, 14.5), b=(66, 46), rho=-80, ra=(54, 36))), (.115, P(V, **VW, h=(7.4, -6.8, 14.2), b=(70, 46), rho=-80, ra=(55, 36))), (.16, P(V, **VW, h=(-6, -8.2, 17), b=(12, 28), rho=-90, ra=(24, 34)), 'hit'), (.17, P(V, **VW, h=(-7, -8.2, 17), b=(6, 28), rho=-90, ra=(23, 34))), (.23, P(V, **VW, h=(-15.6, -9, 12.5), b=(-56, 26), rho=-92, ra=(2, 40)), 'hit'), (.29, P(V, **VW, h=(-16, -9.2, 12.2), b=(-60, 25), rho=-92, ra=(1, 40))), (.45, V)])
VN = P(V, h=(-6.4, -8.6, 18.5), **aimed(8, 4, 4), n=1, ra=(20, 36), lh=(2, -12, 9.6), la=(-30, 58)); VM = P(VN, h=(-5.0, -7.8, 20.4), **aimed(5, 3, 2), pull=2.8, la=(-24, 60)); VF = P(VN, h=(-4.2, -7.2, 22.0), **aimed(3, 2.4, 0), pull=FULL, la=(-20, 62))
def readyv(t0, N): return [(0, V), (t0 * .55, P(N, h=tuple((np.array(V['h']) + 2 * np.array(N['h'])) / 3), n=0, lh=(5, -14, 9)), ), (t0, N)]
def loosev(t, f, **k): z = P(f, pull=0, n=0, lh=tuple(np.array(f['h'], float) + [1.2, 1.8, -10])); g = P(z, **dict(dict(h=tuple(np.array(f['h']) + [0, .3, .7]), lh=(6.4, -9.5, 3)), **k)); return [(t - .02, P(f, lh=z['lh']), 'lin'), (t, z, 'lin'), (t + .06, g, 'hit'), (t + .17, P(g, lh=(9, -14, 4)))]
M.first('draw_fp', 1.0, readyv(.20, VN) + [(.26, P(VN, pull=.3)), (.58, VM), (.92, VF), (1.0, VF)])
M.first('draw_hold_fp', .8, [(0, VF), (.2, P(VF, h=(-4.14, -7.1, 22))), (.4, P(VF, h=(-4.2, -7.27, 22))), (.6, P(VF, h=(-4.26, -7.13, 22))), (.8, VF)], loop=True)
M.first('shoot_fp', .5, loosev(REL['shoot'], VF) + [(.34, P(V, h=(-7.6, -8.6, 20.4), **aimed(7, -2, -3))), (.5, V)])
VRN = P(VN, h=(-6.6, -7, 18), **aimed(8, 20, 4)); VRF = P(VF, h=(-5.4, -2.4, 20), **aimed(3, 40, 2), la=(-22, 68), ra=(16, 52))
M.first('rain_fp', 1.7, readyv(.20, VRN) + [(.34, P(VRN, h=(-6, -4.6, 19), **aimed(5, 32, 3), pull=3.2, la=(-26, 64))), (.52, VRF), (.60, P(VRF, h=(-5.4, -2.3, 19.9)))] + loosev(REL['rain'], P(VRF, h=(-5.4, -2.3, 19.9)), h=(-5.4, -1.8, 20.5), lh=(6, -8, 3)) + [(1.08, P(V, h=(-8.4, -5.8, 20), **aimed(6, 18, -3))), (1.3, P(V, h=(-8.8, -7.4, 19.6), **aimed(7, 10, -4))), (1.7, V)])
VBF = P(VF, h=(-4.6, -6.8, 21.4), **aimed(3, 0, 12))
M.first('backstep_fp', 1.0, readyv(.14, P(VN, h=(-6.6, -10, 18.5), **aimed(7, 0, 10))) + [(.17, P(VN, h=(-6.6, -10.3, 18.5), **aimed(7, 0, 10))), (.30, P(VM, **aimed(5, 1, 12), pull=4)), (.40, VBF)] + loosev(REL['backstep'], VBF) + [(.74, P(V, h=(-9.2, -11.6, 19), **aimed(7, -8, 0))), (.80, P(V, h=(-9.2, -12, 18.9), **aimed(7, -9, 0))), (1.0, V)])
VMF = P(VF, h=(-4.6, -7.4, 21.4), **aimed(3, 6, 16))
M.first('mist_shot_fp', 1.2, readyv(.18, P(VN, **aimed(8, 0, 14))) + [(.36, P(VM, **aimed(5, 3, 16))), (.56, VMF), (.66, P(VMF, h=(-4.6, -7.6, 21.4)))] + loosev(REL['mist_shot'], P(VMF, h=(-4.6, -7.6, 21.4))) + [(1.0, P(V, h=(-8.6, -9.2, 20), **aimed(7, -2, 0))), (1.2, V)])
def stage(name):
    """1/60 秒ごとの、描く弓のモデル (0 = 矢なし, 1〜6 = pull_0〜5)"""
    b = name.removesuffix('_fp').removeprefix('swim_'); on, off = NOCK_ON.get(b, 0), REL.get(b, 9); f = M.extra[b][1]; return [0 if b in ('idle', 'swipe1', 'swipe2') or t < on - 1e-6 or t > off - .021 + 1e-6 and b != 'draw' else 1 + min(5, round(float(f(t)[0]) / 1.2)) for t in (k / 60 for k in range(round(M.len[b] * 60) + 1))]
LINKS = [['idle', 'swipe1', 'idle', 'swipe2', 'idle', 'draw', 'draw_hold', 'draw_hold', 'shoot', 'idle', 'rain', 'idle', 'backstep', 'idle', 'mist_shot', 'idle']]
if __name__ == '__main__':
    M.save(sys.argv[1]); json.dump({n: stage(n) for n in M.len if not n.endswith('_fp')}, open(HERE + '/mist_longbow_moves/src/bow_stage.json', 'w'))
    for n, t in (('swipe1', .16), ('swipe2', .16), ('draw', 1.0), ('shoot', .02), ('rain', .68), ('backstep', .46), ('mist_shot', .74)): W = M.world(n, t)['weapon']; print('  照合', n, t, '右手', W[1].round(1), '弓の上の先', (W[1] - W[0][:, 2] * 16).round(1), '弦', M.world(n, t)['bow_string'][1].round(1), '矢の向き', (-W[0][:, 1]).round(2))
    print('つながり')
    for s in ('', '_fp'): M.chain(*[n + s for n in LINKS[0]])
    print('検査')
    for n in M.len: M.screen(n) if n.endswith('_fp') else M.clip(n)
