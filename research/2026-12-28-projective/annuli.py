"""Uniform 12-period insertions and the two scales of a first deviation."""
from fractions import Fraction as F
import json

from cover import Table, adj, forms, height, lc, multiply, orient, raw, words
from roots import upper, value


class Q:
    """a+b sqrt(3)."""
    __slots__ = ("a","b")

    def __init__(self,a,b=0):
        if isinstance(a,Q):
            self.a,self.b = a.a,a.b
        else:
            self.a,self.b = F(a),F(b)

    def __neg__(self):
        return Q(-self.a,-self.b)

    def __add__(self,r):
        r=Q(r)
        return Q(self.a+r.a,self.b+r.b)

    __radd__=__add__

    def __sub__(self,r):
        return self+(-r)

    def __rsub__(self,r):
        return -self+r

    def __mul__(self,r):
        r=Q(r)
        return Q(self.a*r.a+3*self.b*r.b,self.a*r.b+self.b*r.a)

    __rmul__=__mul__

    def __truediv__(self,r):
        r=Q(r)
        q=r.a*r.a-3*r.b*r.b
        return self*Q(r.a/q,-r.b/q)

    def __rtruediv__(self,r):
        return Q(r)/self

    def __eq__(self,r):
        r=Q(r)
        return self.a==r.a and self.b==r.b

    def __gt__(self,r):
        t=self-r
        a,b=t.a,t.b
        if b==0:
            return a>0
        if b>0:
            return a>=0 or 3*b*b>a*a
        return a>0 and a*a>3*b*b

    def __lt__(self,r):
        return Q(r)>self


s = Q(2,-1)
rho = s*s
x = Q(-1,1)
y = Q(F(1,2),F(1,6))
beta = Q(F(5,2),F(7,6))
D = (1,-x,1,Q(1,1))
Y = raw("13")


def geom(r):
    return multiply(adj(D),multiply((r,0,0,1),D))


def annulus(t,which,distance,r):
    # Two matrix pairs of degree one in r = rho^n.
    f,h = geom(r),multiply(Y,geom(r/rho))
    if which==0:
        a,b = multiply(f,raw("1")),multiply(h,raw("11"))
        row,L,H,u = 972,1,16,-1
    elif which==1:
        a,b = multiply(h,raw("111")),multiply(f,Y)
        row,L,H,u = 142,1,35,-1
    else:
        a = multiply(f,raw("132"))
        b = multiply(multiply(Y,f),raw("11"))
        row,L,H,u = 743,1,35,-1
    i,j,sg,k = t.decode(row)
    assert sg==1 and (L,H) in t.rows[row]
    a = multiply(a,adj(t.charts[i]))
    b = orient(multiply(b,adj(t.charts[j])),1,-1)
    P,R,G,Z = forms(a,b,u)
    total = lc(1,P,1,R)
    rad = lc(t.rho[j],P,t.rho[i],R)
    S = t.unit
    d = t.grid
    fs = [lc(S,R,-t.cuts[k],total), lc(t.cuts[k+1],total,-S,R),
          lc(1,rad,S,G), lc(1,rad,-S,G), height(total,G,Z,2*L-d,2*d),
          tuple(-a for a in height(total,G,Z,2*H-d,2*d))]
    return [p+q+z*(beta-r*distance-3) for p,q,g,z in fs]


def positive(v0,v1,vm,v2,extent):
    # A cubic vanishing at 0, divided by r, on (0,extent].
    assert v0==0
    c2 = (v1+vm)/2
    c3 = (v2-4*c2-(v1-vm))/6
    c1 = v1-c2-c3
    b = extent
    assert c1+min(0,c2)*b+min(0,c3)*b*b>0


def inclusion(t):
    assert 0<s<1 and x==value(raw("12"),x) and y==value(Y,x)
    assert beta==3+x+y
    a = geom(rho)
    b = raw("12")
    assert a[0]>0 and all(p*b[0]==a[0]*q for p,q in zip(a,b))
    assert t.state("12")==t.state("1312")==3 and t.branch(3,"12")[1]==3
    assert t.decode(972)[:3]==(t.branch(3,"1")[1],t.branch(3,"11")[1],1)
    assert t.decode(142)[:3]==(t.branch(3,"111")[1],t.branch(3,"13")[1],1)
    assert t.decode(743)[:3]==(t.branch(3,"132")[1],t.branch(3,"11")[1],1)
    assert beta-F(".13")*rho*rho < F("4.5201182")
    assert F(".13")*rho > F(".008")
    count=0
    for which,lo,hi in [(0,F(".015"),F(".13")),(1,F(".008"),F(".04")),
                        (2,F("-.037"),F("-.031"))]:
        for distance in (lo,hi):
            vals = [annulus(t,which,distance,Q(j)) for j in (0,1,-1,2)]
            for v in zip(*vals):
                positive(*v,rho if which==2 else rho*rho)
                count+=1
    # Every centre at distance >=3 sees a legal length-five window.
    caps = [3+upper(a)+upper(b) for a in words(2) for b in words(2)
            if t.state(a[::-1]+"3"+b)>=0]
    assert max(caps)<F("4.38")
    # The other 3, at distance two, sees the two continuations interchanged.
    # Remove (12)^(n-1) before comparing xi and eta.
    for w,v in (("121","11"),("1213","111"),("132","11")):
        assert min(value(raw(w),F(j)) for j in ("1/4","4/5"))>upper(v)
    return dict(polynomials=count, windows=len(caps), cap=str(max(caps)))



def forced():
    low,high = F(".2637"),F(".7914")
    assert 1/(3+high)>low and 1/(1+low)<high
    lower,outer = F(".0013"),F(".0025")
    radius = Q(0,2)
    assert 3+2*value(Y,low) > beta+radius*outer*rho
    assert 3+2*value(raw("12"),high) < beta
    assert 3+value(raw("11"),high)+high < beta
    assert value(raw("2"),low)<value(raw("11"),high)

    # D(F_13(z)) times s is converted to a displacement from y
    # with pole at the conjugate of y.
    c = Q(F(1,2),F(-1,6))
    m = multiply((1,-y,1,-c),Y)
    n = (s*D[0],s*D[1],D[2],D[3])
    assert all(a*n[0]==b*m[0] for a,b in zip(m,n))
    assert y-c==radius/6

    def U(t):
        return value(D,value(Y,t))

    def V(w):
        return -value(D,w)

    def first(u,r):
        return u/(1-r*u)

    def second(v,r):
        return v/(6*s*(1+r*v/s))

    L,H = U(low),U(high)
    hi11 = value(raw("11"),high)
    l,h = V(hi11),V(low)
    assert 0<L<H<1 and 0<l<h<1
    # xi above x, eta <= xi. This upper bound also applies if eta < x.
    assert first(H,rho)+first(s*H,rho)/6 < F(".0177")
    assert F(".0177")*rho < lower
    assert L-s*h/6 > outer
    assert first(H,rho) < l/(6*s*rho*(1+s*l))
    assert first(H,rho)-second(l,rho) < F(".00031") < lower
    upper12 = value(raw("12"),high)
    assert hi11 < x < upper12
    assert first(U(upper12),rho) < second(l,rho)
    assert first(H,rho) < second(V(value(raw("11"),upper12)),rho)
    assert upper12 > value(raw("2"),low)
    # For n >= 2 the second 3 on xi gives T <= F_13(eta) < y.
    upper2 = value(raw("2"),low)
    assert first(U(value(Y,upper2)),rho*rho) < second(l,rho*rho)
    assert first(U(y),rho*rho) < second(V(value(raw("11"),value(Y,hi11))),rho*rho)
    assert first(H,rho) < second(V(value(raw("11"),value(Y,upper2))),rho)
    # Relative order of the included and excluded windows.
    assert radius*outer < F(".031") < F(".037")
    assert F(".037")*rho < radius*lower
    assert beta+radius*outer*rho*rho < F("4.520771")
    return dict(windows=[str(lower),str(outer)],unit="2 sqrt(3) rho^k",
                bands=[".031",".037"],band_unit="rho^k")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    print(json.dumps(dict(insert=inclusion(Table()),separate=forced()),sort_keys=True,indent=2))
