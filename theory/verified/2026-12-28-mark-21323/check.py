#!/usr/bin/env python3
"""Exact local extension census and independent dyadic separator audit."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt
from functools import cache
import json
J=(Q(263,1000),Q(792,1000))
T=Q("4.1273712733")
LOW=Q("4.082")
SWITCH=Q("4.1255")
D=1<<120
BANS=("21323","32312")

def ceil(a,b): return -(-a//b)
def floorq(x): return x.numerator*D//x.denominator
def ceilq(x): return ceil(x.numerator*D,x.denominator)
lo,hi=map(int,(floorq(J[0]),ceilq(J[1])))

@cache
def hull(w):
    a,b,c,d=1,0,0,1
    for k in map(int,w):
        a,b,c,d=b,a+k*b,d,c+k*d
    endpoints=[(a*x+b)/(c*x+d) for x in J]
    return min(endpoints),max(endpoints)

def lower(w):
    return max([Q(0)]+[3+hull(w[:i][::-1])[0]+hull(w[i+1:])[0] for i,k in enumerate(w) if k=="3"])

def census(t=T):
    W={BANS[0]}
    data=[]
    for n in range(1,13):
        tested={a+w+b for w in W for a,b in product("123",repeat=2)}
        W={w for w in tested if lower(w)<=t}
        rejected=tested-W
        data.append(dict(radius=n,accepted=len(W),tested=len(tested),
            minimum_rejected=str(min((lower(w) for w in rejected),default=0))))
    p="21323313"
    q=p*5
    mid=16
    expected=q[mid-12:mid+5+12]
    assert W=={expected}, sorted(W)
    # Both marked neighbors now have their five digits present, and the
    # repeated local windows overlap. The same calculation applies at +/-8.
    assert expected[12:17]==expected[4:9]==expected[20:25]==BANS[0]
    return dict(rows=data,unique=expected)

def matrix_period(w):
    a,b,c,d=1,0,0,1
    for k in map(int,w): a,b,c,d=a*k+b,a,c*k+d,c
    return a,b,c,d

def orbit():
    w="21323313"; results=[]
    for i in range(len(w)):
        a,b,c,d=matrix_period(w[i:]+w[:i])
        disc=(a-d)**2+4*b*c
        assert disc==2319525
        results.append(dict(rotation=i,det=a*d-b*c,divisor=c))
    C=min(row["divisor"] for row in results)
    assert C==369 and Q(2319525,C*C)==Q(25*10309,123*123)
    assert Q(2319525,C*C)<T*T
    return dict(period=w,rotations=results,max_height="5 sqrt(10309)/123")

# Necessary dyadic outer step from independent audit-crossings; the
# known suffix for the finite forbidden words moves together with the
# arithmetic interval state. We cannot assume a graph cap is exact.
def step(state,d,cap):
    l,h,z,w=state
    a=max(lo,D*D//w-d*D)
    b=min(hi,ceil(D*D,z)-d*D,cap-d*D-l)
    if a>b:return None
    return D*D//(d*D+h),ceil(D*D,d*D+l),a,b

def exclude(word,t,use_bans):
    cap=ceilq(t)
    s=(lo,hi,lo,hi)
    if use_bans and any(b in word for b in BANS):return (1,1)
    count=0;ban_count=0
    for d in map(int,word):
        s=step(s,d,cap)
        if s is None:return (1,0)
    def rec(s,k,context):
        nonlocal count,ban_count
        count+=1
        if not k:return True
        for d in "123":
            w=context+d
            if use_bans and any(w.endswith(b) for b in BANS):
                ban_count+=1
                continue
            ss=step(s,int(d),cap)
            if ss is not None and rec(ss,k-1,w[-4:]):return True
        return False
    assert not rec(s,12,word[-4:]),(word,t,use_bans)
    return count+1,ban_count

def greedy(past,stem,period,minimum,t,use_bans):
    # finite phase detection independent of fixed horizon in cuts.py.
    word=stem+period*40
    seen=set();tests=[]
    for j in range(1,len(word)):
        pref=(past+word[:j])[-20:]
        key=(j%2,pref,(j-len(stem))%len(period))
        if j>=len(stem)+20 and key in seen:break
        if j>=len(stem)+20:seen.add(key)
        choices=[d for d in "123" if (d>word[j] if minimum == (j%2==0) else d<word[j])]
        for d in choices:tests.append((pref+d,exclude(pref+d,t,use_bans)))
    else:raise RuntimeError("missing finite phase repeat")
    return dict(comparisons=len(tests),visits=sum(n for _,(n,_) in tests),
                forbidden_prunes=sum(n for _,(_,n) in tests))

def guard(past,stem,period,ending):
    # Exact matrix arithmetic, radius31, 32 repetitions. All q>=32
    # have the same finite local window types, including both boundaries.
    R=31;reps=32
    assert reps*len(period)>=2*R+len(period)
    w=stem+period*reps+ending+"2"*R
    return max([2+2*J[1]]+[3+hull((past+w[:i])[-R:][::-1])[1]+hull(w[i+1:i+1+R])[1] for i,d in enumerate(w) if d=="3"])

def run():
    assert all(J[0]<hull(d)[0]<hull(d)[1]<J[1] for d in "123")
    assert hull("3")[1]<hull("2")[0] and hull("2")[1]<hull("1")[0]
    data=census()
    periodic=orbit()
    rows=[("1","","113231","1132",True,T,LOW),("2","","113231","1132",True,T,LOW),
          ("3","","231113","2",False,T,LOW),("","","3313","3",False,SWITCH,LOW),
          ("2","","3313","3",False,T,LOW),("3","","3313","3",False,T,LOW)]
    rows += [(p,"2132","113231","1132",True,T,Q("4.12519")) for p in ("11","21","231","331")]
    tests=[]
    for p,s,r,e,m,t,c in rows:
        g=greedy(p,s,r,m,t,t==T); bound=guard(p,s,r,e);assert bound<c
        tests.append(dict(past=p,stem=s,period=r,ending=e,**g,guard=str(bound),threshold=str(t)))
    ex=[exclude(s,T,True) for s in ("1312","1313")]
    # Negative controls: removing the new ban invalidates exact old
    # greedy exclusions at the increased threshold; all-2 is admissible.
    for word,t in [("32312",T),("222",LOW)]:
        try:exclude(word,t,False)
        except AssertionError:pass
        else:raise AssertionError("negative control accepted")
    return dict(threshold=str(T),census=data,periodic=periodic,
                separators=tests,additional_exclusions=ex,negative_controls=True)
if __name__=="__main__":
    if not __debug__:raise RuntimeError("enable assertions")
    print(json.dumps(run(),indent=2))
