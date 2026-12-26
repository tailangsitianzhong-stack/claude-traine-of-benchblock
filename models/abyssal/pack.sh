#!/usr/bin/env bash
# 渡す ZIP を作る。使い方: pack.sh ZIP名 冥魂のフォルダ README 画像のフォルダ 名前...
cd "$(dirname "$0")"; Z=$1; B=$2; R=$3; I=$4; shift 4; T=$(mktemp -d); mkdir $T/preview; cp $R $T/README.md
for n in "$@"; do m=abyssal_$n; cp $B/$m/$m.bbmodel $B/$m/${m}_glow.png $B/$m/${m}_texture.png $T/; cp $B/$m/${m}_animations.gif $T/preview/; [ -f $I/gc_$n.png ] && cp $I/gc_$n.png $T/preview/${m}_compare.png; done
python3 -c "import sys;from PIL import Image;[Image.open(f).convert('RGB').quantize(200).save(f,optimize=True) for f in sys.argv[1:]]" $T/preview/*_compare.png  # 比較画像は色数を減らして軽くする
for f in $B/*.gif $B/*.png; do [ -f $f ] && cp $f $T/preview/; done; rm -f $Z; (cd $T && zip -qr $Z .); rm -r $T; ls -la $Z
