"""Independent literal-input and threshold audit. Run with owner mesh path argument.
Source generation remains owner geometry; these checks deliberately use direct CF
and exact integer/rational expressions rather than audit.py's matrix-sign identity."""
import sys, json, hashlib
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from collections import deque
from functools import lru_cache
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
import geometry
from io import StringIO
J=(F(5,19),F(19,24))
@lru_cache(None)
def cf(w,x):
    for c in reversed(w): x=1/(int(c)+x)
    return x
def hull(w): return tuple(sorted(cf(w,x) for x in J))
def words(n):return map(''.join, product('123',repeat=n))
def exact_floor_root(v,k,num,den): # assert v=floor((num/den)**(1/k))
    assert v**k*den<=num<(v+1)**k*den
def validate(name):
    model='five' if name=='fine' else 'one'
    menu=geometry.entries(model)+(['11/112312','121/23123','1212/231211'] if name=='fine' else [])
    params=(30,4,3,12,26) if name=='fine' else (24,4,3,12,24)
    B=2*10**13+1
    f=StringIO();geometry.write(f,model,params,B,menu)
    raw=f.getvalue().encode('ascii'); it=iter(f.getvalue().split())
    def get(k):return [int(next(it)) for _ in range(k)]
    n,K,bits,span,keep,H,B,U,V,Z=get(10)
    assert (U,V,Z)==(2**40,2**58,2**30) and bits==4
    cuts=get(K+1); stride=K//4
    for j,c in enumerate(cuts):exact_floor_root(c,stride,Z**stride,2**j)
    gain=get(H+1)
    for j,g in enumerate(gain):exact_floor_root(g,bits,Z**(2*bits),4**j)
    for d in range(H+1):
        hi,lo=get(2); lim=(hi<<60)+lo
        exact_floor_root(lim,bits,V**(2*bits)*4**d,(4*B)**(2*bits))
        for w,t in zip(cuts[1:],get(K)):
            exact_floor_root(t,2*bits,(64*Z*w)**bits,4**d)
    edges=[]; shapes=[]; maps=0
    for i in range(n):
        edges.append(get(3))
        s0,s1,m0,m1,M0,M1,eta,slope,count=get(9)
        shapes.append((s0,s1))
        for _ in range(count):
            get(10);maps+=1
    count=get(1)[0]; roots=[]
    for _ in range(count):
        a,i,b,j=next(it),int(next(it)),next(it),int(next(it));roots.append((a,i,b,j))
    assert next(it,None) is None
    assert ['/'.join((a,b)) for a,i,b,j in roots]==menu
    bans=geometry.BANS[model]; R=2 if model=='five' else 3
    C=F(139957,34155) if model=='five' else F(165907,39346)
    legal=lambda w:not any(s in w for s in bans)
    assert max(3+hull(a)[1]+hull(b)[1] for a in words(R) for b in words(R) if legal(a[::-1]+'3'+b))==C
    assert C+F(1,B)<(F('4.1') if model=='five' else F('4.217'))
    for i,row in enumerate(edges):
        assert any(j>=0 for j in row)
        for d,j in enumerate(row,1):
            if j<0:continue
            l,h=shapes[i]; a,b=shapes[j]
            assert F(a,U)<=1/(d+F(h,U))<=1/(d+F(l,U))<=F(b,U)
    frontier=deque(); seen=set()
    margins=[]
    for a,i,b,j in roots:
        for x,y,s in ((a,b,j),(b,a,i)):
            assert legal(('3'+y)[-R:])
            frontier.append((s,y[-(max(map(len,bans))-1):]))
            ext=['']; states=[(s,'')]
            for _ in range(R):
                states=[(k,v+str(d)) for p,v in states for d,k in enumerate(edges[p],1) if k>=0]
            for pos,d in enumerate(y):
                if d!='3':continue
                w=y[:pos]; inner=w[::-1]+'3'+x
                for _,v in states:
                    tail=y[pos+1:]+v
                    if legal(inner[:R][::-1]+'3'+tail[:R]) or 3+hull(inner)[1]+hull(tail)[1]<=C:continue
                    # Q-Q' is strictly increasing in x and decreasing in t
                    # since its two composition derivatives are bounded by 1/9.
                    xx=hull(x)[0];tt=hull(tail)[1]
                    gap=xx+cf(w,1/(3+tt))-tt-cf(w[::-1],1/(3+xx))
                    assert gap>0,(x,y,pos,v,gap)
                    margins.append(gap)
    depth=max(map(len,bans))-1; ec=0
    while frontier:
        p,w=frontier.popleft()
        if (p,w) in seen:continue
        seen.add((p,w))
        for d,k in enumerate(edges[p],1):
            if k<0:continue
            v=w+str(d)
            assert not any(v.endswith(s) for s in bans)
            ec+=1;frontier.append((k,v[-depth:]))
    # Exhaust all reachable literal cut suffixes, not graph state classes.
    cuts2=sorted({w for p,w in seen if len(w)==depth and legal(w)})
    pad={w:next(v for q in range(5) for v in words(q) if legal(w+v+'2'*(depth+1))) for w in cuts2}
    for a,b in product(cuts2,repeat=2):assert legal(a+pad[a]+'2'*(depth+1)+(b+pad[b])[::-1])
    return dict(name=name,input_sha256=hashlib.sha256(raw).hexdigest(),maps=maps,bins=K,
                level_count=H+1,integer_thresholds=(K+1)+(H+1)+(H+1)*(K+1),
                states=n,literal_states=len(seen),literal_edges=ec,entries=len(roots),
                direct_comparisons=len(margins),min_direct_gap=str(min(margins)),join_count=len(cuts2)**2,
                guard=str(C),guard_margin=str((F('4.1') if model=='five' else F('4.217'))-C-F(1,B)))
print(json.dumps([validate(n) for n in ('fine','one')],indent=2))
