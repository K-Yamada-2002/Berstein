"""Raw-block independent audit for S8 <= Y <= F4, symmetric L-local masks.
Pure Python standard library. No project language/geometry code used.
Input: witness-guided discovery JSON. All expected safety statements
rechecked below. Count mask classes via inclusion-exclusion, not search order.
"""
from itertools import product, combinations
from fractions import Fraction as F
from collections import defaultdict, deque
from pathlib import Path
from math import isqrt
import sys,json,lzma

A='123'
F4=set('1312 2131 1313 3131'.split())
S8=F4|{'11131113','31113111'}
Q=1<<100
def words(n):return map(''.join,product(A,repeat=n))
def legal(w,B):return not any(b in w for b in B)
def mat(w):
    a,b,c,d=1,0,0,1
    for z in w:a,b,c,d=b,a+int(z)*b,d,c+int(z)*d
    return a,b,c,d
def cf_bounds(w):
    # [0;w,tail] with the residual cf tail in [0,1].
    a,b,c,d=mat(w)
    l,h=sorted((F(b,d),F(a+b,c+d)))
    return l,h
def cf_dyadic(w):
    a,b,c,d=mat(w)
    lo=min(b*Q//d,(a+b)*Q//(c+d))
    hi=max(-(-b*Q//d),-(-(a+b)*Q//(c+d)))
    return lo,hi
def exact_radical(stem,period,rad):
    a,b,c,d=mat(period)
    disc=(d-a)**2+4*b*c
    k=isqrt(disc//rad)
    if k*k*rad!=disc:return None
    x,y,z=a-d,k,2*c
    a,b,c,d=mat(stem)
    u,v,s,t=a*x+b*z,a*y,c*x+d*z,c*y
    norm=s*s-t*t*rad
    return F(u*s-v*t*rad,norm),F(v*s-u*t,norm)

def graph(B,L):
    m=L-1
    S={w for w in words(m)if legal(w,B)}
    E={w:{d:(w+d)[-m:]for d in A if legal(w+d,B)}for w in S}
    assert all(set(row.values())<=S for row in E.values())
    I=defaultdict(set)
    for s,row in E.items():
        for t in row.values():I[t].add(s)
    # If a node has no predecessor or no successor, it cannot occur on
    # a bi-infinite path. Iterate to the maximal in/out-nonempty graph.
    todo=deque(s for s in S if not E[s] or not I[s]); dead=set()
    while todo:
        s=todo.popleft()
        if s in dead:continue
        dead.add(s)
        for t in list(E[s].values()):
            I[t].discard(s)
            if not I[t]:todo.append(t)
        for t in list(I[s]):
            for d,z in list(E[t].items()):
                if z==s:del E[t][d]
            if not E[t]:todo.append(t)
        I[s].clear();E[s].clear()
    S-=dead
    E={s:E[s]for s in S}
    assert S and all(row and set(row.values())<=S for row in E.values())
    assert all(I[s] and I[s]<=S for s in S)
    # Each surviving edge now has infinite extensions in both directions,
    # so exactly the occurring L-words. Strong connectivity is checked
    # separately to supply an explicit periodic strict-growth witness.
    def reach(reverse):
        root=min(S);seen={root};q=deque([root])
        while q:
            x=q.popleft()
            for t in (I[x] if reverse else E[x].values()):
                if t not in seen:seen.add(t);q.append(t)
        return len(seen)==len(S)
    return S,E,reach(False) and reach(True)
def edgeset(E):return {s+d for s,row in E.items()for d in row}
def nextdigit(E,s,odd):
    # Positive cf tails order intervals for different next digits with
    # disjoint interiors, and every common prefix reverses order.
    return max(E[s]) if odd else min(E[s])
def greedy_prefix(s,E,m,n=96):
    w=s
    while len(w)<n:w+=nextdigit(E,w[-m:],len(w)%2)
    return w
def greedy_period(s,E,m):
    w=s;seen={}
    while (w[-m:],len(w)%2)not in seen:
        seen[w[-m:],len(w)%2]=len(w)
        w+=nextdigit(E,w[-m:],len(w)%2)
    k=seen[w[-m:],len(w)%2]
    return w[:k],w[k:]
def decimal_outer(a,b,n=24):
    d=10**n
    l=a.numerator*d//a.denominator;h=-(-b.numerator*d//b.denominator)
    return [f'{v//d}.{v%d:0{n}d}'for v in (l,h)]
def maximum(B,S,E,L,CAP):
    # A 1 or 2 center yields value <=4, strictly below the lower witness.
    m=L-1
    w='1112132'+'3132'*max(70,L);assert legal(w[::-1]+'3'+w,B)
    lower,_=cf_dyadic(w)
    best=3*Q+2*lower
    assert best>4*Q
    ends={s:cf_dyadic(greedy_prefix(s,E,m))for s in S}
    order=sorted(S,key=lambda s:(ends[s][1],s),reverse=True)
    win=[];visits=0
    for l in order:
        x=ends[l][1]
        if 3*Q+x+ends[order[0]][1]<best:break
        for r in order:
            y=ends[r][1]
            if 3*Q+x+y<best:break
            if legal(l[::-1]+'3'+r,B):
                visits+=1
                lo,hi=3*Q+ends[l][0]+ends[r][0],3*Q+x+y
                best=max(best,lo);win.append(((l,r),lo,hi))
    win=[(p,lo,hi)for p,lo,hi in win if hi>=best]
    assert win
    upper=max(hi for p,lo,hi in win)
    lo,hi=F(best,Q),F(upper,Q)
    assert lo<=hi<CAP
    winners=[]
    for p,u,v in sorted(win):
        tails=[greedy_period(s,E,m)for s in p]
        # Exact attainment of these independent greedy tails: all local
        # windows fit the original graph and crossing center matches B.
        seqs=[s+t*max(10,L)for s,t in tails]
        assert legal(seqs[0][::-1]+'3'+seqs[1],B)
        values=[exact_radical(*t,10)for t in tails]
        radical=None
        if all(v is not None for v in values):
            (a,b),(c,d)=values
            radical=[str(3+a+c),str(b+d),10]
        winners.append(dict(pair=p,tails=tails,radical=radical))
    radicals={tuple(x['radical'])for x in winners if x['radical'] is not None}
    # When every remaining contender gives one and the same radical,
    # all other pairs were rigorously bounded below its lower endpoint.
    exact=next(iter(radicals))if len(radicals)==1 and all(x['radical']is not None for x in winners)else None
    return dict(maximum_box=decimal_outer(lo,hi),exact_radical=exact,winning_candidates=winners,compatible_high_pairs=visits)

def growth(S,E):
    # Collatz-Wielandt on irreducible adjacency, integer iteration.
    v={s:1 for s in S}
    for k in range(160):
        w={s:sum(v[t]for t in row.values())for s,row in E.items()}
        if k+1==160:
            lo=min(F(w[s],v[s])for s in S);hi=max(F(w[s],v[s])for s in S)
        v=w
    return decimal_outer(lo,hi,13)

def strict_period(E,newword):
    m=len(newword)-1;source,target=newword[:-1],newword[1:]
    q=deque([(target,'')]);seen={target}
    while q:
        s,w=q.popleft()
        if s==source:return newword[-1]+w
        for d,t in sorted(E[s].items()):
            if t not in seen:seen.add(t);q.append((t,w+d))
    raise ValueError('missing return path')

def main():
    p=Path(sys.argv[1]);D=json.loads(lzma.open(p,"rt").read()if p.suffix==".xz" else p.read_text())
    L=D['length'];CAP=F(D['cap']);assert CAP in (F(171,40),F(4269,1000),F(4268763,1000000))
    orbits=sorted({min(w,w[::-1])for w in words(L)if legal(w,F4)and not legal(w,S8)})
    assert orbits==D['orbits']
    def bans(mask):return F4|{x for j,w in enumerate(orbits)if mask>>j&1 for x in (w,w[::-1])}
    records={r['mask']:r for r in D['certificate']}
    assert len(records)==len(D['certificate'])
    safe=sorted(D['maximal_masks'])
    assert safe and len(safe)==len(set(safe))
    assert all(records[m]['safe'] for m in safe)
    assert all(not (a&b==a or a&b==b)for a,b in combinations(safe,2))
    bad=[]
    for mask,r in records.items():
        if r['safe']:continue
        (s,p),(t,q)=r['witness'];assert p and q
        left=s+p*max(12,L);right=t+q*max(12,L)
        seq=left[::-1]+'3'+right
        assert legal(seq,bans(mask))
        lo,hi=cf_bounds(left);uu,vv=cf_bounds(right);assert 3+lo+uu>CAP
        present={min(seq[i:i+L],seq[i:i+L][::-1])for i in range(len(seq)-L+1)}
        hit=sum(1<<i for i,w in enumerate(orbits)if w in present)
        assert hit==sum(1<<i for i in r['hit']) and hit and not hit&mask
        bad.append((mask,hit))
    # Prove coverage of the forbidden-mask lattice by witness branching:
    # a safe mask extending this node must contain a forbidden orbit from
    # a verified unsafe witness. Recursion advances strictly each step.
    # A candidate safe mask outside every listed positive mask would have
    # to follow a branch contained in itself forever, impossible.
    seen=set(); todo=[0];leaves=0
    while todo:
        m=todo.pop()
        if m in seen:continue
        seen.add(m)
        if any(m&k==k for k in safe):
            leaves+=1;continue
        choices=[h for b,h in bad if m&b==b and not m&h]
        assert choices,m
        h=min(choices,key=lambda n:(n.bit_count(),n))
        todo.extend(m|(1<<i)for i in range(len(orbits))if h>>i&1)
    # Number of all masks containing at least one safe minimal mask.
    # Compress inclusion-exclusion subsets by their bitwise union.
    terms={}
    for k in safe:
        extra={k:1}
        for u,c in terms.items():extra[u|k]=extra.get(u|k,0)-c
        for u,c in extra.items():
            terms[u]=terms.get(u,0)+c
            if not terms[u]:del terms[u]
    count=sum(c*(1<<(len(orbits)-u.bit_count()))for u,c in terms.items())
    total=1<<len(orbits)
    # The actual L-block set characterizes the SFT. Detect equivalent
    # or strictly contained safe candidates before expensive maxima.
    baseS,baseE,baseconn=graph(S8,L);base=edgeset(baseE)
    FS,FE,Fconn=graph(F4,L); full=edgeset(FE)
    assert baseconn and Fconn
    assert base=={w for w in words(L)if legal(w,S8)}
    assert full=={w for w in words(L)if legal(w,F4)}
    assert base<=full
    es={}
    for mask in safe:
        S,E,connected=graph(bans(mask),L)
        es[mask]=edgeset(E)
        assert base<=es[mask]
    unique=[]
    for m in safe:
        if not any(es[m]<es[n]for n in safe)and not any(es[m]==es[n]for n in unique):
            unique.append(m)
    # Every listed safe mask now has its language contained in a maximal
    # actual language whose exact cap is proved, and hence is safe too.
    assert all(any(es[m]<=es[n]for n in unique)for m in safe)
    out=[]
    for mask in unique:
        B=bans(mask);S,E,connected=graph(B,L)
        assert connected
        added=sorted(es[mask]-base)
        witness=None
        if added:
            witness=strict_period(E,added[0])
            assert legal(witness*L,B) and not legal(witness*L,S8)
        x=dict(mask=mask,bans=sorted(B),states=len(S),actual_words=len(es[mask]),additional_words=added,
               strict_period=witness,**maximum(B,S,E,L,CAP),growth_factor_box=growth(S,E))
        out.append(x)
        print(f'audited mask {mask}',file=sys.stderr,flush=True)
    print(json.dumps(dict(length=L,cap=str(CAP),orbits=orbits,total_masks=total,safe_masks=count,unsafe_masks=total-count,
        safe_minimal_masks=safe,verified_unsafe_records=len(bad),branch_nodes=len(seen),safe_leaf_nodes=leaves,
        base_words=len(base),base_growth_factor_box=growth(baseS,baseE),actual_maximal_masks=unique,
        actual_containment={str(m):[n for n in unique if es[m]<=es[n]]for m in safe},results=out),indent=2))
if __name__=='__main__':main()
