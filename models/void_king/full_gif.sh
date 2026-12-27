#!/bin/bash
# 第2形態の GIF。床は y=0。黄色い箱が高さ 8px のプレイヤー。使い方: full_gif.sh モデル 出力フォルダ 動き=角度,仰角 …
F=$1; O=$2; shift 2
export EXTRA='[[-190,-8,-190,190,0,130,"#55505f"],[-2,0,-150,2,8,-148,"#d8a020"]]' HIDE='^scar_' BG='#8d93a0' AT=0,92,-20 SIZE=${SIZE:-440} FPS=${FPS:-15}
for a in "$@"; do python3 ../abyssal/clip_gif.py $O/${a%%=*}.gif ${a%%=*} ${a#*=} $F=0,${R:-122}; done
