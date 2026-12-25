"""陽光の霧幻の回廊: 霧幻の回廊 (models/mist_corridor) の敵を陽光の姿にする時の、色と金具の決まり"""
import copy, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import sunlit as U
from sunlit import *
HERE = os.path.dirname(os.path.abspath(__file__))
PAL = dict(BG=GOLD, GD=GOLD, RS=[(124, 70, 18), (190, 114, 32), (236, 168, 58), (252, 210, 114), (255, 240, 190)], FX_=[(126, 116, 98), (172, 162, 142), (212, 204, 184), (238, 232, 216), (255, 252, 242)], MC=[(66, 46, 28), (104, 74, 42), (142, 106, 62), (178, 140, 86), (212, 178, 122)],
           SL=[(152, 142, 124), (196, 186, 168), (226, 218, 202), (246, 240, 228), (255, 253, 246)], RB=[(124, 42, 26), (176, 70, 40), (216, 108, 58), (246, 164, 98)], FG=[(44, 48, 32), (68, 74, 48), (94, 100, 66), (124, 130, 88), (158, 162, 116)], SW=[(118, 82, 30), (166, 122, 48), (206, 162, 72), (234, 196, 106), (252, 226, 150)],
           HT=[(138, 116, 78), (184, 162, 116), (220, 200, 154), (242, 228, 190), (255, 248, 224)], HK=[(42, 29, 22), (64, 45, 34), (90, 64, 48), (118, 88, 66), (152, 118, 90)], AN=[(84, 58, 36), (124, 90, 56), (162, 124, 80), (198, 160, 110), (230, 198, 146)], RG=[(60, 57, 60), (88, 83, 86), (122, 115, 116), (158, 150, 148), (198, 190, 184)],
           VL=[(196, 122, 58), (232, 168, 92), (250, 208, 140), (255, 234, 188), (255, 250, 226)], VG=[(122, 100, 84), (162, 136, 114), (198, 170, 142), (226, 202, 172), (246, 230, 204)], SI=PLAT, ST=PLAT, LB=[(66, 42, 26), (102, 68, 40), (138, 96, 58), (174, 128, 80)], LR=[(74, 38, 28), (112, 60, 42), (150, 86, 60), (184, 118, 82)],
           MS_=[(86, 84, 26), (132, 128, 36), (178, 168, 54), (218, 204, 88), (246, 236, 146)])                    # 苔は、陽を受けた金緑に
def medal(M, b, name, c, back=None, art=None, v=4.7):
    """丸い紋章: 完全な太陽 (大きさは元と同じ)。円盤の中は黄金色、輪と光条は白く光る"""
    n = 9; A = np.zeros((n, n, 4), np.uint8); c = np.array(c, float); w = n / M.D
    for j, r in enumerate(FULL[9]):
        for i, k in enumerate(r):
            d = math.hypot(i - 4, j - 4)
            if k != '.' or d < 3.6: A[j, i] = (*ramp(SUNLV, 5 if k == '#' else 3.2), 1) if k != '.' else (*ramp(GOLD, 1.2), 255)
    M.C(b, name, c - [w / 2, w / 2, .25], c + [w / 2, w / 2, .25], picz(A, c, M.D))
def base(name, build, uvh=None, pal={}, pre=None):
    T = prepare(('mist_corridor', 'mist'), {**PAL, **pal}, {name: uvh}, also=('clock', 'trial')); T.medal = medal; U.PAINT.update(met=T.met, trim=T.trim)
    if pre: pre(T)
    G = body('mist_corridor', build); M = G['M']; M.base = len(M.cubes); T.snap(M); return T, G, M
def done(M, fn, after=None): T = sys.modules['mist']; T.snap(M); finish(M, HERE, fn, after); print('足した部品', len(M.cubes) - M.base)
@wrap
def rim(p, v=4.6, side=True):
    """薄衣: 裾と縁が光る"""
    def f(q):
        c = p(q)
        if c is None or q.face not in ('north', 'south', 'east', 'west') or min(q.w, q.h) < 3: return c
        for n in (1, 2):
            r = copy.copy(q); r.j += n; r.y -= n / 2
            if r.j >= q.h or p(r) is None: return glowc(v - 1.5 * (n - 1) + (rnd(q.i, q.j, q.n) - .5) * .5)
        return glowc(3.2 + rnd(q.i, q.j // 2, q.n)) if side and q.i in (0, q.w - 1) and q.w > 4 else c
    f.cut = True; return f
def tip(q):
    """先ほど白く光る (上が先)"""
    u = 1 - (q.j + .5) / q.h if q.face not in ('up', 'down') else 1; return glowc(2.2 + 2.6 * u + (rnd(q.i, q.j, q.n) - .5) * .5)
@wrap
def whiten(p, k=.55):
    """火: 琥珀を白に近い金色へ"""
    def f(q):
        c = p(q); return c if c is None or len(c) < 3 else lit(tuple(int(v + (w - v) * k) for v, w in zip(c[:3], (255, 240, 184))))
    f.cut = getattr(p, 'cut', False); return f
