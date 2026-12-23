"""Trace first-failure donor path in original root coordinates using rational intervals."""
from fractions import Fraction as F
from dataclasses import dataclass
from itertools import product
from pathlib import Path
from sys import argv
from collections import Counter
Q=1<<40
@dataclass(frozen=True)
class I:
    l:F
    h:F
    def __add__(a,b): return I(a.l+b.l,a.h+b.h)
    def __sub__(a,b): return I(a.l-b.h,a.h-b.l)
    def __mul__(a,b):
        p=[x*y for x,y in product((a.l,a.h),(b.l,b.h))]
        return I(min(p),max(p))
    def __truediv__(a,b):
        assert b.l>0
        return a*I(1/b.h,1/b.l)
    def intersect(a,b):
        l=max(a.l,b.l);h=min(a.h,b.h)
        return I(l,h) if l<=h else None
    def split(a):
        m=(a.l+a.h)/2
        return (I(a.l,m),I(m,a.h))
    def out(a):return [float(a.l),float(a.h)]
def P(x):return I(F(x),F(x))
one=P(1)
def dy(a,b):return I(F(a,Q),F(b,Q))
def mm(A,B):
    a,b,c,d=A;e,f,g,h=B
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def im(A,x):
    a,b,c,d=A
    def f(z):return (a*z+b)/(c*z+d)
    z=f(x.l),f(x.h)
    return I(min(z),max(z))
def sh(A,x):
    a,b,c,d=A
    return im((a,c,b,d),x)
def at(A):return A[0]*A[3]-A[1]*A[2]
data=Path(argv[1]).read_text().splitlines()
N,W,D,T,q=map(int,data[0].split());assert q==Q
states=[list(map(int,z.split())) for z in data[1:N+1]]
cuts=list(map(int,data[N+1].split()))
def row(z):
    rid,x,y,r,h=z
    g,k=divmod(rid,W);i,j=divmod(g//2,N)
    return i,j,g%2,k-W,x,y,r,h
def key(s):return tuple(map(int,s.split(':')))
def box(z):
    i,j,sg,k,x,y,r,h=row(z)
    def shape(i,n):
        a,b=states[i][3:5];return a+(b-a)*n//32
    return (dy(shape(i,x*4),shape(i,x*4+4)),dy(shape(j,y*4),shape(j,y*4+4)),dy(cuts[W*T+k*T+r*T//8],cuts[W*T+k*T+(r+1)*T//8]), I(F(h,D),F(h+1,D)))
def ends(i):return dy(*states[i][5:7]),dy(*states[i][7:9])
def norm(x,r,m,M):
    # Monotone in x and r on the hull; monotone decreasing in m and M.
    # Clamp to [0,1] because all descendants lie inside the original hull.
    def ev(x,r,m,M):return (x-m)*(1+r*M)/((M-m)*(1+r*x))
    return I(max(F(0),ev(x.l,r.l,m.h,M.h)),min(F(1),ev(x.h,r.h,m.l,M.l)))
def width(A,child,i,r):
    # exact width using determinant and positive denominators; avoids subtraction.
    x,y=ends(child)
    m,M=ends(i)
    a,b,c,d=A
    wr=(y-x)/( (P(c)*x+P(d))*(P(c)*y+P(d)) )
    wr=wr*(one+r*m)*(one+r*M)/( (M-m)*(one+r*im(A,x))*(one+r*im(A,y)) )
    return wr
def lower(A,child,i,r):
    x,y=ends(child);m,M=ends(i)
    return norm(im(A,x if at(A)>0 else y),r,m,M)
edges=[]
for line in Path(argv[2]).read_text().splitlines():
    if not line.startswith("EDGE "):continue
    _,p,c,*t=line.split();v=list(map(int,t))
    edges.append((key(p),key(c),tuple(v[:4]),tuple(v[4:8]),*v[8:]))
assert edges
root=edges[0][0];ri,rj,rs,*_=row(root)
assert rs==0
A=B=(1,0,0,1);swapped=False;flipped=False
plan=[]
for p,c,X,Y,n,m,k,lo,hi,hl,hh in edges:
    P0=box(p)
    par=row(p)[2]^((n+m)&1)
    # The previous orientation is already recorded in A, B. Compose moves in original arm order.
    if swapped:A,B=mm(A,Y),mm(B,X)
    else:A,B=mm(A,X),mm(B,Y)
    flipped^=bool((n&1)^(par and k>=0))
    swapped^=k>=0
    ci,cj,*_=row(c)
    plan.append((p,c,A,B,swapped,flipped,ci if not swapped else cj,cj if not swapped else ci,I(F(hl,D*Q),F(hh,D*Q))))
def reach(b,details=False):
    x,y,r,H=b
    start=P(0);span=one;flip=False
    for ii,(p,c,A,B,swap,rev,i,j,clip) in enumerate(plan):
        # Before following the donor, required parent segment must overlap current root height.
        if flip:clip=one-clip
        H=H.intersect(start+span*clip)
        if H is None:return ii,"parent height"
        sx,sy=sh(A,x),sh(B,y)
        wx,wy=width(A,i,ri,x),width(B,j,rj,y)
        ratio=r*wy/wx
        if swap:sx,sy,ratio=sy,sx,one/ratio
        cx,cy,cr,ch=box(c)
        if sx.intersect(cx) is None or sy.intersect(cy) is None:
            if details: print("shape reject",ii,c,sx.out(),cx.out(),sy.out(),cy.out())
            return ii,"shape"
        if ratio.intersect(cr) is None:return ii,"ratio"
        start=(lower(A,i,ri,x)+r*lower(B,j,rj,y))/(one+r)
        span=(wx+r*wy)/(one+r)
        flip=rev
        if rev:ch=one-ch
        H=H.intersect(start+span*ch)
        if H is None:return ii,"child height"
        if details:print(ii,c,sx.out(),sy.out(),ratio.out(),H.out(),(start+span*ch).out())
    return len(plan),"possible"
initial=box(root)
print("root",root,[v.out() for v in initial])
print("wide",reach(initial,True))
maxd=int(argv[3]) if len(argv)>3 else 12
queue=[(initial,0)];reasons=Counter();possible=[];cnt=0
while queue:
    b,d=queue.pop();cnt+=1
    level,why=reach(b)
    if why!="possible":reasons[(level,why)]+=1;continue
    if d==maxd:possible.append(b);continue
    # Height constrained analytically, divide only root x,y,ratio.
    k=d%3
    for v in b[k].split():queue.append((b[:k]+(v,)+b[k+1:],d+1))
print("boxes",cnt,"excluded",sorted(reasons.items()),"unexcluded leaves",len(possible))
if possible:
    print("surviving sample",[v.out() for v in possible[0]])
