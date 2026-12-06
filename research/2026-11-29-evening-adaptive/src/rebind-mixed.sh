#!/usr/bin/env bash
set -euo pipefail
file=$1;tag=$2;shift 2
cp "$file" "$tag.bin";sha256sum "$tag.bin"
for kind in slit cross; do
 case "$kind" in slit) lo=4.128222908932552; hi=4.128222908945686; R=slit.roots; cap=206411/50000;; cross) lo=4.09999;hi=4.10001;R=cross41.roots;cap=409999/100000;; esac
 name="$tag-$kind"
 python bind-mixed.py candidate "$tag.bin" 4 "$lo" "$hi" "$(cat "$R")" "$name.candidates.json"
 python ../../near41_fullseed_20261129/root-chain.py "$name.candidates.json" "$tag.bin" "$name" "$lo" "$hi"
 mapfile -t a < <(python - "$name.json" <<'PY'
import json,sys
j=json.load(open(sys.argv[1]));print(j['guard_floor']);print(j['upper']);print(j['reaches'])
for k in sorted({'/'.join(z[2:4])for z in j['chain']}):print(k)
j['chain'].reverse();open(sys.argv[1]+'.reversed','w').write(json.dumps(j))
PY
 )
 if [[ "${a[1]}" != "${a[2]}" ]]; then continue; fi
 node audit-mixed-roots.mjs candidate.dat candidate.json "$tag.bin" "$name.json.reversed" "${a[0]}" "${a[1]}" "$(cat "$R")"
 python guard-mixed.py 131,132,231/131,213,312,313 20 "$cap" "${a[@]:3}"
 for g in $(python -c 'import json,sys;j=json.load(open(sys.argv[1]));print(*sorted({z[4] for z in j["chain"]}))' "$name.json"); do
   ../alternate/audit-delta-safe candidate.dat "$tag.bin" "$g" "$((g+1))" "$name.parents.bin" || true
 done
done
