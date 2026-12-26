"""陽光の重装: 重装の敵 (models/forgotten_heavy) を陽光の姿にする時の、色と金具の決まり"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import sunlit as U
from sunlit import *
HERE = os.path.dirname(os.path.abspath(__file__))
PAL = dict(GD=GOLD, BG=GOLD, CO=[(120, 62, 22), (172, 96, 34), (222, 144, 56), (246, 188, 98), (255, 224, 156)], ST=PLAT, SI=PLAT, MS_=[(86, 84, 26), (132, 128, 36), (178, 168, 54), (218, 204, 88), (246, 236, 146)],
           CU=[(54, 108, 92), (84, 150, 130), (126, 190, 168), (176, 222, 204), (222, 246, 234)], RS=[(132, 66, 16), (198, 112, 28), (244, 170, 56), (255, 212, 112), (255, 240, 190)], WR=[(136, 118, 86), (182, 164, 130), (222, 206, 172), (242, 230, 202), (255, 249, 232)],
           SX=[(136, 108, 70), (180, 150, 104), (218, 190, 142), (240, 220, 178), (255, 244, 214)], RG=[(70, 60, 58), (104, 92, 88), (142, 128, 120), (180, 166, 154), (220, 206, 190)], CL=[(92, 28, 26), (132, 42, 34), (172, 62, 46), (208, 98, 68)])
def base(name, build, pal={}):
    T = prepare(('forgotten_heavy', 'heavy'), {**PAL, **pal}, also=('clock', 'trial', 'mist')); U.PAINT.update(met=T.met, trim=T.trim); G = body('forgotten_heavy', build); M = G['M']; M.base = len(M.cubes); T.snap(M); return T, G, M
def done(M, fn): T = sys.modules['heavy']; T.snap(M); finish(M, HERE, fn); print('足した部品', len(M.cubes) - M.base, '全部で', len(M.cubes))
@wrap
def gilt(p): return U.PAINT['trim'](p, GOLD, 1, lift=.5)
def white(lo=2.4, hi=5.):
    """白く灼けた所: 下ほど (先ほど) 白い"""
    return lambda q: glowc(lo + (hi - lo) * ((q.j + .5) / q.h if q.face not in ('up', 'down') else float(q.face == 'down')) + (rnd(q.i, q.j, q.n) - .5) * .5)
def pool(M, n0):
    """n0 番目から後の部品のうち、同じ大きさの光条はテクスチャを共有する"""
    seen = {}
    for i, c in enumerate(M.cubes[n0:], n0):
        if c['mirror_of'] is not None: continue
        k = (tuple(M.size(c)), c['paint'].__qualname__, c['name'].endswith('t'), ''.join(x for x in c['name'].split('_')[1][:2]))
        if k in seen and c['paint'].__qualname__.startswith('rayp'): c['mirror_of'] = seen[k]; c['same'] = True
        elif k not in seen: seen[k] = i
