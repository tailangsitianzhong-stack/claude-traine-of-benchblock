# 血冥の魂シリーズ (防具4点)

![着た姿](preview/set.png)
![4点とアイコン](preview/pieces.png)

動き: [浮く部分 `float`](preview/float.gif) / [歩いたところ (見本だけ)](preview/walk.gif)

| 部位 | 日本語名 | ファイル名の頭 | 部品 | 使うボーン |
|---|---|---|---|---|
| ヘルメット | 血冥の魂兜 | `blood_soul_helmet` | 66 | head (crown_gem, soul) |
| チェスト | 血冥の魂胸当て | `blood_soul_chestplate` | 123 | body (heart, right_wing, left_wing, cape), right_arm, left_arm |
| レギンス | 血冥の魂脚甲 | `blood_soul_leggings` | 58 | body (tabard), right_leg (right_arc), left_leg (left_arc) |
| ブーツ | 血冥の魂足甲 | `blood_soul_boots` | 42 | right_leg (right_ring), left_leg (left_ring) |

ID の `blood_soul` は仮。かっこの中は、動く部分の子ボーン。`createLayer()` の大きさは4点とも 128×128、画像は 512×512 で、そのまま使える。

## 部位ごとのフォルダ

- `*.bbmodel` … Blockbench の Modded Entity (回転順 ZYX)。動き `float` (6秒のループ) 入り
- `*_texture.png` … テクスチャ。透明度は 0 と 255 だけなので、ふつうの切り抜き (cutout) の描画でよい
- `*_glow.png` … 魂・心臓・血晶の明るい所・炎など、光る所だけの重ね用。発光の描画 (eyes など) でもう一度重ねると、暗い所で光る
- `BloodSoul*Model.java` … 形 (`createLayer()`) と動き (`animateFloat(root, 秒)`)。Mojang 名
- `*_icon.png` … 持ち物欄のアイコン 64×64

`preview/blood_soul_set.bbmodel` は、簡単な体に4点を着せた確認用。ゲームには入れない。

## 動き

- 兜: 頭上の血晶が回りながら浮き沈みし、顔の奥の魂が脈打つ
- 胸: 心臓が脈打ち、翼がゆっくり前後に開閉する。マントが揺れ、**脚を後ろへ振ると持ち上がる**
- 脚: 紫の電気がすねのまわりを走る。前垂れが揺れ、**脚を前へ振ると持ち上がる**
- 靴: 足元の炎の輪が回る

マントと前垂れは、`animateFloat` が `right_leg` と `left_leg` の `xRot` を読んで動かす。

## ゲームへの入れ方

- `createLayer()` を ModelLayer に登録し、Fabric の防具用の描画 (`ArmorRenderer`) から描く。バニラの防具用テクスチャでは形が出ない
- 7つのボーン (head, hat, body, right_arm, left_arm, right_leg, left_leg) は空でも全部入れてある。着ている人の姿勢を写せば体についてくる
- 毎フレーム、姿勢を初期値へ戻して写した**あとに** `animateFloat(root, ageInTicks / 20)` を呼ぶ。胸当てとレギンスは脚の角度を使うので、脚の姿勢も必ず写す
- **裏も描く設定 (NoCull) が必須**。血晶の羽・マント・垂れ・炎は、透明な所のある板でできている
- **翼は幅が約2.7ブロックある** (左右 ±21.4 ドット、背中側へ約12.6ドット)。飾りなので当たり判定はない。エリトラやマントと同時に出すと重なるので、胸当てを着ている間はそちらを描かないようにするとよい
- 翼だけ消したいときは、`body` の子の `right_wing` と `left_wing` の `visible` を false にする

## 絵から変えた所

- 絵のまわりの赤いもやは、切り抜きの描画では出せないので入れていない。ほしいときは粒子で足す
- 翼は、首を回しても角とぶつかりにくいように、背中から後ろへ離して付けた
- 絵のすねは細い結晶の柱だが、脚が中に入るので、脚を包む太さにした
- 両脚をつなぐ電気は、歩くと脚が離れるので、脚ごとに回る輪にした
- 腕に手甲を足した (絵は肩だけで、腕がむき出しになるため)

## 確かめたこと

- Blockbench で保存して開き直したときの形と動きのずれ 0.0001、割り当て漏れの面 0
- 見える面のちらつき 0 (4点それぞれと、全部着たとき)
- Java: 仮の受け皿でコンパイルして動かし、全部品の位置が一致 (静止と動きで、ずれ 0.0003 以下)。脚に合わせてマントと前垂れが持ち上がる動きは、Blockbench の `walk` で見た目を確かめたもので、Java 側の照合には入っていない
- 重なり: 首を横に45度回すと兜の垂れが肩に約 2.7 ドット、上か下へ40度傾けると角が翼の骨に約 2.7 ドット (どちらも最大)
- **まだ: 本物の Minecraft 26.1.2 でのコンパイルと、ゲーム内での見た目**
