"""冥魂の地下牢: 色の置き換え"""
import os, sys
sys.path[:0] = [os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from mob import *
import mob
def gaol(script):
    M = load('abyss_gaol', script, 'gaol'); g = mob.G
    for P, c in ((g.NV_, '#07050d #0f0a1b #1a132d #281e42 #392c5a #524179 #8474b2'), (g.IRN, '#0d0b14 #181522 #282437 #3e3a52 #5d5976 #8b87a6 #cfccE2'), (g.AU, '#262432 #48465a #72708a #9e9cb5 #c6c4da #e8e6f4 #fcfbff'), (g.VT, '#130620 #210b38 #361352 #531e7e #7431ac #9c55da #d8acff'), (g.HID, '#131020 #242038 #3b3556 #575078 #7b739c #a8a1c6'), (g.CO_, '#0b0813 #15101f #231a34 #34284c #4c3c68'), (g.LTH, '#0f0a14 #1d1524 #32263a #4c3b54 #6c5874'), (g.LV, None)): P[:] = FL if c is None else hx(c)
    return M
