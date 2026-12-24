"""静止時の大きさと、床 (y=0) より下に出ている部品を調べる。使い方: python3 check_rest.py model.bbmodel [除くボーン...]"""
import json, sys, itertools
import numpy as np
from bbgen import rot
d = json.load(open(sys.argv[1])); E = {e['uuid']: e for e in d['elements']}; G = {g['uuid']: g for g in d.get('groups', [])}; P = []; low = []
def walk(n, R, t, po, skip):
    n = {**G.get(n['uuid'], {}), **n}; o = np.array(n['origin']); t = t + R @ (o - po); R = R @ rot(n.get('rotation', [0, 0, 0])); skip = skip or n['name'] in sys.argv[2:]
    for c in n['children']:
        if isinstance(c, dict): walk(c, R, t, o, skip); continue
        e = E[c]; eo = np.array(e['origin']); r = rot(e.get('rotation', [0, 0, 0])); V = [t + R @ (eo - o + r @ (np.array(v) - eo)) for v in itertools.product(*zip(e['from'], e['to']))]
        if min(v[1] for v in V) < -.05: low.append((e['name'], round(float(min(v[1] for v in V)), 2)))
        if not skip: P.extend(V)
walk(d['outliner'][0], np.eye(3), np.zeros(3), np.zeros(3), False); P = np.array(P); print(d['name'], '幅・高さ・奥行 (マス)', ((P.max(0) - P.min(0)) / 16).round(2), '床より下', low)
