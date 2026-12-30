"""Attained adjacent endpoints of the six-root restricted gap."""
from functools import cache
from fractions import Fraction as F
from math import isqrt
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path("research/2026-12-19-kf-obstructions").resolve()))
from language import Language,cf_matrix
BANS='111312 12131 13121 1313 213111 21312 3131'.split()
ROOTS='11211/12113 11211/12112 11211/1211111 1231/11112 1233/11112 11211/12121'.split()
A,B=F('4.300010'),F('4.3000118')
lg=Language((1,2,3),[tuple(map(int,w)) for w in BANS])
wrd=lambda s:tuple(map(int,s))

def squarefree(x):
    m,r=1,1
    d=2
    while d*d<=x:
        k=0
        while x%d==0:
            x//=d;k+=1
        m*=d**(k//2);r*=d**(k%2)
        d+=1
    return m,r*x

def surd(prefix,period):
    p,u,q,v=cf_matrix(period)
    K=q-u
    r,s=squarefree(K*K+4*v*p)
    A,B,C,D=cf_matrix(prefix)
    m,n,t,z=2*v*A-B*K,B*r,2*v*C-D*K,D*r
    div=t*t-s*z*z
    return (F(m*t-s*n*z,div),s,F(n*t-m*z,div))

@cache
def endpoint(word,low):
    st=lg.scan(word)
    if st is None:return None
    h=lg.extremal_tail(st,bool(low)^bool(len(word)%2))
    pre,per=word+h.prefix,h.period
    # Independent exact transition check through the join and a whole repeated state.
    st=lg.scan(pre)
    assert st is not None
    check=st
    for d in per:
        check=lg.step(check,d)
        assert check is not None
    assert st==check
    return surd(pre,per),[''.join(map(str,p)) for p in (pre,per)]

def plus(x,y):
    r=x[0]+y[0]+3
    c={}
    for _,k,n in (x,y):
        if k==1:r+=n
        elif n:c[k]=c.get(k,F(0))+n
    return r,tuple(sorted((k,n) for k,n in c.items() if n))

def bracket(x,precision=52):
    a,b=x;r=h=a;u=10**precision
    for d,c in b:
        q=isqrt(d*u*u)
        lo,hi=sorted([F(q,u)*c,F(q+1,u)*c])
        r+=lo;h+=hi
    return r,h

def leaves(root):
    q=[tuple(map(wrd,root.split('/')))]
    r,j=[],[]
    while q:
        u,v=q.pop()
        x=lg.hull_outer(u,26);y=lg.hull_outer(v,26)
        if x is None or y is None:continue
        a,b=3+x[0]+y[0],3+x[1]+y[1]
        if b<A or a>B:
            low=a>B
            lx,w=endpoint(u,low);ly,z=endpoint(v,low)
            (j if low else r).append((plus(lx,ly),[root,w,z]))
            continue
        assert len(u)+len(v)<44
        if x[1]-x[0]>y[1]-y[0]:q.extend((u+(d,),v) for d in lg.digits)
        else:q.extend((u,v+(d,)) for d in lg.digits)
    return r,j

def display(a):
    lo,hi=bracket(a[0]); u=10**24
    def fmt(p):
        q=int(p*u);return f'{q//u}.{q%u:024d}'
    return dict(radical=[str(a[0][0]),[[d,str(c)] for d,c in a[0][1]]],
                display_truncated=fmt(lo),witness=a[1])

def solve(lo,hi):
    global A,B
    A,B=F(lo),F(hi)
    x,y=[],[]
    for root in ROOTS:
        a,b=leaves(root);x.extend(a);y.extend(b)
    left=max(x,key=lambda p:bracket(p[0])[0])
    right=min(y,key=lambda p:bracket(p[0])[1])
    assert all(p[0]==left[0] or bracket(p[0])[1]<bracket(left[0])[0] for p in x)
    assert all(p[0]==right[0] or bracket(p[0])[0]>bracket(right[0])[1] for p in y)
    assert bracket(left[0])[1]<A<B<bracket(right[0])[0]

    return dict(window=[lo,hi],leaves=[len(x),len(y)],left=display(left),right=display(right))

if __name__=='__main__':
    if len(sys.argv)>1:
        print(json.dumps([solve(*win) for win in json.load(open(sys.argv[1]))],indent=2))
    else:
        data=solve("4.300010","4.3000118")
        del data["window"]
        print(json.dumps(data,indent=2))
