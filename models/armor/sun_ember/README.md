# 陽鉄の熾火シリーズ (防具4点)

![着た姿](preview/set.png)
![4点とアイコン](preview/pieces.png)

動き: [浮く部分 `float`](preview/float.gif) / [歩いたところ (見本だけ)](preview/walk.gif)

| 部位 | 日本語名 | ファイル名の頭 | 部品 | 使うボーン |
|---|---|---|---|---|
| ヘルメット | 陽鉄の熾火兜 | `sun_ember_helmet` | 60 | head (right_embers, left_embers) |
| チェスト | 陽鉄の熾火胸当て | `sun_ember_chestplate` | 83 | body (sun, core), right_arm, left_arm |
| レギンス | 陽鉄の熾火脚甲 | `sun_ember_leggings` | 56 | body (belt_ring), right_leg (right_knee), left_leg (left_knee) |
| ブーツ | 陽鉄の熾火足甲 | `sun_ember_boots` | 32 | right_leg (right_swirl), left_leg (left_swirl) |

ID の `sun_ember` は仮。かっこの中は、動く部分の子ボーン。`createLayer()` の大きさは4点とも 128×128、画像は 512×512 で、そのまま使える。

## 部位ごとのフォルダ

- `*.bbmodel` … Blockbench の Modded Entity (回転順 ZYX)。動き `float` (6秒のループ) 入り
- `*_texture.png` … テクスチャ。透明度は 0 と 255 だけなので、ふつうの切り抜き (cutout) の描画でよい
- `*_glow.png` … 溶岩など光る所だけの重ね用。発光の描画 (eyes など) でもう一度重ねると、暗い所で光る
- `SunEmber*Model.java` … 形 (`createLayer()`) と動き (`animateFloat(root, 秒)`)。Mojang 名
- `*_icon.png` … 持ち物欄のアイコン 64×64

`preview/sun_ember_set.bbmodel` は、簡単な体に4点を着せた確認用。ゲームには入れない。

## 動き (`float`)

- 兜: 角のまわりを火の粉が回る / 胸: 炉の日輪が回り、芯が脈打つ
- 脚: 腰の板の輪がゆっくり回り (8枚が同じ形なので、6秒で1枚ぶん = 45度回って元の見た目に戻る)、膝の宝石が浮いて回る
- 靴: 足元の炎の輪が回る

## ゲームへの入れ方

- 緑王シリーズと同じ。`createLayer()` を ModelLayer に登録し、Fabric の防具用の描画 (`ArmorRenderer`) から描く。バニラの防具用テクスチャでは形が出ない
- 7つのボーン (head, hat, body, right_arm, left_arm, right_leg, left_leg) は空でも全部入れてある。着ている人の姿勢を写せば体についてくる
- 毎フレーム、姿勢を初期値へ戻して写したあとに `animateFloat(root, ageInTicks / 20)` を呼ぶ
- **裏も描く設定 (NoCull) が必須**。腰の輪のつなぎ目・炉の日輪・足元の炎は、透明な所のある板でできている

## 絵から変えた所

- 絵のまわりの橙のもやは、切り抜きの描画では出せないので入れていない。ほしいときは粒子で足す
- 腕に小さな手甲を足した (絵は肩だけで、腕がむき出しになるため)。背中には排熱口をつけた
- 4点を同時に着るとすねの部分が重なるので、膝とすねを縦に縮めた。着るとレギンスのすねはブーツにほぼ隠れる
- 兜をかぶると、胸の襟の城壁と溶岩は兜の中に隠れる

## 確かめたこと

- Blockbench で保存して開き直したときの形と動きのずれ 0.0001、割り当て漏れの面 0
- 見える面のちらつき 0 (4点それぞれと、全部着たとき)
- Java: 仮の受け皿でコンパイルして動かし、全部品の位置が一致 (静止と動きで、ずれ 0.0001 以下)
- 首を横に45度回すと、兜の後ろの垂れが肩の砦に最大で約 2.5 ドットめり込む
- **まだ: 本物の Minecraft 26.1.2 でのコンパイルと、ゲーム内での見た目**
