# プレイヤー用の武器

形式は Blockbench の Java Block/Item (1.21.11 〜 26.2 向け)。1本につき `.bbmodel` (編集用)、`.json` (ゲームが読むモデル)、`.png` (テクスチャ 64×64)。

| 名前 | 部品 |
|---|---|
| `thunder_sword` 雷晶の剣 | 113 |
| `sun_greatsword` 陽鉄の大剣 | 239 |

- 置き場所: `assets/delversrealm/models/item/<名前>.json` と `assets/delversrealm/textures/item/<名前>.png`。別に、このモデルを指すアイテム定義 `assets/delversrealm/items/<名前>.json` が要る
- `.json` の中のテクスチャの参照先は `delversrealm:item/<名前>`。置き場所を変えるときはここも直す
- 結晶の部品には `light_emission` を付けてある (暗い所でも明るく見える)。不要なら 0 にする
- 作り直し: `python3 build_<名前>.py` のあと、必ず `node ../../tools/blockbench/finish_item.cjs <名前>/<名前>.bbmodel` (Blockbench 本体で保存と書き出しをし、開き直して部品のずれを照合する)
- 確認画像と検査: `python3 preview.py <名前> <作業フォルダ>`
- 持ち方の確認: `node ../../tools/blockbench/display_shots.cjs <bbmodel> <出力の頭>`
- 部品は1つの軸だけで回す。回転の順序が違う環境でもずれない
