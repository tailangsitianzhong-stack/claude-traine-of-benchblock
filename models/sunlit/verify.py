"""陽光の姿が、元の敵の骨・部品の形・動きをそのまま持っているかを調べる。使い方: python3 verify.py 元のフォルダ 陽光のフォルダ 名前..."""
import json, sys
from PIL import Image
import numpy as np
def load(p):
    d = json.load(open(p)); G = {g['uuid']: g for g in d.get('groups', [])}; B = {}
    def w(n, pa):
        g = {**G.get(n['uuid'], {}), **n}; B[g['name']] = (pa, tuple(np.round(g.get('origin', [0, 0, 0]), 3)), tuple(np.round(g.get('rotation', [0, 0, 0]), 3))); [w(c, g['name']) for c in n['children'] if isinstance(c, dict)]
    [w(n, None) for n in d['outliner']]; E = {e['name']: (tuple(np.round(e['from'] + e['to'] + e['origin'] + e.get('rotation', [0, 0, 0]), 3)), e.get('inflate', 0)) for e in d['elements']}
    A = {a['name']: (a['length'], a['loop'], {b['name']: sorted((k['channel'], round(k['time'], 3), *[round(float(k['data_points'][0][q]), 2) for q in 'xyz']) for k in b.get('keyframes', [])) for b in a['animators'].values()}) for a in d['animations']}; return d, B, E, A
for n in sys.argv[3:]:
    a, b = f'{sys.argv[1]}/{n}/{n}', f'{sys.argv[2]}/sunlit_{n}/sunlit_{n}'; (_, B0, E0, A0), (d, B1, E1, A1) = load(a + '.bbmodel'), load(b + '.bbmodel'); r = []
    r += [f'骨 {k}' for k in B0 if B1.get(k) != B0[k]] + [f'部品 {k}' for k in E0 if k not in E1 or E1[k][0] != E0[k][0] or abs(E1[k][1] - E0[k][1]) > .13]
    for k, (L, lp, K) in A0.items():
        L1, l1, K1 = A1[k]; r += [f'動き {k} 長さ'] * ((L, lp) != (L1, l1))
        for c, v in K.items():
            w = K1.get(c, []); r += [f'動き {k}/{c}'] * (len(v) != len(w) or any(x[0] != y[0] or max(abs(p - q) for p, q in zip(x[1:], y[1:])) > .02 for x, y in zip(v, w)))
        r += [f'{k}: {c} が大きさ 0 でない' for c in B1 if c.startswith('fx_') and not any(x[0] == 'scale' for x in K1.get(c, []))]
    im, gl = (Image.open(b + s).size for s in ('_texture.png', '_glow.png')); r += ['glow の大きさ'] * (im != gl)
    print(n, '違い', len(r), r[:6], '| 部品', len(E0), '→', len(E1), '| 足した骨', [k for k in B1 if k not in B0], '| 足した動き', [(k, A1[k][0]) for k in A1 if k not in A0], '| 画像', im, '形式', d['meta']['model_format'], 'キー', sum(len(v) for x in A1.values() for v in x[2].values()))
