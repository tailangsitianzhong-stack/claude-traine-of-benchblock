"""陽鉄の大剣に重ねる、伸びる炎の刃 (3段階)。座標は大剣と同じ (切っ先 47)。炎は 8 コマの動くテクスチャ。"""
import math, os
import numpy as np
from itemgen import Item, hexc, ramp, rnd
from build_sun_greatsword import M as SWORD, LV
HERE = os.path.dirname(os.path.abspath(__file__)); N = 8
FI = [hexc(h) for h in ('#7a1c08', '#c5380f', '#f0581a', '#ff8f22', '#ffc443', '#ffe88a', '#fffbe0')]              # 炎: 外側の暗い赤 -> 芯の白
TOP = (56, 66, 79)                                                                                # 段階ごとの炎の先の高さ (大剣だけなら 47)

def build(stage):
    top = TOP[stage - 1]; M = Item(f'sun_greatsword_flame_{stage}', tex=128, oy=-43, k=.8, frames=N); ln = top - 44
    def half(y):                                                                                  # 炎の刃の半分の幅: 刃に沿って広がり、切っ先の上で一度ふくらんで細くなる
        if y < 44: return 3.75 + .9 * min(1, max(0, (y - 21) / 9))
        u = (y - 44) / ln; return (4.65 + .5 * math.sin(min(1, u * 2.4) * math.pi)) * max(0, 1 - u ** 1.45)
    def sway(y, f): return 0 if y < 46 else .6 * min(1, (y - 46) / 12) * math.sin((y / 16 - f / N) * 2 * math.pi)         # 上へ流れるゆらぎ
    def tongue(y, f, L, ph): return ((y / L + ph) - f / N * (16 / L)) % 1                          # 舌の中での高さ (0 根元 -> 1 先)。16 進むと元に戻る
    def fire(wide, hot, seed, axis='x', y0=21, body=True):
        """wide: 刃の幅に対する広がり, hot: 芯の明るさ。画素ごとに炎の内外を決める (外は透明)"""
        def paint(q):
            a, y = (q.x, q.y) if axis == 'x' else (q.z, q.y)
            if q.face != ('north' if axis == 'x' else 'west'): return None
            f = q.f; s = 1 if a > sway(y, f) else -1; d = abs(a - sway(y, f)); ph = .37 * seed + (.5 if s > 0 else 0)
            t1, t2 = tongue(y, f, 8, ph), tongue(y, f, 16 / 3, ph * 1.7 + .2); w = half(y) * wide * (1.0 if axis == 'x' else .42); lick = (1.55 * (1 - t1) ** 1.3 + .75 * (1 - t2)) * (1 if axis == 'x' else .5) * min(1, max(.0, (top + 2 - y) / 9)) * min(1, max(.15, (y - y0) / 5))
            e = w * .86 + lick * (.55 + .45 * wide)
            if body: e *= min(1, max(0, (y - y0) / (49 - y0))) ** 1.6                              # 切っ先から湧き出して広がる
            if y > top - 8 and t1 > .72 and rnd(math.floor(y / 8 + ph - f * 2 / N) % 2, seed, s) > .4: e *= .35                  # 先の方は火の粉のように千切れる
            if d > e or e < .3: return None
            if not body and y < 46 and .95 < abs(a) < min(2.9, 2.9 - (y - 41.3) * .6) and not (33.9 < y < 37.9 and abs(a) < 2.2): return None         # 大剣に隠れる所は抜く。中央の割れ目と太陽の後ろには炎を通す
            r = d / e; v = hot * (1 - r ** 1.7) + 1.15 - 1.5 * max(0, (y - 44) / ln) ** 2 + (rnd(math.floor(a * 2 + 60), math.floor(y * 2 - f * 4) % 32, seed) - .5) * .9
            return ramp(FI, max(.2, v))
        return paint
    # ---- 正面から見える炎の板: 奥から手前へ、狭く明るくなる
    M.group = 'flame'; box = M.box; W = 13
    box('fire_back', (0, (21 + top) / 2, 0), (W, top - 21, .1), fire(1.0, 3.6, 1, body=False), light=15)
    t2 = 44 + ln * .84; t3 = 44 + ln * .62
    for s, n in ((-1, 'f'), (1, 'b')):
        box(f'fire_mid_{n}', (0, (37 + t2) / 2, .95 * s), (9.5, t2 - 37, .1), fire(.7, 4.6, 2, y0=36), light=15, like=None if s < 0 else M.cubes[-1]); 
    for s, n in ((-1, 'f'), (1, 'b')):
        box(f'fire_core_{n}', (0, (40 + t3) / 2, 1.5 * s), (5.5, t3 - 40, .1), fire(.36, 5.9, 3, y0=40), light=15, like=None if s < 0 else M.cubes[-1])
    # ---- 横から見える炎の板 (十字に組む)
    top2 = 44 + ln * .92; box('fire_side', (0, (43 + top2) / 2, 0), (.1, top2 - 43, 7), fire(1.0, 5.2, 4, 'z', y0=42), light=15, full=True)
    box('fire_side2', (-2.0, (43 + t3) / 2, 0), (.1, t3 - 43, 5), fire(.75, 4.2, 5, 'z', y0=42), light=15, mirror=True, full=True)
    return M

if __name__ == '__main__':
    for s in (1, 2, 3): M = build(s); M.follow(SWORD); M.save(f'{HERE}/sun_greatsword_flame')
