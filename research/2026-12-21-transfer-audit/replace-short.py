"""Find short reversible substitute bans hitting all six cp35 witnesses."""
from itertools import product,combinations
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from math import sqrt
import json,sys
sys.path.insert(0,'research/2026-12-21-transfer')
from check import levels,graph
P=Path("research/2026-12-21-transfer-audit")
rel=json.loads((P/'relaxed-language.json').read_text())
base=rel['bans']
strict=json.loads((P/'redundant-bans.json').read_text())
omitted=[w for w in rel['omit'] if w<=w[::-1]]
variants=[]
words=[]
for x in omitted:
    l,r=strict[x]['prefix']
    w='2'*9+l[::-1]+'3'+r+'2'*9
    assert not any(v in w for v in base)
    words.append(w)
complete=(1<<len(words))-1
for size in range(2,9):
    union=set()
    for w in words:
        union.update(w[i:i+size] for i in range(len(w)-size+1) if '3' in w[i:i+size])
    for w in sorted({min(w,w[::-1]) for w in union}):
        assert not any(v in w for v in base)
        hit=sum((w in x or w[::-1] in x)<<i for i,x in enumerate(words))
        assert hit>0
        variants.append((w,hit))
def reduced(xs):
    words=sorted(set(base)|{s for w in xs for s in (w,w[::-1])})
    return [w for w in words if not any(len(v)<len(w) and v in w for v in words)]
Q=F('4.09999')-3
def guard(c):
    width=max(map(len,c))
    stack=[('','',(1,0,0,1),(1,0,0,1))]
    top=F();visits=0
    def ap(M,k):
        x,y,u,v=M
        return y,x+k*y,v,u+k*v
    def hi(M):
        x,y,u,v=M
        return max(F(y,v),F(x+y,u+v))
    while stack:
        l,r,A,B=stack.pop();visits+=1
        h=hi(A)+hi(B)
        if h<Q:top=max(top,h);continue
        if len(l)+len(r)>=36 or visits>40000:return None
        w=l[::-1]+'3'+r
        if len(l)<=len(r):
            for k in '123':
                v=k+w[:width-1]
                if not any(v.startswith(x) for x in c):
                    stack.append((l+k,r,ap(A,int(k)),B))
        else:
            for k in '123':
                v=w[-width+1:]+k
                if not any(v.endswith(x) for x in c):
                    stack.append((l,r+k,A,ap(B,int(k))))
    return dict(visited=visits,upper=str(top+3))
def test(xs):
    c=reduced(xs)
    g=guard(c)
    if g is None:return None
    try:
        t=graph(c)
    except AssertionError:
        return None
    return dict(added=list(xs),bans=c,guard=g,graph=t)
def estimate(b):
    # Lower speed only: normalized leading eigenvalue approximated by powers.
    rows,hub=levels.graph(b)
    v=[1.0]*len(rows)
    for s in range(60):
        w=[sum(v[t] for t in r if t>=0) for r in rows]
        rate=max(w)
        v=[y/rate for y in w]
    return rate
out=[]; totals=Counter()
for count in (1,2):
    for pair in combinations(variants,count):
        hit=0
        for w,h in pair:hit|=h
        if hit!=complete:continue
        totals[count]+=1
        z=test([w for w,h in pair])
        if z is None:continue
        z['entropy_proxy']=estimate(z['bans'])
        out.append(z)
out.sort(key=lambda row:(-row['entropy_proxy'],len(row['bans']),row['added']))
print(json.dumps(dict(omitted=omitted,witnesses=words,options=len(variants),tested=totals,certified_candidates=len(out),top=out[:30]),indent=2))
