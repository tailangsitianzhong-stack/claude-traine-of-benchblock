"""Blockbench 本体で撮って、プレビュー・同じ縮尺の一覧 (ふつう / 暗い背景で光る部分だけ)・衣を外した灯喰らいの画像と GIF を作る。
使い方: python3 previews.py [名前... | lineup | dark | bare | flow]"""
import base64, io, json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); SHOT = HERE + '/../../tools/blockbench/shot.cjs'; TMP = os.environ.get('TMPDIR', '/tmp') + f'/pv_{os.getpid()}'; os.makedirs(TMP, exist_ok=True)
VIEW = dict(masked_duelist=-38, silhouette_archer=20, dirge_fiddler=30, shade_thrall=25, fallen_chandelier=25, mirror_marchioness=22, light_eater=22); PROP = ('holy_brazier', 'light_stand', 'holy_flame')
WIDE = dict(masked_duelist=700, silhouette_archer=420, dirge_fiddler=440, shade_thrall=440, fallen_chandelier=700, mirror_marchioness=660, light_eater=1000)
def shot(src, out, views, **env): subprocess.run(['node', SHOT, src, out, *views], check=True, env=dict(os.environ, **{k: str(v) for k, v in env.items()}))
def dark(n):
    """光る部分だけを残した写し"""
    d = json.load(open(f'{HERE}/{n}/{n}.bbmodel')); t = d['textures'][0]; a = np.array(Image.open(io.BytesIO(base64.b64decode(t['source'].split(',')[1]))).convert('RGBA')); b = np.array(Image.open(f'{HERE}/{n}/{n}_glow.png').convert('RGBA')); m = b[..., 3] > 0
    a[~m & (a[..., 3] > 0)] = (4, 4, 6, 255); a[m] = b[m]; f = io.BytesIO(); Image.fromarray(a).save(f, 'PNG'); t['source'] = 'data:image/png;base64,' + base64.b64encode(f.getvalue()).decode(); os.makedirs(f'{TMP}/dark', exist_ok=True); p = f'{TMP}/dark/{n}.bbmodel'; json.dump(d, open(p, 'w')); return p
def bare():
    """闇の衣 shroud を消した写し"""
    d = json.load(open(f'{HERE}/light_eater/light_eater.bbmodel')); G = {g['uuid']: g['name'] for g in d.get('groups', [])}; bad = set()
    def kill(x): [bad.add(k) if isinstance(k, str) else kill(k) for k in x['children']]
    def walk(c):
        o = []
        for x in c:
            if isinstance(x, dict):
                if (x.get('name') or G.get(x['uuid'])) == 'shroud': kill(x); continue
                x = dict(x, children=walk(x['children']))
            o.append(x)
        return o
    d['outliner'] = walk(d['outliner']); d['elements'] = [e for e in d['elements'] if e['uuid'] not in bad]; os.makedirs(f'{TMP}/bare', exist_ok=True); p = f'{TMP}/bare/light_eater.bbmodel'; json.dump(d, open(p, 'w')); return p
def lineup(out, bg=None, src=None):
    W = []
    for n in VIEW:
        o = f'{TMP}/lu_{n}.png'; shot(src(n) if src else f'{HERE}/{n}/{n}.bbmodel', o, [f'{VIEW[n]},6,idle,0'], SIZE=1200, FIX='34,45', BG=bg or '#f2efe8'); im = Image.open(o).convert('RGB'); w = WIDE[n]; k = im.width // 2 - (45 if n == 'light_eater' else 0); W.append((n, im.crop((k - w // 2, 0, k + w // 2, im.height))))
    L = Image.new('RGB', (sum(i.width for _, i in W), 1200), bg or '#f2efe8'); x = 0
    for n, i in W: L.paste(i, (x, 0)); ImageDraw.Draw(L).text((x + i.width // 2, 20), n, fill=(150, 140, 150) if bg else (70, 66, 74), font_size=24, anchor='ma'); x += i.width
    L.save(out)
def flow(FPS=15, Z=400):
    """組み込んだ時の見え方: burned の 0.30 で衣が消え、exposed を1回、recover の 0.80 で戻る"""
    b = bare(); full = f'{HERE}/light_eater/light_eater.bbmodel'; J = [(a, k / FPS) for a, L in (('idle', 1.), ('burned', 1.2), ('exposed', 2.), ('recover', 1.2)) for k in range(round(L * FPS))]; off = lambda a, t: a == 'exposed' or (a == 'burned' and t >= .3) or (a == 'recover' and t < .8); F = {}
    for src, want in ((full, False), (b, True)):
        js = [j for j in J if off(*j) == want]
        for i in range(0, len(js), 40): o = f'{TMP}/fl.png'; shot(src, o, [f'25,8,{a},{t:.4f}' for a, t in js[i:i + 40]], SIZE=Z, FIX='34,62'); im = Image.open(o).convert('RGB'); F.update({j: im.crop((k * Z, 0, k * Z + Z, Z)) for k, j in enumerate(js[i:i + 40])})
    fr = [F[j] for j in J]; [ImageDraw.Draw(x).text((12, 8), a, fill=(70, 66, 74), font_size=22) for x, (a, _) in zip(fr, J)]; pal = Image.new('RGB', (Z * 8, Z)); [pal.paste(fr[len(fr) * k // 8], (Z * k, 0)) for k in range(8)]; pal = pal.quantize(160); q = [x.quantize(palette=pal, dither=0) for x in fr]; q[0].save(f'{HERE}/light_eater/light_eater_shroud_off.gif', save_all=True, append_images=q[1:], duration=70, loop=0)
A = sys.argv[1:] or [*VIEW, *PROP, 'lineup', 'dark', 'bare', 'flow']
for n in A:
    if n in VIEW: y = VIEW[n]; shot(f'{HERE}/{n}/{n}.bbmodel', f'{HERE}/{n}/{n}_preview.png', [f'{y},8,idle,0', f"{-y - 15 if y > 0 else 25},8,idle,0", '0,5,idle,0', '155,10,idle,0'], SIZE=640, **({'FIX': '35,44'} if n == 'light_eater' else {'FIX': '18,27'} if n == 'fallen_chandelier' else {}))
    elif n in PROP: a = 'lit' if n == 'light_stand' else 'idle'; shot(f'{HERE}/{n}/{n}.bbmodel', f'{HERE}/{n}/{n}_preview.png', ['25,15,' + ('light' if a == 'lit' else a) + ',0', f'25,15,{a},0.4', f'25,45,{a},0.8', f'0,0,{a},1.2' if a == 'lit' else f'0,0,{a},0'], SIZE=640, FIX='8,11' if n == 'holy_flame' else '20,25')
    elif n == 'lineup': lineup(HERE + '/lineup.png')
    elif n == 'dark': lineup(HERE + '/lineup_dark.png', '#0b0a10', dark)
    elif n == 'bare': shot(bare(), f'{HERE}/light_eater/light_eater_shroud_off.png', ['22,8,idle,0', '-37,8,idle,0', '155,10,idle,0', '15,8,exposed,0'], SIZE=640, FIX='35,44')
    elif n == 'flow': flow()
