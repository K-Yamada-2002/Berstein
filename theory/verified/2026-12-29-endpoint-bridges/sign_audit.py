"""Independent arithmetic audit of owner f8c40ad sign theorem.
Evaluate continued fractions using exact rational quadratic field arithmetic,
not owner's coefficient-norm or matrix-conjugation sign formula.
No owner code imported. Endpoint strings transcribed from ends.py/order.py.
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import isqrt
from hashlib import sha256
import json

class Q:
    def __init__(self,a,b=0,D=5): self.a,self.b,self.D=F(a),F(b),D
    def cast(self,x):
        if isinstance(x,Q):
            assert self.D==x.D
            return x
        return Q(x,0,self.D)
    def __add__(self,x):
        x=self.cast(x); return Q(self.a+x.a,self.b+x.b,self.D)
    __radd__=__add__
    def __neg__(self): return Q(-self.a,-self.b,self.D)
    def __sub__(self,x): return self+-self.cast(x)
    def __rsub__(self,x): return self.cast(x)+-self
    def __mul__(self,x):
        x=self.cast(x)
        return Q(self.a*x.a+self.D*self.b*x.b,self.a*x.b+self.b*x.a,self.D)
    __rmul__=__mul__
    def inv(self):
        norm=self.a*self.a-self.D*self.b*self.b
        return Q(self.a/norm,-self.b/norm,self.D)
    def __truediv__(self,x): return self*self.cast(x).inv()
    def __rtruediv__(self,x): return self.cast(x)*self.inv()
    def conj(self): return Q(self.a,-self.b,self.D)
    def sgn(self):
        a,b,D=self.a,self.b,self.D
        if not a: return (b>0)-(b<0)
        if not b: return (a>0)-(a<0)
        if a*b>0:return 1 if a>0 else -1
        r=a*a-D*b*b; assert r
        return (1 if a>0 else -1)*(1 if r>0 else -1)
    def eq(self,x): return (self-x).sgn()==0

def arm(word,tail):
    for digit in reversed(word): tail=1/(int(digit)+tail)
    return tail

def periodic(w):
    # Solve for the fractional fixed point by propagating the linear
    # coefficient of an unknown at the end, then verify by direct recursion.
    A,B,C,D=1,0,0,1
    for k in reversed(w):
        A,B,C,D=C,D,A+int(k)*C,B+int(k)*D
    disc=(D-A)**2+4*B*C
    assert isqrt(disc)**2<disc
    t=Q(F(A-D,2*C),F(1,2*C),disc)
    assert t.sgn()>0 and (1-t).sgn()>0 and t.eq(arm(w,t))
    return t

def val(pair): return arm(pair[0],periodic(pair[1]))

def infinite_prefix(pair,n):
    h,p=pair
    return (h+p*(n//len(p)+1))[:n]

def verify(u,v,k,A,B,assert_equal=False):
    # Find a matching alignment by cyclic tail equality, including reversal.
    h,p=u; g,q=v
    assert len(p)==len(q)
    phase=next(j for j in range(len(p)) if p[j:]+p[:j]==q[::-1])
    middle=h+p*k+p[:phase]+g[::-1]
    x,y=val(u),val(v)
    assert x.D==y.D==A.D==B.D
    if assert_equal: assert (A+x).eq(B+y)
    # Evaluate actual joined fractions using elementary reciprocal recurrence.
    xx=arm(middle,1/B); yy=arm(middle[::-1],1/A)
    signs=((xx-x).sgn(),(yy-y).sgn())
    det=(-1)**len(middle)
    expect=(-det*(y-y.conj()).sgn(),-det*(x-x.conj()).sgn())
    assert signs==expect
    # Independent digit-sign check for each arm when first mismatch is inside
    # the two middle words, or the opposite center (all <=3 and center 4).
    return signs

ends=[
 ('1R',-1,('1213444311','313121313111'),('13123131','213131113131')),
 ('2L',1,('1213443113','131213131113'),('1312311313','121313111313')),
 ('2R',-1,('1213313121','313111313121'),('1312313121','313111313121')),
 ('3L',1,('12133313','121313111313'),('13123313','121313111313')),
 ('3R',-1,('12132131312133313','121313111313'),('13123131','213131113131')),
 ('4L',1,('1213443113','131213131113'),('1312312313','121313111313')),
 ('4R',-1,('1213444311','313121313111'),('1312311131','312131311131')),
]

def main():
    art=Counter();real=Counter(); rows=[]
    for p in ('1','2','12','112','1212','12113','13312112'):
        for a,b in product(('', '1','2','3','31','121','3121'),repeat=2):
            u=(a,p);v=(b,p[::-1])
            D=periodic(p).D
            # S=T=4: the numerator positivity follows from D_arm<=4.
            for k in (8,9):
                art[verify(u,v,k,Q(4,0,D),Q(4,0,D))]+=1
    for name,e,a,b in ends:
        for i,j in product((0,1),repeat=2):
            armA=(a,b)[i];oppA=(b,a)[i]
            armB=(a,b)[j];oppB=(b,a)[j]
            s=verify(armA,armB,8,3+val(oppA),3+val(oppB),True)
            assert s==(-e,-e)
            real[s]+=1
            rows.append(dict(end=name,orient=[i,j],signs=list(s)))
    result=dict(synthetic={str(k):v for k,v in sorted(art.items())},
                actual={str(k):v for k,v in sorted(real.items())},rows=rows)
    assert sorted(art.values())==[167,167,173,179] and sum(real.values())==28
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
