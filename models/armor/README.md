# 防具

| シリーズ | 部品 (兜・胸・脚・靴) | 説明 |
|---|---|---|
| 緑王 `verdant_king` | 225・389・179・154 = 947 | [verdant_king/README.md](verdant_king/README.md) |
| 陽鉄の熾火 `sun_ember` | 60・83・56・32 = 231 | [sun_ember/README.md](sun_ember/README.md) |
| 大晶の霊廟 `great_crystal` | 80・56・52・34 = 222 | [great_crystal/README.md](great_crystal/README.md) |
| 大海の海王 `sea_king` | 132・136・76・68 = 412 | [sea_king/README.md](sea_king/README.md) |
| 紫電の雷晶 `thunder_crystal` | 101・96・74・54 = 325 | [thunder_crystal/README.md](thunder_crystal/README.md) |
| 血冥の魂 `blood_soul` | 66・123・58・42 = 289 | [blood_soul/README.md](blood_soul/README.md) |
| 砂王の装束 `sand_king` | 38・64・50・38 = 190 | [sand_king/README.md](sand_king/README.md) |
| 霧の狩装束 `mist` | 50・86・44・42 = 222 | [mist/README.md](mist/README.md) |
| 陽光の砂王の装束 `sunlit_sand_king` (砂王の装束に飾りを足した版) | 63・94・58・54 = 269 | [sunlit_sand_king/README.md](sunlit_sand_king/README.md) |
| 陽光の霧の狩装束 `sunlit_mist` (霧の狩装束に飾りを足した版) | 77・111・54・58 = 300 | [sunlit_mist/README.md](sunlit_mist/README.md) |
| 冥魂の枯王 `abyssal_withered_king` (枯王の強化版) | 69・113・65・52 = 299 | [../abyssal/README_2.md](../abyssal/README_2.md) |
| 冥魂の魂火 `abyssal_soulfire` (魂火の強化版) | 64・93・42・42 = 241 | [../abyssal/README_2.md](../abyssal/README_2.md) |
| 枯王 `withered_king` | 48・82・52・42 = 224 | [withered_king/README.md](withered_king/README.md) |
| 魂火 `soulfire` | 45・76・37・34 = 192 | [soulfire/README.md](soulfire/README.md) |

![緑王](verdant_king/preview/set.png)
![陽鉄の熾火](sun_ember/preview/set.png)
![大晶の霊廟](great_crystal/preview/set.png)
![大海の海王](sea_king/preview/set.png)
![紫電の雷晶](thunder_crystal/preview/set.png)
![血冥の魂](blood_soul/preview/set.png)
![砂王](sand_king/preview/set.png)
![霧](mist/preview/set.png)
![陽光の砂王](sunlit_sand_king/preview/set.png)
![陽光の霧](sunlit_mist/preview/set.png)
![枯王](withered_king/preview/set.png)
![魂火](soulfire/preview/set.png)

## 作り直し

`S` はシリーズの名前 (`verdant_king` / `sun_ember` / `great_crystal` / `sea_king` / `thunder_crystal` / `blood_soul` / `sand_king` / `mist` / `withered_king` / `soulfire` / `sunlit_sand_king` / `sunlit_mist`)。

```
python3 build_S.py [helmet chestplate leggings boots set]
python3 check_armor.py S                    # 面のちらつき
node ../../tools/blockbench/finish_modded.cjs S/<部位>/S_<部位>.bbmodel     # 着用見本は S/preview/S_set.bbmodel
python3 export_java.py S                    # Java。仮の受け皿でコンパイルして動かし、位置を照合する (javac が要る)
bash shoot.sh S <画像の置き場所>            # 見本画像・GIF・アイコン
```

- `armorkit.py` … 防具用の道具 (塗り・結晶・輪・つる・左右の写し) と、シリーズに共通の仕組み (`Series`)。次の防具は `build_<名前>.py` を足すだけで、下の道具がそのまま使える
- `clothkit.py` … 布・革・うろこ・鎖・羽・切り抜きの枝・炎・灯籠・文字と、頭巾・襟巻き・肩当て・長靴の形。霧・枯王・魂火が使う。色の並びを渡せば別のシリーズにも使える
- `sunkit.py` … 陽光の飾り (太陽の紋・光条・光る核) と、元のシリーズに飾りだけを足す `extend`。見えない部品の一覧は元のシリーズから写す
- `visible.py S` … どの姿・どの角度からもほとんど見えない部品を探し、`hidden.json` に書く (作るときに外される)
- `make_preview.py`, `icon_pose.py` … `shoot.sh` から呼ばれる。見本画像とアイコン
