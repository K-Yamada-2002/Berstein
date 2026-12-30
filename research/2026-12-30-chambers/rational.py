"""Check a rational displacement by direct branching, with no endpoint arithmetic."""
import sys
from pathlib import Path
from fractions import Fraction as F

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-30-duality"))
from images import model

if not __debug__:
    raise SystemExit("assertions required")

T=47398530939656
U=125437387812413
V=-45985888530816
Q=10**15


def check(name):
    g,o=model(name)
    assert 2*T*T+U*U+V*V<149474016724132**2
    def cell(i,a,b,c,d):
        p=F(a+4*b,c+4*d)
        q=F(4*a+5*b,4*c+5*d)
        return i,a,b,c,d,min(p,q),max(p,q)

    def children(u):
        i,a,b,c,d=u[:5]
        for k,j in enumerate(g[i],1):
            if j>=0:
                yield cell(j,b,a+k*b,d,c+k*d)

    def test(x,y):
        return (Q+T)*x+U-(Q-T+V*x)*y

    nodes=0
    depth=0
    margin=F(1)
    def walk(a,b,n):
        nonlocal nodes,depth,margin
        nodes+=1
        depth=max(depth,n)
        l,r=a[-2:]
        t,u=b[-2:]
        d=max(test(l,u),-test(r,t))
        if d>0:
            margin=min(margin,d/Q)
            return
        assert n<70
        if r-l>u-t:
            for c in children(a): walk(c,b,n+1)
        else:
            for c in children(b): walk(a,c,n+1)
    root=cell(o,1,0,0,1)
    walk(root,root,0)
    assert margin>F(1,10**12)
    return nodes,depth,int(margin*Q)


if __name__=="__main__":
    for name in ("cp35","nine"):
        print(name,*check(name))
