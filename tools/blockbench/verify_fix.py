"""変換後のモデルを Blockbench で動かした位置 (dump_pose.cjs の出力) と、元の意図 (XYZ 順・鏡写し) の計算を比べる。
使い方: python3 verify_fix.py 元.bbmodel 元のsample.json 変換後のpose.json"""
import json, sys
import numpy as np
from fix_xyz_mirror import intended
d = json.load(open(sys.argv[1])); S = json.load(open(sys.argv[2])); P = json.load(open(sys.argv[3])); names = {e['uuid']: e['name'] for e in d['elements']}
dup = {n for n in names.values() if list(names.values()).count(n) > 1}; I = intended(d, S, lambda a: [f['t'] for f in P[a]])
for a, fr in P.items():
    w = max((float(np.linalg.norm(np.array(c) - f['c'][names[u]])), names[u], round(f['t'], 2)) for f, r in zip(fr, I[a]) for u, c in r.items() if names[u] not in dup)
    print('  ', a, '最大差 %.3f' % w[0], *w[1:], '重複名で除外 %d' % len(dup) if dup else '')
