"""第2形態の確認: 体のどこがどれだけ床 (y=0) の下へ出るか、顎の高さ、手の届く前の端、腕の足りない分"""
import sys; sys.argv = ['x', '--keep']
import build_giant as g, giant_move as Z
from rig import *
A = Giant(g.M); Z.DU.update({b: np.array(g.M.bones[b]['origin'], float) for b in g.M.bones if b.startswith('fx_')}); A.mid = Z.mids(g.M); bs = [b for b in g.M.bones if not b.startswith(('fx_', 'scar_', 'veil', 'chain')) and A.rig.kids[b]]; hd = [b for b in bs if b in ('head', 'shell_head')]
for c in Z.giant_clips(A, '2'):
    lo = {}; fr = 0; ch = [99, 0]
    for i in range(0, len(c.W), 4):
        if c.name == 'shrink' and i > 60: break
        p, h = A.rig.fast(c.W[i], bs); e = np.abs(h).sum(1); y = p[:, 1] - e[:, 1]; n = np.concatenate([[b] * len(A.rig.kids[b]) for b in bs]); k = int(y.argmin()); b = n[k]
        if y[k] < lo.get(b, (0, 0))[0] - .3: lo[b] = (round(float(y[k]), 1), round(i / 60, 2))
        fr = min(fr, float((p[:, 2] - e[:, 2])[np.array([q.startswith(('right_f', 'left_f')) for q in n])].min())); q, h = A.rig.fast(c.W[i], hd); m = float((q[:, 1] - np.abs(h).sum(1)[:, 1]).min()); ch = min(ch, [round(m, 1), round(i / 60, 2)])
    fi = [b for b in bs if b[-3:-1] in ('f1', 'f2', 'f3', 'f4') or b[-2:] in ('f1', 'f2', 'f3', 'f4')]; F = lambda i, sd: round(float((lambda q: (q[0][:, 1] - np.abs(q[1]).sum(1)[:, 1]).min())(A.rig.fast(c.W[i], [b for b in fi if b.startswith(sd)]))), 1); print('   指先の高さ 始め/終わり', [(F(i, 'right'), F(i, 'left')) for i in (0, -1)])
    print(c.name, '床より下', {b: v for b, v in lo.items() if v[0] < -1.8}, '手の前', round(fr), '顎の最低', ch)
print({k: (round(float(v[0])), v[1]) for k, v in A.short.items()})
