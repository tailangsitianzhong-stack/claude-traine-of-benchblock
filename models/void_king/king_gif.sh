#!/bin/bash
# 第3回の GIF。黄色い箱が高さ 32px のプレイヤー。使い方: king_gif.sh モデル 出力フォルダ 動き=角度,仰角 …   環境変数 KIND=king|gate|cannon
F=$1; O=$2; shift 2; export BG='#8d93a0' SIZE=${SIZE:-400}
case ${KIND:-king} in
 king) export EXTRA='[[-70,-3,-90,70,0,60,"#55505f"],[-44,0,-34,-36,32,-30,"#d8a020"]]' AT=${AT:-0,28,-8} FPS=${FPS:-20}; R=0,${R:-50};;
 gate) export EXTRA='[[-110,-4,-70,110,0,70,"#55505f"],[-60,0,-20,-52,32,-16,"#d8a020"]]' AT=0,55,0 FPS=${FPS:-15}; R=0,72;;
 cannon) export EXTRA='[[-60,-3,-90,60,0,40,"#55505f"],[24,0,-4,32,32,0,"#d8a020"]]' AT=0,18,-8 FPS=${FPS:-20}; R=0,30;;
esac
for a in "$@"; do python3 ../abyssal/clip_gif.py $O/${a%%=*}.gif ${a%%=*} ${a#*=} $F=$R; done
