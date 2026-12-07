#!/usr/bin/env bash
set -euo pipefail
unset PYTHONOPTIMIZE
here=$(cd -- "$(dirname -- "$0")" && pwd)
out=${1:-"$(mktemp -d)"}; mkdir -p "$out"; cd "$out"
python3 -B "$here/src/markov-limit.py" 4.0601 4.06011738 "$here/bans/4.0601" > ordinary.json
python3 -B "$here/src/certify-balance-40601.py" 4.06011737687367 4.060117376873710 "$here/bans/4.0601" --depth 29 --budget 145000 --terms 86 > balanced.json
python3 - <<'PY'
from fractions import Fraction as F
import json
r=json.load(open('ordinary.json'));s=json.load(open('balanced.json'))
assert not r['fail'] and not r['stats'].get('unresolved')
assert s['closed'] and s['stats']['balanced']==2
assert F(r['excluded_open_interval'][1])>F(s['range'][0])
assert len(r['winners'][0])==1
q=[None,[["322331332311111323112311132211132","213331"],["1332311111323112311132211132","213331"]],None]
open('endpoint-candidates.json','w').write(json.dumps(dict(winners=[r['winners'][0],[q]])))
PY
python3 -B "$here/src/gap-witness.py" endpoint-candidates.json > endpoints.json
node "$here/src/periodic-bridge.mjs" endpoints.json > periodic.json
python3 - <<'PY'
from fractions import Fraction as F
from decimal import Decimal,localcontext
import json
s=json.load(open('balanced.json'));r=json.load(open('ordinary.json'))
a,b=map(lambda z:z[0],json.load(open('endpoints.json')))
p=json.load(open('periodic.json'))[0]['endpoints']
assert all(x[0]['certified']for x in p)
assert a['certified'] and b['certified'] and -5 in b['equal_centers']
assert b['exact_arms'][1]==s['target']
assert b['exact_arms'][0][0][:5]=='32233'
assert b['exact_arms'][0][0][5:]==b['exact_arms'][1][0] and b['exact_arms'][0][1]==b['exact_arms'][1][1]
assert F(r['excluded_open_interval'][0])==F(r['winners'][0][0][0][1])
lo,hi=map(F,b['central'])
assert F(s['range'][0])<lo<hi<F(s['range'][1])
def out(q):
 with localcontext() as c:
  c.prec=48;return str(Decimal(q.numerator)/Decimal(q.denominator))
z=dict(maximal_gap=True,spectra=['L','M'],point='4.0601',ordinary_gap_lower_witness=a,
 balanced_gap_upper_witness=b,decimal_edges=[out(F(a['central'][0])),out(lo)],
 all_center_windows=s['stats'],split_witnesses=s['witnesses'])
open('summary.json','w').write(json.dumps(z,indent=2)+'\n')
print(json.dumps(z['decimal_edges']))
PY
