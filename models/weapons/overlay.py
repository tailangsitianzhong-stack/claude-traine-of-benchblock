"""確認画像で、置くだけの演出や飛んでいる武器を重ねて撮るためのカメラの計算 (物を動かす代わりに、カメラを逆に動かす)。
置き方: pos + vel (まっすぐ) / boomerang {F 飛んでいる秒, a 出る所, b 戻る所, D 奥行き, W 横のふくらみ, H 途中で下がる高さ (省略可), turns 回る回数。tumble [出る時の仰角, 戻る時の仰角, 握りから回転の中心まで] を足すと縦回転 (上から前へ)} / track 位置の表 (json) を動きの名前で引く (4つ目の値があれば向き az)。az / el / roll: 演出の向き (0=前, +=左)、上下 (+=上)、前後の軸まわりの傾き, scale: 拡大率。until: 出してから消すまでの秒, since: この秒から写す, fp: 一人称での拡大率 (0 = 出さない), left: VIS で左手の武器 (weapon_left) を飛ばす"""
import json, math
import numpy as np
from bbgen import rot
GRIP, PIVOT = np.array([-6, 13, 0.]), np.array([-6, 13, -9.]); TR = {}                              # 握り、飛ぶ時の回転の中心 (握りから前へ 9)
def fly(b, u):
    """ブーメランの位置と、上から見て左回りの角度 (度)。右へふくらんで出て、左から戻る"""
    s = min(1, max(0, u / b['F'])); return np.array(b['a']) * (1 - s * s) + np.array(b['b']) * s * s + [-b['W'] * math.sin(2 * math.pi * s), -b.get('H', 0) * math.sin(math.pi * s), -b['D'] * math.sin(math.pi * s)], 360 * b['turns'] * s
def place(e, u, t, name):
    if 'boomerang' in e: return fly(e['boomerang'], u)
    if 'track' in e: T = TR.setdefault(e['track'], json.load(open(e['track']))) if e['track'] not in TR else TR[e['track']]; q = T[name]; q = q[min(len(q) - 1, round(t * 60))]; e.update(az=q[3]) if len(q) > 3 else 0; return np.array(q[:3]), None
    return np.array(e['pos'], float) + np.array(e.get('vel', [0, 0, 0])) * u, None
def jobs_for(e, a, c, t, name, near=45):
    """e 演出, a その動き {loop, length}, c カメラ, t 秒 -> cam_shots の指定 (写らない時は None)"""
    u = t - e['start']; vis = e['model'] == 'VIS'
    if u < -1e-6 or t < e.get('since', -9) - 1e-6 or u >= e.get('until', 1e9) - 1e-6 or a['loop'] != 'loop' and u >= a['length'] - 1e-6: return None
    if name.endswith('_fp') and e.get('fp') == 0: return None
    at, ang = place(e, u, t, name); m = -1 if e.get('flip') else 1; R, o = np.eye(3), np.zeros(3)
    if vis: q = -1 if e.get('left') else 1; R, o = (rot((0, -ang, 0)) @ rot((0, 0, 90 * q)), PIVOT * [q, 1, 1]) if ang is not None else (R, GRIP * [q, 1, 1])
    if vis and 'tumble' in e.get('boomerang', {}): b = e['boomerang']; e0, e1, c0 = b['tumble']; R, o = rot((e0 + (e1 - e0 - 360 * b['turns']) * min(1, max(0, u / b['F'])), 0, 0)), GRIP + [0, 0, -c0]
    if np.linalg.norm(np.array(c['pos']) - at) < near: return None
    S = (e.get('fp', 1) if name.endswith('_fp') else 1) * e.get('scale', 1); R = R if vis else rot((0, -m * e.get('az', 0), 0)) @ rot((e.get('el', 0), 0, 0)) @ rot((0, 0, m * e.get('roll', 0))); g = lambda w: ((R.T @ ((np.array(w, float) - at) * [m, 1, 1])) / S + o).tolist()
    return dict(pos=g(c['pos']), look=g(c['look']), up=(R.T @ [0, 1., 0]).tolist(), fov=c['fov'], w=c['w'], h=c['h'], bg='none', **(dict(only=['sword_vis_left' if e.get('left') else 'sword_vis']) if vis else dict(anim=e['anim'], time=max(0, u) % a['length'] if a['loop'] == 'loop' else min(max(0, u), a['length'] - 1e-4))))
