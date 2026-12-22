"""XYZ 順・左右鏡写しの前提で作られた .bbmodel を、Blockbench (ZYX 順、+X がキャラの右) で同じ見た目になるよう変換する。
使い方: node sample_anim.cjs in.bbmodel s.json && python3 fix_xyz_mirror.py in.bbmodel s.json out.bbmodel
  照合: verify_fix.py
  - 複数の軸で回るキューブとボーンの角度を XYZ 順 -> ZYX 順に直す
  - 複数の軸を使う回転キーは、元の動きをなぞる最小限のキーに焼き直す (1軸だけのキーはそのまま)
  - 全体を x 方向に反転する (テクスチャは mirror_uv で反転)"""
import json, math, sys, uuid
import numpy as np

def R(r, order):
    x, y, z = map(math.radians, r); c, s = math.cos, math.sin
    X = np.array([[1, 0, 0], [0, c(x), -s(x)], [0, s(x), c(x)]]); Y = np.array([[c(y), 0, s(y)], [0, 1, 0], [-s(y), 0, c(y)]]); Z = np.array([[c(z), -s(z), 0], [s(z), c(z), 0], [0, 0, 1]])
    return X @ Y @ Z if order == 'XYZ' else Z @ Y @ X
def zyx(m, prev):
    """行列 -> 直前の角度に最も近い ZYX 角"""
    y = math.asin(max(-1, min(1, -m[2, 0]))); e = [math.degrees(v) for v in (math.atan2(m[2, 1], m[2, 2]), y, math.atan2(m[1, 0], m[0, 0]))]; best = None
    for c in (e, [e[0] + 180, 180 - e[1], e[2] + 180]):
        c = np.array([v + 360 * round((p - v) / 360) for v, p in zip(c, prev)])
        if best is None or np.abs(c - prev).sum() < np.abs(best - prev).sum(): best = c
    return best
def angle(a, b): return math.degrees(math.acos(max(-1, min(1, (np.trace(a.T @ b) - 1) / 2))))
def multi(v): return (np.abs(np.asarray(v)) > 1e-3).any(0).sum() > 1

def convert(d, S, tol=.3):
    B, parent = {}, {}
    def walk(n, p=None):
        if isinstance(n, str): return
        B[n['name']] = n; parent[n['name']] = p; [walk(c, n['name']) for c in n['children']]
    [walk(n) for n in d['outliner']]
    old = {k: np.array(b.get('rotation') or [0, 0, 0], float) for k, b in B.items()}; new = {k: zyx(R(v, 'XYZ'), v) if multi([v]) else v for k, v in old.items()}
    stat = {}
    for a in d['animations']:
        s = S[a['name']]; ts = s['t']; before = after = 0
        for an in a['animators'].values():
            b = an['name']; rk = [k for k in an['keyframes'] if k['channel'] == 'rotation']; before += len(an['keyframes'])
            if not rk: after += len(an['keyframes']); continue
            tot = np.array(s['bones'][b])[:, :3]
            if not multi(tot): after += len(an['keyframes']); continue                    # 1軸だけなら順序は関係ない
            assert all(k['interpolation'] != 'step' for k in rk), (a['name'], b)
            M = [R(v, 'XYZ') for v in tot]; E = []; prev = new[b]
            for m in M: prev = zyx(m, prev); E.append(prev)
            E = np.array(E); keep = {0, len(ts) - 1} | {ts.index(round(k['time'], 4)) for k in rk}; q = sorted(keep); st = list(zip(q, q[1:]))
            while st:
                i, j = st.pop(); w = 0; at = i
                for k in range(i + 1, j):
                    e = angle(R(E[i] + (E[j] - E[i]) * (ts[k] - ts[i]) / (ts[j] - ts[i]), 'ZYX'), M[k])
                    if e > w: w, at = e, k
                if w > tol: keep.add(at); st += [(i, at), (at, j)]
            an['keyframes'] = [k for k in an['keyframes'] if k['channel'] != 'rotation'] + [
                dict(channel='rotation', data_points=[dict(zip('xyz', [round(float(v), 4) + 0. for v in (E[k] - new[b]) * [-1, -1, 1]]))], uuid=str(uuid.uuid5(uuid.NAMESPACE_OID, f"{d['name']}/{a['name']}/{b}/{k}")), time=ts[k], color=-1, interpolation='linear') for k in sorted(keep)]
            after += len(an['keyframes'])
        stat[a['name']] = (before, after)
    # 左右反転。ファイル内の回転 x,y と位置 x は読み込み時に符号が反転するが、反転の掛け方は同じ
    fl = lambda v, s: [round(float(p * q), 4) + 0. for p, q in zip(v, s)]
    for k, b in B.items(): b['rotation'] = fl(new[k], (1, -1, -1)); b['origin'] = fl(b['origin'], (-1, 1, 1))
    for e in d['elements']:
        r = np.array(e.get('rotation') or [0, 0, 0], float); r = zyx(R(r, 'XYZ'), r) if multi([r]) else r
        f, t = e['from'], e['to']; e['from'], e['to'] = [round(-t[0], 4) + 0., *f[1:]], [round(-f[0], 4) + 0., *t[1:]]
        e['origin'] = fl(e['origin'], (-1, 1, 1)); e['rotation'] = fl(r, (1, -1, -1)); e['mirror_uv'] = not e.get('mirror_uv', False)
    for a in d['animations']:
        for an in a['animators'].values():
            for k in an['keyframes']:
                for p in k['data_points']:
                    for ax in dict(rotation='yz', position='x').get(k['channel'], ''): p[ax] = -float(p[ax]) + 0.
    return stat, parent, old

def intended(d0, S, times):
    """元ファイルを XYZ 順で計算し、x を反転したキューブ中心 (照合用)"""
    B, P, K = {}, {}, {}
    def walk(n, p=None):
        B[n['name']] = n; P[n['name']] = p; K[n['name']] = [c for c in n['children'] if isinstance(c, str)]; [walk(c, n['name']) for c in n['children'] if not isinstance(c, str)]
    [walk(n) for n in d0['outliner']]; E = {e['uuid']: e for e in d0['elements']}; out = {}
    for a, s in S.items():
        rows = []
        for t in times(a):
            W = {}; c = {}
            for b, n in B.items():
                q = np.array(s['bones'][b]); v = [np.interp(t, s['t'], q[:, i]) for i in range(6)]; m = R(v[:3], 'XYZ')
                W[b] = (m, np.array(v[3:])) if P[b] is None else (W[P[b]][0] @ m, W[P[b]][1] + W[P[b]][0] @ v[3:])
                for u in K[b]:
                    e = E[u]; o = np.array(e['origin'], float); p = W[b][1] + W[b][0] @ (o - n['origin'] + R(e.get('rotation') or [0, 0, 0], 'XYZ') @ ((np.array(e['from']) + e['to']) / 2 - o)); c[u] = [-p[0], p[1], p[2]]
            rows.append(c)
        out[a] = rows
    return out

if __name__ == '__main__':
    src, smp, dst = sys.argv[1:4]; d = json.load(open(src)); S = json.load(open(smp)); stat, *_ = convert(d, S); json.dump(d, open(dst, 'w'), ensure_ascii=False)
    print(d['name'], 'キー (変換前, 変換後)', stat)
