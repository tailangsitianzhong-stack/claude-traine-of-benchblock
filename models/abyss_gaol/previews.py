"""Blockbench 本体で撮って、プレビュー (斜め前・反対側・正面・背面) と、地下牢の敵6体を同じ縮尺で並べた一覧を作る。使い方: python3 previews.py [名前... | lineup | scale | statue | props]"""
import os, subprocess, sys
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); SHOT = HERE + '/../../tools/blockbench/shot.cjs'; TMP = os.environ.get('TMPDIR', '/tmp')
VIEW = dict(gaol_warder=25, gaol_arbalist=25, gaol_chaplain=25, gaol_brute=-32, gaol_captain=22, gaoler_king=22)
def lineup(names, out, fix, size, wide):
    W = []
    for n in names:
        o = f'{TMP}/lu_{n}.png'; subprocess.run(['node', SHOT, f'{HERE}/{n}/{n}.bbmodel', o, f'{names[n]},6'], check=True, env=dict(os.environ, SIZE=str(size), FIX=fix)); im = Image.open(o).convert('RGB'); os.remove(o); w = wide[n]; k = im.width // 2; W.append((n, im.crop((k - w // 2, 0, k + w // 2, im.height))))
    L = Image.new('RGB', (sum(i.width for _, i in W), W[0][1].height), '#f2efe8'); x = 0
    for n, i in W: L.paste(i, (x, 0)); ImageDraw.Draw(L).text((x + i.width // 2, 20), n, fill=(70, 66, 74), font_size=24, anchor='ma'); x += i.width
    L.save(out)
PART = dict(gaoler_head=('24,6,idle,0', '-38,8,idle,0', '0,2,idle,0', '150,10,idle,0'), gaoler_hand_right=('-25,30,rest,0', '40,22,rest,0', '0,89.9,rest,0', '-35,12,grab,0.9'), gaoler_hand_left=('25,30,rest,0', '-40,22,rest,0', '0,89.9,rest,0', '35,12,grab,0.9'), gaol_eye=('-25,8,idle,0', '0,0,idle,0', '-20,6,open,0', '0,0,charge,1.19'), order_button=('-28,24,press,0', '0,5,press,0', '-28,24,press,0.12', '-28,24,light,0.2'), fate_door=('-25,10,shake,0', '0,3,shake,0', '155,10,shake,0', '-25,10,open,0.75'), riddle_lamp=('-28,18,light,0', '0,3,light,0', '-28,45,light,0', '-28,18,lit,0.5'))
A = sys.argv[1:]
for n in [a for a in A if a in PART]: subprocess.run(['node', SHOT, f'{HERE}/{n}/{n}.bbmodel', f'{HERE}/{n}/{n}_preview.png', *PART[n]], check=True, env=dict(os.environ, SIZE='640', ZOOM='1.6' if 'hand' in n else '1.05'))
if 'scale' in A:                                                                                               # 巨大化の前と後を同じ縮尺で
    SP = [('gaol_warder', '20,5,idle,0', 330), ('gaoler_king', '20,5,idle,0', 620), ('gaoler_hand_right', '-20,16,rest,0', 720), ('gaoler_head', '12,4,idle,0', 860), ('gaoler_hand_left', '20,16,rest,0', 720)]; W = []
    for n, a, w in SP: o = f'{TMP}/sc_{n}.png'; subprocess.run(['node', SHOT, f'{HERE}/{n}/{n}.bbmodel', o, a], check=True, env=dict(os.environ, SIZE='1000', FIX='32,62')); im = Image.open(o).convert('RGB'); os.remove(o); k = im.width // 2; W.append((n, im.crop((k - w // 2, 0, k + w // 2, im.height))))
    L = Image.new('RGB', (sum(i.width for _, i in W), 1000), '#f2efe8'); x = 0
    for n, i in W: L.paste(i, (x, 0)); ImageDraw.Draw(L).text((x + i.width // 2, 20), n, fill=(70, 66, 74), font_size=24, anchor='ma'); x += i.width
    L.save(HERE + '/scale.png')
if 'statue' in A:                                                                                              # 問いの像: 持ち物と目を1つずつ出した見た目
    import json; SRC = f'{HERE}/riddle_statue/riddle_statue.bbmodel'; W = []
    for it, ey in (('key', 'blue'), ('lantern', 'gold'), ('sword', 'violet'), ('cup', 'blue')):
        d = json.load(open(SRC)); G = {g['uuid']: g['name'] for g in d.get('groups', [])}; nm = lambda c: c.get('name') or G.get(c['uuid']); bad = lambda n: n.startswith('item_') and n != 'item_' + it or n.startswith('eyes_') and n != 'eyes_' + ey
        def cut(c): return [x if isinstance(x, str) else dict(x, children=cut(x['children'])) for x in c if isinstance(x, str) or not bad(nm(x))]
        d['outliner'] = cut(d['outliner']); use = set(); walk = lambda c: [use.add(x) if isinstance(x, str) else walk(x['children']) for x in c]; walk(d['outliner']); d['elements'] = [e for e in d['elements'] if e['uuid'] in use]
        t = f'{TMP}/st_{it}.bbmodel'; json.dump(d, open(t, 'w')); o = t + '.png'; subprocess.run(['node', SHOT, t, o, '-24,8,right,0'], check=True, env=dict(os.environ, SIZE='640', FIX='20,23')); W.append(Image.open(o).convert('RGB').copy()); os.remove(t); os.remove(o)
    L = Image.new('RGB', (2560, 640)); [L.paste(i, (640 * k, 0)) for k, i in enumerate(W)]; L.save(f'{HERE}/riddle_statue/riddle_statue_preview.png')
for n in [a for a in A if a in VIEW] or ([] if A else VIEW): y = VIEW[n]; subprocess.run(['node', SHOT, f'{HERE}/{n}/{n}.bbmodel', f'{HERE}/{n}/{n}_preview.png', f'{y},8', f'{-y - 15 if y > 0 else 25},8', '0,5', '155,10'], check=True, env=dict(os.environ, SIZE='640', **({'FIX': '27,31'} if n == 'gaol_captain' else {})))
if not A or 'lineup' in A:
    lineup(VIEW, HERE + '/lineup.png', '41,45', 1200, dict(gaol_warder=430, gaol_arbalist=470, gaol_chaplain=440, gaol_brute=800, gaol_captain=760, gaoler_king=1080))
