"""Independent exact check: compare primitive quadratics and isolate the branch."""
from fractions import Fraction as F
from functools import reduce
from math import lcm,gcd
import json,sys
def mat(w):
    a,b,c,d=1,0,0,1
    for x in map(int,w):
        a,b,c,d=b,a+b*x,d,c+d*x
    return a,b,c,d
def normalize(p):
    g=reduce(gcd,p)
    i=next(x for x in p if x)
    return tuple(x//(g if i>0 else -g) for x in p)
def poly(p,r):
    a,b,c,d=mat(p);A,B,C,D=mat(r)
    # The original pure tail satisfies C u²+(D−A)u−B=0; undo the prefix.
    return normalize((C*d*d-(D-A)*c*d-B*c*c,
        -2*C*b*d+(D-A)*(a*d+b*c)+2*B*a*c,
        C*b*b-(D-A)*a*b-B*a*a))
def frame(w):
    a,b,c,d=mat(w)
    return sorted((F(a*x+b,c*x+d) for x in (0,1)))
def witness(r):
    if r['status']!='exact-positive':return
    x,y=r['prefixes'];p,q=r['periods']; S=F(r['height'])-3
    X,Y=poly(x,p),poly(y,q)
    a,b,c=Y;u,v=S.numerator,S.denominator
    YY=normalize((a*v*v,-2*a*u*v-b*v*v,a*u*u+b*u*v+c*v*v))
    assert X==YY and X[0]
    arm1=frame(x+(p*64)[:64]);arm2=frame(y+(q*64)[:64])
    vertex=F(-X[1],2*X[0])
    Z=(S-arm2[1],S-arm2[0])
    assert max(arm1[0],Z[0])<=min(arm1[1],Z[1])
    assert max(arm1[1],Z[1])<vertex or vertex<min(arm1[0],Z[0])
    for w,z in ((x,p),(y,q)):
        # One transient seam and every phase of the infinite period.
        W=w+z*(2+max(map(len,r['language']))//len(z))
        assert all(b not in W for b in r['language'])
    return {"height":r['height'],"exact":True,"prefix_lengths":[len(x),len(y)],"period_lengths":[len(p),len(q)],"primitive_bits":max(abs(x).bit_length() for x in X)}
if __name__=='__main__':
    for l in open(sys.argv[1]):
        p=witness(json.loads(l))
        if p is not None:print(json.dumps(p))
