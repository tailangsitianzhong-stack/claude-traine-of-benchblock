"""動きの確認用 GIF と一覧画像を作る。使い方: python3 preview_moves.py ひな形.bbmodel 武器.bbmodel 握りの高さ 作業フォルダ 出力フォルダ [設定.json]
設定 (省略すると雷晶の剣): views {f 左の枠, s 中の枠: カメラの上書き} / fov 引き具合 / combos {名前: [動き...]} / keys [[動き, [コマ...]]...] / hits [[動き, コマ]...] / fx 武器に重ねる演出モデル / fx_anims {動き: [演出の動き, 始める秒]} / fx_from {動き: 演出が出る秒} / fx_combos [演出を出し続ける連続技...]
gone {動き: [始め, 終わり]} 武器が手元に無い時間 (投げた後) / over {動き: [{model, anim, start 出す秒, pos 置く所, vel 1秒の移動, flip 左右返し}]} 置くだけの演出を重ねて写す (体に隠れる所は無視)。model を VIS にすると飛んでいる武器そのもの / flip 斬る側が -X の武器
環境変数 BB_PORT2 があれば、演出つきの分をそちらの Blockbench で同時に撮る。
ひな形は右腕が -X なので、Blockbench の画面では左右が逆に見える。画像はゲームでの見え方 (右手が右) に合わせて左右を反転してある。"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
from movekit import HERE; from sword_on_rig import sword_on_rig
rig, wp, grip, W, OUT = sys.argv[1:6]; CF = json.load(open(sys.argv[6])) if len(sys.argv) > 6 else dict(fov=32, combos=dict(dash_combo=['dash_out', 'dash_slash', 'dash_return']), keys=[['idle', [0]], ['slash', [0, 5, 8, 9, 13, 20]], ['dash_out', [4, 9]], ['dash_slash', [5, 6, 9]], ['dash_return', [4, 9]]], hits=[['slash', 9], ['dash_slash', 6]])
FX, FROM, FC = CF.get('fx'), CF.get('fx_from', {}), CF.get('fx_combos', []); sword_on_rig(rig, wp, W + '/vis.bbmodel', float(grip), FX, CF.get('fx_anims'), CF.get('flip', False)); A = {a['name']: a for a in json.load(open(rig))['animations']}; Z = 300; FW = 533; fov = CF['fov']
V = dict(f=dict(pos=[0, 20, -120], look=[0, 14, 0], fov=fov, w=Z, h=Z), s=dict(pos=[-120, 20, CF.get('side', -4)], look=[0, 14, CF.get('side', -6)], fov=fov, w=Z, h=Z), p=dict(pos=[0, 25.9, 0], look=[0, 25.9, -10], fov=70, w=FW, h=Z, only=['right_arm', 'left_arm'], bg='#9db4c8'))
[V[k].update(v) for k, v in CF.get('views', {}).items()]; WW = sum(v['w'] for v in V.values())
N = [n for n in A if not n.endswith('_fp')]; J = []; TS = {n: [round(k / (20 if A[n]['length'] > 1.5 and A[n]['loop'] == 'loop' else 60), 4) for k in range(round(A[n]['length'] * (20 if A[n]['length'] > 1.5 and A[n]['loop'] == 'loop' else 60)) + 1)] for n in N}; JX = []
GONE = CF.get('gone', {}); away = lambda n, t: n in GONE and GONE[n][0] - 1e-6 <= t < GONE[n][1] - 1e-6
def job(n, v, i, t, fx): return dict(V[v], out=f"m{'x' if fx else ''}_{n}_{v}_{i}.png", anim=n + ('_fp' if v == 'p' else ''), time=min(t, A[n]['length'] - 1e-4))
BG = dict(f=dict(bg='#262b36', fov=CF.get('fx_fov', fov)), s=dict(bg='#262b36', fov=CF.get('fx_fov', fov)), p=dict(bg='#5b6f80'))                                                 # 演出つきは暗い背景で
for n in N:
    for v in V:
        for i, t in enumerate(TS[n]):
            if n in FROM: JX.append(dict(job(n, v, i, t, False), **BG[v], **({} if t >= FROM[n] - 1e-6 else dict(hide='fx_'))))
            else: J.append(dict(job(n, v, i, t, False), hide='sw_' if away(n, t) else 'fx_', **(CF['bg'].get(v) and dict(bg=CF['bg'][v]) or {} if 'bg' in CF else {})))
for n in dict.fromkeys(m for c in FC for m in CF['combos'][c] if m not in FROM):
    for v in V: JX += [dict(job(n, v, i, t, True), **BG[v]) for i, t in enumerate(TS[n]) if i % 3 == 0]
R = []; HALF = len(J) // 2 if not JX and 'BB_PORT2' in os.environ else 0                          # 演出つきが無ければ、2つの Blockbench で半分ずつ撮る
for k, (jobs, env) in enumerate((*(((J[:HALF], {}), (J[HALF:], {'BB_PORT': os.environ['BB_PORT2']})) if HALF else ((J, {}),)), (JX, dict(UNLIT='1', **({'BB_PORT': os.environ['BB_PORT2']} if 'BB_PORT2' in os.environ else {}))))):
    if not jobs or os.environ.get('SKIP_SHOTS'): continue
    json.dump(jobs, open(f'{W}/m{k}.json', 'w')); R.append(subprocess.Popen(['node', HERE + '/../../tools/blockbench/cam_shots.cjs', W + '/vis.bbmodel', W, f'{W}/m{k}.json'], env=dict(os.environ, **env)))
    if 'BB_PORT2' not in os.environ: R[-1].wait()
for r in R: assert r.wait() == 0
OV = CF.get('over', {}); by = {}
for n, L in OV.items():                                                                           # 演出を、置く所の分だけカメラをずらして透明の背景で撮る
    for k, e in enumerate(L):
        vis = e['model'] == 'VIS'; a = dict(loop='once', length=e['length']) if vis else {x['name']: x for x in json.load(open(e['model']))['animations']}[e['anim']]
        for v in V:
            for i, t in enumerate(TS[n]):
                u = t - e['start']
                if u < -1e-6 or a['loop'] != 'loop' and u >= a['length'] - 1e-6: continue
                c = V[v]; m = -1 if e.get('flip') else 1; at = [p + q * u for p, q in zip(e['pos'], e.get('vel', [0, 0, 0]))]; at = [p - q for p, q in zip(at, (-6, 13, 0))] if vis else at
                if v != 'p' and np.linalg.norm(np.subtract(c['pos'], at)) < 45: continue
                g = lambda w: [(w[0] - at[0]) * m, w[1] - at[1], w[2] - at[2]]
                by.setdefault(e['model'], []).append(dict(pos=g(c['pos']), look=g(c['look']), fov=c['fov'], w=c['w'], h=c['h'], bg='none', **(dict(only=['sword_vis']) if vis else dict(anim=e['anim'], time=max(0, u) % a['length'] if a['loop'] == 'loop' else min(max(0, u), a['length'] - 1e-4))), out=f'o{k}_{n}_{v}_{i}.png'))
if OV and not os.environ.get('SKIP_SHOTS'):
    for f in os.listdir(W):
        if f[0] == 'o' and f.endswith('.png'): os.remove(f'{W}/{f}')
    for f, L in by.items(): json.dump(L, open(W + '/o.json', 'w')); subprocess.run(['node', HERE + '/../../tools/blockbench/cam_shots.cjs', W + '/vis.bbmodel' if f == 'VIS' else f, W, W + '/o.json'], check=True, env=dict(os.environ, UNLIT='1'))
def shot(n, v, i, x_=''):
    im = Image.open(f'{W}/m{x_}_{n}_{v}_{i}.png').convert('RGB')
    for k, e in enumerate(OV.get(n, [])):
        f = f'{W}/o{k}_{n}_{v}_{i}.png'
        if os.path.exists(f): o = Image.open(f).convert('RGBA'); o = ImageOps.mirror(o) if e.get('flip') else o; im.paste(o, (0, 0), o)
    return ImageOps.mirror(im)
F = ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc', 17)
def frame(n, i, note='', x_=''):
    o = Image.new('RGB', (WW, Z + 28), (30, 33, 42)); x = 0
    for v in 'fsp': o.paste(shot(n, v, i, x_), (x, 28)); x += V[v]['w']
    d = ImageDraw.Draw(o); d.text((8, 4), f'{n}   {TS[n][i]:.2f} 秒   {note}', fill=(240, 236, 220), font=F); c = WW - FW // 2; y = 28 + Z // 2; d.line((c - 7, y, c + 7, y), fill=(20, 20, 20)); d.line((c, y - 7, c, y + 7), fill=(20, 20, 20)); return o
def gif(path, fr):                                                                                # fr: [(画像, 1/100 秒)]
    p = Image.new('RGB', (fr[0][0].width, fr[0][0].height * 6)); [p.paste(fr[len(fr) * k // 6][0], (0, fr[0][0].height * k)) for k in range(6)]; p = p.quantize(200); q = [x.quantize(palette=p, dither=0) for x, _ in fr]; q[0].save(path, save_all=True, append_images=q[1:], duration=[t * 10 for _, t in fr], loop=0); print(os.path.basename(path), len(fr), os.path.getsize(path) // 1024, 'KB')
real = lambda n: [(frame(n, i, '実際の速さ'), 5) for i in range(0, len(TS[n]), 3)]                      # GIF は 1/100 秒刻みなので 0.05 秒ごとに置く
slow = lambda n: [(frame(n, i, '1/5 の速さ'), 8) for i in range(len(TS[n]))]
rest = lambda n, i, t: [(frame(n, i, ''), t)]
gif(f'{OUT}/idle.gif', [(frame('idle', i), 5) for i in range(len(TS['idle']) - 1)])
for n in N[1:]: gif(f'{OUT}/{n}.gif', (rest(n, 0, 40) + real(n) + rest(n, len(TS[n]) - 1, 40)) * 2 + slow(n) + rest(n, len(TS[n]) - 1, 60))
for c, L in CF['combos'].items():
    fx = c in FC; xs = lambda n: 'x' if fx and n not in FROM else ''; fast = sum(([(frame(n, i, '実際の速さ', xs(n)), 5) for i in range(0, len(TS[n]), 3)][:-1] for n in L), []); end = [(fast[0][0] if fx else frame('idle', 0), 50)]
    gif(f'{OUT}/{c}.gif', end + fast + end if fx else (end + fast) * 2 + sum((slow(n)[:-1] for n in L), []) + end)
P = [(n, i) for n, ii in CF['keys'] for i in ii]; H = {tuple(h[:2]): (h[2:] or ['当たる瞬間'])[0] for h in CF['hits']}; w, h = WW, Z + 28; o = Image.new('RGB', (w * 2, h * ((len(P) + 1) // 2)), (30, 33, 42))
for k, (n, i) in enumerate(P): o.paste(frame(n, i, '← ' + H[n, i] if (n, i) in H else ''), (w * (k % 2), h * (k // 2)))
o.save(f'{OUT}/keyframes.png')
