"""Exact rational-affine transducer for the two binary arms at height 41/10."""
from collections import deque,Counter
from fractions import Fraction as Q
from pathlib import Path
from math import gcd
import json,sys
lo,hi=Q(365,1000),Q(733,1000)
digits=(1,2)
root=(10,-11,0,-10)
budget=int(sys.argv[1]) if len(sys.argv)>1 else 100000
def mat(a,b,c,d):
    g=gcd(a,b,c,d)
    a,b,c,d=(x//g for x in (a,b,c,d))
    if next(v for v in (a,b,c,d) if v)<0:return (-a,-b,-c,-d)
    return a,b,c,d
def left(m,s):
    # Precomposition with 1/(s+x).
    a,b,c,d=m
    return mat(b,a+s*b,d,c+s*d)
def right(m,s):
    # 1/m(x)-s.
    a,b,c,d=m
    return mat(c-s*a,d-s*b,a,b)
def can(m):
    a,b,c,d=m
    # y=m(x) can meet J iff either orientation of the denominator
    # gives simultaneous feasible linear inequalities.
    for sg in (-1,1):
        l,h=lo,hi
        for A,B in ((c,d),(1000*a-365*c,1000*b-365*d),(733*c-1000*a,733*d-1000*b)):
            A*=sg;B*=sg
            if A==0:
                if B<0: break
            elif A>0:l=max(l,Q(-B,A))
            else:h=min(h,Q(-B,A))
        else:
            if l<=h:return True
    return False
def side(m):
    a,b,c,d=m
    v,w=c*365+1000*d,c*733+1000*d
    # If there is a pole, refine the argument. Otherwise compare
    # |m(J)| to |J| without evaluating the two quotients.
    return "L" if v*w<=0 or abs(a*d-b*c)*10**6>=v*w else "R"
got={root:0};todo=[root];records=[]
for m in todo:
    lr=side(m)
    f=left if lr=="L" else right
    edges=[]
    for s in digits:
        x=f(m,s)
        if not can(x):continue
        if x not in got:
            got[x]=len(todo);todo.append(x)
        edges.append((s,got[x]))
    records.append((m,lr,edges))
    if len(todo)>budget:
        print("budget",len(records),"visited,",len(todo),"queued")
        sys.exit(2)
print("states",len(todo),"edges",sum(len(e) for _,_,e in records),"total outdegrees",dict(Counter(len(e) for _,_,e in records)))
Path("exact-fiber.json").write_text(json.dumps(records,separators=(",",":"))+"\n")
