#!/usr/bin/env bash
# Run one bounded, previously planned row batch. This is not a full proof.
# Requires the build directory from replay-hazel.sh, and its LEAN_PATH.
# A successful receipt is only written if the generator and Lean checker
# both accept the exact requested id list.
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
build=$(realpath "$1")
main=$(realpath "$2")
lean=$(realpath "$3")
ids=$(realpath "$4")
out=$(realpath -m "$5")
parts=${6:-16}
test "$parts" -ge 1 && test "$parts" -le 128
test "$(git -C "$main" rev-parse HEAD)" = 3dc70f67542719cef9f9ceff07a284e932ac3c45
mkdir "$out"
cd "$build"
sha256sum --check <<'DIGESTS'
8ebf9c3df98756f5f58741be21344aa61a2c9217ef153b046f2f0f9d34a775fd  hazel-chart
97828b0f11b1209d6d0a7ffa5136442d3b136cfb56a0014da17242367651b3f0  hazel-rows
DIGESTS
cmp "$here/HazelStreamReplay.lean" HazelStreamReplay.lean
find . -type f \( -name '*.lean' -o -name '*.olean' \) -print0 | sort -z | xargs -0 sha256sum > "$out/build-inputs.sha256"
cp "$ids" "$out/requested.ids"
python3 -B "$here/emit-hazel-trace.py" "$main/research/2026-12-20-width/verify.cpp" --runtime-ids bernstein-tight > "$out/emitter.cpp"
"${CXX:-c++}" -std=c++17 -O3 "$out/emitter.cpp" -o "$out/emitter"
"$out/emitter" hazel-chart hazel-rows "$parts" 8 "$out/requested.ids" > "$out/trace" 2> "$out/emitter.json"
"$lean" --run HazelStreamReplay.lean hazel-rows hazel-chart "$out/trace" "$out/requested.ids" "$parts" selected-cached > "$out/lean-receipt.txt" 2> "$out/lean-progress.txt"
sha256sum --check "$out/build-inputs.sha256" >/dev/null
python3 - "$out" "$parts" "$here" <<'PY'
import hashlib,json,re,sys
from pathlib import Path
out,parts,here=Path(sys.argv[1]),int(sys.argv[2]),Path(sys.argv[3])
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
ids=list(map(int,(out/"requested.ids").read_text().split()))
assert ids==sorted(set(ids)) and ids
log=(out/"lean-receipt.txt").read_text()
match=re.search(r"selected-cached: \{ rows := (\d+), boxes := (\d+), donors := (\d+), leaves := (\d+), splits := (\d+) \}",log)
assert match and int(match[1])==len(ids)
data=dict(status="accepted-selected",rows_sha256=sha(Path("hazel-rows")),chart_sha256=sha(Path("hazel-chart")),
    ids_sha256=sha(out/"requested.ids"),trace_sha256=sha(out/"trace"),checker_build_manifest_sha256=sha(out/"build-inputs.sha256"),
    shape_parts=parts,count=len(ids),first=ids[0],last=ids[-1],boxes=int(match[2]),donors=int(match[3]),
    receipt_sha256=sha(out/"lean-receipt.txt"))
(out/"receipt.json").write_text(json.dumps(data,indent=2)+"\n")
print(json.dumps(data))
PY
