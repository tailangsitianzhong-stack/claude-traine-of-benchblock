# 大晶の霊廟シリーズ (防具4点)

![着た姿](preview/set.png)
![4点とアイコン](preview/pieces.png)

動き: [浮く部分 `float`](preview/float.gif) / [歩いたところ (見本だけ)](preview/walk.gif)

| 部位 | 日本語名 | ファイル名の頭 | 部品 | 使うボーン |
|---|---|---|---|---|
| ヘルメット | 大晶の霊廟兜 | `great_crystal_helmet` | 80 | head (crown_gem, crown_shards, eye) |
| チェスト | 大晶の霊廟胸当て | `great_crystal_chestplate` | 56 | body (heart, cape), right_arm, left_arm |
| レギンス | 大晶の霊廟脚甲 | `great_crystal_leggings` | 52 | body (tabard), right_leg, left_leg |
| ブーツ | 大晶の霊廟足甲 | `great_crystal_boots` | 34 | right_leg (right_swirl), left_leg (left_swirl) |

ID の `great_crystal` は仮。かっこの中は、動く部分の子ボーン。`createLayer()` の大きさは4点とも 128×128、画像は 512×512 で、そのまま使える。

## 部位ごとのフォルダ

- `*.bbmodel` … Blockbench の Modded Entity (回転順 ZYX)。動き `float` (6秒のループ) 入り
- `*_texture.png` … テクスチャ。透明度は 0 と 255 だけなので、ふつうの切り抜き (cutout) の描画でよい
- `*_glow.png` … 結晶など光る所だけの重ね用。発光の描画 (eyes など) でもう一度重ねると、暗い所で光る
- `GreatCrystal*Model.java` … 形 (`createLayer()`) と動き (`animateFloat(root, 秒)`)。Mojang 名
- `*_icon.png` … 持ち物欄のアイコン 64×64

`preview/great_crystal_set.bbmodel` は、簡単な体に4点を着せた確認用。ゲームには入れない。

## 動き

- 兜: 頭の上の大結晶が回って上下し、まわりのかけらが逆向きに回る。顔のひし形が脈打つ
- 胸: 宝石の芯が脈打ち、マントが揺れる / 脚: 前垂れが揺れる / 靴: 足元の光の輪が回る
- **マントと前垂れは、脚の振りに合わせて持ち上がる** (歩いても脚が突き抜けにくい)。`animateFloat` が `right_leg` と `left_leg` の `xRot` を読んで決める

## ゲームへの入れ方

- `createLayer()` を ModelLayer に登録し、Fabric の防具用の描画 (`ArmorRenderer`) から描く。バニラの防具用テクスチャでは形が出ない
- 7つのボーン (head, hat, body, right_arm, left_arm, right_leg, left_leg) は空でも全部入れてある。着ている人の姿勢を写せば体についてくる
- 毎フレーム、姿勢を初期値へ戻して写した**あとに** `animateFloat(root, ageInTicks / 20)` を呼ぶ。胸当てとレギンスは脚の角度を使うので、脚の姿勢も必ず写す
- **裏も描く設定 (NoCull) が必須**。マント・浮くかけら・宝石・足元の輪は、透明な所のある板でできている

## 絵から変えた所

- 絵のまわりの水色のもやは、切り抜きの描画では出せないので入れていない。ほしいときは粒子で足す
- 肩の大結晶は、兜の角に当たらないように絵より低くした
- 腕に結晶の手甲を足した (絵は肩だけで、腕がむき出しになるため)。兜と胸当ての背中には、結晶の入った壁のくぼみをつけた
- 4点を同時に着ると、レギンスのすねと膝の宝石はブーツにほぼ隠れる

## 確かめたこと

- Blockbench で保存して開き直したときの形と動きのずれ 0.0001、割り当て漏れの面 0
- 見える面のちらつき 0 (4点それぞれと、全部着たとき)
- Java: 仮の受け皿でコンパイルして動かし、全部品の位置が一致 (静止と動きで、ずれ 0.0002 以下)。脚に合わせて持ち上がる動きは、Blockbench の `walk` で見た目を確かめたもので、Java 側の照合には入っていない
- 首を大きく振ると、兜が胸当てに最大で約 2.4 ドットめり込む
- **まだ: 本物の Minecraft 26.1.2 でのコンパイルと、ゲーム内での見た目**
