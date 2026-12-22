# 熾火の砦の敵 6体

| 役割 | 名前 | アニメーション (秒)。loop は待機と移動 | 当たり・発動の時刻 |
|---|---|---|---|
| 前衛 | `ember_soldier` | idle 2.0 / walk 0.8 / attack 0.8 / hurt 0.35 | attack 0.40 |
| 射手 | `ember_archer` | idle 2.0 / walk 0.8 / shoot 1.6 / hurt 0.35 | shoot 0.75 に矢の実体を出す (その後、次の矢をつがえる) |
| 重装 | `ember_golem` | idle 2.4 / walk 1.1 / attack 1.1 / hurt 0.4 | attack 0.55 |
| 支援 | `ember_acolyte` | idle 2.0 / move 1.0 / heal 1.0 / hurt 0.35 | heal 0.42 |
| 守護者 | `ember_siege_beast` | idle 2.8 / move 1.4 / gore 1.3 / cannon 1.9 / stomp 1.9 / hurt 0.45 | gore 0.62、cannon 1.00 に砲弾の実体を出す、stomp 0.92 |
| ボス | `ember_forge_master` | idle 3.0 / move 1.5 / slash 2.0 / slam 2.4 / summon 2.6 / hurt 0.5 | slash 0.90、slam 1.10、summon 1.10 に手下を出す |

- 各フォルダ: `.bbmodel` (これが本体)、`_texture.png`、`_glow.png` (光るドットだけの画像)、`_preview.png`、`_animations.gif`
- `fx_` で始まるボーンは噴き出す溶岩と砲口の炎。ふだんは体の中に小さく隠れ、技の間だけ大きくなる。モデルの外まで伸びるので、描画の省略判定 (culling) の箱を広げること
- 溶岩が出る位置: stomp は正面約3.3マス、slam は約4.5マス、summon は左右約3.9マス
- `flame_` で始まるボーンは揺れる炎。煙突や炎から出る煙はモデルに入れていないので、パーティクルで出す
- 作り直し: `python3 build_<名前>.py`。動きは `ember_small.py` と `ember_big.py` (支援は晶石の `anim_small.py` と共通)、検査は1つ上の `check_motion.py` と `check_rest.py`、GIF は `make_gifs.py`
- 書き出した Java のアニメーションは1クラス 64KB が上限。守護者が約57.8KB、ボスが約56.2KBなので、動きを増やすときは注意
