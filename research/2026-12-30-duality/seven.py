"""One opposite-contact test of determinant 7**k per k. A finite prefix only."""
from collections import Counter
from itertools import count,islice
from math import gcd
from hashlib import sha256
import json
import sys
from images import model

if not __debug__:
    raise SystemExit("enable assertions")
I=(1,0,0,1)
J=(0,-1,1,0)


def product(m,n):
    a,b,c,d=m
    u,v,w,z=n
    return a*u+b*w,a*v+b*z,c*u+d*w,c*v+d*z


def det(m):
    a,b,c,d=m
    return a*d-b*c


def inv(m):
    a,b,c,d=m
    t=det(m)
    assert abs(t)==1
    return t*d,-t*b,-t*c,t*a


def add(m,k):
    a,b,c,d=m
    return b,a+k*b,d,c+k*d


def pairs(g,o):
    layers=[[]]
    words=[("",o,I)]
    for n in count(1):
        words=[(u+str(k),j,add(m,k)) for u,i,m in words
               for k,j in enumerate(g[i],1) if j>=0]
        layer=[]
        for u,i,m in words:
            if u[-1]!="1":
                continue
            live=set()
            while i>=0 and i not in live:
                live.add(i)
                i=g[i][1]
            if i>=0:
                layer.append((u,m))
        layers.append(layer)
        if n%2:
            yield from sorted((u,v,m,p) for j in range(1,n+1) for u,m in layers[j]
                              for v,p in layers[n+1-j])


def index(k):
    w=k&(-k)
    return w+((k//w-1)//2)%w


def series(g,o,end):
    idx=max(index(k) for k in range(1,end+1))
    words=list(islice(pairs(g,o),idx))
    a,b,j,v=1,0,0,1
    for k in range(1,end+1):
        # Multiplication by 3+sqrt(2) then, if needed, 3-2sqrt(2).
        a,b=3*a+2*b,a+3*b
        if 2*b>a:
            a,b=3*a-4*b,-2*a+3*b
            j+=1
        assert 2*abs(b)<a
        v*=7
        u,w,m,p=words[index(k)-1]
        H=a-b,b,b,a+b
        G=product(product(J,p),product(H,product(inv(m),inv(J))))
        assert det(G)==v and gcd(*G)==1
        yield k,j,u,w,G


def norm(G):
    a,b,c,d=G
    return 2*(a-d)**2+4*b*b+4*c*c,(a+d)**2


def interval(m):
    a,b,c,d=m
    x,y=a+4*b,c+4*d
    u,v=4*a+5*b,4*c+5*d
    assert y>0 and v>0
    return (x,y,u,v) if x*v<u*y else (u,v,x,y)


def test(G,g,o,n):
    calls=0
    if G[0]+G[3]<0:
        G=tuple(-x for x in G)
    def visit(p,i,x,q,j,y):
        nonlocal calls
        calls+=1
        a,b,c,d=interval(p)
        e,f,l,h=interval(q)
        if a*h>b*l or e*d>f*c:
            return False
        if x==y==n:
            return True
        if x<=y:
            return any(visit(add(p,t),v,x+1,q,j,y)
                       for t,v in enumerate(g[i],1) if v>=0)
        return any(visit(p,i,x,add(q,t),v,y+1)
                   for t,v in enumerate(g[j],1) if v>=0)
    return visit(G,o,0,I,o,0),calls


def scan(name,N):
    g,o=model(name)
    stats=Counter()
    edges=[]
    last=None
    code=sha256()
    record={}
    for k,j,u,w,G in series(g,o,N):
        stats["indices"]+=1
        n=k.bit_length()
        x,y=norm(G)
        if x*4>=y:
            continue
        support,cost=test(G,g,o,n)
        stats["nodes"]+=cost
        for t in [2,3,4,6,8,10,16]:
            if x*t*t<y:
                stats["in_1_"+str(t)]+=1
                if not support:
                    stats["miss_1_"+str(t)]+=1
        code.update(f"{k} {int(support)} {cost}\n".encode())
        if not support:
            edges.append(k)
            if last is None or x*last[1]<y*last[0]:
                last=x,y
                low,high=0,10**15
                while high-low>1:
                    h=(low+high)//2
                    if h*h*y<=10**30*x:
                        low=h
                    else:
                        high=h
                record=dict(k=k,j=j,u=u,v=w,n=n,norm_floor_15=low)
    return dict(name=name,counts=dict(sorted(stats.items())),record=record,
                rejected=edges,digest=code.hexdigest())


if __name__=="__main__":
    N=int(sys.argv[1])
    print(json.dumps([scan(s,N) for s in sys.argv[2:]],indent=2))
