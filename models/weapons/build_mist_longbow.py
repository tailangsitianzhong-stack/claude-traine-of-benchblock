"""霧の長弓 (引き具合ごとの7段階 + まわりの霧の輪)。使い方: python3 build_mist_longbow.py
mist_longbow = 矢なし、mist_longbow_pull_0〜5 = 矢をつがえて引く段階 (弓がしなり、弦が折れる)、mist_longbow_aura = 重ねて描く霧の輪。段階のテクスチャは mist_longbow.png を共用する。
座標: 上の先が +Y、弦の側が +X、矢の飛ぶ向きが -X。y=0 が弓のまんなか、x=0 が握り。絵の寸法は、弦の両端の間を 33 として測った"""
import os
from itemgen import *
HERE = os.path.dirname(os.path.abspath(__file__)); GRIP, TPS, FPS = -3.9, .6, .42; NOCK = np.array([7.6, .4]); PULL = [0, 2, 4, 6, 8, 10]; SHAFT = 22.5
R = lambda s: [hexc(h) for h in s.split()]
BONE = R('#4e433c #7d7066 #a59a8e #c6bcb0 #e0d8cc'); EMB = R('#6b2c12 #a94d1b #d4712a #ee9a49 #ffc57a'); MIST = R('#b9694a #dc9168 #f2b388 #fbd2a8 #ffeccb'); FIRE = R('#c5521a #ee8428 #ffb53f #ffdc70 #fff5c2'); WOOD = R('#2c1f1a #57433a #7f675b #a18878 #bda694'); LEA = R('#120d0c #211917 #342824 #4b3a33 #64504a'); BRZ = R('#2a1812 #553021 #7d4a2c #a86c3c'); IRON = R('#15161f #2a2b39 #434557 #676a80')
nz = lambda q, k=0: rnd(q.i, q.j, q.n, k) - .5
FACE = dict(up=.7, down=-.9, west=-.75, east=-.75, north=0, south=0)
def mat(P, v, a=1.0, streak=0): return lambda q: ramp(P, v + nz(q) * a + FACE[q.face] + streak * (rnd(q.i if q.h > q.w else q.j, 7, q.n) - .5))
def fire(v): return lambda q: ramp(FIRE, v + nz(q) * 1.3 + (rnd(q.i // 2, q.j // 2, q.n, 5) - .5) * 1.1)
def bone(v):                                                       # 骨: 弦の側と下の縁が濃い茶色 (筋どうしの境目が見える)
    def f(q):
        e = q.face in ('north', 'south') and (q.lx > q.sx / 2 - .42 or (q.ly < -q.sy / 2 + .42 if q.y > 0 else q.ly > q.sy / 2 - .42)); return ramp(BONE, v - 1.75 + nz(q) * .8) if e else ramp(BONE, v + .35 + nz(q) * .9 + FACE[q.face] + (rnd(q.i, 7, q.n) - .5) * .7)
    return f
def flame(q):                                                            # 根元は濃い橙、中ほどが黄色く光り、先は桃色の霧
    y = abs(q.y); w = nz(q) * 1.0 + (rnd(q.i // 2, q.j // 2, q.n, 5) - .5) * 1.2; c = 1 - min(1, math.hypot((y - 11.8) / 3.2, (q.x + .7) / 2.2))
    return ramp(MIST, 2.0 + (y - 15) * .25 + w * .8 + 2 * max(0, c)) if y + w * 1.1 > 14.6 - 3 * max(0, q.x * -.5 - .6) and y > 12 else ramp(FIRE, .9 + 3.2 * c + w * .8)
def riser(q):                                                            # 握り: 上下が黒革、間が木肌
    if q.y > 1.5 or q.y < -2.6: return ramp(LEA, 1.7 + nz(q) + (-1.2 if q.j % 3 == 2 else .3) + FACE[q.face] * .5)
    return ramp(WOOD, 2.5 + nz(q) * .9 + FACE[q.face] + (rnd(q.i, 3, 1) - .5) * 1.6)
def orb(q):                                                              # 渦を巻く火の玉
    if q.face not in ('north', 'south'): return ramp(FIRE, 1.6 + nz(q) * 1.4)
    x, y = q.x - .9, q.y - .4; r = math.hypot(x, y); a = math.atan2(y, x); return ramp(FIRE, 1.0 + nz(q) * .5) if r > 1.62 or r < 1.45 and math.sin(a - r * 3.6 + .6) > .55 else ramp(FIRE, 4.4 - r * 1.1 + nz(q) * .7)
def lamp(q):
    if q.face in ('up', 'down'): return ramp(IRON, 1.2 + nz(q))
    if q.i in (0, q.w - 1) or q.j in (0, q.h - 1): return ramp(BRZ, 1.2 + nz(q) * 1.2)
    r = math.hypot((q.i + .5) / q.w - .5, (q.j + .5) / q.h - .5); return ramp(FIRE, 4.3 - r * 5 + nz(q) * .5)
def link(q): return ramp(IRON, 1.6 + nz(q) + FACE[q.face]) if q.w < 3 or q.i in (0, q.w - 1) or q.j in (0, q.h - 1) else IRON[0]
def cord(q): return ramp(FIRE, 2.0 + 1.5 * math.sin(q.j * .55 + 1) + nz(q) * .9)
class Bow(Item):
    master = None
    def __init__(self, name, k=None): super().__init__(name, tex=128, D=2, oy=8); self.phi = 0 if k is None else math.radians(9.5) * PULL[k] / 10
    def bend(self, p):
        """弓のしなり: 腕の付け根 (|y|=7) から先ほど大きく、弦の側へ回す"""
        x, y = p; s = 1 if y > 0 else -1; u = max(0, (abs(y) - 7) / 15); a = self.phi * u; X, Y = x, abs(y) - 7
        return (x, y) if u == 0 else (X * math.cos(a) + Y * math.sin(a), s * (7 - X * math.sin(a) + Y * math.cos(a))), -s * math.degrees(a) * 1.5
    def b(self, name, x, y, w, h, d, paint, rot=0, z=0, **kw):
        q, a = self.bend((x, y)) if abs(y) > 7 else ((x, y), 0); return self.box(name, (*q, z), (w, h, d), paint, rot=rot + a, **kw)
    def stairs(self, name, P, pad, d, paint, s=1, step=1.1, **kw):
        """折れ線 P に沿って、まっすぐな向きの箱を階段状に並べる (絵のドットの段)"""
        P = np.array(P, float); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; n = max(2, round(L[-1] / step)); at = [[np.interp(L[-1] * k / n, L, P[:, c]) for c in (0, 1)] for k in range(n + 1)]
        for k, (a, b) in enumerate(zip(at, at[1:])): p = pad(k / (n - 1)) if callable(pad) else pad; self.b(f'{name}_{k}', (a[0] + b[0]) / 2, s * (a[1] + b[1]) / 2, abs(a[0] - b[0]) + p, abs(a[1] - b[1]) + p, d, paint, **kw)
    def build(self):
        if Bow.master is None: Bow.master = {}; img = super().build(); Bow.master = {c['name']: c['uv'] for c in self.cubes}; Bow.img = img; return img
        for c in self.cubes: c['uv'] = Bow.master[c['name']]
        print(self.name, 'キューブ', len(self.cubes)); return Bow.img
def ringy(M, name, c, r, w, h, spans, n, paint, light=9):
    """y 軸のまわりの輪 (弓の軸を囲む)。spans: 残す角度の範囲 [(始め, 終わり)]、0=+X, 90=奥 (-Z)"""
    for k in range(n):
        a = 360 * (k + .5) / n
        if not any(p <= a <= q or p <= a - 360 <= q for p, q in spans): continue
        t = math.radians(a); M.box(f'{name}_{k}', (c[0] + math.cos(t) * r, c[1] + (.12 if k % 2 else -.12), c[2] - math.sin(t) * r), (w * (1, .8)[k % 2], h, 2 * r * math.tan(math.pi / n) + .35), paint, rot=(a + 180) % 360 - 180, axis='y', light=light)
def bow(name, k=None):
    M = Bow(name, k); arrow = k is not None
    # ---- 握り
    M.b('riser', .35, -.4, 2.7, 7.0, 2.1, riser)
    for s, n in ((1, 'up'), (-1, 'dn')):
        M.b(f'neck_{n}', .25, s * 5.4, 2.4, 4.0, 1.9, mat(WOOD, 2.2, 1.0, 1.4)); M.b(f'collar_{n}', .4, s * 3.45, 4.0, .95, 2.9, mat(BONE, 2.9, .9), rot=s * 3); M.b(f'horn_{n}', 2.15, s * 3.8, .55, 1.5, 2.5, mat(BONE, 3.2, .8)); M.b(f'horn2_{n}', -1.35, s * 3.65, .5, 1.2, 2.5, mat(BONE, 2.5, .8))
        M.b(f'wrap1_{n}', .2, s * 6.15, 3.5, 1.1, 2.7, mat(LEA, 2.0, 1.3), rot=s * 13); M.b(f'wrap2_{n}', .55, s * 4.75, 3.0, .75, 2.55, mat(LEA, 1.6, 1.3), rot=-s * 9)
        # ---- 弓の腕。骨の太い筋、内側の筋、外側の燃える帯、巻きひげ、羽
        M.stairs(f'rib_{n}', [(-.9, 6.6), (-.6, 8.6), (-.2, 10), (.5, 11.4), (1.4, 12.6), (2.5, 13.5), (3.8, 14.2), (5.1, 14.9), (6.3, 15.7), (7.4, 16.6), (8.3, 17.6), (8.9, 18.8), (9.1, 20), (9.0, 21.9)], lambda u: 1.0 - .22 * u, 1.9, bone(3.1), s, 1.15)
        M.stairs(f'inn_{n}', [(.5, 6.6), (.8, 8.6), (1.15, 10), (1.8, 11.2), (2.8, 12.0), (3.7, 12.4)], .85, 1.5, bone(2.5), s, 1.1)
        M.stairs(f'emb_{n}', [(3.6, 15.3), (5.1, 16.2), (6.1, 17), (6.9, 18), (7.5, 19), (8.1, 20.4)], 1.0, 1.35, mat(EMB, 2.4, 1.5), s, 1.05, light=5)
        M.stairs(f'curl_{n}', [(.7, 13.4), (1.4, 14.7), (2.2, 15.7), (3.1, 16.6), (3.8, 17.5), (3.9, 18.7)], lambda u: .95 - .3 * u, .9, mat(MIST, 1.7, 1.6), s, 1.1, light=8); M.b(f'curl_{n}_tip', 3.35, s * 19.1, .9, .7, 1.0, mat(MIST, 2.3, 1.2), light=8)
        for j, (x0, x1, y, h, P, v) in enumerate(((2.8, 6.7, 13.3, .75, EMB, 2.6), (2.6, 6.2, 12.45, .75, BONE, 3.0), (2.5, 5.2, 11.65, .6, EMB, 1.6), (2.0, 3.9, 10.9, .6, EMB, 2.7), (1.5, 2.2, 9.4, 1.9, EMB, 2.4))): M.b(f'plume{j}_{n}', (x0 + x1) / 2, s * y, x1 - x0, h, (1.5, 1.2, .95, .7, .9)[j], mat(P, v, 1.3), rot=s * (7 if j < 4 else -12), light=0 if P is BONE else 5)
        # ---- 燃え上がる炎と霧
        for j, (x, y, w, h, d) in enumerate(((-2.2, 8.9, .95, 2.0, 1.5), (-1.4, 9.7, 1.0, 3.0, 1.9), (-.9, 11.9, 1.9, 2.3, 1.6), (-.5, 13.9, 2.4, 2.1, 1.2), (-1.7, 13.4, 1.0, 1.7, .9), (-.2, 15.6, 1.8, 1.7, 1.0), (.2, 17.0, 1.2, 1.4, .8), (.85, 17.9, .7, 1.1, .6), (-.4, 18.2, .6, .7, .6), (-2.6, 14.9, .6, .7, .5))): M.b(f'flame{j}_{n}', x, s * y, w, h, d, flame, light=13)
        # ---- 先端の巻きと鉄の当て板
        M.b(f'tip_{n}', 8.35, s * 22.35, 1.7, .75, 1.7, mat(BONE, 3.3, .9)); M.b(f'hook_{n}', 7.4, s * 21.8, .95, 1.15, 1.6, mat(BONE, 2.6, .9)); M.b(f'plate_{n}', 9.75, s * 19.6, .6, 2.7, 1.5, mat(LEA, 3.0, 1.2))
        ringy(M, f'halo_{n}', (-1.4, s * 8.0, 0), 4.6, .95, .7, [(100, 262), (290, 340)], 14, mat(MIST, 2.7, 1.3))
    for j, (w, h, d) in enumerate(((2.55, 2.55, 3.3), (3.5, 1.6, 2.9), (1.6, 3.5, 2.95))): M.b(f'orb{j}', .9, .4, w, h, d, orb, light=15, D=3)
    for j, (x, y, w, z) in enumerate(((-1.5, .3, 1.1, .5), (-2.2, -.4, .75, -.4), (3.1, .9, .9, -.5), (3.6, .1, .6, .5))): M.b(f'puff{j}', x, y, w, w * .9, w, mat(MIST, 2.6, 1.2), z=z, light=11)
    # ---- 弦と提灯。上の提灯は先端の当て板から、下の提灯は弦から下がる
    N = NOCK + [0 if k is None else PULL[k], 0]; T = [np.array(M.bend((7.5, s * 16.7))[0]) for s in (1, -1)]
    for n, a in zip(('up', 'dn'), T): M.seg(f'string_{n}', a, N, .62, .62, cord, ext=(.3, .22), light=15, D=2)
    if arrow: M.box('string_grip', (N[0] + .1, N[1], 0), (.9, 1.5, .9), mat(LEA, 2.6, 1))
    def lantern(n, x, y):
        """(x, y) から真下へ、鎖2つと提灯"""
        for j in range(2): M.box(f'link{j}_{n}', (x, y - .75 - 1.25 * j, 0), ((.8, 1.5, .28), (.28, 1.5, .8))[j], link, D=4)
        M.box(f'cap_{n}', (x, y - 3.0, 0), (1.45, .8, 1.45), mat(BRZ, .9, 1)); M.box(f'lamp_{n}', (x, y - 4.45, 0), (2.5, 2.5, 2.5), lamp, light=15, D=3.2); M.box(f'foot_{n}', (x, y - 5.8, 0), (2.2, .35, 2.2), mat(BRZ, .8, 1))
    p = M.bend((9.9, 18.4))[0]; lantern('a', p[0] + .25 + (0 if k is None else .06 * PULL[k]), p[1]); f = (T[1][1] + 11.7) / (T[1][1] - N[1]); x = T[1][0] + (N[0] - T[1][0]) * f; M.box('hanger', (x + .75, -11.75, 0), (1.9, .35, .5), mat(IRON, 1.8, 1)); lantern('b', x + 1.6, -11.7)
    # ---- 矢: 炎の矢じり、光る軸、霧の羽
    if arrow:
        t = N[0] - SHAFT; y = N[1]; M.box('shaft', ((t + 1.5 + N[0]) / 2, y, 0), (SHAFT - 1.5, .5, .5), mat(EMB, 3.0, 1.4), light=13)
        for j, (x, w, h) in enumerate(((.5, 1.0, .5), (1.4, 1.1, 1.3), (2.4, 1.1, 2.3), (3.3, .8, 1.3))): M.box(f'head{j}', (t + x, y, 0), (w, h, .55), fire(3.3 - .35 * j), light=15); M.box(f'headz{j}', (t + x, y, 0), (w * .96, .5, h * .96), fire(3.1 - .35 * j), light=15)
        for j, (x, w, h) in enumerate(((4.9, 1.0, 1.2), (3.8, 1.3, 2.3), (2.5, 1.3, 2.7), (1.35, 1.0, 1.8))): M.box(f'vane{j}', (N[0] - x, y, 0), (w, h, .4), mat(MIST, 2.4, 1.6), light=10); M.box(f'vanez{j}', (N[0] - x, y, 0), (w * .96, .4, h * .96), mat(MIST, 2.0, 1.6), light=10)
    return M
def aura():
    M = Item('mist_longbow_aura', tex=64, D=2, oy=8); pt = mat(MIST, 2.4, 1.4); ringy(M, 'ring', (2.6, -1.2, 0), 12.2, 1.9, 1.0, [(-78, 38), (112, 222)], 22, pt); ringy(M, 'wisp', (2.6, -.4, 0), 10.6, .8, .6, [(-46, 12), (140, 200)], 20, mat(MIST, 3.3, 1))
    for j, (x, y, z, s) in enumerate(((-6.2, 5.2, 2, 1.4), (-4.4, 3.9, -3, .6), (-8.3, 2.5, 4, .8), (-7.4, -5.5, -3, 1.0), (-5.6, -7.2, 3, 1.5), (13, 3.2, 3, 1.4), (10.8, 2, -4, .6), (11.1, -8, 2, 1.5), (15.4, -4.6, -3, .9), (4.0, 7.6, 5, .6), (4.4, -5.4, -5, .7), (11.0, 5.4, -3, .5))): M.box(f'ember{j}', (x, y, z), (s, s, s), mat(EMB if s > .75 else MIST, 2.7, 1.3), light=12)
    return M
def holds(M):
    M.displays(GRIP, tp=TPS, fp=FPS, ground=.36, fixed=.42, shelf=.33, gui=(12, -22, -45), tprot=(0, -90, 0), fprot=(0, -78, 6), fphand=(.2, .6, -.4))
    for s in ('thirdperson', 'firstperson'): d = M.display[s + '_righthand']; x, y, z = d['rotation']; M.display[s + '_lefthand'] = dict(d, rotation=[x, y + 180, -z])      # ゲームが左手で左右を反転するので、矢が前を向くように裏返しておく
if __name__ == '__main__':
    first = bow('mist_longbow_pull_5', 5); L = [first] + [bow(f'mist_longbow_pull_{k}', k) for k in range(5)] + [bow('mist_longbow'), aura()]; holds(L[-2])
    F = HERE + '/mist_longbow'; os.makedirs(F, exist_ok=True)
    for M in L:
        M.display = L[-2].display; M.save(F)
        if 'pull' in M.name:                                              # 段階のモデルは、矢なしのモデルのテクスチャを使う
            f = f'{F}/{M.name}.bbmodel'; d = json.load(open(f)); d['textures'][0]['name'] = 'mist_longbow.png'; json.dump(d, open(f, 'w'), ensure_ascii=False); os.remove(f'{F}/{M.name}.png')
