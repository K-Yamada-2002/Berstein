"""Exact binary C2+C2 maximal gap search at a fixed rational mark."""
from fractions import Fraction as F
from functools import lru_cache
from dataclasses import dataclass
from functools import total_ordering
from decimal import Decimal,localcontext
import json,sys
@total_ordering
@dataclass(frozen=True)
class Q3:
    a:F
    b:F=F(0)
    def __add__(x,y):return Q3(x.a+y.a,x.b+y.b)
    def __sub__(x,y):return Q3(x.a-y.a,x.b-y.b)
    def inv(x):
        norm=x.a*x.a-3*x.b*x.b
        return Q3(x.a/norm,-x.b/norm)
    def sign(x):
        a,b=x.a,x.b
        if a>=0 and b>=0:return int(a>0 or b>0)
        if a<=0 and b<=0:return -int(a<0 or b<0)
        return (1 if a>0 else -1)*(1 if a*a-3*b*b>0 else -1)
    def __lt__(x,y):return (x-y).sign()<0
    def exact(x):return [str(x.a),str(x.b)]
    def dec(x):
        with localcontext() as c:
            c.prec=70
            return str(Decimal(x.a.numerator)/Decimal(x.a.denominator)+Decimal(x.b.numerator)/Decimal(x.b.denominator)*Decimal(3).sqrt())
lo=Q3(F(-1,2),F(1,2)); hi=Q3(F(-1),F(1))
@lru_cache(None)
def hull(w):
    a,b=lo,hi
    for d in reversed(w):
        d=Q3(F(int(d)))
        a,b=(d+b).inv(),(d+a).inv()
    return a,b
def run(q,max_nodes=100000,max_depth=150):
    t=Q3(q-F(3));stack=[('','')];count=below=above=0
    nearest_lower=nearest_upper=None;pairs=[]
    while stack:
        u,v=stack.pop();count+=1
        a,b=hull(u);c,d=hull(v);lb=a+c;ub=b+d
        if ub<t:
            below+=1
            if nearest_lower is None or ub>nearest_lower[0]:nearest_lower=(ub,u,v)
            continue
        if lb>t:
            above+=1
            if nearest_upper is None or lb<nearest_upper[0]:nearest_upper=(lb,u,v)
            continue
        if count>max_nodes or max(len(u),len(v))>=max_depth:
            return dict(q=str(q),closed=False,count=count,frontier=[u,v],remaining=len(stack))
        # split larger cylinder. Both positive lengths shrink uniformly.
        if b-a>=d-c:stack.extend((u+x,v)for x in '12')
        else:stack.extend((u,v+x)for x in '12')
    assert below and above and count==2*(below+above)-1
    def endpoint(r):
        h,u,v=r;z=h+Q3(F(3))
        return dict(exact=z.exact(),decimal=z.dec(),outward=[u,v])
    return dict(q=str(q),closed=True,nodes=count,below=below,above=above,lower=endpoint(nearest_lower),upper=endpoint(nearest_upper))
if __name__=='__main__':
    for q in map(F,sys.argv[1:]):print(json.dumps(run(q)),flush=True)
