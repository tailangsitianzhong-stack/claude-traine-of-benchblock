"""確認画像の設定 (preview.json, preview_fx.json) と、火の玉の道筋・仲間役を作る。models/weapons/ で python3 soulfire_staff_moves/src/make_preview.py 作業フォルダ"""
import json, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); D = 'soulfire_staff_moves/'; W = sys.argv[1]; fx = lambda m, a, t, p=(0, 0, 0), **k: dict(model=D + m + '.bbmodel', anim=a, start=round(t, 3), pos=list(p), **k)
O1, O2 = (-1.9, 19.5, -32.5), (-5.6, 19.7, -30.8); BUTT = (-3.1, 0, -7); T = (0, 0, -92)                # 撃つ瞬間の火の玉 (右振り・左振り)、石突の床、火柱の場所
shot = lambda o: [fx('soul_cast', 'flash', .22, o, fp=.6), fx('soul_bolt', 'fly', .22, o, vel=[0, 0, -320], until=.43)]
pil = [fx('soul_pillar', 'warn', .30, T), fx('soul_pillar', 'erupt', .62, T), fx('soul_pillar', 'burn', .92, T)]
over = dict(bolt1=shot(O1), bolt2=shot(O2), pillar=pil, heal=[fx('heal_circle', 'heal', .70, BUTT), fx('soul_mend', 'mend', .85, fp=0)], empower=[fx('soul_might', 'apply', .58, fp=0), fx('soul_might', 'hold', 1.18, fp=0)], flame_ring=[fx('flame_ring', 'draw', .28), fx('flame_ring', 'burst', 1.02)])
E1 = '../abyss_kingdom/abyss_soldier/abyss_soldier.bbmodel'; en = lambda m, x, z, az=180: dict(model=m, anim='idle', start=0, pos=[x, 0, z], az=az)
a = json.load(open('../archer/mini_archer.bbmodel')); a['animations'] = [dict(uuid='00000000-0000-4000-8000-0000000000aa', name='idle', loop='loop', override=False, length=1, snapping=60, animators={})]; AL = W + '/ally.bbmodel'; json.dump(a, open(AL, 'w'))      # 仲間役 (アーチャー。動きは無いので立っているだけ)
def chase(o, goal, t0, v=300, turn=95):
    """少し追いかける火の玉: まっすぐ出て、1秒に turn 度まで相手の方へ曲がる。戻り値: [(秒, 位置, 向き)]、着いた秒"""
    p = np.array(o, float); az = 0.; t = t0; P = []
    while t < t0 + 2:
        P.append([*p.round(2).tolist(), round(az, 1)]); d = np.array(goal) - p
        if np.hypot(d[0], d[2]) < v / 60 * .8: break
        w = math.degrees(math.atan2(d[0], -d[2])); az += max(-turn / 60, min(turn / 60, w - az)); f = np.array([math.sin(math.radians(az)), d[1] / np.hypot(d[0], d[2]), -math.cos(math.radians(az))]); p = p + f * v / 60; t += 1 / 60
    return P, t
G = (-40, 24, -150); tr = {}; B = []
for i, (o, t0) in enumerate(((O1, .22), (O2, .87))):
    P, t1 = chase(o, G, t0); q = [P[0]] * round(t0 * 60) + P; tr = {n: q for n in ('bolt1', 'bolt2', 'idle')}; json.dump(tr, open(f'{W}/track{i}.json', 'w')); B += [fx('soul_cast', 'flash', t0, o), dict(fx('soul_bolt', 'fly', t0, until=round(t1 - t0, 3)), track=f'{W}/track{i}.json'), fx('soul_bolt', 'hit', t1, P[-1][:3], az=P[-1][3])]; print('火の玉', i + 1, '着くまで', round(t1 - t0, 2), '秒  曲がった角度', P[-1][3])
w = lambda pos, look, fov, seq, st, **k: dict(view=dict(pos=pos, look=look, fov=fov), seq=seq, stills=st, **k); A2 = ((-38, -14), (36, -26))
might = [f for x, z, d in ((0, 0, 0), (*A2[0], .10), (*A2[1], .16)) for f in (fx('soul_might', 'apply', .58 + d, (x, 0, z)), fx('soul_might', 'hold', 1.18 + d, (x, 0, z), until=1.2), fx('soul_might', 'end', 2.38 + d, (x, 0, z)))]
burn = lambda s=1.6 / 1.5: [[0, 'burn', 0, s]]; flare = lambda t: [[0, 'burn', 0, 1], [t, 'flare', 0, 1], [t + 1, 'burn', 0, 1]]
C = dict(fov=48, side=-14, flip=True, bg=dict(f='#2c3242', s='#2c3242', p='#6d7f98'), fx=D + 'soul_flame.bbmodel', fx_bone='staff_flame', fx_all=True,
         fx_anims=dict(idle=burn(), bolt1=[[0, 'shoot', 0, 1]], bolt2=[[0, 'shoot', 0, 1]], pillar=flare(.16), heal=flare(.24), empower=flare(.12), flame_ring=flare(.56)),
         combos=dict(bolt_combo=['bolt1', 'bolt2', 'bolt1']), over=over,
         keys=[['idle', [0, 30]], ['bolt1', [7, 13, 16, 20]], ['bolt2', [7, 13, 16, 20]], ['pillar', [10, 25, 31, 41, 50]], ['heal', [15, 30, 42, 60, 80]], ['empower', [18, 30, 35, 44, 56]], ['flame_ring', [12, 24, 31, 40, 54, 61, 70, 84]]],
         hits=[['bolt1', 13, '火の玉が離れる'], ['bolt2', 13, '火の玉が離れる'], ['pillar', 38, '火が噴き出す'], ['heal', 42, '石突が床に着く'], ['empower', 35, '掲げ切る'], ['flame_ring', 61, '輪が弾ける']],
         wide=dict(bolt_wide=w([130, 120, 60], [-8, 10, -72], 34, [['bolt1', []], ['bolt2', []], ['idle', [], .5]], [.22, .4, .6, .72, .9, 1.2], fx=[en(E1, G[0], G[2])] + B),
                   pillar_wide=w([140, 75, 40], [0, 18, -50], 34, [['pillar', []], ['idle', [], 1.6]], [.45, .7, .85, 1.3, 2.3, 2.6], fx=[en(E1, T[0], T[2])] + pil[:2] + [dict(pil[2], until=1.2), fx('soul_pillar', 'fade', 2.12, T)]),
                   heal_wide=w([90, 105, -150], [0, 14, -6], 34, [['heal', []], ['idle', [], .5]], [.5, .8, 1.0, 1.25, 1.6, 2.0], fx=[en(AL, *A2[0], 0), en(AL, *A2[1], 0), fx('heal_circle', 'heal', .70, BUTT)] + [fx('soul_mend', 'mend', .85 + d, (x, 0, z)) for x, z, d in ((0, 0, 0), (*A2[0], .1), (*A2[1], .14))]),
                   empower_wide=w([80, 80, -165], [0, 22, -8], 32, [['empower', []], ['idle', [], 1.5]], [.35, .6, .9, 1.3, 2.2, 2.7], fx=[en(AL, *A2[0], 0), en(AL, *A2[1], 0)] + might),
                   ring_wide=w([-120, 135, -150], [0, 10, 0], 40, [['flame_ring'], ['idle', [], .3]], [.4, .6, .85, 1.08, 1.3, 1.6], fx=[en(E1, 0, -62), en(E1, 54, 31, -60), en(E1, -54, 31, 60)])))
json.dump(C, open(W + '/preview.json', 'w'), ensure_ascii=False, indent=0)
V = [60, 60, -90]; json.dump({'soul_flame': ('flare', 1.0, [14, 9, -24], [0, 5, 0], 46), 'soul_bolt': ('fly', .6, [40, 18, -22], [0, 0, 4], 34), 'soul_bolt:hit': ('hit', .5, [40, 18, -22], [0, 0, 2], 46), 'soul_cast': ('flash', .35, [36, 16, -30], [0, 0, -5], 44), 'soul_pillar': ('burn', .8, V, [0, 28, 0], 40), 'soul_pillar:erupt': ('erupt', .3, V, [0, 30, 0], 44), 'heal_circle': ('heal', 1.4, [80, 80, -110], [0, 6, 0], 54), 'soul_mend': ('mend', 1.3, [50, 34, -70], [0, 17, 0], 34), 'soul_might': ('hold', 2.0, [40, 38, -80], [0, 24, 0], 38), 'flame_ring': ('burst', .95, [90, 90, -120], [0, 4, 0], 74)}, open(W + '/preview_fx.json', 'w'))
