"""全アニメーションを Blockbench で撮り、敵ごとに GIF とキーフレーム一覧を作る。使い方: python3 make_gifs.py テーマのフォルダ 作業フォルダ [名前...]"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw
TOP = os.path.dirname(os.path.abspath(__file__)); HERE = os.path.join(TOP, sys.argv[1]); W, names = sys.argv[2], sys.argv[3:]; SHOT = TOP + '/../tools/blockbench/shot.cjs'; FPS, Z = 15, 400
ZOOM = dict(sunlight_altar=1.3, mist_dancer=1.3, lamp_archer=1.25, resin_weaver=1.25, strayfire=1.5, antler_keeper=1.4, mist_sovereign=1.4, spirit_lantern=1.15, tomb_blade=1.3, spear_warden=1.25, wrap_priest=1.3, tomb_scarab=1.35, jackal_executioner=1.45, trial_pharaoh=1.35, gear_footman=1.25, clock_gunner=1.3, winding_mender=1.25, cog_moth=1.15, bell_warden=1.35, clockwork_regent=1.4, clock_cannon=1.15, time_core=1.2, waypoint_stele=1.15, abyss_soldier=1.45, soulfire_archer=1.25, abyss_priest=1.3, abyss_knight=1.5, abyss_royal_guard=1.35, abyss_king=1.4, ash_revenant=1.2, withered_walker=1.3, mire_crawler=1.35, moss_sentinel=1.3, moss_arbalist=1.2, tomb_warrior=1.35, sand_archer=1.15, mist_stalker=1.4, mist_caller=1.25, ruin_colossus=1.25, kessho_soldier=1.5, kessho_archer=1.3, kessho_golem=1.4, kessho_acolyte=1.4, kessho_seraph=1.7, kessho_knight_lord=1.9, shiden_archer=1.25, shiden_golem=1.35, shiden_acolyte=1.3, shiden_seraph=1.35, shiden_knight_lord=1.5, ocean_soldier=1.35, ocean_archer=1.3, ocean_golem=1.35, ocean_acolyte=1.4, ocean_seraph=1.3, ocean_leviathan=1.45, ember_acolyte=1.75, ember_golem=1.45, ember_forge_master=1.3, ember_siege_beast=1.15, mausoleum_crystal_golem=1.3, crystal_mausoleum_seraph=1.15); YAW = {'sunlight_altar': '40,25', 'ash_revenant': '50,10', 'mire_crawler': '50,14', 'kessho_archer': '-35,10', 'kessho_seraph': '25,8', 'kessho_knight_lord': '38,8', 'shiden_archer': '-35,10', 'shiden_seraph': '25,8', 'shiden_knight_lord': '28,8', 'ocean_seraph': '25,8', 'ocean_leviathan': '30,8', 'ember_forge_master': '28,8', 'ember_siege_beast': '35,12', 'mausoleum_crystal_golem': '28,8', 'crystal_mausoleum_seraph': '25,8', 'crystal_archer': '-42,10', 'ember_archer': '-35,10'}
JP = dict(idle='idle', walk='walk', move='move')
for n in names:
    A = json.load(open(f'{HERE}/{n}/{n}.bbmodel'))['animations']; jobs = [(a['name'], k / FPS) for a in A for k in range(round(a['length'] * FPS))]; fr = []
    for i in range(0, len(jobs), 40):
        o = f'{W}/{n}_{i}.png'; subprocess.run(['node', SHOT, f'{HERE}/{n}/{n}.bbmodel', o] + [f'{YAW.get(n, "30,10")},{a},{t:.4f}' for a, t in jobs[i:i + 40]], check=True, env=dict(os.environ, SIZE=str(Z), ZOOM=str(ZOOM.get(n, 1.25))))
        im = Image.open(o).convert('RGB'); fr += [im.crop((k * Z, 0, k * Z + Z, Z)) for k in range(im.width // Z)]
    out = []
    for a in A:
        f = [x for x, (b, _) in zip(fr, jobs) if b == a['name']]
        for x in f: ImageDraw.Draw(x).text((12, 8), a['name'], fill=(70, 66, 74), font_size=22)
        out += f * (2 if a['loop'] == 'loop' and a['length'] < 1.7 else 1) if a['loop'] == 'loop' else (f + [f[0]] * 5) * (2 if a['length'] < 1.6 else 1)
    pal = Image.new('RGB', (Z * 8, Z)); [pal.paste(out[len(out) * k // 8], (Z * k, 0)) for k in range(8)]; pal = pal.quantize(160); q = [x.quantize(palette=pal, dither=0) for x in out]
    q[0].save(f'{HERE}/{n}/{n}_animations.gif', save_all=True, append_images=q[1:], duration=round(1000 / FPS / 10) * 10, loop=0); print(n, len(out), 'コマ', os.path.getsize(f'{HERE}/{n}/{n}_animations.gif') // 1024, 'KB')
