#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
here=$(cd "$(dirname "$0")"; pwd)
cd "$here"
out=$(realpath -m "${1:-$(mktemp -d)}")
mkdir -p "$out"
python3 - "$out" <<'PY'
import json,sys,subprocess
from pathlib import Path
d=Path(sys.argv[1]);B=json.load(open('languages.json'))
for k,b in B.items():
 with (d/f'p{k}.json').open('w') as w:
  subprocess.run([sys.executable,'exact-bulk-dfa.py',','.join(b)],stdout=w,check=True)
PY
node independent-dfa-cap.mjs "$out"/p{3..20}.json "$out"/p100.json \
    | sed "s|$out/||" > "$out/cap-audits.jsonl"
python3 exact-height-radicals.py "$out"/p{8,9,19,20,100}.json \
    | sed "s|$out/||" > "$out/radical-checks.jsonl"
for n in 7 8 9 10 19 20;do
 python3 bulk-periodic-controls.py "$out/p$n.json" > "$out/per$n.json"
done
node independent-bulk-periods.mjs "$out"/per{7,8,9,10,19,20}.json > "$out/period-audit.json"
python3 - "$out" <<'PY'
import re,json,sys
from pathlib import Path
p=Path(sys.argv[1]);ind={int(re.fullmatch(r'p(\d+).json', (z:=json.loads(l))['path']).group(1)):z for l in (p/'cap-audits.jsonl').read_text().splitlines()}
R={}
def primitive(w):
 return next(w[:i] for i in range(1,len(w)+1) if len(w)%i==0 and w==w[:i]*(len(w)//i))
for i in sorted(ind):
 D=json.loads((p/f'p{i}.json').read_text());C=D['critical'];a=dict(states=D['states'],cap=[D['lower'],D['upper']],critical=len(C),scc=ind[i]['strongly_connected'])
 if i in (7,8,9,10,19,20):
  P=json.loads((p/f'per{i}.json').read_text())
  assert a['scc'] and P['strongly_connected']
  for x in P['periodic_controls']:assert x['strictly_below_certified_bulk_max']
  L,Rt=P['critical_arms']
  X,Y=primitive(L[1]),primitive(Rt[1])
  # Any globally periodic candidate with this right ray must equal its
  # eventual period continued backwards, with the actual root phase.
  expected=lambda j: Y[(j-1-len(Rt[0]))%len(Y)]
  actual=lambda ray,j: (ray[0]+ray[1]*(j+1))[j]
  matches=(expected(0)=='3'
    and all(expected(j+1)==actual(Rt,j) for j in range(len(Rt[0])+len(Y)))
    and all(expected(-j-1)==actual(L,j) for j in range(len(L[0])+len(X)*len(Y))))
  assert not matches,i
  a['nonperiodic_maximizer']=True
  a['periodic_controls']=[t['word'] for t in P['periodic_controls']]
 if i==100:
  p0='11131212121213'
  assert all(w not in p0*4 for w in D['bans'])
  assert len(C)==2
  phases=[]
  for r in C:
   L,Rt=r['left'],r['right']
   m=len(p0)
   assert m%len(primitive(L[1]))==m%len(primitive(Rt[1]))==0
   # Check enough symbols to cover each preperiod and one shared period.
   match=[]
   for phase in range(m):
    if p0[phase]!='3':continue
    if all(p0[(phase+sgn*(j+1))%m]==(pre+per*(len(pre)+m))[j]
      for sgn,(pre,per) in ((-1,L),(1,Rt)) for j in range(len(pre)+m)):
     match.append(phase)
   assert len(match)==1,r
   phases.extend(match)
  assert len(set(phases))==2
  a['periodic_maximizer']=p0;a['phases']=phases
 R[i]=a
A=json.loads((p/'period-audit.json').read_text());assert (A['words'],A['phases'])==(30,1547) and A['all_exactly_below_cap']
assert {tuple(R[i]['cap']) for i in range(10,20)}=={tuple(R[19]['cap'])}
for i in range(10,20):
 X=json.loads((p/f'p{i}.json').read_text())['critical']
 Y=json.loads((p/'p19.json').read_text())['critical']
 assert len(X)==len(Y)==1 and [X[0][k]for k in ('left','right')]==[Y[0][k]for k in ('left','right')]
(p/'summary.json').write_text(json.dumps(R,indent=2)+'\n')
PY
python3 periodic-detour.py "$out/p100.json" > "$out/detour-periodic.json"
CF_TERMS=300 node independent-bulk-periods.mjs "$out/detour-periodic.json" > "$out/detour-audit.json"
printf '%s\n' "$out"
