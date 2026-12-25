"""アニメーション中のめり込みを調べる。静止時からある重なりより深くなった組だけを出す。
使い方: python3 check_motion.py crystal_mausoleum boss [しきい値]"""
import contextlib, importlib, io, os, sys
theme = sys.argv.pop(1); sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), theme)]
from motion import *
import motion
BIG = ('seraph', 'beast', 'boss', 'colossus', 'king', 'guard', 'wyrm', 'tree', 'scorpion', 'warden', 'regent', 'jackal', 'pharaoh', 'keeper', 'sovereign'); n = sys.argv[1]; lim = float(sys.argv[2]) if len(sys.argv) > 2 else (1.2 if n in BIG else .6)
with contextlib.redirect_stdout(io.StringIO()):
    M = importlib.import_module('build_' + n).M; pre = 'mist_' if 'mist' in theme else 'trial_' if 'trial' in theme else 'clock_' if 'clock' in theme else 'abyss_' if 'abyss' in theme else 'forgotten_' if 'forgotten' in theme else 'ember_' if 'ember' in theme else 'ocean_' if 'ocean' in theme else 'shiden_' if 'shiden' in theme else 'kessho_' if 'kessho' in theme else 'anim_'; mod = importlib.import_module(pre + ('big' if n in BIG else 'props' if n == 'lantern' and 'mist' in theme else 'small')); getattr(mod, n)(M)
rig = Rig(M); skip = ('fx_', 'rib_', 'motes', 'string', 'arrow', 'halo', 'cloth', 'robe', 'staff_light', 'face_light', 'flame', 'flag', 'cape', 'cloak', 'bubbles', 'wisps', 'drop', 'splash', 'falls', 'ribbon', 'whisker', 'spark', 'gem_', 'stole', 'smoke', 'shards', 'veil', 'mist', 'wrap', 'scarf', 'sand_', 'orb', 'crown_fire', 'head_fire', 'cage_fire', 'axe_fire', 'hammer_fire', 'back_fire', 'staff_fire', 'lantern_fire', 'soul', 'ring', 'circle', 'core', 'banner', 'hair', 'wisp_', 'right_wingfire', 'left_wingfire', 'right_cape', 'left_cape', 'right_claw_fire', 'left_claw_fire', 'right_arm_fire', 'left_arm_fire', 'heart', 'threads', 'line_', 'tabard', 'pend_', 'reel')
bones = [b for b in M.bones if rig.kids[b] and not b.startswith(skip)]; par = {b: M.bones[b]['parent'] for b in M.bones}; names = {b: [c['name'] for c in rig.kids[b]] for b in bones}
pairs = [(a, b) for i, a in enumerate(bones) for b in bones[i + 1:] if par[a] != b and par[b] != a and not (a.startswith(('wing', 'pinion')) and b.startswith(('wing', 'pinion')))]
W0 = rig.world({}); base = {p: depth(rig.fast(W0, [p[0]]), rig.fast(W0, [p[1]])) for p in pairs}
for name, (L, cv, _) in motion.ANIMS.items():
    worst = {}
    for i in range(41):
        t = L * i / 40; W = rig.world(pose_at(cv, t)); F = {b: rig.fast(W, [b]) for b in bones}
        for p in pairs:
            d = depth(F[p[0]], F[p[1]]); d = np.where(d > np.maximum(0, base[p]) + lim, d, 0); k = np.unravel_index(d.argmax(), d.shape)
            if d[k] > worst.get(p, (0,))[0]: worst[p] = (round(float(d[k]), 1), round(t, 2), names[p[0]][k[0]], names[p[1]][k[1]])
    print(name, *(f'\n   {a} / {b}: 深さ {v[0]} t={v[1]} ({v[2]} と {v[3]})' for (a, b), v in sorted(worst.items(), key=lambda q: -q[1][0])[:int(os.environ.get("TOP", 7))]))
