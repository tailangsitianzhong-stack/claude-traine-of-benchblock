"""Blockbench 本体で撮って、プレビュー (斜め前・反対側・正面・背面) と、9体を同じ縮尺で並べた一覧を作る。使い方: python3 previews.py [名前...]"""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
VIEW = dict(abyss_soldier=30, soulfire_archer=20, abyss_priest=20, abyss_knight=25, abyss_royal_guard=20, abyss_king=20, ash_revenant=40, withered_walker=20, mire_crawler=40)
for n in sys.argv[1:] or VIEW:
    y = VIEW[n]; subprocess.run(['node', HERE + '/../../tools/blockbench/shot.cjs', f'{HERE}/{n}/{n}.bbmodel', f'{HERE}/{n}/{n}_preview.png', f'{y},8', f'{-y - 15 if y > 0 else 40},8', '0,5', '180,8'], check=True, env=dict(os.environ, SIZE='640'))
if not sys.argv[1:]:  # 一覧 (全員同じ縮尺)
    from PIL import Image, ImageDraw
    W = []
    for n, y in VIEW.items():
        o = f'/tmp/lua_{n}.png'; subprocess.run(['node', HERE + '/../../tools/blockbench/shot.cjs', f'{HERE}/{n}/{n}.bbmodel', o, f'{y},6'], check=True, env=dict(os.environ, SIZE='1000', FIX='56,72')); im = Image.open(o).convert('RGB'); os.remove(o); w = dict(abyss_king=760, abyss_royal_guard=720, ash_revenant=860, withered_walker=600, mire_crawler=620, abyss_knight=440).get(n, 360); k = im.width // 2; W.append((n, im.crop((k - w // 2, 0, k + w // 2, im.height))))
    L = Image.new('RGB', (sum(i.width for _, i in W), W[0][1].height), '#f2efe8'); x = 0
    for n, i in W: L.paste(i, (x, 0)); ImageDraw.Draw(L).text((x + i.width // 2, 20), n, fill=(70, 66, 74), font_size=24, anchor='ma'); x += i.width
    L.save(HERE + '/lineup.png')
