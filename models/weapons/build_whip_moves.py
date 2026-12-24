"""翠冠の茨鞭の動き (前に打つ・横に薙ぎ払う・乱れ打ち・叩きつけ)。使い方: python3 build_whip_moves.py 出力フォルダ
体の動き (rig_verdant_whip.bbmodel) と、同じ名前・同じ長さの鞭のしなり (verdant_whip_body.bbmodel) を作る。
しなり: 節ごとに「世界の中で向く方向」を時刻の表で決め、手元から先へ時間差 (lag) をつけて伝える。床より下へは行かない。向き el は 90 を超えると後ろ向き。"""
import sys
from movekit import *
from whip_body import body
SRC = Src(HERE + '/verdant_whip_moves/src/rig_player_original.bbmodel'); P = lambda base, **k: dict(base, **k)
M = Free(SRC); ROPE = {}
def F(name, L, keys, **k): M.full(name, L, [(a, dict(D0, **p), *m) for a, p, *m in keys], **k)
def E(name, L, keys, **k): M.eye(name, L, [(a, dict(V0, **p), *m) for a, p, *m in keys], **k)
def R(name, *keys): ROPE[name] = keys
D0 = dict(g=0, sep=4, rho=0, roll=0, ry=0); V0 = dict(g=0, sep=4, rho=0, la=(-34, 40), lh=(15, -19, 8))
exec(open(HERE + '/verdant_whip_moves/src/poses.py').read())
# ---------------- 鞭のしなり
B, NAMES, PIV = body('verdant_whip_body'); RB = Rig(B); TIP = 9.2; LEN = np.append(np.diff(PIV), TIP); MID = (PIV + LEN / 2 - PIV[0]) / (PIV[-1] + TIP - PIV[0]); BASE = rot((-90, 0, 0)); FLOOR, BEND = 2.4, 42
class Rope:
    def __init__(self, name):
        self.name, self.move = name, name.removesuffix('_fp'); K = ROPE.get(name) or ROPE[self.move]; self.tr = []
        for f in MID: self.tr.append(track(*[(t + lag * f, [np.interp(f, [p[0] for p in sh], [p[c] for p in sh]) for c in (1, 2)], *m) for t, lag, sh, *m in K]))
    def points(self, t):
        """握りから先の節の折れ目と、節の向き (世界)"""
        W, o = M.world(self.name, t)['weapon']; X = W @ BASE; p = o + X[:, 1] * PIV[0]; prev = X[:, 1]; pts, D = [p], []
        for f, l in zip(self.tr, LEN):
            d = vec(*f(t)); c = prev @ d
            if c < math.cos(math.radians(BEND)): n = np.cross(prev, d); n = unit(n) if np.linalg.norm(n) > 1e-6 else unit(np.cross(prev, [1, 0, .01])); d = around(n, math.radians(BEND)) @ prev
            if p[1] + d[1] * l < FLOOR:                                                           # 床に触れた節は床に沿わせる
                y = min(.9, max(-.95, (FLOOR - p[1]) / l)); h = np.array([d[0], 0, d[2]]); h = unit(h if np.linalg.norm(h) > 1e-3 else [prev[0], 0, prev[2] - 1e-3]); d = h * math.sqrt(1 - y * y) + [0, y, 0]
            p = p + d * l; pts.append(p); D.append(d); prev = d
        return X, np.array(pts), D
    def pose(self, t):
        X, _, D = self.points(t); o = {}
        for n, d in zip(NAMES, D): r = turn(np.array([0, 1., 0]), X.T @ d); o[n] = (r, None, None); X = X @ r
        return o
from bbanim import around
CUR = {}
def make(folder, tol=2.2):
    A = []
    for n in M.len:
        a, CUR[n] = bake(RB, n, M.len[n], n.removeprefix('swim_').startswith('idle'), Rope(n).pose, B.uid, tol=(tol, .1, .03)); A.append(a)
    B.save(folder, A); os.replace(f'{folder}/verdant_whip_body_texture.png', f'{folder}/verdant_whip_body.png'); os.replace(f'{folder}/verdant_whip_body_glow.png', f'{folder}/verdant_whip_body_glow.png'); f = f'{folder}/verdant_whip_body.bbmodel'; d = json.load(open(f)); d['textures'][0]['name'] = 'verdant_whip_body.png'; json.dump(d, open(f, 'w'), ensure_ascii=False); M.save(folder + '/rig_verdant_whip.bbmodel')
def baked(name, t):
    """焼き込んだキーから鞭の全部品の位置 (世界)"""
    W, o = M.world(name, t)['weapon']; w = RB.world(pose_at(CUR[name], t)); return {k: (W @ m, o + W @ p) for k, (m, p) in w.items()}
if __name__ == '__main__':
    make(sys.argv[1]); print('検査')
    for n in M.len:
        low, bad, rest = (99, 0), {}, 0
        for k in range(round(M.len[n] * 60) + 1):
            t = k / 60; w = baked(n, t); c, h = RB.fast(w, ['whip'] + NAMES); y = (c[:, 1] - np.abs(h[:, :, 1]).sum(1)).min(); low = min(low, (round(float(y), 1), round(t, 2)))
            if n.endswith('_fp'): continue
            c, h = RB.fast(w, NAMES); X = M.world(n, t)
            for b in ('body', 'head', 'right_leg', 'left_leg', 'right_arm', 'left_arm'):
                d = depth(M.rig.fast(X, [b]), (c, h)).max() if b != 'left_arm' else 0; d = max(d, depth(M.rig.fast(X, [b]), RB.fast(w, ['whip'])).max() if b != 'right_arm' else 0)
                if d > max(.4, bad.get(b, (0,))[0]): bad[b] = (round(float(d), 1), round(t, 2))
        print(f'  {n}: 鞭の最低点 {low}  体へのめり込み', bad or 'なし'); (M.screen(n) if n.endswith('_fp') else M.clip(n))
    a = lambda n, t: RB.fast(baked(n, t), NAMES)[0]
    for s in ('', '_fp'): print('  idle とのつながり', s, [round(float(max(np.abs(a(n + s, 0) - a('idle' + s, 0)).max(), np.abs(a(n + s, M.len[n]) - a('idle' + s, 0)).max())), 3) for n in M.len if not n.endswith('_fp')]); M.chain(*[x + s for n in M.len if not n.endswith('_fp') for x in (n, 'idle')])
    for n, ts in HITS.items():
        for t in ts: o = Rope(n).points(t)[1][-1]; print('  照合', n, t, '手', M.world(n, t)['weapon'][1].round(1), '穂先', o.round(1))
