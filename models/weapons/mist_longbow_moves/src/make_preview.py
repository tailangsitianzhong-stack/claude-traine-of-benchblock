"""確認画像の設定 (preview.json, preview_fx.json) を作る。models/weapons/ で python3 mist_longbow_moves/src/make_preview.py"""
import contextlib, io, json, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../..')
with contextlib.redirect_stdout(io.StringIO()): import build_mist_moves as B
D = 'mist_longbow_moves/'; fx = lambda m, a, t, p, **k: dict(model=D + m + '.bbmodel', anim=a, start=round(t, 3), pos=[round(float(v), 1) for v in p], **k); G = 960 * .7
def nose(n, t, z=-2.58, pull=6.):
    """放つ瞬間の、矢のまんなかと渦の玉の位置、矢の向き"""
    R, o = B.M.world(n, t - .02)['weapon']; d = -R[:, 1]; return o + R @ [0, 4.56 + pull, z] + d * 6.75, o + R @ [0, .5, z], math.degrees(math.asin(d[1])), d
P = {}
for n, t in B.REL.items():
    a, o, el, d = nose(n, t); P[n] = (a, o, el, d); print(n, t, '矢のまんなか', a.round(1), '渦の玉', o.round(1), '仰角', round(el, 1))
over = dict(swipe1=[fx('mist_sweep', 'flash', .11, (0, 19, -2), roll=-8)], swipe2=[fx('mist_sweep', 'flash', .11, (0, 21, -2), roll=-6, flip=True)])
def shot(n, T, far):
    a, o, el, d = P[n]; return [fx('mist_release', 'flash', T, o, el=el), fx('mist_arrow', 'fly', T, a, el=el, vel=[round(float(v) * G, 1) for v in d], until=round(far / G, 3))]
for n, t in B.REL.items(): over[n] = shot(n, t, 220)
over['backstep'] += [fx('mist_puff', 'step', .15, (0, 0, 0)), fx('mist_puff', 'step', .70, (0, 0, 0))]
E1 = '../forgotten_ruins/tomb_warrior/tomb_warrior.bbmodel'; E2 = '../forgotten_ruins/sand_archer/sand_archer.bbmodel'; en = lambda m, x, z: dict(model=m, anim='idle', start=0, pos=[x, 0, z], az=180)
def aimshot(n, T, tgt, at=(0, 0, 0)):
    a, o, el, d = P[n]; a, o = a + at, o + at; v = np.array(tgt, float) - a; L = np.linalg.norm(v); v = v / L; e2 = math.degrees(math.asin(v[1])); az = math.degrees(math.atan2(v[0], -v[2])); return [fx('mist_release', 'flash', T, o, el=el), fx('mist_arrow', 'fly', T, a, el=e2, az=az, vel=(v * G).round(1).tolist(), until=round(L / G, 3)), fx('mist_arrow', 'hit', T + L / G, tgt, el=e2, az=az)], T + L / G
s1, _ = aimshot('shoot', 1.0 + .4 + .02, (0, 15, -118)); a, o, el, d = P['rain']; r1 = [fx('mist_release', 'flash', .68, o, el=el), fx('mist_arrow', 'fly', .68, a, el=el, vel=(d * G).round(1).tolist(), until=.35)]; Z = [0, 0, -112]
m1, hit = aimshot('mist_shot', .74, (-2, 6, -104)); J0, J1, BK, UP = .16, .68, 52, 15
def jump(t): u = min(1, max(0, (t - J0) / (J1 - J0))); return [0, round(UP * 4 * u * (1 - u), 2), round(BK * u, 2)]
b1, _ = aimshot('backstep', .46, (0, 16, -56), jump(.46)); mv = [[round(k / 60, 4), jump(k / 60)] for k in range(int(J0 * 60), int(J1 * 60) + 2)]; mv[0][1] = [0, 0, 0]
C = dict(fov=40, side=-14, flip=True, stages=[f'mist_longbow/mist_longbow_pull_{k}.bbmodel' for k in range(6)], stage=D + 'src/bow_stage.json', bg=dict(f='#2c3242', s='#2c3242', p='#6d7f98'), fx=D + 'mist_aura.bbmodel', fx_all=True,
         fx_anims=dict(idle=[[0, 'spin', 0, 1.2]], swipe1=[[0, 'spin', 0, 1]], swipe2=[[0, 'spin', 0, 1]], draw=[[0, 'gather', 0, 1]], draw_hold=[[0, 'hold', 0, 1]], shoot=[[0, 'release', 0, 1]], rain=[[0, 'gather', 0, 1.7], [.588, 'hold', 0, 1], [.66, 'release', .08, 1], [1.08, 'spin', 0, 1]], backstep=[[0, 'gather', 0, 2.5], [.40, 'hold', 0, 1], [.44, 'release', .08, 1], [.86, 'spin', 0, 1]], mist_shot=[[0, 'gather', 0, 1.7], [.588, 'hold', 0, 1], [.72, 'release', .08, 1], [1.14, 'spin', 0, 1]]),
         combos=dict(swipe_combo=['swipe1', 'swipe2'], draw_shoot=['draw', 'draw_hold', 'shoot']), over=over,
         keys=[['idle', [0]], ['swipe1', [6, 10, 14]], ['swipe2', [6, 10, 14]], ['draw', [12, 30, 44, 60]], ['draw_hold', [12]], ['shoot', [2, 5, 12]], ['rain', [20, 36, 42, 46, 65]], ['backstep', [9, 18, 26, 29, 44]], ['mist_shot', [11, 24, 40, 46, 55]]], hits=[['swipe1', 10], ['swipe2', 10], ['draw', 60, '引ききる'], ['shoot', 2, '放つ'], ['rain', 42, '放つ'], ['backstep', 29, '放つ'], ['mist_shot', 46, '放つ']],
         wide=dict(shoot_wide=dict(view=dict(pos=[-170, 70, 60], look=[0, 15, -56], fov=36), seq=[['draw', []], ['draw_hold', [], .4], ['shoot', []], ['idle', [], .3]], stills=[.2, .5, 1.0, 1.45, 1.52, 1.65], fx=[en(E1, 0, -120)] + s1),
                   rain_wide=dict(view=dict(pos=[-190, 105, 70], look=[0, 30, -62], fov=40), seq=[['rain', []], ['idle', [], 2.2]], stills=[.4, .75, 1.2, 1.6, 2.3, 3.3], slow=False, fx=[en(E1, -14, -120), en(E2, 22, -102)] + r1 + [fx('mist_rain', 'start', 1.0, Z), fx('mist_rain', 'fall', 1.3, Z, until=1.6), fx('mist_rain', 'end', 2.9, Z)]),
                   backstep_wide=dict(view=dict(pos=[-150, 60, 60], look=[0, 18, -6], fov=36), seq=[['backstep', []], ['idle', [], .3]], stills=[.14, .3, .45, .55, .72, 1.0], move=mv, fx=[en(E1, 0, -56), fx('mist_puff', 'step', .15, (0, 0, 0)), fx('mist_puff', 'step', .70, (0, 0, BK))] + b1),
                   mist_shot_wide=dict(view=dict(pos=[-180, 100, 80], look=[0, 10, -62], fov=38), seq=[['mist_shot', []], ['idle', [], 4.2]], stills=[.5, .77, 1.0, 1.5, 3.0, 5.0], slow=False, fx=[en(E1, 0, -112), en(E2, 34, -128)] + m1 + [fx('slow_mist', 'burst', hit, (0, 0, -108)), fx('slow_mist', 'drift', hit + .6, (0, 0, -108), until=3.0), fx('slow_mist', 'fade', hit + 3.6, (0, 0, -108))])))
json.dump(C, open(H + '/preview.json', 'w'), ensure_ascii=False, indent=0)
json.dump({'mist_aura': ('gather', 1.0, [40, -26, -26], [0, 2, -2], 26), 'mist_sweep': ('flash', .34, [30, 60, -90], [0, 0, -10], 38), 'mist_release': ('flash', .34, [36, 18, -46], [0, 0, -8], 40), 'mist_arrow': ('hit', .4, [38, 16, -34], [0, 0, 0], 40), 'mist_puff': ('step', .42, [40, 40, -70], [0, 2, 0], 40), 'mist_rain': ('end', .75, [70, 60, -130], [0, 28, 0], 42), 'slow_mist': ('burst', .6, [60, 60, -150], [0, 2, 0], 42)}, open(H + '/preview_fx.json', 'w'))
