"""Check successful row receipt partition against the exact first-band input."""
from pathlib import Path
import json,re,hashlib,sys
p=Path(__file__).resolve().parent
accepted=p/'accepted'
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
pins=json.loads((accepted/'pins.json').read_text())
all_ids={r:set()for r in range(1,14)}
expected={r:{}for r in range(1,14)}
for line in (p.parent/'restore/rank-restart/inputs/first-rank.txt').open():
 r,i,*a=map(int,line.split())
 expected[r][i]=sum(b-a for a,b in zip(a[::2],a[1::2]))
tot={r:dict(rows=0,atoms=0,boxes=0,donors=0,leaves=0,splits=0,batches=0)for r in range(1,14)}
for f in sorted(accepted.glob('rank??-???.json')):
 rec=json.loads(f.read_text());r=rec['rank'];mode=rec['mode'];batch=rec['batch']
 assert rec['pins']==pins
 ids=p/'ids'/f'{batch}.ids';assert rec['ids_sha256']==sha(ids)
 ii=list(map(int,ids.read_text().splitlines()))
 assert len(ii)==rec['rows'] and ii==sorted(set(ii)) and not all_ids[r].intersection(ii)
 assert all(i in expected[r]for i in ii)
 e=accepted/f'{batch}-{mode}.emitter.log';l=accepted/f'{batch}-{mode}.lean.log'
 assert sha(e)==rec['emitter_log_sha256'] and sha(l)==rec['lean_log_sha256']
 ejson=json.loads(e.read_text().splitlines()[-1])
 assert ejson['cells']==len(ii) and ejson['failures']==0
 assert ejson['atoms']==sum(expected[r][i]for i in ii)
 # Explicit receipt binds the actual Lean counts.
 m=re.search(r'rows\s*:=\s*(\d+),\s*boxes\s*:=\s*(\d+),\s*donors\s*:=\s*(\d+),\s*leaves\s*:=\s*(\d+),\s*splits\s*:=\s*(\d+)',l.read_text())
 assert m and list(map(int,m.groups()))==[rec[k]for k in ('rows','boxes','donors','leaves','splits')]
 all_ids[r].update(ii)
 for k in ('rows','boxes','donors','leaves','splits'):tot[r][k]+=rec[k]
 tot[r]['atoms']+=ejson['atoms'];tot[r]['batches']+=1
for r in range(1,14):
 d=tot[r];d['expected_rows']=len(expected[r]);d['expected_atoms']=sum(expected[r].values())
 d['complete']=all_ids[r]==set(expected[r])
 d['missing_rows']=len(expected[r])-len(all_ids[r])
 (accepted/f'rank{r:02}-accepted.ids').write_text(''.join(f'{i}\n'for i in sorted(all_ids[r])))
 if d['complete']: assert d['atoms']==d['expected_atoms']
out={'ranks':tot,'accepted_records':sum(d['rows']for d in tot.values()),'accepted_atoms':sum(d['atoms']for d in tot.values()),'accepted_donors':sum(d['donors']for d in tot.values()),'complete':all(d['complete']for d in tot.values())}
print(json.dumps(out,indent=2))
