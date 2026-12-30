#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for pair in 'coupled_returns.py coupled-returns.json' 'reflection_cycles.py reflection-cycles.json' 'compatible_macros.py compatible-macros.json' 'cyclic_menu.py cyclic-menu.json' 'independent_menu_pressure.py independent-menu-pressure.json'; do
  set -- $pair
  python3 -B "$1" > "$tmp/replay"
  diff -u "$2" "$tmp/replay"
done
python3 -B extend_menu.py --depth 13 > "$tmp/replay"
diff -u extended-menu.ndjson "$tmp/replay"
