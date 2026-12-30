"""Arithmetic in Q(s) with s = (sqrt(5)-1)/2. Sign by squaring."""
from fractions import Fraction as F
from functools import total_ordering


@total_ordering
class Gold:
    def __init__(self,a,b=0):
        if isinstance(a,Gold):
            assert b==0
            self.a,self.b = a.a,a.b
        else:
            self.a,self.b = F(a),F(b)

    def __add__(self,other):
        y = Gold(other)
        return Gold(self.a+y.a,self.b+y.b)

    __radd__ = __add__

    def __neg__(self):
        return Gold(-self.a,-self.b)

    def __sub__(self,other):
        return self + (-other)

    def __rsub__(self,other):
        return (-self) + other

    def __mul__(self,other):
        y = Gold(other)
        return Gold(self.a*y.a+self.b*y.b,
                    self.a*y.b+self.b*y.a-self.b*y.b)

    __rmul__ = __mul__

    def __truediv__(self,other):
        y = Gold(other)
        n = y.a*(y.a-y.b)-y.b*y.b
        return self*Gold((y.a-y.b)/n,-y.b/n)

    def __rtruediv__(self,other):
        return Gold(other)/self

    def __eq__(self,other):
        z = self-other
        return z.a==z.b==0

    def __lt__(self,other):
        z = self-other
        a,b = 2*z.a-z.b,z.b
        if b>0:
            return a<0 and a*a>5*b*b
        if b<0:
            return a<=0 or a*a<5*b*b
        return a<0

    def __str__(self):
        return f"{self.a} + ({self.b})s"


s = Gold(0,1)
ratio = s*s*s*s
P = "1211211131211113112132"
Q = "13432121211222123"


def matrix(w):
    a,b,c,d = 1,0,0,1
    for k in w:
        a,b,c,d = b,a+int(k)*b,d,c+int(k)*d
    return a,b,c,d


def at(w,t=s):
    a,b,c,d = matrix(w)
    return (a*t+b)/(c*t+d)


X,Y = at(P),at(Q)
BETA = X+Y-1
LIMIT = 1/(4*(4*Y-3))
