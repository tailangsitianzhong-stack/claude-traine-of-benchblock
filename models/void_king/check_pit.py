"""第1形態の確認: 頭・胸の上・冠が、穴の外で床 (y=118) を突き抜けていないか。顎の高さ、手のひら・指先の高さ"""
import sys, json; K = '--keep'; sys.argv = ['x', K]
import build_giant as g, giant_move as Z, numpy as np
from rig import *
A = Giant(g.M); Z.DU.update({b: np.array(g.M.bones[b]['origin'], float) for b in g.M.bones if b.startswith('fx_')}); H = {n: [b for b in g.M.bones if g.M.bones[b]['parent'] and f(b)] for n, f in dict(head=lambda b: b in ('head', 'shell_head', 'great_eye') or b.startswith('great_lid'), right=lambda b: b == 'right_hand' or b.startswith('right_f') and b[7:8].isdigit(), left=lambda b: b == 'left_hand' or b.startswith('left_f') and b[6:7].isdigit()).items()}
for c in Z.pit(A):
    lo = dict(head=(999, 0), right=(999, 0), left=(999, 0)); thru = []; N = len(c.W) - 1; fr = 1e9
    for i in range(0, N + 1, 2):
        for n in H:
            p, h = A.rig.fast(c.W[i], H[n]); e = np.abs(h).sum(1); y0, y1 = p[:, 1] - e[:, 1], p[:, 1] + e[:, 1]; out = (np.abs(p[:, 0]) > 52) | (p[:, 2] < -20); y = float(y0[out].min()) if out.any() else 999
            if y < lo[n][0]: lo[n] = (round(y, 1), round(i / N * c.L, 2))
            if n == 'head' and (out & (y0 < 117) & (y1 > 118.5)).any(): thru.append(round(i / N * c.L, 2))
            if n != 'head': fr = min(fr, float((p[:, 2] - e[:, 2]).min()))
    y0 = lambda W: float(min((q[:, 1] - np.abs(h).sum(1)[:, 1]).min() for q, h in [A.rig.fast(W, H['head'])]))
    print(c.name, '穴の外での最低 (高さ, 時刻)', lo, '手の前', round(fr), '顎 始/終', round(y0(c.W[0]), 1), round(y0(c.W[-1]), 1), '頭が床を抜ける', (thru[0], thru[-1], len(thru)) if thru else 'なし')
print(A.short)
