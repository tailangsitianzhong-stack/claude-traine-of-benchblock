"""確認用: 動きを付けたひな形の仮の箱を、本物の武器モデルに差し替える。sword_on_rig(ひな形, 武器の .bbmodel, 出力)。武器の拡大率は3人称の値"""
import base64, io, json, uuid
import numpy as np
from PIL import Image
from movekit import HERE
from bbgen import rot, euler
def put_sword(m, w, b, bone, o, grip, k, u0, name, flip, pre='sw_', add=False):
    """武器 w の部品を、ひな形 m のボーン bone に入れる。o: ボーンの軸, u0: テクスチャを置いた横の位置 (縦は 128)"""
    g = lambda p: [round(float(v), 4) for v in o + (np.array(p, float) - [8, grip, 8]) * k]; ids = []; r = b.width / w['resolution']['width']; at = lambda q: [q[0] * r + u0, q[1] * r + 128, q[2] * r + u0, q[3] * r + 128]
    for e in w['elements']: q = dict(e, uuid=str(uuid.uuid4()), box_uv=False, name=pre + e['name'], origin=g(e.get('origin', [8, 8, 8])), rotation=e.get('rotation', [0, 0, 0]), faces={n: dict(uv=at(f0['uv']), texture=0) for n, f0 in e['faces'].items()}); q['from'], q['to'] = g(e['from']), g(e['to']); m['elements'].append(q); ids.append(q['uuid'])
    node = dict(name=name, uuid=str(uuid.uuid4()), origin=o.tolist(), rotation=euler(rot((-90, 0, 0)) @ rot((0, -90 if flip else 90, 0))), export=True, visibility=True, isOpen=False, children=ids); G = {x['uuid']: x for x in m.get('groups', [])}
    def walk(n):
        if not isinstance(n, dict): return
        if (n.get('name') or G[n['uuid']]['name']) == bone: n['children'] = (n['children'] if add else [c for c in n['children'] if isinstance(c, dict) and (c.get('name') or G.get(c['uuid'], {}).get('name')) == 'staff_flame']) + [node if not G else dict(uuid=node['uuid'], isOpen=False, children=ids)]; return
        [walk(c) for c in n['children']]
    [walk(n) for n in m['outliner']]
    if G: m['groups'].append({a: v for a, v in node.items() if a != 'children'})
def sword_on_rig(rigf, wf, out, grip, fx=None, fxa=None, flip=False, left=None, stages=None, fxbone='weapon'):
    """grip: 武器モデルの中での握りの高さ (モデル座標), fx: 武器に重ねる演出モデル (weapon と同じ座標)。fxa {動き: [演出の動き, 始める秒]} を渡すと演出も動かす (_fp にも付く)。無ければ静止した形。flip: 斬る側が -X の武器 (大鎌) を、斬る側が下になるよう裏返す。left: 左手の weapon_left に持たせる武器 (双剣)。fxbone: 演出を付けるボーン (杖の炎は staff_flame)。stages: 引き具合などで差し替えるモデル (テクスチャは共用)。部品の名前が sw0_ (武器そのもの), sw1_ … になり、撮る時に pick で選ぶ。fxa の値を [[始める秒, 演出の動き, 演出の側の秒, 速さ], ...] にすると、動きをつなげて流せる"""
    m, w = json.load(open(rigf)), json.load(open(wf)); k = w['display']['thirdperson_righthand']['scale'][0]; o = np.array([-6, 13, 0.]); img = lambda t: Image.open(io.BytesIO(base64.b64decode(t['source'].split(',')[1]))).convert('RGBA')
    a, b = img(m['textures'][0]), img(w['textures'][0]); f = m['resolution']['width']; Z = a.width // f; big = Image.new('RGBA', (f * Z, f * Z)); big.paste(a, (0, 0)); big.paste(b.resize((b.width * Z, b.height * Z), 0), (0, 128 * Z)); s = io.BytesIO(); big.save(s, 'PNG')
    m['textures'][0].update(source='data:image/png;base64,' + base64.b64encode(s.getvalue()).decode(), width=f * Z, height=f * Z, uv_width=f, uv_height=f); hide = {e['uuid'] for e in m['elements'] if e['name'].startswith(('weapon_', 'bow_string', 'staff_flame'))}; m['elements'] = [e for e in m['elements'] if e['uuid'] not in hide]
    put_sword(m, w, b, 'weapon', o, grip, k, 0, 'sword_vis', flip, 'sw0_' if stages else 'sw_')
    for i, f1 in enumerate(stages or []): put_sword(m, json.load(open(f1)), b, 'weapon', o, grip, k, 0, f'sword_vis{i + 1}', flip, f'sw{i + 1}_', True)
    if stages:
        for an in m['animations']: an['animators'] = {a1: v for a1, v in an['animators'].items() if v.get('name') != 'bow_string'}      # 弦のボーンは写す物が無い
    if left: w2 = json.load(open(left)); b2 = img(w2['textures'][0]); big.paste(b2.resize((b2.width * Z, b2.height * Z), 0), (128 * Z, 128 * Z)); s = io.BytesIO(); big.save(s, 'PNG'); m['textures'][0]['source'] = 'data:image/png;base64,' + base64.b64encode(s.getvalue()).decode(); put_sword(m, w2, b2, 'weapon_left', o * [-1, 1, 1], grip, k, 128, 'sword_vis_left', flip)
    G = {x['uuid']: x for x in m.get('groups', [])}
    if fx:                                                                                        # 演出のテクスチャは武器の下の空いた所 (0,256) へ。解像度を倍にして収める
        d = json.load(open(fx)); im = img(d['textures'][0]); u, v = d['resolution']['width'], d['resolution']['height']; old = img(m['textures'][0]); T = f * 2; k2 = max(Z, im.width // u); nw = Image.new('RGBA', (T * k2, T * k2)); nw.paste(old.resize((f * k2, f * k2), 0), (0, 0)); nw.paste(im.resize((u * k2, v * k2), 0), (0, f * k2)); s = io.BytesIO(); nw.save(s, 'PNG')
        m['textures'][0].update(source='data:image/png;base64,' + base64.b64encode(s.getvalue()).decode(), width=T * k2, height=T * k2, uv_width=T, uv_height=T); m['resolution'] = dict(width=T, height=T); E = {e['uuid']: e for e in d['elements']}; GG = {g['uuid']: g for g in d.get('groups', [])}
        new = {}
        def seek(n, b): n = {**G.get(n['uuid'], {}), **n}; return n['origin'] if n['name'] == b else next((v for c in n['children'] if isinstance(c, dict) for v in [seek(c, b)] if v), None)
        o = np.array(o if fxbone == 'weapon' else next(v for r in json.load(open(rigf))['outliner'] for v in [seek(r, fxbone)] if v), float)
        def conv(n):
            if not isinstance(n, dict):
                e = E[n]; q = dict(e, uuid=str(uuid.uuid4()), box_uv=False, name='fx_' + e['name'], faces={a: dict(uv=[b0['uv'][0], b0['uv'][1] + f, b0['uv'][2], b0['uv'][3] + f], texture=0) for a, b0 in e['faces'].items()})
                for a in ('from', 'to', 'origin'): q[a] = [round(p + r2, 4) for p, r2 in zip(e.get(a, [0, 0, 0]), o)]
                m['elements'].append(q); return q['uuid']
            h = dict(GG.get(n['uuid'], {}), **n); t = new[n['uuid']] = str(uuid.uuid4()); r = dict(name='fx_' + h['name'], uuid=t, origin=[p + r2 for p, r2 in zip(h['origin'], o)], rotation=h.get('rotation', [0, 0, 0]), export=True, visibility=True, isOpen=False, children=[conv(c) for c in n['children']])
            if G: m['groups'].append({a: b1 for a, b1 in r.items() if a != 'children'}); return dict(uuid=t, isOpen=False, children=r['children'])
            return r
        extra = [conv(n) for n in d['outliner']]
        def put(n):
            if not isinstance(n, dict): return
            if (n.get('name') or G.get(n['uuid'], {}).get('name')) == fxbone: n['children'] += extra; return
            [put(c) for c in n['children']]
        [put(n) for n in m['outliner']]; FA = {x['name']: x for x in d['animations']}
        for an in m['animations']:                                                                # 演出の動きを 1/60 秒ごとに写す
            if not fxa or an['name'].removesuffix('_fp') not in fxa: continue
            seq = fxa.get(an['name'], fxa[an['name'].removesuffix('_fp')]); seq = seq if isinstance(seq[0], list) else [[0, *seq, 1]]; ts = [i / 60 for i in range(round(an['length'] * 60) + 1)]; pick = [max((q for q in seq if q[0] <= t + 1e-6), key=lambda q: q[0]) for t in ts]
            for u0, b0 in FA[seq[0][1]]['animators'].items():
                K = []
                for ch in ('rotation', 'position', 'scale'):
                    KS = {q[1]: sorted((x for x in FA[q[1]]['animators'].get(u0, {}).get('keyframes', []) if x['channel'] == ch), key=lambda x: x['time']) for q in seq}
                    if not any(KS.values()): continue
                    def at(t, q, c):
                        src, ks = FA[q[1]], KS[q[1]]; u = q[2] + (t - q[0]) * q[3]; u = u % src['length'] if src['loop'] == 'loop' else u; return float(np.interp(u, [x['time'] for x in ks], [float(x['data_points'][0][c]) for x in ks])) if ks else float(ch == 'scale')
                    v = [np.array([at(t, q, c) for t, q in zip(ts, pick)]) for c in 'xyz']
                    K += [dict(channel=ch, data_points=[dict(x=str(p), y=str(q), z=str(r2))], uuid=str(uuid.uuid4()), time=t, color=-1, interpolation='linear') for t, p, q, r2 in zip(ts, *(x.round(4) for x in v))]
                an['animators'][new[u0]] = dict(name='fx_' + b0['name'], type='bone', keyframes=K)
    m['meta'].update(model_format='bedrock', box_uv=False); json.dump(m, open(out, 'w'))                       # modded_entity は面ごとの UV を持てないので、回転順が同じ (ZYX) bedrock 形式で見る
