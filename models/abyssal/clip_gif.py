"""1つの動きだけの GIF。複数のモデルは横に並べる。使い方: python3 clip_gif.py 出力.gif 動き 角度 'モデル.bbmodel=中心高さ,半径' ...   環境変数 SIZE FPS BB_PORT"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw
SHOT = os.path.dirname(os.path.abspath(__file__)) + '/../../tools/blockbench/shot.cjs'; out, an, view = sys.argv[1:4]; Z = int(os.environ.get('SIZE', 520)); FPS = int(os.environ.get('FPS', 15)); C = []
for s in sys.argv[4:]:
    m, fix = s.split('='); L = next(a['length'] for a in json.load(open(m))['animations'] if a['name'] == an); n = round(L * FPS); f = []
    for i in range(0, n, 30):
        with tempfile.NamedTemporaryFile(suffix='.png') as t: subprocess.run(['node', SHOT, m, t.name] + [f'{view},{an},{k / FPS:.4f}' for k in range(i, min(n, i + 30))], check=True, env=dict(os.environ, SIZE=str(Z), FIX=fix)); im = Image.open(t.name).convert('RGB').copy()
        f += [im.crop((k * Z, 0, k * Z + Z, Z)) for k in range(im.width // Z)]
    C.append(f)
F = []
for k, r in enumerate(zip(*C)): o = Image.new('RGB', (Z * len(r), Z)); [o.paste(x, (Z * i, 0)) for i, x in enumerate(r)]; ImageDraw.Draw(o).text((12, 8), f'{an}  {k / FPS:.2f}', fill=(70, 66, 74), font_size=22); F.append(o)
F += [F[0]] * 5; p = Image.new('RGB', (F[0].width, Z * 6)); [p.paste(F[len(F) * k // 6], (0, Z * k)) for k in range(6)]; p = p.quantize(160); q = [x.quantize(palette=p, dither=0) for x in F]; q[0].save(out, save_all=True, append_images=q[1:], duration=round(1000 / FPS / 10) * 10, loop=0); print(out, os.path.getsize(out) // 1024, 'KB')
