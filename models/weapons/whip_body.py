"""動く鞭の本体 (Modded Entity)。アイテムの鞭と同じ部品を、まっすぐ伸ばして節ごとのボーンに分ける。
原点が握り、-Z が柄の先。ボーン: root > whip (柄と王冠) > link_1 > … > link_24 > tip"""
import contextlib, io, os
import numpy as np
from movekit import *
from bbgen import Model
from itemgen import Item
import build_verdant_whip as V
K = .85                                                                                           # 手に持った時の大きさ (アイテムの3人称と同じ)
def body(name):
    T = Item('w', D=2); piv = V.straight(T)
    with contextlib.redirect_stdout(io.StringIO()): T.settle()
    M = Model(name, 256, 3, uvh=256); M.bone('root', None, (0, 0, 0)); M.bone('whip', 'root', (0, 0, 0), (-90, 0, 0)); N = len(piv); names = [f'link_{k}' for k in range(1, N)] + ['tip']
    for k, n in enumerate(names): M.bone(n, 'whip' if k == 0 else names[k - 1], (0, piv[k] * K, 0))
    idx = {}
    def paint(c):
        A, Z = c['a'], c['z']
        def f(q): q2 = type('Q', (), {})(); q2.face, q2.i, q2.j, q2.w, q2.h, q2.n, q2.name = q.face, q.i, q.j, q.w, q.h, q.n, q.name; q2.lx, q2.ly, q2.lz = np.array([q.x, q.y, q.z]) / K - (A + Z) / 2; q2.sx, q2.sy, q2.sz = Z - A; q2.x, q2.y, q2.z = q.x / K, q.y / K, q.z / K; r = c['paint'](q2); return (*r, 1) if c['light'] >= 6 else r
        return f
    for c in T.cubes:
        g = c['group']; b = g if g in M.bones else 'whip'; M.C(b, c['name'], c['a'] * K, c['z'] * K, paint(c), rot=(0, 0, c['rot']), origin=np.asarray(c['at'], float) * K, dens=3)
        l = c['like']; me = M.cubes[-1]; idx[id(c)] = len(M.cubes) - 1
        if l is not None and Model.size(M.cubes[idx[id(l)]]) == Model.size(me): me['mirror_of'], me['same'] = idx[id(l)], True
    return M, names, np.array(piv) * K
if __name__ == '__main__':
    import sys
    M, names, piv = body('verdant_whip_body'); M.save(sys.argv[1]); print(len(names), piv.round(1), [c['name'] for c in M.cubes if c['bone'] == 'whip'][-5:])
