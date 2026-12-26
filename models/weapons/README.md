# プレイヤー用の武器

形式は Blockbench の Java Block/Item (1.21.11 〜 26.2 向け)。1本につき `.bbmodel` (編集用)、`.json` (ゲームが読むモデル)、`.png` (テクスチャ 64×64)。

| 名前 | 部品 |
|---|---|
| `thunder_sword` 雷晶の剣 | 113 |
| `sun_greatsword` 陽鉄の大剣 | 239 |
| `umbral_scythe` 冥晶の大鎌 | 237 |
| `poseidon_trident` ポセイドンの三叉槍 (テクスチャは 128×128) | 284 |
| `verdant_whip` 翠冠の茨鞭 (いばらむち)。持ち物欄・地面・額縁用の S 字 (128×128) | 466 |
| `verdant_whip_hand` 同じ鞭の、手に持つとき用の垂れた形 (128×128) | 466 |
| `prism_hammer` 虹晶の大槌 (名前は仮。128×128) | 289 |
| `sand_king_sun` 砂王の双剣・右手 (金の太陽の剣。128×128) | 158 |
| `sand_king_wind` 砂王の双剣・左手 (石の翼の剣。128×128) | 162 |
| `mist_longbow` 霧の長弓・矢なし (128×128) | 159 |
| `mist_longbow_pull_0`〜`5` 同じ弓を引いた形・矢つき (テクスチャは `mist_longbow.png` を共用) | 各 177 |
| `mist_longbow_aura` 弓に重ねる霧の輪 (64×64) | 33 |
| `sunlit_sand_king_sun` 陽光の砂王の双剣・右手 (元 158。128×128) | 286 |
| `sunlit_sand_king_wind` 陽光の砂王の双剣・左手 (元 162。128×128) | 297 |
| `sunlit_mist_longbow` 陽光の霧の長弓・矢なし (元 159。128×128) | 352 |
| `sunlit_mist_longbow_pull_0`〜`5` 同じ弓を引いた形・矢つき (テクスチャは `sunlit_mist_longbow.png` を共用) | 各 370 |
| `sunlit_mist_longbow_aura` 弓に重ねる霧の輪 (元 33。64×64) | 41 |
| `withered_king_axe` 枯王の大斧 (128×128) | 395 |
| `withered_king_axe_aura` 大斧に重ねる浮く魂の火と粒 (32×32) | 19 |
| `soulfire_staff` 魂火の杖 (128×128) | 208 |
| `soulfire_staff_flame` 杖に重ねる炎・粒・泡・紫の渦 (64×64、8コマの動くテクスチャ) | 53 |
| `sun_greatsword_flame_1`〜`3` 大剣に重ねる伸びる炎の刃 | 各 8 |

- 置き場所: `assets/delversrealm/models/item/<名前>.json` と `assets/delversrealm/textures/item/<名前>.png`。別に、このモデルを指すアイテム定義 `assets/delversrealm/items/<名前>.json` が要る
- `.json` の中のテクスチャの参照先は `delversrealm:item/<名前>`。置き場所を変えるときはここも直す
- 結晶の部品には `light_emission` を付けてある (暗い所でも明るく見える)。不要なら 0 にする
- 作り直し: `python3 build_<名前>.py` のあと、必ず `node ../../tools/blockbench/finish_item.cjs <名前>/<名前>.bbmodel` (Blockbench 本体で保存と書き出しをし、開き直して部品のずれを照合する)
- 確認画像と検査: `python3 preview.py <名前> <作業フォルダ>` (大鎌・大槌・双剣・長弓・大斧・杖は最後に `wide` を付ける)
- 持ち方の確認: `node ../../tools/blockbench/display_shots.cjs <bbmodel> <出力の頭>`
- 部品は1つの軸だけで回す。回転の順序が違う環境でもずれない

動きは `<名前>_moves/`。体が倒れて泳いでいる時用の動きは [`SWIM_MOVES.md`](SWIM_MOVES.md)。

## 翠冠の茨鞭 (`verdant_whip/`, `verdant_whip_hand/`)

- 絵の S 字のまま手に持つと顔の前に大きく浮くので、手に持つときだけ別のモデルに切り替える。部品と塗りは同じで、節を並べる曲線だけが違う
- 切り替えは `verdant_whip/items/verdant_whip.json` (アイテム定義。`assets/delversrealm/items/` へ置く)。2つのモデルとテクスチャの両方が要る
- 手持ちの形は、王冠の先から前へ垂れ、折り返して足元から後ろへ流れる。長さは手から前へ約1.2マス、後ろへ約2.5マス
- 振る動きには、節ごとにボーンを分けたしなる鞭を使う。**[`verdant_whip_moves/`](verdant_whip_moves/README.md)**: 前に打つ・横に薙ぎ払う・乱れ打ち・叩きつけの4つと演出
- 作り直し: `python3 build_verdant_whip.py [名前]` のあと2つとも `finish_item.cjs`

## 砂王の双剣 (`sand_king_sun/`, `sand_king_wind/`)

- 2本で1組。右手に金の太陽の剣、左手に石の翼の剣を描く。どちらのモデルにも右手用・左手用の持ち方が入っていて、どちらの手でも斬る側が下を向く
- アイテムを1つにまとめる見本が `sand_king_sun/items/sand_king_twinblades.json` (アイテム定義。`assets/delversrealm/items/` へ置く)。右手では金、左手では石、**持ち物欄・地面・額縁・棚では2本が X に交差**して見える
- 右手に1つ持つだけで両手に描くには、ゲーム側で左手の描画 (`display_context` を左手にして同じアイテムを描く) を足す
- 作り直し: `python3 build_sand_king_swords.py [名前]` のあと2つとも `finish_item.cjs`

## 霧の長弓 (`mist_longbow/`)

- モデルは8つ、テクスチャは2枚 (`mist_longbow.png` と `mist_longbow_aura.png`)
- 切り替えは `items/mist_longbow.json` (アイテム定義。`assets/delversrealm/items/` へ置く)。右クリックで引いている間は、使っている秒数で `pull_0`〜`5` に変わる。技で引く時は `custom_model_data` の floats の 1 つ目に 1〜6 を入れる。持ち物欄・地面・額縁・棚では霧の輪も重なる
- 手に持っている時の霧の輪は、動く演出モデル `mist_longbow_moves/mist_aura` を使う (アイテム側では描かない)
- 作り直し: `python3 build_mist_longbow.py` のあと8つとも `finish_item.cjs`

## 陽光の双剣と長弓 (`sunlit_sand_king_sun/`, `sunlit_sand_king_wind/`, `sunlit_mist_longbow/`)

- 砂王の双剣と霧の長弓に、陽光の飾りを足した別版。双剣は鍔の光輪と刃のくぼみに浮く太陽、長弓は握りの前の光の弧と、腕・先端の太陽が目印。**元の部品と、手に持つ位置・大きさは同じ**なので、`sand_king_moves/` と `mist_longbow_moves/` の動きと演出がそのまま使える。名前と ID は仮
- アイテム定義は `sunlit_sand_king_sun/items/sunlit_sand_king_twinblades.json` と `sunlit_mist_longbow/items/sunlit_mist_longbow.json`。中身の作りは元と同じ
- 作り直し: `python3 build_sunlit_weapons.py [sun wind bow]` のあと、できた 10 モデルとも `finish_item.cjs`

## 枯王の大斧 (`withered_king_axe/`)

- 手に持つ時は大きい刃と垂れ布が下を向く (右手・左手とも)
- `items/withered_king_axe.json` (アイテム定義。`assets/delversrealm/items/` へ置く) で、持ち物欄・地面・額縁・棚では浮く火と粒 `withered_king_axe_aura` も重なる。手に持っている時は、動く演出モデル `withered_king_axe_moves/king_aura` を使う (アイテム側では描かない)
- 作り直し: `python3 build_withered_king_axe.py` のあと2つとも `finish_item.cjs`

## 魂火の杖 (`soulfire_staff/`)

- 手に持つ時は、頭を少し上へ向け、輪の口が上・灯籠が下になる (右手・左手とも)
- `items/soulfire_staff.json` (アイテム定義。`assets/delversrealm/items/` へ置く) で、持ち物欄・地面・額縁・棚では長い炎と粒 `soulfire_staff_flame` も重なる。`.png.mcmeta` も必ず一緒に `textures/item/` へ置く。手に持っている時は、動く演出モデル `soulfire_staff_moves/soul_flame` を使う (アイテム側では描かない)
- 作り直し: `python3 build_soulfire_staff.py` のあと2つとも `finish_item.cjs`

## 冥魂の大斧と杖 (`abyssal_withered_king_axe/`, `abyssal_soulfire_staff/`)

- 枯王の大斧と魂火の杖の強化版。持ち方・長さ・まとまりの名前は元と同じ。説明は `../abyssal/README_1.md`、作り直しは `python3 build_abyssal_weapons.py [axe staff]` のあと4つとも `finish_item.cjs`

## 伸びる炎の刃 (`sun_greatsword_flame/`)

- 大剣のモデルは変えず、炎だけのモデルを重ねて描く。持ち方の値を合わせてあるので、そのまま重ねれば位置が合う
- 長さは大剣だけを 1 とすると、段階 1 が約 1.2 倍、2 が約 1.4 倍、3 が約 1.7 倍
- `.png` は縦に 8 コマ並んだ動くテクスチャ。`.png.mcmeta` も必ず一緒に `textures/item/` へ置く
- `items/sun_greatsword.json` はアイテム定義の見本 (`assets/delversrealm/items/` へ置く)。`custom_model_data` の floats の 1 つ目が 0 なら大剣だけ、1〜3 で炎の段階。持ち物欄・地面・額縁・棚では大剣だけを描く
- 発動時は 1 → 2 → 3、終わりは 3 → 2 → 1 → 0 と、2〜3 tick ずつ (GIF は 6 tick ずつ) 切り替えると伸び縮みして見える
- 作り直し: `python3 build_sun_greatsword_flame.py` のあと 3 つとも `finish_item.cjs`。重ねた確認用モデルは `combine.py`

## 武器の動きと演出

- `thunder_sword_moves/`: 雷晶の剣の動き18本 (15秒間連打できる瞬間移動突進・前方への連続瞬間移動斬りを追加) と演出用モデル6つ。使い方は中の `README.md`
- `sun_greatsword_moves/`: 陽鉄の大剣 (両手持ち) の動き18本 (溜めて放つ超巨大斬撃・溶岩の亀裂を追加) と演出用モデル6つ。使い方は中の `README.md`。演出を作る共通の道具は `fxkit.py`
- `umbral_scythe_moves/`: 冥晶の大鎌 (両手持ち) の動き22本 (振り回して投げるブーメラン・分裂する巨大斬撃を追加) と演出用モデル5つ。使い方は中の `README.md`
- 動きの共通の道具は `movekit.py` (プレイヤー用ひな形は右腕が -X)。確認画像は `preview_moves.py` / `preview_fx.py`、撮影は `tools/blockbench/cam_shots.cjs`、仕上げの照合は `tools/blockbench/finish_modded.cjs`
- `poseidon_trident_moves/`: ポセイドンの三叉槍の動き14本 (突き・投げ・受け止め・突進) と演出用モデル4つ。使い方は中の `README.md`
- `prism_hammer_moves/`: 虹晶の大槌の動き18本 (横殴り・叩きつけ・ブーメラン・溜めてバット振り) と演出用モデル5つ。使い方は中の `README.md`。飛んでいく物まで写す引いた確認画像は `preview_wide.py`、重ねる演出の置き方は `overlay.py`
- `sand_king_moves/`: 砂王の双剣の動き36本 (左右交互の斬り・背後への回り込み・乱れ斬り・砂煙・刃を投げて戻す) と演出用モデル7つ。使い方は中の `README.md`。**ひな形に左手用の `weapon_left` ボーンを足してある**。双剣用の道具は `dualkit.py`
- `mist_longbow_moves/`: 霧の長弓の動き27本 (弓で払う・引き絞って撃つ・矢の雨・後ろ跳び撃ち・鈍足の霧の矢) と演出用モデル7つ。使い方は中の `README.md`。**ひな形に弦の位置を表す `bow_string` ボーンを足してある**。弓用の道具は `bowkit.py`
- `withered_king_axe_moves/`: 枯王の大斧 (両手持ち) の動き33本 (大振り・押している間の回転斬り・根で足止め・守り崩し・投げて戻す) と演出用モデル7つ。使い方は中の `README.md`
- `soulfire_staff_moves/`: 魂火の杖の動き21本 (火の玉・火柱・回復・仲間の強化・大きな炎の輪) と演出用モデル8つ。使い方は中の `README.md`。**ひな形に、炎がいつも真上へ昇る `staff_flame` ボーンを足してある**。杖用の道具は `staffkit.py`
