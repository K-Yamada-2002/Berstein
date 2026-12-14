"""Find and verify periodic maxima of the two short guarded languages."""
from fractions import Fraction as Q
from math import isqrt, gcd
from itertools import product
import json
from importlib.machinery import SourceFileLoader
g=SourceFileLoader("g","front-guard.py").load_module()

def survive(bans,radius,t):
    todo=[("","")]; out=[]; n=0
    while todo:
        a,b=todo.pop();n+=1
        if 3+g.box(a)[1]+g.box(b)[1]<t: continue
        if len(a)==len(b)==radius:
            out.append((a,b));continue
        for d in "123":
            x,y=(a+d,b) if len(a)<=len(b) else (a,b+d)
            if all(w not in x[::-1]+"3"+y for w in bans):todo.append((x,y))
    return out,n

def extremal(prefix,bans):
    m=max(map(len,bans))-1
    assert len(prefix)>=m and not any(b in prefix for b in bans)
    w=prefix; visited={}
    while True:
        s=(w[-m:],len(w)%2)
        if s in visited:
            i=visited[s]; return w[:i],w[i:]
        visited[s]=len(w)
        d=next(d for d in ("321" if len(w)%2 else "123") if not any(b in w[-m:]+d for b in bans))
        w+=d

def mat(w):
    a,b,c,d=1,0,0,1
    for k in map(int,w):a,b,c,d=b,a+k*b,d,c+k*d
    return a,b,c,d

def qpoly(period):
    a,b,c,d=mat(period)
    G=gcd(gcd(c,d-a),b)
    return c//G,(d-a)//G,-b//G

def record(ls,radius,t):
    B=ls.split(",")
    assert set(B)=={w[::-1] for w in B}
    assert g.box("1")[0]>g.box("2")[1] and g.box("2")[0]>g.box("3")[1]
    assert all(Q(1,4)<=1/(d+u)<=Q(4,5) for d,u in product((1,2,3),(Q(1,4),Q(4,5))))
    assert 2+2*Q(4,5)<t
    m=max(map(len,B))-1
    S,n=survive(B,radius,t)
    keys={(a[:m],b[:m]) for a,b in S}
    assert len(keys)==1 or len(keys)==2 and all((b,a) in keys for a,b in keys),keys
    p,q=min(keys)
    s,u=extremal(p,B);z,v=extremal(q,B)
    assert u and v and len(u)%2==0 and len(v)%2==0
    A=s+u*22; C=z+v*22
    assert all(w not in A[::-1]+"3"+C for w in B)
    lo=3+g.box(A)[0]+g.box(C)[0];hi=3+g.box(A)[1]+g.box(C)[1]
    assert lo>t
    scale=10**25
    a=lo.numerator*scale//lo.denominator
    b=-(-hi.numerator*scale//hi.denominator)
    return {"bans":ls,"radius":radius,"threshold":str(t),"visits":n,"survivors":len(S),"keys":sorted(keys),
      "arms":[[s,u],[z,v]],"tail_polys":[qpoly(u),qpoly(v)],
      "floor_int":a,"ceil_int":b,"scale":scale}

if __name__=="__main__":
 print(json.dumps(record("1313,213,312,3131",11,Q("4.28174"))))
 print(json.dumps(record("121,1313,21312,22131113,31113122,3131",12,Q("4.34034934"))))
 print(json.dumps(record("1312,1313,2131,3131",11,Q("4.28174"))))
