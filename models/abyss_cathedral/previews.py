"""Blockbench 本体で撮って、プレビュー (斜め前・反対側・正面・背面) と、大聖堂の敵6体を同じ縮尺で並べた一覧を作る。使い方: python3 previews.py [名前... | lineup]"""
import os, subprocess, sys
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); SHOT = HERE + '/../../tools/blockbench/shot.cjs'; TMP = os.environ.get('TMPDIR', '/tmp')
VIEW = dict(glass_templar=25, prism_cantor=25, candle_deacon=25, rose_colossus=28, censer_canon=25, judgment_archbishop=22)
def lineup(names, out, fix, size, wide):
    W = []
    for n in names:
        o = f'{TMP}/lu_{n}.png'; subprocess.run(['node', SHOT, f'{HERE}/{n}/{n}.bbmodel', o, f'{names[n]},6'], check=True, env=dict(os.environ, SIZE=str(size), FIX=fix)); im = Image.open(o).convert('RGB'); os.remove(o); w = wide[n]; k = im.width // 2; W.append((n, im.crop((k - w // 2, 0, k + w // 2, im.height))))
    L = Image.new('RGB', (sum(i.width for _, i in W), W[0][1].height), '#f2efe8'); x = 0
    for n, i in W: L.paste(i, (x, 0)); ImageDraw.Draw(L).text((x + i.width // 2, 20), n, fill=(70, 66, 74), font_size=24, anchor='ma'); x += i.width
    L.save(out)
A = sys.argv[1:]
for n in [a for a in A if a in VIEW or a == 'judgment_sigil'] or ([] if A else [*VIEW, 'judgment_sigil']):
    y = VIEW.get(n); V = (f'{y},8,idle,0', f'{-y - 15},8,idle,0', '0,5,idle,0', '155,10,idle,0') if y else ('25,18,idle,0', '0,0,idle,0', '0,89.9,idle,0', '25,-25,idle,0')
    subprocess.run(['node', SHOT, f'{HERE}/{n}/{n}.bbmodel', f'{HERE}/{n}/{n}_preview.png', *V], check=True, env=dict(os.environ, SIZE='640', **({'FIX': '20,27'} if not y else {'FIX': '38,43'} if n == 'judgment_archbishop' else {'FIX': '25,29'} if n == 'censer_canon' else {})))
if not A or 'lineup' in A: lineup(VIEW, HERE + '/lineup.png', '39,45', 1200, dict(glass_templar=430, prism_cantor=440, candle_deacon=430, rose_colossus=720, censer_canon=640, judgment_archbishop=1000))
