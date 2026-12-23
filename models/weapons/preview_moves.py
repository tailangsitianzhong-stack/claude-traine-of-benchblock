"""動きの確認用 GIF と一覧画像を作る。使い方: python3 preview_moves.py ひな形.bbmodel 武器.bbmodel 握りの高さ 作業フォルダ 出力フォルダ
ひな形は右腕が -X なので、Blockbench の画面では左右が逆に見える。画像はゲームでの見え方 (右手が右) に合わせて左右を反転してある。"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps
from movekit import HERE; from sword_on_rig import sword_on_rig
rig, wp, grip, W, OUT = sys.argv[1:]; sword_on_rig(rig, wp, W + '/vis.bbmodel', float(grip)); A = {a['name']: a for a in json.load(open(rig))['animations']}; Z = 300; FW = 533
V = dict(f=dict(pos=[0, 20, -120], look=[0, 14, 0], fov=32, w=Z, h=Z), s=dict(pos=[-120, 20, -4], look=[0, 14, -6], fov=32, w=Z, h=Z), p=dict(pos=[0, 25.9, 0], look=[0, 25.9, -10], fov=70, w=FW, h=Z, only=['right_arm', 'left_arm'], bg='#9db4c8'))
N = [n for n in A if not n.endswith('_fp')]; J = []; TS = {n: [round(k / (20 if A[n]['loop'] == 'loop' else 60), 4) for k in range(round(A[n]['length'] * (20 if A[n]['loop'] == 'loop' else 60)) + 1)] for n in N}
for n in N:
    for v in V: J += [dict(V[v], out=f'm_{n}_{v}_{i}.png', anim=n + ('_fp' if v == 'p' else ''), time=min(t, A[n]['length'] - 1e-4)) for i, t in enumerate(TS[n])]
json.dump(J, open(W + '/m.json', 'w')); subprocess.run(['node', HERE + '/../../tools/blockbench/cam_shots.cjs', W + '/vis.bbmodel', W, W + '/m.json'], check=True)
F = ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc', 17)
def frame(n, i, note=''):
    o = Image.new('RGB', (2 * Z + FW, Z + 28), (30, 33, 42)); x = 0
    for v, l in (('f', '正面'), ('s', '横'), ('p', '一人称')): o.paste(ImageOps.mirror(Image.open(f'{W}/m_{n}_{v}_{i}.png').convert('RGB')), (x, 28)); x += V[v]['w']
    d = ImageDraw.Draw(o); d.text((8, 4), f'{n}   {TS[n][i]:.2f} 秒   {note}', fill=(240, 236, 220), font=F); c = 2 * Z + FW // 2; y = 28 + Z // 2; d.line((c - 7, y, c + 7, y), fill=(20, 20, 20)); d.line((c, y - 7, c, y + 7), fill=(20, 20, 20)); return o
def gif(path, fr):                                                                                # fr: [(画像, 1/100 秒)]
    p = Image.new('RGB', (fr[0][0].width, fr[0][0].height * 6)); [p.paste(fr[len(fr) * k // 6][0], (0, fr[0][0].height * k)) for k in range(6)]; p = p.quantize(200); q = [x.quantize(palette=p, dither=0) for x, _ in fr]; q[0].save(path, save_all=True, append_images=q[1:], duration=[t * 10 for _, t in fr], loop=0); print(os.path.basename(path), len(fr), os.path.getsize(path) // 1024, 'KB')
real = lambda n: [(frame(n, i, '実際の速さ'), 5) for i in range(0, len(TS[n]), 3)]                      # GIF は 1/100 秒刻みなので 0.05 秒ごとに置く
slow = lambda n: [(frame(n, i, '1/5 の速さ'), 8) for i in range(len(TS[n]))]
rest = lambda n, i, t: [(frame(n, i, ''), t)]
gif(f'{OUT}/idle.gif', [(frame('idle', i), 5) for i in range(len(TS['idle']) - 1)])
C = ['dash_out', 'dash_slash', 'dash_return']
for n in N[1:]: gif(f'{OUT}/{n}.gif', (rest(n, 0, 40) + real(n) + rest(n, len(TS[n]) - 1, 40)) * 2 + slow(n) + rest(n, len(TS[n]) - 1, 60))
gif(f'{OUT}/dash_combo.gif', (rest('idle', 0, 40) + sum((real(n)[:-1] for n in C), []) + rest('idle', 0, 50)) * 2 + sum((slow(n)[:-1] for n in C), []) + rest('idle', 0, 60))
P = [(n, i) for n, ii in (('idle', (0,)), ('slash', (0, 5, 8, 9, 13, 20)), ('dash_out', (4, 9)), ('dash_slash', (5, 6, 9)), ('dash_return', (4, 9))) for i in ii]; w, h = 2 * Z + FW, Z + 28; o = Image.new('RGB', (w * 2, h * ((len(P) + 1) // 2)), (30, 33, 42))
for k, (n, i) in enumerate(P): o.paste(frame(n, i, '← 当たる瞬間' if (n, i) in (('slash', 9), ('dash_slash', 6)) else ''), (w * (k % 2), h * (k // 2)))
o.save(f'{OUT}/keyframes.png')
