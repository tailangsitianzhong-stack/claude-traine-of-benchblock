"""7つの目が開いた形の確認用モデルを書き出す (上の瞼 65 度、下 45 度。2・4 は潰れた跡)。使い方: OUT=出力フォルダ python3 eyes_test.py [元にする動き]"""
import sys; sys.argv = ['x', '--keep', *sys.argv[1:]]
import build_giant as g, giant_move as Z
from rig import *
def f(M):
    A = Giant(M); base = {}
    if len(sys.argv) > 2: Z.DU.update({b: np.array(M.bones[b]['origin'], float) for b in M.bones if b.startswith('fx_')}); A.mid = Z.mids(M); base = {c.name: c for c in Z.giant_clips(A)}[sys.argv[2]].F[0]
    def fn(t):
        o = {b: (I3, None, ONE * 0.) for b in M.bones if b.startswith(('fx_', 'scar_'))} | {b: v for b, v in base.items()}
        for n in range(1, 8):
            k = 1 if t > .5 else 0; dead = n in (2, 4) and t > 1.2; o[f'lid_{n}_up'] = (rx(65 * k), None, None); o[f'lid_{n}_low'] = (rx(-45 * k), None, None); o[f'scar_{n}'] = (I3, None, ONE * dead)
        return o
    return [bake(A.rig, 'open', 2., False, fn, M.uid)[0]]
g.finish(g.M, f)
