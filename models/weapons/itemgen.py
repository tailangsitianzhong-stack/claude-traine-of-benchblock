"""Java Block/Item 形式の武器を作る共通の道具。部品は1つの軸だけで回す (回転順の違いで部品がずれることがない)。
座標は刃が +Y、幅が X、厚みが Z。中心は x=8, z=8。テクスチャは面ごとに詰める (1マス = D ドット)。"""
import base64, io, json, math, os, uuid
import numpy as np
from PIL import Image

NS = uuid.UUID('6b1f3c52-0d0e-4a57-9a35-6f2d5b1f7a10')
def hexc(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
def ramp(R, v):
    v = min(len(R) - 1, max(0, v)); i = min(len(R) - 2, int(v)); return tuple(a + (b - a) * (v - i) for a, b in zip(R[i], R[i + 1]))
def rnd(*k):
    h = 2166136261
    for q in k: h = ((h ^ (int(q) & 0xffff)) * 16777619) & 0xffffffff; h ^= h >> 13
    return ((h * 2654435761) & 0xffffffff) / 2 ** 32
def rot(x, y, z):
    f = lambda a: (math.cos(math.radians(a)), math.sin(math.radians(a))); (a, b), (c, d), (e, g) = f(x), f(y), f(z)
    return np.array([[1, 0, 0], [0, a, -b], [0, b, a]]) @ np.array([[c, 0, d], [0, 1, 0], [-d, 0, c]]) @ np.array([[e, -g, 0], [g, e, 0], [0, 0, 1]])
class Q: pass
TH, TW = {('z', 'up'), ('z', 'down'), ('y', 'north'), ('y', 'west')}, {('z', 'west'), ('y', 'none'), ('x', 'up'), ('x', 'down'), ('x', 'north')}     # 貫く向きに長い面 (縦の塗りを省く / 横の塗りを省く)

class Item:
    def __init__(self, name, tex=64, D=2, folder='item', namespace='delversrealm', oy=0, k=1, frames=1, frametime=2):
        """oy: 下端の高さ, k: 縮尺 (長い物を座標の上限に収める。持ち方の拡大率で戻す), frames: 動くテクスチャのコマ数"""
        self.name, self.tex, self.D, self.folder, self.namespace, self.oy = name, tex, D, folder, namespace, oy; self.k, self.frames, self.frametime = k, frames, frametime; self.cubes = []; self.group = 'body'; self.display = {}
    def box(self, name, c, size, paint, rot=0, axis='z', at=None, light=0, mirror=False, like=None, D=None, full=False, thru=None):
        """c: 中心 (x, y, z)。x と z は中心からの距離、y は下端からの高さ。rot: 度 (z 軸なら + で上端が -X へ倒れる)。at: 回転の中心 (省略で c)。like: 同じ大きさの部品とテクスチャを共用, D: この部品だけの塗りの細かさ, full: 厚みの面も省かず描く, thru: ほかの部品を貫く向き (x/y/z)。その向きに長い面は隠れるので塗りを省く。ends なら両端の面だけ粗くする"""
        c = np.array(c, float); size = np.array(size, float); at = c if at is None else np.array(at, float)
        k = dict(name=name, a=c - size / 2, z=c + size / 2, rot=rot, axis=axis, at=at, paint=paint, light=light, group=self.group, twin=None, like=like, D=D or self.D, full=full, thru=thru); self.cubes.append(k)
        if mirror:                                                       # 反対側 (X を反転)。テクスチャは共用
            m = lambda v: v * [-1, 1, 1]
            self.cubes.append(dict(k, name=name + '_l', a=m(c) - size / 2, z=m(c) + size / 2, rot=-rot if axis != 'x' else rot, at=m(at), twin=k)); k['name'] = name + '_r'
        return k
    def seg(self, name, p, q, w, d, paint, ext=(0, 0), z=0, **kw):
        """点 p から q (x, y) へ伸びる角材。w 幅, d 厚み, ext 両端の延長"""
        p, q = np.array(p, float), np.array(q, float); u = (q - p) / np.linalg.norm(q - p); p = p - u * ext[0]; q = q + u * ext[1]; m = (p + q) / 2
        return self.box(name, (*m, z), (w, np.linalg.norm(q - p), d), paint, rot=-math.degrees(math.atan2(u[0], u[1])), **kw)
    def spike(self, name, p, q, w, d, paint, tip=.4, tippaint=None, **kw):
        """p の幅 w から q へ尖るとげ。縁に沿った斜めの角材2本、中身、先端の4つで作る"""
        p, q = np.array(p, float), np.array(q, float); l = np.linalg.norm(q - p); u = (p - q) / l; r = np.array([-u[1], u[0]]); h = math.atan2(w / 2, l); ww = w * .28; a = ww / math.tan(2 * h) * .9
        for s, n in ((-1, 'a'), (1, 'b')):
            e = u * math.cos(h) + r * s * math.sin(h); v = u * math.sin(h) - r * s * math.cos(h); g = lambda t: q + e * t + v * ww / 2; self.seg(f'{name}_{n}', g(l / math.cos(h) - ww * math.tan(h)), g(a), ww, d + .05 * s, paint, **kw)
        self.seg(name + '_mid', p, q + u * (w * .27 / math.tan(h)), w * .54, d + .2, paint, **kw); self.seg(name + '_tip', q + u * a * 1.3, q + u * tip * .4, tip, d * .9, tippaint or paint, **kw)
    def nib(self, name, p, q, w, d, paint, f=.55, **kw):
        """小さなとげ (2段)。p から q へ"""
        p, q = np.array(p, float), np.array(q, float); m = p + (q - p) * f; self.seg(name + '_a', p, m, w, d, paint, **kw); self.seg(name + '_b', m - (m - p) * .1, q, w * .5, d * .8, paint, **kw)
    def ring(self, name, c, ro, ri, n, d, paint, start=0, variants=2, dz=.05, skip=(), **kw):
        """n 角形の輪。上向き (12時) から左回りに並べる。variants: 何種類の絵を使い回すか"""
        first = {}; w = 2 * ro * math.tan(math.pi / n)
        for k in range(n):
            if k in skip: continue
            a = start + 360 * k / n; r = math.radians(a); m = (ro + ri) / 2; v = k % variants; b = self.box(f'{name}_{k}', (c[0] - math.sin(r) * m, c[1] + math.cos(r) * m, 0), (w, ro - ri, d + dz * (k % 2)), paint, rot=(a + 180) % 360 - 180, like=first.get(v), **kw); first.setdefault(v, b)
    def point(self, name, tip, half, layers, d, ydir=1, dz=.04):
        """左右の斜めの角材で作る三角の先端。half: 片側の角度, layers: (外, 内, 先からの始まり, 終わり, 厚みの追加, 塗り, 光)"""
        h = math.radians(half)
        for s, n in ((-1, 'r'), (1, 'l')):
            u = (s * math.sin(h), -math.cos(h) * ydir); v = (-s * math.cos(h), -math.sin(h) * ydir)           # u: 縁に沿って根元へ, v: 内側へ
            for k, (w0, w1, a, b, dd, pt, lt) in enumerate(layers):
                w = (w0 + w1) / 2; g = lambda t: (tip[0] + u[0] * t + v[0] * w, tip[1] + u[1] * t + v[1] * w); self.seg(f'{name}_{k}_{n}', g(b), g(a), w1 - w0, d + dd + dz * (s > 0), pt, light=lt)

    # ---- テクスチャ
    def faces(self, c):
        s = c['z'] - c['a']; return dict(north=(s[0], s[1]), south=(s[0], s[1]), west=(s[2], s[1]), east=(s[2], s[1]), up=(s[0], s[2]), down=(s[0], s[2]))
    def build(self):
        T = self.tex; F = []
        for i, c in enumerate(self.cubes):
            D = c['D']
            if c['twin'] is None and c['like'] is None: F += [(max(1, min((1 if h < 2.2 else 2) if f in ('up', 'down') else 99, round(h * D))), max(1, min((1 if w < 1 else 2) if f == 'west' and not c['full'] else 99, round(w * D))), i, f) for f, (w, h) in self.faces(c).items() if f not in ('south', 'east')]      # 裏は表と、東は西と共用。厚みの面は2ドットまで
        F = [(min(h, 6), min(w, 6), i, f) if self.cubes[i]['thru'] == 'ends' and f == 'west' else (min(h, 2) if (self.cubes[i]['thru'], f) in TH else h, min(w, 2) if (self.cubes[i]['thru'], f) in TW else w, i, f) for h, w, i, f in F]
        F.sort(key=lambda q: (-q[0] * q[1], -q[0])); occ = np.zeros((T, T), bool); print('面の合計', sum(q[0] * q[1] for q in F), '/', T * T); img = np.zeros((T * self.frames, T, 4), np.uint8)
        for h, w, i, f in F:
            I = np.pad(occ.cumsum(0).cumsum(1), ((1, 0), (1, 0))); free = np.argwhere(I[h:, w:] - I[:-h, w:] - I[h:, :-w] + I[:-h, :-w] == 0); assert len(free), f'テクスチャに入りきらない {self.cubes[i]["name"]}'
            y, x = map(int, free[0]); occ[y:y + h, x:x + w] = True; c = self.cubes[i]; c.setdefault('uv', {})[f] = (x, y, x + w, y + h); A, Z = c['a'], c['z']; r = math.radians(c['rot'])
            for fr in range(self.frames):
              for j in range(h):
                for k in range(w):
                    s, t = (k + .5) / w, (j + .5) / h; q = Q(); q.f = fr; q.face, q.i, q.j, q.w, q.h, q.n, q.name = f, k, j, w, h, i, c['name']; L = lambda a, u: A[a] + (Z[a] - A[a]) * u
                    p = dict(north=(L(0, 1 - s), L(1, 1 - t), A[2]), south=(L(0, s), L(1, 1 - t), Z[2]), west=(A[0], L(1, 1 - t), L(2, s)), east=(Z[0], L(1, 1 - t), L(2, 1 - s)), up=(L(0, s), Z[1], L(2, t)), down=(L(0, s), A[1], L(2, 1 - t)))[f]
                    m = (A + Z) / 2; q.lx, q.ly, q.lz = p - m; q.sx, q.sy, q.sz = Z - A                # 部品の中での位置と大きさ
                    d = np.array(p) - c['at']; q.x, q.y = (c['at'][0] + d[0] * math.cos(r) - d[1] * math.sin(r), c['at'][1] + d[0] * math.sin(r) + d[1] * math.cos(r)) if c['axis'] == 'z' else p[:2]; q.z = p[2]
                    col = c['paint'](q)
                    if col is not None: img[y + j + fr * T, x + k] = (*[min(255, max(0, round(v))) for v in col], 255)
        flip = lambda b: (b[2], b[1], b[0], b[3])
        for c in self.cubes:
            if c['twin'] is None and c['like'] is None: c['uv'].update(south=flip(c['uv']['north']), east=flip(c['uv']['west']))
        for c in self.cubes:
            if c['like'] is not None: c['uv'] = dict(c['like']['uv'])
        for c in self.cubes:
            if c['twin'] is not None:
                u = c['twin']['uv']; sw = dict(east='west', west='east'); c['uv'] = {f: flip(u[sw.get(f, f)]) for f in u}
        print(self.name, 'キューブ', len(self.cubes), 'テクスチャの使用高さ', int(np.argwhere(occ)[:, 0].max()) + 1, '/', T); self.img = Image.fromarray(img); return self.img
    def conv(self, v): return np.array([8, 8, 8]) + self.k * (np.asarray(v, float) - [0, 8 - self.oy, 0])          # 作るときの座標 -> モデル座標
    def corners(self):
        """全キューブの角の座標 (回転後、モデル座標)"""
        out = []
        for c in self.cubes:
            P = np.array([[(c['a'], c['z'])[b >> i & 1][i] for i in range(3)] for b in range(8)]); d = P - c['at']; r = math.radians(c['rot']); i, j = dict(x=(1, 2), y=(2, 0), z=(0, 1))[c['axis']]; e = d.copy()
            e[:, i] = d[:, i] * math.cos(r) - d[:, j] * math.sin(r); e[:, j] = d[:, i] * math.sin(r) + d[:, j] * math.cos(r); out.append(self.conv(e + c['at']))
        return np.array(out)
    # ---- 持ち方
    def hold(self, r, s, hand, y):
        """握りの中心 (高さ y) が hand に来る移動量を計算する"""
        v = rot(*r) @ [0, (y + self.oy - 8) * s, 0]; return dict(rotation=list(r), translation=[round(float(a - b), 2) for a, b in zip(hand, v)], scale=[s] * 3)
    def follow(self, other):
        """別のモデル (大剣) とぴったり重なる持ち方にする"""
        for s, d in other.display.items():
            v = np.array(d['translation']) + rot(*d['rotation']) @ [0, (other.oy - self.oy) * d['scale'][0], 0]; self.display[s] = dict(rotation=d['rotation'], translation=[round(float(x), 3) for x in v], scale=[round(d['scale'][0] / self.k, 4)] * 3)
    def fit(self, r, half=7.6):
        """持ち物欄の枠 (中心から half) いっぱいに収まる拡大率と移動量"""
        P = (self.corners().reshape(-1, 3) - 8) @ rot(*r).T; a, b = P.min(0)[:2], P.max(0)[:2]; s = round(2 * half / max(b - a) - .005, 2); return dict(rotation=list(r), translation=[round(float(v), 2) for v in -(a + b) / 2 * s] + [0], scale=[s] * 3)
    def displays(self, y, tp, fp, ground=.4, fixed=.6, shelf=.45, gui=(12, -22, -45), fprot=(0, -62, 18), fphand=(.6, -.6, -.35), tprot=(0, -90, 10)):
        """y: 握りの高さ, tp / fp: 3人称と1人称の拡大率。左手はゲームが左右を反転するので右手と同じ値"""
        t, f = self.hold(tprot, tp, (0, -1.3, 1.4), y), self.hold(fprot, fp, fphand, y); n = dict(translation=[0, 0, 0])
        self.display = dict(thirdperson_righthand=t, thirdperson_lefthand=t, firstperson_righthand=f, firstperson_lefthand=f, gui=self.fit(gui), ground=dict(rotation=[0, 0, -45], translation=[0, 3, 0], scale=[ground] * 3), fixed=dict(n, rotation=[0, 180, -45], scale=[fixed] * 3), on_shelf=dict(n, rotation=[0, 180, -45], scale=[shelf] * 3))

    def settle(self, step=.045, gap=.03):
        """表の面が同じ平面で重なる組を探し、小さい方を少し厚くする (縞模様のちらつきを防ぐ)。z 軸の回転だけの部品が対象"""
        def hit(p, q):                                                   # 回した長方形どうしの重なり (分離軸)
            for r in (p, q):
                for e in (r[1] - r[0], r[3] - r[0]):
                    n = e / np.linalg.norm(e); a, b = p @ n, q @ n
                    if min(a.max(), b.max()) - max(a.min(), b.min()) < .03: return False
            return True
        n = 0
        for _ in range(600):
            P = self.corners()[:, [0, 1, 3, 2], :2]; bad = None; O = P.mean(1); far = np.linalg.norm(P - O[:, None], axis=2).max(1)
            for i, p in enumerate(self.cubes):
                for j in range(i):
                    q = self.cubes[j]
                    if abs(p['z'][2] - q['z'][2]) < gap and math.hypot(O[i][0] - O[j][0], O[i][1] - O[j][1]) < far[i] + far[j] and hit(P[i], P[j]): bad = min(p, q, key=lambda c: (c['z'] - c['a'])[:2].prod()); own = p['twin'] is q or q['twin'] is p; break
                if bad: break
            if not bad: break
            for c in self.cubes:
                if c is bad or not own and (c['twin'] is bad or bad['twin'] is c or (bad['twin'] is not None and c['twin'] is bad['twin'])): c['a'] = c['a'] - [0, 0, step]; c['z'] = c['z'] + [0, 0, step]
            n += 1
        print('重なりをずらした回数', n, '' if not bad else '残りあり ' + bad['name'])
        C = self.corners()
        # 側面 (同じ角度の部品どうし) の重なりは報告だけ
        for i, p in enumerate(self.cubes):
            for m, q in enumerate(self.cubes[:i]):
                if abs((p['rot'] - q['rot'] + 45) % 90 - 45) > .1 or min(p['z'][2], q['z'][2]) <= 0: continue
                r = math.radians(-p['rot']); R = np.array([[math.cos(r), -math.sin(r)], [math.sin(r), math.cos(r)]]); a, b = C[i][:, :2] @ R.T, C[m][:, :2] @ R.T
                for k in (0, 1):
                    o = 1 - k
                    if min(a[:, o].max(), b[:, o].max()) - max(a[:, o].min(), b[:, o].min()) > .05 and min(abs(a[:, k].max() - b[:, k].max()), abs(a[:, k].min() - b[:, k].min())) < .01: print('   側面が重なる', p['name'], q['name'])
    def save(self, folder):
        self.settle(); img = self.build(); b = io.BytesIO(); img.save(b, 'PNG', optimize=True); open(f'{folder}/{self.name}.png', 'wb').write(b.getvalue()); uid = lambda s: str(uuid.uuid5(NS, self.name + '/' + s)); els, groups = [], {}
        for i, c in enumerate(self.cubes):
            rn = lambda v: [round(float(x), 4) + 0. for x in v]; a, z = rn(self.conv(c['a'])), rn(self.conv(c['z'])); assert min(a) >= -16 and max(z) <= 32, (c['name'], a, z)
            e = dict(name=c['name'], box_uv=False, rescale=False, locked=False, light_emission=c['light'], render_order='default', allow_mirror_modeling=True, **{'from': a}, to=z, autouv=0, color=0, rotation=[round(c['rot'], 3) if q == c['axis'] else 0 for q in 'xyz'], origin=rn(self.conv(c['at'])),
                     faces={f: dict(uv=list(c['uv'][f]), texture=0) for f in ('north', 'east', 'south', 'west', 'up', 'down')}, type='cube', uuid=uid(f'{i}/{c["name"]}'))
            els.append(e); groups.setdefault(c['group'], []).append(e['uuid'])
        m = dict(meta=dict(format_version='4.10', model_format='java_block', box_uv=False), name=self.name, parent='', java_block_version='1.21.11', ambientocclusion=True, front_gui_light=True, visible_box=[1, 1, 0], resolution=dict(width=self.tex, height=self.tex), elements=els,
                 outliner=[dict(name=g, origin=[8, 8, 8], color=0, uuid=uid('group/' + g), export=True, isOpen=False, locked=False, visibility=True, autouv=0, children=v) for g, v in groups.items()],
                 textures=[dict(name=self.name + '.png', folder=self.folder, namespace=self.namespace, id='0', particle=True, width=self.tex, height=self.tex * self.frames, frame_time=self.frametime, uv_width=self.tex, uv_height=self.tex, uuid=uid('texture'), source='data:image/png;base64,' + base64.b64encode(b.getvalue()).decode())], display=self.display)
        if self.frames > 1: json.dump(dict(animation=dict(frametime=self.frametime)), open(f'{folder}/{self.name}.png.mcmeta', 'w'))
        json.dump(m, open(f'{folder}/{self.name}.bbmodel', 'w'), ensure_ascii=False); P = self.corners(); print('範囲', P.min((0, 1)).round(1), P.max((0, 1)).round(1)); return m
