"""Exact finite-depth outer hull exclusion for demanded atoms in a frozen
candidate. No conclusion about the unrestricted L/M spectra, nor even
the root at physical shapes. A single sampled shape/ratio is sufficient
to disprove uniform coverage of a row atom under this chart."""
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
from collections import defaultdict
import struct,sys,json,itertools
chart,seed,dep=sys.argv[1:];dep=int(dep)
lines=Path(chart).read_text().splitlines()
N,W,D,T,Q=map(int,lines[0].split())
states=[list(map(int,line.split())) for line in lines[1:N+1]]
cuts=list(map(int,lines[N+1].split()));assert len(cuts)==W*T+1
buf=Path(seed).read_bytes();h=struct.unpack_from('<10I',buf);assert h[1:5]==(N,W,D,1)
P,Wanted=defaultdict(set),defaultdict(set);pos=40
for _ in range(h[-1]):
 r,nt,nd=struct.unpack_from('<3I',buf,pos);pos+=12
 for k in range(nt):
  a,b=struct.unpack_from('<2I',buf,pos);pos+=8
  P[r].update(range(a,b));Wanted[r].update(range(a,b))
 for k in range(nd):
  j,a,b=struct.unpack_from('<3I',buf,pos);pos+=12
  Wanted[j].update(range(a,b))
assert pos==len(buf)
Wanted[h[7]].add(h[8])
def Fw(M,x):
 a,b,c,d=M;return (a*x+b)/(c*x+d)
def norm(x,m,M,q):return (x-m)*(1+q*M)/((M-m)*(1+q*x))
@lru_cache(None)
def axis(i,p):
 st=states[i];q=F(st[3]+(st[4]-st[3])*p//2,Q)
 m0,m1,M0,M1=[F(x,Q)for x in st[5:9]]
 ans=[]
 def rec(j,mat,left):
  if not left:
   t=states[j];a,b=sorted((Fw(mat,F(t[5],Q)),Fw(mat,F(t[8],Q))))
   l=max(F(0),norm(a,m1,M1,q));h=min(F(1),norm(b,m0,M0,q))
   assert l<=h;ans.append((l,h));return
  a,b,c,d=mat
  for e,z in enumerate(states[j][:3],1):
   if z>=0:rec(z,(b,a+e*b,d,c+e*d),left-1)
 rec(i,(1,0,0,1),dep)
 return ans
def hole(U,a,b):
 pos=a
 for l,h in U:
  if h<=pos:continue
  if l>pos:return (pos+min(l,b))/2
  pos=max(pos,h)
  if pos>=b:return None
 if pos<b:return (pos+b)/2
 return None
output=[];total=impossible=pairtotal=pairbad=pairs=0
for r in sorted(Wanted):
 missing=sorted(Wanted[r]-P[r])
 if not missing:continue
 g,k=divmod(r,W);i,j=divmod(g//2,N);sign=g%2
 neg={}
 for p,q,t in [(1,1,T//2)]+list(itertools.product((0,2),(0,2),(0,T))):
  X=axis(i,p);Y=axis(j,q)
  if sign:Y=[(1-h,1-l) for l,h in Y]
  R=F(cuts[k*T+t],Q)
  U=[]
  for l,h in sorted(((a+R*b)/(1+R),(A+R*B)/(1+R)) for a,A in X for b,B in Y):
   pairs+=1
   if U and l<=U[-1][1]:U[-1]=(U[-1][0],max(h,U[-1][1]))
   else:U.append((l,h))
  for atom in missing:
   if atom in neg:continue
   x=hole(U,F(atom,D),F(atom+1,D))
   if x is not None:
    assert F(atom,D)<x<F(atom+1,D) and all(not l<=x<=h for l,h in U)
    neg[atom]=(p,q,t,str(x))
 total+=len(missing);impossible+=len(neg)
 if (i,j,sign)==(64,63,1):pairtotal+=len(missing);pairbad+=len(neg)
 output.append(dict(row=r,states=[i,j],sign=sign,missing=len(missing),ruled_out=len(neg),atoms=sorted(neg),example=(list(next(iter(neg.items()))) if neg else None)))
print(json.dumps(dict(depth=dep,total_missing=total,excluded_uniform_atoms=impossible,heavy_pair_missing=pairtotal,heavy_pair_excluded=pairbad,rectangles=pairs,records=output),indent=2))
