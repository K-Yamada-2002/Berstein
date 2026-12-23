"""Search safe Wave superlanguages by allowing short local contexts.
Exact upper test on a reversal-invariant de Bruijn graph; the
selection heuristic is not an interval certificate.
"""
from itertools import product
from functools import lru_cache
from collections import defaultdict
from fractions import Fraction as F
from heapq import heappush,heappop
from pathlib import Path
import json,sys,random,time
root=Path(sys.argv[1]); sys.path.insert(0,str(root/"research/2026-12-19-kf-obstructions"))
from language import cf_matrix
ALPH="123"
BASE=set("111312 1213112 1313 2113121 213111 21312 3131".split())
assert BASE=={x[::-1] for x in BASE}
k=int(sys.argv[2]); m=k-1
T=F(sys.argv[3])
output=Path(sys.argv[4]); run=int(sys.argv[5]) if len(sys.argv)>5 else 0
rng=random.Random(run)

@lru_cache(None)
def words(n): return tuple("".join(w) for w in product(ALPH,repeat=n))
def legal(w,B=BASE):return not any(x in w for x in B)
def factors(w,n):return set(w[i:i+n] for i in range(len(w)-n+1))
ALL=set(words(k)); old={w for w in ALL if legal(w)}

def compact(E):
    # Keep only edges belonging to a doubly extendable path.
    while True:
        start={w[:-1] for w in E}; end={w[1:] for w in E}
        live=start&end
        ep={w for w in E if w[:-1] in live and w[1:] in live}
        if len(ep)==len(E):return ep
        E=ep

def mins(E):
    allowed={i:set() for i in range(1,k+1)}
    for w in E:
        for n in range(1,k+1):allowed[n]|=factors(w,n)
    B=[]
    for n in range(1,k+1):
        for w in words(n):
            if w not in allowed[n] and (n==1 or (w[:-1] in allowed[n-1] and w[1:] in allowed[n-1])):
                B.append(w)
    assert {w for w in ALL if not any(x in w for x in B)}==E
    return sorted(B)

@lru_cache(None)
def mat(w):return cf_matrix(tuple(map(int,w)))
def apply(w,x):
    a,b,c,d=mat(w)
    return (a+b*x)/(c+d*x)
@lru_cache(None)
def prefix_bounds(w):
    x,y=apply(w,F(1,4)),apply(w,F(4,5))
    return min(x,y),max(x,y)

def audit(E,threshold):
    E=compact(E)
    if E!={w[::-1] for w in E}:raise ValueError("nonsymmetric")
    outgoing=defaultdict(list)
    for w in sorted(E):outgoing[w[:-1]].append(w[-1])
    @lru_cache(None)
    def arm(w):
        if len(w)<m:return prefix_bounds(w)
        if w not in outgoing:return None
        p=w
        while len(p)<m+50:
            s=p[-m:]; choices=outgoing[s]
            # value maximized via min digit in odd position.
            p+=min(choices) if len(p)%2==0 else max(choices)
        return prefix_bounds(p)
    queue=[(-F(5),"","")];nodes=0;checked=0;max_upper=F(18,5)
    while queue:
        neg,l,r=heappop(queue);h=-neg
        if h<=threshold:
            max_upper=max(max_upper,h)
            continue
        nodes+=1
        if len(l)==m and len(r)==m:
            al,ah=arm(l);bl,bh=arm(r)
            low=3+al+bl
            if low>threshold:return dict(safe=False,nodes=nodes,witness=[l,r],lower=str(low))
            # insufficient precision, not a proof of failure.
            if h>threshold:return dict(safe=False,nodes=nodes,unresolved=[l,r],upper=str(h))
        for a in ALPH:
            u,v=(l+a,r) if len(l)<=len(r) else (l,r+a)
            if not factors(u[::-1]+"3"+v,k)<=E:continue
            U,V=arm(u),arm(v)
            if U is None or V is None:continue
            b=3+U[1]+V[1]
            if b<=threshold:
                max_upper=max(max_upper,b);checked+=1
            else:heappush(queue,(-b,u,v))
    return dict(safe=True,nodes=nodes,checked=checked,upper=str(max_upper),edges=len(E))


# Enumerate paths which leave the old vertex set, first hit it again,
# and have at most L new edges. Unlike all-2 corridors, all contexts are allowed.
L=int(sys.argv[6]) if len(sys.argv)>6 else 6
start=time.monotonic();E=compact(old);assert E==old
steps=[];all_rejections=[];longest=0
for sweep in range(4):
    V={w[:-1] for w in E};paths=set()
    def walk(v,used,seen):
        if len(used)>=L:return
        for a in ALPH:
            w=v+a
            if w in E:continue
            t=w[1:];p=used+(w,)
            if t in V:
                sym=frozenset(p+tuple(w[::-1] for w in p));paths.add(sym)
            elif t not in seen:walk(t,p,seen|{t})
    for v in sorted(V):walk(v,(),{v})
    print('sweep',sweep,'old',len(E),'paths',len(paths),flush=True)
    choices=sorted(paths,key=lambda p:(len(p),sorted(p)))
    if run:rng.shuffle(choices)
    acc=[]
    for a in choices:
        if a<=E:continue
        cand=compact(E|a)
        ans=audit(cand,T)
        if not ans['safe']:
            all_rejections.append(dict(add=sorted(a),**ans))
        if ans['safe']:
            E=cand;acc.append(dict(add=sorted(a),**ans));print('accepted',len(E),len(a),ans['nodes'],flush=True)
    steps.append({'sweep':sweep,'choices':len(choices),'accepted':acc})
    if not acc:break
result=dict(k=k,target=str(T),seed=run,max_bridge=L,base=sorted(BASE),initial=len(old),edges=len(E),bans=mins(E),steps=steps,rejections=all_rejections,final=audit(E,T),elapsed=time.monotonic()-start)
output.write_text(json.dumps(result,indent=2)+'\n');print('final',len(E),result['bans'],result['final'],result['elapsed'],flush=True)
