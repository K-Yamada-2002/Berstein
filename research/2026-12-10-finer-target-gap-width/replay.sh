#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE
export LC_ALL=C
here=$(cd -- "$(dirname -- "$0")" && pwd)
up="$here/../2026-12-09-target-gap-width"
out=${1:?supply an empty working directory}
mkdir -p "$out"
cd "$out"; [[ -z "$(ls -A)" ]]||{ echo "working directory must be empty" >&2;exit 2; }
mode=${2:-fine}
extra=()
case "$mode" in
 fine) mesh=1000000;;
 coarse) mesh=5000000;;
 near410) mesh=10000; extra=(--local-range 4099950000000000 4100050000000000);;
 frontier) mesh=10000; extra=(--local-range 4373373241262008 4373473241262008);;
 *) exit 2;;
esac
(cd "$up"; sha256sum -c "$here/upstream.sha256")
g++ -O3 -std=c++17 -Wall -Wextra "$up/point-net.cpp" -o net61
g++ -O3 -std=c++17 -Wall -Wextra "$up/audit-net.cpp" -o audit-dyadic
g++ -O3 -std=c++17 -Wall -Wextra "$here/audit-rational.cpp" -lgmpxx -lgmp -o audit-rational
cat > audit61 <<'EOT'
#!/bin/sh
set -eu
./audit-dyadic "$@"
./audit-rational "$@"
EOT
chmod +x audit61
python3 -B "$here/refine-global.py" receipts --width "$mesh" --jobs "${JOBS:-6}" --discard-audited "${extra[@]}" > FinderAndAudits.jsonl
python3 -B "$here/assemble-refinement.py" receipts . result --mesh "$mesh" "${extra[@]}"
cmp result.json "$here/result-$mode.json"
