"""Blockbench 本体で撮って、プレビュー (斜め前・反対側・正面・背面) と、敵6体と置物を同じ縮尺で並べた一覧を作る。使い方: python3 previews.py [名前... | lineup]"""
import os, subprocess, sys
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); SHOT = HERE + '/../../tools/blockbench/shot.cjs'; TMP = os.environ.get('TMPDIR', '/tmp')
FOE = dict(mist_dancer=25, lamp_archer=25, resin_weaver=20, strayfire=25, antler_keeper=25, mist_sovereign=20); PROP = dict(spirit_lantern=25); VIEW = {**FOE, **PROP}
def lineup(names, out, fix, size, wide):
    W = []
    for n in names:
        o = f'{TMP}/lu_{n}.png'; subprocess.run(['node', SHOT, f'{HERE}/{n}/{n}.bbmodel', o, f'{names[n]},6'], check=True, env=dict(os.environ, SIZE=str(size), FIX=fix)); im = Image.open(o).convert('RGB'); os.remove(o); w = wide[n]; k = im.width // 2; W.append((n, im.crop((k - w // 2, 0, k + w // 2, im.height))))
    L = Image.new('RGB', (sum(i.width for _, i in W), W[0][1].height), '#f2efe8'); x = 0
    for n, i in W: L.paste(i, (x, 0)); ImageDraw.Draw(L).text((x + i.width // 2, 20), n, fill=(70, 66, 74), font_size=24, anchor='ma'); x += i.width
    L.save(out)
A = sys.argv[1:]
for n in [a for a in A if a != 'lineup'] or ([] if A else VIEW): y = VIEW[n]; subprocess.run(['node', SHOT, f'{HERE}/{n}/{n}.bbmodel', f'{HERE}/{n}/{n}_preview.png', f'{y},8', f'{-y - 15},8', '0,5', '155,10' if n in PROP or n == 'strayfire' else '180,8'], check=True, env=dict(os.environ, SIZE='640'))
if not A or 'lineup' in A:
    lineup(VIEW, HERE + '/lineup.png', os.environ.get('F1', '43,52'), 1000, dict(mist_dancer=460, lamp_archer=360, resin_weaver=420, strayfire=280, antler_keeper=820, mist_sovereign=860, spirit_lantern=300))
