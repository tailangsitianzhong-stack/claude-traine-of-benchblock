"""引いたカメラで、技の全体 (飛んでいく物も) を1つの GIF にする。使い方: python3 preview_wide.py ひな形 武器 握りの高さ 作業フォルダ 出力フォルダ 設定.json
設定の wide: {名前: {view: {pos, look, fov}, seq: [[動き, [重ねる演出...] (省略すると over の物), 使う秒数 (省略すると全部)]...], stills: [全体での秒...], fx: [全体での秒で出す演出...], move: [[全体での秒, [x, y, z, 向き (省略で0。+=左)]]...] その時から体を移す所 (瞬間移動)}}。床の線は1マスごと"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
from movekit import HERE; from overlay import jobs_for; from sword_on_rig import sword_on_rig; from bbgen import rot
rig, wp, grip, W, OUT = sys.argv[1:6]; CF = json.load(open(sys.argv[6])); sword_on_rig(rig, wp, W + '/wide.bbmodel', float(grip), CF.get('fx'), CF.get('fx_anims'), CF.get('flip', False), CF.get('left'), CF.get('stages'), CF.get('fx_bone', 'weapon')); STG = json.load(open(CF['stage'])) if 'stage' in CF else {}; A = {a['name']: a for a in json.load(open(rig))['animations']}; F = ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc', 17); w, h = 640, 400; GONE = CF.get('gone', {}); FX = {}; by = {}; S = {}
back = lambda p, sh: (rot((0, -(sh[3] if len(sh) > 3 else 0), 0)).T @ (np.array(p, float) - sh[:3])).tolist()                # 体を動かす代わりにカメラを逆に動かす
def grid(v):
    im = Image.new('RGB', (w, h), (38, 43, 54)); d = ImageDraw.Draw(im); p = np.array(v['pos'], float); f = np.array(v['look']) - p; f /= np.linalg.norm(f); r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); up = np.cross(r, f); k = h / 2 / np.tan(np.radians(v['fov'] / 2))
    def line(a, b):
        P = [np.array(a, float) * (1 - s) + np.array(b, float) * s - p for s in np.linspace(0, 1, 40)]; Q = [(w / 2 + (q @ r) / (q @ f) * k, h / 2 - (q @ up) / (q @ f) * k) if q @ f > 5 else None for q in P]
        for m, n in zip(Q, Q[1:]):
            if m and n: d.line((*m, *n), fill=(58, 65, 80))
    for i in range(-20, 21): line((i * 16, 0, 160), (i * 16, 0, -480)); 
    for i in range(-30, 11): line((-320, 0, i * 16), (320, 0, i * 16))
    return im
for g, c in CF['wide'].items():
    v = dict(c['view'], w=w, h=h); fr = S[g] = []; T0 = 0
    for si, (n, *ov) in enumerate(c['seq']):
        LN = ov[1] if len(ov) > 1 else A[n]['length']; ov = ov[0] if ov else CF.get('over', {}).get(n, []); N = round(LN * 60)
        for i in range(N):
            t = i / 60; ta = t % A[n]['length']; b = f'w_{g}_{si}_{i}'; off = n in GONE and GONE[n][0] - 1e-6 <= t < GONE[n][1] - 1e-6; sh = next((q for s0, q in reversed(c.get('move', [])) if T0 + t >= s0 - 1e-6), [0, 0, 0]); by.setdefault('BODY', []).append(dict(v, pos=back(v['pos'], sh), look=back(v['look'], sh), anim=n, time=ta, bg='none', out=b + '.png', **(dict(pick=f'sw{STG[n][round(ta * 60)]}_') if n in STG else {}), **(dict(hide=['sw_', 'fx_'] if CF.get('fx_all') else 'sw_') if off else dict(hide='fx_') if n not in CF.get('fx_anims', {}) else {}))); L = [b + '.png']
            for k, e in enumerate(ov + c.get('fx', [])):
                a = dict(loop='once', length=99) if e['model'] == 'VIS' else FX.setdefault((e['model'], e['anim']), {x['name']: x for x in json.load(open(e['model']))['animations']}[e['anim']] if (e['model'], e['anim']) not in FX else None); j = jobs_for(e, a, v, t if k < len(ov) else T0 + t, n, 5)
                if j: by.setdefault(e['model'], []).append(dict(j, out=f'{b}_{k}.png')); L.append((f'{b}_{k}.png', e.get('flip')))
            fr.append((T0 + t, n, L))
        T0 += LN
for f in os.listdir(W):
    if f.startswith('w_') and f.endswith('.png'): os.remove(f'{W}/{f}')
def run(items, port):
    for k, (m, L) in enumerate(items): f = f'{W}/w{port}_{k}.json'; json.dump(sorted(L, key=lambda j: j.get('anim', '')), open(f, 'w')); subprocess.run(['node', HERE + '/../../tools/blockbench/cam_shots.cjs', W + '/wide.bbmodel' if m in ('BODY', 'VIS') else m, W, f], check=True, env=dict(os.environ, BB_PORT=port, UNLIT='' if m == 'BODY' else '1'))
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(1 if os.environ.get('BB_PORT', '9333') == os.environ.get('BB_PORT2', '9334') else 2) as ex: [r.result() for r in [ex.submit(run, [x for x in by.items() if x[0] == 'BODY'], os.environ.get('BB_PORT', '9333')), ex.submit(run, [x for x in by.items() if x[0] != 'BODY'], os.environ.get('BB_PORT2', '9334'))]]
for g, fr in S.items():
    base = grid(CF['wide'][g]['view'])
    def pic(x, note):
        im = base.copy()
        for f in x[2]: f, m = f if isinstance(f, tuple) else (f, False); o = Image.open(f'{W}/{f}').convert('RGBA'); o = ImageOps.mirror(o) if m else o; im.paste(o, (0, 0), o)
        im = ImageOps.mirror(im); d = ImageDraw.Draw(im); d.text((8, 5), f'{x[1]}   {x[0]:.2f} 秒   {note}', fill=(240, 236, 220), font=F); return im
    R = [(pic(x, '実際の速さ'), 5) for x in fr[::3]]; R += [(R[-1][0], 45)]; R = R + [(pic(x, '1/4 の速さ'), 10) for x in fr[::2 if len(fr) < 130 else 3]] + [(R[-1][0], 50)] if CF['wide'][g].get('slow', True) else R
    p = Image.new('RGB', (w, h * 6)); [p.paste(R[len(R) * k // 6][0], (0, h * k)) for k in range(6)]; p = p.quantize(200); q = [x.quantize(palette=p, dither=0) for x, _ in R]; q[0].save(f'{OUT}/{g}.gif', save_all=True, append_images=q[1:], duration=[t * 10 for _, t in R], loop=0); st = CF['wide'][g]['stills']; o = Image.new('RGB', (w * 3, h * ((len(st) + 2) // 3)))
    for k, t in enumerate(st): o.paste(pic(min(fr, key=lambda x: abs(x[0] - t)), ''), (w * (k % 3), h * (k // 3)))
    o.save(f'{OUT}/{g}.png'); print(g, len(R), os.path.getsize(f'{OUT}/{g}.gif') // 1024, 'KB')
