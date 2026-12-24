"""Exact adjacent attainable endpoints of a fixed physical root sum gap.
Pure raw-forbidden-word logic, integer CF matrices, rational enclosures.
The theorem is about the conditioned tail sum, not a gap in L or M.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from pathlib import Path
from decimal import Decimal,localcontext
import json,sys
p=Path(sys.argv[1]);L,R=sys.argv[2:4];lo,hi=map(F,sys.argv[4:6])
B=tuple((p/'bans').read_text().split());m=max(map(len,B))-1
def legal(w):return not any(v in w for v in B)
def children(w):return [w+d for d in '123'if legal(w+d)]
def cfmat(w):
    p,r,q,s=0,1,1,0
    for x in w:p,r,q,s=int(x)*p+r,p,int(x)*q+s,q
    return p,r,q,s
def cfbox(w):
    p,r,q,s=cfmat(w);return tuple(sorted((F(p,q),F(p+r,q+s))))
@lru_cache(maxsize=50000)
def tail(w,low):
    # The first difference determines the CF comparison; common prefix
    # flips order once per digit. Choosing an extreme legal digit gives
    # the extremal tail when its greedy continuation exists indefinitely.
    u=w;seen={}
    while (u[-m:],len(u)%2)not in seen:
        seen[u[-m:],len(u)%2]=len(u)
        c=children(u);assert c
        choose_max=(len(u)%2==0)==low
        u=max(c)if choose_max else min(c)
    k=seen[u[-m:],len(u)%2];s,p=u[:k],u[k:]
    # Check all local windows in the infinite eventually periodic word.
    assert p and legal(s+p*(m+2))
    word=(s+p*96)[:96]
    return s,p,*cfbox(word)
def hull(w):
    return tail(w,True)[2],tail(w,False)[3]
stack=[(L,R)];Lset=[];Rset=[];visits=0
while stack:
    x,y=stack.pop();visits+=1
    a,b=hull(x);c,d=hull(y)
    if 3+b+d<lo:Lset.append((x,y));continue
    if 3+a+c>hi:Rset.append((x,y));continue
    assert visits<100000 and len(x)+len(y)<80
    stack.extend((t,y)for t in children(x))if b-a>=d-c else stack.extend((x,t)for t in children(y))
assert Lset and Rset
# Quadratic radical parts of any periodic tail. Factoring tiny periodic
# discriminants is sufficient here; reject if a period ever gets large.
def radical(s,p):
    a,b,c,d=cfmat(p);assert d>0
    disc=(c-b)**2+4*d*a
    # Find squarefree part and square factor by trial factorization.
    n=disc;k=1;sf=1;t=2
    assert n<10**14
    while t*t<=n:
        e=0
        while n%t==0:n//=t;e+=1
        if e:k*=t**(e//2);sf*=t**(e%2)
        t=3 if t==2 else t+2
    sf*=n;assert k*k*sf==disc
    x,y,z=b-c,k,2*d
    a,b,c,d=cfmat(s)
    A,B,C,D=a*z+b*x,b*y,c*z+d*x,d*y
    norm=C*C-sf*D*D;assert norm
    return F(A*C-sf*B*D,norm),F(B*C-A*D,norm),sf
def expression(words,low):
    parts={};a=F(3);tr=[]
    for w in words:
        s,p,_,_=tail(w,low);v,k,sf=radical(s,p)
        a+=v
        if sf==1:a+=k
        else:parts[sf]=parts.get(sf,F(0))+k
        tr.append([s,p])
    return a,tuple(sorted((k,v)for k,v in parts.items()if v)),tr
def box(pair,low):
    x,y=[tail(w,low)for w in pair];return 3+x[2]+y[2],3+x[3]+y[3]
def choose(candidates,low):
    vals=[(box(w,low),w)for w in candidates]
    if low:
        incumbent=min(h for (l,h),w in vals)
        winners=[((l,h),w)for(l,h),w in vals if l<=incumbent]
    else:
        incumbent=max(l for(l,h),w in vals)
        winners=[((l,h),w)for(l,h),w in vals if h>=incumbent]
    assert winners
    expr=[]
    for _,w in winners:expr.append(expression(w,low))
    common={(a,b)for a,b,t in expr}
    assert len(common)==1,(winners,common)
    (a,b),=common
    with localcontext()as c:
        c.prec=70
        n=Decimal(a.numerator)/a.denominator+sum(Decimal(v.numerator)/v.denominator*Decimal(k).sqrt()for k,v in b)
    l=min(l for(l,h),w in winners);h=max(h for(l,h),w in winners)
    return dict(rational=str(a),radicals=[[k,str(v)]for k,v in b],approx=str(n),box=[str(l),str(h)],
       contenders=[dict(prefixes=w,tails=expression(w,low)[2])for _,w in winners])
left=choose(Lset,False);right=choose(Rset,True)
assert F(left['box'][1])<lo<hi<F(right['box'][0])
print(json.dumps(dict(root=[L,R],bans=B,target=[str(lo),str(hi)],visits=visits,left_branch_count=len(Lset),right_branch_count=len(Rset),
    maximal_local_gap=True,left_endpoint=left,right_endpoint=right),indent=2))
