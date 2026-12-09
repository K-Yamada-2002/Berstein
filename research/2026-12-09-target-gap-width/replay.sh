#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE
export LC_ALL=C
here=$(cd -- "$(dirname -- "$0")" && pwd)
dir=${1:?pass an empty output directory}
mkdir -p "$dir"
dir=$(cd "$dir" && pwd)
[[ -z "$(ls -A "$dir")" ]] || { echo 'output directory must be empty' >&2; exit 2; }
g++ -O3 -std=c++17 -Wall -Wextra "$here/point-net.cpp" -o "$dir/net"
g++ -O3 -std=c++17 -Wall -Wextra "$here/audit-net.cpp" -o "$dir/audit-net"
run() {
  local i=$1 a=$2 b=$3
  "$dir/net" "$a" "$b" 90000 5000000 24 > "$dir/$i.tsv" 2> "$dir/$i.log"
  python3 -B "$here/verify-net.py" "$dir/$i.tsv" "$a" "$b" 90000 > "$dir/$i.audit"
  "$dir/audit-net" "$dir/$i.tsv" "$a" "$b" 90000 > "$dir/$i.second"
}
export -f run; export dir here
xargs -P "${JOBS:-4}" -n 3 bash -c 'run "$@"' _ < "$here/windows.tsv"
(cd "$dir"; sha256sum -c "$here/witness-hashes.txt")
python3 -B "$here/join-receipts.py" "$dir" | tee "$dir/global-result.json"
cmp "$dir/global-result.json" "$here/global-result.json"
