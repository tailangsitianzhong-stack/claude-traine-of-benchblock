#!/usr/bin/env python3
"""瓦礫 void_boulder: 大広間の天井から落ち、虚王が投げる石畳の塊。直径 16px、中心は原点 (ゲームで4倍)。動きなし"""
from void import *
import void
from boulder import boulder
void.TALL = 0.
M = VModel('void_boulder', 128, 2, uvh=128); M.bone('root', None, (0, 0, 0)); boulder(M, 'root', (0, 0, 0))
if __name__ == '__main__': finish(M)
