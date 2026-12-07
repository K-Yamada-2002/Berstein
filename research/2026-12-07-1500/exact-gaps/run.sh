#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE
here=$(cd -- "$(dirname -- "$0")" && pwd)
out=${1:-"$(mktemp -d)"}
mkdir -p "$out"; cd "$out"
a=()
while read -r center ceiling; do
  root=()
  if [ -f "$here/bans/$center.root" ]; then root=(--center-bans "$here/bans/$center.root");fi
  python3 -B "$here/src/markov-limit.py" "$center" "$ceiling" "$here/bans/$center" "${root[@]}" > "limit-$center.json"
  python3 -B "$here/src/gap-witness.py" "limit-$center.json" > "audit-$center.json"
  a+=("audit-$center.json")
done < "$here/cases.tsv"
node "$here/src/periodic-bridge.mjs" "${a[@]}" > periodic.json
python3 - "$here/cases.tsv" <<'PY'
import json,sys
from fractions import Fraction as F
R=json.load(open('periodic.json'))
data=[]
for (t,U),z in zip((line.split()for line in open(sys.argv[1])),R,strict=True):
 j=json.load(open('limit-'+t+'.json'))
 a=json.load(open('audit-'+t+'.json'))
 assert j['window']==list(map(str,map(F,(t,U)))) and not j['fail'] and not j['stats'].get('unresolved')
 assert j['excluded_open_interval'] and all(len(h)==1 and h[0]['certified']for h in a)
 assert all(len(x)==1 and x[0]['certified']for x in z['endpoints'])
 ll,rr=map(F,j['excluded_open_interval']);assert ll<F(t)<rr<F(U)
 data.append(dict(point=t,ceiling=U,range_approx=[a[0][0]['approx'],a[1][0]['approx']],
   exact_endpoint_arms=[x[0]['exact_arms']for x in a],
   radical_expressions=[x[0]['expression']for x in a],boundary_checks=[x[0]['checked']for x in a],
   finite_tree_nodes=j['stats']['nodes'],necessary_words=len(j['proof_bans']),
   centered_words=len(j['center_bans']),spectra=['L','M']))
open('summary.json','w').write(json.dumps(data,indent=2)+'\n')
print('passed',len(data),'maximal gap certificates; results:',__import__('os').getcwd())
PY
