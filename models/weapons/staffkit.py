"""杖用: ひな形に炎のボーン staff_flame を足す make_rig() と、炎がいつも真上へ昇るように焼き込む Staff。
杖の頭が武器の前 (-Z)、輪の口が開く側が +Y、灯籠の下がる側が -Y。staff_flame は火の玉のまんなかが軸で、+Y が炎の昇る向き。速く振ると後ろへなびく"""
import base64, io
from PIL import Image, ImageDraw
from movekit import *
from swimkit import Q
WO = np.array([-6., 13, 0]); ORB = np.array([0, 0, -19.3]); BUTT = 10.6; TIP = 26.3; RISE = 60.                    # 握りから: 火の玉, 石突 (後ろへ), 頭の先。RISE: 炎の昇る速さ (1秒の長さ)
def make_rig(src, out, name):
    d = json.load(open(src)); d['name'] = d['model_identifier'] = name; u = lambda s: str(uuid.uuid5(NS, name + '/' + s)); im = Image.open(io.BytesIO(base64.b64decode(d['textures'][0]['source'].split(',')[1]))).convert('RGBA'); z = im.width // d['resolution']['width']; D = ImageDraw.Draw(im)
    drop = {e['uuid'] for e in d['elements'] if e['name'].startswith('weapon_')}; d['elements'] = [e for e in d['elements'] if e['uuid'] not in drop]; ids = dict(weapon=[], staff_flame=[]); D.rectangle([120 * z, 0, 256 * z, 128 * z], fill=(0, 0, 0, 0))
    for k, (b, a, e1, c) in enumerate((('weapon', (-7, 12, -13), (-5, 14, 3), '#3a2c3f'), ('weapon', (-7, 12, 3), (-5, 14, 10), '#48b8dc'), ('weapon', (-7, 7, -24), (-5, 9, -15), '#77707c'), ('weapon', (-7, 8, -26), (-5, 18, -24), '#77707c'), ('weapon', (-7, 9, -15), (-5, 18, -13), '#77707c'), ('staff_flame', (-8, 11, -21), (-4, 17, -17), '#3cecee'))):
        U = [64 * (k % 4), 64 + 32 * (k // 4)]; w, h, l = (e1[i] - a[i] for i in range(3)); D.rectangle([U[0] * z, U[1] * z, (U[0] + 2 * (w + l)) * z - 1, (U[1] + l + h) * z - 1], fill=c); e = dict(name=f'{b}_{k}', type='cube', uuid=u(f'c{k}'), box_uv=True, uv_offset=U, origin=[-6, 13, 0]); e['from'], e['to'] = list(a), list(e1); d['elements'].append(e); ids[b].append(e['uuid'])
    def walk(n):
        if n['name'] == 'weapon': n['children'] = ids['weapon'] + [dict(name='staff_flame', uuid=u('bone'), origin=[float(v) for v in (WO + ORB).round(3)], export=True, visibility=True, isOpen=True, children=ids['staff_flame'])]; return
        [walk(c) for c in n['children'] if isinstance(c, dict)]
    [walk(n) for n in d['outliner']]; b = io.BytesIO(); im.save(b, 'PNG'); d['textures'][0]['source'] = 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode(); json.dump(d, open(out, 'w'), ensure_ascii=False)
class Staff(Free):
    SHOWN = ('right_arm', 'weapon', 'left_arm')
    def held(self, o):
        """姿勢 o での weapon の世界の回転と軸の位置"""
        R, p, prev = np.eye(3), np.zeros(3), np.zeros(3)
        for n in ('root', 'body', 'right_arm', 'weapon'):
            c = np.array(self.src.bones[n]['origin'], float); r, m = (o[n][:2] if n in o else (None, None)); p = p + R @ (c - prev + (0 if m is None else m)); R = R if r is None else R @ r; prev = c
        return R, p
    def _bake(self, name, length, loop, fn):
        up = Q if name.startswith('swim_') else np.eye(3); N = max(2, round(length * 120)); dt = length / N; P = []
        for k in range(N + 1): R, p = self.held(fn(k * dt)); P.append(p + R @ ORB)
        P = np.array(P); V = np.diff(P, axis=0) / dt; a = math.exp(-dt / .07); s = np.zeros(3); lag = []
        for v in V: s = s * a + v * (1 - a); lag.append(s)
        lag = np.array([lag[0]] + lag); ez = lambda x: (lambda c: c * c * (3 - 2 * c))(min(1, max(0, x)))
        def full(t):
            o = fn(t); R, _ = self.held(o); v = np.array([np.interp(t / dt, np.arange(N + 1), lag[:, c]) for c in range(3)]) * ez(t / .12) * ez((length - t) / .12); y = up[:, 1]; d = y * RISE - .55 * v; d = d + y * max(0, 14 - float(d @ y)); o['staff_flame'] = (R.T @ turn(y, unit(d)) @ up, None, None); return o
        super()._bake(name, length, loop, full)
