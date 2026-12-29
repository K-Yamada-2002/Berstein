"""Independent seam maxima, small-prime tests, and exact periodic examples."""
from collections import defaultdict
from fractions import Fraction as F
from importlib.util import module_from_spec,spec_from_file_location
from itertools import product
import json
from math import gcd, isqrt
from pathlib import Path
import sys


HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-28-run"))
import eleven

G=eleven.d.guard
VALUE=eleven.VALUE
A,B="1231","111111"
O=(1,0,0,1)


def mat(u):
    a,b,c,d=O
    for x in map(int,u):
        a,b,c,d=b,a+x*b,d,c+x*d
    return a,b,c,d


def mul(m,n):
    a,b,c,d=m
    e,f,g,h=n
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h


def inv(m):
    a,b,c,d=m
    e=a*d-b*c
    assert e in (-1,1)
    return e*d,-e*b,-e*c,e*a


def rev(m):
    a,b,c,d=m
    return a,c,b,d


def finite():
    x=mul(inv(mat("11")),mat("12"))
    y=mul(inv(mat("11")),mat("21"))
    assert x==(1,1,0,1)
    assert mul(mul(x,y),inv(x))==(1,0,1,1)
    k=F(1,3)+F(2,8)+F(1,2)-F(2,48)-F(4,80)
    assert k<1
    table={}
    for p in (2,3,5,7,11,13,17):
        values=[]
        for e in (-1,1):
            cols={(b,d) for b in range(p) for d in range(p) if b or d}
            bad=set()
            for a,b,c,d in product(range(p),repeat=4):
                if (a*d-b*c-e)%p==0 and d==0 and (b-c)*(b+c)%p==0:
                    bad.add((b,d))
            assert bad=={(b,0) for b in range(1,p) if b*b%p in {1,(-1)%p}}
            assert len(bad)<=(1 if p==2 else 2 if p in (3,7) else 4)
            values.append(str(F(len(bad),len(cols))))
        table[p]=values
    return dict(shears=[x,y],sum_upper=str(k),column_fractions=table)


def seam(nodes,edges,mark):
    word="11112"+str(mark)+A
    nxt=defaultdict(set)
    for i,d,j in edges:
        nxt[i].add((d,j))
        nxt[~j].add((d,~i))
    h=len(nodes)
    for i,w,j in ((1,word,32),(32,word[::-1],1)):
        cur=~i
        for k,d in enumerate(w):
            target=h if k+1<len(w) else j
            nxt[cur].add((int(d),target))
            h+=1
            cur=target
    alive=set(nxt)
    while any(not any(j in alive for d,j in nxt[i]) for i in alive):
        alive={i for i in alive if any(j in alive for d,j in nxt[i])}

    def largest(i):
        current=frozenset([i])
        visits={}
        digits=[]
        while (current,len(digits)%2) not in visits:
            visits[current,len(digits)%2]=len(digits)
            choices={a for j in current for a in nxt[j] if a[1] in alive}
            d=(max if len(digits)%2 else min)(a[0] for a in choices)
            digits.append(d)
            current=frozenset(j for x,j in choices if x==d)
        a=visits[current,len(digits)%2]
        return digits[:a],digits[a:]

    rivals=[]
    for i,d,j in edges:
        if d==3 and ~i in alive and j in alive:
            u,v=largest(~i),largest(j)
            l,r=G.q.enclosure(u)
            a,b=G.q.enclosure(v)
            rivals.append((3+l+a,3+r+b,i,j,u,v))
    lo=max(k[0] for k in rivals)
    ties=[]
    for l,r,i,j,u,v in rivals:
        if r>=lo:
            assert eleven.exact(u,v)==VALUE
            ties.append([i,j])
    assert len(rivals)==59 and ties==[[46,53],[49,56]]

    def upper(w):
        a,b=F(1,4),F(4,5)
        for d in map(int,w[::-1]):
            a,b=1/(d+b),1/(d+a)
        return b
    fixed=max(3+upper(word[:k][::-1])+upper(word[k+1:])
              for k,d in enumerate(word) if d=="3")
    assert fixed<F("4.3")
    return dict(word=word,candidates=len(rivals),ties=ties,fixed=str(fixed))


def symmetric():
    spec=spec_from_file_location("steep",HERE.parent/"2026-12-28-steep"/"check.py")
    st=module_from_spec(spec)
    spec.loader.exec_module(st)
    bans,cap=st.guards(F(31,7),3,4,True)
    assert cap==F(377849,85340)
    out={}
    for n,h,joins in [
            (10,(-7,8,9,4),("21","2112221")),
            (7,(-21,16,7,-3),("121112","12111112112"))]:
        a,b,c,d=h
        assert a*d-b*c==-n*n
        found={}
        for k in range(len(joins[1])+1):
            for w in map(''.join,product("12",repeat=k)):
                m=mul(h,mat(w))
                if m[1]==m[2] and (n==10 or not any(v in "31"+w+"31" for v in bans)):
                    found.setdefault(k%2,w)
        assert tuple(found[i] for i in range(2))==joins
        for i,w in enumerate(joins):
            m=mul(h,mat(w))
            a,b,c,d=m
            assert a*d-b*c==(-1)**(1+i)*n*n and b==c and min(m)>0
            out[w]=m
    return out


def checks():
    nodes,edges=G.machine(G.q.chart_data(),eleven.SIMPLE)
    assert len(nodes)==87 and len(edges)==217
    pads=G.padding(nodes,edges)
    assert max(map(len,pads))<=4
    assert mat("21111")==mul((-1,1,0,1),mat(B))
    return dict(terms=list(map(str,VALUE)),pasts=[seam(nodes,edges,s) for s in (1,2,3)],
                arithmetic=finite(),symmetric=symmetric(),example=example())


def enclose(w):
    a,b,c,d=mat(w)
    return sorted((F(b,d),F(a+b,c+d)))


def example():
    u="123122121131113221112113122211111311211112111111211321111121211112121211122"
    v="1111112121112121211222112211111211121321112113112132121122111111111311211122"
    vc="2"+v[2:]
    assert u.startswith(A) and v.startswith(B)
    assert mat(vc)==mul((-1,1,0,1),mat(v))
    step={(i,str(d)):j for i,d,j in G.machine(G.q.chart_data(),eleven.SIMPLE)[1]}
    for w,i in ((u[len(A):],32),(v[len(B):],1)):
        for d in w:
            i=step[i,d]
        assert i==16
    # Test competitors through two runs of 40 twos.
    pad="2"*40
    marked=v[::-1]+"3"+u
    maximum=F(0)
    for word in [marked]+[vc[::-1]+s+u for s in "123"]:
        for i,x in enumerate(word):
            if x!="3" or (word==marked and i==len(v)):continue
            l=enclose(word[:i][::-1]+pad)
            h=enclose(word[i+1:]+pad)
            maximum=max(maximum,3+l[1]+h[1])
    assert maximum<F("4.29")
    x,y,z=VALUE
    scale=10**180
    hi=x+y*isqrt(10*scale**2)/scale+z*isqrt(165*scale**2)/scale
    lo=hi+(y+z)/scale
    a0,b0=enclose(u)
    a1,b1=enclose(v)
    left,right=3+a0+a1,3+b0+b1
    assert hi-F(21,10**37)<left<=right<lo-F(19,10**37)

    J=pad+"21"+pad
    W=u+J+v[::-1]
    a,b,c,d=mat(W)
    N=3*d+b+c
    e=a*d-b*c
    assert mat(u+J+vc[::-1])==(b-a,b,d-c,d)
    assert mat("3"+W)[0]+mat("3"+W)[3]==N
    assert gcd(b-c,d)==gcd(b+c,d)==1
    assert gcd(N,d)==gcd(N*N+4*e,d*d)==1
    sq=F(N*N+4*e,d*d)
    assert left<F(N,d)<right and left*left<sq<right*right
    assert d>10**72 and (5*d)**2<3**310
    assert 10**144<(d*d)*2
    return dict(arms=[u,v],middle=J,period=len(W)+1,sign=e,denominator=d,trace=N,
                rational=str(F(N,d)),periodic_square=str(sq),rival_upper=str(maximum))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(checks(),indent=2))
