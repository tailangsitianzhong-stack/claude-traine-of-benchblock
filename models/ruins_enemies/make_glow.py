"""苔むした遺跡の6体の発光用画像 (_glow.png) をテクスチャから作る。使い方: python3 make_glow.py
光らせるのは青緑の目・ルーン・宝石と、ゴーレムの目と胸の炉。石・苔・金・布は光らせない。"""
import json, math, os
import numpy as np
from PIL import Image
TOP = os.path.dirname(os.path.abspath(__file__)); MODELS = os.path.dirname(TOP)
NAMES = ['ruin_knight_lord'] + [f'ruin_{n}' for n in ('soldier', 'archer', 'golem', 'acolyte', 'seraph')]

def base(n): return f'{MODELS}/{"" if n == "ruin_knight_lord" else "ruins_enemies/"}{n}/{n}'

def rects(e, k):
    """キューブが使うテクスチャ上の範囲"""
    used = [f['uv'] for f in e['faces'].values() if f['uv'][0] != f['uv'][2]]
    if not used:                                                  # box UV だけのモデル
        w, h, d = (math.ceil(b - a - 1e-6) for a, b in zip(e['from'], e['to'])); u, v = e.get('uv_offset', [0, 0])
        used = [[u + d, v, u + d + 2 * w, v + d], [u, v + d, u + 2 * d + 2 * w, v + d + h]]
    for x0, y0, x1, y1 in used:
        yield slice(round(min(y0, y1) * k), round(max(y0, y1) * k)), slice(round(min(x0, x1) * k), round(max(x0, x1) * k))

for n in NAMES:
    d = json.load(open(base(n) + '.bbmodel')); tex = np.array(Image.open(base(n) + '_texture.png').convert('RGBA'))
    k = tex.shape[1] / d['resolution']['width']; r, g, b, a = (tex[..., i].astype(int) for i in range(4))
    mint = (a > 0) & (g >= 125) & (g - r >= 60) & (b >= r + 30) & (b >= .45 * g)
    pale = (a > 0) & (g >= 150) & (g - r >= 15) & (b >= r)        # ルーンの中の白っぽいハイライト (青緑の隣だけ)
    lit = np.zeros(mint.shape, bool)
    for e in d['elements']:
        for rc in rects(e, k):
            m = mint[rc].copy()
            for _ in range(2):
                p = np.pad(m, 1); m |= pale[rc] & (p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:])
            if n == 'ruin_golem' and e['name'] == 'core_glow': m |= (a[rc] > 0) & (r[rc] >= 150)
            if n == 'ruin_golem' and e['name'].startswith('head'): m |= (a[rc] > 0) & (r[rc] >= 170) & (g[rc] >= 120) & (b[rc] < 130)
            lit[rc] |= m
    out = np.zeros_like(tex); out[lit] = tex[lit]
    Image.fromarray(out).save(base(n) + '_glow.png', optimize=True)
    print(n, tex.shape[1], 'x', tex.shape[0], '光るドット', int(lit.sum()))
