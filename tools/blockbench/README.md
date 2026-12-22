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

## そのほかの検査

```bash
node tools/blockbench/shot.cjs model.bbmodel out.png 25,8 0,0 90,0     # 任意の角度 (yaw,pitch) で大きく撮影
python3 tools/blockbench/check_penetration.py model.bbmodel bow,string_upper   # 指定ボーンのめり込み量 (待機姿勢)
python3 tools/blockbench/check_zfight.py model.bbmodel                 # 同じ平面に重なってちらつく面
```

## アニメーションの検査

```bash
node tools/blockbench/dump_pose.cjs model.bbmodel pose.json 12         # 動作中の全キューブの位置を本体から取り出す
python3 models/check_anim.py slash                                      # ボスの動作中のめり込み・足の沈み・手と柄・刃の向き (省略で全部)
```

Blockbench の Java 書き出しは全アニメを1つのクラスにまとめる。1キー約28バイトで、合計が約2300キーを超えると
64KB の上限で「code too large」のコンパイルエラーになる。キーは `models/bbanim.py` の `tol` で間引く。

## 古いモデルの変換 (XYZ 順・左右鏡写し)

引き継ぎ資料の敵5体は、XYZ 順・+X がキャラの左という前提の描画で作られていた。`fix_xyz_mirror.py` で Blockbench の規約に直す (結果は `models/ruins_enemies/`)。

```
node sample_anim.cjs 元.bbmodel s.json              # 本体の補間どおりの角度を取り出す
python3 fix_xyz_mirror.py 元.bbmodel s.json 新.bbmodel
node dump_pose.cjs 新.bbmodel p.json 60 && python3 verify_fix.py 元.bbmodel s.json p.json   # 意図した位置との差
```

変換済みのファイルにもう一度かけないこと (左右が元に戻り、角度が壊れる)。
