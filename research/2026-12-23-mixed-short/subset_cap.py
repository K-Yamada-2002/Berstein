"""Upper bound for any Cantor subset from the first digit split.

Enlarge each occupied child to its whole hull: the actual gap is at least
the hull gap, and a bridge cannot pass the full hull of the chosen group.
At the first nontrivial split a subset occupies >=2 digits in one state.
"""
from blend import A,B
from chart import Chart
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from language import cf_outer
import json

def run(bans):
    c=Chart(tuple(bans),1,1,'1',memory=1)
    lg=c.lg
    def ext(i,minimize):return cf_outer(lg.extremal_tail(lg.scan(c.reps[i]),minimize).digits(70))
    ends=[(ext(i,True),ext(i,False)) for i in range(c.n)]
    def f(d,x):return 1/(d+x)
    def p(r,x):return x/(1+r*x)
    records=[]
    for i,row in enumerate(c.edges):
        kids=[(d, (f(d,ends[j][1][1]),f(d,ends[j][1][0])),(f(d,ends[j][0][1]),f(d,ends[j][0][0]))) for d,j in enumerate(row,1) if j>=0]
        kids=kids[::-1]
        for k in range(2,len(kids)+1):
            for ss in combinations(kids,k):
                # Actual subset child extremes may be farther from neighboring
                # child than these endpoints; each gap gets ratio <= hull.
                all_lo=ss[0][1][0];all_hi=ss[-1][2][1]
                best=F(0)
                for n in range(200):
                    rl,rh=F(n,200),F(n+1,200)
                    limits=[]
                    for u,v in zip(ss,ss[1:]):
                        L=u[2][1];R=v[1][0]
                        den=R-L
                        assert den>0
                        # Left ratio (L-all_lo)/(R-L)*(1+r*R)/(1+r*all_lo), increasing r.
                        left=(L-all_lo)/den*(1+rh*R)/(1+rh*all_lo)
                        # Right ratio (all_hi-R)/(R-L)*(1+r*L)/(1+r*all_hi), decreasing r.
                        right=(all_hi-R)/den*(1+rl*L)/(1+rl*all_hi)
                        limits.append(min(left,right))
                    best=max(best,min(limits))
                records.append((best,i,''.join(str(z[0]) for z in ss)))
    results=sorted(records,reverse=True)
    assert results[0][0]<F("0.806")
    return [{'state':''.join(map(str,c.reps[i])),'digits':ss,'bound':float(b),'exact':str(b)} for b,i,ss in results[:15]]
if __name__=='__main__':
    print(json.dumps({'A':run(A),'B':run(B)},indent=2))
