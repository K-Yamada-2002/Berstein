"""Screen coarse roots by raw rational cylinder bounds; not Lean evidence."""
from fractions import Fraction as F
from functools import cache
from pathlib import Path
from time import monotonic
import json

T=F('4.373729')
B=('1313','3131','21312','311131213','312131113')
V=tuple(w[::-1] for w in B)
N=23
@cache
def legal(w,reverse=False):
    return not any(b in w for b in (V if reverse else B))

@cache
def box(w):
    x,y=F(1,4),F(4,5)
    for d in reversed(w):
        x,y=1/(int(d)+y),1/(int(d)+x)
    return x,y

@cache
def numeric(p,q):
    x,y=box(p); u,v=box(q)
    if 3+y+v<=T: return 0
    if 3+x+u>T: return -1
    if len(q)==N or len(p)<N and y-x>=v-u: return 1 if len(p)<N else -1
    return 2

@cache
def bulk(p,q,reverse=False):
    w=p[::-1]+'3'+q
    if not legal(w,reverse): return '.'
    v=numeric(p,q)
    if v==0:return '.'
    if v<0: return None
    a=[bulk(p+x,q,reverse) for x in '123'] if v==1 else [bulk(p,q+x,reverse) for x in '123']
    return None if any(s is None for s in a) else 'LR'[v-1]+''.join(a)

def tree(p,q,k,a,b):
    global visited
    visited+=1
    if visited>3500: raise OverflowError()
    w=p[::-1]+'3'+q
    start=k-len(p); l0=-len(a); r1=len(b)+1; mark=-start
    if start+len(w)>l0 and start<r1:
        root=a[::-1]+'3'+b
        lo=max(l0,start); hi=min(r1,start+len(w))
        if w[lo-start:hi-start]!=root[lo-l0:hi-l0]: return '.'
    if mark<0:
        if not legal(w): return '.'
    elif mark>=len(w):
        if not legal(w,True): return '.'
    elif not legal(w[:mark],True) or not legal(w[mark+1:]):
        return '.'
    v=numeric(p,q)
    if v==0: return '.'
    if v<0: return None
    out='LR'[v-1]
    for x in '123':
        w=tree(p+x,q,k,a,b) if v==1 else tree(p,q+x,k,a,b)
        if w is None: return None
        out+=w
    return out

@cache
def cert(a,b):
    z={}
    for k in sorted((k for k in range(-N,N+1) if k),key=lambda k:(abs(k),k)):
        global visited
        visited=0
        try: q=tree('','',k,a,b)
        except OverflowError:return None
        if q is None: return None
        z[k]=q
    return z

print('bulk start',flush=True)
assert bulk('','') is not None and bulk('','',True) is not None
print('bulk success',flush=True)
roots=sorted({(p,q) for _,_,p,q,*_ in json.loads(Path('original-chain.json').read_text())['chain']})
result={}
for p,q in roots:
    found=None
    if cert(p,q) is None:
        print('exact root fails raw limited tree',p,q,flush=True)
        continue
    for i,j in sorted(((i,j)for i in range(len(p)+1) for j in range(len(q)+1)),key=lambda x:(sum(x),max(x),x)):
        if i+j<6:continue
        a,b=p[:i],q[:j]
        if cert(a,b) is not None:
            found=(a,b)
            break
    print(p,q,found,flush=True)
    if found is None: raise SystemExit('not covered')
    result[p+'/'+q]='/'.join(found)
used=sorted(set(result.values()))
Path('coarse-guards.json').write_text(json.dumps({'rational_cap':str(T),'radius':N,'bulk':[bulk('',''),bulk('','',True)],'assignment':result,'guards':{k:cert(*k.split('/')) for k in used}},indent=2)+'\n')
print('distinct profiles',len(used),used, flush=True)
