"""元の姿と冥魂の姿を、同じ角度・同じ縮尺で、明るい所 (上の段) と暗い所 (下の段) に並べた画像を作る。
使い方: python3 compare.py 元.bbmodel 冥魂.bbmodel 出力.png [角度/角度...]   環境変数 SIZE, FIX=中心の高さ,半径
暗い所は、画像を暗くして光る部分だけを元の明るさに戻したもの (武器は光る印の付いた部品)"""
import base64, io, json, os, sys
import numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE + '/../sunlit']
import importlib.util as iu
_s = iu.spec_from_file_location('sunlit_compare', HERE + '/../sunlit/compare.py'); C = iu.module_from_spec(_s); _s.loader.exec_module(C)
def dark(path):
    d = json.load(open(path)); n = os.path.basename(path)[:-8]; t = d['textures'][0]; a = np.array(Image.open(io.BytesIO(base64.b64decode(t['source'].split(',')[1]))).convert('RGBA')); o = a.copy(); o[..., :3] = (a[..., :3] * [.2, .22, .3]).astype(np.uint8); g = os.path.dirname(path) + f'/{n}_glow.png'
    if os.path.exists(g): G = np.array(Image.open(g).convert('RGBA')); m = G[..., 3] > 0; o[m] = G[m]
    else:
        k = a.shape[1] / d['resolution']['width']; H = d['resolution']['height']
        for e in d['elements']:
            if e.get('light_emission', 0) > 5:
                for f in e['faces'].values(): x0, x1 = sorted((round(f['uv'][0] * k), round(f['uv'][2] * k))); y0, y1 = sorted((round(f['uv'][1] * k), round(f['uv'][3] * k))); o[y0:y1, x0:x1] = a[y0:y1, x0:x1]
    s = io.BytesIO(); Image.fromarray(o).save(s, 'PNG'); t['source'] = 'data:image/png;base64,' + base64.b64encode(s.getvalue()).decode(); o = f'{C.TMP}/{n}_dark.bbmodel'; json.dump(d, open(o, 'w')); return o
C.dark = dark
def compare(a, b, out, angles=('25,8', '155,8'), size=640, fix=None, crop=None):
    """crop: 1枚の幅 (px)。細い物は横を切る"""
    ims = C.shots([(a, angles, '#f2efe8'), (b, angles, '#f2efe8'), (dark(a), angles, '#14161c'), (dark(b), angles, '#14161c')], size, fix); w = crop or size; L = Image.new('RGB', (w * 2 * len(angles), size * 2))
    for r in range(2):
        for k in range(len(angles)):
            for s in range(2): L.paste(ims[r * 2 + s].crop((k * size + (size - w) // 2, 0, k * size + (size + w) // 2, size)), ((k * 2 + s) * w, r * size)); ImageDraw.Draw(L).text(((k * 2 + s) * w + 14, r * size + 10), ('before', 'ABYSSAL')[s], fill=(140, 120, 160), font_size=22)
    L.save(out)
if __name__ == '__main__': compare(*sys.argv[1:4], sys.argv[4].split('/') if len(sys.argv) > 4 else ('25,8', '155,8'), int(os.environ.get('SIZE', 640)), os.environ.get('FIX'), int(os.environ.get('CROP', 0)) or None)
