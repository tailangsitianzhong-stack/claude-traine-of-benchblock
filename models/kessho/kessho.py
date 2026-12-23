"""紅い結晶の敵 (kessho) に共通の色・塗り・部品。塗りの仕組みは紫電・熾火と同じで、色を紅に差し替える。"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(HERE); sys.path[:0] = [HERE, TOP, TOP + '/shiden']
from shiden import *
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, TOP]
import ember, crystal, shiden
HERE = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(HERE); sys.path[:0] = [HERE, TOP]
ember.IR = [(42, 40, 46), (70, 68, 76), (102, 100, 109), (138, 136, 146), (184, 183, 192)]                # 灰色の鋼
ember.RU = [(88, 26, 32), (134, 40, 46), (172, 62, 64)]                                                # 鋼に付いた赤い染み
ember.LV = [(96, 10, 22), (160, 20, 34), (214, 38, 48), (246, 74, 70), (255, 142, 122), (255, 228, 208)]     # 紅い光
ember.GO = crystal.GO = [(70, 53, 37), (108, 85, 57), (148, 121, 82), (190, 165, 120)]                       # くすんだ金の縁
ember.LE = crystal.LE = [(46, 32, 30), (72, 50, 42), (100, 72, 56), (130, 97, 74)]
ember.RD = [(56, 15, 28), (88, 24, 38), (120, 36, 48), (152, 54, 62)]                                      # 赤い布
ember.DK = crystal.DK = [(27, 20, 31), (44, 32, 49), (64, 46, 67), (88, 66, 88)]                            # 紫がかった黒い布
ember.VOID = crystal.VOID = (14, 8, 12)
CR = [(112, 16, 30), (164, 26, 42), (208, 46, 57), (238, 96, 96), (255, 182, 172)]                        # 紅い結晶: 根元 -> 先
FL = [(42, 16, 24), (72, 24, 34), (102, 35, 44), (134, 53, 60)]                                         # 赤黒い肉
RK = [(58, 25, 31), (92, 41, 47), (126, 59, 63), (158, 83, 85), (190, 116, 113)]                          # 赤い岩
BS = [(38, 30, 38), (60, 47, 57), (84, 67, 77), (110, 90, 99), (140, 119, 126)]                           # 黒い岩肌
BN = [(86, 70, 62), (130, 110, 94), (172, 152, 130), (210, 194, 172)]                                   # 骨
HN = [(74, 18, 28), (112, 27, 38), (152, 41, 50), (192, 66, 70)]                                        # 角・甲殻
WO = [(44, 27, 31), (70, 43, 45), (98, 61, 59), (130, 87, 79)]                                          # ねじれた木
IR, RU, LV, GO, LE, RD, DK, VOID = ember.IR, ember.RU, ember.LV, ember.GO, ember.LE, ember.RD, ember.DK, ember.VOID
flesh, bone_, horn_, wood_, brass, leather = tone(FL, (2, 2), 1.5), tone(BN, (2, 2), 1.9), tone(HN, (2, 1), 1.6), tone(WO, (1, 3), 1.6), tone(GO, base=1.9), tone(LE, (3, 1), 1.6)

def facet(cs, k=4.0, crack=0.0, lift=0.0, seam=.7, gem=0.0, seed=0, dark=.5):
    """割れ石の面: 不ぞろいの多角形に分け、面ごとに明るさを変える。目地は暗い線。crack: 目地が紅く光る割合  gem: 結晶に置き換わる面の割合"""
    def f(q):
        x, y = (q.i + .5) / k, (q.j + .5) / k; ci, cj = math.floor(x), math.floor(y); L = []
        for a in range(ci - 1, ci + 2):
            for b in range(cj - 1, cj + 2): px, py = a + .15 + .7 * rnd(a + 50, b + 50, q.n, F(q), 61 + seed), b + .15 + .7 * rnd(a + 50, b + 50, q.n, F(q), 62 + seed); L.append((math.hypot(x - px, y - py), a, b, px, py))
        L.sort(); (d1, a, b, px, py), d2 = L[0], L[1][0]; r = rnd(a + 50, b + 50, q.n, F(q), 63 + seed)
        if (d2 - d1) * k < seam and min(q.w, q.h) > 2:
            if crack and noise(q, k * 1.6, 5) < crack: return glowc(1.6 + 2.2 * rnd(q.i, q.j, q.n) * (1 if crack > .3 else .8))
            return ramp(cs, dark + .3 * rnd(q.i, q.j, 3))
        v = 1.7 + lift + (r - .5) * 1.5 + ((py - y) * .9 + (px - x) * .35) + (rnd(q.i, q.j, q.n) - .5) * .25 + (.5 if q.face == 'up' else -.9 if q.face == 'down' else 0)
        return lit(ramp(CR, v + .3)) if gem and rnd(a + 50, b + 50, q.n, F(q), 64) < gem else ramp(cs, v)
    return f
def raw(crack=.25, cs=FL, k=2.6):
    """結晶に侵された肉: 赤黒い地に光る筋"""
    def f(q): return (min(q.w, q.h) > 2 and hot(q, 3, .055, 1 - crack - .2, k)) or tone(cs, (2, 2), 1.5)(q)
    return f
def rcr(M, b, name, p, d, w, L, tip=None, tw=20, sink=.5, dens=None): cryst(M, b, name, p, d, w, L, tip, tw, sink, CR, dens)
def fang(cs=BN): return lambda q: ramp(cs, 2.8 - 1.6 * (q.j / max(1, q.h - 1)) * (q.face != 'up'))
def path(M, b, name, p, segs, paint, sink=.35, mirror=False):
    """折れ曲がった角・枝: segs [(向き, 太さ, 長さ), ...] を順につなぐ。paint(u) -> 塗り (u: 根元 0 〜 先 1)"""
    p = np.array(p, float); n = len(segs); put = M.S if mirror else M.C
    for k, (d, w, L) in enumerate(segs):
        o = [float(v) for v in p]; put(b, f'{name}_{k + 1}', (o[0] - w / 2, o[1] - sink, o[2] - w / 2), (o[0] + w / 2, o[1] + L, o[2] + w / 2), paint(k / max(1, n - 1)), aim(d, 0), o); p = p + unitv(d) * L
    return p
def horned(glow=.0):
    """角の塗り: 根元は暗い甲殻、先は紅い結晶"""
    def g(u):
        def f(q): v = .3 + 3 * u + (rnd(q.i, q.j // 2, q.n) - .5) * .9 + (.5 if edge(q)[0] == 0 else 0) + (.6 if q.face == 'up' else 0); return lit(ramp(CR, v)) if u >= glow else ramp(HN, v + 1)
        return f
    return g
def world(M, b):
    """静止時のボーンの向きと位置"""
    ch = []
    while b: ch.append(b); b = M.bones[b]['parent']
    R, t = np.eye(3), np.zeros(3)
    for n in reversed(ch): o, pa = np.array(M.bones[n]['origin']), M.bones[n]['parent']; t = t + R @ (o - (np.array(M.bones[pa]['origin']) if pa else 0)); R = R @ rot(M.bones[n]['rot'])
    return R, t
def at_world(M, b, p):
    """世界の点 p は、ボーン b の中 (回す前の座標) のどこか"""
    R, t = world(M, b); return R.T @ (np.array(p, float) - t) + np.array(M.bones[b]['origin'])
def shard(M, b, name, p, w, L, r=(0, 0, 0), dens=None):
    """浮いている両側のとがった結晶"""
    x, y, z = p; g = 1 / (dens or M.D); pt = crystal_paint(CR, y - L / 2, y + L / 2); a = max(g, round(w * .5 / g) * g)
    M.C(b, name, (x - w / 2, y - L * .22, z - w / 2), (x + w / 2, y + L * .22, z + w / 2), pt, r, p, dens=dens); M.C(b, name + '_t', (x - a / 2, y - L / 2, z - a / 2), (x + a / 2, y + L / 2, z + a / 2), pt, r, p, dens=dens)
def raise_(M, dy, names):
    """ボーンとその部品を dy だけ持ち上げる (塗りの座標はそのまま)"""
    def sh(p):
        def f(q): q.y -= dy; c = p(q); q.y += dy; return c
        f.cut = getattr(p, 'cut', 0); return f
    for n in names: M.bones[n]['origin'][1] = round(M.bones[n]['origin'][1] + dy, 4)
    for c in M.cubes:
        if c['bone'] in names:
            for k in ('a', 'z', 'origin'): c[k][1] = round(c[k][1] + dy, 4)
            c['paint'] = sh(c['paint'])
def under(M, top):
    """top とその下のボーン"""
    out = [top]
    for n in M.bones:
        if M.bones[n]['parent'] in out: out.append(n)
    return out
SK = '--rest' in sys.argv
def finish(M, fn):
    os.makedirs(f'{HERE}/{M.name}', exist_ok=True); settle(M).save(f'{HERE}/{M.name}', fn(M) if fn and not SK else ())
from bbanim import ik, turn
def limb(M, upper, lower, end, target, pole):
    """2関節の手足の静止時の角度を、先端 end (まっすぐ下げた形での座標) が target に来るように決める。長さが足りないときは近づけるだけ"""
    S, E = (np.array(M.bones[b]['origin'], float) for b in (upper, lower)); end = np.array(end, float); L1, L2 = np.linalg.norm(E - S), np.linalg.norm(end - E); T = np.array(target, float); el, short = ik(S, T, L1, L2, np.array(pole, float)); T = el + unitv(T - el) * L2
    A = turn(unitv(E - S), unitv(el - S)); F_ = turn(unitv(end - E), unitv(T - el)); M.bones[upper]['rot'] = euler(A); M.bones[lower]['rot'] = euler(A.T @ F_)
    if short > .05: print('   届かない', upper, round(short, 2))
    return F_
def seg(M, b, name, p, q, w, t, paint, n=(0, 0, 1), over=.5, dens=None):
    """p から q へ渡す板。w: 幅 (n に直角)  t: 厚み (n の向き)"""
    p, q = (np.array(v, float) for v in (p, q)); d = q - p; L = float(np.linalg.norm(d)); o = [float(v) for v in p]; M.C(b, name, (o[0] - w / 2, o[1] - over, o[2] - t / 2), (o[0] + w / 2, o[1] + L + over, o[2] + t / 2), paint, euler(basis(d, n)), o, dens=dens)
def plume(M, b, name, p, d, w, L, t=1, dens=None, lift=0., cs=CR, n=(0, 0, 1)):
    """刃のような羽: 平たい結晶が先へ細る。面は n を向く"""
    g = 1 / (dens or M.D); o = [float(v) for v in p]; r = euler(basis(d, n)); y0 = o[1] - .5; a = y0
    def f(q):
        u = (q.y - y0) / L; e = edge(q)[0]; v = .2 + lift + 2.3 * u + (.9 if e == 0 else 0) + (rnd((q.i + q.j // 2) // 4, q.j // 6, q.n) - .5) * .7 - (.7 if q.i > q.w // 2 else 0)
        return lit(ramp(cs, v))
    for k, (kw, e) in enumerate([(.75, .3), (1, .62), (.7, .82), (.35, 1)]):
        v = max(g, round(w * kw / g) * g); z = round(L * e / g) * g + o[1]
        if z - a < g: continue
        M.C(b, f'{name}_{k + 1}', (o[0] - v / 2, a - (.01 if k else 0), o[2] - t / 2 + .02 * (k % 2)), (o[0] + v / 2, z, o[2] + t / 2 - .02 * (k % 2)), f, r, o, dens=dens); a = z
def erupt(M, b, at, K, items, dens=None, parent='root'):
    """床から突き出す結晶の束を、at に 1/K の大きさで隠す。items: (x, z, 外への傾き, 太さ, 高さ) [実際の大きさ]"""
    M.bone(b, parent, at); at = np.array(at, float)
    for k, (x, z, tilt, w, h) in enumerate(items): r = math.hypot(x, z) or 1; s = math.tan(math.radians(tilt)); cryst(M, b, f'{b}_{k + 1}', at + np.array([x, -1, z]) / K, (x / r * s, 1, z / r * s), w / K, h * .7 / K, h * .3 / K, 25 * k, .2, CR, dens)
