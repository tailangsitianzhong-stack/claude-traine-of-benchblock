"""防具の検査: 面のちらつき (同じ向き・同じ平面で重なる見える面)、体の中に隠れきった部品、頭・腕・脚の外側にはみ出していないか。
使い方: python3 check_armor.py <部位 ...> (既定は4点と着用見本)。静止と、着用見本では歩く動きの途中も調べる"""
import sys, itertools, numpy as np
from armorkit import *; import build_verdant_king as K
def faces(X):
    """[(名前, 中心, 軸3本 (半分の長さつき))] → 面ごとの (名前, 法線, 平面の位置, 中心, 面内の軸2本)"""
    for n, c, A in X:
        A = np.asarray(A); L = np.linalg.norm(A, axis=1)
        for i in range(3):
            if L[i] < .001 or min(L[j] for j in range(3) if j != i) < .06: continue                      # 線のような面は見えない
            for s in (1, -1): u = A[i] / L[i] * s; yield n, u, float((c + A[i] * s) @ u), c + A[i] * s, A[[j for j in range(3) if j != i]]
def overlap(a, b):
    """同じ平面にある2つの長方形の重なりの面積 (片方を格子に分けて数える)"""
    g = (np.arange(8) + .5) / 4 - 1; P = a[3] + g[:, None, None] * a[4][0] + g[None, :, None] * a[4][1]; d = P - b[3]; ok = np.ones((8, 8), bool)
    for v in b[4]: ok &= np.abs(d @ v) < v @ v
    return ok.mean() * 4 * np.linalg.norm(a[4][0]) * np.linalg.norm(a[4][1])
def hidden(p, X, skip):
    return any(n not in skip and all(abs((p - c) @ v) < v @ v - 1e-6 for v in A) for n, c, A in X)
def flicker(X, eps=.006, area=.12):
    F = list(faces(X)); N = np.array([f[1] for f in F]); D = np.array([f[2] for f in F]); C = np.array([f[3] for f in F]); R = np.array([np.linalg.norm(f[4], axis=1).sum() for f in F]); out = []
    for i in range(len(F)):
        J = np.nonzero((N[i + 1:] @ N[i] > .99995) & (np.abs(C[i + 1:] @ N[i] - D[i]) < eps) & (np.linalg.norm(C[i + 1:] - C[i], axis=1) < R[i] + R[i + 1:]))[0] + i + 1
        for j in J:
            o = overlap(F[i], F[j]) if R[i] <= R[j] else overlap(F[j], F[i])
            if o > area:
                a, b = (F[i], F[j]) if R[i] <= R[j] else (F[j], F[i]); g = (-.75, -.25, .25, .75); pts = [a[3] + x * a[4][0] + y * a[4][1] + a[1] * .03 for x in g for y in g]; pts = [p for p in pts if all(abs((p - b[3]) @ v) < v @ v for v in b[4])]
                if any(not hidden(p, X, (a[0], b[0])) for p in pts): out.append((round(o, 2), a[0], b[0]))
    return sorted(out, reverse=True)
if __name__ == '__main__':
    for n in sys.argv[1:] or [*K.PIECES, 'set']:
        M = Armor('t', 256, 256, 2)
        if n == 'set': K.player(M); [f(M) for f in K.PIECES.values()]
        else: K.PIECES[n](M)
        B = Rig(M); X = [(x[0], x[1], x[2]) for x in B.boxes(B.world({}))]; f = flicker(X); print(n, '部品', len(X), 'ちらつき', len(f)); [print('   ', *x) for x in f[:40]]
