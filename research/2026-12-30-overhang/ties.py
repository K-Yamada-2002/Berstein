"""Equal derivatives at two different endpoints. All comparisons are exact."""
from fractions import Fraction as F
from functools import lru_cache, total_ordering
from math import isqrt
import json

from itertools import product

from models import ROOT, STATES, Tails, turn, words

D = 2805
BLOCK = "3133"
PAIRS = (("321333","331233"),("32121333","33121233"),("33312333","33213333"))
UNIT = 10**26
GAP = F(1,10**12)


@total_ordering
class Q:
    """Real quadratic field with the positive root."""
    def __init__(self,a,b=0):
        if isinstance(a,Q):
            assert b==0
            self.a,self.b = a.a,a.b
        else:
            self.a,self.b = F(a),F(b)

    def __add__(self,v):
        v = Q(v)
        return Q(self.a+v.a,self.b+v.b)

    __radd__ = __add__

    def __neg__(self):
        return Q(-self.a,-self.b)

    def __sub__(self,v):
        return self+(-Q(v))

    def __rsub__(self,v):
        return Q(v)-self

    def __mul__(self,v):
        v = Q(v)
        return Q(self.a*v.a+D*self.b*v.b,self.a*v.b+self.b*v.a)

    __rmul__ = __mul__

    def __truediv__(self,v):
        v = Q(v)
        a = v.a*v.a-D*v.b*v.b
        return self*Q(v.a/a,-v.b/a)

    def __rtruediv__(self,v):
        return Q(v)/self

    def __eq__(self,v):
        x = self-v
        return x.a==x.b==0

    def __lt__(self,v):
        x = self-v
        if x.a==0:
            return x.b<0
        if x.b==0 or (x.a>0)==(x.b>0):
            return x.a<0
        return (x.a*x.a>D*x.b*x.b)==(x.a<0)

    def data(self):
        return [str(self.a),str(self.b)]

    def floor(self,scale=UNIT):
        t = UNIT*scale
        while True:
            u = isqrt(D*t*t)
            i,j = ((self.a+self.b*F(u+h,t))*scale//1 for h in (0,1))
            if i==j:
                assert i<=self*scale<i+1
                return i
            t *= UNIT


def matrix(w):
    a,b,c,d = 1,0,0,1
    for e in map(int,w):
        a,b,c,d = b,a+e*b,d,c+e*d
    assert a*d-b*c==(-1)**len(w)
    return a,b,c,d


def act(t,x):
    a,b,c,d = t
    return (a*x+b)/(c*x+d)


def multiply(left,right):
    a,b,c,d = left
    w,x,y,z = right
    return a*w+b*y,a*x+b*z,c*w+d*y,c*x+d*z


def period(w):
    a,b,c,d = matrix(w)
    assert (a+d)**2-4==D and a*d-b*c==1 and c>0
    v = Q(a-d,1)/(2*c)
    assert 0<v<1 and act((a,b,c,d),v)==v
    return v


m,M,r = map(period,(BLOCK,"1333",BLOCK[::-1]))
Z = (1+r*M)/(M-m),-m*(1+r*M)/(M-m),r,Q(1)
assert act(Z,m)==0 and act(Z,M)==1


def conjugate(w):
    a,b,c,d = Z
    h = multiply(multiply(Z,matrix(w)),(d,-b,-c,a))
    v,t,g,h0 = (a/h[-1] for a in h)
    assert h0==1 and g>-1 and t>=0 and (v+ t)/(g+1)<=1
    return t,v-t*g,g


def exact():
    a,s,b = conjugate(BLOCK)
    assert a==0 and b==0 and F(1,3000)<s<F(1,2500)
    records = []
    assert isqrt(D)**2<D
    for u,v in PAIRS:
        x,l,g = conjugate(u)
        y,k,h = conjugate(v)
        assert 0<x<y<1 and F(16,100)<x+y<F(17,100)
        assert l==k and F(1,10**8)<l<F(1,10**5)
        assert -F(1,2)<g<F(1,2) and -F(1,2)<h<F(1,2)
        assert g!=h
        records.append(dict(words=[u,v],sum=(x+y).data(),slope=l.data(),
                            bends=[g.data(),h.data()]))
    return dict(m=m.data(),M=M.data(),r=r.data(),ratio=s.data(),ties=records)


def follow(c,x,w):
    for d in map(int,w):
        x = c.edges[x][d-1]
        assert x>=0
    return x


def endpoint(c,i,h,w):
    y = i,h
    for d in map(int,w):
        digit,y = turn(c,*y)
        assert digit==d
    assert y==(i,h)


@lru_cache(None)
def model(name):
    c = Tails(name)
    i = c.start
    endpoint(c,i,0,BLOCK)
    endpoint(c,i,1,"1333")
    assert all(follow(c,i,w)==i for pair in PAIRS for w in pair)
    j = follow(c,i,BLOCK[:-1])
    assert c.edges[j]==(-1,-1,i)
    return c,i


@lru_cache(None)
def hull(name,w):
    c,i = model(name)
    j = follow(c,i,w)
    ends = []
    for side in (0,1):
        y = j,side
        tail = ""
        for _ in range(72):
            d,y = turn(c,*y)
            tail += str(d)
        t = multiply(Z,matrix(w+tail))
        lo,hi = sorted(act(t,F(b)) for b in (0,1))
        ends.append((max(0,lo.floor()),min(UNIT,hi.floor()+1)))
    (a,b),(d,e) = sorted(ends)
    assert 0<=a<=b<d<=e<=UNIT and max(b-a,e-d)<=3
    return a,b,d,e,j


def isolate(name,u,v):
    c,i = model(name)
    t = conjugate(u)[0]+conjugate(v)[0]
    p = t.floor()
    w = GAP*UNIT
    assert w.denominator==1
    seen = set()
    cuts = []
    def visit(x,y):
        a,_,_,b,j = hull(name,x)
        d,_,_,e,k = hull(name,y)
        if b+e<p-w:
            cuts.append(p-b-e)
            return
        if a+d>p+1+w:
            cuts.append(a+d-p-1)
            return
        for s,t in ((u,v),(v,u)):
            if x.startswith(s) and y.startswith(t):
                seen.add((s,t))
                return
        assert len(x)+len(y)<80
        if b-a>=e-d:
            for digit,h in enumerate(c.edges[j],1):
                if h>=0:
                    visit(x+str(digit),y)
        else:
            for digit,h in enumerate(c.edges[k],1):
                if h>=0:
                    visit(x,y+str(digit))
    visit("","")
    assert seen=={(u,v),(v,u)}
    return [len(cuts),str(F(min(cuts),UNIT))]


def greedy(name,r):
    """Every possible greedy prefix, up to a small error in each endpoint."""
    u,v = PAIRS[2 if r==4 else 1]
    t = (conjugate(u)[0]+conjugate(v)[0]).floor()
    margin = UNIT//10**10
    a,b,d,e,_ = hull(name,BLOCK[:-2])
    _,z,_,w,_ = hull(name,BLOCK)
    assert d-b>90*w and z<=2

    def bounds(w,k):
        # k=-1 is just before the final forced 3 of the last block.
        a,b,d,e,_ = hull(name,w[:max(0,k)])
        return a-margin,b+margin,d-b-2*margin,e-a+2*margin

    pairs = {(-1,-1)}
    for j in range(-2,r+1):
        assert pairs
        nxt = set()
        for k,l in sorted(pairs):
            assert k+l==j and k<=len(u) and l<=len(v)
            a,b,p,q = bounds(u,k)
            d,e,x,y = bounds(v,l)
            assert p>0 and x>0
            if j==r:
                assert min(k,l)>=1
                assert q<3*x and y<3*p
                assert 10*(t-margin-b-e)>q+y
                assert 10*(t+1+margin-a-d)<9*(p+x)
            if q>=x:
                nxt.add((k+1,l))
            if y>=p:
                nxt.add((k,l+1))
        if j==r:
            return sorted(pairs)
        pairs = nxt
    raise AssertionError


def core(name):
    c,i = model(name)
    live = {i}
    for _ in range(c.n):
        live |= {j for x in live for j in c.edges[x] if j>=0}
    left = set(range(c.n))
    for _ in range(c.n):
        left = {j for x in left for j in c.edges[x] if j>=0}
    assert live==left
    back = {i}
    for _ in range(c.n):
        back |= {j for j in live if set(c.edges[j]) & back}
    assert back==live
    assert all(any(c.edges[j][d]==j for j in live) for d in (0,1))
    # The switch to Hazel uses a run of 20 twos only after reading
    # them legally. A binary loop is also needed after the minimum.
    assert follow(c,i,"2"*20)>=0
    hazel = json.loads((ROOT/"2026-12-20-width/hazel.json").read_bytes())["bans"]
    assert "131" in words(name)
    assert max(map(len,hazel))<20 and all("131" in w for w in hazel)
    assert c.memory<=20
    assert all("22" not in w for w in (BLOCK,"1333",*(x for p in PAIRS for x in p)))
    return len(live)


def drift():
    assert 2*act(Z,F(5,14))>F(17,100)
    assert conjugate(PAIRS[0][0])[0]+conjugate(PAIRS[0][1])[0]<F(164,1000)
    assert Z[0]<3 and all(any(z in w for z in words("low")) for w in words("cp35"))
    # Work over the field with indeterminate t. The residual equation
    # after clearing denominators has degree <= 3 in t.
    out = []
    for i,(u,v) in enumerate(PAIRS):
        a,l,g = conjugate(u)
        b,k,d = conjugate(v)
        h = a+b
        e = (1,16,1)[i]
        assert l==k and a*g==b*d and (g-d)*(a-b)==e*l
        assert -F(1,100)<g<d<0
        assert F(7,100)<a<b<F(1,10) and b-a>F(1,1000)
        assert -F(1,100)<l+a*g<0
        # The mixed determinant identity for the mirrors is checked
        # at four values. Check all four coefficients in x,y.
        for t in map(Q,(0,1,2,3)):
            r = l*t
            A,B = 1-(l+a*g)*t,(g+d)*t

            def height(x,y):
                return A*(x+y)+B*x*y-h

            for x,y in product((0,1),repeat=2):
                X,Y = 1+g*t*x,1+d*t*y
                assert height(a+r*x/X,b+r*y/Y)*X*Y==r*height(x,y)
            assert (1+g*t*a)*(1+d*t*b)-(1+g*t*b)*(1+d*t*a)==e*r
        out.append(e)
    return out


def involution():
    def trace(v):
        return v[0]+v[3]
    data = []
    for h,(u,v) in zip((1,16,1),PAIRS):
        a,b,c,d = matrix(v)
        assert trace(multiply(matrix(u),(d,-b,-c,a)))==2+h
        x = [trace(matrix(u+BLOCK*j)) for j in (0,1)]
        assert x[0]>=400 and x==[trace(matrix(v+BLOCK*j)) for j in (0,1)]
        assert trace(matrix(BLOCK))==53
        for j,t in enumerate(x):
            U,V = matrix(u+BLOCK*j),matrix(v+BLOCK*j)
            J = tuple(r+s-n for r,s,n in zip(U,V,(t,0,0,t)))
            assert multiply(J,U)==multiply(V,J)
            assert multiply(J,J)==(t*t-4-h,0,0,t*t-4-h)
        data.append(x)
    return data


def main():
    return dict(field=exact(),traces=involution(),
                core={name:core(name) for name in STATES},drift=drift(),
                separations={name:[isolate(name,*p) for p in PAIRS] for name in STATES},
                prefixes={name:[greedy(name,r) for r in range(4,8)] for name in STATES})


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(main(),indent=2))
