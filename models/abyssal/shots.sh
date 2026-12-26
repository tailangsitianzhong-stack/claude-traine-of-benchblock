#!/usr/bin/env bash
# 元と冥魂の比較画像をまとめて作る。使い方: shots.sh 元のフォルダ 冥魂のフォルダ 出力先 名前...
cd "$(dirname "$0")"; A=$1; B=$2; O=$3; shift 3
for n in "$@"; do python3 compare.py ../$A/$n/$n.bbmodel $B/abyssal_$n/abyssal_$n.bbmodel $O/gc_$n.png; done
