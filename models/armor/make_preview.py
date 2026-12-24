"""撮った画像から、持ち物欄のアイコン・見本画像・GIF を作る。使い方: python3 make_preview.py <シリーズ> <撮った画像のフォルダ>"""
import sys, numpy as np; from PIL import Image
N, S = sys.argv[1], sys.argv[2] + '/'; HERE = __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'; O = f'{HERE}/{N}/'; P = ('helmet', 'chestplate', 'leggings', 'boots')
def icon(n, k=64):
    a = np.array(Image.open(S + f'i_{n}.png').convert('RGB')).astype(float); m = (np.abs(a - [255, 0, 255]).sum(2) > 60).astype(float); y, x = np.nonzero(m); a, m = a[y.min():y.max() + 1, x.min():x.max() + 1], m[y.min():y.max() + 1, x.min():x.max() + 1]
    h, w = m.shape; s = max(h, w); q = np.zeros((s, s, 4)); oy, ox = (s - h) // 2, (s - w) // 2; q[oy:oy + h, ox:ox + w, :3] = a * m[..., None]; q[oy:oy + h, ox:ox + w, 3] = m; e = np.linspace(0, s, k + 1).astype(int); o = np.zeros((k, k, 4), np.uint8)
    for j in range(k):
        for i in range(k):
            c = q[e[j]:e[j + 1], e[i]:e[i + 1]]; al = c[..., 3].mean()
            if al > .42: v = c[..., :3].sum((0, 1)) / c[..., 3].sum(); v = v.mean() + (v - v.mean()) * 1.2; o[j, i] = (*np.clip((v - 110) * 1.2 + 118, 0, 255), 255)
    b = o[..., 3] > 0; p = np.pad(b, 1); edge = b & ~(p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]); o[edge, :3] = (o[edge, :3] * .6).astype(np.uint8); im = Image.fromarray(o); im.save(O + f'{n}/{N}_{n}_icon.png', optimize=True); return im
def gif(src, dst, ms):
    a = Image.open(S + src).convert('RGB'); k = a.height; F = [a.crop((i * k, 0, i * k + k, k)) for i in range(a.width // k)]; pal = Image.new('RGB', (k * 2, k)); pal.paste(F[0], (0, 0)); pal.paste(F[len(F) // 2], (k, 0)); pal = pal.quantize(128); F = [f.quantize(palette=pal, dither=0) for f in F]; F[0].save(O + 'preview/' + dst, save_all=True, append_images=F[1:], duration=ms, loop=0, optimize=True)
I = [icon(n) for n in P]; gif('g_float.png', 'float.gif', 200); gif('g_walk.png', 'walk.gif', 100); bg = (27, 42, 44)
o = Image.new('RGB', (2000, 1000), bg); o.paste(Image.open(S + 'q1.png').convert('RGB'), (0, 0)); o.save(O + 'preview/set.png', optimize=True)
o = Image.new('RGB', (2400, 1200), bg)
for i, n in enumerate(P):
    a = Image.open(S + f'r_{n}.png').convert('RGB').resize((1200, 600), 1); o.paste(a, (1200 * (i % 2), 600 * (i // 2))); c = I[i].resize((128, 128), 0); o.paste(c, (1200 * (i % 2) + 536, 600 * (i // 2) + 456), c)
o.save(O + 'preview/pieces.png', optimize=True)
