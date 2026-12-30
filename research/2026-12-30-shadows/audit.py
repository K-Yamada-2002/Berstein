"""Second entrance calculation and direct rational exclusion near the peak.

Share only the proposed rows and the older projective table implementation.
Use rational enclosures throughout, without importing gold.py or lower.py.
"""
from fractions import Fraction as F
from pathlib import Path
import ast
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-28-projective"))
from cover import Table, multiply, adj, orient, forms


def mat(w):
    a = 1,0,0,1
    for j in reversed(w):
        a = multiply((0,1,1,int(j)),a)
    return a


def value(w,x):
    p,q,c,d = mat(w)
    return (p*x+q)/(c*x+d)


def hull(w,l=F(0),r=F(1)):
    return tuple(sorted((value(w,l),value(w,r))))


def inv(x):
    a,b = x
    assert a*b>0
    return 1/b,1/a


def prod(x,y):
    a = [p*q for p in x for q in y]
    return min(a),max(a)


def scale(x,c):
    return prod(x,(c,c))


def plus(x,y):
    return x[0]+y[0],x[1]+y[1]


def diff(x,y):
    return plus(x,scale(y,-1))


P = "1211211131211113112132"
Q = "13432121211222123"
G = hull("1"*200)
X,Y = hull(P,*G),hull(Q,*G)
S = plus(X,Y)
T = inv(diff(scale(Y,16),(12,12)))
R = prod(prod(G,G),prod(G,G))


def exclude():
    b = F(".48438298420832455163436078048138219")
    x = F(".72063789028211892307344888350402627")
    y = 1+b-x
    u = 1/T[1]
    r,g = F("1e-18"),F("1e-23")
    assert b-g<S[0]-1<S[1]-1<b+g
    for w,v in ((P,x),(Q,y)):
        l,h = hull(w+"1"*8)
        assert l<v-r-g<v+r+g<h
    lengths = []
    for pos,stop in ((F(0),x-r),(x+r,y-r),(y+r,F(1))):
        n = 0
        while pos<=stop:
            end = pos
            for j in (0,1):
                z = pos-j*b
                p,q = z.numerator,z.denominator
                a,c,d,e = 1,0,0,1
                while q:
                    digit,rem = divmod(p,q)
                    a,c,d,e = a*digit+c,a,d*digit+e,d
                    mid = F(a,d)+j*b
                    radius = u/(d*d)-j*g
                    if mid-radius<pos<mid+radius:
                        end = max(end,mid+radius)
                        break
                    p,q = q,rem
            assert end>pos and n<200
            n += 1
            pos = end
        lengths.append(n)
    return lengths


def plane(t,w,v,row,l,h):
    address,k = divmod(row,t.width)
    i,j = divmod(address//2,t.n)
    e = 1 if address%2==0 else -1
    assert e==(-1)**(len(w)+len(v)) and (l,h) in t.rows[row]
    legs = []
    for s,u in ((i,w),(j,v)):
        label = max((a for a in t.labels if u.endswith(a)),key=len)
        assert label==t.labels[s]
        legs.append(multiply(mat(u),adj(t.charts[s])))
    u = (-1)**len(w)
    H = forms(legs[0],orient(legs[1],1,e),u)

    def at(z):
        a,b,c,d = (p+q+g*z for p,q,_,g in H)
        m = a+b
        n = t.rho[j]*a+t.rho[i]*b
        def check(h):
            return 1296*d-(h-18)*(36*m+(h-18)*c)
        return (m,b*t.unit-t.cuts[k]*m,t.cuts[k+1]*m-b*t.unit,
                n-t.unit*c,n+t.unit*c,check(l),-check(h))
    return at


def height(w):
    # Evaluate the error at every convergent directly on the whole cylinder.
    x,y = hull(w,F(1,4),F(4,5))
    assert not set(w)-set("1234") and "4" not in w[-2:]
    for k in range(len(w)):
        _,p,_,q = mat(w[:k])
        assert (q*x-p)*(q*y-p)>0
        assert 1/(q*min(abs(q*x-p),abs(q*y-p))) < T[0]


def outside(t,name):
    spans = []
    for line in (HERE/name).read_text().splitlines():
        a,b,m,*rest = line.split()
        height(a)
        height(b)
        f = plane(t,a,b,*map(int,rest))
        u,v = (1,2) if m=="1" else (2,1)
        l,h = F(0),F(1,2)
        for r,s in zip(f(u),f(v),strict=True):
            if r<0:
                assert s>0
                l = max(l,F(r,r-s))
            if s<0:
                assert r>0
                h = min(h,F(r,r-s))
        assert l<h and min(f(u+(v-u)*l)[0],f(u+(v-u)*h)[0])>0
        spans.append((l,h))
    spans.sort()
    low,high = spans[0]
    for l,h in spans[1:]:
        assert l<=high
        high = max(high,h)
    return low,high


def samples():
    for item in ast.parse((HERE/"prove.py").read_text()).body:
        if isinstance(item,ast.Assign) and item.targets[0].id in ("LEFT","RIGHT"):
            yield from ast.literal_eval(item.value)


def middle(t):
    powers = [(F(1),F(1)),R,prod(R,R)]
    coeff = []
    for i in range(3):
        x,y,z = (powers[(i+j)%3] for j in range(3))
        a = inv(prod(diff(x,y),diff(x,z)))
        c = prod(a,prod(y,z))
        b = diff(c,scale(prod(a,plus(y,z)),F(1,2)))
        coeff.append((c,b,prod(a,prod(diff(powers[0],y),diff(powers[0],z)))))
    count = 0
    for u,v,row,l,h,left,right in samples():
        for d in (left,right):
            values = []
            for m,x in enumerate(powers):
                a,b = P+"1"*(8+2*m)+u,Q+"1"*(8+2*m)+v
                height(a)
                height(b)
                at = plane(t,a,b,row,l,h)
                lo,hi = plus(S,scale(x,F(d,10**20)))
                values.append([tuple(sorted(p)) for p in zip(at(lo),at(hi),strict=True)])
            for face in zip(*values,strict=True):
                for col in zip(*coeff,strict=True):
                    assert sum(prod(x,y)[0] for x,y in zip(face,col,strict=True))>0
                    count += 1
    return count


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    t = Table()
    print("exclusions",exclude())
    a,b = outside(t,"left.txt")
    c,d = outside(t,"right.txt")
    assert a==0 and d==F(1,2)
    assert b>S[1]-1-F(30,10**18) and c<S[0]-1+F(32,10**18)
    print("controls",middle(t))
