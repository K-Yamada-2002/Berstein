"""Exact finite outer exclusion of selected *pending* row atoms.
Checks one admissible support parameter at a time; this is not a global spectral gap.
Use exact Fraction arithmetic and interval union restricted to the requested atom."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
from functools import lru_cache
from bisect import bisect_left
import struct,json,random,sys,time
chart,seed,support=sys.argv[1:4]
L=Path(chart).read_text().splitlines(); N,W,D,T,Q=map(int,L[0].split());st=[list(map(int,l.split())) for l in L[1:N+1]];cuts=list(map(int,L[N+1].split()))
s=Path(support).read_text().splitlines();n,S=map(int,s[0].split());assert n==N
sup=s[1:]
def q(i,k):return F(st[i][3]+(st[i][4]-st[i][3])*k//S,Q)
@lru_cache(maxsize=1024)
def axis(i,k,depth):
 ratio=q(i,k); row=st[i];m0,m1,M0,M1=map(lambda t:F(t,Q),row[5:9])
 def normal(x,m,M):return (x-m)*(1+ratio*M)/((M-m)*(1+ratio*x))
 out=[]
 def rec(j,a,b,c,d,n):
  if not n:
   l,h=sorted((a*x+b)/(c*x+d)for x in (F(st[j][5],Q),F(st[j][8],Q)))
   l=max(F(0),normal(l,m1,M1));h=min(F(1),normal(h,m0,M0));assert l<=h;out.append((l,h));return
  for x,t in enumerate(st[j][:3],1):
   if t>=0:rec(t,b,a+x*b,d,c+x*d,n-1)
 rec(i,1,0,0,1,depth)
 # union; overlapping outward intervals are safe to combine
 U=[]
 for a,b in sorted(out):
  if U and a<=U[-1][1]:U[-1]=(U[-1][0],max(U[-1][1],b))
  else:U.append((a,b))
 return U
def exclude(r,z,x,y,kk,d):
 g,k=divmod(r,W);i,j=divmod(g//2,N);sign=g%2;lam=F(cuts[k*T+kk],Q)
 X=axis(i,x,d);Y=axis(j,y,d)
 if sign:Y=[(1-b,1-a)for a,b in Y[::-1]]
 l=F(z,D);h=F(z+1,D);lo=l*(1+lam);hi=h*(1+lam)
 out=[];end=[b for a,b in Y]
 for a,b in X:
  start=bisect_left(end,(lo-b)/lam)
  for c,e in Y[start:]:
   if a+lam*c>hi:break
   out.append((max(lo,a+lam*c),min(hi,b+lam*e)))
 u=lo
 for a,b in sorted(out):
  if a>u:return (u+a)/(2*(1+lam))
  u=max(u,b)
  if u>=hi:return None
 return (u+hi)/(2*(1+lam))
data=Path(seed).read_bytes();head=struct.unpack_from('<10I',data);assert head[:7]==(0x48535031,N,W,D,1,16,8);root,ra,blocks=head[7:];P=defaultdict(int);A=defaultdict(int);C=defaultdict(int);pos=40
def mask(a,b):return ((1<<(b-a))-1)<<a
for _ in range(blocks):
 r,nt,nd=struct.unpack_from('<3I',data,pos);pos+=12
 for _ in range(nt):
  a,b=struct.unpack_from('<2I',data,pos);pos+=8;P[r]|=mask(a,b);A[r]|=mask(a,b)
 for _ in range(nd):
  j,a,b=struct.unpack_from('<3I',data,pos);pos+=12;A[j]|=mask(a,b);C[j]+=1
assert pos==len(data)
A[root]|=mask(ra,ra+1)
pending={r:m&~P[r] for r,m in A.items()if m&~P[r]};rng=random.Random(27122026)
keys=sorted(pending);ranked=sorted(keys,key=lambda r:((pending[r]).bit_count()*max(1,C[r]),r),reverse=True)
rows=ranked[:32]+rng.sample([r for r in keys if r not in set(ranked[:32])],96)
report=[];start=time.monotonic()
for idx,r in enumerate(rows):
 mm=pending[r];atoms=[j for j in range(D)if mm>>j&1];z=atoms[len(atoms)//2]
 g,k=divmod(r,W);i,j=divmod(g//2,N)
 def available(i):
  ids=[k for k in range(S+1)if (k>0 and sup[i][k-1]=='1')or(k<S and sup[i][k]=='1')]
  return [ids[0],ids[len(ids)//2],ids[-1]]
 xx=available(i); yy=available(j);sample=[(xx[1],yy[1],T//2)]+list(product((xx[0],xx[-1]),(yy[0],yy[-1]),(0,T)))
 record=dict(row=r,atom=z,samples=len(sample),ranked=idx<32,excluded=None)
 for depth in (3,4,5,6):
  for x,y,t in sample:
   v=exclude(r,z,x,y,t,depth)
   if v is not None:
    record['excluded']={'depth':depth,'x':x,'y':y,'ratio':t,'point':str(v)};break
  if record['excluded'] is not None:break
 report.append(record)
 if idx%8==7:
  print('progress',idx+1,'excluded',sum(v['excluded']is not None for v in report),'elapsed',time.monotonic()-start,flush=True,file=sys.stderr)
  Path('pending-screen.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(dict(pending_rows=len(pending),tested=len(report),by_depth={d:sum(v['excluded']is not None and v['excluded']['depth']==d for v in report)for d in (3,4,5,6)},unresolved=sum(v['excluded']is None for v in report),seconds=time.monotonic()-start)))
