"""Blockbench 本体で撮って、プレビュー・コマ一覧・GIF を作る (先に tools/blockbench/setup.sh)。使い方: python3 previews.py [名前...]"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); SHOT = HERE + '/../../tools/blockbench/shot.cjs'; BG = (242, 239, 232); FPS = 20
VIEW = dict(ruin_soldier=('28,6', 1.25), ruin_archer=('-28,6', 1.25), ruin_golem=('28,6', 1.55), ruin_acolyte=('28,6', 1.45), ruin_seraph=('25,8', 1.45))   # 向き, 引き

def shoot(model, args, size, zoom):
    out = []
    for i in range(0, len(args), 20):
        f = tempfile.mktemp('.png'); subprocess.run(['node', SHOT, model, f, *args[i:i + 20]], check=True, env=dict(os.environ, SIZE=str(size), ZOOM=str(zoom)))
        im = Image.open(f).convert('RGB'); os.remove(f); out += [im.crop((k * size, 0, (k + 1) * size, size)) for k in range(len(args[i:i + 20]))]
    return out

for n in sys.argv[1:] or VIEW:
    p = f'{HERE}/{n}/{n}'; view, zoom = VIEW[n]; anims = json.load(open(p + '.bbmodel'))['animations']; z = 400
    a, b, c = shoot(p + '.bbmodel', [view, '180,8', '90,6'], 700, 1.05); W = Image.new('RGB', (2100, 700), BG); [W.paste(x, (k * 700, 0)) for k, x in enumerate((a, b, c))]; W.save(p + '_preview.png')
    seq, W = [], Image.new('RGB', (5 * 300 + 170, 300 * len(anims)), BG)
    for y, a in enumerate(anims):
        L = a['length']; fr = shoot(p + '.bbmodel', [f"{view},{a['name']},{i / FPS}" for i in range(round(L * FPS))], z, zoom)
        ts = [L * k / 4 for k in range(5)]
        for x, im in enumerate(shoot(p + '.bbmodel', [f"{view},{a['name']},{t}" for t in ts], 300, zoom)):
            W.paste(im, (170 + x * 300, y * 300)); ImageDraw.Draw(W).text((180 + x * 300, y * 300 + 8), f'{ts[x]:.2f}s', fill=(90, 90, 90), font_size=16)
        ImageDraw.Draw(W).text((85, y * 300 + 150), f"{a['name']}\n{L:g}s", fill=(50, 50, 50), font_size=22, anchor='mm', align='center')
        seq.append(fr if a['loop'] == 'loop' else fr + [fr[0]] * 8)
    W.save(p + '_keyframes.png')
    cols = 3 if len(seq) > 4 else 2; rows = -(-len(seq) // cols); total = max(max(map(len, seq)), 60); out = []
    for i in range(total):
        G = Image.new('RGB', (cols * z, rows * z), BG)
        for k, s in enumerate(seq): G.paste(s[i % len(s)], (k % cols * z, k // cols * z)); ImageDraw.Draw(G).text((k % cols * z + 12, k // cols * z + 10), anims[k]['name'], fill=(60, 60, 60), font_size=20)
        out.append(G)
    pal = Image.new('RGB', (out[0].width * 2, out[0].height)); pal.paste(out[8], (0, 0)); pal.paste(out[12], (out[0].width, 0)); pal = pal.quantize(128)
    q = [g.quantize(palette=pal, dither=0) for g in out]; q[0].save(p + '_animations.gif', save_all=True, append_images=q[1:], duration=1000 // FPS, loop=0); print(n, len(q), os.path.getsize(p + '_animations.gif') // 1024, 'KB', flush=True)
