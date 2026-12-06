#!/usr/bin/env bash
set -euo pipefail
r=../../num_20261128_2200; q=$r/src; b=131,213,312,313
root=22112212/12231122,2211221212/1223112222,221122121231/122311222212,2211221212311122/12231122221222
job=$1; x=$2; p=$3
L=4.128222908932552; H=4.128222908945686
cp "$job.checkpoint.bin" "$p.snapshot.bin"
sha256sum "$p.snapshot.bin"
python "$q/bind.py" "$x" "$p.snapshot.bin" 4 "$L" "$H" "$root" "$p.candidates.json"
python ../../near41_fullseed_20261129/root-chain.py "$p.candidates.json" "$p.snapshot.bin" "$p.root" "$L" "$H"
python - "$p" "$b" <<'PY'
import json,sys,subprocess
from pathlib import Path
p,b=sys.argv[1:];j=json.load(open(p+'.root.json'))
roots=set('/'.join(z[2:4]) for z in j['chain']);print('guards',roots)
j['chain'].reverse();Path(p+'.root-reversed.json').write_text(json.dumps(j))
for r in sorted(roots):
 z=subprocess.run(['python','../../num_20261128_2200/src/guard-finite.py',b,'20','206411/50000',r],capture_output=True,text=True)
 print(r,z.returncode,z.stdout or z.stderr)
assert j['upper']==j['reaches']
PY
sed 's/t===32/(t===32||t===64)/' "$q/audit-root-families.mjs" >root-graft-64.mjs
node root-graft-64.mjs "$x.dat" "$x.json" "$p.snapshot.bin" "$p.root-reversed.json" 516027863616569/125000000000000 2064111454472843/500000000000000 "$root"
for g in $(python -c 'import json,sys;j=json.load(open(sys.argv[1]));print(*sorted({z[4] for z in j["chain"]}))' "$p.root-reversed.json"); do
 ./audit-delta-safe "$x.dat" "$p.snapshot.bin" "$g" "$((g+1))" "$p.root.parents.bin" || true
done
