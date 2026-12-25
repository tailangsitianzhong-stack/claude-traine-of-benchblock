"""ボスの新しい攻撃を、明るい所と暗い所に並べた GIF にする。使い方: python3 dial_gif.py モデル.bbmodel 動きの名前 出力.gif 高さ,半径 [角度]"""
import json, sys
from PIL import Image, ImageDraw
import compare as Q
m, a, out, fix = sys.argv[1:5]; ang = sys.argv[5] if len(sys.argv) > 5 else '25,8'; Z, F = 420, 15; L = next(x['length'] for x in json.load(open(m))['animations'] if x['name'] == a); N = round(L * F); dk = Q.dark(m)
an = [f'{ang},{a},{k / F:.4f}' for k in range(N)]; J = [(p, an[i:i + 20], bg) for i in range(0, N, 20) for p, bg in ((m, '#f2efe8'), (dk, '#14161c'))]; R = Q.shots(J, Z, fix); fr = []
cut = lambda im: [im.crop((k * Z, 0, k * Z + Z, Z)) for k in range(im.width // Z)]; A, B = [x for r in R[::2] for x in cut(r)], [x for r in R[1::2] for x in cut(r)]
for k, (x, y) in enumerate(zip(A, B)): f = Image.new('RGB', (Z * 2, Z)); f.paste(x, (0, 0)); f.paste(y, (Z, 0)); ImageDraw.Draw(f).text((12, 8), f'{a}  {k / F:.2f}', fill=(120, 100, 60), font_size=20); fr.append(f)
fr += [fr[0]] * 6; pal = Image.new('RGB', (Z * 2, Z * 6)); [pal.paste(fr[len(fr) * k // 6], (0, Z * k)) for k in range(6)]; pal = pal.quantize(200); q = [x.quantize(palette=pal, dither=0) for x in fr]; q[0].save(out, save_all=True, append_images=q[1:], duration=70, loop=0); print(len(fr))
