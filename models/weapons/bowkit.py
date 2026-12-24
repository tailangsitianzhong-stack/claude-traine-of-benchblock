"""弓用: ひな形に弦のボーン bow_string を足す make_rig() と、右手の弓・左手の弦を合わせる Bow。
弓は右手 (weapon)。弓の上の先が武器の前 (-Z)、矢の飛ぶ向きが斬る側 (-Y)。弦のつまむ所は weapon の座標で REST、引くと +Y へ下がる。
姿勢: h 右手の位置 (足元が原点の座標。胴をひねっても動かない), aim 矢の飛ぶ向き (az, el), cant 弓を右へ寝かせる角度, n 左手が弦をつまんでいる割合, pull 引いた量 (0〜6), lh 左手の位置 (胴の座標), pos/ry/yaw/lean/roll/hy/hp/lr/ll/step はほかの武器と同じ。
aim の代わりに b (弓の上の先の向き) と rho (矢の飛ぶ側の傾き) で書いた姿勢もある (払い)。どちらかに直してから混ぜる"""
import base64, io
from PIL import Image, ImageDraw
from movekit import *
REST, FULL = np.array([0, 4.56, -2.58]), 6.0; WO = np.array([-6., 13, 0])
def make_rig(src, out, name):
    d = json.load(open(src)); d['name'] = d['model_identifier'] = name; u = lambda s: str(uuid.uuid5(NS, name + '/' + s)); im = Image.open(io.BytesIO(base64.b64decode(d['textures'][0]['source'].split(',')[1]))).convert('RGBA'); z = im.width // d['resolution']['width']; D = ImageDraw.Draw(im)
    drop = {e['uuid'] for e in d['elements'] if e['name'].startswith('weapon_')}; d['elements'] = [e for e in d['elements'] if e['uuid'] not in drop]; ids = dict(weapon=[], bow_string=[])
    for k, (b, w, y0, y1, z0, z1, c) in enumerate((('weapon', 2, -1, 1, -7, 2, '#3b2a24'), ('weapon', 1, 0, 2, -10, -7, '#c6bcb0'), ('weapon', 1, 2, 5, -13, -10, '#c6bcb0'), ('weapon', 1, 4, 6, -16, -13, '#d4712a'), ('weapon', 1, 0, 2, 2, 5, '#c6bcb0'), ('weapon', 1, 2, 5, 5, 8, '#c6bcb0'), ('weapon', 1, 4, 6, 8, 11, '#d4712a'), ('bow_string', 1, 4, 5, -4, -1, '#ffb53f'))):
        U = [32 * (k % 4), 64 + 20 * (k // 4)]; W, H, L = w, y1 - y0, z1 - z0; D.rectangle([U[0] * z, U[1] * z, (U[0] + 2 * (W + L)) * z - 1, (U[1] + L + H) * z - 1], fill=c); e = dict(name=f'{b}_{k}', type='cube', uuid=u(f'c{k}'), box_uv=True, uv_offset=U, origin=[-6, 13, 0]); e['from'], e['to'] = [-6 - w / 2, 13 + y0, z0], [-6 + w / 2, 13 + y1, z1]; d['elements'].append(e); ids[b].append(e['uuid'])
    def walk(n):
        if n['name'] == 'weapon': n['children'] = ids['weapon'] + [dict(name='bow_string', uuid=u('bone'), origin=[float(v) for v in (WO + REST).round(3)], export=True, visibility=True, isOpen=True, children=ids['bow_string'])]; return
        [walk(c) for c in n['children'] if isinstance(c, dict)]
    [walk(n) for n in d['outliner']]; b = io.BytesIO(); im.save(b, 'PNG'); d['textures'][0]['source'] = 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode(); json.dump(d, open(out, 'w'), ensure_ascii=False)
def aimed(az, el, cant=0): return dict(b=(az, 90 + el), rho=0., cant=cant)
class Bow(Moves):
    SHOWN = ('right_arm', 'weapon', 'left_arm'); O = np.array([0, 24., 0]); SR, SL = np.array([-5., 22, 0]), np.array([5., 22, 0]); PINCH = 9.3
    def __init__(self, src): super().__init__(src); self.O = np.array(src.bones['body']['origin'], float); self.extra = {}
    def W(self, v): d, W = self.aim(v['b'], float(v['rho'][0])); return W @ rot((0, float(v['cant'][0]), 0))                    # 矢の軸 (武器の Y) まわりに寝かせる
    def body(self, name, length, keys, loop=False, lead=.012, legs=True):
        T = self._tracks(keys, lead); self.gap = self.miss = 0; self.extra[name] = (T['n'], T['pull'])
        def fn(t):
            v = {k: f(t) for k, f in T.items()}; n = lambda k: float(v[k][0]); R0 = rot((0, -n('ry'), 0)); Rb = rot((0, -n('yaw'), 0)) @ rot((-n('lean'), 0, 0)) @ rot((0, 0, n('roll'))); W = self.W(v)
            x = self.O + Rb.T @ (v['h'] - self.O - v['pos']); A, c = self.arm(self.SR, x, -1); c2 = min(11.2, max(8, c)); p = -A[:, 1] * (c2 - 9); self.gap = max(self.gap, abs(c - c2)); hand = self.SR + A @ [-1, -9, 0] + p
            s = hand + Rb.T @ W @ (REST + [0, n('pull'), 0]); g = n('n'); tgt = g * s + (1 - g) * v['lh']; dv = unit(tgt - self.SL); L, c = self.arm(self.SL, tgt, 1, np.array([1., 0, 0]) + 3 * g * np.cross(dv, [0, 1., 0])); c2 = min(self.PINCH + 2.2, max(self.PINCH - 2.4, c)); self.miss = max(self.miss, abs(c - c2) * g); q = -L[:, 1] * (c2 - self.PINCH)
            o = dict(body=(R0.T @ Rb, v['pos'], None), head=(Rb.T @ rot((0, -n('hy'), 0)) @ rot((-n('hp'), 0, 0)), None, None), right_arm=(A, p, None), weapon=((Rb @ A).T @ W, None, None), left_arm=(L, q, None), bow_string=(None, np.array([0, n('pull'), 0]), None))
            if legs: low = max(12 * math.cos(math.radians(a)) + 2 * abs(math.sin(math.radians(a))) for a in (n('lr'), n('ll'))); o['right_leg'] = (rot((n('lr'), 0, 0)), None, None); o['left_leg'] = (rot((n('ll'), 0, 0)), None, None); o['root'] = (R0, v['step'] + [0, low - 12, 0], None)
            return o
        self._bake(name, length, loop, fn); print(f'   {name}: 右手の目安に届かない量 {self.gap:.2f}  弦から左手の離れ {self.miss:.2f}')
    def first(self, name, length, keys, loop=False):
        """一人称。h / lh はカメラから (x, 上, 奥行き。右は -x), ra / la 腕の向き"""
        T = self._tracks(keys, 0); cam = np.array([0, 25.9, 0])
        def fn(t):
            v = {k: f(t) for k, f in T.items()}; o = {}; W = self.W(v); at = lambda k: cam + v[k] * [1, 1, -1]; h = at('h'); g = float(v['n'][0]); s = h + W @ (REST + [0, float(v['pull'][0]), 0])
            for arm, a, sx, S, p, r in (('right_arm', 'ra', -1, self.SR, h, 9), ('left_arm', 'la', 1, self.SL, g * s + (1 - g) * at('lh'), self.PINCH)): Y = -vec(*v[a]); X = unit(np.array([1., 0, 0]) - Y[0] * Y); A = np.stack([X, Y, np.cross(X, Y)], 1); o[arm] = (A, p - A @ [sx, -r, 0] - S, None)
            o['weapon'] = (o['right_arm'][0].T @ W, None, None); o['bow_string'] = (None, np.array([0, float(v['pull'][0]), 0]), None); return o
        self._bake(name, length, loop, fn)
    def pinch(self, name):
        """焼き込んだキーで、つまんでいる間の左手と弦の離れを測る"""
        m = (0, 0); b = name.removesuffix('_fp').removeprefix('swim_')
        for k in range(round(self.len[name] * 120) + 1):
            t = k / 120
            if float(self.extra[b][0](t)[0]) < .999: continue
            w = self.world(name, t); R, o = w['bow_string']; L, s = w['left_arm']; v = o - (s + L @ [1, 0, 0]); d = np.linalg.norm(v + L[:, 1] * min(self.PINCH + .6, max(self.PINCH - .6, -(v @ L[:, 1])))); m = max(m, (round(float(d), 2), round(t, 2)))
        return m
    def clip(self, name):
        bad = {}; low = 9; tip = (99, 0)
        for k in range(round(self.len[name] * 60) + 1):
            t = k / 60; W = self.world(name, t); X = {b: self.rig.fast(W, [b]) for b in self.src.bones if b != 'root'}
            for p, qs in (('weapon', ('body', 'head', 'right_leg', 'left_leg')), ('right_arm', ('head', 'body', 'left_arm')), ('left_arm', ('head', 'body'))):
                for q in qs:
                    d = float(depth(X[p], X[q]).max())
                    if d > bad.get((p, q), (.8,))[0]: bad[p, q] = (round(d, 1), round(t, 2))
            for b in ('right_leg', 'left_leg', 'weapon'):
                c, h = X[b][:2]; m = float((c[:, 1] - np.abs(h[:, :, 1]).sum(1)).min())
                if 'leg' in b: low = min(low, m)
                else: tip = min(tip, (round(m, 1), round(t, 2)))
        print(f'  {name}: 足 {low:.2f} 弓の最低点 {tip} 弦と指の離れ {self.pinch(name)}  重なり', ' '.join(f'{p}/{q}:{v[0]}@{v[1]}' for (p, q), v in bad.items()) or 'なし')
