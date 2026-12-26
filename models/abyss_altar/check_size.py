"""光 (fx_) 以外が、全部の動きの全コマで 1 ブロック (幅・奥行 ±8、高さ 0〜16) に収まっているか測る"""
import io, contextlib, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import M, Rig, clips
import motion
r = Rig(M)
with contextlib.redirect_stdout(io.StringIO()): motion.make(M, clips(r))
B = [b for b in M.bones if r.kids[b]]
for fx in (False, True):
    for n, (L, cv, c) in motion.ANIMS.items():
        lo, hi = np.full(3, 99.), np.full(3, -99.)
        for i in range(121):
            W = r.world(motion.pose_at(cv, L * i / 120))
            for b in B:
                if b.startswith('fx_') != fx: continue
                p, h = r.fast(W, [b]); e = np.abs(h).sum(1) if h.ndim == 3 else np.abs(h); lo = np.minimum(lo, (p - e).min(0)); hi = np.maximum(hi, (p + e).max(0))
        print('光' if fx else '本体', n, '最小', lo.round(2), '最大', hi.round(2), '' if fx or (lo.min() >= -8.001 and lo[1] >= -.001 and hi.max() <= 16.001 and max(hi[0], hi[2]) <= 8.001) else '★はみ出し')
