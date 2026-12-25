"""元の姿と陽光の姿を、同じ角度・同じ縮尺で、明るい所と暗い所に並べた画像を作る。使い方: python3 compare.py 元のフォルダ 陽光のフォルダ 名前 出力 [正面の角度,...]
暗い所の見え方は、画像を暗くして、光る部分 (_glow.png) だけを元の明るさに戻したもの"""
import base64, io, json, os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__)); SHOT = HERE + '/../../tools/blockbench/shot.cjs'; TMP = tempfile.mkdtemp()
def dark(path):
    """画像を暗くした .bbmodel を作る"""
    d = json.load(open(path)); n = os.path.basename(path)[:-8]; t = d['textures'][0]; im = Image.open(io.BytesIO(base64.b64decode(t['source'].split(',')[1]))).convert('RGBA'); r, g, b, a = im.split()
    lo = Image.merge('RGBA', (*[x.point(lambda v, k=k: int(v * k)) for x, k in ((r, .2), (g, .22), (b, .3))], a)); gl = os.path.dirname(path) + f'/{n}_glow.png'
    if os.path.exists(gl): G = Image.open(gl).convert('RGBA'); lo.paste(G, (0, 0), G.split()[3])
    s = io.BytesIO(); lo.save(s, 'PNG'); t['source'] = 'data:image/png;base64,' + base64.b64encode(s.getvalue()).decode(); o = f'{TMP}/{n}_dark.bbmodel'; json.dump(d, open(o, 'w')); return o
def shots(jobs, size, fix):
    """jobs: [(モデル, 角度の列, 背景)] を 2 つの Blockbench で手分けして撮る"""
    def run(port, js):
        out = []
        for k, (m, an, bg) in js: o = f'{TMP}/{k}.png'; subprocess.run(['node', SHOT, m, o, *an], check=True, env=dict(os.environ, SIZE=str(size), BB_PORT=port, BG=bg, **({'FIX': fix} if fix else {}))); out.append((k, Image.open(o).convert('RGB')))
        return out
    J = list(enumerate(jobs))
    with ThreadPoolExecutor(2) as ex: r = [*ex.map(lambda a: run(*a), (('9333', J[::2]), ('9334', J[1::2])))]
    return [im for _, im in sorted(r[0] + r[1], key=lambda x: x[0])]
def compare(a, b, out, angles=('25,8', '155,8'), size=640, fix=None):
    ims = shots([(a, angles, '#f2efe8'), (b, angles, '#f2efe8'), (dark(a), angles, '#14161c'), (dark(b), angles, '#14161c')], size, fix); n = len(angles)
    L = Image.new('RGB', (size * 2 * n, size * 2))
    for r in range(2):
        for k in range(n):
            for s in range(2): L.paste(ims[r * 2 + s].crop((k * size, 0, k * size + size, size)), ((k * 2 + s) * size, r * size)); ImageDraw.Draw(L).text(((k * 2 + s) * size + 14, r * size + 10), ('before', 'SUNLIT')[s], fill=(150, 140, 120), font_size=22)
    L.save(out)
if __name__ == '__main__':
    o, s, n, out = sys.argv[1:5]; compare(f'{o}/{n}/{n}.bbmodel', f'{s}/sunlit_{n}/sunlit_{n}.bbmodel', out, sys.argv[5].split('/') if len(sys.argv) > 5 else ('25,8', '155,8'), int(os.environ.get('SIZE', 640)), os.environ.get('FIX'))
