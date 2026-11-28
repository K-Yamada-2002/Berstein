"""Exact rational cross-check by raw cylinders and forward-only tail extrema."""
from fractions import Fraction as Q
from itertools import product
from functools import cache
import json,sys

B=sys.argv[1].split(",")
N=int(sys.argv[2])
T=Q(sys.argv[3])
pairs=[tuple(x.split("/")) for x in sys.argv[4:]]
J=(Q(1,4),Q(4,5))
A="123"
M=max(map(len,B))-1
assert set(B)=={x[::-1] for x in B} and N>M>0
prefix={b[:i] for b in B for i in range(len(b))}
def good(w): return not any(b in w for b in B)
@cache
def ctx(w): return max((b for b in prefix if w.endswith(b)),key=len)
@cache
def box(w):
    a,b=J
    for d in reversed(w):
        a,b=1/(int(d)+b),1/(int(d)+a)
    return a,b
assert all(J[0]<=box(t)[0]<box(t)[1]<=J[1] for t in A)
assert box("3")[1]<box("2")[0]<box("2")[1]<box("1")[0]
live={x for x in prefix if good(x)}
while True:
    new={x for x in live if any(good(x+d) and ctx(x+d) in live for d in A)}
    if new==live: break
    live=new

@cache
def next_extreme(c,increasing):
    s=c;w=[]
    for _ in range(55):
        d=next(d for d in (A if increasing else A[::-1]) if good(s+d) and ctx(s+d) in live)
        w.append(d);s=ctx(s+d);increasing=not increasing
    return "".join(w)

@cache
def tail_upper(w,c):
    return box(w+next_extreme(c,len(w)%2==0))[1]

# Every sufficiently far centered window lies wholly in a legal arm.
nd=0
todo=[("","")]
while todo:
    p,q=todo.pop()
    nd+=1
    if 3+box(p)[1]+box(q)[1]<=T: continue
    assert len(p)<N or len(q)<N,(p,q)
    if len(q)==N or (len(p)<N and box(p)[1]-box(p)[0]>=box(q)[1]-box(q)[0]):
        cand=((p+d,q) for d in A)
    else:
        cand=((p,q+d) for d in A)
    todo.extend((x,y) for x,y in cand if good(x[::-1]+"3"+y))

out=[]
for p,q in pairs:
    nodes=tested=0
    assert good(p) and good(q) and ctx(p) in live and ctx(q) in live
    for arm,other in ((p,q),(q,p)):
        for i,d in enumerate(arm):
            if d!="3": continue
            tested+=1
            x=arm[:i][::-1]+"3"+other
            y=arm[i+1:]
            assert 3+tail_upper(x,ctx(other))+tail_upper(y,ctx(arm))<=T
        # z reads the unknown digits between arm and rival, inward from the rival.
        # Once M digits have been read, the outward continuation state at the
        # rival is fixed independently of any further inward digits.
        stack=[""]
        while stack:
            z=stack.pop();nodes+=1
            h=arm+z[::-1]+"3"
            if len(z)>=M:
                s=ctx(z[::-1]+"3")
                if s not in live or 3+box(z)[1]+tail_upper("",s)<=T: continue
            elif 3+box(z)[1]+J[1]<=T: continue
            if good(h) and ctx(h) in live:
                tested+=1
                assert 3+tail_upper(z+arm[::-1]+"3"+other,ctx(other))+tail_upper("",ctx(h))<=T,(arm,other,z)
            if len(arm)+len(z)+1<N:
                stack.extend(z+d for d in A if good("3"+z+d))
    out.append(dict(root=p+"/"+q,nodes=nodes,tested=tested))
print(json.dumps(dict(radius=N,rational_cap=str(T),background_nodes=nd,roots=out)))
