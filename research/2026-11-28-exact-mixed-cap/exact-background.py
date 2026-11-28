"""Full exact background supremum for 1313,3131,21312 via finite arms and periodic tails."""
from itertools import product
from fractions import Fraction as Q
from math import isqrt
import json,sys
B=('1313','3131','21312'); R=max(map(len,B))-1
P={w[:i]for w in B for i in range(len(w))}
J=(Q(1,4),Q(4,5))
def good(w):return all(t not in w for t in B)
def ctx(w):return max((s for s in P if w.endswith(s)),key=len)
def tail(w):
    s=ctx(w);h=len(w)%2==0;out="";clock={}
    while (s,h) not in clock:
        clock[s,h]=len(out)
        d=next(v for v in ("123" if h else "321") if good(s+v))
        s,h=ctx(s+d),not h
        out+=d
    k=clock[s,h]
    return w+out[:k],out[k:]
def f(w):
    a,b=J
    for j in reversed(w):a,b=1/(int(j)+b),1/(int(j)+a)
    return a,b
def M(w):
    a,b,c,d=1,0,0,1
    for j in map(int,w):a,b,c,d=b,a+b*j,d,c+d*j
    return a,b,c,d
def quad(t):
    w,p=t;a,b,c,d=M(p)
    D=(a+d)**2-4*(a*d-b*c)
    m=1
    for k in range(2,isqrt(D)+1):
        while D%(k*k)==0:D//=k*k;m*=k
    r,s=Q(a-d,2*c),Q(m,2*c)
    a,b,c,d=M(w)
    u,v=(a*r+b,a*s);x,y=(c*r+d,c*s)
    return (u*x-v*y*D)/(x*x-y*y*D),(v*x-u*y)/(x*x-y*y*D),D
ws=[''.join(w)for w in product("123",repeat=R) if good(''.join(w))]
A={w:tail(w) for w in ws};I={w:f((p+s*100)[:80])for w,(p,s) in A.items()}
nodes=[]
for p,q in product(ws,repeat=2):
    if p>q or not good(p[::-1]+'3'+q):continue
    x,y=I[p];z,w=I[q]
    nodes.append((3+x+z,3+y+w,p,q))
nodes.sort(reverse=True)
l,h,p,q=nodes[0]
assert all(b<l for a,b,*_ in nodes[1:])
first=quad(A[p]);second=quad(A[q]); assert first[2]==second[2]
x=3+first[0]+second[0];y=first[1]+second[1];D=first[2]
print(json.dumps(dict(nodes=len(nodes),root=[p,q],periods=[A[p],A[q]],formula=[str(x),str(y),D],
 near=float(l),runner_up_upper=float(max(b for a,b,*z in nodes[1:])))))
