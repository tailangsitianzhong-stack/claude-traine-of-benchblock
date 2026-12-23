"""確認画像を作り、書き出した .json を検査する。使い方: python3 preview.py 名前 作業フォルダ [wide]
wide: 大鎌のように横へ広い武器。持ち物欄と同じ向き (裏側) から撮り、切り抜きを広くする"""
import json, os, subprocess, sys
from PIL import Image
n, W = sys.argv[1:3]; H = os.path.dirname(os.path.abspath(__file__)); BB = H + '/../../tools/blockbench/'; F = f'{H}/{n}/{n}'; WD = 'wide' in sys.argv; SL = ['thirdperson_righthand', 'firstperson_righthand', 'gui', 'fixed']
subprocess.run(['node', BB + 'display_shots.cjs', F + '.bbmodel', W + '/pv', *SL], check=True)
subprocess.run(['node', BB + 'shot.cjs', F + '.bbmodel', W + '/pv.png', *(('180,0', '145,12', '-145,12', '0,0') if WD else ('0,0', '35,12', '-35,12', '180,0'))], check=True, env=dict(os.environ, SIZE='1000', ZOOM=os.environ.get('ZOOM', '1.08')))
a = Image.open(W + '/pv.png').convert('RGB'); TH = 900 if WD else 1470; o = Image.new('RGB', (1800, TH), a.getpixel((2, 2)))
for k in range(4): o.paste(a.crop((1000 * k + 50, 0, 1000 * k + 950, 1000)).resize((450, 500)) if WD else a.crop((1000 * k + 275, 0, 1000 * k + 725, 1000)), (450 * k, 0))
for k, (s, c) in enumerate(zip(SL, ((0, .1, .65, .75), (.42, .18, .97, .82), (.375, .355, .625, .645), (.27, .1, .67, .58)))):
    i = Image.open(f'{W}/pv_{s}.png').convert('RGB'); i = i.crop([int(v * q) for v, q in zip(c, i.size * 2)]); o.paste(i.resize((446, round(446 * i.height / i.width))), (450 * k + 2, TH - 460 + (0 if not WD else 65)))
o.save(F + '_preview.png')
j = json.load(open(F + '.json')); t = Image.open(F + '.png').convert('RGBA'); al = t.split()[3].load(); k = t.width / 16; bad = 0
for e in j['elements']:
    assert set(e['faces']) == {'north', 'south', 'east', 'west', 'up', 'down'}, e['name']
    for f in e['faces'].values(): u = [round(v * k) for v in f['uv']]; x, y = sorted(u[::2]), sorted(u[1::2]); bad += any(al[p, q] < 255 for p in range(*x) for q in range(*y)) or x[0] == x[1] or y[0] == y[1]
v = [c for e in j['elements'] for c in e['from'] + e['to']]; d = j['display']
print(n, '部品', len(j['elements']), '座標', min(v), '〜', max(v), 'テクスチャ', t.size, '透明・空の面', bad, '持ち方', len(d), '移動の最大', max(abs(c) for s in d.values() for c in s.get('translation', [0])), '拡大の最大', max(max(s.get('scale', [1])) for s in d.values()))
