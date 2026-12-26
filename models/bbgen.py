"""キューブとボーンの定義から、テクスチャ付きの .bbmodel (modded_entity) を作る共通部品。

座標: 正面 -Z / +X がキャラの右 / 16 ユニット = 1 ブロック / 回転は ZYX 順。
"""
import base64, io, json, math, os, uuid
import numpy as np
from PIL import Image

def rnd(*a):
    h = 2166136261
    for v in a:
        h = ((h ^ (int(math.floor(v)) & 0xffffffff)) * 16777619) & 0xffffffff
        h ^= h >> 13
    return (h & 0xffff) / 65536
def mix(a, b, t):
    t = max(0, min(1, t)); return tuple(int(round(p + (q - p) * t)) for p, q in zip(a, b))
def mul(c, k):
    k = min(k, 255 / max(max(c), 1)); return tuple(max(0, min(255, int(round(v * k)))) for v in c)
def rot(r):
    x, y, z = map(math.radians, r)
    cx, sx, cy, sy, cz, sz = math.cos(x), math.sin(x), math.cos(y), math.sin(y), math.cos(z), math.sin(z)
    return np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
def euler(m):
    if abs(m[2, 0]) > .999999: return [round(math.degrees(math.atan2(-m[1, 2], m[1, 1])), 4), -90.0 if m[2, 0] > 0 else 90.0, 0.0]     # 真横 (y = ±90) では x と z を分けられないので z = 0 とする
    y = math.asin(max(-1, min(1, -m[2, 0])))
    return [round(math.degrees(v), 4) for v in (math.atan2(m[2, 1], m[2, 2]), y, math.atan2(m[1, 0], m[0, 0]))]

class Q:
    """塗り関数に渡す1ドット分の情報。x,y,z は回転前の座標、i,j は面の左上からのドット、n はキューブ番号。"""
    __slots__ = 'face x y z i j w h n name c'.split()                             # c: 塗り関数が自由に使う値

class Model:
    def __init__(self, name, uv, density=1, shade=None, uvh=None):
        self.name, self.uv, self.uvh, self.D = name, uv, uvh or uv, density
        self.bones, self.cubes = {}, []
        self.ns = uuid.uuid5(uuid.UUID('6f1d3c1e-0000-4000-8000-000000000001'), name)
        self.shade = shade or {}; self.pad = 0                                   # pad: 部品の間の余白 (透明な縁に隣の色がにじむのを防ぐ)
    def uid(self, s): return str(uuid.uuid5(self.ns, s))
    def bone(self, name, parent, origin, rot=(0, 0, 0)):
        self.bones[name] = dict(name=name, parent=parent, origin=[round(v, 4) for v in origin], rot=list(rot))
    def C(self, b, name, a, z, paint, rot=(0, 0, 0), origin=None, inflate=0.0, mirror_of=None, dens=None):
        a, z = [round(v, 4) for v in a], [round(v, 4) for v in z]
        assert all(q > p for p, q in zip(a, z)), name
        self.cubes.append(dict(bone=b, name=name, a=a, z=z, paint=paint, rot=list(rot), origin=[float(v) for v in (self.bones[b]['origin'] if origin is None else origin)], inflate=inflate, mirror_of=mirror_of, dens=dens or self.D))
    def S(self, b, name, a, z, paint, rot=(0, 0, 0), origin=None, **k):
        """左右対称に2つ。引数は +X (右) 側。b が 'x_right' なら左側は 'x_left' に入れる。
        左側は右側のテクスチャを鏡写しで共有する。"""
        o = origin or (self.bones[b]['origin'])
        self.C(b, name + '_r', a, z, paint, rot, o, **k)
        bl = b.replace('right', 'left')
        self.C(bl, name + '_l', (-z[0], a[1], a[2]), (-a[0], z[1], z[2]), paint, (rot[0], -rot[1], -rot[2]), (-o[0], o[1], o[2]), mirror_of=len(self.cubes) - 1, **k)

    @staticmethod
    def size(c): return [round(q - p, 4) for p, q in zip(c['a'], c['z'])]
    def pack(self):
        cs, U = self.cubes, self.uv
        order = sorted((i for i in range(len(cs)) if cs[i]['mirror_of'] is None), key=lambda i: (-math.ceil(self.size(cs[i])[1] + self.size(cs[i])[2]), -self.size(cs[i])[0]))
        sky = [0] * U
        for i in order:
            w, h, d = self.size(cs[i]); W, H = math.ceil(2 * (w + d)) + self.pad, math.ceil(h + d) + self.pad
            y, x = min((max(sky[x:x + W]), x) for x in range(U - W + 1))
            assert y + H <= self.uvh, 'テクスチャに入りきらない: ' + cs[i]['name']
            cs[i]['uv'] = (x, y); sky[x:x + W] = [y + H] * W
        for c in cs:
            if c['mirror_of'] is not None: c['uv'] = cs[c['mirror_of']]['uv']
        print('UV 使用高さ', max(sky), '/', self.uvh)
    def paint(self):
        NW, NH = self.uv * self.D, self.uvh * self.D
        img = np.zeros((NH, NW, 4), np.uint8); lit = np.zeros_like(img)
        for n, c in enumerate(self.cubes):
            if c['mirror_of'] is not None: continue
            D = c['dens']; k = self.D // D                                            # D: このキューブの塗りの細かさ
            w, h, d = self.size(c); u, v = c['uv']; (x0, y0, z0), (x1, y1, z1) = c['a'], c['z']
            F = dict(
                east=(u, v + d, d, h, lambda s, t: (x1, y1 - t, z1 - s)), north=(u + d, v + d, w, h, lambda s, t: (x1 - s, y1 - t, z0)),
                west=(u + d + w, v + d, d, h, lambda s, t: (x0, y1 - t, z0 + s)), south=(u + 2 * d + w, v + d, w, h, lambda s, t: (x0 + s, y1 - t, z1)),
                up=(u + d, v, w, d, lambda s, t: (x1 - s, y1, z1 - t)), down=(u + d + w, v, w, d, lambda s, t: (x1 - s, y0, z0 + t)))
            for f in ('up', 'down', 'south', 'west', 'east', 'north'):     # 端数サイズで重なるドットは見える面を優先
                fu, fv, fw, fh, pos = F[f]
                px, py = int(math.floor(fu * D + 1e-6)), int(math.floor(fv * D + 1e-6))
                W, H = int(math.ceil((fu + fw) * D - 1e-6)) - px, int(math.ceil((fv + fh) * D - 1e-6)) - py
                for j in range(H):
                    for i in range(W):
                        q = Q(); q.face, q.i, q.j, q.w, q.h, q.n, q.name = f, i, j, W, H, n, c['name']
                        q.x, q.y, q.z = pos(min(fw, max(0, (px + i + .5) / D - fu)), min(fh, max(0, (py + j + .5) / D - fv)))
                        col = c['paint'](q)
                        if col is None: continue
                        s = np.s_[(py + j) * k:(py + j + 1) * k, (px + i) * k:(px + i + 1) * k]; al = c.get('alpha', 255); img[s] = (*mul(col[:3], self.shade.get(f, 1)), al(q) if callable(al) else al)   # alpha: 半透明 (値か、ドットごとの関数)
                        lit[s] = 0 if len(col) < 4 else img[s] if col[3] >= 1 else (*mul(img[(py + j) * k, (px + i) * k, :3], col[3]), 255)                    # 4つ目の値がある色は光るドット (1 未満は薄い光)
        self.lit = Image.fromarray(lit) if lit.any() else None
        return Image.fromarray(img)
    def save(self, folder, animations=()):
        self.pack(); tex = self.paint(); buf = io.BytesIO(); tex.save(buf, 'PNG', optimize=True)
        open(os.path.join(folder, self.name + '_texture.png'), 'wb').write(buf.getvalue())
        if self.lit: self.lit.save(os.path.join(folder, self.name + '_glow.png'), optimize=True)
        els = []
        for c in self.cubes:
            w, h, d = self.size(c); u, v = c['uv']
            fc = dict(north=[u + d, v + d, u + d + w, v + d + h], east=[u, v + d, u + d, v + d + h], south=[u + 2 * d + w, v + d, u + 2 * d + 2 * w, v + d + h],
                      west=[u + d + w, v + d, u + 2 * d + w, v + d + h], up=[u + d + w, v + d, u + d, v], down=[u + d + 2 * w, v, u + d + w, v + d])
            els.append(dict(name=c['name'], box_uv=True, rescale=False, locked=False, render_order='default', allow_mirror_modeling=True, autouv=0, color=0,
                            **{'from': c['a']}, to=c['z'], inflate=c['inflate'], origin=c['origin'], rotation=c['rot'], uv_offset=list(c['uv']), mirror_uv=c['mirror_of'] is not None and not c.get('same'),
                            faces={k: dict(uv=r, texture=0) for k, r in fc.items()}, type='cube', uuid=self.uid('cube/' + c['name'])))
        assert len({e['name'] for e in els}) == len(els), '名前が重複'
        def node(n):
            b = self.bones[n]
            return dict(name=n, origin=b['origin'], rotation=b['rot'], color=0, uuid=self.uid('bone/' + n), export=True, mirror_uv=False, isOpen=n in ('root', 'body'), locked=False,
                        visibility=True, autouv=0, children=[node(m) for m in self.bones if self.bones[m]['parent'] == n] + [self.uid('cube/' + c['name']) for c in self.cubes if c['bone'] == n])
        json.dump(dict(meta=dict(format_version='4.10', model_format='modded_entity', box_uv=True), name=self.name, model_identifier='', modded_entity_version='1.17',
                       modded_entity_flip_y=True, visible_box=[5, 7, 3], variable_placeholders='', resolution=dict(width=self.uv, height=self.uvh), elements=els, outliner=[node('root')],
                       textures=[dict(name=self.name + '_texture.png', id='0', width=self.uv * self.D, height=self.uvh * self.D, uv_width=self.uv, uv_height=self.uvh, render_mode='default', visible=True, internal=True,
                                      saved=True, uuid=self.uid('texture'), source='data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode())],
                       animations=list(animations)), open(os.path.join(folder, self.name + '.bbmodel'), 'w'), ensure_ascii=False)
        print('キューブ', len(els), 'ボーン', len(self.bones))
