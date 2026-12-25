"""Sufficient-condition control: upper bound Newhouse thickness of fixed arms."""
from functools import lru_cache
from itertools import product
from fractions import Fraction as F
import json
import entry_global as atlas
import independent_witness as v

@lru_cache(90000)
def endpoints(w):
    c=('111'+w)[-v.N:]
    assert v.legal('111'+w)
    lo=(len(w)%2==0)
    return tuple(v.turn(tuple(F(x,v.S) for x in v.cf(w+v.continuation(c,p))))
                 for p in (lo,not lo))

def all_gaps(w,maxdepth):
    todo=[w]; gaps=[]
    while todo:
        s=todo.pop()
        if len(s)>=len(w)+maxdepth: continue
        kids=atlas.children(s)
        if len(s)%2==0: kids=kids[::-1]
        for a,b in zip(kids,kids[1:]):
            l=endpoints(a)[1]; r=endpoints(b)[0]
            assert l[1]<r[0]
            gaps.append((l,r,a,b))
        todo.extend(kids)
    gaps.sort(key=lambda g:g[0][0])
    return gaps

def bound(w,maxdepth=6):
    # If the neighboring gap is at least as large, the bridge is no longer
    # than the separation. If uncertain, don't use it. Affine scaling cancels.
    gaps=all_gaps(w,maxdepth)
    L,R=endpoints(w)
    minima=[]
    for j,(l,r,a,b) in enumerate(gaps):
        low,high=r[0]-l[1],r[1]-l[0]
        dl,dr=l[1]-L[0],R[1]-r[0]
        wa,wb='left boundary','right boundary'
        for g in gaps[max(0,j-32):j][::-1]:
            if g[1][0]-g[0][1]>=high:
                dl=l[1]-g[1][0]; wa='/'.join(g[2:]); break
        for g in gaps[j+1:j+33]:
            if g[1][0]-g[0][1]>=high:
                dr=g[0][1]-r[0]; wb='/'.join(g[2:]); break
        assert min(dl,dr)>=0
        minima.append((min(dl,dr)/low,a+'/'+b,wa if dl<=dr else wb))
    q,g,stop=min(minima)
    return {'prefix':w,'tested_gaps':len(gaps),'gap':g,'stop':stop,
            'upper':str(F(-(-q*1000000//1),1000000))}

if __name__=='__main__':
    tags=('2/21','4/12','4/21','3/21')
    roots={**dict(atlas.enumerate_roots(-1)),**dict(atlas.enumerate_roots(1))}
    for tag in tags:
        a,b=map(bound,roots[tag])
        q=F(a['upper'])*F(b['upper'])
        print(json.dumps(dict(tag=tag,left=a,right=b,product_upper=str(q))))
