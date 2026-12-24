# 緑王シリーズ (防具4点)

![着た姿](verdant_king/preview/set.png)
![4点とアイコン](verdant_king/preview/pieces.png)

動き: [浮く部分 `float`](verdant_king/preview/float.gif) / [歩いたところ (見本だけ)](verdant_king/preview/walk.gif)

| 部位 | ファイル名の頭 | 部品 | テクスチャ (画像) | 使うボーン |
|---|---|---|---|---|
| ヘルメット | `verdant_king_helmet` | 225 | 512×512 | head (halo, halo_gem, crown, crown_gem) |
| チェスト | `verdant_king_chestplate` | 389 | 512×512 | body (core, float_low, float_back), right_arm, left_arm |
| レギンス | `verdant_king_leggings` | 179 | 512×512 | body, right_leg (right_knee), left_leg (left_knee) |
| ブーツ | `verdant_king_boots` | 154 | 512×512 | right_leg (right_halo, right_swirl), left_leg (left_halo, left_swirl) |

英語名 `verdant_king` は仮。かっこの中は、浮いて動く部分の子ボーン。

## 部位ごとのフォルダ (`verdant_king/<部位>/`)

- `*.bbmodel` … Blockbench の Modded Entity (回転順 ZYX)。動き `float` (6秒のループ) 入り
- `*_texture.png` … テクスチャ。透明度は 0 と 255 だけなので、ふつうの切り抜き (cutout) の描画でよい
- `*_glow.png` … 光る所だけの重ね用。暗い所で光らせるときに発光の描画 (eyes など) でもう一度重ねる
- `VerdantKing*Model.java` … 形 (`createLayer()`) と浮く動き (`animateFloat(root, 秒)`)。Mojang 名
- `*_icon.png` … 持ち物欄のアイコン 64×64

`verdant_king/preview/verdant_king_set.bbmodel` は、簡単な体に4点を着せた確認用。ゲームには入れない。

## ゲームへの入れ方

- バニラの防具用テクスチャ (`textures/entity/equipment/...`) では形が出ない。`createLayer()` を ModelLayer として登録し、Fabric の防具用の描画 (`ArmorRenderer`) から描く
- 7つのボーン (head, hat, body, right_arm, left_arm, right_leg, left_leg) は空でも全部入れてある。`new HumanoidModel<>(root)` にそのまま渡し、着ている人の姿勢を写せば体についてくる
- 毎フレーム、姿勢を写したあとに `animateFloat(root, ageInTicks / 20)` を呼ぶ。先に姿勢を初期値へ戻すこと (戻さないと動きがたまっていく)
- **裏も描く設定 (NoCull) が必須**。金の輪は「大きな箱に輪の所だけを塗り、残りを透明にしたもの」なので、裏を描かないと輪の向こう側が消える。葉と足元の渦も薄い板
- `createLayer()` の大きさは4点とも 128×128。画像は 512×512 (輪の縁をなめらかにするため、1ユニットに4ドット分の細かさ) で、そのまま使える
- 部品は4点で 947 個 (はじめの 1361 個から約3割減らした)。着た人が画面に大勢並ぶ場面では重さを確かめる

## 知っておくこと

- **マントとエリトラは、背中の結晶の扇と重なる**。着ている間はマントを出さないのがおすすめ
- 頭を大きく上下左右に向けると、兜の壁や垂れた根が、肩当てと背中の結晶に 2〜3.4 ドットほどめり込む。首を止めないかぎり避けられない大きさなので、そのままにしてある
- ブーツの渦は脚についている。歩くと足といっしょに傾く。地面に貼りたいときは、渦 (`right_swirl`, `left_swirl`) を隠して別の演出で出す
- 絵のブーツは筒の上に輪が高く浮くが、レギンスの膝と重ならないように低くしてある

## 部品の減らし方

![減らす前と後](verdant_king/preview/compare.png)

- 金の輪: 棒を12本並べる代わりに、角度を変えて重ねた2〜3個の箱に輪を塗る
- 輪のとげ: 向かい合う2本を、体の中を通る1本にまとめる
- つる・根: ほぼまっすぐ続く節を1本にまとめる
- 王冠の穂先: 切り抜いた板と芯の2個。小さい結晶は2段、小さいとげは1個
- どこからも見えない部品を外す (11個)

## 作り直し

```
python3 build_verdant_king.py [helmet chestplate leggings boots set]
python3 check_armor.py                      # 面のちらつき
node ../../tools/blockbench/finish_modded.cjs verdant_king/<部位>/verdant_king_<部位>.bbmodel
python3 export_java.py                      # Java。仮の受け皿でコンパイルして動かし、位置を照合する (javac が要る)
```

- `armorkit.py` … 防具用の道具 (結晶・金の輪・つる・宝石・苔、左右の写し)。次の防具にも使える
- `visible.py` … どの姿・どの角度からもほとんど見えない部品を探し、`hidden.json` に書く (作るときに外される)
- `make_preview.py`, `icon_pose.py` … 見本画像とアイコン

## 確かめたこと

- Blockbench で保存して開き直したときの形と動きのずれ 0.0001、割り当て漏れの面 0
- 見える面のちらつき 0 (4点それぞれと、全部着たとき)
- Java: 仮の受け皿でコンパイルして動かし、全部品の位置が一致 (静止と動きで、ずれ 0.0003 以下)
- **まだ: 本物の Minecraft 26.1.2 でのコンパイルと、ゲーム内での見た目**
