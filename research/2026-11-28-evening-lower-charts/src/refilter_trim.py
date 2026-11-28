"""Rebind maximal surviving consecutive atom subruns of previously checked grafts.

Rows can be clipped to a search window; both old and new clipping are kept.
No inclusion claim: even the returned atoms must later pass closed-family replay.
"""
from functools import cache
from fractions import Fraction as Q
from pathlib import Path
import json,sys
from lookup import read,cfmat

dat,mfile,L0,H0,dst,*inputs=sys.argv[1:]
floor,ceil=Q(L0),Q(H0)
_,K0,K1,A,_,S=read(dat)
D=len(S);T=len(A);B=K1-K0+1
M=Path(mfile).read_bytes()
assert len(M)==D*D*B*T and 0<T<=32 and floor<ceil

@cache
def ends(g,side,w):
    k=g//D if side==0 else g%D
    _,X,Y=S[k]
    a,b,c,d=cfmat(w)
    def fr(X):
        return sorted((a*x+b)/(c*x+d) for x in X)
    return fr(X),fr(Y)

def subrows(row,l,h):
    _,_,p,q,g,k,t,off,j=row
    base=(g*B+k-K0)*T
    assert 0<=g<D*D and K0<=k<=K1 and off==base+t and 0<=t<=j<T
    if M.find(b'\0',off,base+j+1)<0:
        yield l,h,p,q,g,k,t,off,j
        return
    L,R=ends(g,0,p),ends(g,1,q)
    xlo,xhi=(3+x+y for x,y in zip(L[0],R[0]))
    ylo,yhi=(3+x+y for x,y in zip(L[1],R[1]))
    while t<=j:
        if not M[base+t]:
            t+=1
            continue
        f=t
        while t<j and M[base+t+1] and A[t][1]==A[t+1][0]:
            t+=1
        a,b=A[f][0],A[t][1]
        lo=max(l,(1-a)*xhi+a*yhi)
        hi=min(h,(1-b)*xlo+b*ylo)
        if lo<hi:
            yield lo,hi,p,q,g,k,f,base+f,t
        t+=1

keep=set()
for p in inputs:
    a=json.loads(Path(p).read_text())
    if isinstance(a,dict):a=a['chain']
    for row in a:
        l,h=max(floor,Q(row[0])),min(ceil,Q(row[1]))
        if l<h:keep.update(subrows(row,l,h))
rows=sorted(keep);comps=[]
for l,h,*_ in rows:
    if comps and l<=comps[-1][1]:
        comps[-1][1]=max(h,comps[-1][1])
    else:comps.append([l,h])
gaps=sorted(((h-l,l,h) for l,h in zip([floor,*[x[1] for x in comps]], [*[x[0] for x in comps],ceil]) if l<h),reverse=True)
print(json.dumps(dict(records=len(rows),components=len(comps),gaps=[(str(a),str(b),float(a),float(b)) for _,a,b in gaps[:40]])),flush=True)
with open(dst,'w') as f:
    json.dump([[str(l),str(h),*rest] for l,h,*rest in rows],f,separators=(',',':'))
