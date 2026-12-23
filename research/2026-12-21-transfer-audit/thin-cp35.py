"""Does removing a reversible ban orbit preserve the cp35 height cap? Exact, bounded."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
source=json.loads(Path('research/2026-12-20-width/maxima.json').read_text())
bans=frozenset(source['cp35']['bans'])
Q=F(sys.argv[1] if len(sys.argv)>1 else '4.09999')-3
limit=200000
def ap(M,k):
    a,b,c,d=M
    return b,a+k*b,d,c+k*d
def ends(M):
    a,b,c,d=M
    return min(F(b,d),F(a+b,c+d)),max(F(b,d),F(a+b,c+d))
def guard(words):
    width=max(map(len,words))
    stack=[('','',(1,0,0,1),(1,0,0,1))]
    visited=0;leaves=0
    undecided=None
    while stack:
        l,r,A,B=stack.pop()
        visited+=1
        if visited>limit:return dict(result='cap',visited=visited)
        a,b=ends(A);c,d=ends(B)
        if b+d<Q:
            leaves+=1
            continue
        if a+c>Q:
            w='2'*width+l[::-1]+'3'+r+'2'*width
            if not any(x in w for x in words):
                return dict(result='unsafe',prefix=[l,r],lower=str(a+c+3),visited=visited)
        if len(l)+len(r)>=42:
            undecided=[l,r]
            continue
        k=l[::-1]+'3'+r
        if len(l)<=len(r):
            for t in '123':
                z=t+k[:width-1]
                if not any(z.startswith(w) for w in words):
                    stack.append((l+t,r,ap(A,int(t)),B))
        else:
            for t in '123':
                z=k[-width+1:]+t
                if not any(z.endswith(w) for w in words):
                    stack.append((l,r+t,A,ap(B,int(t))))
    if undecided is None:return dict(result='safe',visited=visited,leaves=leaves)
    return dict(result='undecided',visited=visited,prefix=undecided)
out={}
for w in sorted(bans,key=lambda w:(len(w),w)):
    if w>w[::-1]:continue
    out[w]=guard(bans-{w,w[::-1]})

print(json.dumps(out,indent=2))
