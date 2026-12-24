"""泳ぐ姿勢の動きの確認画像。ゲームが体を倒した後の見え方で撮る (物を倒す代わりに、カメラを逆に倒す)。
使い方: python3 preview_swim.py 武器名 ひな形.bbmodel 作業フォルダ 出力フォルダ [鞭の本体.bbmodel]   環境変数 BB_PORT。待機の脚のばた足は、ゲームの動きに似せてここで足した物 (動きには入っていない)"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
from movekit import HERE; from sword_on_rig import sword_on_rig
from swimkit import Q, OFF
n, rig, W, OUT = sys.argv[1:5]; os.makedirs(W, exist_ok=True); os.makedirs(OUT, exist_ok=True); whip = sys.argv[5] if len(sys.argv) > 5 else None
GRIP = dict(thunder_sword=-5.8, sun_greatsword=-4.3, umbral_scythe=0, poseidon_trident=-1.9, verdant_whip=5.6, prism_hammer=2.1, sand_king=-5.7, mist_longbow=4.1, withered_king_axe=-.7, soulfire_staff=-1.34)[n]; NAME = dict(thunder_sword='雷晶の剣', sun_greatsword='陽鉄の大剣', umbral_scythe='冥晶の大鎌', poseidon_trident='ポセイドンの三叉槍', verdant_whip='翠冠の茨鞭', prism_hammer='虹晶の大槌', sand_king='砂王の双剣', mist_longbow='霧の長弓', withered_king_axe='枯王の大斧', soulfire_staff='魂火の杖')[n]
GONE = dict(umbral_scythe=dict(whirl_throw=(.36, 9), throw_wait=(0, 9), catch=(0, .12)), prism_hammer=dict(throw=(.36, 9), throw_wait=(0, 9), catch=(0, .12)), poseidon_trident=dict(throw=(.40, 9), catch=(0, .15)), withered_king_axe=dict(throw=(.46, 9), throw_wait=(0, 9), catch=(0, .14)), sand_king=dict(throw=(.30, 9), throw_wait=(0, 9), catch=(0, .10))).get(n, {})
from build_swim_moves import LINK, HIT
A = {a['name']: a for a in json.load(open(rig))['animations']}; swim = [a for a in A if a.startswith('swim_')]; V = W + '/vis.bbmodel'
BOW = n == 'mist_longbow'; STG = json.load(open(f'{HERE}/{n}_moves/src/bow_stage.json')) if BOW else {}; DUAL = n == 'sand_king'; STAFF = n == 'soulfire_staff'; sword_on_rig(rig, f'{HERE}/{n}_sun/{n}_sun.bbmodel' if DUAL else f'{HERE}/{n}/{n}.bbmodel', V, GRIP, f'{HERE}/{n}_moves/soul_flame.bbmodel' if STAFF else whip, {a: ['burn', 0] for a in A if not a.endswith('_fp')} if STAFF else {a: [a, 0] for a in swim} if whip else None, DUAL or BOW or n in ('umbral_scythe', 'prism_hammer', 'withered_king_axe', 'soulfire_staff'), f'{HERE}/{n}_wind/{n}_wind.bbmodel' if DUAL else None, [f'{HERE}/{n}/{n}_pull_{k}.bbmodel' for k in range(6)] if BOW else None, 'staff_flame' if STAFF else 'weapon')
d = json.load(open(V)); G = {g['name']: g['uuid'] for g in d['groups']}; an = next(a for a in d['animations'] if a['name'] == 'swim_idle'); L = an['length']; N = 24
for b, s in (('right_leg', 1), ('left_leg', -1)): an['animators'][G[b]] = dict(name=b, type='bone', keyframes=[dict(channel='rotation', data_points=[dict(x=str(s * 16 * math.sin(2 * math.pi * 3 * i / N)), y='0', z='0')], uuid=f'00000000-0000-4000-8000-{i:06d}{s + 1:06d}', time=L * i / N, color=-1, interpolation='linear') for i in range(N + 1)])
d['animations'] = [a for a in d['animations'] if not a['name'].endswith('_fp')]; json.dump(d, open(V, 'w'))
f = lambda p: (Q @ np.array(p, float) - OFF).tolist(); up = (Q @ np.array([0, 1., 0])).tolist(); w, h = 380, 240; BG = '#2b4a63'; F = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc', s)
def cams(a): z = 58 if whip else 46 if a == 'swim_flurry' and n == 'thunder_sword' else 34 if n in ('sun_greatsword', 'umbral_scythe', 'prism_hammer', 'withered_king_axe', 'soulfire_staff') else 26; c = -24 if z > 40 else -11; y = 9 if z == 34 else 16 if z > 40 else 4; return [([-95, 55, c - 85], [0, y, c], z), ([-130, y + 3, c], [0, y, c], z)]
J = []; FR = {}
def shoot(a, t):
    k = (a, round(t, 4))
    if k in FR: return k
    FR[k] = i = len(FR); g = GONE.get(a.removeprefix('swim_')); off = bool(whip) or g and g[0] - 1e-6 <= t < g[1] - 1e-6
    for v, (p, l, z) in enumerate(cams(a)): J.append(dict(pos=f(p), look=f(l), up=up, fov=z, w=w, h=h, bg=BG, anim=a, time=min(t, A[a]['length'] - 1e-4), out=f'{i}_{v}.png', **(dict(hide='sw_') if off else {}), **(dict(pick=f"sw{(lambda L: L[min(len(L) - 1, round(t * 60))])(STG[a.removeprefix('swim_')])}_") if BOW else {})))
    return k
seq = []                                                                                            # (動き, 秒, 書く言葉, 1/100 秒)
def play(a, step, cs, note, rep=1):
    L = A[a]['length']; m = max(1, round(L / step))
    for _ in range(rep): seq.extend((shoot(a, L * i / m), note, cs) for i in range(m))
play('swim_idle', .1, 10, '泳ぎながらの構え')
for c in LINK[n]:
    q = ['swim_' + x for x in c.split()][1:-1]
    if not q: continue
    for a in q: play(a, .05, 5, '実際の速さ')
    seq.append((shoot('swim_idle', 0), '', 40))
    for a in dict.fromkeys(q): play(a, 1 / 30, 12, '約 1/4 の速さ')
    seq.append((shoot('swim_idle', 0), '', 50))
KEY = [(shoot('swim_idle', 0), '構え')] + [(shoot('swim_' + a, t), '当たる瞬間') for a, ts in HIT[n].items() for t in ts]; OLD = [(shoot('idle', 0), '今まで: 構え')] + [(shoot(a, ts[0]), '今まで: 当たる瞬間') for a, ts in list(HIT[n].items())[:2]]
J.sort(key=lambda j: j['anim']); json.dump(J, open(W + '/j.json', 'w')); subprocess.run(['node', HERE + '/../../tools/blockbench/cam_shots.cjs', V, W, W + '/j.json'], check=True)
def pic(k, note):
    o = Image.new('RGB', (w * 2, h + 26), (24, 30, 40)); [o.paste(ImageOps.mirror(Image.open(f'{W}/{FR[k]}_{v}.png').convert('RGB')), (v * w, 26)) for v in (0, 1)]; ImageDraw.Draw(o).text((8, 3), f'{NAME}  {k[0]}  {k[1]:.2f} 秒  {note}', fill=(240, 236, 220), font=F(16)); return o
R = [(pic(k, t), c) for k, t, c in seq]; p = Image.new('RGB', (w * 2, (h + 26) * 8)); [p.paste(R[len(R) * i // 8][0], (0, (h + 26) * i)) for i in range(8)]; p = p.quantize(200, method=1); q = [x.quantize(palette=p, dither=0) for x, _ in R]
q[0].save(f'{OUT}/swim_all.gif', save_all=True, append_images=q[1:], duration=[c * 10 for _, c in R], loop=0, optimize=True)
def sheet(K, out, cols=3): o = Image.new('RGB', (w * 2 * cols, (h + 26) * -(-len(K) // cols)), (24, 30, 40)); [o.paste(pic(*x), (w * 2 * (i % cols), (h + 26) * (i // cols))) for i, x in enumerate(K)]; o.save(out)
sheet(KEY, f'{OUT}/swim_keyframes.png'); sheet(OLD + [(shoot('swim_idle', 0), '新しい: 構え')] + [(shoot('swim_' + a, ts[0]), '新しい: 当たる瞬間') for a, ts in list(HIT[n].items())[:2]], f'{W}/compare.png'); print(n, len(R), 'コマ', os.path.getsize(f'{OUT}/swim_all.gif') // 1024, 'KB')
