"""冥魂の姿を元の敵と照らす: 骨の名前・親・位置、動きの名前・長さ・骨の動き、部品数、はみ出し、光る色。使い方: python3 verify.py 元のフォルダ 冥魂のフォルダ [名前...]"""
import json, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from palette import hue
A, B = sys.argv[1:3]; names = sys.argv[3:] or sorted(n[8:] for n in os.listdir(B) if n.startswith('abyssal_'))
def read(f):
    d = json.load(open(f)); G = {g['uuid']: g for g in d.get('groups', [])}; N = {}; U = {}
    def w(n, p): g = {**G.get(n['uuid'], {}), **n}; b = g['name']; N[b] = (p, np.array(g.get('origin', [0, 0, 0]), float), np.array(g.get('rotation') or [0, 0, 0], float)); U[b] = n['uuid']; [w(c, b) for c in n['children'] if isinstance(c, dict)]
    [w(n, None) for n in d['outliner'] if isinstance(n, dict)]; return d, N, U
def track(an, u, ch, T):
    k = sorted((k['time'], [float(k['data_points'][0][c]) for c in 'xyz']) for k in an['animators'].get(u, {}).get('keyframes', []) if k['channel'] == ch); z = 1. if ch == 'scale' else 0.
    return np.array([np.interp(T, [a for a, _ in k], [v[i] for _, v in k]) for i in range(3)]) if k else np.full((3, len(T)), z)
def rm(r, s): x, y, z = np.radians(r * np.array(s)[:, None]); c, n = np.cos, np.sin; o = np.zeros_like(x); return np.array([[c(z) * c(y), c(z) * n(y) * n(x) - n(z) * c(x), c(z) * n(y) * c(x) + n(z) * n(x)], [n(z) * c(y), n(z) * n(y) * n(x) + c(z) * c(x), n(z) * n(y) * c(x) - c(z) * n(x)], [-n(y), c(y) * n(x), c(y) * c(x)]])
sgn = lambda d: (1, 1, 1) if float(d['meta']['format_version']) >= 5 else (-1, -1, 1)                       # 本体で保存し直すと、角度と位置の符号の書き方が変わる
ok = True
for n in names:
    (d, N, U), (e, P, V) = read(f'{A}/{n}/{n}.bbmodel'), read(f'{B}/abyssal_{n}/abyssal_{n}.bbmodel'); bad = [b for b in N if b not in P or P[b][0] != N[b][0] or np.abs(P[b][1] - N[b][1]).max() > .002 or np.abs(P[b][2] - N[b][2]).max() > .02]
    X, Y = ({a['name']: a for a in q['animations']} for q in (d, e)); miss = [k for k in X if k not in Y or abs(X[k]['length'] - Y[k]['length']) > 1e-4 or X[k]['loop'] != Y[k]['loop']]; worst = (0, '')
    for k in X:
        if k in miss: continue
        T = np.arange(0, X[k]['length'] + 1e-6, .05)
        for b in N:
            if b in bad: continue
            for ch in ('rotation', 'position', 'scale'):
                p, q = track(X[k], U[b], ch, T), track(Y[k], V[b], ch, T)
                if ch == 'rotation': r0, r1 = (N[b][2][:, None] + p * np.array(sgn(d))[:, None]), (N[b][2][:, None] + q * np.array(sgn(e))[:, None]); D = np.degrees(np.abs(rm(r0, (1, 1, 1)) - rm(r1, (1, 1, 1))).max((0, 1)))
                else: D = p * np.array([sgn(d)[0], 1, 1])[:, None] - q * np.array([sgn(e)[0], 1, 1])[:, None] if ch == 'position' else p - q
                if ch != 'scale': D = D * (track(X[k], U[b], 'scale', T).max(0) > .02)
                worst = max(worst, (float(np.abs(D).max()), f'{k}/{b}/{ch}'))
    g = np.array(Image.open(f'{B}/abyssal_{n}/abyssal_{n}_glow.png').convert('RGBA')); c = {tuple(int(v) for v in x) for x in g[g[..., 3] > 0][:, :3]}; odd = [x for x in c if hue(x)[1] > .12 and not 240 < hue(x)[0] < 310]; t = json.dumps(e['animations']); mol = any(w in t for w in ('query.', 'math.', 'variable.'))
    ok &= not (bad or miss or mol) and worst[0] < 2
    print(f"{n}: 骨 {'一致' if not bad else bad} / 動き {'一致' if not miss else miss} ずれ {worst[0]:.3f} {worst[1]} / 新しい動き {[(k, Y[k]['length']) for k in Y if k not in X]} / 部品 {len(d['elements'])}→{len(e['elements'])} / 光る色 {len(c)} うち炎でない色 {len(odd)} {odd[:4]} / 画像 {e['resolution']['width']}x{e['resolution']['height']} {len(json.dumps(e)) // 1024}KB")
print('すべて一致' if ok else '要確認')
