"""冥魂の姿に共通の色と、元のモデルの色を置き換える道具。
FL 冥魂の炎 (#5a1fb0 #c07bff #fbeeff)、SV 白銀の金具 (#5c5a70 #a9a8c0 #f0effa)、OB 黒曜の地 (#0e0a18 #241b38 #443562)。"""
hx = lambda s: [tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) for h in s.split()]
FL = hx('#260a52 #5a1fb0 #8c4bdc #c07bff #e4c2ff #fbeeff')
SV = hx('#34323f #5c5a70 #82819a #a9a8c0 #d0cfe0 #f0effa')
OB = hx('#07050d #0e0a18 #191228 #241b38 #342850 #443562')
def at(P, v):
    v = max(0, min(len(P) - 1, v)); i = min(int(v), len(P) - 2); t = v - i; return tuple(int(round(a + (b - a) * t)) for a, b in zip(P[i], P[i + 1]))
def fit(P, new, lo=0., hi=1.):
    """色の並び P を、同じ段数のまま new の lo〜hi に置き換える (P を使う塗りが全部変わる)"""
    n = len(P); P[:] = [at(new, (lo + (hi - lo) * k / max(1, n - 1)) * (len(new) - 1)) for k in range(n)]
def lum(c): return (.30 * c[0] + .55 * c[1] + .15 * c[2]) / 255
def hue(c):
    r, g, b = c[:3]; m, n = max(r, g, b), min(r, g, b); d = m - n
    if d == 0: return 0., 0.
    h = ((g - b) / d % 6 if m == r else (b - r) / d + 2 if m == g else (r - g) / d + 4) * 60; return h, d / m
def soul(c, k=1.):
    """明るさはそのままに、冥魂の炎の色へ"""
    return at(FL, min(1., lum(c) * 1.05 * k) ** .8 * 5) + tuple(c[3:])
def cold(c, s0=.28):
    """青・青緑・水色だけを炎の色へ。ほかの色は残す"""
    h, s = hue(c); return soul(c) if 150 < h < 250 and s > s0 and max(c[:3]) > 60 and not (h > 215 and s < .3) else c
