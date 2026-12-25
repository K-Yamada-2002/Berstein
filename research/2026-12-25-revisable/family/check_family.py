"""Rational interval checks for all m >= 4. No floating-point assertions."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'redirection'))
from check import I, J, Range, T, alpha, box, cf, rho as r, s


def P(b, t):
    return t/(1+b*t)


def check():
    if not __debug__:
        raise RuntimeError('run without -O')
    phi = 1+alpha
    a = F(5,2)-s
    g = 5*r/(1+phi*(2+alpha)).sq()
    b = 1/s-phi/(1+phi*(2+alpha))
    p = Range(F('-.056'), F('.022'))
    C,D = -r*a,a
    d = P(p/s,C)+P(p/s,D)
    lam = ((1+p*C/s)/(1+p*D/s)).sq()
    c = g/(1+p*C/s).sq()
    assert r.hi**3 < -p.lo and r.hi**4 < p.hi
    assert d.inside('.162','.166')
    assert (2+s-p*d).inside('4.2324','4.2454')
    assert c.inside('.068','.071')
    assert lam.inside('.992','1.019')
    assert (b+p*g/(s+p*C)).inside('-.145','.145')
    assert (-r*b+p*g/(s+p*D)).inside('-.145','.145')
    print('reference levels and slopes OK')
    assert cf('3',J).lo>=J.lo and cf('1',J).hi<=J.hi
    assert T(J).inside('-.1612','.422')
    assert T(cf('2',J)).lo>F('.1912')
    assert T(cf('3',J)).lo>F('.36')
    for k in '23':
        assert (3+cf('1',J)+cf('1'+k,J)).lo>F('4.25')
    for w in ['2','3','11','12','1311','132','133']:
        assert cf(w,J).hi<F('.785')
    assert cf('2',J).hi<F('.442')
    assert (-r/s).lo>F('-.171') and (r.sq()/s).hi<F('.066')
    small = F('.1912')
    neg = F('-.1612')
    large = F('.422')
    assert P(F('.066'),small)+P(F('.066'),neg)>F('.0258')
    assert 2*P(F('-.171'),large)<F('.92')
    assert F('.0258')>F('.167')*r.hi**2
    assert F('.92')*r.hi**2<F('.161')
    print('outer positions and first runs OK')
    words = [''.join(w) for w in product('123',repeat=2)]
    signs = {}
    for u,v in combinations_with_replacement(words,2):
        if (u,v)==('12','21'):
            continue
        # Monotonicity in t and antitonicity in p.
        for j in range(-56,22):
            q = Range(F(j,1000),F(j+1,1000))/s
            def projected(t):
                return Range(P(q.hi,t.lo),P(q.lo,t.hi))
            gap = projected(box(u))+projected(box(v))-projected(C)-projected(D)
            assert gap.hi < -F('.0035') or gap.lo > F('.0035'), (u,v)
            assert signs.setdefault((u,v), gap.lo>0)==(gap.lo>0)
        if '3' in (u[0],v[0]):
            assert signs[u,v]
    assert len(signs)==44
    print('negative pairs', *(u+'/'+v for (u,v),pos in signs.items() if not pos))
    e = F('.145')
    for n,bound in [(0,F('.016')),(5,F('.025'))]:
        lo = F('.992')*P(e*r.hi**n,small)+F('1.019')*P(e*r.hi**n,neg)
        assert lo>bound
    assert F('.025')>F('.16')*r.hi**2
    assert F('.016')>F('.16')*r.hi**(13-4)
    print('both parity margins OK')
    # Truncation and denominator errors, in units r^n.
    assert large/(1+neg/s.lo)<F('.456')
    err = (1+lam.hi)*5*F('.912')/((phi.lo+J.lo)**2*(2+J.lo)**2*r.lo**3)
    err2 = (1+lam.hi)*e*large**2/(1-e*large*r.hi**13)
    assert err+err2<10
    assert F('.16')+10*r.hi**13<F('.17')
    assert F('.17')*c.hi*r.hi**13<F('.0005')
    assert F('.025')>F('.17')*r.hi**2
    assert F('.016')>F('.17')*r.hi**(13-4)
    print('cap cost and realization OK')


if __name__=='__main__':
    check()
