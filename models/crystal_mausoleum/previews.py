"""Blockbench 本体で撮って、プレビュー (斜め前・反対側・正面・背面) を作る。使い方: python3 previews.py [名前...]"""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
VIEW = dict(crystal_soldier=28, crystal_archer=-28, crystal_golem=28, crystal_mausoleum_acolyte=28, crystal_mausoleum_seraph=20, mausoleum_crystal_golem=24)
for n in sys.argv[1:] or VIEW:
    y = VIEW[n]; subprocess.run(['node', HERE + '/../../tools/blockbench/shot.cjs', f'{HERE}/{n}/{n}.bbmodel', f'{HERE}/{n}/{n}_preview.png', f'{y},8', f'{-y - 15},8', '0,5', '180,8'], check=True, env=dict(os.environ, SIZE='640'))
