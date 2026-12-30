"""Two checks on the signed shifts selected by the optimization."""
import json
import sys
from fractions import Fraction as F
from nearest import D, SIGN, J, P, signed, ordinary, reg, initial
from operator_cf import prove
from optimal import data, extra, MID, T

S=10**33


def peaks(rows):
    def transform(c,x,past):
        n,d=(SIGN[c]*S*S,D[c]*S+x) if past else (S*S,D[c]*S+SIGN[c]*x)
        assert d>0
        return n//d,-((-n)//d)
    edges=[(i,c,j) for i,row in enumerate(rows) for c,j in enumerate(row) if j>=0]
    def sides(past):
        v=[tuple(int(x*S) for x in (P if past else J))]*len(rows)
        for _ in range(70):
            w=[[] for _ in rows]
            for i,c,j in edges:
                if past:
                    i,j=j,i
                for z in v[j]:
                    w[i].extend(transform(c,z,past))
            v=[(min(p),max(p)) for p in w]
        return v
    p,q=sides(True),sides(False)
    return max(D[c]*S+p[i][1]+max(SIGN[c]*z for z in q[j]) for i,c,j in edges)


def verify(n,second):
    start,_=data(n)
    bans=start|extra(n)
    g=signed(bans)
    reg.connected(g)
    assert all(any(r[x]==i for i,r in enumerate(g)) for x in [0,1])
    rows=ordinary(bans)
    h=list(reg.paths(rows))
    l=max(u[0] for u in h)
    z=max(u[1] for u in h)
    tag=l*10**18//1
    assert tag<l*10**18<z*10**18<tag+1
    assert z<F("4.099991") and l<=F(peaks(g),S)<z+F(1,10**24)
    res=dict(n=n,forbidden=sorted(bans),signed=len(g),
             signed_edges=sum(j>=0 for r in g for j in r),
             ordinary=len(rows),maximum_floor_18=tag,upper_33=peaks(g))
    for sign,label in [(1,"lower"),(-1,"upper")]:
        t=F(MID[n]-sign,T)
        f=prove(g,t,sign,15,142)
        assert f
        res[label]=f
        if second:
            res["regular_"+label]=reg.poly.test(rows,t,sign,31,214)
    return res


if __name__=="__main__":
    initial()
    groups=sorted(MID)
    if sys.argv[1:]:
        groups=[int(i) for i in sys.argv[1:]]
    print(json.dumps([verify(k,True) for k in groups],indent=2))
