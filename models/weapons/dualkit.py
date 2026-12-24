"""双剣用: ひな形に左手の武器ボーン weapon_left を足す make_rig() と、両手の刃を別々に動かす Dual。
姿勢: pos 胴のずれ, ry 全体の向き, yaw/lean/roll 胴 (世界), hy/hp 頭の向き (世界), h / lh 右手・左手の位置 (胴の座標。右は -x, 前は -z, 肩の高さが 22), b / lb 刃の向き (az, el), rho / lrho 斬る側 (0=下, 90=左, -90=右), lr/ll 脚, step 全体のずれ"""
import base64, io
from PIL import Image, ImageDraw
from movekit import *
def make_rig(src, out, name):
    """元のひな形のボーンはそのまま (名前も同じ)、仮の武器の箱だけを刀の形に替え、left_arm の下に weapon_left (軸 6,13,0) を足す"""
    d = json.load(open(src)); d['name'] = d['model_identifier'] = name; u = lambda s: str(uuid.uuid5(NS, name + '/' + s)); im = Image.open(io.BytesIO(base64.b64decode(d['textures'][0]['source'].split(',')[1]))).convert('RGBA'); z = im.width // d['resolution']['width']; D = ImageDraw.Draw(im)
    drop = {e['uuid'] for e in d['elements'] if e['name'].startswith('weapon_')}; d['elements'] = [e for e in d['elements'] if e['uuid'] not in drop]; ids = {}
    for side, x, uv0, C in (('weapon', -6, 0, ('#28408a', '#dba336', '#ffd970', '#fff0a4')), ('weapon_left', 6, 64, ('#6d3419', '#bfa273', '#5d503d', '#ffe09a'))):
        ids[side] = []
        for k, (w, y0, y1, z0, z1) in enumerate(((2, -1, 1, -3, 5), (2, -4, 4, -5, -3), (1, -3, 1, -17, -5), (1, -1, 3, -21, -17))):
            U = [uv0, 64 + (0, 12, 24, 42)[k]]; W, H, L = w, y1 - y0, z1 - z0; D.rectangle([U[0] * z, U[1] * z, (U[0] + 2 * (W + L)) * z - 1, (U[1] + L + H) * z - 1], fill=C[k]); e = dict(name=f'{side}_{k}', type='cube', uuid=u(f'{side}_{k}'), box_uv=True, uv_offset=U, origin=[x, 13, 0]); e['from'], e['to'] = [x - w / 2, 13 + y0, z0], [x + w / 2, 13 + y1, z1]; d['elements'].append(e); ids[side].append(e['uuid'])
    def walk(n):
        n['children'] = [c for c in n['children'] if isinstance(c, dict) or c not in drop] if n['name'] != 'weapon' else ids['weapon']; [walk(c) for c in n['children'] if isinstance(c, dict)]
        if n['name'] == 'left_arm': n['children'].append(dict(name='weapon_left', uuid=u('bone'), origin=[6, 13, 0], export=True, visibility=True, isOpen=True, children=ids['weapon_left']))
    [walk(n) for n in d['outliner']]; b = io.BytesIO(); im.save(b, 'PNG'); d['textures'][0]['source'] = 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode(); json.dump(d, open(out, 'w'), ensure_ascii=False)
class Dual(Moves):
    SHOWN = ('right_arm', 'weapon', 'left_arm', 'weapon_left'); ARMS = (('right_arm', 'weapon', -1, '', np.array([-5., 22, 0])), ('left_arm', 'weapon_left', 1, 'l', np.array([5., 22, 0])))
    def body(self, name, length, keys, loop=False, lead=.012, legs=True, jump=None):
        T = self._tracks(keys, lead); self.gap = 0
        def fn(t):
            v = {k: f(t) for k, f in T.items()}; n = lambda k: float(v[k][0]); R0 = rot((0, -n('ry'), 0)); Rb = rot((0, -n('yaw'), 0)) @ rot((-n('lean'), 0, 0)) @ rot((0, 0, n('roll')))
            o = dict(body=(R0.T @ Rb, v['pos'], None), head=(Rb.T @ rot((0, -n('hy'), 0)) @ rot((-n('hp'), 0, 0)), None, None))
            for arm, wp, sx, l, S in self.ARMS:
                x = v[l + 'h']; A, c = self.arm(S, x, sx); c2 = min(11.2, max(8, c)); p = -A[:, 1] * (c2 - 9); self.gap = max(self.gap, abs(c - c2)); o[arm] = (A, p, None); o[wp] = ((Rb @ A).T @ self.aim(v[l + 'b'], n(l + 'rho'))[1], None, None)
            jp, jr = jump(t) if jump else (np.zeros(3), 0); J = rot((0, -jr, 0)); low = max(12 * math.cos(math.radians(a)) + 2 * abs(math.sin(math.radians(a))) for a in (n('lr'), n('ll'))) if legs else 12
            if legs: o['right_leg'] = (rot((n('lr'), 0, 0)), None, None); o['left_leg'] = (rot((n('ll'), 0, 0)), None, None); o['root'] = (J @ R0, J @ (v['step'] + [0, low - 12, 0]) + jp, None)
            return o
        self._bake(name, length, loop, fn)
        if self.gap > .8: print(f'   {name}: 手の目安に腕が届かない量 最大 {self.gap:.2f}')
    def first(self, name, length, keys, loop=False):
        """一人称。h / lh はカメラから (x, 上, 奥行き。右は -x), ra / la 腕の向き"""
        T = self._tracks(keys, 0); cam = np.array([0, 25.9, 0])
        def fn(t):
            v = {k: f(t) for k, f in T.items()}; o = {}
            for arm, wp, sx, l, S in self.ARMS: Y = -vec(*v['la' if l else 'ra']); X = unit(np.array([1., 0, 0]) - Y[0] * Y); A = np.stack([X, Y, np.cross(X, Y)], 1); o[arm] = (A, cam + v[l + 'h'] * [1, 1, -1] - A @ [sx, -9, 0] - S, None); o[wp] = (A.T @ self.aim(v[l + 'b'], float(v[l + 'rho'][0]))[1], None, None)
            return o
        self._bake(name, length, loop, fn)
    def clip(self, name, gone=None):
        bad = {}; low = 9; tip = (99, 0)
        for k in range(round(self.len[name] * 60) + 1):
            t = k / 60; W = self.world(name, t); X = {b: self.rig.fast(W, [b]) for b in self.src.bones if b != 'root'}; off = gone and gone[0] - 1e-6 <= t < gone[1] - 1e-6
            for p, qs in (('weapon', ('body', 'head', 'right_leg', 'left_leg', 'left_arm', 'weapon_left')), ('weapon_left', ('body', 'head', 'right_leg', 'left_leg', 'right_arm')), ('right_arm', ('head', 'body', 'left_arm')), ('left_arm', ('head', 'body'))):
                if off and 'weapon' in p: continue
                for q in qs:
                    d = float(depth(X[p], X[q]).max())
                    if d > bad.get((p, q), (.8,))[0]: bad[p, q] = (round(d, 1), round(t, 2))
            for b in ('right_leg', 'left_leg', 'weapon', 'weapon_left'):
                if off and 'weapon' in b: continue
                c, h = X[b][:2]; m = float((c[:, 1] - np.abs(h[:, :, 1]).sum(1)).min())
                if 'leg' in b: low = min(low, m)
                else: tip = min(tip, (round(m, 1), round(t, 2)))
        print(f'  {name}: 足 {low:.2f} 刃の最低点 {tip}  重なり', ' '.join(f'{p}/{q}:{v[0]}@{v[1]}' for (p, q), v in bad.items()) or 'なし')
