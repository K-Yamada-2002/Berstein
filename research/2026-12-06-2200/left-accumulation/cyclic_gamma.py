"""Exact certificates for periodic witnesses in the directed background at #52."""
from fractions import Fraction as Q
from pathlib import Path
from itertools import product
from math import isqrt
import json,sys
source=Path(sys.argv[1])
G=json.loads((source/'sharp25.json').read_text())
E=json.loads((source/'sharp-precise-result.json').read_text())
W=G['bans']; R=[s[::-1] for s in W]; N=max(map(len,W)); r=18
A,B=E['exhaustive_exceptions'][1]['left'],E['exhaustive_exceptions'][1]['right']
D='2'*(2*r+N)
def legal(w,B):return all(s not in w for s in B)
def pad(prefix,B):
    c=prefix[-(N-1):]
    for n in range(10):
        for l in product('123',repeat=n):
            p=''.join(l)
            if legal(c+p+D,B):return p
    raise ValueError(c)
def cycs(u,v):return D+pad(u,R)[::-1]+u[::-1]+'3'+v+pad(v,W)
def win(w,r,i):return ''.join(w[(j)%len(w)] for j in range(i-r,i+r+1))
def cyclic_legal(w,W):return legal(w+w[:N-1],W)
def trim(a,n):return a[0]+a[1]*n
ex=[a[::-1]+'3'+b for a,b,*_ in G['bulk']['unresolved']]
def matrix(w):
    a,b,c,d=1,0,0,1
    for z in map(int,w):a,b,c,d=b,a+z*b,d,c+z*d
    return a,b,c,d
def cf(w,x):
    a,b,c,d=matrix(w);return (a*x+b)/(c*x+d)
def cfb(w):
    return sorted(cf(w,x) for x in (Q(1,4),Q(4,5)))
def local_b(p,k):
    w=(p*((k+len(p)-1)//len(p)))[:k]
    return cfb(w)
def start_pair(w,mark):
    return w[mark-1::-1]+w[:mark-1:-1],w[mark+1:]+w[:mark+1]
def local_values(w,mark,k):
    l,r=start_pair(w,mark)
    a,b=local_b(l,k);c,d=local_b(r,k)
    return 3+a+c,3+b+d
# Recompute the exact rational bulk cover at the pinned test level.
T=Q(G['threshold']); S=Q(1,4),Q(4,5)
todo=[('','')]; unresolved=[]; visits=0
while todo:
    l,v=todo.pop();visits+=1
    if not legal(l[::-1]+'3'+v,W):continue
    a,b=cfb(l);c,d=cfb(v)
    if 3+b+d<=T:continue
    if len(l)==len(v)==r:unresolved.append(l[::-1]+'3'+v);continue
    if len(v)==r or len(l)<r and b-a>=d-c:todo.extend((l+x,v) for x in '123')
    else:todo.extend((l,v+x) for x in '123')
assert sorted(unresolved)==sorted(ex)
na,nb=(2*r+1+len(A[1])-1)//len(A[1])+2,(2*r+1+len(B[1])-1)//len(B[1])+2
ma,mb=trim(A,na),trim(B,nb)
p=cycs(ma,mb); mark=len(D+pad(ma,R))+len(ma)
base_lower=3+cfb(ma)[0]+cfb(mb)[0]
assert T<base_lower
assert not pad(ma,R) and not pad(mb,W)  # exact same phase for every longer run
assert len(A[1])*na>=2*r+1 and len(B[1])*nb>=2*r+1
assert all('22' not in pre+period*3 for pre,period in [A,B])
assert p[mark]=='3' and cyclic_legal(p,W)
def occurrences(p):
    return [(i,w) for i in range(len(p)) if (w:=win(p,r,i)) in ex]
assert occurrences(p)==[(mark,ex[0])]
for period in (A[1][::-1],B[1]):
    assert all(win(period,r,i) not in ex for i in range(len(period)))
# Inserting complete periods inside either long repeated section leaves
# all boundary windows unchanged; any new window is internal periodic.
rows=[]
for n,m in [(na,nb),(na+1,nb),(na,nb+1),(na+3,nb+2),(na+10,nb+10)]:
    a,b=trim(A,n),trim(B,m);w=cycs(a,b);assert cyclic_legal(w,W)
    cen=len(D+pad(a,R))+len(a);assert occurrences(w)==[(cen,ex[0])]
    lo,hi=local_values(w,cen,120)
    assert T<lo<=hi
    rows.append(dict(repeats=[n,m],period=w,mark=cen,length=len(w),
        height=[str(lo),str(hi)]))
print(json.dumps(dict(passed=True,radius=r,visits=visits,threshold=str(T),exceptions=ex,
  left=A,right=B,pads=[pad(ma,R),pad(mb,W)],separator_length=len(D),
  base_repeats=[na,nb],base_center_lower=str(base_lower),nonexception_cutoff=str(T),samples=rows),indent=2))
