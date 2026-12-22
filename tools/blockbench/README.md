# Blockbench 確認環境

```bash
tools/blockbench/setup.sh                                   # 本体 5.2.4 を取得して起動
node tools/blockbench/bbcheck.cjs model.bbmodel out/        # 画像を out/ に書き出す
```

- `views.png`: 正面 / 斜め前 / 左側面 / 右側面 / 背面 (左右はキャラから見た向き)
- `anim_<名前>.png`: 各アニメーションのコマ一覧 (斜め前と右側面)
- 標準出力: 形式、回転順、キューブ数、ボーン、アニメーション、寸法 (ブロック)

## 左右の向きについて

Blockbench 5.2.4 の Java 書き出しは x を反転する。バニラの右腕は Java で x=-5 なので、
Blockbench 上では +X がキャラの右。過去のパーティモデルは `right_arm` が -X にあり、
ゲーム内では左手で武器を持つ形になっている。
