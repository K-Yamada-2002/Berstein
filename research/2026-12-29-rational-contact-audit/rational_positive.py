"""Enumerate determinant samples and independently verify rational contact
cycles from the owner's search. Inverse symmetry doubles non-self-inverse
samples. This establishes only the finite listed population."""
from pathlib import Path
import sys,json,gzip
from math import gcd
import graphs
from collections import Counter
from hashlib import sha256
from functools import lru_cache
B=Path(__file__).with_name('bans.txt').read_text().splitlines()
P={w[:i] for w in B for i in range(len(w))}
def state(w):return max((p for p in P if w.endswith(p)),key=len)
@lru_cache(maxsize=None)
def advance(s,d):
 t=s+str(d)
 assert not any(t.endswith(b) for b in B)
 return state(t)
def follow(s,w):
 for d in w:s=advance(s,d)
 return s
def mm(M,N):
 a,b,c,d=M;e,f,g,h=N
 return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def mw(w):
 a,b,c,d=1,0,0,1
 for k in w:a,b,c,d=b,a+k*b,d,c+k*d
 return a,b,c,d
def inv(M):
 a,b,c,d=M;e=a*d-b*c;assert abs(e)==1
 return e*d,-e*b,-e*c,e*a
def split(w):return [d for d in w if d>0],[-d for d in w if d<0]
def check(H,start,cycle):
 u,v=split(start);x,y=split(cycle);assert x and y
 a,b=follow(state('222'),u),follow(state('222'),v)
 assert follow(a,x)==a and follow(b,y)==b
 C=mm(inv(mw(v)),mm(H,mw(u)))
 L,R=mm(C,mw(x)),mm(mw(y),C)
 assert L==R or L==tuple(-z for z in R)
def roots(m,k):
 n=m*m;h=n//k
 # Independent enumeration solves congruence in b rather than c.
 for a in range(n-h,n+h+1):
  for c in range(-h,h+1):
   g=gcd(a,c)
   if n*n%g:continue
   p=a//g;b0=(-n*n//g*pow(c//g,-1,p))%p if p>1 else 0
   for b in range((b0+h)%p-h,h+1,p):
    d,r=divmod(n*n+b*c,a);assert not r
    if abs(d-n)<=h and gcd(a,b,c,d)==1:yield a,b,c,d
model=[(g,o) for n,g,o in graphs.inputs() if n=='cp35'][0]
capture=[]
def intercept(H,edges,o,start,cycle):
 check(H,start,cycle);capture.append((list(start),list(cycle)))
graphs.certificate=intercept
if __name__=='__main__':
 if sys.argv[1]=='--verify':
  by={}
  with gzip.open(sys.argv[2],'rt') as f:
   for line in f:
    r=json.loads(line);m=r['m'];H=tuple(r['h'])
    if m not in by:by[m]=set(roots(m,r['k']))
    assert H in by[m]
    check(H,r['start'],r['cycle']);d=H[3],-H[1],-H[2],H[0]
    by[m].remove(H)
    if d!=H:by[m].remove(d)
  assert all(not v for v in by.values());print('All finite contact cycles verified, exact denominator-grid population covered.')
 else:
  with gzip.open(sys.argv[4],'wt') as f:
   for m in range(int(sys.argv[1]),int(sys.argv[2])+1):
    k=int(sys.argv[3]);A=set(roots(m,k));assert A==set(graphs.roots(m,k));left=set(A);counts=Counter();cost=peak=0;hsh=sha256()
    for H in sorted(A):
     if H not in left:continue
     a,b,c,d=H;J=d,-b,-c,a;assert J in left;left.remove(H)
     if J!=H:left.remove(J)
     capture.clear()
     status,num,path=graphs.solve(H,*model,60000);counts[status]+=1+(J!=H);cost+=num;peak=max(peak,num)
     assert status=='hit' and len(capture)==1,(m,H,status,num)
     st,cy=capture[0];rec=dict(m=m,k=k,h=H,start=st,cycle=cy)
     line=json.dumps(rec,separators=(',',':'));f.write(line+'\n');hsh.update((line+'\n').encode())
    print(json.dumps(dict(m=m,k=k,total=len(A),counts=counts,states=cost,peak=peak,witness_sha256=hsh.hexdigest())),flush=True)
