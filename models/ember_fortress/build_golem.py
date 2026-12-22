#!/usr/bin/env python3
"""重装 ember_golem: 胸と肩に炉の窓、背に2本の煙突、拳が溶けた鉄の炉の巨人。"""
from ember import *
M = Model('ember_golem', 128, 2, EMBER_SHADE, uvh=64); C, S, bone = M.C, M.S, M.bone; M.pad = 1
bone('root', None, (0, 0, 0)); bone('body', 'root', (0, 9, 0)); bone('head', 'body', (0, 16.5, -4)); bone('crown', 'body', (0, 21, 2)); bone('heart', 'body', (0, 12.5, -5))
for s, n in ((1, 'right'), (-1, 'left')):
    bone(f'{n}_arm', 'body', (7 * s, 18, 0), (0, 0, 9 * s)); bone(f'{n}_forearm', f'{n}_arm', (9 * s, 12.5, 0), (8, 0, -3 * s)); bone(f'{n}_leg', 'root', (3 * s, 8.5, 0))

# ---- 胴: 鉄板を積んだ形。継ぎ目と右上の割れ目から溶岩が見える
def plates(q):
    if q.face in ('up', 'down'):
        c = hot(q, 1, .05, .3, 5) if q.face == 'up' else None; return c or iron(.3, '')(q)
    y, a = q.y, (q.x if q.face in ('north', 'south') else q.z); r = int((21 - y) // 3); off = 2.6 if r % 2 else 0; s = (a + 20 + off) % 5.2
    if q.face == 'north' and -4.4 < q.x < -1.8 and abs(q.x + 2.6 + (y - 17) * .35) < (.8 if y > 16 else .4) and y > 14: return glowc(4 - .8 * abs(y - 17.5) + (rnd(q.i, q.j) - .5))
    if (21 - y) % 3 > 2.5: return glowc(1.6 + 2.6 * noise(q, 5, 4)) if noise(q, 6, 2) > .4 else ramp(IR, .3)
    if s < .5: return ramp(IR, .4)
    k = rnd((a + 20 + off) // 5.2, r, F(q)); v = 1.8 + .9 * (k - .5) + (.7 if (21 - y) % 3 < .5 else 0) + (rnd(q.i, q.j, q.n) - .5) * .6
    return mix(ramp(RU, v * .7), ramp(IR, v), .4) if noise(q, 3.5, 3) < .36 else ramp(IR, v)
C('body', 'torso', (-6.5, 11, -4), (6.5, 21, 4.5), plates); C('body', 'belly', (-4.5, 9, -3), (4.5, 11, 3.5), iron(.2, '', -.6)); C('body', 'waist', (-3, 7.5, -2.25), (3, 9, 2.75), iron(0, '', -1.1))
S('body', 'top_plate', (1.75, 20.5, -4.5), (6.75, 21.75, .75), iron(.3, 'c', .3))
C('heart', 'furnace', (-3.75, 9.5, -5.25), (3.75, 14.5, -3.75), grill(1, 2, iron(.15, 'c', .4), ('north',)))
C('heart', 'furnace_lip', (-4, 9, -5.5), (4, 9.75, -3.75), iron(0, '', .6))
# ---- 頭: 胸の上に埋まる
def face(q):
    if q.face == 'north' and 16.75 <= q.y < 18 and 1 <= abs(q.x) < 3: return glowc(5 if abs(q.x) < 2.25 and q.y > 17.2 else 3.4)
    if q.face == 'north' and 16.25 <= q.y < 18.5 and abs(q.x) < 3.3: return ramp(RU, .1)
    return iron(.5, '', 0)(q)
C('head', 'head', (-3.5, 14.5, -7), (3.5, 20, -3.5), face); C('head', 'nose', (-1, 14, -7.75), (1, 17.5, -6.75), iron(.1, '', .5)); C('head', 'jaw', (-3, 14, -6.75), (3, 15, -4), iron(.2, '', -.4))
C('head', 'brow', (-3.75, 18.25, -7.5), (3.75, 19.5, -3.75), iron(.15, 'm', .4)); C('head', 'crest', (-.75, 17.5, -7.9), (.75, 21, -3.5), iron(0, '', .9)); S('head', 'cap', (1, 19.5, -7), (3.5, 20.75, -3.5), tone(RU, base=1.3))
# ---- 煙突
for s, n in ((1, 'r'), (-1, 'l')):
    x = 3.6 * s; Z = 2
    C('crown', f'stack_base_{n}', (x - 2.75, 21, Z - 2.75), (x + 2.75, 23.5, Z + 2.75), iron(.5, '', -.1)); C('crown', f'stack_rim_{n}', (x - 3, 23.5, Z - 3), (x + 3, 24.5, Z + 3), iron(0, 'm', .5))
    C('crown', f'stack_{n}', (x - 1.25, 24.5, Z - 1.25), (x + 1.25, 27.5, Z + 1.25), tone(RU, base=1.2)); C('crown', f'stack_top_{n}', (x - 1.5, 27.5, Z - 1.5), (x + 1.5, 28.5, Z + 1.5), lambda q: glowc(1.2 + 2 * rnd(q.i, q.j)) if q.face == 'up' and min(edge(q)) >= 1 else iron(0, '', .4)(q))
# ---- 腕
st = stone  # 灰緑の石
def moss(l=0.0): return lambda q: ramp(MS, 1.5 + l + 1.5 * (rnd(q.i // 2, q.j // 2, q.n, F(q)) - .5) + (.6 if q.j == 0 and q.face != 'down' else 0) + (rnd(q.i, q.j, q.n) - .5) * .5) if noise(q, 3, 6) > .27 else mix((70, 78, 48), (92, 98, 60), rnd(q.i, q.j, q.n))
S('right_arm', 'shoulder', (6.25, 15.25, -3.25), (12.25, 20.75, 3.25), grill(1, 3, iron(.25, 'c', .15), ('north', 'south', 'east')), (0, 0, -4), (9, 18, 0)); S('right_arm', 'shoulder_rim', (6, 14.75, -3.5), (12.5, 15.75, 3.5), iron(0, '', .5), (0, 0, -4), (9, 18, 0)); S('right_arm', 'shoulder_top', (6, 20.25, -3.5), (12.5, 21.25, 3.5), iron(.1, '', .5), (0, 0, -4), (9, 18, 0))
S('right_arm', 'upper', (7.25, 11.5, -2), (11.25, 15.25, 2), moss())
S('right_forearm', 'fore', (6.5, 5.5, -2.75), (12, 12, 2.75), lambda q: hot(q, 0, .04, .5, 4) or iron(.75, '', -.2)(q)); [S('right_forearm', f'band_{k}', (6.25, y, -3), (12.25, y + 1.25, 3), iron(.05, 'm', .45)) for k, y in ((1, 10.75), (2, 6.25))]
def fist(q):
    e = min(edge(q)); u = (q.y - 1.75) / 4
    if q.face == 'down': return glowc(3.4 + (rnd(q.i // 2, q.j // 2) - .5) * 1.2)
    if e == 2 and noise(q, 4, 8) > .42: return glowc(.5)
    return glowc(3.7 - 2.5 * u + (noise(q, 2.5, 1) - .5) * 1.8 + (.5 if e == 0 else 0))
S('right_forearm', 'fist', (6, 1.75, -3.25), (12.5, 5.75, 3.25), fist)
# ---- 脚
S('right_leg', 'thigh', (1.25, 4.5, -1.75), (5, 8.75, 2.25), moss()); S('right_leg', 'shin', (.75, .75, -2.25), (5.5, 5, 2.5), moss(.2)); S('right_leg', 'knee', (1.75, 3.75, -3.25), (4.5, 6.25, -1.75), iron(0, '', .4))
S('right_leg', 'heel', (.6, 0, -2.5), (5.65, 1.5, 2.75), iron(.05, '', -.1)); [S('right_leg', f'toe_{k}', (.6 + 1.75 * k, 0, -4), (2.1 + 1.75 * k, 1.75, -2.25), iron(0, '', .5)) for k in range(3)]
if __name__ == '__main__':
    import ember_small
    settle(M).save(HERE + '/ember_golem', ember_small.golem(M))
