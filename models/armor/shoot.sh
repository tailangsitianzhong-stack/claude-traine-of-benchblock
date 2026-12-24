#!/usr/bin/env bash
# 見本画像・GIF・アイコン用の撮影。使い方: bash shoot.sh <シリーズ> <画像の出力先>   (VIEW=高さ,半径 で GIF の写る範囲。Blockbench を port 9333 と 9334 で起動しておく)
set -e; cd "$(dirname "$0")"; N=$1; S=$2; T=../../tools/blockbench; W=$N/preview/${N}_set.bbmodel; mkdir -p "$S"
python3 icon_pose.py "$N" "$S" > /dev/null; BGS="${BGS:-#1b2a2c}"
a() { export BB_PORT=9333; for n in helmet chestplate; do BG="#ff00ff" SIZE=700 node $T/shot.cjs $N/$n/${N}_$n.bbmodel $S/i_$n.png "-25,14"; done
  v=""; for i in $(seq 0 7); do v="$v -28,8,walk,$(python3 -c "print($i*.1)")"; done; BG="$BGS" SIZE=460 FIX="${VIEW:-22,27}" node $T/shot.cjs $W $S/g_walk.png $v; BG="$BGS" SIZE=1000 node $T/shot.cjs $W $S/q1.png "-28,8" "152,10"; for n in helmet chestplate; do BG="$BGS" SIZE=800 node $T/shot.cjs $N/$n/${N}_$n.bbmodel $S/r_$n.png "-25,14" "155,14"; done; }
b() { export BB_PORT=9334; cp $W $S/set.bbmodel; v=""; for i in $(seq 0 29); do v="$v $(python3 -c "print(f'{-28+12*$i},8,float,{.2*$i:.2f}')")"; done; BG="$BGS" SIZE=460 FIX="${VIEW:-22,27}" node $T/shot.cjs $S/set.bbmodel $S/g_float.png $v
  BG="#ff00ff" SIZE=900 node $T/shot.cjs $S/icon_leggings.bbmodel $S/i_leggings.png "-22,10,apart,0.1"; BG="#ff00ff" SIZE=900 node $T/shot.cjs $S/icon_boots.bbmodel $S/i_boots.png "-38,30,apart,0.1"; for n in leggings boots; do BG="$BGS" SIZE=800 node $T/shot.cjs $N/$n/${N}_$n.bbmodel $S/r_$n.png "-25,14" "155,14"; done; }
a & b & wait; python3 make_preview.py "$N" "$S"
