"""Find a uniform small bridge/gap upper bound at a hub cylinder.

An upper bound for the Newhouse thickness of each full tail set (not arbitrary
subsets). Compute genuine gaps between adjacent cylinders and only use a
neighbor gap when its size stays >= target across all shape values.
"""
from blend import A,B
from chart import Chart
from language import cf_matrix,cf_apply,cf_outer
from fractions import Fraction as F
import bisect,json,sys
from pathlib import Path

def bounds(bans,depth):
    C=Chart(tuple(bans),1,1,'1',memory=1)
    hub=C.index[C.key((2,)*20)]
    lg=C.lg
    states=[lg.scan(w) for w in C.reps]
    ends=[tuple(cf_outer(lg.extremal_tail(p,low).digits(70)) for low in (True,False)) for p in states]
    gaps=[]
    def edge(w,i):
        f=cf_matrix(w)
        low,hi=ends[i]
        x=sorted((sorted(cf_apply(f,t) for t in low),sorted(cf_apply(f,t) for t in hi)))
        return tuple(map(tuple,x))
    def visit(w,i,n):
        kids=sorted([(edge(w+(d,),j),w+(d,),j) for d,j in enumerate(C.edges[i],1) if j>=0])
        for (a,u,j),(b,v,k) in zip(kids,kids[1:]):
            # gap (a.max,b.min). Store endpoint enclosures.
            gaps.append((a[1],b[0],u,v))
        if n:
            for a,u,j in kids:visit(u,j,n-1)
    visit((),hub,depth-1)
    # sorted exact enclosure midpoints, sizes for r=.414.
    def p(x,r):return x/(1+r*x)
    r=F(2,5)
    def lo(g):return p(g[1][0],r)-p(g[0][1],r)
    seq=sorted(gaps,key=lambda g:g[0][0])
    order=sorted(range(len(seq)),key=lambda i:lo(seq[i]),reverse=True)
    cuts=[]; best=(1000,None)
    for i in order:
        g=seq[i]; idx=bisect.bisect_left(cuts,i)
        # If one known larger gap lies to right/left, a bridge cannot go beyond it.
        for j in cuts[max(0,idx-1):idx+1]:
            h=seq[j]; # endpoints denoted a,b,c,d (non-overlap).
            # Cross-ratio expression of p_r difference:
            # ratio(length[x,y]/length[u,v]) = (y-x)/(v-u) * ((1+r*u)(1+r*v))/((1+r*x)(1+r*y)).
            # uniform max over r in [0,1] via interval factors (sharper if ordered).
            # Candidate h must be uniformly >= g. use independent interval boxes r subdiv.
            def ratio(bridge,gap,reverse=False):
                (a,b),(c,d)=bridge,gap
                l=(b[1]-a[0])/(d[0]-c[1])
                # numerator (1+r*c)(1+r*d), denominator (1+r*a)(1+r*b)
                vals=[]
                for z in range(20):
                    u,v=F(z,20),F(z+1,20)
                    vals.append(l*(1+v*c[1])*(1+v*d[1])/((1+u*a[0])*(1+u*b[0])))
                return max(vals)
            # larger-gap guarantee via upper g/h.
            if ratio((g[0],g[1]),(h[0],h[1]))>=1:continue
            bridge=(h[1],g[0]) if j<i else (g[1],h[0])
            u=ratio(bridge,(g[0],g[1]))
            if u<best[0]:best=(u,(g,h,j<i))
        cuts.insert(idx,i)
    if best[1] is None:return {'n':len(gaps),'failure':True}
    u,(g,h,side)=best
    # Both gap endpoints are actual extrema of adjacent infinite cylinders.
    return {'n':len(gaps),'bound':str(u),'float':float(u),'gap_words':[''.join(map(str,w)) for w in g[2:]],'other_words':[''.join(map(str,w)) for w in h[2:]],'other_left':side}
if __name__=='__main__':
    for b,n in [(A,'A'),(B,'B')]:
        print(n,bounds(b,int(sys.argv[1])),flush=True)
