# 枯王シリーズ (防具4点)

![着た姿](preview/set.png)
![4点とアイコン](preview/pieces.png)

動き: [布の揺れ `float`](preview/float.gif) / [歩いたところ (見本だけ)](preview/walk.gif)

| 部位 | 日本語名 | ファイル名の頭 | 部品 | 使うボーン |
|---|---|---|---|---|
| ヘルメット | 枯王の冠兜 | `withered_king_helmet` | 48 | head, body |
| チェスト | 枯王の胸甲 | `withered_king_chestplate` | 82 | body (tabard, rear), right_arm, left_arm, right_leg, left_leg |
| レギンス | 枯王の脚甲 | `withered_king_leggings` | 52 | body (apron, apron_b), right_leg, left_leg |
| ブーツ | 枯王の鉄靴 | `withered_king_boots` | 42 | right_leg, left_leg |

絵に名前がなかったので、シリーズ名・部位の名前・ID の `withered_king` は仮 (枯王の大斧に合わせた)。合計 224 部品。かっこの中は、動く部分の子ボーン。`createLayer()` の大きさは4点とも 128×128、画像は 512×512。

## 部位ごとのフォルダ

- `*.bbmodel` … Blockbench の Modded Entity (回転順 ZYX)。動き `float` (6秒のループ) 入り
- `*_texture.png` … テクスチャ。透明度は 0 と 255 だけなので、ふつうの切り抜き (cutout) の描画でよい
- 光る所はないので `*_glow.png` はない
- `WitheredKing*Model.java` … 形 (`createLayer()`) と動き (`animateFloat(root, 秒)`)。Mojang 名
- `*_icon.png` … 持ち物欄のアイコン 64×64

`preview/withered_king_set.bbmodel` は、簡単な体に4点を着せた確認用。ゲームには入れない。

## 動き

- 兜と靴: 動く所はない (鉄と枯れ枝なので)。`float` は空
- 胸: 前と後ろの裂けた布が揺れる。前は**脚を前へ**、後ろは**脚を後ろへ**振ると持ち上がる
- 脚: 前と後ろの布が、同じように脚に合わせて動く

脚に合わせる動きは、`animateFloat` が `right_leg` と `left_leg` の `xRot` を読んで決める。

## ゲームへの入れ方

- `createLayer()` を ModelLayer に登録し、Fabric の防具用の描画 (`ArmorRenderer`) から描く。バニラの防具用テクスチャでは形が出ない
- 7つのボーン (head, hat, body, right_arm, left_arm, right_leg, left_leg) は空でも全部入れてある
- **部位ごとにボーンを隠す処理はしない**。兜の首まわりは `body` に、胸当ての草摺や裾は `right_leg` / `left_leg` に付いている。「兜は頭だけ」「胸当ては胴と腕だけ」を表示する作りだと、そこが消える
- 毎フレーム、姿勢を初期値へ戻して写した**あとに** `animateFloat(root, ageInTicks / 20)` を呼ぶ。胸当てとレギンスは脚の角度を使うので、脚の姿勢も必ず写す
- **裏も描く設定 (NoCull) が必須**。布や切り抜きの板は、透明な所のある板や箱でできている

## 絵から変えた所

- 細い枝は、立方体の棒と、枝の絵を切り抜いた薄い板を重ねて作った (全部を棒にすると太くなり、部品も増える)。真横から見ると枝の一部は細い線に見える
- 胸から下がる鎖2本は、草摺の横の鎖と合わせて動かない部品にした
- 全部着ると、襟の枝・胸の枯れ木・腰の枝が正面で重なってにぎやかになる
- 絵のブーツは縦に長いが、脚の長さ (12ドット) に膝まわりと一緒に収まるよう、高さを約6.5ドットにした

## 確かめたこと

- Blockbench で保存して開き直したときの形と動きのずれ 0.0001 以下、割り当て漏れの面 0
- 見える面のちらつき 0 (4点それぞれと、全部着たとき)
- Java: 仮の受け皿でコンパイルして動かし、全部品の位置が一致 (静止と動きで、ずれ 0.0003 以下)。脚に合わせて布が持ち上がる動きは、Blockbench の `walk` で見た目を確かめたもので、Java 側の照合には入っていない
- 重なり: 首を横に45度回すと肩当てに約3.4ドット、下へ40度傾けると面が胸板に約2.8ドット、上へ40度で首の後ろの板が肩に約3ドット入る。大股で歩くと、脚の裂けた布が腰の枝に約3.9ドット入る
- **まだ: 本物の Minecraft 26.1.2 でのコンパイルと、ゲーム内での見た目**
