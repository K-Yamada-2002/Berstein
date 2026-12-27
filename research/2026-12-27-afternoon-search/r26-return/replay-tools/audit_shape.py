"""Independently verify an invariant fine support and its coarse projection.
Unlike BFS it does not infer minimum support: checks each maximal active
closed interval and all outgoing images by exact Fraction arithmetic."""
from pathlib import Path
from fractions import Fraction as F
from bisect import bisect_left
import sys,json
chart,seeds,prefix=sys.argv[1:];p=Path(prefix);lines=Path(chart).read_text().splitlines()
N,W,D,T,Q=map(int,lines[0].split());st=[list(map(int,l.split())) for l in lines[1:N+1]]
extra=[list(map(int,l.split())) for l in lines[N+2:]];assert all(len(x)==N for x in extra)
fine=(Path(str(p)+'.fine')).read_text().splitlines();coarse=(Path(str(p)+'.mask')).read_text().splitlines()
n,G=map(int,fine[0].split());nc,S=map(int,coarse[0].split());assert n==nc==N and G%S==0
assert len(fine)==len(coarse)==N+1
assert all(len(x)==G and set(x)<={'0','1'} and '1'in x for x in fine[1:])
assert all(len(x)==S and set(x)<={'0','1'} for x in coarse[1:])
def knot(i,k):return F(st[i][3]+(st[i][4]-st[i][3])*k//G,Q)
def runs(i):
    x=fine[i+1];k=0
    while k<G:
        j=x.find('1',k)
        if j<0:break
        k=x.find('0',j)
        if k<0:k=G
        yield knot(i,j),knot(i,k)
r=[list(runs(i)) for i in range(N)]
lo=[[a for a,b in x]for x in r]
from bisect import bisect_right
def contains(i,a,b):
    j=bisect_right(lo[i],a)-1
    return j>=0 and a<=b<=r[i][j][1]
seedcount=0
for line in Path(seeds).read_text().splitlines():
    i,a,b=map(int,line.split());q=F(a,b);assert contains(i,q,q);seedcount+=1
checks=0
for i,rr in enumerate(r):
    for a,b in rr:
        for d,j in enumerate(st[i][:3],1):
            if j>=0:assert contains(j,1/(d+b),1/(d+a)),(i,j,a,b);checks+=1
        for col in extra:
            j=col[i]
            if j>=0:assert contains(j,a,b),(i,j,a,b);checks+=1
    expected=''.join('1' if '1' in fine[i+1][k*G//S:(k+1)*G//S]else '0'for k in range(S))
    assert coarse[i+1]==expected
print(json.dumps(dict(N=N,G=G,S=S,seeds=seedcount,runs=sum(map(len,r)),images=checks,fine_atoms=sum(s.count('1')for s in fine[1:]),coarse_atoms=sum(s.count('1')for s in coarse[1:]),status='pass')))
