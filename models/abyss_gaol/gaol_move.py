"""地下牢の敵の動きの共通部品: 姿勢の表から動きを組む、真下へ垂れる鎖、鎖の先の重り、鍵の歯の形の斬撃。距離は等倍 (16px = 1マス) で測る。"""
import os, sys
sys.path[:0] = [os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'forgotten_heavy')]
from heavy_move import *
import heavy_move as _hm
_hm.BIG = 1.; V = lambda *a: np.array(a, float)
HANDS = ('rh', 'lh', 'rp', 'lp')
def poses(K, E, *keys, world_=False, stay=False, **extra):
    """keys: (時刻, {名前: 値}, 印?)。書かれていない名前は前後の値をつなぐ。始めと終わりは静止時の姿勢。axe は (柄の向き, 刃の向き)。world_: 武器の向きを世界基準に。stay: 最後の形で止まる"""
    R, L = K.arm['right'], K.arm['left']; rest = dict(rh=R['hand'], lh=L['hand'], rp=R['pole'], lp=L['pole'], bl=.45); names = {n for k in keys for n in k[1]}; out = {}
    for n in names:
        ks = [(k[0], k[1][n], *k[2:]) for k in keys if n in k[1]]
        if n == 'axe':
            r = K.A.W0[K.w][0] if world_ else K.AX; q = [(t, K.A.aim(K.w, *v) if isinstance(v, tuple) else v, *m) for t, v, *m in ks]; out[n] = QT((0, r), *q, *(() if stay else ((E, r),)))
        else:
            z = rest.get(n, 0); out[n] = P3((0, z), *ks, *(() if stay else ((E, z),))) if n in HANDS else T((0, z), *ks, *(() if stay else ((E, z),)))
    if world_: out['wf'] = one
    if 'bl' not in out: out['bl'] = lambda t: .45
    out.update(extra); return out
def add(kw, **f):
    """できた動きに、細かな揺れなどを足す"""
    for n, g in f.items(): old = kw.get(n, lambda t: 0.); kw[n] = (lambda old, g: lambda t: old(t) + g(t))(old, g)
    return kw
def stepz(a, b, z, side='l', up=2.): return {f'f{side}': None, 'args': (a, b, z, up)}
def jolt(t, h, a=.4, f=75, L=.25): return a * math.sin(f * (t - h)) * bump(h, h + .01, h + .05, h + L, t)
def dangle(K, names, L, loop, a=1., kick=()):
    """垂れる鎖と鍵束: 真下を向き、体の動きに遅れて揺れる。kick: (時刻, 強さ) で大きく跳ねる"""
    A = K.A; names = [n for n in names if n in K.M.bones]; W0 = A.W0; LN = {n: float(W0[n][1][1] - min((A.rig.fast(W0, [n])[0][:, 1] - np.abs(A.rig.fast(W0, [n])[1][:, :, 1]).sum(1)).min(), W0[n][1][1])) for n in names}
    def f(t, o, v):
        e = env(t, L, loop)
        for i, b in enumerate(names):
            k = sum(s * math.exp(-5 * (t - h)) * math.sin(17 * (t - h) + .4 * i) * (1 - ease(L - .15, L, t)) for h, s in kick if t > h); R, _ = near_pose(A, o, A.B[b]['parent']); X = R.T @ rx(7 * a * e * sn(t, L, 1, -.9 + 1.7 * i) + k) @ rz(4 * a * e * sn(t, L, 1 if loop else 2, .8 + 2.3 * i) + .5 * k); o[b] = (X @ A.W0[b][0], None, None); y = near_pose(A, o, b)[1][1]; c = (y + .15) / LN[b]
            if c < 1: o[b] = (R.T @ rx(-math.degrees(math.acos(max(.2, c))) - abs(k) * .3) @ rz(3 * e * sn(t, L, 1, i)) @ A.W0[b][0], None, None)      # 床に着く長さなら後ろへ引きずる
    return f
def bones(**f):
    """骨ごとの追加の回転・位置・大きさ: 名前=関数(t) -> (回転行列 or None, 位置 or None, 大きさ or None)。回転は静止時の向きに掛ける"""
    def g(t, o, v):
        for b, h in f.items(): R, p, s = h(t); o[b] = (None if R is None else g.A.local(b) @ R, p, None if s is None else ONE * s if np.ndim(s) == 0 else np.asarray(s, float))
    return g
def local(K, **f): g = bones(**f); g.A = K.A; return g
def hem(K):
    """しゃがんで裾が床より下へ行く時は、布を縮めて床の上に収める"""
    A = K.A; N = [b for b in K.M.bones if b.startswith(('cloth_', 'tail_', 'cape_2'))]; LN = {}
    for b in N: p, h = A.rig.fast(A.W0, [b]); LN[b] = float(A.W0[b][1][1] - (p[:, 1] - np.abs(h[:, :, 1]).sum(1)).min()) if len(p) else 0
    def f(t, o, v):
        for b in N:
            if LN[b] <= 0 or b not in o: continue
            R, p = near_pose(A, o, b); c = (p[1] - .3) / max(1e-3, LN[b] * max(.3, abs(R[1, 1]))); o[b] = (o[b][0], o[b][1], V(1, min(1., max(.4, c)), 1))
    return f
def stride(E, a, b, c, d, side='l', up=2.2, z=-5): return step(a, b, c, d, side, up, z)
def swept(K, name, E, kw, more, b, p, h, K_, R0, **k):
    """斬撃の光つきの動き"""
    mk = lambda m: K.clip(name, E, more=both(more, m), **kw); return mk(trail(K, mk, b, p, h, K_, R0, **k))
def low(K, name, b, ts):
    """骨 b の部品の一番低い所 (y)"""
    A = K.A; r = []
    for t in ts: p, h = A.rig.fast(A.rig.world(pose_at(ANIMS[name][1], t)), [b]); r.append(round(float((p[:, 1] - np.abs(h[:, :, 1]).sum(1)).min()), 1))
    return r
class Prop:
    """置物・部品の動き: f(t, st) の中で st(骨, 回転行列, 位置, 大きさ) を呼ぶ。回転は静止時の向きの後に掛ける。書かなかった骨は静止、fx_ は大きさ 0。sg=-1 で左右を鏡写しにする"""
    def __init__(self, M, sg=1): self.M, self.A, self.S, self.out = M, Actor(M, base='root'), np.diag([sg, 1., 1.]), []
    def clip(self, name, L, f, loop=False):
        A, S = self.A, self.S
        def g(t, o):
            for b in self.M.bones: o[b] = (A.local(b), np.zeros(3), V(0, 0, 0) if b.startswith('fx_') else None)
            def st(b, R=None, p=(0, 0, 0), s=None): o[b] = (A.local(b) @ (I3 if R is None else S @ R @ S), S @ np.array(p, float), None if s is None else np.asarray(s, float) * np.ones(3))
            f(t, st, o)
        N = int(round(L * 60)); C = {}                                              # 書いた時点の値で計算を済ませる
        for i in range(N + 1): o = {}; g(i * L / N, o); C[i] = o
        self.out.append(Free(A, name, L, loop, lambda t, o: o.update(C[int(round(t / L * N))])))
    def done(self, tol=(1., .1, .02)): return make(self.M, self.out, tol)
