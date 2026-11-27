"""Sharp bulk ceiling for the reversal-closed two-ban nine-digit language."""
from fractions import Fraction as Q
from math import isqrt
from functools import cache
import json
BAD=('313','312131213')
P={b[:k] for b in BAD for k in range(len(b))}
J=Q(5,19),Q(19,24)
S=10**42
R=(Q(isqrt(903*S*S),S),Q(isqrt(903*S*S)+1,S))
def ctx(w): return max((p for p in P if w.endswith(p)),key=len)
def allow(w): return not any(b in w for b in BAD)
def fold(w,x):
    for d in reversed(w):x=1/(int(d)+x)
    return x
@cache
def hull(w):
    return tuple(sorted(fold(w,t) for t in J))
def mat(w):
    a,b,c,d=1,0,0,1
    for z in w:a,b,c,d=b,a+int(z)*b,d,c+int(z)*d
    return a,b,c,d
def tail_pair(U):
    s=ctx('3'+U);j=len(U)%2;w='';seen={}
    while (s,j) not in seen:
        seen[s,j]=len(w)
        d=next(d for d in ('123' if j==0 else '321') if allow(s+d))
        w+=d;s=ctx(s+d);j^=1
    b=seen[s,j]
    return U+w[:b],w[b:]
a,b='121312121312','121213121312'
p,c=tail_pair(a);q,d=tail_pair(b)
assert (p,c,q,d)==(a,'1312121312',b,'1213121312')
left,right=p+c*2,q+d*2
assert allow(left[::-1]+'3'+right)
assert allow(c+c) and allow(d+d)
def times(x,y):
    a,b=x;c,d=y;return a*c+903*b*d,a*d+b*c
def ratmod(x,y):
    a,b=y; k=a*a-903*b*b
    return times(x,(a/k,-b/k))
def image(w,x):
    for t in reversed(w):x=ratmod((Q(1),Q(0)),(x[0]+int(t),x[1]))
    return x
def fixed(w):
    a,b,c,d=mat(w);assert (d-a)**2+4*b*c==1600*903
    return Q(a-d,2*c),Q(40,2*c)
X,Y=image(p,fixed(c)),image(q,fixed(d))
h=(3+X[0]+Y[0],X[1]+Y[1])
h_lo,h_hi=sorted(h[0]+h[1]*t for t in R)
assert h_hi<Q('4.468395306')
assert Q(2)+2*J[1]<h_lo
@cache
def greedy_bound(w):
    p,c=tail_pair(w);return hull((p+c*90)[:92])[1]
todo=[('','')]
leaves=[];count=0
while todo:
    l,r=todo.pop();count+=1
    if 3+greedy_bound(l)+greedy_bound(r)<h_lo:continue
    if min(len(l),len(r))>=12:
        leaves.append((l,r))
        continue
    for z in '123':
        u,v=(l+z,r) if len(l)<=len(r) else (l,r+z)
        if allow(u[::-1]+'3'+v):todo.append((u,v))
assert sorted(leaves)==sorted([(a,b),(b,a)])
for l,r in leaves:
    u,v=tail_pair(l),tail_pair(r)
    x,y=image(u[0],fixed(u[1])),image(v[0],fixed(v[1]))
    assert (3+x[0]+y[0],x[1]+y[1])==h
print(json.dumps(dict(visited=count,live=leaves,maximum=[str(c)for c in h],
    lower_scaled_1e18=h_lo.numerator*10**18//h_lo.denominator)))
