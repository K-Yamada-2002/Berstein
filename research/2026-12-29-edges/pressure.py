"""Integer upper pressure tests at 7/11 and polynomial certificates near each winner."""
from functools import lru_cache
from math import comb
import sys

from trimgraph import F, HERE, EDGES
sys.path.insert(0,str(HERE.parent/"2026-12-20-fiber"))
from transfer import verify, expansion, UNIT

Q = 1<<31


@lru_cache(None)
def grid(n):
    def weight(x):
        # Round Q*x^(14/11) up. Comparison is on positive integers.
        t = Q**11 * x.numerator**14
        u = x.denominator**14
        lo,hi = 0,Q
        while lo+1<hi:
            m = (lo+hi)//2
            if u*m**11<t:
                lo = m
            else:
                hi = m
        assert (hi-1)**11*u<t<=hi**11*u
        return hi
    rows = []
    for d in (1,2,3):
        line = []
        for a in range(n+1):
            y = 1/(d+F(5*n+11*a,20*n))
            z = (20*y-5)*n/11
            i = min(n-1,int(z))
            assert 0<=i<n and i<=z<=i+1
            q = weight(y)
            f = -(-(q*(i+1-z))//1)
            g = -(-(q*(z-i))//1)
            assert type(f) is int and type(g) is int
            line.append((i,f,g))
        rows.append(line)
    return rows


def upper(use,n=12,steps=24):
    # Convexity justifies using interpolation to majorize the next
    # exact power of the operator. Stop on a strict vector inequality.
    rows = grid(n)
    graph = [[] for _ in range(34)]
    for x in use:
        i,d,j = EDGES[x]
        graph[i].append((j,rows[d-1]))
    live = [i for i in range(34) if graph[i]]
    v = {i:[Q]*(n+1) for i in live}
    for t in range(1,steps+1):
        nxt = {}
        for i in live:
            a = [Q-1]*(n+1)
            for j,row in graph[i]:
                u = v[j]
                for b,(k,f,g) in enumerate(row):
                    a[b] += f*u[k]+g*u[k+1]
            nxt[i] = [u//Q for u in a]
        if all(y<x for i in live for x,y in zip(v[i],nxt[i])):
            return t
        if all(y>=x for i in live for x,y in zip(v[i],nxt[i])):
            return 0
        v = nxt
    return 0


def compact(use):
    live = sorted({EDGES[x][0] for x in use})
    edges = [[-1,-1,-1] for _ in live]
    for x in use:
        i,d,j = EDGES[x]
        edges[live.index(i)][d-1] = live.index(j)
    return edges


def propose(edges,s,m=34,rounds=85):
    # Discovery only. Make the polynomial reproducible using integer
    # power iteration at the midpoint. No convergence claim is needed.
    mats = []
    for h in (3,5,7):
        coeff = expansion(h,2*s,m)
        mats.append([[sum(comb(j,k)*coeff[k][0][t][0] for k in range(j+1))
                      for j in range(m+1)] for t in range(m+1)])
    v = [[UNIT]+[0]*m for row in edges]
    for _ in range(rounds):
        z = []
        for row in edges:
            x = [0]*(m+1)
            for j,mat in zip(row,mats):
                if j<0:
                    continue
                for k,a in enumerate(mat):
                    x[k] += sum(u*y for u,y in zip(a,v[j]))
            z.append([j//UNIT for j in x])
        v = z
    return v


def bracket(use,lo):
    edges = compact(use)
    hi = lo+F(1,10**13)
    p = propose(edges,(lo+hi)/2)
    return dict(lower=verify(edges,p,lo,True),upper=verify(edges,p,hi,False))
