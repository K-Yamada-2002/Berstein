#!/usr/bin/env python3
"""Independent arithmetic review. No imports from the original verifier."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt
import json

F=1<<120
J=(Q(263,1000),Q(792,1000))
LOW=Q("4.082"); SWITCH=Q("4.1255"); LIMIT=Q("4.127328")
UP=Q("4.216371"); HIGH=Q("4.3243")
def matrix(s):
    a,b,c,d=1,0,0,1
    for x in s:
        n=int(x); a,b,c,d=b,a+n*b,d,c+n*d
    return a,b,c,d

def hull(s, bounds=J):
    a,b,c,d=matrix(s)
    xy=[(a*x+b)/(c*x+d) for x in bounds]
    return min(xy),max(xy)

def ceil(n,d): return -(-n//d)
def floorq(x): return x.numerator*F//x.denominator
def ceilq(x): return ceil(x.numerator*F,x.denominator)
lo,hi=floorq(J[0]),ceilq(J[1])
assert all(J[0]<hull(str(d))[0]<hull(str(d))[1]<J[1] for d in (1,2,3))
assert hull("3")[1]<hull("2")[0] and hull("2")[1]<hull("1")[0]

# Necessary dyadic OUTER bounds at every site. Round outward even in
# the intermediate nonlinear inverse maps, never reject by approximation.
def step(state,d,cap):
    l,h,z,w=state
    a=max(lo,F*F//w-d*F); b=min(hi,ceil(F*F,z)-d*F,cap-d*F-l)
    if a>b:return None
    return F*F//(d*F+h),ceil(F*F,d*F+l),a,b

def exclude(word,t):
    c=ceilq(t); S=(lo,hi,lo,hi)
    for d in map(int,word):
        S=step(S,d,c)
        if S is None:return 1
    count=0
    def search(s,k):
        nonlocal count
        count+=1
        if not k:return True
        for d in (1,2,3):
            ss=step(s,d,c)
            if ss is not None and search(ss,k-1):return True
        return False
    assert not search(S,12),(word,t)
    return count+1

def greedy(past,stem,period,minimum,t):
    # cycle detection on parity, phase and chronological suffix,
    # independent of the original fixed loop horizon.
    candidate=stem+period*40
    seen=set(); tests=[]
    for j in range(1,len(candidate)):
        pref=(past+candidate[:j])[-20:]
        key=(j%2,pref,(j-len(stem))%len(period))
        if j>=len(stem)+20 and key in seen:break
        if j>=len(stem)+20:seen.add(key)
        choices=[d for d in "123" if (d>candidate[j] if minimum == (j%2==0) else d<candidate[j])]
        for d in choices: tests.append((pref+d,exclude(pref+d,t)))
    else:raise AssertionError("no period in finite-state test")
    return len(tests),sum(n for _,n in tests)

def cap(past,stem,period,end):
    # direct matrix hull, separate radius and repetition count.
    R=31; repeats=32
    assert repeats*len(period)>=2*R+len(period)
    z=stem+period*repeats+end+"2"*R
    heights=[2+2*J[1]]
    for j,x in enumerate(z):
        if x=="3":
            heights.append(3+hull((past+z[:j])[-R:][::-1])[1]+hull(z[j+1:j+1+R])[1])
    return max(heights)

def root(n):
    D=10**80; m=isqrt(n*D*D); assert m*m<n*D*D<(m+1)**2
    return Q(m,D),Q(m+1,D)
def periodic(s):
    a,b,c,d=matrix(s)
    return tuple((x+a-d)/(2*c) for x in root((a-d)**2+4*b*c))

def add(x,y):return 3+x[0]+y[0],3+x[1]+y[1]

def chain():
    forced={}
    for stem,chosen,opp in [("1","11313","13"),("13","133","1")]:
        v=[3+hull(stem+''.join(t))[0]+hull(opp)[0]
           for t in product('123',repeat=len(chosen)-len(stem))
           if stem+''.join(t)!=chosen]
        assert min(v)>HIGH
        forced[chosen]=[len(v),str(min(v))]
    assert matrix("13313113")== (111,395,145,516)
    assert matrix("113")== (1,4,2,7)
    e=hull("13",periodic("3132")); p=periodic("13313113")
    # p=(5sqrt629-81)/58, verified by explicit matrix discriminant.
    assert (111-516)**2+4*395*145==25*25*629
    assert p[1]<e[0]
    b1=add(e,hull("113",e)); binf=add(e,hull("113",p))
    b0=add(p,hull("113",p)); assert b0[1]<b1[0]<b1[1]<binf[0]<binf[1]<HIGH
    assert 3+hull("2")[1]+hull("1")[1]<Q("4.235")
    # Direct guard for all nonmarked 3s in chain words, including
    # their reflected terminal joins and all-2 padding; all known by local triples.
    for n in [1,2,3,4]:
        tail="13"+"3132"*8+"2"*3
        w=tail[::-1]+"3113"+"13313113"*(n-1)+tail
        marks=[]
        for i,d in enumerate(w):
            if d!="3":continue
            l=w[max(0,i-2):i][::-1];r=w[i+1:i+3]
            if ((l.startswith("13") and r.startswith("1")) or
                (r.startswith("13") and l.startswith("1"))):
                marks.append(i)
            else:assert w[i-1]!='1' or w[i+1]!='1'
        assert len(marks)==2*n
    return dict(forced=forced, B1=[str(x) for x in b1], B0=[str(x) for x in b0], Binfty=[str(x) for x in binf])

def main():
    rows=[("1","","113231","1132",True,LIMIT,LOW),("2","","113231","1132",True,LIMIT,LOW),("3","","231113","2",False,LIMIT,LOW),
          ("","","3313","3",False,SWITCH,LOW),("2","","3313","3",False,LIMIT,LOW),("3","","3313","3",False,LIMIT,LOW)]
    rows += [(p,"2132","113231","1132",True,LIMIT,Q("4.12519")) for p in ("11","21","231","331")]
    bad=[exclude(s,LIMIT) for s in ("1312","1313")]
    tests=[]
    for p,s,r,e,m,t,c in rows:
        n,v=greedy(p,s,r,m,t); bound=cap(p,s,r,e); assert bound<c
        tests.append(dict(past=p,stem=s,period=r,end=e,comparisons=n,visits=v,guard=str(bound)))
    upper=[]
    for stem,period in [("","2313"),("3313","2313")]:
        w=stem+period*8; bans=("1313","3131")
        assert not any(x in w for x in bans)
        n=0
        for j in range(1,len(stem)+2*len(period)+4):
            for d in "123":
                if not (d>w[j] if j%2 else d<w[j]):continue
                assert any((w[max(0,j-3):j]+d).endswith(x) for x in bans),(w,j,d)
                n+=1
        if stem:
            pasts=[""]
        else:
            pasts=["1","2","113","213","23","33"]
            # Complete suffix cover of every past not ending 313.
            assert all(sum("".join(x).endswith(p) for p in pasts)==1
                       for x in product("123",repeat=3) if "".join(x)!="313")
            assert all(j%2==1 for j,d in enumerate(period) if d=="3")
        for p in pasts:
            bound=cap(p,stem,period,"2");assert bound<UP
            upper.append(dict(past=p,stem=stem,period=period,comparisons=n,guard=str(bound)))
    # Negative controls: an admissible word must not be excluded, and
    # removing the upper 313 past restriction produces an actual unsafe
    # insertion, with a lower height bound above the desired cap.
    try:
        exclude("222",LOW)
    except AssertionError:
        pass
    else:raise AssertionError("admissible all-2 continuation rejected")
    w="2313"*32+"2"*32
    p="1"*32+"313"
    unsafe=3+hull((p+w[:1])[-31:][::-1])[0]+hull(w[2:33])[0]
    assert unsafe>UP
    print(json.dumps(dict(lower=tests,ban_visits=bad,upper=upper,chain=chain(),
          controls={"admissible_222_not_excluded":True,"unsafe_past_313_height_lower":str(unsafe)}),indent=2))
if __name__=="__main__":
    if not __debug__:raise RuntimeError("assertions required")
    main()
