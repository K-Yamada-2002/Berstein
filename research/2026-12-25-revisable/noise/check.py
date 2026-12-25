"""Verify all numerical margins of the finite-noise and normalization lemmas."""
from fractions import Fraction as F
import json
from math import isqrt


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


def sync():
    P, Q = '12221'*2, '22112'*2
    U, V = P, '1221122'*2 + P*6
    X, Y = Q, '2212211'*2 + Q*6
    T = mul(inv(cf('21')), mul((-10, 11, 0, 10), cf('12')))
    assert det(T) == -100
    traces = []
    for w, v in ((U, X), (V, Y)):
        A, B = cf(w), cf(v)
        assert det(A) == det(B) == 1
        assert mul(T, A) == mul(B, T)
        assert A[0]+A[3] == B[0]+B[3] > 2
        traces.append(A[0]+A[3])
    a, b = traces
    product = (a*a-4)*(b*b-4)
    assert isqrt(product)**2 < product
    assert (P*6+U).endswith(P*6) and (P*6+V).endswith(P*6)
    assert (Q*6+X).endswith(Q*6) and (Q*6+Y).endswith(Q*6)
    assert set(U+V+X+Y) == {'1', '2'}
    # The original two entry prefixes need guard at both neighbors.
    # Both adjacent digits are binary, right after the marker.
    return dict(T=T, traces=traces, nonsquare_product=product,
                synchronized_suffix=len(P*6))


def run():
    t = F(1, 10**6)
    W, U, V = F('2.025'), F('6.1'), F('2.1')
    assert W == U/4 + F('.5')
    assert U+(3+V*t)*W < 13
    assert V+3*U+3*(3+V*t)*W < 40
    assert 3*V*W < 13
    # Remainders in units of delta squared
    ew = 13+40*13/(1-13*t)
    ev = W*13/(1-13*t)
    eu = 2*V*W + 2*U*13 + 4*13**2*(1+U*t)
    # |(1+x)^(-2) - (1-2x)| <= x^2 (3+2|x|)/(1-|x|)^2
    assert (3+26*t)/(1-13*t)**2 < 4
    assert max(ew, eu, ev) <= 1000
    # Composition with E changes each coordinate by at most .001 delta
    w0, u0, v0 = 41, 20, 3
    assert W+1000*t < v0 and U+6*W+1000*t < u0 and 40+1000*t < w0
    e = F('.0001')
    m = 1-v0*e*t*t
    assert (1+u0*t)*e/m < F('.001')
    assert (1+u0*t)*(e+2*v0*e*t+(v0*e)**2*t**3)/m**2 < F('.001')
    assert e+v0*t*(e+v0*t*e)/m < F('.001')
    rem = F('.005')
    assert F('.001')+1000*t <= rem
    steps = []
    for d in (1, 2, 3):
        u = abs(F(d, 2)-1)*U+d+rem
        v = W+rem
        offset = (V+abs(d*(d+F(1, 2))/4-d-F(1, 4))*U
                  + d*(d+F(1, 2))/2 + 5*rem/4)
        assert u < U and v < V and offset < F(23, 2)
        steps.append([str(x) for x in (u, v, offset)])
    a, b = F('.24'), F('.82')
    assert a < 1/(3+b+11*t) and 1/(1+a-11*t) < b
    assert 1+a-11*t > 1
    assert (b-a)*(1+e*t)/(1-e*t)**2 < b-a+11*t
    assert e+(e+e*b)*b/(1-e*b*t) < 11
    assert (1+e*t)/(1-e*t*b)**2/(1+a-11*t)**2 < 1
    # exp(6|J|) < exp(4) < 3^4 using exp(1) < 3
    assert 6*(b-a) < 4
    assert 40*3**4 < (1+a)**40
    assert 6/(1+a)**40 + 2 < 3
    sep = min(1/(i+b)-1/(i+1+a) for i in (1, 2))
    assert sep > 2*t
    assert F('.26') < 1/(3+b)-2*t and 1/(1+a)+2*t < F('.81')
    assert F('1.5') < 1/F('.81')**2 and 1/F('.26')**2 < 16
    assert 2/F('.26') < 8 and 8*3**4*6*t/(b-a) < 1
    return dict(bounds_u_v_offset=steps, digits=list(range(1, 4)),
                shift_indices=[-11, 11], separation_lower=str(sep),
                left_length=20, delta_max=str(t), sync=sync())


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
