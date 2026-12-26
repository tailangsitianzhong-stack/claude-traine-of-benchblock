"""冥魂の宮殿: 影の体は黒曜、夜会服は冥い藤色、金の仮面は白銀、食べ残された橙の火は冥魂の炎"""
import os, sys
sys.path[:0] = [os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from mob import *
import mob
def pal(script):
    M = load('abyss_palace', script, 'palace'); g = mob.G
    for P, c in ((g.SB, '#05030a #0b0814 #140e22 #1f1634 #2e224a #413262 #685796'), (g.DR, '#12081a #200f2e #351b4b #502c6c #70458c #9669b0 #c0a0d6'), (g.AU, '#262432 #48465a #72708a #9e9cb5 #c6c4da #e8e6f4 #fcfbff'), (g.IRN, '#0d0b14 #181522 #282437 #3e3a52 #5d5976 #8b87a6 #cfccE2'), (g.MR, '#0a0714 #150f28 #2c2148 #4b3c74 #8474b2 #c8bce6 #f2ecff')): P[:] = hx(c)
    fit(g.EM, FL, .05, 1.); return M
