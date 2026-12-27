#!/bin/bash
# 撮影の近道: shoot.sh 出力 角度… (NAME=モデル名)
N=${NAME:-void_giant}; O=$1; shift; HIDE=${HIDE-^(scar|fx)_} node ../../tools/blockbench/shot.cjs $N/$N.bbmodel "$O" "$@"
