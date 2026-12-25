"""動きの途中で、骨の組 A の部品と骨の組 B の部品がぶつかる時刻を探す。使い方: python3 hitcheck.py モデル.bbmodel 'A の骨,..' 'B の骨,..' [動き,..]   (名前の終わりの * は前方一致。大きさ 0 の部品は見ない)"""
import json, os, sys
import numpy as np
TOP = int(os.environ.get("TOP", 7))                                                                   # いくつまで書き出すか
m, A, B = sys.argv[1:4]; only = sys.argv[4].split(',') if len(sys.argv) > 4 else None; d = json.load(open(m)); E = {e['uuid']: e for e in d['elements']}; G = {g['uuid']: g for g in d.get('groups', [])}
def R(r): x, y, z = np.radians(r); c, s = np.cos, np.sin; return np.array([[c(z), -s(z), 0], [s(z), c(z), 0], [0, 0, 1]]) @ np.array([[c(y), 0, s(y)], [0, 1, 0], [-s(y), 0, c(y)]]) @ np.array([[1, 0, 0], [0, c(x), -s(x)], [0, s(x), c(x)]])
SR, SP = ([1, 1, 1], [1, 1, 1]) if float(d['meta']['format_version']) >= 5 else ([-1, -1, 1], [-1, 1, 1])        # 本体で保存し直すと符号の書き方が変わる
N = []
def walk(n, pa): g = {**G.get(n['uuid'], {}), **n}; N.append((g['name'], n['uuid'], pa, np.array(g.get('origin', [0, 0, 0]), float), np.array(g.get('rotation', [0, 0, 0]), float), [c for c in n['children'] if isinstance(c, str)])); i = len(N) - 1; [walk(c, i) for c in n['children'] if isinstance(c, dict)]
[walk(n, None) for n in d['outliner'] if isinstance(n, dict)]
def match(n, p): return any(n == q or q.endswith('*') and n.startswith(q[:-1]) for q in p.split(','))
def key(ks, ch, t, z):
    k = sorted((k['time'], [float(k['data_points'][0][c]) for c in 'xyz']) for k in ks if k['channel'] == ch); return np.array([np.interp(t, [a for a, _ in k], [v[i] for _, v in k]) for i in range(3)]) if k else np.full(3, z)
def boxes(an, t):
    W, out = [], ([], [])
    for n, u, pa, o, r, ch in N:
        ks = an['animators'].get(u, {}).get('keyframes', []); rr = R(r + key(ks, 'rotation', t, 0.) * SR); p = key(ks, 'position', t, 0.) * SP; s = key(ks, 'scale', t, 1.); M, T = (np.eye(3), np.zeros(3)) if pa is None else W[pa]; T2 = T + M @ (o + p); M2 = M @ rr * s; W.append((M2, T2 - M2 @ o)); f = [k for k, q in enumerate((A, B)) if match(n, q)]
        if not f or np.abs(M2).max() < .05: continue
        for c in ch:
            e = E[c]; a, b = np.array(e['from'], float), np.array(e['to'], float); q = np.array(e.get('origin', [0, 0, 0]), float); er = R(e.get('rotation') or [0, 0, 0]); ctr = q + er @ ((a + b) / 2 - q); X = M2 @ er; L = np.linalg.norm(X, axis=0); out[f[0]].append((e['name'], M2 @ ctr + T2 - M2 @ o, X / L, (b - a) / 2 * L))
    return out
def depth(p, q):
    (_, c, X, h), (_, k, Y, g) = p, q; v = k - c
    if np.linalg.norm(v) > np.linalg.norm(h) + np.linalg.norm(g): return -1
    ax = [*X.T, *Y.T] + [w / np.linalg.norm(w) for i in range(3) for j in range(3) if np.linalg.norm(w := np.cross(X[:, i], Y[:, j])) > 1e-4]; return min(np.abs(X.T @ w) @ h + np.abs(Y.T @ w) @ g - abs(v @ w) for w in ax)
if __name__ == '__main__':
    for an in d['animations']:
        if only and an['name'] not in only: continue
        best = {}
        for t in np.arange(0, an['length'] + .001, .05):
            P, Q = boxes(an, t)
            for p in P:
                for q in Q:
                    v = depth(p, q)
                    if v > .25: best.setdefault((p[0], q[0]), []).append((round(float(v), 1), round(float(t), 2)))
        top = sorted(((max(v), len(v), *k) for k, v in best.items()), reverse=True)[:TOP]; print(an['name'], len(best), top)
