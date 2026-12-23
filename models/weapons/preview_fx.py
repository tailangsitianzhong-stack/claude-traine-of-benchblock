"""演出用モデルの確認用 GIF。使い方: python3 preview_fx.py モデルのフォルダ 作業フォルダ 出力.gif"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
from movekit import HERE
D, W, OUT = sys.argv[1:]; Z = 380; V = dict(thunder_trail=('fade', .3, [48, 24, -34], [0, 0, -8]), thunder_burst=('burst', .25, [30, 18, -46], [0, 0, 0]), thunder_arc=('flash', .2, [12, 38, -52], [0, 0, 0])); F = ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc', 17); R = {}
for n, (a, L, p, l) in V.items():
    ts = [k / 60 for k in range(round(L * 60) + 1)]; json.dump([dict(pos=p, look=l, fov=34, w=Z, h=Z, bg='#1c2029', out=f'e_{n}_{i}.png', anim=a, time=min(t, L - 1e-4)) for i, t in enumerate(ts)], open(W + '/e.json', 'w'))
    subprocess.run(['node', HERE + '/../../tools/blockbench/cam_shots.cjs', f'{D}/{n}.bbmodel', W, W + '/e.json'], check=True, env=dict(os.environ, UNLIT='1')); R[n] = [Image.open(f'{W}/e_{n}_{i}.png').convert('RGB') for i in range(len(ts))]
def frame(i, note):
    o = Image.new('RGB', (Z * 3, Z), (28, 32, 41))
    for k, (n, im) in enumerate(R.items()):
        if i < len(im): o.paste(im[i], (Z * k, 0))
        ImageDraw.Draw(o).text((Z * k + 8, 6), f'{n}  {V[n][0]}  {V[n][1]}秒', fill=(240, 236, 220), font=F)
    ImageDraw.Draw(o).text((8, Z - 26), note, fill=(160, 200, 255), font=F); return o
fr = [(frame(i, '実際の速さ'), 5) for i in [*range(0, 19, 3)]]; fr = (fr + [(frame(99, ''), 40)]) * 2 + [(frame(i, '1/5 の速さ'), 8) for i in range(19)] + [(frame(99, ''), 40)]
p = Image.new('RGB', (Z * 3, Z * 5)); [p.paste(fr[k][0], (0, Z * j)) for j, k in enumerate((1, 2, 18, 21, 25))]; p = p.quantize(128); q = [x.quantize(palette=p, dither=0) for x, _ in fr]; q[0].save(OUT, save_all=True, append_images=q[1:], duration=[t * 10 for _, t in fr], loop=0)
s = Image.new('RGB', (Z * 3, Z * 4)); [s.paste(frame(i, f'{i / 60:.2f}秒'), (0, Z * j)) for j, i in enumerate((1, 3, 6, 9))]; s.save(OUT.replace('.gif', '.png')); print(os.path.getsize(OUT) // 1024, 'KB')
