"""陽光の試練回廊: 王の試練回廊 (models/trial_corridor) の敵を陽光の姿にする時の、色と金具の決まり"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import sunlit as U
from sunlit import *
HERE = os.path.dirname(os.path.abspath(__file__))
GCO = [(122, 76, 26), (168, 110, 38), (222, 160, 62), (246, 200, 104), (255, 230, 164)]
PAL = dict(GD=GOLD, ST=PLAT, CO=GCO, BZ=[(84, 60, 42), (128, 96, 66), (170, 134, 92), (206, 172, 122), (240, 214, 168)], WR=[(134, 116, 88), (184, 166, 132), (222, 206, 172), (242, 230, 200), (255, 250, 230)],
           GS=[(100, 96, 72), (140, 136, 104), (174, 170, 134), (202, 198, 164), (226, 222, 192)], LP=[(24, 44, 100), (36, 72, 150), (52, 106, 192), (92, 152, 224), (160, 206, 246)], TQ=[(22, 100, 94), (38, 152, 138), (74, 198, 176), (146, 230, 210), (220, 252, 240)],
           SX=[(140, 108, 68), (184, 148, 98), (220, 188, 134), (242, 220, 172), (255, 244, 208)], BN=[(112, 92, 64), (164, 142, 104), (208, 188, 148), (236, 222, 186), (252, 246, 224)], LB=[(70, 44, 28), (108, 72, 44), (146, 102, 62), (182, 134, 86)],
           GR=[(150, 84, 24), (217, 138, 43), (250, 200, 96), (255, 232, 158), (255, 250, 226)], OB=[(26, 26, 33), (44, 44, 54), (66, 66, 80), (96, 96, 112), (138, 138, 156)])
def medal(M, b, name, c, back=None, art=None, v=4.7):
    """丸い紋章: 完全な太陽。円盤の中は黄金色、輪と光条は白く光る"""
    w = 5.5; c = np.array(c, float); M.C(b, name, c - [w / 2, w / 2, .25], c + [w / 2, w / 2, .25], picz(sunart(w / 2, M.D, r=.6, n=8), c, M.D))
def base(name, build, uvh=None, pal={}, pre=None):
    T = prepare(('trial_corridor', 'trial'), {**PAL, **pal}, {name: uvh}, also=('clock',)); T.medal = medal; met0, trim0 = T.met, T.trim
    if pre: pre(T)
    U.PAINT.update(met=met0, trim=trim0); G = body('trial_corridor', build); M = G['M']; M.base = len(M.cubes); return T, G, M
def done(M, fn, after=None): finish(M, HERE, fn, after); print('足した部品', len(M.cubes) - M.base)
