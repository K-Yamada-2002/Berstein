"""Exact rational robust transfer for the eight-ban language (not a closure proof)."""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from math import floor, ceil
from bisect import bisect_left,bisect_right
import json
from collections import Counter
BANS=('131','2313','3132','323','23121','12132','22312','21322')
J=(F(2637,10000),F(7914,10000))
O=(F(1),F(1))
def cf(w,x):
    for d in reversed(w):
        x=1/(int(d)+x)
    return x
def coeff(w):
    c,d=0,1
    for v in w:
        c,d=d,c+int(v)*d
    return c,d
def i(a): return F(a),F(a)
def add(a,b): return a[0]+b[0],a[1]+b[1]
def neg(a): return -a[1],-a[0]
def sub(a,b): return add(a,neg(b))
def mul(a,b):
    p=[x*y for x,y in product(a,b)]
    return min(p),max(p)
def div(a,b):
    if b[0]<=0<=b[1]:raise ZeroDivisionError()
    return mul(a,(1/b[1],1/b[0]))
def iv(a,b): return min(a[0],b[0]), max(a[1],b[1])
def im(w,x): return tuple(sorted(cf(w,t) for t in x))
@lru_cache(None)
def legal(w): return all(s not in w for s in BANS)
def br(w): return w[-4:]
prefixes=sorted({w[:i] for w in BANS for i in range(len(w))},key=lambda w:(-len(w),w))
ctx=lambda w:next(t for t in prefixes if w.endswith(t))
assert len(prefixes)==20 and all(any(legal(p+d) for d in '123') for p in prefixes)
assert all(J[0]<=cf(d,x)<=J[1] for d in '123' for x in J)
@lru_cache(None)
def greedy(state,mn):
    w=''
    for k in range(56):
        z=next(d for d in ('321' if (k%2==0)==mn else '123') if legal(state+d))
        w+=z
        state=ctx(state+z)
    return w
def extremum(w,low):
    p=len(w)%2
    s=greedy(ctx(w),low==(p==0))
    return im(s,J),s
@lru_cache(None)
def hull(w):
    return im(w,extremum(w,True)[0]), im(w,extremum(w,False)[0])
def width(w):
    lo,hi=hull(w)
    return sub(hi,lo)
def full_width_ratio(L,R): return div(width(R),width(L))
def sbox(w,k):
    c,d=coeff(w)
    if k==0: return i(F(c,d))
    return im(w[-k:][::-1],(F(0),F(1)))

# For r=c/d, the normalized position of t between parent untransformed
# extremes (lo,hi) in PHYSICAL order is
# ((t-lo)/(hi-lo)) * (1+r*hi)/(1+r*t).
# It is monotone in r for each fixed triple. Evaluating the enclosing
# interval at both r endpoints therefore suffices.
def norm(t,lo,hi,r):
    def at(R):
        return mul(div(sub(t,lo),sub(hi,lo)),
          div(add(O,mul(i(R),hi)),add(O,mul(i(R),t))))
    return iv(at(r[0]),at(r[1]))
def fraction_width(a,b,lo,hi,r):
    def j(x,y):
        def at(R):
            return div(add(O,mul(i(R),x)),add(O,mul(i(R),y)))
        return iv(at(r[0]),at(r[1]))
    return mul(div(sub(b,a),sub(hi,lo)),mul(j(lo,a),j(hi,b)))
@lru_cache(None)
def transfer(w,x,k):
    if x=='': return i(0),i(1),i(1)
    (lo,v),(hi,z)=(extremum(w,True),extremum(w,False))
    a,b=[im(x,extremum(w+x,m)[0]) for m in (True,False)]
    r=sbox(w,k)
    m=i(0) if v.startswith(x) else norm(a,lo,hi,r)
    n=i(1) if z.startswith(x) else norm(b,lo,hi,r)
    return m,n,fraction_width(a,b,lo,hi,r)
def mix(a,b,R): return (a+R*b)/(1+R)
def convert(L,R,x,y,k,b,lo=F(0),hi=F(1)):
    p,q,d=transfer(L,x,k);r,s,f=transfer(R,y,k)
    # Inner endpoints of the child range as seen in parent normalized units.
    lower=max(mix((1-lo)*p[1]+lo*q[1],(1-lo)*r[1]+lo*s[1],t) for t in b)
    upper=min(mix((1-hi)*p[0]+hi*q[0],(1-hi)*r[0]+hi*s[0],t) for t in b)
    return lower,upper,mul(b,div(f,d))
def binmenu(a,b,base=F(27,25),h=48):
    grid=[base**i for i in range(-h,h+1)]
    # Count boundary touches as allowed destinations too, unless a separate
    # tie convention is proved. None of the reported physical bins is a tie.
    if a<grid[0] or b>grid[-1]:return None
    return tuple(range(max(0,bisect_left(grid,a)-1)-h,min(h*2,bisect_right(grid,b))-h))
def normalized(L,R,x):
    (al,au),(bl,bu)=hull(L)
    (cl,cu),(dl,du)=hull(R)
    return div(sub(i(x),add(i(3),add((al,au),(cl,cu)))),add(sub((bl,bu),(al,au)),sub((dl,du),(cl,cu))))
def union(q):
    s=[]
    for a,b in sorted(q):
        if a>b: continue
        if s and a<=s[-1][1]:s[-1][1]=max(b,s[-1][1])
        else:s.append([a,b])
    return s
def words(k):
    if k==0:return ['']
    return [w+d for w in words(k-1) for d in '123' if legal(w+d)]
def arcs(L,R,maxlen):
    ps=[words(k) for k in range(maxlen+1)]
    for n in range(1,maxlen+1):
        for j in range(n+1):
            yield from ((x,y) for x,y in product(ps[j],ps[n-j])
                 if legal(br(L)+x) and legal(br(R)+y))
def summary(L,R,rad,maxlen=4):
    target=(normalized(L,R,F(41,10)-rad)[0],normalized(L,R,F(41,10)+rad)[1])
    r=full_width_ratio(L,R)
    b0=binmenu(*r)
    assert b0 is not None and len(b0)==1,(L,R,b0)
    b0=b0[0]
    for name,k,b in [
          ('physical',0,r),
          ('shape3-ratio_exact',3,r),
          ('shape4-ratio_exact',4,r),
          ('shape8-ratio_exact',8,r),
          ('shape4-ratio_1p08',4,(F(27,25)**b0,F(27,25)**(b0+1))),
          ('shape4-ratio_1p02',4,(F(51,50)**binmenu(*r,base=F(51,50),h=180)[0],F(51,50)**(1+binmenu(*r,base=F(51,50),h=180)[0])))]:
        emits=[]
        for x,y in arcs(L,R,maxlen):
            a,z,ratio=convert(L,R,x,y,k,b)
            c=binmenu(*ratio)
            if c is not None and a<z and a<=target[1] and z>=target[0]:
                emits.append((max(a,target[0]),min(z,target[1]),c,x,y))
        U=union((a,z) for a,z,_,_,_ in emits)
        alone=[(x,y) for a,z,c,x,y in emits if a<=target[0] and target[1]<=z]
        print(json.dumps(dict(root=[L,R],model=name,normalized=list(map(float,target)),
           arcs_touching=len(emits), covering=len(U)==1 and U[0][0]<=target[0] and target[1]<=U[0][1],
           alone_count=len(alone),dep_bins=dict(Counter(len(c) for a,z,c,x,y in emits)),
           touching_best=sorted([(float(min(z,target[1])-max(a,target[0])),x,y) for a,z,c,x,y in emits],reverse=True)[:5])))
if __name__=='__main__':
    for a,b in [('12123121231211','2123313312111'),('121231212312112','21233133121111'),('1212','2122')]:
        summary(a,b,F(1,5*10**9),3)
