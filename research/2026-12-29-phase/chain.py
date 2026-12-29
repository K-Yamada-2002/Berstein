"""Exact comparisons at the heads and at every later convergent."""
from math import isqrt
from phase import *
import start

DELTA = F(1,10**6)
MAX = F(11,50)
SMALL = F(1,100)


def preperiod(arm,k0,e,lower):
    x,y = tails(digits(arm,90))
    q0 = convergent(arm,k0)[1]
    t = lower-DELTA
    for k in range(k0):
        p,q = convergent(arm,k)
        sign = (-1)**(k+1)
        z = t*t+F(4*sign,q*q)
        floor = isqrt(z*10**60//1)
        width = 2/(t+F(floor,10**30))
        dist = q*q*min(sign*(F(p,q)-w) for w in (x,y))
        assert dist-width>(SMALL*F(q,q0)**2 if sign==e else 0)


def bound(arm,k,periodic):
    # Positions k, or all k+12n. Only the last k-len(head) digits
    # of the past are needed in the second case.
    head,period = arm
    s = digits(arm,k)
    _,_,c,q = matrix(s)
    r = (F(c,q),)*2
    if periodic:
        assert k>=len(head)+12
        a,b,c,d = matrix(s[len(head):][::-1])
        r = sorted([F(b,d),F(a+b,c+d)])
    z,w = tails(digits(arm,k+72)[k:])
    gl,gu = z/(1+r[1]*z),w/(1+r[0]*w)
    # Lower/upper near-edge distances and lower far-edge distance,
    # multiplied by q^2. Uniform over A to B, independent of sign.
    lo,hi = 1/B-F(1,q*q),1/A+F(1,q*q)
    return gl-hi,gu-lo,gl+lo,r


def check_arm(label,e,arm,lower):
    k0 = initial(label,arm)
    assert (-1)**(k0+1)==e
    preperiod(arm,k0,e,lower)
    records = []
    for k in range(k0,k0+24):
        broad = k>=k0+12
        cl,cu,far,r = bound(arm,k,broad)
        assert cl>0 and far>F(2,5)
        if phase(arm,k) not in MARKS:
            continue
        assert (-1)**(k+1)==e and cu<SMALL
        cut = next_mark(arm,k)
        for i in range(k+1,cut+1):
            if (-1)**(i+1)!=e:
                continue
            _,c,_,d = matrix(digits(arm,i)[k:])
            lo,hi = ((c*x+d)**2 for x in r)
            dl,du,_,_ = bound(arm,i,broad)
            if i<cut:
                assert phase(arm,i) not in MARKS
                assert cu*hi<dl
            else:
                assert phase(arm,i) in MARKS
                assert du<cl*lo and cu*hi<MAX, (label,arm,k,float(du),float(cl*lo),float(cu*hi))
                records.append((k,phase(arm,k),-(-cu*hi*10**7//1)))
    assert len(records)==6
    return records


def run():
    assert order.check()==json.loads((BASE/"order.json").read_text())
    assert 2/(A+F(4))<F(6,25) and A*A-4>16
    assert MAX+F(6,25)<F(1,2)
    out = {}
    for row in cases():
        label,e,pair,_,_ = row
        data = start.entry(*row)
        if label==PERIODIC:
            X,Y = map(F,data["fractions"])
            assert (X,Y,data["cutoff"])==(F(11,15),1,15)
            assert (3+X+Y)**2-2*(1+F(1,225))+((1-F(1,225))/(3+X+Y))**2==F(103037,71**2)
            z,T = F(-217,142),F(103037,4*71**2)
            hits = [(p,q,(p-q*z)**2-T*q*q) for q in range(1,16)
                    for p in range(-8*q,8*q+1) if abs((p-q*z)**2-T*q*q)<=1]
            assert hits==[(-4,1,1),(11,15,1)]
        else:
            assert 2*MAX<DELTA*data["cutoff"]**2
            low,high = bracket(pair)
            assert A<low-DELTA<high+DELTA<B
            data["chain"] = [check_arm(label,e,a,low) for a in pair]
        out[label] = data
    return out


if __name__=="__main__":
    print(json.dumps(run(),indent=2))
