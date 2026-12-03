"""Exact parent-only subbox diagnostic, taking child masks unchanged.
No shaped subgraph or successor recursion is asserted.
"""
from itertools import product
from fractions import Fraction as F
from functools import lru_cache
from concurrent.futures import ThreadPoolExecutor
import json,sys,os,subprocess
from pathlib import Path
stem=sys.argv[1];g,k,atom=map(int,sys.argv[2:5]);output=Path(sys.argv[5]);exe=sys.argv[6];mask=sys.argv[7]
max_depth=int(sys.argv[8])
D=1<<48
m=json.loads(Path(stem+'.json').read_text());word=m['ext']
p=Path(stem+'.dat').read_text().splitlines()
N,E,L,H,T,P,_=map(int,p[0].split()[1:])
i,j=divmod(g,N)
assert i!=j, "need distinct fixed states for the parent-only diagnostic"
grid=[tuple(map(int,a.split()))for a in p[1+T+P:1+T+P+H-L+2]]
z=1+T+P+H-L+2;side=[]
for h in range(N):
 par,a,b,anc,n=map(int,p[z+1].split())
 tail=[tuple(F(int(v),D) for v in x.split())for x in p[z+2:z+2+n]]
 W=z+2+n;moves=[tuple(map(int,x.split()))for x in p[W:W+E]]
 side.append((z+1,W,(a,b),tail,anc,moves));z=W+E
assert z==len(p)
@lru_cache(None)
def mat(w):
 a,b,c,d=1,0,0,1
 for q in map(int,w):a,b,c,d=b,a+q*b,d,c+q*d
 return a,b,c,d
def enc(l,h):
 return l.numerator*D//l.denominator,-((-h.numerator*D)//h.denominator)
@lru_cache(None)
def patch(n,low,high):
 at,B,_,tails,anc,moves=side[n]
 line=p[at].split();line[1:3]=str(low),str(high)
 ans={at:' '.join(line)}
 for s,x in enumerate(moves):
  q=x[0]
  if q<0 or x[2]!=0:continue
  _,_,_,lo,hi,*_=x
  a,b,c,d=mat(word[s])
  t=side[q];c_anchor=t[3][t[4]]
  R=(F(low,D),F(high,D));A=tails[anc]
  Q=[((1+r*z)/(d+r*b+(c+r*a)*y))**2 for r,z,y in product(R,A,c_anchor)]
  v,w=enc(min(Q),max(Q))
  C=list(x);C[3],C[4]=max(v,lo),min(w,hi)
  assert 0<C[3]<=C[4]
  ans[B+s]=' '.join(map(str,C))
 return ans
start=(side[i][2],side[j][2],(grid[k-L][0],grid[k-L+1][1]))
output.mkdir(parents=True,exist_ok=True)
buf=bytearray(N*N*(H-L+1)*T);buf[(g*(H-L+1)+k-L)*T+atom]=1
(output/'demand.bin').write_bytes(buf)
def work(job):
 z,box=job
 Q=p.copy()
 for n,I in zip((i,j),box):
  for x,y in patch(n,*I).items():Q[x]=y
 path=output/('sub-'+str(z)+'.dat')
 path.write_text('\n'.join(Q)+'\n')
 env=os.environ.copy()
 env.update(SCOPE_THREADS='1',SCOPE_BATCH='2',
     PARENT_ONLY_RHO_LO=str(box[2][0]),PARENT_ONLY_RHO_HI=str(box[2][1]))
 P=subprocess.run([exe,str(path),mask,str(output/'demand.bin'),'1',str(path)+'.b','regular'],env=env,capture_output=True,text=True)
 path.unlink()
 for q in (Path(str(path)+'.b'),Path(str(path)+'.b.partial')):
  if q.exists():q.unlink()
 cnt=[json.loads(s) for s in P.stdout.splitlines() if s.startswith('{"cells"')]
 if not cnt:raise RuntimeError(P.stderr)
 return (box,not cnt[-1]['failed'])
active=[start]
i0=0
with ThreadPoolExecutor(2) as pool:
 for depth in range(max_depth+1):
  ans=list(pool.map(work,enumerate(active,i0)));i0+=len(ans)
  dead=[box for box,ok in ans if not ok]
  print(json.dumps({'level':depth,'checked':len(ans),'failures':len(dead),'example':dead[:2]}),flush=True)
  if not dead or depth==max_depth:break
  i_cut=depth%3;active=[]
  for b in dead:
   l,r=b[i_cut];c=(l+r)//2
   for ab in ((l,c),(c,r)):
    w=list(b);w[i_cut]=ab;active.append(tuple(w))
