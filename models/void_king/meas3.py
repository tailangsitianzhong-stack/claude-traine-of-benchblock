"""README に書く寸法の実測"""
import json, sys, numpy as np; sys.path.insert(0, '..')
from rig import *
def boxes(m, an=None, t=0.):
    d = json.load(open(f'{m}/{m}.bbmodel')); G = {g['uuid']: g for g in d.get('groups', [])}; E = {e['uuid']: e for e in d['elements']}; out = {}; K = {}
    for a in d.get('animations', []):
        if a['name'] == an:
            for u, b in a['animators'].items():
                for k in b.get('keyframes', []): K.setdefault(u, {}).setdefault(k['channel'], []).append((k['time'], [float(k['data_points'][0][c]) for c in 'xyz']))
    def at(u, ch, z): q = sorted(K.get(u, {}).get(ch, [])); return np.array([np.interp(t, [x[0] for x in q], [x[1][i] for x in q]) for i in range(3)]) if q else np.array(z, float)
    def w(n, R, p, po, s):
        n = {**G.get(n['uuid'], {}), **n}; o = np.array(n['origin'], float); u = n['uuid']; p = p + R @ ((o - po + at(u, 'position', (0, 0, 0)) ) * s); R = R @ rot(np.array(n.get('rotation', [0, 0, 0]), float) + at(u, 'rotation', (0, 0, 0)) * [1, 1, 1]); s = s * at(u, 'scale', (1, 1, 1))
        for c in n['children']:
            if isinstance(c, dict): w(c, R, p, o, s); continue
            e = E[c]; a, z, eo = (np.array(e[k], float) for k in ('from', 'to', 'origin')); P = np.array([[(a, z)[i][0], (a, z)[j][1], (a, z)[k][2]] for i in (0, 1) for j in (0, 1) for k in (0, 1)]); X = (rot(e.get('rotation', [0, 0, 0])) @ (P - eo).T).T + eo - o
            if s.min() > .01 and not n['name'].startswith('fx_'): out[e['name']] = (n['name'], (R @ (X * s).T).T + p)
    [w(r, np.eye(3), np.zeros(3), np.zeros(3), np.ones(3)) for r in d['outliner']]; return out
def ext(b, f=lambda k, n: True): P = np.concatenate([v[1] for k, v in b.items() if f(k, v[0])]); return P.min(0).round(1).tolist(), P.max(0).round(1).tolist()
g = boxes('sealed_gate'); print('門', ext(g)); o = boxes('sealed_gate', 'open', 1.8); print('開いた門', ext(o)); print('右扉', ext(o, lambda k, n: n in ('door_right', 'rim_right'))); print('左扉', ext(o, lambda k, n: n in ('door_left', 'rim_left'))); print('まぐさ', ext(o, lambda k, n: k.startswith(('lin_u', 'hau')))); print('鎖', ext(o, lambda k, n: n.startswith('chain')))
c = boxes('void_cannon'); print('大砲', ext(c)); print('台座', ext(c, lambda k, n: n == 'base')); print('砲口', ext(c, lambda k, n: k.startswith('mz'))); print('爪', ext(c, lambda k, n: n.startswith('jaw'))); print('砲弾', ext(boxes('void_shell')))
k = boxes('void_king'); print('虚王 頭', ext(k, lambda q, n: n in ('head', 'shell_head'))); print('虚王 全体', ext(k, lambda q, n: n != 'blade')); print('体幅', ext(k, lambda q, n: n in ('chest', 'body'))); print('剣', ext(k, lambda q, n: n == 'blade'))
