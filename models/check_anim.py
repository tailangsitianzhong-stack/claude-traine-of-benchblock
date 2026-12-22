"""アニメーション全体の検査: めり込み (深さ=分離に必要な最小距離)、地面への沈み、手と柄、刃の向き、動作中の大きさ。
使い方: ruin_knight_lord/ の build スクリプトから CURVES を作ったうえで report() を呼ぶ (python3 check_anim.py)。"""
import contextlib, io, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HERE, 'ruin_knight_lord'), HERE]

if __name__ == '__main__':
    with contextlib.redirect_stdout(io.StringIO()):
        import build_boss as B, animate; animate.build(B.M, B)
    from bbanim import Rig, depth, pose_at
    rig = Rig(B.M); only = sys.argv[1:]
    G = lambda *b: list(b); arms = {n: G(f'{n}_forearm') for n in ('right', 'left')}
    torso = G('body', 'head'); legs = {n: G(f'{n}_leg', f'{n}_shin', f'{n}_foot') for n in ('right', 'left')}
    PAIRS = [('greatsword', torso + ['tabard_front', 'cape_upper', 'cape_lower'] + legs['right'] + legs['left'] + ['right_tasset', 'left_tasset', 'right_arm', 'left_arm', 'right_pauldron', 'left_pauldron'])] + \
            [(f'{n}_forearm', torso + ['cape_upper', 'cape_lower', 'tabard_front', 'right_tasset', 'left_tasset', f'{o}_forearm', f'{o}_arm', f'{o}_pauldron', f'{n}_pauldron'] + legs[n]) for n, o in (('right', 'left'), ('left', 'right'))] + \
            [(f'{n}_pauldron', ['head', 'cape_upper']) for n in ('right', 'left')] + [(k, legs['right'] + legs['left']) for k in ('cape_lower', 'tabard_front')] + [('right_shin', legs['left']), ('left_shin', legs['right']), ('right_foot', ['left_foot'])]
    for name, (length, curves) in animate.CURVES.items():
        if only and name not in only: continue
        N = int(length * 40); worst = {}; low = (9, 0, ''); wid = np.zeros(3); grip = {}; gap = {}; lead = []; prev = None
        for i in range(N + 1):
            t = length * i / N; W = rig.world(pose_at(curves, t)); P = {}
            for b in rig.B:
                if b.startswith('fx_'): continue
                x = rig.boxes(W, [b]); P[b] = ([q[0] for q in x], np.array([q[1] for q in x]).reshape(-1, 3), np.array([q[2] for q in x]).reshape(-1, 3, 3))
            for a, bs in PAIRS:
                for b in bs:
                    d = depth(P[a][1:], P[b][1:])
                    for u, w in zip(*np.where(d > 0)):
                        k = (P[a][0][u], P[b][0][w]); 
                        if d[u, w] > worst.get(k, (0,))[0]: worst[k] = (d[u, w], t)
            for b in ('right_foot', 'left_foot'):
                y = (P[b][1][:, 1] - np.abs(P[b][2][:, :, 1]).sum(1)).min()
                if y < low[0]: low = (y, t, b)
            allc = np.concatenate([p[1] for p in P.values()]); allh = np.abs(np.concatenate([p[2] for p in P.values()])).sum(1); wid = np.maximum(wid, (allc + allh).max(0) - (allc - allh).min(0))
            S, o = W['greatsword']
            for n in ('right', 'left'):
                c = P[f'{n}_forearm'][1][P[f'{n}_forearm'][0].index(f'{n}_fist')]; q = c - o; ln = np.linalg.norm(q - S[:, 1] * (q @ S[:, 1])); gap.setdefault(n, []).append((ln, t)); grip.setdefault(n, []).append((np.degrees(np.arccos(abs(W[f'{n}_forearm'][0][:, 1] @ S[:, 1]))), t))
            tip = o + S @ np.array([0, -51., 0])
            if prev is not None and np.linalg.norm(tip - prev) > 6:
                v = (tip - prev) / np.linalg.norm(tip - prev); lead.append((round(t, 2), int(np.degrees(np.arccos(min(1, abs(v @ S[:, 0])))))))
            prev = tip
        print(f'== {name}  最大の大きさ', np.round(wid / 16, 2), ' 足の最低点 %.2f (t=%.2f)' % low[:2])
        for n in ('right', 'left'): print(f'  {n}: 柄との離れ 最大 %.2f (t=%.2f)' % max(gap[n]), ' 柄と前腕 %.0f〜%.0f度' % (min(grip[n])[0], max(grip[n])[0]))
        if lead: print('  刃と進行方向のずれ', lead)
        for k, v in sorted(worst.items(), key=lambda q: -q[1][0])[:26]:
            if v[0] > .9: print('   %.2f t=%.2f' % v, *k)
