# 大海の海王シリーズ (防具4点)

![着た姿](preview/set.png)
![4点とアイコン](preview/pieces.png)

動き: [浮く部分 `float`](preview/float.gif) / [歩いたところ (見本だけ)](preview/walk.gif)

| 部位 | 日本語名 | ファイル名の頭 | 部品 | 使うボーン |
|---|---|---|---|---|
| ヘルメット | 大海の海王兜 | `sea_king_helmet` | 132 | head (orb, orb_small, right_drops, left_drops) |
| チェスト | 大海の海王胸当て | `sea_king_chestplate` | 136 | body (heart, drops, bubbles), right_arm, left_arm |
| レギンス | 大海の海王脚甲 | `sea_king_leggings` | 76 | body (tabard), right_leg (right_stream), left_leg (left_stream) |
| ブーツ | 大海の海王足甲 | `sea_king_boots` | 68 | right_leg (right_orb, right_halo, right_swirl), left_leg (同じく left_) |

ID の `sea_king` は仮。かっこの中は、動く部分の子ボーン。`createLayer()` の大きさは4点とも 128×128、画像は 512×512 で、そのまま使える。

**胸当ては左右が違う**: キャラの右肩 (絵では左側) が砕ける大波、左肩が三叉槍とサンゴ。

## 部位ごとのフォルダ

- `*.bbmodel` … Blockbench の Modded Entity (回転順 ZYX)。動き `float` (6秒のループ) 入り
- `*_texture.png` … テクスチャ。透明度は 0 と 255 だけなので、ふつうの切り抜き (cutout) の描画でよい
- `*_glow.png` … 水の玉・泡・渦など光る所だけの重ね用。発光の描画 (eyes など) でもう一度重ねると、暗い所で光る
- `SeaKing*Model.java` … 形 (`createLayer()`) と動き (`animateFloat(root, 秒)`)。Mojang 名
- `*_icon.png` … 持ち物欄のアイコン 64×64

`preview/sea_king_set.bbmodel` は、簡単な体に4点を着せた確認用。ゲームには入れない。

## 動き

- 兜: 顔の水の玉が浮き沈みして脈打ち、小さな泡がまわりを回る。左右のしずくが上下する
- 胸: 肋骨の中の大きなしずくが脈打ち、腰のしずくと泡が上下する
- 脚: 水の帯がすねのまわりを流れる。前垂れが揺れ、**脚を前へ振ると持ち上がる** (`animateFloat` が `right_leg` と `left_leg` の `xRot` を読む)
- 靴: 水の玉が浮き、金の輪が回り、足元の渦が回る

## ゲームへの入れ方

- `createLayer()` を ModelLayer に登録し、Fabric の防具用の描画 (`ArmorRenderer`) から描く。バニラの防具用テクスチャでは形が出ない
- 7つのボーン (head, hat, body, right_arm, left_arm, right_leg, left_leg) は空でも全部入れてある。着ている人の姿勢を写せば体についてくる
- 毎フレーム、姿勢を初期値へ戻して写した**あとに** `animateFloat(root, ageInTicks / 20)` を呼ぶ。レギンスは脚の角度を使うので、脚の姿勢も必ず写す
- **裏も描く設定 (NoCull) が必須**。金の輪・肋骨・しずく・布・渦は、透明な所のある箱や板でできている

## 絵から変えた所

- 絵のまわりの水色のもやは、切り抜きの描画では出せないので入れていない。ほしいときは粒子で足す
- 絵の胸当ては肋骨の中が空だが、着ると体が見えるので、深海の色の下地と渦を描いた
- 絵のすねは細い結晶だが、脚が中に入るので、脚を包む太さにした
- 靴の上に浮く輪と玉は、脚と重ならないように足の甲の上 (すねの前) に置いた
- 腕に手甲を足した (絵は肩だけで、腕がむき出しになるため)

## 確かめたこと

- Blockbench で保存して開き直したときの形と動きのずれ 0.0001、割り当て漏れの面 0
- 見える面のちらつき 0 (4点それぞれと、全部着たとき)
- Java: 仮の受け皿でコンパイルして動かし、全部品の位置が一致 (静止と動きで、ずれ 0.0002 以下)。脚に合わせて前垂れが持ち上がる動きは、Blockbench の `walk` で見た目を確かめたもので、Java 側の照合には入っていない
- 首を横に45度回すと、兜の頬当てが肩に最大で約 2.9 ドットめり込む
- **まだ: 本物の Minecraft 26.1.2 でのコンパイルと、ゲーム内での見た目**
