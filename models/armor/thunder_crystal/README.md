# 紫電の雷晶シリーズ (防具4点)

![着た姿](preview/set.png)
![4点とアイコン](preview/pieces.png)

動き: [浮く部分 `float`](preview/float.gif) / [歩いたところ (見本だけ)](preview/walk.gif)

| 部位 | 日本語名 | ファイル名の頭 | 部品 | 使うボーン |
|---|---|---|---|---|
| ヘルメット | 紫電の雷晶兜 | `thunder_crystal_helmet` | 101 | head (gem, right_arc, left_arc) |
| チェスト | 紫電の雷晶胸当て | `thunder_crystal_chestplate` | 96 | body (core, cape), right_arm, left_arm |
| レギンス | 紫電の雷晶脚甲 | `thunder_crystal_leggings` | 74 | body (star, tabard), right_leg (right_bolt), left_leg (left_bolt) |
| ブーツ | 紫電の雷晶足甲 | `thunder_crystal_boots` | 54 | right_leg (right_zigs, right_ring), left_leg (left_zigs, left_ring) |

ID の `thunder_crystal` は仮。かっこの中は、動く部分の子ボーン。`createLayer()` の大きさは4点とも 128×128、画像は 512×512 で、そのまま使える。

## 部位ごとのフォルダ

- `*.bbmodel` … Blockbench の Modded Entity (回転順 ZYX)。動き `float` (6秒のループ) 入り
- `*_texture.png` … テクスチャ。透明度は 0 と 255 だけなので、ふつうの切り抜き (cutout) の描画でよい
- `*_glow.png` … 雷晶・稲妻・目など光る所だけの重ね用。発光の描画 (eyes など) でもう一度重ねると、暗い所で光る
- `ThunderCrystal*Model.java` … 形 (`createLayer()`) と動き (`animateFloat(root, 秒)`)。Mojang 名
- `*_icon.png` … 持ち物欄のアイコン 64×64

`preview/thunder_crystal_set.bbmodel` は、簡単な体に4点を着せた確認用。ゲームには入れない。

## 動き

- 兜: 額の宝石が脈打ち、電気の輪が2本の角のまわりを回りながら上下する
- 胸: 檻の中の雷の核が細かく脈打つ。マントが揺れ、**脚を後ろへ振ると持ち上がる**
- 脚: 星の留め具が脈打ち、腿の稲妻がちらつく。前垂れが揺れ、**脚を前へ振ると持ち上がる**
- 靴: 稲妻の形の結晶が浮き沈みし、足元の雷の輪が回る

マントと前垂れは、`animateFloat` が `right_leg` と `left_leg` の `xRot` を読んで動かす。

## ゲームへの入れ方

- `createLayer()` を ModelLayer に登録し、Fabric の防具用の描画 (`ArmorRenderer`) から描く。バニラの防具用テクスチャでは形が出ない
- 7つのボーン (head, hat, body, right_arm, left_arm, right_leg, left_leg) は空でも全部入れてある。着ている人の姿勢を写せば体についてくる
- 毎フレーム、姿勢を初期値へ戻して写した**あとに** `animateFloat(root, ageInTicks / 20)` を呼ぶ。胸当てとレギンスは脚の角度を使うので、脚の姿勢も必ず写す
- **裏も描く設定 (NoCull) が必須**。金属の輪・マント・垂れ・稲妻は、透明な所のある箱や板でできている

## 絵から変えた所

- 絵のまわりの紫のもやは、切り抜きの描画では出せないので入れていない。ほしいときは粒子で足す。代わりに、角のまわりに電気の輪を足した
- 絵のすねは宙に浮いた細い結晶だが、脚が中に入るので、脚を包む太さにした (前が雷晶、後ろが黒鉄)
- 足元の輪は、靴に隠れないように絵より大きくした。靴底から輪へ落ちる稲妻は、靴が地面についているので入れていない
- 腕に手甲を足した (絵は肩だけで、腕がむき出しになるため)
- 絵に描かれていない背中は、兜に枝分かれする稲妻、マントの留め具に金の枠の宝石を付けた

## 確かめたこと

- Blockbench で保存して開き直したときの形と動きのずれ 0.0001、割り当て漏れの面 0
- 見える面のちらつき 0 (4点それぞれと、全部着たとき)
- Java: 仮の受け皿でコンパイルして動かし、全部品の位置が一致 (静止と動きで、ずれ 0.0002 以下)。脚に合わせてマントと前垂れが持ち上がる動きは、Blockbench の `walk` で見た目を確かめたもので、Java 側の照合には入っていない
- 首を横に45度回すと、兜の垂れが肩に最大で約 2.4 ドットめり込む
- **まだ: 本物の Minecraft 26.1.2 でのコンパイルと、ゲーム内での見た目**
