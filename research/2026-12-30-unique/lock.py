"""Equation (7), a short four-word test and an improved rational displacement."""
from anchors import anchors,GRAPHS,F,matrix,follow,Q,bounds,model
import json


# a+b gamma in Z[gamma], where gamma^2=1-3 gamma.
def plus(x,y):
    a,b=x
    c,d=y
    return a+c,b+d


def neg(x):
    return -x[0],-x[1]


def minus(x,y):
    return plus(x,neg(y))


def times(x,y):
    a,b=x
    c,d=y
    return a*c+b*d,a*d+b*c-3*b*d


def scale(x,n):
    return n*x[0],n*x[1]


def sq(x): return times(x,x)


def sign(x):
    a,b=x
    u=2*a-3*b
    if not b: return (u>0)-(u<0)
    if not u or (u<0)==(b<0): return 1 if b>0 else -1
    assert u*u!=13*b*b
    return (1 if u>0 else -1)*(1 if u*u>13*b*b else -1)


def word(w):
    a,b,c,d=matrix(w)
    return (b,a),(d,c)


def dot(x,y):
    return plus(times(x[0],y[0]),times(x[1],y[1]))


def mul(M,N):
    a,b,c,d=M
    x,y,z,w=N
    return (dot((a,b),(x,z)),dot((a,b),(y,w)),dot((c,d),(x,z)),dot((c,d),(y,w)))


def equation(g,x,y):
    a,b,c,d=g
    return minus(times(dot((a,b),x),y[1]),times(dot((c,d),x),y[0]))


def involution(g,U,V):
    a,b,c,d=matrix(U)
    k,l,m,n=matrix(V)
    def L(i):return (i,0)
    h=mul(mul(tuple(map(L,(n,-l,-m,k))),g),tuple(map(L,(a,b,c,d))))
    assert plus(h[0],h[3])==(0,0)


def project(U,V,P,R):
    x,y,p,r=map(word,(U,V,P,R))
    l=dot(p,x)
    q=dot(r,y)
    num=times(sq(l),sq(r[1]))
    den=times(sq(q),sq(p[1]))
    shift=minus(times(times(y[0],q),times(r[1],sq(p[1]))),
                times(times(x[0],l),times(p[1],sq(r[1]))))
    z=(0,0)
    a=mul(mul((r[1],z,neg(r[0]),r[1]),(num,shift,z,den)),(p[1],z,p[0],p[1]))
    assert equation(a,x,y)==z
    assert equation(a,(neg(p[1]),p[0]),(neg(r[1]),r[0]))==z
    involution(a,U,V)
    return a


def size(g,k):
    a,b,c,d=g
    assert sign(plus(a,d))>0
    assert sign(minus(times(a,d),times(b,c)))>0
    n=plus(scale(sq(minus(a,d)),2),scale(plus(sq(b),sq(c)),4))
    v=sq(plus(a,d))
    # Bisection with exact sign, no floating-point conversion.
    lo,hi=0,10**k//2
    def at(x):
        return sign(minus(scale(n,10**(2*k)),scale(v,x*x)))
    assert at(lo)>0 and at(hi)<0
    while hi-lo>1:
        m=(hi+lo)//2
        if at(m)>=0:lo=m
        else:hi=m
    assert at(lo)>=0>at(hi)
    return lo


def direct(graph,origin,G,U=None,V=None):
    def cell(i,m,w):
        a,b,c,d=m
        p=(a+4*b,c+4*d)
        q=(4*a+5*b,4*c+5*d)
        l,h=sorted((p,q),key=lambda t:F(*t))
        return i,m,w,l,h,F(*h)-F(*l)

    def children(node):
        i,(a,b,c,d),w=node[:3]
        for k,j in enumerate(graph[i],1):
            if j>=0: yield cell(j,(b,a+k*b,d,c+k*d),w+str(k))

    def test(x,y):
        return sign(equation(G,((x[0],0),(x[1],0)),((y[0],0),(y[1],0))))

    start=cell(origin,matrix(""),"")
    count=cut=depth=0
    stack=[(start,start)]
    while stack:
        a,b=stack.pop()
        count+=1
        depth=max(depth,len(a[2])+len(b[2]))
        assert count<6000 and depth<80
        if U and a[2].startswith(U) and b[2].startswith(V):
            cut+=1
            continue
        if test(a[3],b[4])>0 or test(a[4],b[3])<0:continue
        if a[5]>b[5]: stack.extend((x,b) for x in children(a))
        else: stack.extend((a,y) for y in children(b))
    assert bool(cut)==bool(U)
    return dict(nodes=count,depth=depth,inside=cut)


def verify(name):
    B=anchors(name)[1]
    g,o=model(name)
    b=B.i
    assert g[b][2]==b and B.i==GRAPHS[name][1]
    lo,hi=bounds(matrix(""),B.h[b])
    assert F(lo-2,Q)>F(265,1000)
    for d,j in enumerate(g[b][:2],1):
        if j<0: continue
        p,q=bounds(matrix(str(d)),B.h[j])
        assert F(p-2,Q)>F(36,100)
    U,V,P,R="2133","11133","31133","111233"
    for w in (U,V,P,R): assert follow(g,o,w)==b
    assert len(U+V)%2
    G=project(U,V,P,R)
    a=size(G,25)
    four=direct(g,o,G,U,V)
    m=10**12
    t,u,v=57167026842,120140811393,-27825822099
    Z=tuple((n,0) for n in (m+t,u,v,m-t))
    n=size(Z,25)
    assert n<147459245*10**16
    other=direct(g,o,Z)
    return dict(name=name,words=[U,V,P,R],matrix=G,norm=a,unique=four,
                rational_norm=n,displacement=other)


if __name__=="__main__":
    print(json.dumps([verify(k) for k in GRAPHS],indent=2))
