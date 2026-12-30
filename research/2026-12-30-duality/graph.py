"""Hypotheses of the two relative contact tests. No test for (H) itself."""
from pathlib import Path
from fractions import Fraction as F
import json
import sys

if not __debug__:
    raise SystemExit("enable assertions")
HERE=Path(__file__).resolve().parent
NEAR=HERE.parent/"2026-12-30-nearest"
sys.path[:0]=[str(NEAR),str(HERE.parent/"2026-12-29-diagonal")]
import nearest as a
import threshold
from itertools import product


def check_graph(g,digits):
    a.reg.connected(g)
    loops=[]
    for c in digits:
        v=[i for i,r in enumerate(g) if r[c]==i]
        assert v
        loops.append(v)
    return dict(states=len(g),edges=sum(j!=-1 for r in g for j in r),loops=loops)


def symmetric(bans):
    assert set(bans)=={w[::-1] for w in bans}
    assert all("3" in w for w in bans)
    g,o=threshold.graph(bans)
    st=check_graph(g,(0,1))
    k=max(map(len,bans))
    v=set(range(len(g)))
    for _ in range(k):
        v={g[i][1] for i in v if g[i][1]>=0}
    assert v=={o}
    return dict(words=len(bans),padding=k,hub=o,**st)


def unsigned():
    d=HERE.parent/"2026-12-29-returns"
    sets={k:v["bans"] for k,v in json.loads((d/"reversals.json").read_bytes())["graphs"].items()}
    from_path=HERE.parent/"2026-12-20-width"/"maxima.json"
    sets["cp35"]=json.loads(from_path.read_bytes())["cp35"]["bans"]
    result={k:symmetric(bans) for k,bans in sorted(sets.items())}
    assert result["cp35"]["states"]==128
    return result


def nearest():
    out=[]
    for name in ("winners","outer"):
        for v in json.loads((NEAR/(name+".json")).read_bytes()):
            bans=frozenset(v["forbidden"])
            signed=name=="winners"
            g=a.signed(bans) if signed else a.reg.graph(bans)
            st=check_graph(g,(0,1) if signed else (1,2))
            assert len(g)==v["signed" if signed else "states"]
            out.append(dict(model=name,n=v["n"],**st))
    assert len(out)==14
    return out


def matrices():
    # Verify the sign conventions on a spanning set of matrix entries
    # and rational samples. These are regression tests for the identities.
    count=0
    def act(M,x):
        u,v,c,d=M
        return (u*x+v)/(c*x+d)
    def tran(M):
        u,v,c,d=M
        return (u,c,v,d)
    def dot(M,N):
        u,v,c,d=M
        p,q,y,z=N
        return u*p+v*y,u*q+v*z,c*p+d*y,c*q+d*z
    def pref(x,r):
        return x/(1+r*x)
    def J(x):
        return -1/x
    def twodigit(M):
        u,v,c,d=M
        det=u*d-v*c
        assert abs(det)==1 and d>0
        z=dot((d,-v,-c,u),(0,-1,1,0))
        assert z==dot((0,-1,1,0),tran(M))
        for r,x in product((F(-1,8),F(2,5)),(F(1,3),F(3,7))):
            p=act(tran(M),r)
            y=pref(act(M,x),r)
            assert y==pref(act(M,F(0)),r)+det*pref(x,p)/(d+r*v)**2
            if p:
                assert act(M,J(p))==J(r)
    for fam in ([(0,1,1,i) for i in (1,2,3)],
                [(0,1,e,d) for e,d in zip(a.SIGN,a.D)]):
        for pair in product(fam,repeat=2):
            m=dot(*pair)
            for n in (m,tran(m)):
                twodigit(n)
                count+=1
    return count


if __name__=="__main__":
    a.initial()
    print(json.dumps(dict(symmetric=unsigned(),two_tests=nearest(),
                          matrix_cases=matrices()),indent=2))
