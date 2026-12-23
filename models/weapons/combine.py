"""確認用: 大剣と炎の刃を1つにまとめたモデルを作る (ゲームでは2つのモデルを重ねて描く)。combine(大剣, 炎, 出力, コマ, 縮尺)"""
import base64, io, json, os
import numpy as np
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__))
def combine(base, flame, out, frame=0, K=.5):
    m = json.load(open(base)); f = json.load(open(flame)) if flame else None; R = 8; D = m['display']; els = []; tex = list(m['textures'])
    ys = 8 + 19.5                                                                                 # 大剣のモデル座標での、まとめたモデルの中心
    def put(e, k, y0, t):                                                                         # p (元のモデル座標) -> 大剣のモデル座標 8 + (p - [8, y0, 8]) / k -> 縮める
        g = lambda p: [8 + (p[0] - 8) / k * K, 8 + ((p[1] - 8) / k + y0 - ys) * K, 8 + (p[2] - 8) / k * K]; e = dict(e, uuid=e['uuid'][:-2] + f'{t:02d}'); e['from'], e['to'], e['origin'] = g(e['from']), g(e['to']), g(e.get('origin', [8, 8, 8])); e['faces'] = {q: dict(v, texture=t) for q, v in e['faces'].items()}; els.append(e)
    for e in m['elements']: put(e, 1, 8, 0)
    if f:
        d, b = f['display']['gui'], D['gui']; k = b['scale'][0] / d['scale'][0]; T = f['resolution']['width']
        off = 35.5                                                                                # 炎のモデルの中心は、大剣のモデル座標で y 35.5
        im = Image.open(flame.replace('.bbmodel', '.png')).crop((0, frame * T, T, frame * T + T)); z = Image.new('RGBA', (T, T)); z.paste(im); s = T // m['resolution']['width']; big = Image.open(base.replace('.bbmodel', '.png')).resize((T, T), 0)
        src = lambda i: (lambda o: (i.save(o, 'PNG'), 'data:image/png;base64,' + base64.b64encode(o.getvalue()).decode())[1])(io.BytesIO())
        for e in els: e['faces'] = {q: dict(v, uv=[x * s for x in v['uv']]) for q, v in e['faces'].items()}
        for e in f['elements']: put(e, k, off, 1)
        t0 = dict(m['textures'][0], source=src(big), width=T, height=T, uv_width=T, uv_height=T); t1 = dict(t0, name='flame.png', id='1', uuid=t0['uuid'][:-2] + '77', source=src(z)); tex = [t0, t1]; m['resolution'] = dict(width=T, height=T)
    from itemgen import rot
    m['display'] = {s: dict(rotation=d['rotation'], scale=[d['scale'][0] / K] * 3, translation=[float(x) for x in np.array(d.get('translation', [0, 0, 0])) + rot(*d['rotation']) @ [0, (ys - 8) * d['scale'][0], 0]]) for s, d in D.items()}
    m['elements'] = els; m['textures'] = tex; m['outliner'] = [e['uuid'] for e in els]; m['groups'] = []; json.dump(m, open(out, 'w'))
