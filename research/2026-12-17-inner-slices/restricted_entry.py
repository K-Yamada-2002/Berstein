"""Compare fixed entries with the unrestricted finite-error finder."""
from functools import lru_cache
from fractions import Fraction as F
from hashlib import sha256
import json
import sys
import repair as r
import entry_global as outer
import independent_witness as v
from inner import G, cf, ctx, end, mul, shift

@lru_cache(60000)
def side(i,w):
    low=len(w[3:])%2==0
    a=[]
    for small in (low,not low):
        y=shift(G,cf(w[3:],end(ctx(w),small)),G)
        l,u=mul(outer.Q,y) if i else y
        a.append((l*r.UNIT//1,-(-u*r.UNIT//1)))
    return a

def spans(pair): return tuple(side(i,w) for i,w in enumerate(pair))

def attempt(tag,xy,e):
    sign=1 if int(tag[0])%2 else -1
    lo,hi=map(F,('.00229','.006'))
    start,stop=((-hi,-lo) if sign<0 else (lo,hi))
    root=tuple('111'+x for x in xy)
    step=int(e*r.UNIT)
    pos=int(start*r.UNIT)
    out=[]
    while pos<stop*r.UNIT:
        t=pos+3*step//4
        try:
            pair=r.near(t,root,spans,step)
        except (IndexError,RuntimeError):
            # Separate a finder failure from a supported negative statement.
            h=F(t,r.UNIT)
            l,u=(h-e)*outer.S//1,-(-(h+e)*outer.S//1)
            classification=outer.check(xy,l,u,64,100000)
            return {'tag':tag,'epsilon':str(e),'first_target':str(h),
                    'witness_prefix':len(out),'outer_check':classification}
        (l,h),(u,w)=(x[0] for x in spans(pair))
        if h+w-step>pos or l+u<pos:
            return {'tag':tag,'epsilon':str(e),'status':'progress failed',
                    'first_target':str(F(t,r.UNIT)),'witness_prefix':len(out)}
        pos=l+u+step
        out.append(pair)
    # Separate arithmetic from the finder, and sort instead of replaying it.
    v.Q=outer.Q
    assert all(w.startswith(root[0]) and z.startswith(root[1]) for w,z in out)
    values=sorted(v.tang(w[3:],z[3:]) for w,z in out)
    x=start
    for l,h in values:
        if h-e<=x: x=max(x,l+e)
    assert x>=stop
    ds=sha256()
    for w,z in out: ds.update(f'{w}/{z}\n'.encode())
    return {'tag':tag,'epsilon':str(e),'witnesses':len(out),'sha256':ds.hexdigest()}

if __name__=='__main__':
    e=F(sys.argv[1]) if len(sys.argv)>1 else F('2e-6')
    checks={**dict(outer.enumerate_roots(-1)),**dict(outer.enumerate_roots(1))}
    for t in (sys.argv[2:] or ('2/21','4/12','4/21','3/21')):
        print(json.dumps(attempt(t,checks[t],e)),flush=True)
