"""Find and verify a common spectral point inside the six-root exclusion."""
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import isqrt
from pathlib import Path
import json,sys
sys.path.insert(0,str(Path("research/2026-12-19-kf-obstructions").resolve()))
from language import Language,cf_matrix,cf_apply,cf_outer
BAN='111312 12131 13121 1313 213111 21312 3131'.split()
lang=Language((1,2,3),[tuple(map(int,w)) for w in BAN])
low,high=F('4.300010'),F('4.3000118')
scale=10**55
v=isqrt(2*scale**2)
sqrt=(F(v,scale),F(v+1,scale))
@cache
def arm(word):
    hull=lang.hull_outer(word,26)
    if hull is None:return None,None
    # Six new 2s bridge all forbidden words, then all-2 is legal.
    if lang.scan(word+(2,)*6) is None:return hull,None
    mat=cf_matrix(word)
    return hull,tuple(sorted(cf_apply(mat,x-1) for x in sqrt))
def search(seed):
    todo=[tuple(tuple(map(int,v)) for v in seed.split('/'))]
    visits=0
    while todo:
        a,b=todo.pop(0);visits+=1
        x,L=arm(a);y,R=arm(b)
        if x is None or y is None:continue
        u,v=x[0]+y[0]+3,x[1]+y[1]+3
        if v<low or u>high:continue
        if L and R and low<3+L[0]+R[0]<=3+L[1]+R[1]<high:return a,b,visits
        if len(a)+len(b)>=28:continue
        for j in (1,2,3):
            todo.append((a+(j,),b) if x[1]-x[0]>=y[1]-y[0] else (a,b+(j,)))
    raise RuntimeError('not found')

def exact_arm(word):
    # A+B*(sqrt(2)-1) over C+D*(sqrt(2)-1).
    A,B,C,D=cf_matrix(word)
    a,b,c,d=A-B,B,C-D,D
    norm=c*c-2*d*d
    return F(a*c-2*b*d,norm),F(b*c-a*d,norm)

def verify(a,b,radius):
    patch=a[::-1]+(3,)+b
    j=len(a)
    def d(k):return patch[k] if 0<=k<len(patch) else 2
    def local(k):
        left=[d(k-i) for i in range(1,radius+1)]
        right=[d(k+i) for i in range(1,radius+1)]
        l,h=cf_outer(left);p,q=cf_outer(right)
        return d(k)+l+p,d(k)+h+q
    positions=range(-radius-1,len(patch)+radius+1)
    bound=max(local(k)[1] for k in positions if k!=j)
    A,B=exact_arm(a);C,D=exact_arm(b)
    P,Q=3+A+C,B+D
    x,y=sorted(P+Q*s for s in sqrt)
    assert bound<low<x<=y<high
    return dict(arms=[''.join(map(str,w)) for w in (a,b)],marker=j,patch=''.join(map(str,patch)),
                bracket=[str(x),str(y)],radical=[str(P),str(Q)],cap=str(bound),radius=radius,
                tested_noncentral=len(positions)-1)
a,b,n=search('1211111/112132')
print(json.dumps(dict(visited=n,**verify(a,b,19)),indent=2))
