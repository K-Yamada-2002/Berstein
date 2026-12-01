"""Reproduce the two-high-site finite check for the strict left side of beta."""
from fractions import Fraction as Q
from collections import defaultdict
import json
from point_guard import hull
from audit_rational_lasso import mat
B="1313 21312 311131213 312131113 3131 131212131".split()
T=Q("4.37367678805")
S=[("","")];tested=0;W=set()
while S:
    p,q=S.pop();tested+=1
    if 3+hull(p)[1]+hull(q)[1]<=T:continue
    if len(p)==len(q)==8:
        W.add(p[::-1]+'3'+q);continue
    l=len(p)<=len(q) and len(p)<8
    for d in '123':
        u,v=(p+d,q)if l else(p,q+d)
        if not any(x in u[::-1]+'3'+v for x in B):S.append((u,v))
assert W=={"32312121311131212","21213111312121323"}
assert mat("1113")== (2,7,3,11)
for m in (5,6,7,8,9,10):
    arm="1212"+"1323"*m+"22"
    lhs='?'*17+arm[::-1]
    w=lhs+'31113'+arm+'?'*17
    def occurs(a):
        return [i for i in range(len(w)-len(a)+1)if all(c==d or c=='?' and d in '12' for c,d in zip(w[i:],a))]
    got={v+8-len(lhs) for b in W for v in occurs(b)}
    assert got=={0,4} and not any(occurs(b) for b in B)
# Exact expression independently from prefix and fixed-point relation:
# Field elements [r,s] represent r+s*sqrt(10).
def add(x,y):return x[0]+y[0],x[1]+y[1]
def mul(x,y):return x[0]*y[0]+10*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def neg(x):return -x[0],-x[1]
def rat(x):return Q(x),Q(0)
def div(x,y):
    z=(y[0],-y[1]);k=mul(y,z);assert k[1]==0 and k[0];return tuple(i/k[0]for i in mul(x,z))
def forward(w,x):
    a,b,c,d=mat(w)
    return div(add(mul(rat(a),x),rat(b)),add(mul(rat(c),x),rat(d)))
u=(Q(-4,3),Q(2,3));assert forward('1323',u)==u
e=forward('1212',u)
beta=add(rat(3),add(e,forward('1113',e)))
assert beta==(Q(3605320,814203),Q(-13996,814203))
print(json.dumps(dict(templates=sorted(W),visited=tested,near_offsets=[0,4],m_replayed=list(range(5,11)),guard=str(T),beta=[str(x)for x in beta])))
