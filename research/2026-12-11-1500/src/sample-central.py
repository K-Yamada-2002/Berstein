"""Deterministic central-height padded witnesses in a guarded marked shift."""
import argparse,json
from functools import cache
from fractions import Fraction as F
import hashlib
from time import monotonic
from guard_frontier import B,L,R,I,interval,envelope
def search(bs,a,b,K,budget):
    A='123'; B1=B+bs
    W=sorted({w[:k] for w in B1 for k in range(len(w))},key=lambda w:(-len(w),w))
    W=[w for w in W if not any(z in w for z in B1)]
    @cache
    def state(w):return next(q for q in W if w.endswith(q))
    G={p:[(d,state(p+d),False) for d in A if not any(z in p+d for z in B1)] for p in W}
    while any(not x for x in G.values()):
        Q=set(p for p,v in G.items() if v)
        G={p:[x for x in G[p] if x[1] in Q] for p in Q}
    E=envelope(G,62)
    @cache
    def tail(p):
        seen=set()
        while p not in seen:
            seen.add(p)
            q=next((q for d,q,_ in G[p] if d=='2'),None)
            if q is None:return False
            p=q
        return True
    D=10**31
    r=__import__('math').isqrt(2*D*D)
    P=((r-D)*I//D,-(-((r+1-D)*I)//D))
    @cache
    def box(w,s):return interval(w,E[s])
    @cache
    def point(w):return interval(w,P)
    assert all(not any(z in w for z in B1) for w in (L,R))
    a*=I;b*=I
    assert a.denominator==b.denominator==1
    a,b=int(a),int(b)
    def vertex(r):return (r-a)*K//(b-a)
    found={};Q=[(L,state(L),R,state(R))];checks=0;lenmax=0
    # Fenwick for finding if a candidate hull intersects a missing bin.
    bit=[0]*(K+1)
    def pref(k):
        s=0
        while k>0:s+=bit[k];k-=k&-k
        return s
    while Q and checks<budget and len(found)<K:
        l,p,r,q=Q.pop();checks+=1
        xl,xu=box(l,p);yl,yu=box(r,q); lo=3*I+xl+yl;hi=3*I+xu+yu
        low=max(0,vertex(lo));high=min(K-1,vertex(hi))
        if low>high or pref(high+1)-pref(low)==high-low+1:continue
        if tail(p) and tail(q):
            x,y=point(l);z,t=point(r);l0,h0=3*I+x+z,3*I+y+t
            f=vertex(l0)
            if f==vertex(h0) and 0<=f<K and f not in found and (l0-a)*K>f*(b-a) and (h0-a)*K<(f+1)*(b-a):
                found[f]=(l,r)
                lenmax=max(lenmax,len(l)+len(r))
                i=f+1
                while i<=K:bit[i]+=1;i+=i&-i
        # Do not let one atomic cylinder trap DFS indefinitely before
        # its other branch is visited; it is incomplete when capped.
        if len(l)+len(r)<74:
            if xu-xl>=yu-yl:Q.extend((l+d,z,r,q) for d,z,_ in G[p])
            else:Q.extend((l,p,r+d,z) for d,z,_ in G[q])
    return dict(bans=bs,bins=K,window=[str(F(a,I)),str(F(b,I))],checked=checks,pending=len(Q),
                found=len(found),maxlen=lenmax,witness=[(i,*found[i]) for i in sorted(found)])
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('a',type=F);p.add_argument('b',type=F)
    p.add_argument('n',type=int);p.add_argument('budget',type=int);p.add_argument('bans',nargs='*')
    a=p.parse_args();t=monotonic();j=search(a.bans,a.a,a.b,a.n,a.budget)
    j['wall']=monotonic()-t;print(json.dumps(j,separators=(',',':')))
