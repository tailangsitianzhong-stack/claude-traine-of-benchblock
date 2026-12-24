#!/usr/bin/env python3
"""砲弾 cannonball: 欠けた太陽の紋章が光る石の弾 (8px)。動きなし。"""
from clock import *
M = Model('cannonball', 64, 2, SH, uvh=32); M.bone('root', None, (0, 0, 0)); M.bone('ball', 'root', (0, 4, 0)); p = stone(0, 0, crack=.3, lift=.1)
f = lambda q: glowc(4.6) if q.face in ('north', 'south', 'east', 'west') and abs(q.y - 4) < 2.25 and abs(q.x if q.face in ('north', 'south') else q.z) < 2.25 and SUN9[math.floor((6.25 - q.y) * 2)][math.floor(((q.x if q.face in ('north', 'south') else q.z) + 2.25) * 2)] == '#' else p(q)
ball(M, 'ball', 'ball', (0, 4, 0), 8, f)
if __name__ == '__main__': finish(M)
