"""演出用モデルを作る共通の道具。原点 (0,0,0) が置く場所の中心"""
import json, math, os
from movekit import *
from bbgen import Model, euler, rnd, mix
H = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
class Fx(Model):
    def __init__(self, name, uv=64, uvh=None): super().__init__(name, uv, 2, uvh=uvh); self.bone('root', None, (0, 0, 0))
    def seg(self, name, p, q, w, paint, alpha=255, parent='root', ext=.3, h=None):
        """p から q への稲妻の一節。専用のボーン (z 軸が進む向き) を作るので、拡大縮小で細くできる"""
        p, q = np.array(p, float), np.array(q, float); L = np.linalg.norm(q - p) + ext * w * 2; c = (p + q) / 2; d = unit(q - p); y = unit(np.cross(d, [1, 0, 0]) if abs(d[0]) < .9 else np.cross(d, [0, 1, 0])); x = np.cross(y, d); R = np.stack([x, y, d], 1)
        self.bone(name, parent, c, euler(R)); h = h or w; self.C(name, 'c_' + name, c - [w / 2, h / 2, L / 2], c + [w / 2, h / 2, L / 2], paint); self.cubes[-1]['alpha'] = alpha
    def finish(self, folder, anim, length, fn, loop=False, tol=.03, more=()):
        """more: 同じモデルに入れる別の動き [(名前, 長さ, 関数, 許す拡大率のずれ[, True なら繰り返し])]"""
        os.makedirs(folder, exist_ok=True); rig = Rig(self); a, self.curves = bake(rig, anim, length, loop, fn, self.uid, tol=(1, .08, tol)); n = self.name; self.save(folder, [a] + [bake(rig, x, l, bool(lp), f2, self.uid, tol=(.6, .06, tl))[0] for x, l, f2, tl, *lp in more]); os.replace(f'{folder}/{n}_texture.png', f'{folder}/{n}.png'); f = f'{folder}/{n}.bbmodel'; d = json.load(open(f)); d['textures'][0]['name'] = n + '.png'; json.dump(d, open(f, 'w'), ensure_ascii=False)
        P = np.array([[c['a'], c['z']] for c in self.cubes]); W = rig.world({}); X = [rig.boxes(W, [b]) for b in self.bones]; v = np.array([[x[1] - np.abs(x[2]).sum(0), x[1] + np.abs(x[2]).sum(0)] for k in X for x in k]); print(n, '部品', len(self.cubes), '範囲', v[:, 0].min(0).round(1), v[:, 1].max(0).round(1)); assert len(self.cubes) <= 40
tr = lambda *k: (lambda f: lambda t: float(f(t)[0]))(track(*[(a, b, 'lin') for a, b in k]))
thin = lambda s: (None, None, np.array([s, s, 1.]))

