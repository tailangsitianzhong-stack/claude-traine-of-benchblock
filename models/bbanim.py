"""姿勢を時間の関数として計算し、.bbmodel のキーフレームに焼き込む共通部品。"""
import math
import numpy as np
from bbgen import rot, euler

def track(*keys):
    """[(時刻, 値, 印)] を滑らかにつなぐ (行き過ぎない3次補間)。印 'hit' は勢いを保って到達し、その場で止まる。"""
    T = np.array([k[0] for k in keys], float); V = np.array([np.atleast_1d(k[1]) for k in keys], float); n = len(keys)
    if n == 1: return lambda t: V[0]
    h = np.diff(T)[:, None]; s = np.diff(V, axis=0) / h; L = np.zeros_like(V); R = np.zeros_like(V)
    for i in range(1, n - 1):
        a, b = s[i - 1], s[i]; w1, w2 = 2 * h[i, 0] + h[i - 1, 0], h[i, 0] + 2 * h[i - 1, 0]
        with np.errstate(all='ignore'): m = np.where(a * b > 0, (w1 + w2) / (w1 / a + w2 / b), 0)
        L[i] = R[i] = m
    for i, k in enumerate(keys):
        if len(k) > 2 and k[2] == 'hit': L[i], R[i] = 1.8 * s[i - 1], 0
        if len(k) > 2 and k[2] == 'lin':
            if i: L[i] = s[i - 1]
            if i < n - 1: R[i] = s[i]
    def f(t):
        t = min(max(t, T[0]), T[-1]); i = min(int(np.searchsorted(T, t, 'right')) - 1, n - 2); H = h[i, 0]; u = (t - T[i]) / H
        return (2*u**3 - 3*u**2 + 1) * V[i] + (u**3 - 2*u**2 + u) * H * R[i] + (3*u**2 - 2*u**3) * V[i+1] + (u**3 - u**2) * H * L[i+1]
    return f

def unit(v): v = np.asarray(v, float); return v / np.linalg.norm(v)
def axis_angle(m):
    a = math.acos(max(-1, min(1, (np.trace(m) - 1) / 2)))
    if a < 1e-6: return np.array([1., 0, 0]), 0.
    if a > math.pi - 1e-3:
        w, v = np.linalg.eigh((m + m.T) / 2); return v[:, -1], a
    return np.array([m[2, 1] - m[1, 2], m[0, 2] - m[2, 0], m[1, 0] - m[0, 1]]) / (2 * math.sin(a)), a
def around(ax, a):
    K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]); return np.eye(3) + math.sin(a) * K + (1 - math.cos(a)) * K @ K
def frac(m, f): ax, a = axis_angle(m); return around(ax, a * f)
def turn(a, b):
    """単位ベクトル a を b へ向ける最小の回転"""
    c = np.cross(a, b); n = np.linalg.norm(c)
    return np.eye(3) if n < 1e-9 else around(c / n, math.atan2(n, float(np.dot(a, b))))
def ik(p, q, l1, l2, pole):
    """2関節の中間点と、届かない分の距離"""
    d = np.asarray(q, float) - p; L = np.linalg.norm(d); u = d / L; short = max(0, L - (l1 + l2) * .9995); L = min(L, (l1 + l2) * .9995)
    a = (l1*l1 - l2*l2 + L*L) / (2 * L); h = math.sqrt(max(0, l1*l1 - a*a)); w = pole - np.dot(pole, u) * u
    return p + u * a + unit(w) * h, short

def near(m, prev):
    """行列に合う ZYX 角のうち、直前の角度に最も近いもの"""
    x, y, z = euler(m); best = None
    for c in ((x, y, z), (x + 180, 180 - y, z + 180)):
        c = np.array([v + 360 * round((p - v) / 360) for v, p in zip(c, prev)])
        if best is None or np.abs(c - prev).sum() < np.abs(best - prev).sum(): best = c
    return best

class Rig:
    def __init__(self, M):
        self.M, self.B = M, M.bones; self.kids = {n: [c for c in M.cubes if c['bone'] == n] for n in M.bones}; self.loc = {}
        for n in M.bones:
            x = self.boxes({n: (np.eye(3), np.zeros(3))}, [n]); self.loc[n] = (np.array([q[1] for q in x]).reshape(-1, 3), np.array([q[2] for q in x]).reshape(-1, 3, 3))
    def world(self, pose):
        """pose: ボーン -> (回転角の加算, 位置の加算, 拡大)。戻り値: ボーン -> (3x3, 原点の位置)"""
        W = {}
        for n, b in self.B.items():
            r, p, s = pose.get(n, (np.zeros(3), np.zeros(3), np.ones(3)))
            m = rot(np.array(b['rot']) + r) * s
            if b['parent'] is None: W[n] = (m, np.array(b['origin']) + p); continue
            pm, po = W[b['parent']]; W[n] = (pm @ m, po + pm @ (np.array(b['origin']) - self.B[b['parent']]['origin'] + p))
        return W
    def fast(self, W, bones):
        """boxes() の名前なし・高速版: (中心, 半軸)"""
        q = [(W[n][1] + self.loc[n][0] @ W[n][0].T, self.loc[n][1] @ W[n][0].T) for n in bones]; return np.concatenate([a for a, _ in q]), np.concatenate([b for _, b in q])
    def boxes(self, W, bones=None):
        """(名前, 中心, 半軸3本 [行]) の一覧"""
        out = []
        for n in bones or self.B:
            m, o = W[n]; bo = np.array(self.B[n]['origin'])
            for c in self.kids[n]:
                a, z = np.array(c['a']) - c['inflate'], np.array(c['z']) + c['inflate']; R = rot(c['rot']); co = np.array(c['origin'])
                out.append((c['name'], o + m @ (co + R @ ((a + z) / 2 - co) - bo), (m @ R @ np.diag((z - a) / 2)).T))
        return out

def depth(A, B):
    """箱の組 (中心, 半軸3本) の重なりの深さ。A: (n,3),(n,3,3)  B: (m,3),(m,3,3) -> (n,m)"""
    (ca, ha), (cb, hb) = A, B; n, m = len(ca), len(cb); D = cb[None] - ca[:, None]
    na = ha / np.linalg.norm(ha, axis=2, keepdims=True); nb = hb / np.linalg.norm(hb, axis=2, keepdims=True)
    ax = np.concatenate([np.broadcast_to(na[:, None], (n, m, 3, 3)), np.broadcast_to(nb[None], (n, m, 3, 3)), np.cross(na[:, None, :, None], nb[None, :, None, :]).reshape(n, m, 9, 3)], 2)
    L = np.linalg.norm(ax, axis=3); ok = L > 1e-4; ax = ax / np.where(ok, L, 1)[..., None]
    r = np.abs(np.einsum('nij,nmkj->nmki', ha, ax)).sum(3) + np.abs(np.einsum('mij,nmkj->nmki', hb, ax)).sum(3)
    return np.where(ok, r - np.abs(np.einsum('nmj,nmkj->nmk', D, ax)), 1e9).min(2)

def smooth_path(cost, cand, jump, loop=False, ends=None):
    """cost[時刻, 候補] の合計と、隣り合う時刻の変化 (jump(i,j)) が最小になる候補の並びを選ぶ"""
    n, m = cost.shape; J = np.array([[jump(a, b) for b in cand] for a in cand]); c = cost.copy()
    if ends is not None:
        for i in (0, n - 1): c[i] = 1e6; c[i, ends] = 0
    best = None
    for s in ([ends] if ends is not None else range(m) if loop else [None]):
        d = c[0].copy()
        if s is not None: d[:] = 1e6; d[s] = c[0, s]
        back = []
        for i in range(1, n): q = d[:, None] + J; k = q.argmin(0); back.append(k); d = q[k, range(m)] + c[i]
        j = s if s is not None else int(d.argmin())
        if best is None or d[j] < best[0]:
            path = [j]
            for k in back[::-1]: path.append(int(k[path[-1]]))
            best = (d[j], path[::-1])
    return best[1]

def pose_at(curves, t):
    P = {}
    for (b, ch), (kt, kv) in curves.items():
        P.setdefault(b, [np.zeros(3), np.zeros(3), np.ones(3)])[ch] = np.array([np.interp(t, kt, kv[:, i]) for i in range(3)])
    return P

def bake(rig, name, length, loop, fn, uid, step=1 / 60, tol=(1.5, .2, .03)):
    """fn(t) -> {ボーン: (ローカル回転行列 or None, 位置 or None, 拡大 or None)} を細かく計算し、誤差が tol 以内に収まる最小限のキーにする"""
    N = int(round(length / step)); ts = [i * length / N for i in range(N + 1)]; raw = [fn(t) for t in ts]; animators = {}; curves = {}
    for b in rig.B:
        for ch in range(3):
            if raw[0].get(b, (None,) * 3)[ch] is None: continue
            rest = np.array(rig.B[b]['rot'], float); vals = []; prev = rest
            for r in raw:
                v = r[b][ch]
                if ch == 0: prev = near(v, prev); v = prev - rest
                vals.append(np.asarray(v, float))
            vals = np.array(vals)
            if ch < 2 and np.abs(vals).max() < 1e-3: continue
            top = max(1e-6, np.ptp(vals, axis=0).max()); lim = tol[ch] * (.6 if b == 'fx_chain' else 6 if b.startswith('fx_') and ch < 2 else 5 if b.startswith('fx_') else 2 if any(q in b for q in ('tasset', 'cape', 'tabard', 'pauldron', 'chain')) else 1) * (1.6 if b.startswith('chain_') else 1.4 if b == 'ball' else 4 if b.startswith('spark') and ch == 2 else 1)     # 演出は粗くてよい
            fast = np.concatenate([[0], np.abs(np.diff(vals, axis=0)).max(1)]) * (.12 if ch < 2 and not any(q in b for q in ('leg', 'shin', 'foot')) else 0)   # 速い瞬間は誤差が見えない
            def err(i, j):
                worst, at = 0, i
                for k in range(i + 1, j):
                    v = vals[i] + (vals[j] - vals[i]) * (k - i) / (j - i)
                    if ch == 2: v, w = v / top, vals[k] / top; e = np.abs(v - w).max(); worst, at = (e, k) if e > worst else (worst, at); continue
                    e = math.degrees(axis_angle(rot(rest + v).T @ rot(rest + vals[k]))[1]) if ch == 0 else np.abs(v - vals[k]).max()
                    e -= min(fast[k], 2 if ch == 0 else .4)
                    if e > worst: worst, at = e, k
                return worst, at
            still = np.abs(vals - vals[0]).max() < (1e-3 if ch == 2 else .02); keep = {0} if still else {0, N}; stack = [] if still else [(0, N)]
            if ch == 2 and not still:                                                     # 出る瞬間・消える瞬間 (止まっている区間の端) には必ずキーを置く
                mv = np.abs(np.diff(vals, axis=0)).max(1) > 1e-6; keep |= {k for k in range(1, N) if mv[k] != mv[k - 1]}; q = sorted(keep); stack = list(zip(q, q[1:]))
            while stack:
                i, j = stack.pop(); e, k = err(i, j)
                if e > lim: keep.add(k); stack += [(i, k), (k, j)]
            keep = sorted(keep); curves[b, ch] = ([ts[k] for k in keep], vals[keep])
            sg = ((-1, -1, 1), (-1, 1, 1), (1, 1, 1))[ch]; cn = ('rotation', 'position', 'scale')[ch]                # format 4.10 は読み込み時に符号が反転する
            a = animators.setdefault(uid('bone/' + b), dict(name=b, type='bone', keyframes=[]))
            for k in keep:
                a['keyframes'].append(dict(channel=cn, data_points=[{q: round(float(v * g), 4) + 0. for q, v, g in zip('xyz', vals[k], sg)}], uuid=uid(f'{name}/{b}/{cn}/{k}'), time=round(ts[k], 4), color=-1, interpolation='linear'))
    n = sum(len(a['keyframes']) for a in animators.values()); print(f'{name}: {length} 秒 キー {n}')
    return dict(uuid=uid('anim/' + name), name=name, loop='loop' if loop else 'once', override=False, length=length, snapping=60, selected=False, anim_time_update='', blend_weight='', start_delay='', loop_delay='', animators=animators), curves
