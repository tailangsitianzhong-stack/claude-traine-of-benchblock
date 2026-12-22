# 晶石の霊廟の敵 6体

| 役割 | 名前 | アニメーション (秒)。loop は待機と移動 | 当たり・発動の時刻 |
|---|---|---|---|
| 前衛 | `crystal_soldier` | idle 2.0 / walk 0.8 / attack 0.7 / hurt 0.35 | attack 0.33 |
| 射手 | `crystal_archer` | idle 2.0 / walk 0.8 / shoot 1.3 / hurt 0.35 | shoot 0.95 に矢の実体を出す |
| 重装 | `crystal_golem` | idle 2.4 / walk 1.1 / attack 0.95 / hurt 0.4 | attack 0.52 |
| 支援 | `crystal_mausoleum_acolyte` | idle 2.0 / move 1.0 / heal 1.0 / hurt 0.35 | heal 0.42 |
| 守護者 | `crystal_mausoleum_seraph` | idle 2.4 / move 1.2 / slash 0.9 / judgment 1.4 / hurt 0.4 | slash 0.40、judgment 0.84 |
| ボス | `mausoleum_crystal_golem` | idle 3.0 / move 1.6 / slash 1.8 / slam 2.2 / summon 2.4 / hurt 0.5 | slash 0.80、slam 1.00、summon 1.05 に手下を出す |

- 各フォルダ: `.bbmodel` (これが本体)、`_texture.png`、`_glow.png` (光るドットだけの画像)、`_preview.png`、`_animations.gif`
- `fx_` で始まるボーンは地面から出る結晶。ふだんは胸の中に小さく隠れ、技の間だけ大きくなる。モデルの外まで伸びるので、描画の省略判定 (culling) の箱を広げること
- slam の結晶は正面約4.5マス、judgment は約2.8マス、summon は左右約3.8マスの位置に出る
- 作り直し: `python3 build_<名前>.py`。動きは `anim_small.py` と `anim_big.py`、検査は1つ上の `check_motion.py` と `check_rest.py`、GIF は `make_gifs.py`
