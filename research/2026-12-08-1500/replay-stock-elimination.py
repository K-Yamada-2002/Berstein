"""Independent fixed-atlas negative control: retain only stock-supported rows."""
from pathlib import Path
import json,re,sys,subprocess as sp,hashlib
p,b,q=map(Path,sys.argv[1:4]);q.mkdir(parents=True,exist_ok=False)
G=p/'candidate.dat'
_,s,_,L,H,T,*_=G.open().readline().split();s,L,H,T=map(int,(s,L,H,T))
B=H-L+1; N=s*s*B*T
A=bytearray((p/'seed.bin').read_bytes());assert len(A)==N and all(x==1 for x in A)
C=(p/'nodemand.bin').read_bytes();assert len(C)==N and any(C)
prev=q/'parent.bin'
pat=re.compile(r'^uncovered adopted row\(s\): geometry=(\d+) bin=(-?\d+) types=([0-9,]+), vertices=\d+')
with (q/'rounds.jsonl').open('w') as result:
 for r in range(1,25):
  prev.write_bytes(A)
  out=q/f'round{r}.out';err=q/f'round{r}.err'
  with out.open('w') as a,err.open('w') as z:
   e=sp.run(['nice','-n','8',str(b),str(G),str(prev),'0',str(s*s),str(prev)],stdout=a,stderr=z)
  assert e.returncode in (0,1),e.returncode
  final=json.loads(out.read_text().splitlines()[-1])
  assert final['geometry_range']==[0,s*s] and final['adopted_rows']==A.count(1)
  cells=set();bad=set()
  for line in err.read_text().splitlines():
   m=pat.match(line);assert m,line
   g,k=map(int,m.groups()[:2]);assert 0<=g<s*s and L<=k<=H
   cells.add((g,k))
   for t in map(int,m[3].strip(',').split(',')):
    assert 0<=t<T;u=(g*B+k-L)*T+t;assert A[u]==1 and u not in bad;bad.add(u)
  assert len(cells)==final['failed_cells']
  assert bool(bad)==bool(e.returncode)
  prevsha=hashlib.sha256(A).hexdigest()
  for i in bad:A[i]=0
  row=dict(round=r,before=final['adopted_rows'],lost=len(bad),remaining=A.count(1),
   demand_missing=sum(1-x for x,y in zip(A,C) if y),before_sha=prevsha,after_sha=hashlib.sha256(A).hexdigest())
  print(json.dumps(row),file=result,flush=True)
  if not bad or row['remaining']==0:break
