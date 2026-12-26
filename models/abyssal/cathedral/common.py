"""冥魂の大聖堂: 石は黒曜、法衣は暗い藤色、金は白銀、ガラスは冥魂の炎。石と法衣は元は同じ色なので、石の塗りだけ別の色の並びを見る写しに差し替える"""
import os, sys, types
sys.path[:0] = [os.path.dirname(os.path.dirname(os.path.abspath(__file__))), os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'abyss_cathedral')]
from mob import *
import mob
import cathedral as C_
STONE = hx('#0e0a18 #191228 #241b38 #342850 #443562 #574679 #7262a0 #9d90c4'); GL0 = {k: list(v) for k, v in C_.GL.items()}
def restone(f, **k): g = types.FunctionType(f.__code__, dict(C_.__dict__, WH=STONE, **k), f.__name__, f.__defaults__, f.__closure__); return g
C_.mbl = restone(C_.mbl); C_.flute = restone(C_.flute, mbl=C_.mbl)
def cath(script):
    M = load('abyss_cathedral', script, 'cathedral'); g = mob.G
    for P, c in ((g.WH, '#241d36 #352c4c #4b4066 #655884 #8476a6 #a598c6 #c8bce2 #e9e1f7'), (g.LD, '#07060d #0e0b18 #191426 #272036 #393150 #544a70 #8f86ae'), (g.AU, '#262432 #48465a #72708a #9e9cb5 #c6c4da #e8e6f4 #fcfbff'), (g.IRN, '#0d0b14 #181522 #282437 #3e3a52 #5d5976 #8b87a6 #cfccE2'), (g.WAX, '#3a2f50 #574970 #796a94 #9c8db6 #c0b3d8 #e4dcf4')): P[:] = hx(c)
    for k, lo, hi in (('r', .08, .9), ('b', 0, 1.), ('v', .05, .95), ('y', .2, 1.), ('w', .25, 1.)): fit(g.GL[k], FL, lo, hi)
    return M
