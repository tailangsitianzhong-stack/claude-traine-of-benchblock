"""砲身を -20〜75 度に向け、反動で下がった時も台・台座・柱に入らないか"""
import build_cannon as K, numpy as np
from rig import *
M = K.M; T = [c for c in M.cubes if c['bone'] in ('base', 'turret')]; B = [c for c in M.cubes if c['bone'].startswith(('barrel', 'jaw', 'eye', 'lid'))]; g = np.linspace(.04, .96, 9)
for a in (-20, 0, 30, 60, 75):
    for back in (0, 2.8):
        hit = {}
        for c in B:
            p, q = np.array(c['a']), np.array(c['z']); P = p + (q - p) * np.array(np.meshgrid(g, g, g)).reshape(3, -1).T; o = np.array(c['origin']); P = (rot(c['rot']) @ (P - o).T).T + o; P = (rx(a) @ (P + [0, -22, back]).T).T + [0, 22, 0]
            for t in T:
                o = np.array(t['origin']); X = (rot(t['rot']).T @ (P - o).T).T + o; d = np.minimum(X - t['a'], np.array(t['z']) - X).min(1).max()
                if d > .15: hit[c['name'], t['name']] = round(float(d), 1)
        print(a, '度 反動', back, hit or '当たらない')
