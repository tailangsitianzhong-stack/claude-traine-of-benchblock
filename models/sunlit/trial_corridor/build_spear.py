#!/usr/bin/env python3
"""陽光の投槍の墓守 sunlit_spear_warden: 丸い冠が日輪になって光条が開き、槍の穂先が小さな太陽を抱く。"""
from base import *
T, G, M = base('spear_warden', 'build_spear')
C, S = M.C, M.S; H = G['H']
repaint(M, 'q_tip*', lambda q: glowc(3.4)); repaint(M, 'q_top*', lambda q: glowc(4.8)); repaint(M, 'crown_gem', glowbox(GOLD)); repaint(M, 'uraeus', glowbox(GOLD)); repaint(M, 'band', platp(.4)); repaint(M, 'neck', platp(.6)); repaint(M, 'butt', platp(.4)); repaint(M, 'q_rim', platp(.4))
# ---- 1. 冠の外へ開く光条 (冠の板 1 枚ごとに 1 本)
rays(M, 'head', 'sun_cr', (0, 26, .5), 6.4, [(360 / 14 * k, 4 if k == 0 else 3.25, 1.5) for k in range(-4, 5)], .75, tip=False)
# ---- 2. 槍の穂先の太陽
sun(M, 'spear', 'sun_sp', H + [0, 12, 0], 1.75, 1.5, r=.99, n=8); rays(M, 'spear', 'sun_sr', H + [0, 12, 0], 1.75, [(a, 2, .75) for a in (-90, -130, 90, 130)], .5, tip=False)
# ---- 3. 左肩の日輪と、背の光条
sun(M, 'left_pauldron', 'sun_pd', (-5.25, 19.25, -2.5), 2, .5, r=.7, n=8, rot_=(0, 0, 14)); rays(M, 'left_pauldron', 'sun_py', (-5.25, 20, 0), 1.25, [(a, 3.25, 1.25) for a in (12, 50, 88)], .75, tip=False); rays(M, 'chest', 'sun_br', (0, 17, 2.4), 6, [(a, 3.5, 1.25) for a in (-64, -92)], .5, tip=False)
sun(M, 'body', 'sun_bl', (0, 11.25, -3.25), 1.75, .5, r=.99, n=8)
if __name__ == '__main__': import trial_small as Z; done(M, Z.spear)
