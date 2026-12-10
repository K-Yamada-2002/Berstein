#!/bin/bash
# Args: path to pinned main checkout, path to pinned diagnostic checkout, temporary working directory
set -eu
B=$(realpath "$1"); P=$(realpath "$2"); W=$(realpath -m "$3"); here=$(cd "$(dirname "$0")"; pwd)
mkdir -p "$W"; cd "$W"
A="$B/research/2026-11-29-evening-palindrome/src"
Q="$B/research/2026-12-03-w13-closed/src"
D="$P/research/2026-12-09-2200"; E="$P/research/2026-12-08-1500"
ln -sfn "$A" atlas
cp "$D/"{generate-directed.py,marked-exact-envelope.py} "$E/"{audit-marked-general.mjs,short-outer-gaps.py} .
cp "$here/"{mixed-menu.py,unbalanced-menu.py,replay.sh,unilateral.sh,trial.sh} .
cp "$here/"{guarded-net.cjs,guarded-net-wide.cjs,net-audit.py,net-audit-wide.py,net-periodic.py,ranked-probes.py,cover-screen.py} .
patch -o audit-menu.py "$D/audit-directed.py" < "$here/audit-menu.patch"
patch -o entry-memory.py "$D/entry-split.py" < "$here/entry-memory.patch"
patch -o audit-entry-memory.mjs "$Q/audit-split-physical.mjs" < "$here/entry-audit-memory.patch"
patch -o scope-packed-deep.cpp "$E/scope-packed-index.cpp" < "$here/packed-deep.patch"
patch -o trace.cpp scope-packed-deep.cpp < "$here/trace.patch"
{ printf '#include <sstream>\n'; awk '/^int main\(/{exit}{print}' "$A/audit-closure.cpp"; cat "$here/stock-removal-driver.inc"; } > stock-removal.cpp
g++ -O3 -DNDEBUG -std=c++20 -pthread scope-packed-deep.cpp -o scope
g++ -O3 -DNDEBUG -std=c++20 -pthread trace.cpp -o trace
g++ -O3 -DNDEBUG -std=c++20 stock-removal.cpp -o stock-removal
touch compiled
