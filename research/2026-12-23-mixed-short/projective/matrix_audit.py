"""Independent direct rational substitution for graph-normalized projective maps."""
from fractions import Fraction as F
from random import Random
from certify import Graph,trans
from itertools import product
import sys,json
R=Random(20261223)
G=Graph(sys.argv[1])
def direct(word,x):
    for d in word[::-1]:x=1/(d+x)
    return x
def evalm(m,x):
    a,b,c,d=m;return (a*x+b)/(c*x+d)
def evalh(H,x,y):
    a,b,c,d=H;return a*x*y+b*x+c*y+d
def affine(i,u):
    a,b=G.hl[i];return (a+b)/2+(b-a)/2*u
count=0;axis_count=0
# All legal words (including zero-digit subset landings) are independently
# enumerated and evaluated by nested scalar CF transformations.
for i in range(G.N):
    def direct_axes(j,w):
        def item(v,part):
            lo,hi=G.hl[i];rad=(hi-lo)/2;mid=(lo+hi)/2
            vals=tuple((direct(w,affine(v,x))-mid)/rad for x in (F(-1),F(0),F(1)))
            return len(w),v,part,vals
        yield item(j,False)
        for p in G.parts[j]:
            if p>=0:yield item(p,True)
        if len(w)<3:
            for d,k in enumerate(G.rows[j],1):
                if k>=0:yield from direct_axes(k,w+(d,))
    E=set(direct_axes(i,()))
    A={(n,j,p,tuple(evalm(L,x) for x in (F(-1),F(0),F(1)))) for n,j,L,p in G.axis(i,3)}
    assert E==A
    axis_count+=len(E)
for i in range(G.N):
    for k in range(20):
        j=R.randrange(G.N)
        axesL=G.axis(i,3);axesR=G.axis(j,3)
        n,l,L,p=R.choice(axesL);m,r,Q,t=R.choice(axesR)
        a,q,z=F(R.randrange(-7,8),100),F(R.randrange(2,9),10),F(R.randrange(-7,8),10)
        s=R.choice([-1,1]);H=(a,1-q,s*q,z-s*a)
        H2=trans(L,H,Q)
        for x,y in product((F(-2,3),F(1,5),F(4,7)),repeat=2):
            X=evalm(L,x);Y=evalm(Q,y)
            assert evalh(H2,x,y)==evalh(H,X,Y)*(L[2]*x+L[3])*(Q[2]*y+Q[3])
            count+=1
print(json.dumps({'evaluations':count,'axis_words':axis_count,'passed':True},indent=2))
