from pathlib import Path
import glob,json,hashlib
def J(s):return json.loads(s)
def lines(p):
 if not p.exists():return []
 return [J(l)for l in p.read_text().splitlines() if l.startswith('{')and l.endswith('}')]
ns=[]
for p in sorted(Path('.').glob('net-*.txt')):
 if p.stat().st_size:
  with p.open()as f:r=J(next(f))
  r['name']=p.name;ns.append(r)
sh=[]
for p in sorted(Path('.').glob('*.jsonl')):
 if not p.name.startswith(('fair-','micro')):continue
 m=lines(p);r=[x for x in m if 'minimum'in x]
 if r:sh.append(dict(name=p.stem,shards=len(r),bins=sum(v['bins'] for v in r),zero=sum(v['zeros']for v in r),visits=sum(v['stats']['nodes']for v in r),no_limit=sum(not v['stats']['notRefined']for v in r),width_range=[min(v["args"][1] for v in r),max(v["args"][2] for v in r)]))
keys=['loGrid','hiGrid','step','mode','states','stats']
one=[]
for p in sorted(Path('.').glob('*-1*.json')):
 v=J(p.read_text());z={k:v[k]for k in keys};z.update(name=p.stem,bins=len(v['counts']),zeros=v['counts'].count(0),min=min(v['counts']),max=max(v['counts']));one.append(z)
charts=[]
for d in sorted(p.parent for p in Path('.').glob('f*/entry.json')):
 entry=J((d/'entry.json').read_text());cert={'name':str(d),'entry':entry,'atlas':J((d/'atlas.json').read_text())}
 for e in ('entry-audit.json','entry-flex.json'):
  p=d/e
  if p.exists()and p.stat().st_size:
   cert['physical_audit']=J(p.read_text())
 tests=[]
 for g in [(d,'scope'),(d,'wide')]+[(a,'alt')for a in sorted(d.glob('alt*'))]+[(a,'deep')for a in sorted(d.glob('alt*'))]:
  x,k=g;p=x/(k+'.log')
  m=lines(p)
  if not m:continue
  e=x/(k+'.err');r=[l for l in e.read_text().splitlines() if l.startswith('root-eliminated')]
  u=dict(test=str(x/k),checks=[z for z in m if 'cells'in z][-1],result='exploratory root loss'if r else ('capped' if 'reachable'in m[-1] and m[-1]['unset'] else 'in progress / no terminal record'),lost_root=r)
  if 'reachable'in m[-1]:u['reach']=m[-1]
  a=x/(k+'.bin')
  if a.exists():
   u['result']='candidate closed bitmap (requires independent audit)'
   u['candidate_sha256']=hashlib.sha256(a.read_bytes()).hexdigest()
  tests.append(u)
 cert['tests']=tests
 cert['stock_replay']=lines(d/'stock.log')
 charts.append(cert)
print(json.dumps(dict(periodic=ns,coarse_outer=one,sharded_outer=sh,charts=charts),indent=1))
