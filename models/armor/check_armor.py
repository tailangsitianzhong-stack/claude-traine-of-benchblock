"""防具の検査: 面のちらつき (同じ向き・同じ平面で重なる見える面)、体の中に隠れきった部品、頭・腕・脚の外側にはみ出していないか。
使い方: python3 check_armor.py <部位 ...> (既定は4点と着用見本)。輪や葉の透明な所は、塗ったテクスチャを見て除く"""
import sys, itertools, numpy as np
from armorkit import *; import build_verdant_king as K
class Skin:
    """面の上の点が塗られているか (透明でないか) を、塗ったテクスチャで調べる"""
    def __init__(self, M): M.pack(); self.M, self.A = M, np.array(M.paint())[..., 3] > 0
    def __call__(self, c, ax, sg, U):
        """c: 部品, ax/sg: 面の向き (部品の x,y,z と符号), U: 部品の中の位置 (n,3) -1..1"""
        if not getattr(c['paint'], 'holes', False): return np.ones(len(U), bool)
        U = np.array(U)
        if c['mirror_of'] is not None:
            if not c.get('same'): U = U * [-1, 1, 1]; sg = -sg if ax == 0 else sg
            c = self.M.cubes[c['mirror_of']]
        w, h, d = self.M.size(c); u, v = c['uv']; x, y, z = ((U + 1) / 2 * [w, h, d]).T; D = self.M.D
        a, b = {(0, 1): (u + d - z, v + d + h - y), (0, -1): (u + d + w + z, v + d + h - y), (2, -1): (u + d + w - x, v + d + h - y), (2, 1): (u + 2 * d + w + x, v + d + h - y), (1, 1): (u + d + w - x, v + d - z), (1, -1): (u + d + 2 * w - x, v + z)}[ax, sg]
        return self.A[np.clip((b * D).astype(int), 0, self.A.shape[0] - 1), np.clip((a * D).astype(int), 0, self.A.shape[1] - 1)]
def faces(X):
    """[(部品, 中心, 軸3本 (半分の長さつき))] → 面ごとの (箱の番号, 法線, 平面の位置, 中心, 面内の軸2本, 面の向き)"""
    for k, (_, c, A) in enumerate(X):
        L = np.linalg.norm(A, axis=1)
        for i in range(3):
            if L[i] < .001 or min(L[j] for j in range(3) if j != i) < .06: continue                      # 線のような面は見えない
            for s in (1, -1): u = A[i] / L[i] * s; yield k, u, float((c + A[i] * s) @ u), c + A[i] * s, A[[j for j in range(3) if j != i]], (i, s)
def inside(X, k, P): return (P - X[k][1]) @ X[k][2].T / (X[k][2] ** 2).sum(1)                        # 部品の中の位置 -1..1
def hidden(P, X, S, skip):
    h = np.zeros(len(P), bool)
    for k in S:
        if k not in skip: h |= (np.abs(inside(X, k, P)) < 1 - 1e-6).all(1)
    return h
def flicker(X, skin, eps=.006, area=.12):
    F = list(faces(X)); N = np.array([f[1] for f in F]); D = np.array([f[2] for f in F]); C = np.array([f[3] for f in F]); R = np.array([np.linalg.norm(f[4], axis=1).sum() for f in F]); out = []
    S = [k for k, x in enumerate(X) if not getattr(x[0]['paint'], 'holes', False)]; m = 32; g = (np.arange(m) + .5) * 2 / m - 1; G = np.stack(np.meshgrid(g, g), -1).reshape(-1, 2)
    for i in range(len(F)):
        J = np.nonzero((N[i + 1:] @ N[i] > .99995) & (np.abs(C[i + 1:] @ N[i] - D[i]) < eps) & (np.linalg.norm(C[i + 1:] - C[i], axis=1) < R[i] + R[i + 1:]))[0] + i + 1
        for j in J:
            a, b = (F[i], F[j]) if R[i] <= R[j] else (F[j], F[i]); P = a[3] + G @ a[4]; ok = (np.abs(inside(X, b[0], P)[:, [q for q in range(3) if q != b[5][0]]]) < 1).all(1); unitarea = 4 * np.linalg.norm(a[4][0]) * np.linalg.norm(a[4][1]) / len(P)
            for f in (a, b): P = P[ok]; ok = skin(X[f[0]][0], *f[5], inside(X, f[0], P)) if len(P) else ok[:0]
            P = P[ok]
            if len(P) * unitarea > area:
                o = (~hidden(P + a[1] * .03, X, S, (a[0], b[0]))).sum() * unitarea
                if o > area / 4: out.append((round(o, 2), X[a[0]][0]['name'], X[b[0]][0]['name']))
    return sorted(out, reverse=True)
if __name__ == '__main__':
    for n in sys.argv[1:] or [*K.PIECES, 'set']:
        M = Armor('t', 256, 256, 2)
        if n == 'set': K.player(M); [f(M) for f in K.PIECES.values()]
        else: K.PIECES[n](M)
        B = Rig(M); cs = [c for b in B.B for c in B.kids[b]]; X = [(c, np.array(x[1]), np.asarray(x[2])) for c, x in zip(cs, B.boxes(B.world({})))]; f = flicker(X, Skin(M)); print(n, '部品', len(X), 'ちらつき', len(f)); [print('   ', *x) for x in f[:40]]
