#!/usr/bin/env bash
# Blockbench 本体を仮想ディスプレイで起動する (Linux x86_64, 要 xvfb-run)。何度実行してもよい。
set -euo pipefail
VER=5.2.4
SHA=13769af8dae7b4563aec02604db373dd833bc566644523a5214b1fc868a486b7
DIR="${BB_HOME:-$HOME/.cache/blockbench}"
PORT="${BB_PORT:-9333}"
SUF=""; [ "$PORT" = 9333 ] || SUF="_$PORT"     # 並列に撮るときは BB_PORT を変えて複数起動する (1つを同時に使うとモデルが混ざる)
alive() { curl -s --noproxy '*' "http://127.0.0.1:$PORT/json/list" 2>/dev/null | grep -q 'app.asar/index.html'; }
if alive; then echo "Blockbench は起動済み (port $PORT)"; exit 0; fi
mkdir -p "$DIR" && cd "$DIR"
if [ ! -x squashfs-root/blockbench ]; then
  [ -f Blockbench.AppImage ] || curl -fsSL -o Blockbench.AppImage \
    "https://github.com/JannisX11/blockbench/releases/download/v$VER/Blockbench_$VER.AppImage"
  echo "$SHA  Blockbench.AppImage" | sha256sum -c -
  chmod +x Blockbench.AppImage && ./Blockbench.AppImage --appimage-extract >/dev/null
fi
nohup xvfb-run -a -s "-screen 0 1600x1000x24" ./squashfs-root/blockbench --no-sandbox \
  --remote-debugging-port="$PORT" --user-data-dir="$DIR/profile$SUF" \
  --use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader > "$DIR/bb$SUF.log" 2>&1 &
for _ in $(seq 60); do sleep 1; if alive; then echo "起動しました (port $PORT)"; exit 0; fi; done
echo "起動に失敗しました。$DIR/bb$SUF.log を確認してください" >&2; exit 1
