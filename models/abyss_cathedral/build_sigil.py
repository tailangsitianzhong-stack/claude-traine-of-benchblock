#!/usr/bin/env python3
"""裁きの印 judgment_sigil: 大司教の頭上に浮かぶ大きな紋章。水平の薔薇窓の輪と、垂直に十字に交わる尖った紋章。枠は鉛と金、色を掛ける所は fx_glow の下に白〜灰だけ。"""
from cathedral import *
M = Model('judgment_sigil', 128, 2, SH, uvh=160); C, bone = M.C, M.bone; CY = 20; O = (0, CY, 0)
bone('root', None, (0, 0, 0)); bone('fx_glow', 'root', O)
def flat_rose(part):
    """水平の輪: 内は8枚の花びら、外は16枚の小窓。r 6 より内は抜け"""
    def f(q):
        if q.face not in ('up', 'down'): return None
        z = q.z if q.face == 'up' else -20.5 - q.z; r = math.hypot(q.x, z); a = math.degrees(math.atan2(q.x, -z)) % 45; m = min(a, 45 - a); arc = lambda d: math.radians(d) * r
        if r > 20.5 or r < 5.5: return None
        e = 10.6 + 3.2 * math.cos(math.radians((a - 22.5) * 4))                                                         # 花びらの先の丸み
        gold = r > 19.75 or r < 6.25; lead = abs(r - 14.6) < .3 and r > e or abs(r - e) < .42 or r < e and arc(m) < .38 or r > 14.6 and min(arc(m), arc(abs(a - 22.5))) < .3 or r > 19.2 or r < 6.75
        if e < r < 14.6 and not gold and not lead: t = 1.8 if arc(m) < 1.6 else 0
        else: t = 0
        if part == 'frame': return ramp(AU, 4.6 if r > 19.75 else 4.) if gold else ramp(LD, 3. + 1.4 * (q.x > -z)) if lead else None
        if gold or lead: return None
        k = int((math.degrees(math.atan2(q.x, -z)) % 360) / 22.5); return gc('w', (5.6 - .22 * abs(r - 9.5) - .5 * (arc(m) < .9) if r < e else 3.2 if r < 14.6 else 4.7 + .9 * (k % 2)) + (rnd(q.i, q.j, 3) - .5) * .4)
    return cut(f)
def hw(y):
    """紋章の半分の幅: 上は尖頭アーチ、下は剣のように長く細る"""
    u = y - CY; return 10.4 * max(0, 1 - max(0, u - 2) / 17.6) ** .62 if u > 0 else 10.4 * max(0, 1 + min(0, u + 1) / 18.6) ** 1.25
def crest(part, ax):
    def f(q):
        if q.face not in (('north', 'south') if ax == 'x' else ('east', 'west')): return None
        x, y = abs(q.x if ax == 'x' else q.z), q.y - CY; d = (hw(q.y) - x) * .82; r = math.hypot(x, y); a = math.degrees(math.atan2(x, y)) % 45; m = math.radians(min(a, 45 - a)) * r
        if d < 0: return None
        gold = d < .8 or r < 3.6; lead = d < 1.3 or r < 4.1 or abs(r - 7.6) < .3 or r > 7.6 and x < .4 or r < 7.6 and m < .3 or r > 7.6 and abs(abs(y) - 11.2) < .28 and x > .4
        if part == 'frame': return ramp(AU, 4.7 if y > 0 else 4.) if gold else ramp(LD, 3.4) if lead else None
        return None if gold or lead else gc('w', (5.6 if r < 7.6 else 4.9 - .05 * abs(y)) + (rnd(q.i, q.j, 5) - .5) * .5 + (.5 if d > 2.2 else 0))
    return cut(f)
for k in range(4):
    a = -90 * k; sx, sz = ((1, -1), (1, 1), (-1, 1), (-1, -1))[k]; X = sorted((0, 20.5 * sx)); Zz = sorted((0, 20.5 * sz)); g = f'ring_{k + 1}'; bone(g, 'root', O); bone(f'glow_{g}', 'fx_glow', O)
    C(g, f'rf_{k + 1}', (0, CY - .25, -20.5), (20.5, CY + .25, 0), flat_rose('frame'), (0, a, 0), O); share(M, 'rf'); C(f'glow_{g}', f'rg_{k + 1}', (0, CY - .15, -20.5), (20.5, CY + .1, 0), flat_rose('glow'), (0, a, 0), O); share(M, 'rg')
    for j in range(4): b = a - 11.25 - 22.5 * j; C(g, f'rs_{4 * k + j + 1}', (-4.25, CY - 1, -21.75), (4.25, CY + 1, -20), gi(ld(.8), 1, 'tb', gap=0) if j % 2 else au(.1), (0, b, 0), O); share(M, ('rs', j % 2))
    for j in range(2): b = a - 45 * j - 22.5; C(g, f'rp_{2 * k + j + 1}', (-.75, CY - .75, -24), (.75, CY + .75, -21.5), au(.5, 0), (0, b, 0), O); share(M, 'rp')
    c = f'crest_{k + 1}'; bone(c, 'root', O); bone(f'glow_{c}', 'fx_glow', O); C(c, f'cf_{k + 1}', (.5, 1, -.5), (11, 39.5, .5), crest('frame', 'x'), (0, a, 0), O); share(M, 'cf'); C(f'glow_{c}', f'cg_{k + 1}', (.5, 1, -.25), (11, 39.5, .25), crest('glow', 'x'), (0, a, 0), O); share(M, 'cg')
    s = f'glow_shard_{k + 1}'; bone(s, 'fx_glow', O)
    for j in range(2): b = a - 45 * j - 22.5; t = math.radians(-b); y = CY + (9.5 if j else -9); p = fl((14.5 * math.sin(t), y, -14.5 * math.cos(t))); L = 6 if j else 5; C(s, f'gs_{2 * k + j + 1}', np.array(p) - [1.25, L / 2, .25], np.array(p) + [1.25, L / 2, .25], shardp('w', y - L / 2, y + L / 2, p[0], 2.5, 0, rim=False), (0, b, 16 if j else -16), p)
bone('tip', 'root', O); C('tip', 'tp_t', (-.75, 38, -.75), (.75, 40, .75), au(.6, 0)); C('tip', 'tp_b', (-.75, 0, -.75), (.75, 2.5, .75), au(.3, 0)); C('tip', 'tp_r', (-1.25, 36.75, -1.25), (1.25, 38.25, 1.25), ld(1.4)); C('tip', 'tp_s', (-1.1, 2.25, -1.1), (1.1, 3.75, 1.1), ld(1.4))
C('tip', 'tp_c', (-.5, 3, -.5), (.5, 37.5, .5), ld(1.6)); bone('glow_gem', 'fx_glow', O); C('glow_gem', 'gem', (-2.5, CY - 2.5, -2.5), (2.5, CY + 2.5, 2.5), glassbox('w', 4.6), (45, 0, 35), O)
bone('glow_flash', 'fx_glow', O)
for j in range(2): C('glow_flash', f'fl_{j + 1}', (-4.25, CY - 4.25, -.25), (4.25, CY + 4.25, .25), pix(star(17, 2.4, 3.6, 8), IRN, pal={'#': lambda q: gc('w', 6.), 'o': lambda q: gc('w', 4.6)}), (0, 90 * j, 0), O); share(M, 'fl')
import cath_boss as Z
if __name__ == '__main__': finish(M, getattr(Z, 'sigil', None))
