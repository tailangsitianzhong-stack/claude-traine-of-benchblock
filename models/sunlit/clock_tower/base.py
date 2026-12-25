"""陽光の時計塔: 歯車の時計塔 (models/clock_tower) の敵を陽光の姿にする時の、色と金具の決まり"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import sunlit as U
from sunlit import *
HERE = os.path.dirname(os.path.abspath(__file__))
PAL = dict(GD=GOLD, ST=PLAT, CO=[(116, 60, 32), (164, 92, 48), (214, 132, 74), (240, 176, 112), (255, 220, 170)], CL=RED, DS=[(48, 47, 56), (74, 73, 84), (104, 102, 114), (138, 134, 146), (180, 175, 186)],
           BK=[(44, 42, 46), (70, 67, 71), (102, 98, 101), (142, 137, 137), (190, 185, 180)], LR=[(74, 38, 30), (114, 62, 46), (154, 90, 66), (190, 122, 90)], LB=[(70, 44, 28), (108, 72, 44), (146, 102, 62), (182, 134, 86)], CU=[(40, 98, 92), (62, 140, 128), (98, 182, 166), (150, 220, 202), (206, 246, 232)])
def base(name, build, uvh=None, pal={}, pre=None):
    T = prepare(('clock_tower', 'clock'), {**PAL, **pal}, {name: uvh}); sg = T.SG; met0, trim0 = T.met, T.trim
    T.met = met = lambda cs=T.CO, *a, **k: met0(GOLD if cs is sg else cs, *a, **k)                                   # 石の色だった金具は黄金に
    T.trim = lambda inner, cs=T.GD, *a, **k: trim0(inner, GOLD if cs is sg or cs is T.DS else cs, *a, **k)            # 石と鉄の縁取りも黄金に
    if pre: pre(T)
    U.PAINT.update(met=met0, trim=trim0); G = body('clock_tower', build); M = G['M']; M.base = len(M.cubes); return T, G, M
def done(M, fn, after=None): finish(M, HERE, fn, after); print('足した部品', len(M.cubes) - M.base)
