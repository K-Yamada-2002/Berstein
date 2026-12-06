"""Coordinate-aware seed transfer (discovery only; all proposed bits need fresh closure)."""
from itertools import product
from functools import cache
from fractions import Fraction as Q
from pathlib import Path
from bisect import bisect_left,bisect_right
import sys
from roots import read

cold,cnew,raw,dst=sys.argv[1:]
mo,L,H,atoms,grid,old=read(cold)
mn,N,M,bands,gnew,new=read(cnew)
assert (L,H,atoms,grid)==(N,M,bands,gnew)
P={b[:j] for b in mo["forbidden"] for j in range(len(b))}
index={tuple(r):i for i,r in enumerate(mo["geometry"])}
def axis(w):
    assert not any(b in w for b in mo["forbidden"])
    return index[max((p for p in P if w.endswith(p)),key=len),len(w)%2,w[-2:]]
src=[axis(w) for w in mn["prototypes"]]
B,T=H-L+1,len(atoms)
raw=Path(raw).read_bytes()
assert len(raw)==len(old)**2*B*T
def enclosure(F,*a):
    z=[F(*p) for p in product(*a)];return min(z),max(z)
def mul(a,b):return enclosure(lambda x,y:x*y,a,b)
def quotient(a,b):
    assert b[0]*b[1]>0
    return enclosure(lambda x,y:x/y,a,b)
def minus(a,b):return a[0]-b[1],a[1]-b[0]
def norm(r,x):
    l,h=mul(r,x);return 1+l,1+h
def effects(old,new):
    r,l,h=old
    q,u,v=new
    # Use the hull of both shape boxes if a representative was moved.
    # It is an enlargement, not a claim about which physical prefixes exist.
    r=(min(r[0],q[0]),max(r[1],q[1]))
    # Fractional position of an endpoint of the new cylinder inside
    # the old cylinder with the same prefix (sign handled by the quotient).
    def percentage(a):
        return mul(quotient(minus(a,l),minus(h,l)),quotient(norm(r,h),norm(r,a)))
    lo=(0,0) if u==l else percentage(u)
    hi=(1,1) if v==h else percentage(v)
    qn=(Q(1),)*2 if l==u else quotient(norm(r,l),norm(r,u))
    return lo,hi,(qn[0]**2,qn[1]**2)
E=[effects(old[oi],new[ni]) for ni,oi in enumerate(src)]
def pa(A,p):
    l,h=A[:2]
    return enclosure(lambda x,y,z:(1-z)*x+z*y,l,h,p)
@cache
def types(a,b):
    out=[]
    for p in atoms:
        x,y=pa(a,p),pa(b,p)
        lo,hi=min(x[0],y[0]),max(x[1],y[1])
        out.append([i for i,(s,t) in enumerate(atoms) if s<hi and lo<t])
    return out
lc=[x[0] for x in grid];hc=[x[1] for x in grid]
@cache
def binrange(q):
    if q==(1,1):return [(k,k)for k in range(B)]
    ranges=[]
    for k in range(B):
        lo,hi=mul((lc[k],hc[k+1]),q)
        a=max(0,bisect_right(hc,lo)-1)
        b=min(B-1,bisect_left(lc,hi)-1)
        ranges.append((a,b))
    return ranges
stat=[0,0,0,0]
with open(dst,'wb') as f:
    for l,r in product(range(len(new)),repeat=2):
        a,b=E[l],E[r]
        k=(src[l]*len(old)+src[r])*B
        idx=types(a,b);which=binrange(quotient(a[-1],b[-1]))
        for i,(L,H) in enumerate(which):
            v0=raw[(k+i)*T:(k+i+1)*T]
            z=bytearray(v0)
            for j in range(L,H+1):
                cur=raw[(k+j)*T:(k+j+1)*T]
                if idx==[[c]for c in range(T)]:
                    for d in range(T):z[d]|=cur[d]
                else:
                    for d,targets in enumerate(idx):
                        if not z[d]:z[d]=int(any(cur[e]for e in targets))
            f.write(z)
            stat[0]+=sum(z)-sum(v0);stat[1]+=sum(z)
            stat[2]+=int(z!=v0);stat[3]+=1
print("added",stat[0],"rows",stat[1],"changed bins",stat[2],"out of",stat[3])
