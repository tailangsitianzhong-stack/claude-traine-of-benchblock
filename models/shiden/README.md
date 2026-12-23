# 紫電の敵 6体

| 役割 | 名前 | アニメーション (秒)。loop は待機と移動 | 当たり・発動の時刻 |
|---|---|---|---|
| 前衛 | `shiden_soldier` | idle 2.0 / walk 0.8 / attack 0.8 / hurt 0.35 | attack 0.36 |
| 射手 | `shiden_archer` | idle 2.0 / walk 0.8 / shoot 1.6 / hurt 0.35 | shoot 0.75 に矢の実体を出す |
| 重装 | `shiden_golem` | idle 2.4 / walk 1.1 / attack 1.2 / hurt 0.4 | attack 0.60 (足元に雷) |
| 支援 | `shiden_acolyte` | idle 2.4 / move 1.0 / heal 1.0 / hurt 0.35 | heal 0.42 |
| 守護者 | `shiden_seraph` | idle 2.6 / move 1.2 / thrust 1.05 / judgment 1.7 / hurt 0.4 | thrust 0.44、judgment 0.90 (落雷) |
| ボス | `shiden_knight_lord` | idle 3.0 / move 1.5 / slash 2.3 / slam 2.5 / summon 2.8 / hurt 0.5 | slash 0.95、slam 1.10 (落雷)、summon 1.20 に手下を出す |

- 各フォルダ: `.bbmodel` (これが本体)、`_texture.png`、`_glow.png` (光るドットだけの画像)、`_preview.png`、`_animations.gif`
- **ボスの武器**: 元の絵は、鎖が柄の下端から出て上の輪にもつながっていた。モーニングスターとして、握った柄の先端 → 鎖 → トゲ付き鉄球、の一本につなぎ直した。鎖は `chain_1`〜`chain_7` → `ball` の入れ子のボーンで、振ると鉄球が遅れて付いてくる
- 届く範囲 (体の中心から): slash の鉄球は約7マス (右から左へ、0.86-1.18 秒)、slam の鉄球は正面約5.7マス、thrust の穂先は約5.3マス
- 落雷の位置: judgment は正面約4.5マス、slam は約5.5マス、summon は左右約3.9マス
- `fx_` で始まるボーンは落雷。ふだんは体の中に小さく隠れ、技の間だけ大きくなる。鉄球・翼と合わせてモデルの外まで伸びるので、描画の省略判定 (culling) の箱を広げること
- `spark_` で始まるボーンは武器や体のまわりの稲妻。ときどき一瞬だけ消えて明滅する
- 浮いているのは支援だけ。守護者は judgment の間だけ約1マス舞い上がる (実体は地上のままでよい)
- 当たり判定はモデルの幅より小さくする (翼・槍・鉄球は外してよい)。目安は 前衛・射手 0.8×1.7、重装 1.6×1.8、支援 0.9×1.8、守護者 1.8×4.0、ボス 3.0×5.6 (幅×高さ、マス)
- 作り直し: `python3 build_<名前>.py` のあと `tools/blockbench/finish_modded.cjs`。色と部品は `shiden.py`、動きは `shiden_small.py` と `shiden_big.py`、検査は1つ上の `check_motion.py` と `check_rest.py`、画像は `previews.py`、GIF は `make_gifs.py`
- Java に書き出したときの大きさ: ボスのモデル (部品 494 個) は 1つのメソッドで約 24KB、クラス全体で約 37KB。動きのキー数はボス 2103 で、1クラスにまとめると約 60KB の見込み (上限 64KB)。**ボスの動きをこれ以上増やすときはクラスを分けること**。守護者は 1747
