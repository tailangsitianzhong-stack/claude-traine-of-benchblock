"""謎解きの置物に共通の石: 深淵の石を削った、角の欠けと細い割れ目"""
from gaol import *
def stn(l=0., chip=1., k=4.5):
    def f(q):
        u = (q.j + .5) / q.h; n = (noise(q, k, 3) - .5) * 1.3; v = (4.1 if q.face == 'up' else 1. if q.face == 'down' else 3.6 - 1. * u) + n + bev(q) * .6 + l
        if chip and min(q.w, q.h) >= 8:
            d = cracks(q, 6.5, 4)
            if d < .3 and noise(q, 6, 9) > .5: return ramp(NV_, .7)
        if chip and min(edge(q)) == 0 and rnd((q.i + q.j) // 2, q.n, F(q), 17) < .1: v -= 1.6
        return ramp(NV_, v + (rnd(q.i, q.j, q.n) - .5) * .5)
    return f
def robe(l=0., k=5., hem=None): 
    
    def f(q):
        if q.face == 'up': return ramp(NV_, 4.4 + l)
        if q.face == 'down': return ramp(NV_, .5)
        if hem and q.h - 1 - q.j < 2: return ramp(hem, 3.6 - (q.h - 1 - q.j == 0) * 1.4) if rnd(q.i // 3, q.n, 5) > .15 else ramp(NV_, 1.)
        a = (q.x if q.face in ('north', 'south') else q.z) + 60; s = math.sin(2 * math.pi * (a / k + .12 * math.sin(q.y * .3 + a) + rnd(int(a / k), q.n) * .25)); c = cracks(q, 7, 6)
        return ramp(NV_, .7) if c < .25 and noise(q, 6, 9) > .55 else ramp(NV_, 3.2 + l + .9 * s - .7 * q.j / q.h + (noise(q, 4, 2) - .5) * 1.1)
    return f
