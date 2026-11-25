"""Independent Fraction replay of the 4.1 witness-fiber dimension upper bound."""
from collections import deque
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import gcd
import json, sys
J=(Q(2637,10000),Q(3957,5000))
D='123'
T=(-10,11,0,10)
A='12123121231211'
B='2123313312111'
W9=['131','2313','3132','23121','12132','22312','21322','21323','32312']
I=(1,0,0,1)
def dig(d): return (0,1,1,int(d))
def mul(m,n):
    a,b,c,d=m; e,f,g,h=n
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def inv(m):
    a,b,c,d=m
    return (d,-b,-c,a)
def app(m,x): return (m[0]*x+m[1])/(m[2]*x+m[3])
def canonical(m):
    g=gcd(*m)
    if next(x for x in m if x)!=abs(next(x for x in m if x)):g=-g
    return tuple(x//g for x in m)
def Mat(w):
    a=I
    for d in w:a=mul(a,dig(d))
    return a
assert all(J[0]<=app(dig(d),x)<=J[1] for d in D for x in J)
@lru_cache(None)
def edge_extreme(w,low):
    return sorted(app(Mat(w),x) for x in J)[not low]
def forbidden(w):
    return any(edge_extreme(w[:i][::-1],True)+edge_extreme(w[i+1:],True)>Q(11,10)
               for i,d in enumerate(w) if d=='3')
def chart(R,left="",right="",necessary=True,use_hull=True):
    # Recheck that every supplied forbidden word is a globally necessary ban.
    assert len(set(R))==len(R) and (not necessary or all(forbidden(w) for w in R)), 'invalid necessary rule'
    S=sorted({''}|{w[:i] for w in R for i in range(len(w))},key=lambda w:(-len(w),w))
    def legal(w): return not any(v in w for v in R)
    @lru_cache(None)
    def phi(w): return next(s for s in S if w.endswith(s))
    N={s:{d:phi(s+d) for d in D if legal(s+d)} for s in S}
    live=set(S)
    while True:
        allowed={s for s in live if any(t in live for t in N[s].values())}
        if allowed==live:break
        live=allowed
    E={s:{d:t for d,t in N[s].items() if t in live} for s in live}
    H={}
    for x in E:
        if not use_hull: H[x]=J;continue
        def select(low):
            s=x;w=''
            for k in range(48):
                d=(max if (not k%2)==low else min)(E[s])
                w+=d;s=E[s][d]
            return edge_extreme(w,low)
        H[x]=(select(True),select(False))
    def valid(m,s,t):
        # Alternative complete interval intersection: partition at vertical
        # poles and the inverse images of the two target endpoint values.
        lo,hi=H[s]; L,U=H[t]
        a,b,c,d=m
        cuts={lo,hi}
        if c and lo<-Q(d,c)<hi:cuts.add(-Q(d,c))
        for y in (L,U):
            if a-c*y:
                x=(d*y-b)/(a-c*y)
                if lo<x<hi:cuts.add(x)
        cuts=sorted(cuts)
        def take(x):return c*x+d!=0 and L<=app(m,x)<=U
        pieces=[(x,y) for x,y in zip(cuts,cuts[1:]) if take((x+y)/2)]
        points=[(x,x) for x in cuts if take(x)]
        if not pieces and not points:return None
        # The interval-pair union is connected in these data; this matches
        # the policy in the producer without trusting any exported rows.
        whole=sorted(pieces+points)
        for k,z in enumerate(whole):
            if k: assert z[0]<=end
            end=max(end,z[1]) if k else z[1]
        x=(whole[0][0]+end)/2
        return abs(a*d-b*c)>=(c*x+d)**2
    V=[(phi(left),phi(right),canonical(mul(mul(inv(Mat(right)),T),Mat(left))))]; index={V[0]:0}; parse=[]
    pre={d:dig(d) for d in D}; pinv={d:inv(pre[d]) for d in D}
    for s,t,m in V:
        left=valid(m,s,t)
        assert left is not None
        links=[]
        for d,u in (E[s] if left else E[t]).items():
            v=(u,t,canonical(mul(m,pre[d]))) if left else (s,u,canonical(mul(pinv[d],m)))
            if valid(v[2],v[0],v[1]) is None:continue
            if v not in index:
                if len(V)>=30000: raise ValueError('graph incomplete: cap')
                index[v]=len(V);V.append(v)
            links.append((index[v],d,left))
        parse.append(links)
    passed=set(range(len(V)))
    while True:
        C={i for i in passed if any(j in passed for j,_,_ in parse[i])}
        if C==passed:break
        passed=C
    assert 0 in passed

    assert all(abs(m[0]*m[3]-m[1]*m[2])==100 for _,_,m in V)
    max_coeff=max(abs(c) for _,_,m in V for c in m)
    assert max_coeff<=30
    print(json.dumps(dict(rules=len(R),chart=len(V),live=len(passed),edges=sum(map(len,parse)),max_coeff=max_coeff)))
    return {i:[(j,d,left) for j,d,left in parse[i] if j in passed] for i in passed}

def pressure(G,which,p,q,BLOCK=16,STEPS=32):
    scale=10**8
    v=7914 if which=='lower' else 2637
    @lru_cache(None)
    def paths(i,n):
        if not n: return [(i,'','')]
        return [(k,d+a if l else a, b if l else d+b)
                for j,d,l in G[i] for k,a,b in paths(j,n-1)]
    @lru_cache(None)
    def den(w):
        _,_,c,d=Mat(w)
        return c*v+d*10000
    @lru_cache(None)
    def mass(n):
        # Solve m/scale ≤ (10^8/n)^(p/q) by exact powering.
        a,b=0,scale+1
        T=scale**q*10**(8*p)
        mul=n**p
        while a+1<b:
            c=(a+b)//2
            if c**q*mul<=T:a=c
            else:b=c
        return a if which=='lower' else a+1
    W={i:[(j,mass(den(a)*den(b))) for j,a,b in paths(i,BLOCK)] for i in G}
    w={i:1 for i in G}
    for _ in range(STEPS):
        w={i:sum(k*w[j] for j,k in W[i]) for i in G}
    peak=(min if which=='lower' else max)(w.values())
    denom=scale**STEPS
    passed=peak>denom if which=='lower' else peak<denom
    print(json.dumps(dict(bound=[p,q],which=which,block=BLOCK,steps=STEPS,
      ratio=float(Q(peak,denom)),passed=passed)))
    return passed

if __name__=='__main__':
    if sys.argv[1:]==['--negative-control']:
        # Unrestricted exact sums include extra paths. This deliberately
        # cannot establish the same upper dimension bound.
        assert not pressure(chart([]),'upper',13,50)
    else:
        assert not sys.argv[1:]
        R=json.load(open('necessary-9.json'))
        assert len(R)==25 and sorted(R)==sorted(w[::-1] for w in R)
        assert pressure(chart(R),'upper',13,50)
        assert pressure(chart(W9,A,B,necessary=False),'lower',11,50)
