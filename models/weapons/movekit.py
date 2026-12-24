"""プレイヤー用ひな形 (rig_*.bbmodel) に武器の動きを付ける共通の道具。

座標: 正面 -Z、**ひな形の右腕は -X** (依頼書の決まり。モンスターのモデルとは左右が逆)。向き az: 0=前, +=左 (+X), -=右。el: +=上。
動きは「腕の向き・刃の向き・胴のひねり」を時刻ごとに決め、ボーンの回転を逆算して linear のキーに焼き込む。
"""
import json, math, os, sys, uuid
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + '/..')
from bbgen import rot
from bbanim import Rig, track, bake, turn, unit, depth, pose_at

NS = uuid.UUID('6f1d3c1e-0000-4000-8000-000000000001')
class Src:
    """ひな形を読み、bbanim.Rig が使う形にする"""
    def __init__(self, path):
        self.doc = json.load(open(path)); self.bones, self.cubes = {}, []; E = {e['uuid']: e for e in self.doc['elements']}
        def walk(n, p):
            self.bones[n['name']] = dict(name=n['name'], parent=p, origin=n['origin'], rot=n.get('rotation', [0, 0, 0]), uuid=n['uuid'])
            for c in n['children']:
                if isinstance(c, dict): walk(c, n['name'])
                else: e = E[c]; self.cubes.append(dict(bone=n['name'], name=e['name'], a=e['from'], z=e['to'], inflate=e.get('inflate', 0), origin=e['origin'], rot=e.get('rotation', [0, 0, 0])))
        for n in self.doc['outliner']: walk(n, None)
    def uid(self, s): return self.bones[s[5:]]['uuid'] if s.startswith('bone/') else str(uuid.uuid5(NS, 'moves/' + s))

def vec(az, el): a, e = math.radians(az), math.radians(el); return np.array([math.sin(a) * math.cos(e), math.sin(e), -math.cos(a) * math.cos(e)])
def hold(d, b):
    """腕の向き d (肩→手) と刃の向き b から、腕と武器の世界の回転。逆手: 刃は腕の後ろ側、斬る側 (-Y) は腕と反対"""
    Y = -d; Z = unit(b - (b @ Y) * Y); A = np.stack([np.cross(Y, Z), Y, Z], 1); w = -b; y = -unit(d - (d @ b) * b); return A, np.stack([np.cross(y, w), y, w], 1)

class Moves:
    SHOWN = ('right_arm', 'weapon', 'left_arm')                                                    # 一人称で写る物
    LEAD = ('yaw', 'lean', 'roll', 'hy', 'hp')                                                     # 胴は腕より先に動く
    def __init__(self, src): self.src, self.rig, self.out, self.curves, self.len = src, Rig(src), [], {}, {}
    def _tracks(self, keys, lead):
        n = len(keys); names = keys[0][1].keys()
        return {k: track(*[(max(0, x[0] - (lead if k in self.LEAD and 0 < i < n - 1 else 0)), x[1][k], *x[2:]) for i, x in enumerate(keys)]) for k in names}
    def _bake(self, name, length, loop, fn): a, c = bake(self.rig, name, length, loop, fn, self.src.uid, tol=(.6, .06, .01)); self.out.append(a); self.curves[name] = c; self.len[name] = length
    def body(self, name, length, keys, loop=False, lead=.012, legs=True, jump=None):
        """全身。keys: [(時刻, 姿勢, 印)]。姿勢: pos 胴のずれ, yaw/lean/roll 胴, hy/hp 頭の向き, a 右腕 (az,el), b 刃 (az,el), s 右肩のずれ, l 左腕, lr/ll 脚 (+で前), step 全体のずれ (高さは足が地面に着くよう自動, 値は浮かせる量)。jump(t) -> (全体の位置, 向き): 瞬間移動 (途中の動きを滑らかにしない)"""
        T = self._tracks(keys, lead); B = self.src.bones
        def fn(t):
            v = {k: f(t) for k, f in T.items()}; g = lambda k: float(v[k][0])
            Rb = rot((0, -g('yaw'), 0)) @ rot((-g('lean'), 0, 0)) @ rot((0, 0, g('roll'))); A, W = hold(vec(*v['a']), vec(*v['b'])); L = turn(np.array([0, -1., 0]), Rb.T @ vec(*v['l']))
            o = dict(body=(Rb, v['pos'], None), head=(Rb.T @ rot((0, -g('hy'), 0)) @ rot((-g('hp'), 0, 0)), None, None), right_arm=(Rb.T @ A, v['s'], None), weapon=(A.T @ W, None, None), left_arm=(L, None, None))
            if legs:
                low = max(12 * math.cos(math.radians(q)) + 2 * abs(math.sin(math.radians(q))) for q in (g('lr'), g('ll'))); o['right_leg'] = (rot((g('lr'), 0, 0)), None, None); o['left_leg'] = (rot((g('ll'), 0, 0)), None, None); jp, jr = jump(t) if jump else (0, 0); jR = rot((0, -jr, 0)); o['root'] = (jR if jump else None, jR @ (v['step'] + [0, low - 12, 0]) + jp, None)
            return o
        self._bake(name, length, loop, fn)
    def first(self, name, length, keys, loop=False):
        """一人称。姿勢: h 右手の位置 (カメラからの x, y, 奥行き), a 腕 (az,el), b 刃 (az,el), lh 左手の位置, l 左腕"""
        T = self._tracks(keys, 0); B = self.src.bones; off = {n: np.array(B['weapon']['origin']) - B['right_arm']['origin'] if n == 'right_arm' else np.array([1., -9, 0]) for n in ('right_arm', 'left_arm')}; cam = np.array([0, 25.9, 0])
        def fn(t):
            v = {k: f(t) for k, f in T.items()}; A, W = hold(vec(*v['a']), vec(*v['b'])); L = turn(np.array([0, -1., 0]), vec(*v['l'])); p = lambda h, R, n: cam + h * [1, 1, -1] - R @ off[n] - B[n]['origin']
            return dict(right_arm=(A, p(v['h'], A, 'right_arm'), None), weapon=(A.T @ W, None, None), left_arm=(L, p(v['lh'], L, 'left_arm'), None))
        self._bake(name, length, loop, fn)
    # ---- 両手持ち
    REACH = 2.2                                                                                    # 腕を前へ伸ばす量 (部品は肩より 2 上まであるので、この位なら肩から離れて見えない)
    SEP = 3.8                                                                                      # 右手から左手 (柄頭の側) までの長さ
    @staticmethod
    def aim(b, rho):
        """刃の向き (az, el) と、斬る側の傾き rho (0=下, +90=左へ斬る, -90=右へ斬る) から武器の世界の回転"""
        d, r = vec(*b), math.radians(rho); e = math.cos(r) * vec(b[0], b[1] - 90) + math.sin(r) * vec(b[0] + 90, 0); return d, np.stack([np.cross(-e, -d), -e, -d], 1)
    @staticmethod
    def arm(S, hand, sx, ex=np.array([1., 0, 0])):
        """肩 S から手へ向く腕の回転と、腕の中心線に沿った距離"""
        A = np.eye(3)
        for _ in range(8): v = hand - S - A @ [sx, 0, 0]; Y = -unit(v); X = unit(ex - (ex @ Y) * Y); A = np.stack([X, Y, np.cross(X, Y)], 1)
        return A, float(np.linalg.norm(v))
    def grip(self, h, b):
        """両腕が握りに届くよう、右手の位置 h (胴の座標) を少しだけ動かして解く。足りない分は肩のずれになる"""
        Sr, Sl = np.array([-5., 22, 0]), np.array([5., 22, 0]); lim = lambda d: d - min(9.4 + self.REACH, max(7.6, d))
        def res(x): return np.array([*(x - h) * .3, self.arm(Sr, x, -1)[1] - 9 - self.REACH, 1.3 * lim(self.arm(Sl, x - b * self.SEP, 1)[1])])
        x = np.array(h, float)
        for _ in range(12):
            r = res(x); J = np.stack([(res(x + e) - r) / 1e-3 for e in np.eye(3) * 1e-3], 1); st = np.linalg.solve(J.T @ J + 1e-3 * np.eye(3), -J.T @ r); x = x + st
            if np.abs(st).max() < 1e-5: break
        A, _ = self.arm(Sr, x, -1); hl = x - b * self.SEP; L, dl = self.arm(Sl, hl, 1); c = min(9.4, max(7.4, dl)); p, q = x - Sr - A @ [-1, -9, 0], hl - Sl - L @ [1, -c, 0]; self.gap = max(self.gap, np.linalg.norm(p), np.linalg.norm(q)); return A, p, L, q
    def two(self, name, length, keys, loop=False, lead=.03, legs=True):
        """両手持ちの全身。姿勢: ry 全体の向き, yaw/lean/roll 胴 (世界), h 右手の位置 (胴の座標・目安), b 刃 (az,el), rho 斬る側, ほかは body() と同じ"""
        T = self._tracks(keys, lead); self.gap = 0
        def fn(t):
            v = {k: f(t) for k, f in T.items()}; g = lambda k: float(v[k][0]); R0 = rot((0, -g('ry'), 0)); Rb = rot((0, -g('yaw'), 0)) @ rot((-g('lean'), 0, 0)) @ rot((0, 0, g('roll'))); d, W = self.aim(v['b'], g('rho')); A, p, L, q = self.grip(v['h'], Rb.T @ d)
            o = dict(body=(R0.T @ Rb, v['pos'], None), head=(Rb.T @ rot((0, -g('hy'), 0)) @ rot((-g('hp'), 0, 0)), None, None), right_arm=(A, p, None), weapon=((Rb @ A).T @ W, None, None), left_arm=(L, q, None))
            if legs: low = max(12 * math.cos(math.radians(q)) + 2 * abs(math.sin(math.radians(q))) for q in (g('lr'), g('ll'))); o['right_leg'] = (rot((g('lr'), 0, 0)), None, None); o['left_leg'] = (rot((g('ll'), 0, 0)), None, None); o['root'] = (R0, v['step'] + [0, low - 12, 0], None)
            return o
        self._bake(name, length, loop, fn); print(f'   腕を肩から伸ばした量 最大 {self.gap:.2f}')
    def two_first(self, name, length, keys, loop=False):
        """両手持ちの一人称。姿勢: h 右手 (カメラから x, y, 奥行き), b, rho, ra / la 右腕と左腕の向き (az,el)"""
        T = self._tracks(keys, 0); cam = np.array([0, 25.9, 0])
        def fn(t):
            v = {k: f(t) for k, f in T.items()}; d, W = self.aim(v['b'], float(v['rho'][0])); h = cam + v['h'] * [1, 1, -1]; o = {}
            for n, a, s, p in (('right_arm', 'ra', -1, h), ('left_arm', 'la', 1, h - d * self.SEP)): Y = -vec(*v[a]); X = unit(np.array([1., 0, 0]) - Y[0] * Y); A = np.stack([X, Y, np.cross(X, Y)], 1); o[n] = (A, p - A @ [s, -9, 0] - self.src.bones[n]['origin'], None)
            o['weapon'] = (o['right_arm'][0].T @ W, None, None); return o
        self._bake(name, length, loop, fn)
    def holding(self, name, tip=31.5, drop=0):
        """左手と握りの離れ (焼き込んだキーで測る)、切っ先の最低点。tip: 握りから前へ, drop: 斬る側へ"""
        gap = 0; low = (99, 0)
        for k in range(round(self.len[name] * 120) + 1):
            W = self.world(name, k / 120); R, o = W['weapon']; L, s = W['left_arm']; a, u = s + L @ [1, 0, 0], -L[:, 1]; p = o + R[:, 2] * self.SEP; v = p - a; c = min(9.6, max(7.2, v @ u)); gap = max(gap, np.linalg.norm(v - c * u)); low = min(low, (round(float((o - R[:, 2] * tip - R[:, 1] * drop)[1]), 1), round(k / 120, 2)))
        print(f'  {name}: 左手と握りの離れ 最大 {gap:.2f}  切っ先の最低点 {low}')
    def save(self, path): d = dict(self.src.doc, animations=self.out); json.dump(d, open(path, 'w'), ensure_ascii=False)
    # ---- 検査
    def world(self, name, t): return self.rig.world(pose_at(self.curves[name], t))
    def chain(self, *names):
        """前の動きの終わりと次の動きの始まりの差 (部品の角の最大のずれ)"""
        for a, b in zip(names, names[1:]):
            P = [np.concatenate(self.rig.fast(W, [x for x in self.src.bones if not (a.endswith('_fp') and x in ('body', 'head', 'root') or 'leg' in x)])[:1]) for W in (self.world(a, self.len[a]), self.world(b, 0))]; print(f'  {a} → {b}: ずれ {np.abs(P[0] - P[1]).max():.3f}')
    def clip(self, name, two=False):
        """刃・腕と体のめり込み、足の最低点"""
        bad = {}; low = 9
        for k in range(round(self.len[name] * 60) + 1):
            t = k / 60; W = self.world(name, t); X = {b: self.rig.boxes(W, [b]) for b in self.src.bones}
            for p, qs in (('weapon', ('body', 'head', 'right_leg', 'left_leg') + (() if two else ('left_arm',))), ('right_arm', ('head', 'body') + (() if two else ('left_arm',))), ('left_arm', ('head',))):
                for q in qs:
                    if not X[q]: continue
                    d = depth(*[(np.array([x[1] for x in X[n]]), np.array([x[2] for x in X[n]])) for n in (p, q)]).max()
                    if d > bad.get((p, q), (.3,))[0]: bad[p, q] = (round(float(d), 2), round(t, 3))
            for b in ('right_leg', 'left_leg'):
                for x in X[b]: low = min(low, x[1][1] - np.abs(x[2][:, 1]).sum())
        print(f'  {name}: 足の最低点 {low:.2f}  めり込み', bad or 'なし')
    def screen(self, name, times=None):
        """一人称: 照準 (画面の中央) からの近さと、腕の付け根が画面に写らないか"""
        ty = math.tan(math.radians(35)); tx = ty * 16 / 9; near = (9, 0); seen = 0
        for k in range(round(self.len[name] * 60) + 1):
            W = self.world(name, k / 60)
            for b in self.SHOWN:
                for n, c, h in self.rig.boxes(W, [b]):
                    g = np.array([[i, j, m] for i in np.linspace(-1, 1, 5) for j in np.linspace(-1, 1, 13) for m in np.linspace(-1, 1, 5)]); p = c + g @ h - [0, 25.9, 0]; f = p[:, 2] < -.8; q = np.stack([p[:, 0] / -p[:, 2] / tx, p[:, 1] / -p[:, 2] / ty], 1)
                    if f.any(): r = np.hypot(q[f, 0] * 16 / 9, q[f, 1]).min(); near = min(near, (round(float(r), 2), round(k / 60, 3)))
                    if 'arm' in b: top = f & (g[:, 1] > .99) & (np.abs(q) < 1).all(1); seen += top.any()
        print(f'  {name}: 照準に最も近い所 {near[0]} (画面の半分の高さ=1, t={near[1]})  付け根が写るコマ {seen}')
class Free(Moves):
    """左手を柄に添えたり離したりできる動き (三叉槍・鞭)。g: 左手が柄を握っている割合、sep: 右手から前へどれだけ離れた所を左手が握るか"""
    def hands(self, h, d, v):
        """両手の位置を腕の届く範囲に収める。h: 右手の目安 (胴の座標), d: 穂先の向き (胴の座標)"""
        Sr, Sl = np.array([-5., 22, 0]), np.array([5., 22, 0]); g, sep = float(v['g'][0]), float(v['sep'][0]); out = lambda q, a, b: q - min(b, max(a, q)); left = lambda x: g * (x + d * sep) + (1 - g) * v['lh']
        def res(x): return np.array([*(x - h) * .25, 2 * out(self.arm(Sr, x, -1)[1], 8.3, 11.2), 2 * g * out(self.arm(Sl, left(x), 1)[1], 7.6, 11.4)])
        x = np.array(h, float)
        for _ in range(14):
            r = res(x); J = np.stack([(res(x + e) - r) / 1e-3 for e in np.eye(3) * 1e-3], 1); x = x + np.linalg.solve(J.T @ J + 1e-3 * np.eye(3), -J.T @ r)
        A, _ = self.arm(Sr, x, -1); L, dl = self.arm(Sl, left(x), 1); c = min(9.4, max(7.4, dl)); p, q = x - Sr - A @ [-1, -9, 0], left(x) - Sl - L @ [1, -c, 0]; self.gap = max(self.gap, np.linalg.norm(p), np.linalg.norm(q)); return A, p, L, q
    def full(self, name, length, keys, loop=False, lead=.02, legs=True):
        """全身。pos 胴のずれ, ry 全体の向き, yaw/lean/roll 胴, hy/hp 頭, h 右手, b 穂先の向き (az,el), rho 柄のひねり (0=三つの穂先が縦に並ぶ, 90=横), g/sep/lh 左手, lr/ll 脚, step 全体のずれ"""
        T = self._tracks(keys, lead); self.gap = 0
        def fn(t):
            v = {k: f(t) for k, f in T.items()}; n = lambda k: float(v[k][0]); R0 = rot((0, -n('ry'), 0)); Rb = rot((0, -n('yaw'), 0)) @ rot((-n('lean'), 0, 0)) @ rot((0, 0, n('roll'))); d, W = self.aim(v['b'], n('rho')); A, p, L, q = self.hands(v['h'], Rb.T @ d, v)
            o = dict(body=(R0.T @ Rb, v['pos'], None), head=(Rb.T @ rot((0, -n('hy'), 0)) @ rot((-n('hp'), 0, 0)), None, None), right_arm=(A, p, None), weapon=((Rb @ A).T @ W, None, None), left_arm=(L, q, None))
            if legs: low = max(12 * math.cos(math.radians(a)) + 2 * abs(math.sin(math.radians(a))) for a in (n('lr'), n('ll'))); o['right_leg'] = (rot((n('lr'), 0, 0)), None, None); o['left_leg'] = (rot((n('ll'), 0, 0)), None, None); o['root'] = (R0, v['step'] + [0, low - 12, 0], None)
            return o
        self._bake(name, length, loop, fn); print(f'   腕を肩から伸ばした量 最大 {self.gap:.2f}')
    def eye(self, name, length, keys, loop=False):
        """一人称。h 右手・lh 左手を離した時の位置 (カメラから x, y, 奥行き。右は -x), ra / la 腕の向き"""
        T = self._tracks(keys, 0); cam = np.array([0, 25.9, 0])
        def fn(t):
            v = {k: f(t) for k, f in T.items()}; d, W = self.aim(v['b'], float(v['rho'][0])); g = float(v['g'][0]); at = lambda k: cam + v[k] * [1, 1, -1]; h = at('h'); o = {}
            for n, a, s, p in (('right_arm', 'ra', -1, h), ('left_arm', 'la', 1, g * (h + d * v['sep'][0]) + (1 - g) * at('lh'))): Y = -vec(*v[a]); X = unit(np.array([1., 0, 0]) - Y[0] * Y); A = np.stack([X, Y, np.cross(X, Y)], 1); o[n] = (A, p - A @ [s, -9, 0] - self.src.bones[n]['origin'], None)
            o['weapon'] = (o['right_arm'][0].T @ W, None, None); return o
        self._bake(name, length, loop, fn)
