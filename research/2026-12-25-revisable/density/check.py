"""Finite hypotheses for the density argument. Standard library only."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import json
import subprocess
import sys


def mul(x,y):
    a,b,c,d = x
    i,j,k,l = y
    return a*i+b*k,a*j+b*l,c*i+d*k,c*j+d*l


def cf(w):
    x = (1,0,0,1)
    for d in w:
        x = mul(x,(0,1,1,int(d)))
    return x


def inv(x):
    a,b,c,d = x
    return d,-b,-c,a


def det(x):
    a,b,c,d = x
    return a*d-b*c


def image(w, interval):
    a,b,c,d = cf(w)
    return sorted((a*x+b)/(c*x+d) for x in interval)


def nonlinear(a,b):
    return det([x-y for x,y in zip(mul(a,b),mul(b,a))])


def check():
    if not __debug__:
        raise RuntimeError('enable assertions')
    I = F(1,3),F(3,4)
    J = F(5,19),F(19,24)
    for d in '12':
        l,h = image(d,I)
        assert I[0]<=l<h<=I[1]
    binary = list(product('12',repeat=2))
    bands = sorted(image(w,I) for w in binary)
    assert all(h<l for (_,h),(l,_) in zip(bands,bands[1:]))
    assert I[0]<bands[0][0] and bands[-1][1]<I[1]
    total = sum(1/(c*I[1]+d) for a,b,c,d in map(cf,binary))
    obs = nonlinear(cf('11'),cf('22'))
    assert total==F(6476,6435) and obs and total>1
    A = ('12221'*2,'1221122'*2)
    B = ('22112'*2,'2212211'*2)
    reflect = (-10,11,0,10)
    T = mul(inv(cf('21')), mul(reflect,cf('12')))
    assert det(T)==-100
    for a,b in zip(A,B):
        assert mul(T,cf(a))==mul(cf(b),T)
        for w in [a,b]:
            l,h = image(w,J)
            assert J[0]<l<h<J[1]
            assert det(cf(w))==1
    steps = nonlinear(*map(cf,A))
    assert steps
    (u,v),(w,x) = sorted(image(a,J) for a in A)
    assert v<w
    bound = ((1+J[1])/(1+J[0])/(2+J[0]))**2
    assert 0<bound<F(1,2)
    assert 2+2*J[1]<3+2*I[0]
    detail = dict(binary_sum=str(total),binary_determinant=obs,T=T,
                  returns_determinant=steps, derivative_bound=str(bound))
    if '--single' not in sys.argv:
        p = Path(__file__).resolve().parents[2]/'2026-12-20-rational-windows'
        earlier = subprocess.check_output([sys.executable,'-BS',str(p/'check.py')])
        assert earlier==(p/'check.json').read_bytes()
        checked = json.loads(earlier)
        assert checked['checked']==6184 and checked['min_abs_det_AB_minus_BA']>0
        assert checked['extra']['nonlinearity']==abs(steps)
        detail['all']=checked
    print(json.dumps(detail,indent=2))


if __name__=='__main__':
    check()
