"""Independent greedy endpoints and interval merging for the reported pairs."""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("enable assertions")
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-20-levels"))
import levels

g,o=levels.graph(levels.words("cp35"))
assert len(g)==128 and o==75
forward=[[(k,j) for k,j in enumerate(r,1) if j>=0] for r in g]
reverse=[[(k,i) for i,r in enumerate(g) for k,j in enumerate(r,1) if j==a]
         for a in range(len(g))]
S=1<<75


@lru_cache(None)
def extreme(i,past,upper):
    v={i}
    digits=[]
    arcs=reverse if past else forward
    for _ in range(105):
        k=(min if upper else max)(n for u in v for n,j in arcs[u])
        digits.append(k)
        v={j for u in v for n,j in arcs[u] if n==k}
        upper=not upper
    lo,hi=F(0),F(1)
    for d in reversed(digits):
        lo,hi=1/(d+hi),1/(d+lo)
    assert (hi-lo)*S<1
    return lo


def narrow(i):
    r=extreme(i,True,False)
    def point(x):
        return r*r*x/(1+r*x)
    return point(extreme(i,False,True))-point(extreme(i,False,False))


def draw(u,k,n,forced=False):
    r=extreme(100,True,False) if forced else None
    def f(M,z):
        a,b,c,d=M
        x=(a*z+b)/(c*z+d)
        if forced:
            x=r*r*x/(1+r*x)
        return int(x*S)
    def more(M,q):
        a,b,c,d=M
        return b,a+q*b,d,c+q*d
    pad=S>>(k+2*n+1)
    i=100 if forced else o
    M=(1,0,0,1)
    for ch in u:
        assert M[-1]<(1<<n)
        i=g[i][int(ch)-1]
        assert i>=0
        M=more(M,int(ch))
    assert M[-1]>=(1<<n)
    # The common error bound is 5 ticks by the derivative comparison.
    seg=[]
    def walk(M,i):
        x,y=sorted(f(M,extreme(i,False,t)) for t in (False,True))
        if y-x+10<=2*pad:
            seg.append((x-pad,y+pad))
        else:
            for q,j in forward[i]:
                walk(more(M,q),j)
    walk(M,i)
    seg.sort()
    ans=[]
    for x,y in seg:
        if ans and x+10<=ans[-1][1]:
            ans[-1]=(ans[-1][0],y)
        else:
            ans.append((x,y))
    return ans,ans[-1][1]-ans[0][0]-2*pad


def total(xs,ys):
    # Merge balanced groups, only storing component endpoints.
    def use(l,r):
        if r-l==1:
            a,b=xs[l]
            z=[(a+x,b+y) for x,y in ys]
        else:
            m=(l+r)//2
            v,w=use(l,m),use(m,r)
            z=v+w
            z.sort()
        a,b=z[0]
        out=[]
        for p,q in z[1:]:
            if p>b:
                assert p-b>20
                out.append((a,b))
                a,b=p,q
            elif q>b:
                # If an ambiguous overlap is met, fall back on a fresh
                # enclosure instead of accepting it.
                assert b-p>=20
                b=q
        out.append((a,b))
        return out
    return max(y-x for x,y in use(0,len(xs)))


def check(file,special=False):
    tests=0
    for line in (HERE/file).read_text().splitlines():
        v=line.split()
        n,k,_,_,sign=map(int,v[:5])
        for j in (9,15):
            a,b=map(int,(v[j],v[j+3]))
            u,w=v[j+1:j+3]
            assert [u,w]==v[j+4:j+6]
            left,d=draw("" if special else u,k,n,special)
            right,e=draw("" if special else w,k,n,special)
            if sign<0:
                right=[(-y,-x) for x,y in reversed(right)]
            z=total(left,right)
            den=max(d,e) if j==15 else S>>(2*n)
            assert a*(den+10)<(z-20)*10**12,(v,j,z,den,a,len(left),len(right))
            assert (z+20)*10**12<b*(den-10),(v,j,z,den,b,len(left),len(right))
            tests+=1
            if special:
                break
    return tests


if __name__=="__main__":
    x,y=sorted((narrow(i),i) for i in range(128))[:2]
    assert (x[1],y[1])==(100,32)
    print("hulls",int(x[0]*10**16),int(y[0]*10**16),flush=True)
    print("at reported pairs",check("windows.txt"),flush=True)
    print("narrow pair",check("critical.txt",True))
