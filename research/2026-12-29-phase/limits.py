"""Exact computation of the seven accumulation intervals in Q(sqrt(49321))."""
from math import isqrt
from phase import *
from profile import first_sequence

D = 49321
assert isqrt(D)**2<D


class Value:
    def __init__(self,a,b=0):
        self.a,self.b = F(a),F(b)

    def __add__(self,x):
        x = promote(x)
        return Value(self.a+x.a,self.b+x.b)

    __radd__ = __add__

    def __neg__(self):
        return Value(-self.a,-self.b)

    def __sub__(self,x):
        return self+(-x)

    def __rsub__(self,x):
        return x+(-self)

    def __mul__(self,x):
        x = promote(x)
        return Value(self.a*x.a+D*self.b*x.b,self.a*x.b+self.b*x.a)

    __rmul__ = __mul__

    def __truediv__(self,x):
        x = promote(x)
        d = x.a*x.a-D*x.b*x.b
        return self*Value(x.a/d,-x.b/d)

    def __rtruediv__(self,x):
        return promote(x)/self

    def __eq__(self,x):
        return (z:=self-x).a==0 and z.b==0

    def __lt__(self,x):
        z = self-x
        if z.b==0:
            return z.a<0
        if z.b>0:
            return z.a<0 and z.a*z.a>D*z.b*z.b
        return z.a<=0 or z.a*z.a<D*z.b*z.b

    def __gt__(self,x):
        return promote(x)<self

    def display(self):
        # Give exactly 15 digits after the point, rounded down.
        n = 10**15
        r = F(isqrt(D*10**140),10**70)
        i = (n*(self.a+r*self.b))//1
        assert i>=0 and not self<F(i,n) and self<F(i+1,n)
        return str(i//n)+"."+str(i%n).zfill(15)


def promote(x):
    return x if isinstance(x,Value) else Value(x)


Z = Value(0,1)
L = 2665+12*Z
assert L+1/L==5330 and 5329<L<5330


def gamma(j):
    w = CORE[j:]+CORE[:j]
    a,b,c,d = matrix(w)
    assert a+d==5330 and a*d-b*c==1
    z,r = (a-d+24*Z)/(2*c),(a-d+24*Z)/(2*b)
    g = z/(1+z*r)
    assert g==b/(24*Z)
    return g


def directions(label,pair):
    seq = []
    for h,arm in enumerate(pair):
        for k,(_,q),(_,u) in first_sequence(label,arm):
            j = phase(arm,k)
            s = (u-q/L)/(L-1/L)
            m = 0
            while s>L:
                s = s/L
                m += 1
            assert 1<s<L
            seq.append((s,h,j,m))
    seq.sort(key=lambda z:z[0])
    assert len(seq)==6 and all(a[0]<b[0] for a,b in zip(seq,seq[1:]))
    return seq


def law(label,pair):
    seq = directions(label,pair)
    p,q = order.algebraic(pair,D,24)
    tau = Value(p,q)
    assert A<tau<B
    row = []
    for i,(s,h,j,m) in enumerate(seq):
        # Event at s. Use the most recent event on the other arm.
        end = seq[i+1][0] if i<5 else seq[0][0]*L
        current = [x for x in seq[:i] if x[1]!=h]
        if current:
            u,_,k,_ = current[-1]
        else:
            u,_,k,_ = [x for x in seq if x[1]!=h][-1]
            u = u/L
        assert u<s<end
        w = (gamma(j)-1/tau)/(s*s)+(gamma(k)-1/tau)/(u*u)
        row.append((s,h,j,m,w*s*s,w*end*end))
    for x,y in zip(row,row[1:]+row[:1]):
        assert 0<x[4]<x[5] and y[4]<x[5]
    ordered = sorted((a,b) for _,_,_,_,a,b in row)
    lo,hi = ordered[0]
    for a,b in ordered[1:]:
        assert a<hi
        hi = max(hi,b)
    assert 0<lo<hi<2*F(11,50)
    return dict(minimum=lo.display(),maximum=hi.display(),
                steps=[[s.display(),h,j,m,a.display(),b.display()] for s,h,j,m,a,b in row])


if __name__=="__main__":
    print(json.dumps({lab:law(lab,pair) for lab,e,pair,*_ in cases() if lab!=PERIODIC},indent=2))
