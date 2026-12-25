"""霧幻の回廊の置物の動き: 霧の灯籠。"""
from mist_small import *
def lantern_fx(M): Z.glowring(M, 'fx_ring', (0, 6, 0), 2, 6, 2, 1, Z.LV[1:], 2)
def lantern(M):
    """炎 (fx_flame) は 普段は柱の中にあり、受け皿の上へ移して 0 から 1 倍へ。紋章の光 (fx_sun) は z を伸ばして柱の表へ出す (1 = 隠れている)"""
    A = Actor(M, base='root'); F0 = np.array(M.bones['fx_flame']['origin'], float); up = np.array([0, 8.75, 0]); ON = 1.21; hid = lambda t, o: o.setdefault('fx_ring', (I3, None, ONE * 0.))
    def light(t, o):
        k = num(T((0, 0), (.14, 0), (.24, .35), (.32, .2), (.46, 1.35, 'hit'), (.6, .92), (.72, 1), (.8, 1))(t)); y = num(T((0, 0), (.14, 0), (.3, .3), (.46, 1.5), (.6, .9), (.72, 1), (.8, 1))(t)); s = num(T((0, 0), (.3, 0), (.5, 1.15), (.65, 1), (.8, 1))(t)); o['root'] = (I3, None, None)
        o['post'] = (I3, None, None); o['house'] = (I3, np.array([0, .3 * bump(.36, .46, .5, .66, t), 0]), None); o['fx_flame'] = (ry(50 * (1 - ease(.1, .72, t))), up, np.array([k, y, k])); o['fx_sun'] = (I3, None, np.array([1, 1, 1 + (ON - 1) * s]))
        if .42 < t < .78: u = (t - .42) / .36; q = 1 - (1 - u) ** 2; o['fx_ring'] = (ry(80 * u), np.array([0, 8.5, 0]), np.array([1.5 + 3.8 * q, 2.4 * (1 - u ** 3), 1.5 + 3.8 * q]))
        hid(t, o)
    def lit_(t, o):
        w = lambda n, p=0.: math.sin(2 * math.pi * n * t / 2 + p) - math.sin(p); c = lambda n: 1 - math.cos(2 * math.pi * n * t / 2); o['root'] = (I3, None, None); o['post'] = (I3, None, None); o['house'] = (I3, None, None); o['fx_flame'] = (ry(7 * w(1)) @ rz(3 * w(2)), up, np.array([1 + .03 * w(4), 1 + .08 * w(3) + .04 * c(4), 1 + .03 * w(4, 1)])); o['fx_sun'] = (I3, None, np.array([1, 1, ON + .012 * c(1)])); hid(t, o)
    return make(M, [Free(A, 'light', .80, False, light), Free(A, 'lit', 2.0, True, lit_)])
