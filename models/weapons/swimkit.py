"""泳ぐ姿勢の動き (swim_<名前>) を、立ち姿の動きから作る共通の道具。

ゲームは泳ぐ時に体全体を前へ 90 度倒す (足が後ろ、頭が進む向き、腹が下)。立ち姿の動きをそのまま流すと、武器も一緒に倒れて水底を向く。
ここでは「倒した後の世界で、武器が立ち姿の時と同じ向き・同じ時刻に振られる」ように、胴・腕・武器を解き直す。
キーは**倒す前の座標** (ひな形のまま。頭が +Y) で書く。倒すのはゲーム側なので、動きには 90 度の回転を入れない。

姿勢 (State) は辞書: root 位置, spin 体の軸まわり, turn 左右の向き(+左), pitch 頭上げ, ty/tz/tx 胴のひねり/横曲げ/前曲げ, h 右手 (胴の座標), W 武器の向き (倒す前の世界), g/sep/lh 左手, hz/hx 頭, lr/ll 脚。"""
import math
import numpy as np
from movekit import *
from bbanim import axis_angle, around, frac
Rx, Ry, Rz = (lambda a: rot((a, 0, 0))), (lambda a: rot((0, a, 0))), (lambda a: rot((0, 0, a)))
Q = Rx(90)                                                                                         # 倒した後の世界 → 倒す前の座標。前 (-Z) → 頭の上 (+Y)、下 (-Y) → 前 (-Z)
OFF = np.array([0, -16, 4.8])                                                                      # バニラが倒す時のずらし (1マス足の側へ、0.3マス上へ)
world_of = lambda p: Q.T @ (np.asarray(p, float) + OFF)                                             # 倒す前の座標 → ゲームの世界 (足元が原点)
SR, SL = np.array([-5., 22, 0]), np.array([5., 22, 0]); C = np.array([0, 16., 0])                   # 肩、体のまんなか (向きを変える軸)
A0, D0 = Rx(120), np.array([0, .5, -math.sin(math.radians(60))])
HEAD = 50                                                                                          # 頭を上げて前を見る角度
def ease(a, b, t): u = min(1, max(0, (t - a) / (b - a))) if b > a else float(t >= a); return u * u * (3 - 2 * u)
def slerp(a, b, u): return a @ frac(a.T @ b, u) if 0 < u < 1 else (a if u <= 0 else b)
def armR(S, hand, sx, full=True):
    """腕の向きと、肩から手までの距離。full=False なら距離だけ (速い)"""
    dx, dy, dz = (float(a) for a in hand - S); _, y, z = D0; e = (1., 0., 0.); y, z = float(y), float(z)
    for _ in range(8):
        a, b, c = dx - sx * e[0], dy - sx * e[1], dz - sx * e[2]; n = math.sqrt(a * a + b * b + c * c); u = (a / n, b / n, c / n)
        k = (y * u[2] - z * u[1], z * u[0], -y * u[0]); q = k[0] / (1 + y * u[1] + z * u[2]); w = y * u[1] + z * u[2]; e = (w + k[0] * q, k[2] + k[1] * q, -k[1] + k[2] * q)       # D0 を u へ向ける最小の回転で (1,0,0) を回した物
    return (turn(D0, np.array(u)) @ A0, n) if full else n
LIN = np.linspace(0, 1, 9)[:, None]
def spread(a, b, c, e):
    """線分 ab と ce の最短距離"""
    u = LIN; P, R = a + (b - a) * u, e - c; q = np.clip((P - c) @ R / (R @ R), 0, 1)[:, None]; return float(np.linalg.norm(P - c - R * q, axis=1).min())
def headgap(S, H, hc):
    d = H - S; u = min(1, max(0, float((hc - S) @ d / (d @ d)))); return float(np.linalg.norm(S + d * u - hc))
def mix(a, b, u):
    """2つの姿勢の間 (u=0 で a)。向きは回転として、ほかはそのまま混ぜる"""
    if u <= 0: return a
    if u >= 1: return b
    return {k: slerp(a[k], b[k], u) if k[0] == 'W' else a[k] * (1 - u) + b[k] * u for k in a}
def aimW(az, el, rho): return Moves.aim((az, el), rho)[1]                                             # 世界での刃の向き → 武器の回転 (世界)

class Swim:
    HANDS = {'W': 'weapon'}                                                                         # 姿勢の中の武器の向き → ボーン
    PAIRS = (('weapon', ('body', 'head', 'right_leg', 'left_leg')), ('right_arm', ('head', 'body')), ('left_arm', ('head', 'right_arm', 'body')))      # 重なりを調べる組
    def __init__(self, M, idle, prefix='swim_', K=.62, two=True, reach=(8.3, 11.4), blade=(3, 26), clear=7):
        """idle: 泳ぎながら構える姿勢。h 右手 (肩のまんなかから。世界: x, 上, 前が -), b/rho 武器の向き (世界), g/sep/lh 左手 (世界)"""
        self.M, self.pre, self.K, self.reach, self.two, self.blade, self.clear = M, prefix, K, reach, two, blade, clear; self.names = []; self.S0 = self.state(**idle); self.gap = {}; self.opt = {}
    @staticmethod
    def base(): z = 0.; return dict(root=np.zeros(3), spin=z, turn=z, pitch=z, ty=z, tz=z, tx=z, h=np.zeros(3), W=np.eye(3), g=z, sep=z, lh=np.zeros(3), hz=z, hx=float(HEAD), lr=z, ll=z)
    def state(self, h, b, rho, g=0, sep=0, lh=(8, -4, 6), **k):
        s = self.base(); s.update({a: np.array(v, float) if np.ndim(v) else float(v) for a, v in k.items()}); T = self.torso(s); c = np.array([0, 22., 0]); s.update(h=c + T.T @ Q @ np.array(h, float), lh=c + T.T @ Q @ np.array(lh, float), W=Q @ aimW(*b, rho), g=float(g), sep=float(sep)); return s
    @staticmethod
    def Rroot(s): return Rz(-s['turn']) @ Rx(s['pitch']) @ Ry(-s['spin'])
    @staticmethod
    def Rbody(s): return Rz(-s['tz']) @ Rx(-s['tx']) @ Ry(-s['ty'])
    def torso(self, s): return self.Rroot(s) @ self.Rbody(s)
    # ---- 立ち姿の動きを読む
    def read(self, name, t):
        W = self.M.world(name, t); P = pose_at(self.M.curves[name], t); Ro, po = W['root']; Rb, ob = W['body']; Rw, ow = W['weapon']; L, ol = W['left_arm']; S = ob + Rb @ [0, 10, 0]; hl = ol + L @ [1, -9, 0]; d = -Rw[:, 2]
        yaw = lambda R: math.degrees(math.atan2(-R[0, 2], R[2, 2])); back = unit(Rb[:, 2] * [1, 0, 1]); lean = -math.degrees(math.asin(max(-1, min(1, float(Rb[:, 1] @ back)))))
        k = float((hl - ow) @ d); off = float(np.linalg.norm(hl - ow - d * k)); g = 1 - ease(1.0, 3.2, off) if self.two else 0.; legs = [float(P[b][0][0]) if b in P else 0. for b in ('right_leg', 'left_leg')]
        ry = yaw(Ro); psi = (yaw(Rb) - ry + 180) % 360 - 180; H = W['head'][0]; hy = (yaw(H) - ry + 180) % 360 - 180
        return dict(Ro=Ro, po=po, Rb=Rb, S=S, Rw=Rw, v=ow - S, vl=hl - S, d=d, sep=k, g=g, legs=legs, ry=ry, psi=psi, lean=lean, hy=hy, spin=float(-P['root'][0][1]) if 'root' in P else 0.)
    def across(self, name, t, o):
        """世界の向きを保つ写し方 (ふつうの技)"""
        r = self.read(name, t); s = self.base(); K = self.K; psi, lean = r['psi'], r['lean'] - 14; d = r['d']
        s.update(turn=r['ry'] + .30 * psi, tz=.32 * psi, ty=o.get('twist', .28) * psi, tx=o.get('bend', .5) * lean, pitch=-o.get('dive', .45) * lean, hz=.5 * r['hy'], lr=o.get('legs', .55) * r['legs'][0], ll=o.get('legs', .55) * r['legs'][1])
        s['hx'] = HEAD + o.get('bend', .5) * lean + .4 * o.get('dive', .45) * lean; s['tz'] = float(np.clip(s['tz'], -24, 24)); T = self.torso(s); V = Q @ Ry((1 - K) * psi)
        v, vl = T.T @ V @ r['v'], T.T @ V @ r['vl'];
        over = ease(.45, .9, d[1]) * o.get('rear', 1); s['pitch'] += 20 * over; s['hx'] -= 14 * over; T = self.torso(s); v, vl = T.T @ V @ r['v'], T.T @ V @ r['vl']      # 振りかぶりは、上体ごと起こす
        front = ease(2, 7, v[1]); v[2] = v[2] * (1 - front) + min(v[2], -4.2) * front                    # 頭の前へ出した手は、顔より下を通す
        ex = float(math.degrees(math.atan2(d[1], -d[2]))); up = ease(.55, .9, d[1]) * max(0, (ex if ex > -90 else ex + 360) - o.get('cap', 62)) * .7; Rw = Rx(-up) @ r['Rw']
        s.update(h=np.array([0, 22., 0]) + v, lh=np.array([0, 22., 0]) + vl, W=Q @ Rw, g=r['g'], sep=r['sep'])
        p = r['po'].copy(); p[1] = max(0, p[1]) * o.get('rise', .6); p[2] *= o.get('lunge', 1.3); s['root'] = Q @ p; return s
    def along(self, name, t):
        """体の座標を保つ写し方 (体の軸まわりに回る技。きりもみになる)"""
        r = self.read(name, t); s = self.base(); s.update(spin=r['spin'], ty=r['psi'], tx=.4 * (r['lean'] - 10), lr=.55 * r['legs'][0], ll=.55 * r['legs'][1]); T = self.torso(s)
        s.update(h=np.array([0, 22., 0]) + T.T @ Ry(0) @ r['v'], lh=np.array([0, 22., 0]) + T.T @ r['vl'], W=r['Rw'], g=r['g'], sep=r['sep']); return s
    # ---- 解いて焼き込む
    def solve(self, s):
        T = self.torso(s); d = T.T @ -s['W'][:, 2]; g, sep = s['g'], s['sep']; left = lambda x: g * (x + d * sep) + (1 - g) * s['lh']; lo, hi = self.reach; out = lambda q, a, b: q - min(b, max(a, q))
        HR = self.Rbody(s).T @ Rz(-s['hz'] - .5 * s['tz']) @ Rx(s['hx']); hc = np.array([0, 24., 0]) + HR @ [0, 4, 0]
        def res(x):
            l = left(x); return np.array([*(x - s['h']) * .25, 2 * out(armR(SR, x, -1, False), lo, hi), 2 * g * out(armR(SL, l, 1, False), 7.4, 11.6), .9 * max(0, 6.6 - headgap(SR, x, hc)), .9 * g * max(0, 6.6 - headgap(SL, l, hc)), 1.2 * max(0, self.clear - headgap(x + d * self.blade[0], x + d * self.blade[1], hc)), .8 * g * max(0, 4.4 - spread(SR + (x - SR) * .3, SR + (x - SR) * .8, SL + (l - SL) * .3, SL + (l - SL) * .8))])
        x = np.array(s['h'], float)
        for _ in range(16):
            r = res(x); J = np.stack([(res(x + e) - r) / 1e-3 for e in np.eye(3) * 1e-3], 1); st = np.linalg.solve(J.T @ J + 2e-3 * np.eye(3), -J.T @ r); m = float(np.linalg.norm(st)); x = x + st * min(1, 2.5 / max(1e-6, m))
            if m < 1e-3: break
        l = left(x); A, _ = armR(SR, x, -1); L, dl = armR(SL, l, 1); c = min(9.4, max(7.4, dl)); p = x - SR - A @ [-1, -9, 0]; q = (l - SL - L @ [1, -c, 0]) * g; return T, A, p, L, q, HR
    def pose(self, s, legs=True):
        T, A, p, L, q, HR = self.solve(s); R = self.Rroot(s); o = dict(root=(R, C - R @ C + s['root'], None), body=(self.Rbody(s), np.zeros(3), None), head=(HR, None, None), right_arm=(A, p, None), weapon=((T @ A).T @ s['W'], None, None), left_arm=(L, q, None)); self.now = max(self.now, np.linalg.norm(p), np.linalg.norm(q))
        if legs: o['right_leg'] = (Rx(s['lr']), None, None); o['left_leg'] = (Rx(s['ll']), None, None)
        return o
    def bake(self, name, L, loop, fn, legs=True):
        self.now = 0; n = self.pre + name; self.fn = fn; self.M._bake(n, L, loop, lambda t: self.pose(fn(t), legs)); self.names.append(n); self.gap[n] = round(float(self.now), 2)
    def idle(self, sway):
        """sway(phase) -> 足す量。phase は 0〜1 周"""
        L = self.M.len['idle']; 
        def fn(t):
            s = dict(self.S0); e = sway(t / L)
            for k, v in e.items(): s[k] = s[k] + v if k[0] != 'W' else v @ s[k]
            return s
        self.bake('idle', L, True, fn, legs=False)
    def move(self, name, tin=0, tout=0, along=None, extra=None, kick=0, hold=0, **o):
        """tin: 構えから技の姿勢へ移る秒数 (0 = 前の技から続く), tout: 構えへ戻る秒数, along(t): きりもみの割合, extra(t, 姿勢): 仕上げの足し算, kick: 繰り返しの動きでのばた足の回数, hold: 構えのまま待つ秒数"""
        L = self.M.len[name]; loop = next(a['loop'] == 'loop' for a in self.M.out if a['name'] == name); self.opt[name] = o
        def raw(t):
            m = along(t) if along else 0; s = self.across(name, t, o) if m < 1 else None
            if m > 0: q = self.along(name, t); s = q if m >= 1 else mix(dict(s, spin=s['spin'] + 360 * round(q['spin'] / 360)), q, m)
            if kick: a = 14 * math.sin(2 * math.pi * kick * t / L); s = dict(s, lr=s['lr'] + a, ll=s['ll'] - a)
            if extra: s = dict(s); extra(t, s)
            return s
        ways = {w: {} for w in self.HANDS}                                                                                   # 構えから技への武器の回し方。時刻ごとに最短の道を選ぶと途中で裏返るので、技の側から順にたどって同じ向きに回す
        for W, way in ways.items():
            for a, b in ((tin, 0),) * bool(tin) + ((L - tout, L),) * bool(tout):
                prev = None
                for k in range(121):
                    t = a + (b - a) * k / 120; ax, an = axis_angle(self.S0[W].T @ raw(t)[W]); v = np.asarray(ax, float) * an
                    if prev is not None: c = [v] + [np.asarray(ax, float) * (an + 2 * math.pi * j) for j in (-1, 1)]; v = min(c, key=lambda q: np.linalg.norm(q - prev))
                    way.setdefault(b, []).append((t, v)); prev = v
        def fn(t):
            s = raw(t); w = (ease(hold, tin, t) if tin else 1) * (1 - ease(L - tout, L, t) if tout else 1)
            if w >= 1: return s
            o = mix(dict(self.S0, spin=self.S0['spin'] + 360 * round(s['spin'] / 360)), s, w)
            for W, way in ways.items(): K = way[0 if tin and t <= tin else L]; ts = [q[0] for q in K]; v = np.array([q[1] for q in K]); i = np.argsort(ts); v = np.array([np.interp(t, np.array(ts)[i], v[i, c]) for c in range(3)]) * w; n = np.linalg.norm(v); o = dict(o, **{W: self.S0[W] @ (around(v / n, n) if n > 1e-6 else np.eye(3))})
            return o
        self.bake(name, L, loop, fn)
    # ---- 検査
    def overlaps(self, n):
        bad = {}; M = self.M
        for k in range(round(M.len[n] * 60) + 1):
            t = k / 60; W = M.world(n, t); X = {b: M.rig.fast(W, [b]) for b in dict.fromkeys(q for p, qs in self.PAIRS for q in (p, *qs))}
            for p, qs in self.PAIRS:
                for q in qs:
                    d = float(depth(X[p], X[q]).max())
                    if d > bad.get((p, q), (-1,))[0]: bad[p, q] = (round(d, 1), round(t, 2))
        return bad
    def check(self, n):
        """部品どうしの重なりの深さ。立ち姿の同じ技での値と並べ、立ち姿より 1 以上深い所だけ書く"""
        a, b = self.overlaps(n), self.overlaps(n[len(self.pre):]); print(f'  {n}: 腕を肩から出した量 {self.gap[n]}  立ち姿より深い重なり', ' '.join(f'{p}/{q}:{v[0]}@{v[1]}(立ち{b.get((p, q), ('-',))[0]})' for (p, q), v in a.items() if v[0] > max(1.2, b.get((p, q), (0,))[0] + 1)) or 'なし'); self.compare(n)
    def compare(self, n):
        """倒した後の世界での武器の向きを、立ち姿と比べる。1コマで回る角度の最大 (裏返りがないか) と、時刻ごとの向きの差"""
        for bone in self.HANDS.values(): self._compare(n, bone)
    def _compare(self, n, bone):
        b = n[len(self.pre):]; N = round(self.M.len[n] * 60); D = [[m @ -self.M.world(x, k / 60)[bone][0][:, 2] for k in range(N + 1)] for x, m in ((b, np.eye(3)), (n, Q.T))]; g = lambda p, q: math.degrees(math.acos(max(-1, min(1, float(p @ q)))))
        if b != 'idle': print('      ' + '左手 ' * (bone != 'weapon') + '1コマで回る角度 立ち %.0f 泳ぎ %.0f' % tuple(max(map(g, P, P[1:])) for P in D), ' 立ち姿との向きの差', ' '.join(f'{g(p, q):.0f}' for p, q in list(zip(*D))[::max(1, N // 14)]))

class SwimDual(Swim):
    """双剣。左手の武器 (weapon_left) も同じように、倒した後の世界での向きを保つ。姿勢に WL (左の刃の向き) を足す。lh は左手の位置"""
    HANDS = {'W': 'weapon', 'WL': 'weapon_left'}
    PAIRS = (('weapon', ('body', 'head', 'right_leg', 'left_leg', 'left_arm')), ('weapon_left', ('body', 'head', 'right_leg', 'left_leg', 'right_arm')), ('right_arm', ('head', 'body', 'left_arm')), ('left_arm', ('head', 'body')))
    def state(self, h, b, rho, lh, lb, lrho, **k): return dict(super().state(h, b, rho, lh=lh, **k), WL=Q @ aimW(*lb, lrho))
    def read(self, name, t): W = self.M.world(name, t); R, o = W['weapon_left']; r = super().read(name, t); return dict(r, RL=R, dl=-R[:, 2], vl=o - r['S'], g=0.)
    def across(self, name, t, o):
        r = self.read(name, t); s = super().across(name, t, dict(o, rear=0)); psi = r['psi']; over = max(ease(.45, .9, d[1]) for d in (r['d'], r['dl'])) * o.get('rear', 1); s['pitch'] += 20 * over; s['hx'] -= 14 * over; T = self.torso(s); V = Q @ Ry((1 - self.K) * psi); c = np.array([0, 22., 0])
        for h, W, v, d, R in (('h', 'W', r['v'], r['d'], r['Rw']), ('lh', 'WL', r['vl'], r['dl'], r['RL'])):
            v = T.T @ V @ v; f = ease(2, 7, v[1]); v[2] = v[2] * (1 - f) + min(v[2], -4.2) * f; ex = math.degrees(math.atan2(d[1], -d[2])); up = ease(.55, .9, d[1]) * max(0, (ex if ex > -90 else ex + 360) - o.get('cap', 62)) * .7; s[h] = c + v; s[W] = Q @ Rx(-up) @ R
        return s
    def along(self, name, t): return dict(super().along(name, t), WL=self.read(name, t)['RL'])
    def solve(self, s):
        T = self.torso(s); HR = self.Rbody(s).T @ Rz(-s['hz'] - .5 * s['tz']) @ Rx(s['hx']); hc = np.array([0, 24., 0]) + HR @ [0, 4, 0]; lo, hi = self.reach; o = []
        for S, sx, k, W in ((SR, -1, 'h', 'W'), (SL, 1, 'lh', 'WL')):
            d = T.T @ -s[W][:, 2]; x = np.array(s[k], float)
            def res(x): q = armR(S, x, sx, False); return np.array([*(x - s[k]) * .25, 2 * (q - min(hi, max(lo, q))), .9 * max(0, 6.6 - headgap(S, x, hc)), 1.2 * max(0, self.clear - headgap(x + d * self.blade[0], x + d * self.blade[1], hc))])
            for _ in range(16):
                r = res(x); J = np.stack([(res(x + e) - r) / 1e-3 for e in np.eye(3) * 1e-3], 1); st = np.linalg.solve(J.T @ J + 2e-3 * np.eye(3), -J.T @ r); m = float(np.linalg.norm(st)); x = x + st * min(1, 2.5 / max(1e-6, m))
                if m < 1e-3: break
            A, _ = armR(S, x, sx); o += [A, x - S - A @ [sx, -9, 0]]
        return T, *o, HR
    def pose(self, s, legs=True): T, A, p, L, q, HR = self.solve(s); o = super().pose(s, legs); o['weapon_left'] = ((T @ L).T @ s['WL'], None, None); return o

class SwimBow(Swim):
    """弓。左手 (lh) は、弦をつまんでいる間 (g) は弦の位置に合わせる。弦の引き (pull) は立ち姿と同じ"""
    def state(self, h, b, rho, **k): return dict(super().state(h, b, rho, **k), pull=0.)
    def read(self, name, t): r = super().read(name, t); n, p = self.M.extra[name]; return dict(r, g=float(n(t)[0]), pull=float(p(t)[0]), sep=0.)
    def across(self, name, t, o): return dict(super().across(name, t, o), pull=self.read(name, t)['pull'])
    def solve(self, s):
        from bowkit import REST
        T = self.torso(s); HR = self.Rbody(s).T @ Rz(-s['hz'] - .5 * s['tz']) @ Rx(s['hx']); hc = np.array([0, 24., 0]) + HR @ [0, 4, 0]; lo, hi = self.reach; g = s['g']; d = T.T @ -s['W'][:, 2]; off = T.T @ s['W'] @ (REST + [0, s['pull'], 0]); r0 = self.M.PINCH
        left = lambda x: g * (x + off) + (1 - g) * s['lh']
        def res(x): q = armR(SR, x, -1, False); l = left(x); c = armR(SL, l, 1, False); return np.array([*(x - s['h']) * .25, 2 * (q - min(hi, max(lo, q))), 2 * g * (c - min(r0 + 2.2, max(r0 - 2.4, c))), .9 * max(0, 6.6 - headgap(SR, x, hc)), .9 * g * max(0, 5.4 - headgap(SL, l, hc)), .9 * max(0, self.clear - headgap(x - d * self.blade[0], x + d * self.blade[1], hc))])
        x = np.array(s['h'], float)
        for _ in range(16):
            r = res(x); J = np.stack([(res(x + e) - r) / 1e-3 for e in np.eye(3) * 1e-3], 1); st = np.linalg.solve(J.T @ J + 2e-3 * np.eye(3), -J.T @ r); m = float(np.linalg.norm(st)); x = x + st * min(1, 2.5 / max(1e-6, m))
            if m < 1e-3: break
        A, _ = armR(SR, x, -1); l = left(x); L, c = armR(SL, l, 1); return T, A, x - SR - A @ [-1, -9, 0], L, -L[:, 1] * ((min(r0 + 2.4, max(r0 - 2.4, c)) - r0) * g), HR
    def pose(self, s, legs=True): o = super().pose(s, legs); o['bow_string'] = (None, np.array([0, s['pull'], 0]), None); return o
