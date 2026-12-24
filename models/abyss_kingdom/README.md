# 深淵の王国の敵 9体

見た目はイメージ画像、ファイル名・動きの名前・長さ・当たる瞬間は計画書 `ABYSS_MONSTERS.md` のとおり。

| 名前 | 画像の敵 | 動き (秒)。idle と walk は繰り返し | 当たる・放つ瞬間 (秒) | 武器の先が届く所 (マス) / 計画書 |
|---|---|---|---|---|
| `abyss_soldier` | 王宮騎士 | idle 2.6 / walk 1.0 / attack 0.70 / hurt 0.42 | attack 0.35 | 2.5 / 1.8 |
| `soulfire_archer` | 王妃 | idle 3.0 / walk 1.2 / shoot 1.30 / hurt 0.42 | shoot 0.90 (0.55 から止めて溜める) | 弾はゲーム側 |
| `abyss_priest` | 魂術宰相 | idle 3.0 / walk 1.2 / heal 1.00 / cast 1.50 / hurt 0.42 | heal 0.40、cast 0.90 | 効果はゲーム側 |
| `abyss_knight` | 王城処刑人 | idle 2.8 / walk 1.1 / attack 1.20 / charge 1.60 / hurt 0.45 | attack 0.65、charge 0.60〜1.10 | attack 3.4、charge の最後 2.7 |
| `abyss_royal_guard` | 玉座の守護巨像 (四本腕) | idle 3.0 / walk 1.2 / slash 1.10 / thrust 1.50 / hurt 0.48 | slash 0.55、thrust 0.90 | slash 3.2 / 3、thrust 4.8 (光を入れて約5) / 5 |
| `abyss_king` | 深淵の王 (ボス) | idle 3.0 / walk 1.2 / slash 2.00 / flurry 2.80 / slam 2.40 / wave 2.40 / cast 2.60 / summon 2.40 / hurt 0.50 | slash 0.80、flurry 0.90・1.35・1.90、slam 1.10、wave 1.20、cast 1.30、summon 1.10 | slash 4.9 / 4.6、flurry の最後 5.9 |
| `ash_revenant` | 魂喰らいの冥竜 | idle 2.4 / walk 1.0 / attack 0.80 / hurt 0.42 | attack 0.40 | 2.9 (かみつく頭) |
| `withered_walker` | 吸魂巨樹 | idle 3.0 / walk 1.2 / attack 1.00 / roots 1.60 / hurt 0.45 | attack 0.55、roots 1.00 | attack 2.7。根はゲーム側 |
| `mire_crawler` | 魂喰らいの巨蠍 | idle 2.4 / walk 0.8 / attack 0.60 / leap 1.20 / hurt 0.40 | attack 0.30、leap は 0.40 踏み切り・0.80 着地して毒針 | attack 3.4、leap 2.1 |

届く所は、体の中心から前へ、武器の先までの長さ。

## 大きさと作り

| 名前 | 幅×高さ×奥行 (マス、武器・炎・飾りを含む) | 計画書の高さ (マス) | 部品 | 骨 | UV (画像はこの2倍の細かさ) | キー |
|---|---|---|---|---|---|---|
| `abyss_soldier` | 2.5×3.2×1.9 | 1.7 | 154 | 27 | 256×128 | 1209 |
| `soulfire_archer` | 2.8×3.4×1.5 | 1.7 | 236 | 37 | 256×128 | 2359 |
| `abyss_priest` | 2.5×3.3×1.3 | 1.9 | 186 | 43 | 256×128 | 2776 |
| `abyss_knight` | 3.4×3.2×1.8 | 2.0 | 174 | 29 | 256×128 | 2623 |
| `abyss_royal_guard` | 4.9×5.2×2.3 | 3.4 | 263 | 40 | 512×256 | 2577 |
| `abyss_king` | 6.1×7.0×2.3 | 5.8 | 337 | 50 | 512×256 | 6581 |
| `ash_revenant` | 6.1×4.1×3.2 | 1.7 | 360 | 39 | 256×256 | 2089 |
| `withered_walker` | 4.6×4.2×1.6 | 2.4 | 254 | 46 | 256×256 | 3271 |
| `mire_crawler` | 3.8×3.8×4.7 | 1.0 | 286 | 53 | 256×192 | 2983 |

## 計画書と違う所

- **大きさ**: 「ミニキャラにしない」に合わせ、画像の頭身と体つきで作ったので計画書より大きい。野外の3体は竜・巨樹・蠍になったため特に差が大きい。計画書の大きさにするならゲーム側で縮める (届く所も同じ割合で縮む)
- **装備は画像を優先**: 王妃は弓でなく左手の魂の火の玉、処刑人は盾でなく大斧、竜は翼で浮く。動きの名前・長さ・当たる瞬間は計画書のまま
- **王の冠**: 尖りの並びは計画書 (前後左右の中央が最高、次に角、間に低い尖り)、色と質感は画像
- **部品数と画像の大きさ**: 王以外は計画書の目安 (小 60、重騎士 120、近衛 200) より多い。鎖・灯籠・冠・あばらなどを形にしたため。王は 337 で目安 450 以内

## 骨

- 共通: `root` `body` `head`。人型は `chest` `right_arm` `left_arm` `right_leg` `left_leg` も。正面は -Z、+X がキャラの右
- 蠍: `right_front_leg` `left_front_leg` `right_hind_leg` `left_hind_leg` と、その間の `mid_front` `mid_hind`、はさみの腕 `right_arm` `left_arm`
- 竜には脚がない。王妃と宰相の `right_leg` `left_leg` は裾の骨
- `fx_` で始まる骨は攻撃の時だけの効果。**ふだんは全部の動きの中で拡大縮小 0**。何も動きを再生していない時は見えてしまうので、必ずどれかの動きを流しておくか、最初に大きさを 0 にする

## 組み込むときの注意

- 各フォルダ: `.bbmodel` (これが本体。画像は埋め込み)、`_texture.png`、`_glow.png` (光るドットだけの画像)、`_preview.png`、`_animations.gif`
- 動きの補間はすべて linear。式 (Molang) は使っていない
- 弾・癒やし・根・波の当たり・召喚・突進と跳躍の移動はゲーム側。leap は跳び上がる高さだけモデルに入っている
- 書き出した Java は1クラス 64KB が上限。**王は動きを技ごとに分け、巨樹・蠍・宰相・処刑人も2クラスに分ける**と安全
- 王の slam は剣を床へ突き立てるので、刃先が約1マス床に入る。巨樹の roots も指が床に入る。巨像の thrust の戻りで大鉈の先が一瞬、約2px 床に入る
- 腕を大きく振り上げる時、腕の付け根は肩当ての中に入る (外からはほぼ見えない)
- 作り直し: `python3 build_<役>.py` のあと `tools/blockbench/finish_modded.cjs`。色と部品は `abyss.py`、動きは `abyss_small.py` と `abyss_big.py` (共通は `abyss_move.py`)
- 確認は Blockbench 本体まで (保存して開き直し、形と動きのずれなし・重なる面 0)。ゲーム内ではまだ動かしていない
