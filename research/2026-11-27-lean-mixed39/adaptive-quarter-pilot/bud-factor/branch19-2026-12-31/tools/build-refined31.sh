#!/bin/bash
set -euo pipefail
p="$(cd ../.. && pwd)"
export PATH="$p/lean-tools/lean-4.32.1-linux/bin:$PATH"
export LEAN_NUM_THREADS=1
export LEAN_PATH="$PWD:$p/lean-current:$p/lean-overlay:$(cat "$p/mathpath.txt")"
d="$p/leanrepo/research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/branch19-2026-12-27/source"
for m in HazelDirectSafe19 HazelHybridCore19 HazelHybridLong19; do
 cp "$d/$m.lean" .
 echo "compiling $m"
 lean -o "$m.olean" -c "$m.c" "$m.lean"
 leanc -c -O2 -DLEAN_EXPORTING -fPIC "$m.c" -o "$m.o"
done
cp ../HazelRefinedRatioReplay19.lean .
echo "compiling refined replay"
lean -o HazelRefinedRatioReplay19.olean -c HazelRefinedRatioReplay19.c HazelRefinedRatioReplay19.lean
leanc -c -O2 -DLEAN_EXPORTING -fPIC HazelRefinedRatioReplay19.c -o HazelRefinedRatioReplay19.o
python3 - "$p" <<'PY'
import json,subprocess,sys
from pathlib import Path
p=Path(sys.argv[1]);core=p/'lean-core-restart';native=p/'native19';old=p/'native-first'
dep=[core/x[1] for x in json.loads((core/'native-objs/objects.json').read_text())]
custom=[]
for f in sorted((core/'native-custom').glob('*.json')):
 d=json.loads(f.read_text())
 if isinstance(d,dict) and d['module']!='HazelStreamReplay':custom.append(core/d['object'])
old=[old/(m+'.o') for m in ['HazelPeriodPilot','HazelDonorWitness','HazelRankPilot','HazelRankSound','HazelRankPath','HazelRankMono','HazelRankFirstBound']]
extra=[native/(m+'.o') for m in ['HazelBranch19','HazelBranchPartition19','HazelBranchPackIO19','HazelBranchCached19','HazelDuties35','HazelProtectOne19','HazelProtectRecursive19','HazelLongDonor','HazelLongTerminal19','HazelAtomRank19','HazelBranchMarks','HazelActiveRun19','HazelProtectRecursiveCached19','HazelBranchProgress19']]
extra += [p/'native-reach'/(m+'.o') for m in ['HazelRankArm','HazelRankPhysical','HazelRankExitReach','HazelRankStartReach']]
new=[m+'.o' for m in ['HazelDirectSafe19','HazelHybridCore19','HazelHybridLong19','HazelRefinedRatioReplay19']]
assert all(x.is_file() for x in dep+custom+old+extra)
print('linking',len(dep+custom+old+extra)+len(new),'objects',flush=True)
result=subprocess.run([str(p/'lean-tools/lean-4.32.1-linux/bin/leanc'),'-O2','-o','refined-ratio-native',*map(str,dep+custom+old+extra),*new]);raise SystemExit(result.returncode)
PY
