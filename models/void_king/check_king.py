"""凝縮体: 焼いた動きで、床より下へ出た部品・当たる瞬間の剣先の届く距離・剣と体の重なりを調べる"""
import sys; PART, OF = (int(v) for v in (sys.argv[1:3] or (0, 1))); sys.argv = ['x', '--keep']   # 引数: 何番目 / いくつに分けるか
import build_king as K, king_move as Z, numpy as np
from king_move import *
M = K.M; A = King(M); A.mid = {b: np.mean([(np.array(c['a']) + c['z']) / 2 for c in M.cubes if c['bone'] == b], 0) - M.bones[b]['origin'] for b in M.bones if b.startswith('shell_') and any(c['bone'] == b for c in M.cubes)}
HIT = dict(emerge=(2.2,), slash=(.4,), delay_slash=(1.45,), combo=(.4, .8, 1.45), dash=(.36, .54), backstab=(.5,), counter_hit=(.2,))
def corners(c, W): R, p = W[c['bone']]; o = np.array(c['origin']); a, z = np.array(c['a']), np.array(c['z']); P = np.array([[(a, z)[i][0], (a, z)[j][1], (a, z)[k][2]] for i in (0, 1) for j in (0, 1) for k in (0, 1)]); return (R @ (rot(c['rot']) @ (P - o).T + (o - M.bones[c['bone']]['origin'])[:, None])).T + p
for c in clips(A)[PART::OF]:
    low = {}; hid = []
    for i in range(0, c.N + 1, 3):
        W = dict(c.W[i]); s = c.F[i]['root'][2]; s = 1. if s is None else float(np.min(s))
        if s < .7: continue
        if c.name == 'death' and i / 60 > .85: W = {b: v for b, v in W.items() if b != 'blade'}
        for q in M.cubes:
            b = q['bone']
            if b.startswith(('fx_', 'veil')) or b not in W: continue
            y = corners(q, W)[:, 1].min()
            if y < low.get(b, (-.35,))[0]: low[b] = (round(float(y), 1), round(i / 60, 2))
        if 'blade' in W:                                                                             # 剣の通り道が頭・胴に入るか
            R, p = W['blade']; L = p + (R @ np.array([[0, 0, -z] for z in np.arange(5, 43, 1.)]).T).T
            for b in ('head', 'chest', 'body', 'left_leg', 'right_leg', 'right_shin', 'left_shin', 'left_forearm'):
                for q in M.cubes:
                    if q['bone'] != b or min(np.subtract(q['z'], q['a'])) < 1.5: continue
                    Rb, pb = W[b]; X = (rot(q['rot']).T @ ((Rb.T @ (L - pb).T).T + M.bones[b]['origin'] - q['origin']).T).T + q['origin']
                    if ((X > np.array(q['a']) + .3) & (X < np.array(q['z']) - .3)).all(1).any(): hid.append((round(i / 60, 2), b)); break
    print(c.name, '床下', dict(sorted(low.items(), key=lambda x: x[1][0])[:4]), '剣が体に', sorted(set(hid))[:8], '剣先', [[round(float(v)) for v in tip(c.at(t))] for t in HIT.get(c.name, ())])
