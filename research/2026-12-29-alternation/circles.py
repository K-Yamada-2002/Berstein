"""Independent denominator checks at the nine-letter cuts."""
from levels import (U,V,X,Y,A,B,Z,F,shift,hull,add,sub,decimal,
                    translate,apply,matrix,height,json)


def hole(a, n):
    # At step 9*n the convergent stops just before the final digit.
    flat = (U*n)[:-1]
    p,q = matrix(flat)[1::2]
    sign = (-1)**len(flat)
    gaps = [abs(x-F(p,q)) for x in hull(a)]
    assert all((x-F(p,q))*sign>0 for x in hull(a))
    assert max(gaps) < F(1,2*q*q)
    values = [1/(q*q*h)+sign*h for h in gaps]
    return (min(values),max(values)),q


def test(n):
    xn = shift(A,U*n)
    c,q = hole(xn,n)
    t,y = height(A,Y), Z if n%2 else B
    rn = height(A,shift(y,V*n))
    p,p1 = height(X,Y)
    start,finish = hole(X,n)
    assert finish==q and start[0]<=p1 and p<=start[1]
    cut = translate(sub(c,hull(xn)),-3)
    arm = [apply(V*n,z) for z in cut]
    tilted = translate(add(hull(A),(min(arm),max(arm))))
    assert tilted[0]<=c[1] and c[0]<=tilted[1]
    # Absolute distances from their common limit.
    dc,dr = sub(c,t),sub(rn,t)
    if n%2:
        dc = -dc[1],-dc[0]
    else:
        dr = -dr[1],-dr[0]
    assert dc[0]>0 and dr[0]>0
    return c,rn,q,dc,dr


def compare():
    result = {}
    prev = None
    for n in range(1,11):
        c,rn,q,dc,dr = test(n)
        if prev:
            assert prev[0] > dr[1] and dr[0] > dc[1]
        assert dr[0]>dc[1]
        prev = dc
        result[n] = dict(circle=decimal(c,70), marked=decimal(rn,70), denominator=q)
    # The comparison constants used for all indices, before the common n steps.
    h = F("1.59e-5")/859**2
    l = F("1.58e-5")/1089**2
    assert 4*h<F("1.78e-10")
    assert 4*F("1.81e-10")/859**4<l
    assert F("1.8e-10")/859**2 < F("1e-15")
    assert F("1.81e-10")/859**2 < F("1e-15")
    assert F(1,859**2) * (F("1.8e-10")+F("2e-15")) < F("1e-15")
    return result


if __name__=="__main__":
    print(json.dumps(compare(),indent=2))
