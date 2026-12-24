"""部品ごとに「どこかの角度から何ドット見えるか」を数える (平行投影の奥行き比べ)。体に着せた状態で、立ち・歩き・腕上げの姿も見る。
visible(M, 防具の部品名) -> {部品名: いちばんよく見える角度での見える面積 (ユニット^2)}"""
import numpy as np, math
from armorkit import *
POSES = [{}, dict(right_arm=(-50, 0, 0), left_arm=(50, 0, 0), right_leg=(50, 0, 0), left_leg=(-50, 0, 0)), dict(right_arm=(50, 0, 0), left_arm=(-50, 0, 0), right_leg=(-50, 0, 0), left_leg=(50, 0, 0)), dict(right_arm=(-110, 25, 10), left_arm=(0, 0, -45), head=(0, 45, 0)), dict(left_arm=(-110, -25, -10), right_arm=(0, 0, 45), head=(25, -45, 0))]
VIEWS = [(y, p) for p in (-35, 0, 30, 65) for y in range(0, 360, 30)]
def soft(c): return getattr(c['paint'], 'holes', False)                         # 透ける所があり、後ろを隠しきらない
def idmap(X, holes, yaw, pitch, px=.18, lim=((-20, 20), (-4, 50))):
    a, b = math.radians(yaw), math.radians(pitch); u = np.array([math.cos(a), 0, math.sin(a)]); f = np.array([math.sin(a) * math.cos(b), math.sin(b), -math.cos(a) * math.cos(b)]); v = np.cross(u, f); v *= np.sign(v[1]) or 1; V = np.array([u, v, f])
    nx, ny = int((lim[0][1] - lim[0][0]) / px), int((lim[1][1] - lim[1][0]) / px); Z = np.full((ny, nx), -1e9); I = np.full((ny, nx), -1); C = np.array([0, 23., 0]); own = []
    def hit(k):
        n, c, A = X[k]; c = V @ (c - C) + [0, 23, 0]; A = np.asarray(A) @ V.T; e = np.abs(A[:, :2]).sum(0); i0, i1 = [int(q) for q in np.clip([(c[0] - e[0] - lim[0][0]) / px, (c[0] + e[0] - lim[0][0]) / px + 1], 0, nx)]; j0, j1 = [int(q) for q in np.clip([(c[1] - e[1] - lim[1][0]) / px, (c[1] + e[1] - lim[1][0]) / px + 1], 0, ny)]
        if i1 <= i0 or j1 <= j0: return None
        gx = lim[0][0] + (np.arange(i0, i1) + .5) * px - c[0]; gy = lim[1][0] + (np.arange(j0, j1) + .5) * px - c[1]; t0 = np.full((j1 - j0, i1 - i0), -1e9); t1 = -t0; ok = np.ones_like(t0, bool)
        for r in A:
            L = r @ r; s = (gx[None] * r[0] + gy[:, None] * r[1]) / L; d = r[2] / L
            if abs(d) < 1e-9: ok &= np.abs(s) <= 1; continue
            p, q = (-1 - s) / d, (1 - s) / d; t0 = np.maximum(t0, np.minimum(p, q)); t1 = np.minimum(t1, np.maximum(p, q))
        return (slice(j0, j1), slice(i0, i1)), np.where(ok & (t1 >= t0), t1 + c[2], -1e9)
    for k in range(len(X)):
        if holes[k]: continue
        h = hit(k)
        if h: m = h[1] > Z[h[0]]; Z[h[0]][m] = h[1][m]; I[h[0]][m] = k
    n = np.bincount(I[I >= 0], minlength=len(X)).astype(float)
    for k in np.nonzero(holes)[0]:
        h = hit(k)
        if h: n[k] = (h[1] > Z[h[0]] + 1e-6).sum() * .7
    return n * px * px, I, Z
def visible(M, views=VIEWS, poses=POSES):
    B = Rig(M); cs = [c for n in B.B for c in B.kids[n]]; holes = np.array([soft(c) for c in cs]); best = np.zeros(len(cs)); tot = np.zeros(len(cs))
    for P in poses:
        X = B.boxes(B.world({k: (np.array(r, float), np.zeros(3), np.ones(3)) for k, r in P.items()}))
        for y, p in views: n = idmap(X, holes, y, p)[0]; best = np.maximum(best, n); tot += n
    return {c['name']: (float(a), float(t) / len(views) / len(poses)) for c, a, t in zip(cs, best, tot)}
if __name__ == '__main__':
    """使い方: python3 visible.py <シリーズ>  (hidden.json を作り直す。どの姿・どの角度でも、見える広さがテクスチャの1ドット (0.25) に満たない部品)"""
    import sys, concurrent.futures as F; K, ARGS = pick()
    def one(p):
        K.HIDDEN.clear(); M = Armor('t', 512, 512, 2); K.player(M); s = len(M.cubes); K.PIECES[p](M); v = visible(M); return p, len(M.cubes) - s, sorted(c['name'] for c in M.cubes[s:] if v[c['name']][0] < .25)
    with F.ProcessPoolExecutor(4) as E: R = list(E.map(one, K.PIECES))
    f = f'{HERE}/hidden.json'; D = json.load(open(f)); D[K.name] = {p: h for p, n, h in R if h}; json.dump(D, open(f, 'w'), ensure_ascii=False, indent=0); [print(p, n, '→', n - len(h), h) for p, n, h in R]
