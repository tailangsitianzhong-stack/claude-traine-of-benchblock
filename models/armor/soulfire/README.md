# 魂火シリーズ (防具4点)

![着た姿](preview/set.png)
![4点とアイコン](preview/pieces.png)

動き: [炎と布の動き `float`](preview/float.gif) / [歩いたところ (見本だけ)](preview/walk.gif)

| 部位 | 日本語名 | ファイル名の頭 | 部品 | 使うボーン |
|---|---|---|---|---|
| ヘルメット | 魂火の冠頭巾 | `soulfire_helmet` | 45 | head (flame, flame_b, motes), body (scarf_tail, scarf_end) |
| チェスト | 魂火の法衣 | `soulfire_chestplate` | 76 | body (heart, tabard, rear), right_arm (right_flame, right_wisp), left_arm (left_flame, left_wisp), right_leg, left_leg (charm) |
| レギンス | 魂火の腰衣 | `soulfire_leggings` | 37 | body (apron, apron_b, lamp_r, lamp_l), right_leg, left_leg (lamp_s) |
| ブーツ | 魂火の長靴 | `soulfire_boots` | 34 | right_leg (right_fire), left_leg (left_fire) |

絵に名前がなかったので、シリーズ名・部位の名前・ID の `soulfire` は仮 (魂火の杖に合わせた)。合計 192 部品。かっこの中は、動く部分の子ボーン。`createLayer()` の大きさは4点とも 128×128、画像は 512×512。

## 部位ごとのフォルダ

- `*.bbmodel` … Blockbench の Modded Entity (回転順 ZYX)。動き `float` (6秒のループ) 入り
- `*_texture.png` … テクスチャ。透明度は 0 と 255 だけなので、ふつうの切り抜き (cutout) の描画でよい
- `*_glow.png` … 炎・灯籠・宝石・文字だけの重ね用。4点ともある。**明るさ最大で重ねて描く**と、暗い所でも燃えて見える
- `Soulfire*Model.java` … 形 (`createLayer()`) と動き (`animateFloat(root, 秒)`)。Mojang 名
- `*_icon.png` … 持ち物欄のアイコン 64×64

`preview/soulfire_set.bbmodel` は、簡単な体に4点を着せた確認用。ゲームには入れない。

## 動き

- 兜: 冠の炎は2組 (flame, flame_b) が交互にのび縮みしてゆらぐ。光の粒が回る。襟巻きの端が揺れる
- 胸: 両肩・袖口の炎と、灯籠のまわりの炎 (heart) がゆらぐ。前の垂れは脚を前へ、後ろの裾は脚を後ろへ振ると持ち上がる。腰の小さな灯籠が揺れる
- 脚: 灯籠3つが揺れる。前の布と正面の灯籠2つは**脚を前へ**、後ろの布は**脚を後ろへ**振ると持ち上がる
- 靴: 足首の炎がゆらぐ

脚に合わせる動きは、`animateFloat` が `right_leg` と `left_leg` の `xRot` を読んで決める。

## ゲームへの入れ方

- `createLayer()` を ModelLayer に登録し、Fabric の防具用の描画 (`ArmorRenderer`) から描く。バニラの防具用テクスチャでは形が出ない
- 7つのボーン (head, hat, body, right_arm, left_arm, right_leg, left_leg) は空でも全部入れてある
- **部位ごとにボーンを隠す処理はしない**。兜の首まわりは `body` に、胸当ての草摺や裾は `right_leg` / `left_leg` に付いている。「兜は頭だけ」「胸当ては胴と腕だけ」を表示する作りだと、そこが消える
- 毎フレーム、姿勢を初期値へ戻して写した**あとに** `animateFloat(root, ageInTicks / 20)` を呼ぶ。胸当てとレギンスは脚の角度を使うので、脚の姿勢も必ず写す
- **大きさを変えるボーンがある** (炎)。初期値へ戻すとき、`xScale` `yScale` `zScale` も1に戻す
- **裏も描く設定 (NoCull) が必須**。布や切り抜きの板は、透明な所のある板や箱でできている

## 絵から変えた所

- 炎は薄い板を交差させて作った。炎の色や形は動きで変わらず、のび縮みと傾きだけ
- 袖は絵のとおり手までかくれる長さ (後ろ側ほど長い)。武器を持つと、柄は袖の中から出て見える
- 全部着ると、胸の右の文字の帯は襟巻きの端に、レギンスのベルトは法衣にほぼ隠れる
- 絵のブーツは縦に長いが、脚の長さ (12ドット) に膝まわりと一緒に収まるよう、高さを約6.5ドットにした

## 確かめたこと

- Blockbench で保存して開き直したときの形と動きのずれ 0.0001 以下、割り当て漏れの面 0
- 見える面のちらつき 0 (4点それぞれと、全部着たとき)
- Java: 仮の受け皿でコンパイルして動かし、全部品の位置が一致 (静止と動きで、ずれ 0.0003 以下)。脚に合わせて布が持ち上がる動きは、Blockbench の `walk` で見た目を確かめたもので、Java 側の照合には入っていない
- 重なり: 首を横に45度回すと肩当てと襟巻きに約3ドット、上か下へ40度傾けると約2〜2.6ドット入る。大股で歩くと、法衣の裾が文字の帯に約4ドット入る
- **まだ: 本物の Minecraft 26.1.2 でのコンパイルと、ゲーム内での見た目**
