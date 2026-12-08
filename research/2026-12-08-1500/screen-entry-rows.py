"""Use the independent verifier as a first-step entry-row filter."""
from pathlib import Path
import sys, subprocess as sp,re,json
p,d,P,stock=map(Path,sys.argv[1:5]);L,H=sys.argv[5:7]
d.mkdir(parents=True,exist_ok=False)
g=p/'candidate.dat';m=p/'candidate.json';full=p/'seed.bin'; entry=P/'entry-split.py'
args=[sys.executable,str(entry),str(g),str(m),'121/211',L,H,'7']
import os
env=dict(os.environ,ALL_ENTRY_CHARTS=str(d/'charts.json'),MIN_DEMAND='1',PREFER_BALANCE='1')
with (d/'physical-initial.json').open('w') as out:
 sp.run(args+[str(full),str(d/'initial-entry.json'),'no'],env=env,stdout=out,check=True)
charts=json.loads((d/'charts.json').read_text());A=bytearray(full.stat().st_size)
for _,_,_,_,k,b,i,a,j in charts:
 for q in range(a,a+j-i+1):A[q]=1
(d/'parent.bin').write_bytes(A)
_,s,_,lo,hi,T,*_=g.open().readline().split();s,lo,hi,T=map(int,(s,lo,hi,T));n=s*s
if not any(A):
 (d/'summary.json').write_text(json.dumps(dict(valid_parent_rows=0,charts=len(charts),covered=False))+'\n')
 sys.exit(0)
with (d/'stock.out').open('w') as a,(d/'stock.err').open('w') as b:
 e=sp.run([str(stock),str(g),str(full),'0',str(n),str(d/'parent.bin')],stdout=a,stderr=b)
assert e.returncode in (0,1)
R=json.loads((d/'stock.out').read_text().splitlines()[-1]);count=A.count(1)
assert R['geometry_range']==[0,n] and R['adopted_rows']==count
F=set();counts=set()
for line in (d/'stock.err').read_text().splitlines():
 z=re.search(r'geometry=(\d+) bin=(-?\d+) types=([0-9,]+)',line);assert z,line
 g0,k=map(int,z.groups()[:2]);counts.add((g0,k))
 for t in map(int,z[3].strip(',').split(',')):
  a=(g0*(hi-lo+1)+k-lo)*T+t;assert A[a]==1 and a not in F;F.add(a);A[a]=0
assert len(counts)==R['failed_cells'] and count-len(F)==A.count(1)
(d/'passed.bin').write_bytes(A)
q=dict(charts=len(charts),exact_parent_rows=count,removed=len(F),valid_parent_rows=A.count(1))
if any(A):
 env.pop('ALL_ENTRY_CHARTS')
 with (d/'physical-filtered.json').open('w') as out:
  sp.run(args+[str(d/'passed.bin'),str(d/'filtered-entry.json'),'yes'],env=env,stdout=out,check=True)
 q.update(covered=json.loads((d/'physical-filtered.json').read_text())['total_physical_chain'])
else:q['covered']=False
(d/'summary.json').write_text(json.dumps(q)+'\n')
print(json.dumps(q),flush=True)
