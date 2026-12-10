"""Matched, exact-periodic screening of physically adjacent shards.
Failures are a limit of the witness search, never a gap proof."""
import argparse,concurrent.futures as cf,json,subprocess,hashlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('label');p.add_argument('center');p.add_argument('half',type=int,help='half-width in units of 1e-12')
p.add_argument('lang');p.add_argument('--workers',type=int,default=4)
p.add_argument('--shards',type=int,default=20);p.add_argument('--bins',type=int,default=5000);p.add_argument('--budget',type=int,default=850000)
o=p.parse_args()
S=10**18
def parse(s):
 a,b=s.split('.');return int(a)*S+int(b.ljust(18,'0'))
def text(x):return f'{x//S}.{x%S:018}'
c=parse(o.center);half=o.half*10**6;L=c-half;H=c+half
assert (H-L)%(o.shards*o.bins)==0
d=Path(o.label);d.mkdir(exist_ok=True)
step=(H-L)//(o.shards*o.bins)
def run(i):
 a=L+i*o.bins*step;b=a+o.bins*step
 modes=[(o.lang,'asc','6'),(o.lang,'desc','5'),('-','asc','3')]
 present=set(); tried=[]
 for f,(g,direction,pad) in enumerate(modes):
  q=d/f'{i:03}-{f}.txt';cmd=['./pmesh',text(a),text(b),str(o.bins),str(o.budget),'30',pad,'6',g,'-','-',direction]
  with q.open('wb') as out:subprocess.run(cmd,stdout=out,check=True)
  with q.open('rb') as r:
   s=json.loads(next(r)); assert int(s['step'])==step
   local={int(w.split()[0])for w in r}
  assert s['got']==len(local)
  present.update(local);tried.append(dict(cmd=cmd,got=len(local),meta=s,sha256=hashlib.sha256(q.read_bytes()).hexdigest()))
  if len(present)==o.bins:break
 return dict(i=i,counts=len(present),tried=tried,missing=[k for k in range(o.bins)if k not in present])
with cf.ThreadPoolExecutor(o.workers) as pool:
 results=list(pool.map(run,range(o.shards)))
miss=[r['i']*o.bins+k for r in results for k in r['missing']]
intervals=[]
for k in miss:
 if intervals and intervals[-1][1]==k:intervals[-1][1]+=1
 else:intervals.append([k,k+1])
z=dict(L=text(L),H=text(H),step=step,bins=o.bins*o.shards,got=o.bins*o.shards-len(miss),max_empty=max((b-a for a,b in intervals),default=0),holes=intervals,shards=results)
(d/'broad.json').write_text(json.dumps(z,indent=1))
print(json.dumps({k:v for k,v in z.items()if k not in ('holes','shards')}),flush=True)
