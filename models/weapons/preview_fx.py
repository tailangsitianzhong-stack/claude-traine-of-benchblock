"""演出用モデルの確認用 GIF。使い方: python3 preview_fx.py モデルのフォルダ 作業フォルダ 出力.gif [設定.json]
設定: {モデル名 (同じモデルの別の動きは モデル名:動き): [動き, 長さ, カメラ位置, 見る点, 画角]} (省略すると雷晶の剣)"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
from movekit import HERE
D, W, OUT = sys.argv[1:4]; Z = 380; V = json.load(open(sys.argv[4])) if len(sys.argv) > 4 else dict(thunder_trail=('fade', .3, [48, 24, -34], [0, 0, -8], 34), thunder_burst=('burst', .25, [30, 18, -46], [0, 0, 0], 34), thunder_arc=('flash', .2, [12, 38, -52], [0, 0, 0], 34)); F = ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc', 17); R = {}
for n, (a, L, p, l, fv) in V.items():
    ts = [k / 60 for k in range(round(L * 60) + 1)]; json.dump([dict(pos=p, look=l, fov=fv, w=Z, h=Z, bg='#1c2029', out=f'e_{n}_{i}.png', anim=a, time=min(t, L - 1e-4)) for i, t in enumerate(ts)], open(W + '/e.json', 'w'))
    subprocess.run(['node', HERE + '/../../tools/blockbench/cam_shots.cjs', f'{D}/{n.split(":")[0]}.bbmodel', W, W + '/e.json'], check=True, env=dict(os.environ, UNLIT='1')); R[n] = [Image.open(f'{W}/e_{n}_{i}.png').convert('RGB') for i in range(len(ts))]
M = max(len(x) for x in R.values()) - 1; LP = {n for n in R if {a['name']: a for a in json.load(open(f'{D}/{n.split(":")[0]}.bbmodel'))['animations']}[V[n][0]]['loop'] == 'loop'}; M = max(len(R[n]) for n in R if n not in LP) - 1
def frame(i, note):                                                                               # 繰り返しの動きは流し続ける
    o = Image.new('RGB', (Z * len(R), Z), (28, 32, 41))
    for k, (n, im) in enumerate(R.items()):
        if n in LP: o.paste(im[i % (len(im) - 1)], (Z * k, 0))
        elif i < len(im): o.paste(im[i], (Z * k, 0))
        ImageDraw.Draw(o).text((Z * k + 8, 6), f'{n.split(":")[0]}  {V[n][0]}  {V[n][1]}秒', fill=(240, 236, 220), font=F)
    ImageDraw.Draw(o).text((8, Z - 26), note, fill=(160, 200, 255), font=F); return o
q3 = range(0, 60 if LP else M + 1, 3); once = [(frame(i, '実際の速さ'), 5) for i in q3]; hold = [] if LP else [(frame(99, ''), 40)]
fr = (once + hold) * 2 + [(frame(i, '1/5 の速さ'), 8) for i in range(M + 1)] + [(frame(M + 1, ''), 40)]
p = Image.new('RGB', (Z * len(R), Z * 5)); [p.paste(frame(round(M * k), ''), (0, Z * j)) for j, k in enumerate((.1, .25, .4, .6, .8))]; p = p.quantize(200); q = [x.quantize(palette=p, dither=0) for x, _ in fr]; q[0].save(OUT, save_all=True, append_images=q[1:], duration=[t * 10 for _, t in fr], loop=0)
s = Image.new('RGB', (Z * len(R), Z * 4)); [s.paste(frame(i, f'{i / 60:.2f}秒'), (0, Z * j)) for j, i in enumerate((1, 3, 6, 9) if M < 20 else (2, 5, 9, 18))]; s.save(OUT.replace('.gif', '.png')); print(os.path.getsize(OUT) // 1024, 'KB')
