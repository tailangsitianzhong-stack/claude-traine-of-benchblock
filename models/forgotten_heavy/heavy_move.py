"""重装の敵の動きの共通部品"""
import os, sys
sys.path[:0] = [os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'mist_corridor')]
from mist_move import *
BIG = 1.15
one = lambda t: 1
def far(K, name, bones, t):
    """焼き込んだ動きの t での、骨 bones の部品の届く範囲。ゲームの大きさ (1.15 倍) でのマス: (前, 中心からの一番遠い所)"""
    A = K.A; W = A.rig.world(pose_at(ANIMS[name][1], t)); f, r = 0, 0
    for c in K.M.cubes:
        if c['bone'] not in bones: continue
        R, o = W[c['bone']]; Rc = rot(c['rot']); g = np.array(K.M.bones[c['bone']]['origin'], float)
        for k in range(8): p = o + R @ (np.array(c['origin']) + Rc @ (np.array([c['az'[k >> i & 1]][i] for i in range(3)]) - c['origin']) - g); f = max(f, -p[2]); r = max(r, math.hypot(p[0], p[2]))
    return round(f / 16 * BIG, 2), round(r / 16 * BIG, 2)
def hits(K, name, bones, h, want): print('  ', name, '当たり', h, '目標', want, 'マス  (前, 周り) =', [(d, far(K, name, bones, h + d)) for d in (-.05, 0, .05)])
def step(a, b, c, d, side='l', up=2.2, z=-5):
    """a-b で一歩踏みだし (z まで)、c-d で戻す"""
    return {f'f{side}': T((0, 0), (a, 0), (b, z), (c, z), (d, 0), (99, 0)), f'l{side}': lambda t: up * bump(a, a + (b - a) * .4, a + (b - a) * .65, b, t) + .6 * up * bump(c, c + (d - c) * .3, c + (d - c) * .6, d, t)}
