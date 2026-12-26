#!/bin/bash
# Take a full picture of preview pages for review: tools/shoot.sh <width> <light|dark> <page> [height]
# Needs the built site at 127.0.0.1:8137/abd_study/ (uv run mkdocs build, then any static server)
set -e
cd "$(dirname "$0")/.."
out=.raw-captures/pages; mkdir -p "$out"
name=$(echo "$3" | tr '/' '-'); scheme=1; [ "$2" = dark ] && scheme=0
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars \
  --user-data-dir="$(mktemp -d)" --blink-settings=preferredColorScheme=$scheme --virtual-time-budget=4000 \
  --window-size="$1,${4:-3000}" --screenshot="$PWD/$out/$name$1$2.png" "http://127.0.0.1:8137/abd_study/$3" 2>/tmp/shoot.err || true
echo "$out/$name$1$2.png"
