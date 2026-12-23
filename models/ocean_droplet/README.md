# 大海の雫の敵 6体

| 役割 | 名前 | アニメーション (秒)。loop は待機と移動 | 当たり・発動の時刻 |
|---|---|---|---|
| 前衛 | `ocean_soldier` | idle 2.0 / walk 0.8 / attack 0.8 / hurt 0.35 | attack 0.40 (はさみが閉じる) |
| 射手 | `ocean_archer` | idle 2.4 / move 1.1 / shoot 1.2 / hurt 0.35 | shoot 0.50 に水弾の実体を出す |
| 重装 | `ocean_golem` | idle 2.4 / walk 1.1 / attack 1.1 / hurt 0.4 | attack 0.55 |
| 支援 | `ocean_acolyte` | idle 2.4 / move 1.0 / heal 1.0 / hurt 0.35 | heal 0.42 |
| 守護者 | `ocean_seraph` | idle 2.6 / move 1.2 / thrust 0.95 / tide 1.5 / hurt 0.4 | thrust 0.42、tide 0.84 (水柱) |
| ボス | `ocean_leviathan` | idle 3.0 / move 1.6 / slash 2.0 / slam 2.4 / breath 2.4 / summon 2.6 / hurt 0.5 | slash 0.90、slam 1.10 (水柱)、breath 0.95-1.75 の間ずっと、summon 1.10 に手下を出す |

- 各フォルダ: `.bbmodel` (これが本体)、`_texture.png`、`_glow.png` (光るドットだけの画像)、`_preview.png`、`_animations.gif`
- 浮いているのは射手・支援・守護者。ボスは水面から上半身を出した姿で、脚はない。移動は体をくねらせて進む
- **半透明**: 射手の傘、ボスの背びれ・滝・足元の水は半透明で描いてある。ゲーム側の描画が半透明 (translucent) ならそのまま透ける。切り抜き (cutout) だと透けずに塗りつぶされるが、形は崩れない
- `fx_` で始まるボーンは水柱・水流・水しぶき。ふだんは体の中に小さく隠れ、技の間だけ大きくなる。モデルの外まで伸びるので、描画の省略判定 (culling) の箱を広げること
- 水が出る位置: tide は正面約2.8マス、slam は約4.6マス、summon は左右約4.1マス。breath は口から前へ、首を右から左へ振る
- 当たり判定はモデルの幅より小さくする (翼・触手・尾・はさみは外してよい)。目安は 前衛 1.4×1.8、射手 1.2×2.2、重装 1.6×2.4、支援 1.0×2.0、守護者 1.6×4.5、ボス 3.0×6.0 (幅×高さ、マス)
- 作り直し: `python3 build_<名前>.py`。色と部品は `ocean.py`、動きは `ocean_small.py` と `ocean_big.py`、検査は1つ上の `check_motion.py` と `check_rest.py`、画像は `previews.py`、GIF は `make_gifs.py`
- Java に書き出したときの大きさ: ボスのモデル (部品 556 個) は 1つのメソッドで約 25KB、クラス全体で約 37KB (上限 64KB)。動きのキー数はボス 1490、守護者 1046 で、熾火のボス (1977) より少ない
