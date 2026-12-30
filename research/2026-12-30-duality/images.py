"""Outward and inward intervals for thickened cylinders of one Cantor set."""
import sys
from pathlib import Path
import json

if not __debug__:
    raise SystemExit("enable assertions")
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-29-diagonal"))
from threshold import graph

BITS=55
Q=1<<BITS
UNIT=1<<100


def model(name):
    if name=="cp35":
        bans=json.loads((HERE.parent/"2026-12-20-width"/"maxima.json").read_bytes())[name]["bans"]
    else:
        path=HERE.parent/"2026-12-29-returns"/"reversals.json"
        bans=json.loads(path.read_bytes())["graphs"][name]["bans"]
    return graph(bans)


def hulls(g):
    # Hull endpoints are extrema over nonempty finite outgoing sets.
    # Each entry is (lower bound on minimum, upper bound on maximum).
    v=[(UNIT//4,(4*UNIT+4)//5)]*len(g)
    for _ in range(74):
        w=[]
        for row in g:
            lo=min(UNIT**2//(d*UNIT+v[j][1]) for d,j in enumerate(row,1) if j>=0)
            hi=max(-((-UNIT**2)//(d*UNIT+v[j][0])) for d,j in enumerate(row,1) if j>=0)
            w.append((lo,hi))
        v=w
    # Check inner endpoint bounds using two simultaneous upper/lower pairs.
    t=[((UNIT//4,(4*UNIT+4)//5),)*2]*len(g)
    for _ in range(74):
        def image(d,j,bit):
            a,b=t[j][1-bit]
            return UNIT**2//(d*UNIT+b),-((-UNIT**2)//(d*UNIT+a))
        def group(row):
            ans=[]
            for bit,op in enumerate((min,max)):
                a=[image(d,j,bit) for d,j in enumerate(row,1) if j>=0]
                ans.append(tuple(op(x[k] for x in a) for k in (0,1)))
            return tuple(ans)
        t=list(map(group,g))
    assert all(ll==lo and hh==hi and 0<=lh-ll<1024 and 0<=hh-hl<1024
               for ((ll,lh),(hl,hh)),(lo,hi) in zip(t,v))
    return v


def bounds(m,h):
    a,b,c,d=m
    def evalat(t):
        return Q*(a*t+b*UNIT)//(c*t+d*UNIT)
    x,y=map(evalat,h)
    # Each exact endpoint is within two ticks, by the derivative bound.
    return min(x,y),max(x,y)


def nextstep(g,i,m):
    a,b,c,d=m
    for k,j in enumerate(g[i],1):
        if j>=0:
            yield str(k),j,(b,a+k*b,d,c+k*d)


def stop(g,i,m,word,q):
    if m[-1]>=q:
        yield i,m,word
        return
    for c,j,p in nextstep(g,i,m):
        yield from stop(g,j,p,word+c,q)


def spans(g,h,i,m,pad):
    a,b=bounds(m,h[i])
    if b-a+4<=2*pad:
        # The extreme points alone suffice to fill the padded hull.
        yield a-pad,b+pad
        return
    for _,j,p in nextstep(g,i,m):
        yield from spans(g,h,j,p,pad)


def runs(seq):
    # Work first with intervals reduced by two ticks at both ends.
    # Restore the two ticks after merging to retain common endpoint errors.
    u=[]
    for x,y in sorted(seq):
        assert y-x>4
        if u and x+4<=u[-1][1]:
            u[-1][1]=max(u[-1][1],y)
        else:
            u.append([x,y])
    return u


def data(name,n,k):
    assert 0<=n<=15 and k>=2 and 2*n+k<=37
    g,o=model(name)
    h=hulls(g)
    base=list(stop(g,o,(1,0,0,1),"",1<<n))
    pad=Q>>(2*n+k+1)
    for i,m,w in base:
        a,b=bounds(m,h[i])
        v=runs(spans(g,h,i,m,pad))
        assert v[0][0]==a-pad and v[-1][1]==b+pad and b>a+4
        yield w or ".",b-a,v


if __name__=="__main__":
    name=sys.argv[1]
    for spec in sys.argv[2:]:
        n,k=map(int,spec.split(","))
        rows=list(data(name,n,k))
        print(n,k,len(rows),sum(len(v) for _,_,v in rows))
        for w,d,v in rows:
            print(w,d,len(v),*(t for seg in v for t in seg))
