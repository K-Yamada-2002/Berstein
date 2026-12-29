"""Verifies owner-generated finite witnesses without importing owner code.
Literal suffix automaton, independent integer CF recurrence; both-side exhaustive
finite graph for negative controls. Includes direct determinant lattice enumeration.
"""
from math import gcd,isqrt
from itertools import product
from collections import Counter,defaultdict,deque
from fractions import Fraction as F
from pathlib import Path
import json,gzip
P=Path(__file__).resolve().parent
cp=json.loads((P/'cp35-bans.json').read_text())
seed="131 21322 21323 2313 123121".split()
X=sorted(set(seed+[w[::-1] for w in seed]))
small="131 2132 2312 2313 3132".split()
assert len(X)==9 and len(cp)==41
assert all(any(s in w for s in small) for w in X+cp)
def mul(A,B):
    return tuple(sum(A[2*i+k]*B[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
def det(A):return A[0]*A[3]-A[1]*A[2]
def mat(w):
    p0,p1,q0,q1=1,0,0,1
    for z in w:
        a=int(z)
        p0,p1=p1,p0+a*p1
        q0,q1=q1,q0+a*q1
    return p0,p1,q0,q1
def adj(A):return A[3],-A[1],-A[2],A[0]
def signnorm(A):
    return A if next(i for i in A if i)>0 else tuple(-i for i in A)
def automaton(bans):
    suffix={""}|{w[:j] for w in bans for j in range(1,len(w))}
    def step(s,d):
        x=s+d
        if any(x.endswith(w) for w in bans):return None
        return max((v for v in suffix if x.endswith(v)),key=len)
    def run(s,w):
        for d in w:
            s=step(s,d)
            if s is None: return s
        return s
    start=run("","2"*max(map(len,bans)))
    assert start is not None and step(start,"2")==start
    edges={s:tuple((d,t) for d in "123" if (t:=step(s,d)) is not None) for s in suffix}
    return start,run,edges

def enumerate_all(m):
    n=m*m;r=n//10
    ans=set()
    # enumerate b,c,d instead of owner's a,b,c.
    for b,c,d in product(range(-r,r+1),range(-r,r+1),range(n-r,n+r+1)):
        a,rem=divmod(n*n+b*c,d)
        if not rem and abs(a-n)<=r and gcd(a,b,c,d)==1:ans.add((a,b,c,d))
    return ans

def positive():
    o,run,_=automaton(small)
    actual=defaultdict(set); maximum=0; count=Counter()
    for l in gzip.open(P/'witnesses.jsonl.gz','rt').read().splitlines():
        row=json.loads(l); m=row['m']; M=tuple(row['M'])
        assert det(M)==m**4 and gcd(*M)==1 and M not in actual[m]
        actual[m].add(M)
        (a,b),(u,v),(w,z)=row['words']
        i,j=run(o,a),run(o,b)
        assert i is not None and j is not None
        assert u and v and w and z
        # Independently verify complete literal state and exact relation.
        H=mul(adj(mat(b)),mul(M,mat(a)))
        assert abs(det(H))==m**4
        for x,y in ((u,v),(w,z)):
            assert run(i,x)==i and run(j,y)==j
            assert signnorm(mul(H,mat(x)))==signnorm(mul(mat(y),H))
        costs=[]
        for x,y in ((u,w),(v,z)):
            if x[0]!=y[0]:
                costs.append(max(((sum(mat(t)[2:]))**2-1).bit_length() for t in (x,y)))
        assert costs and min(costs)<=2437
        maximum=max(maximum,min(costs));count[m]+=1
    for m in range(1,15):assert actual[m]==enumerate_all(m)
    assert sum(count.values())==1137
    return dict(counts=dict(count),total=sum(count.values()),max_dimension_bits=maximum)

def corner(M):
    a,b,c,d=M
    values=[a*x+b-y*(c*x+d) for x in (F(1,4),F(4,5)) for y in (F(1,4),F(4,5))]
    return min(values)<=0<=max(values)

def DAG_negative(M,bans):
    n=isqrt(det(M));assert n*n==det(M)
    o,run,edges=automaton(bans)
    start=(signnorm(M),o,o)
    def successors(state):
        H,i,j=state
        for d,t in edges[i]:
            _=signnorm(mul(H,mat(d)))
            if max(map(abs,_))<=32*n and corner(_): yield _,t,j
        for d,t in edges[j]:
            _=signnorm(mul(adj(mat(d)),H))
            if max(map(abs,_))<=32*n and corner(_): yield _,i,t
    assert corner(M)
    # Full two-side directed graph; exhaust even unbalanced transitions
    # (true pair has a balanced path within the integer bounds).
    adjac={};todo=[start]
    while todo:
        s=todo.pop()
        if s in adjac:continue
        children=list(set(successors(s)));adjac[s]=children
        todo.extend(t for t in children if t not in adjac)
        assert len(adjac)<200000
    indeg=Counter({s:0 for s in adjac})
    for ch in adjac.values():indeg.update(ch)
    q=deque(s for s in adjac if indeg[s]==0);done=0
    while q:
        s=q.popleft();done+=1
        for t in adjac[s]:
            indeg[t]-=1
            if indeg[t]==0:q.append(t)
    assert done==len(adjac)
    return dict(vertices=len(adjac),edges=sum(map(len,adjac.values())),acyclic=True)
def negatives():
    out={}
    for name,bans in [('X',X),('cp35',cp)]:
        for M in ((7,-2,2,11),(19,-6,6,31),(28,-9,4,45)):
            out[str((name,M))]=DAG_negative(M,bans)
    return out
if __name__=='__main__':
    print(json.dumps(dict(positive=positive(),negative=negatives()),indent=2))
