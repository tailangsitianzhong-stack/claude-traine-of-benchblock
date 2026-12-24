"""アイコン用に、左右の脚を離したレギンスとブーツを書き出す (納品物ではない)。使い方: python3 icon_pose.py <シリーズ> <出力先>"""
from armorkit import *; K, ARGS = pick()
for n, x, rz in (('leggings', .9, 5), ('boots', 2.6, 0)):
    M = Armor('icon_' + n, 128, 128, 2); K.PIECES[n](M); M.finish(ARGS[0], [bake(Rig(M), 'apart', 1., True, lambda t: dict(right_leg=(rot((0, 0, rz)), np.array([x, 0, 0.]), None), left_leg=(rot((0, 0, -rz)), np.array([-x, 0, 0.]), None)), M.uid)[0]])
