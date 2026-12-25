"""Independent physical constants behind the tangent-to-Perron transport."""
from fractions import Fraction as F
from itertools import product
import independent_witness as v

if not __debug__: raise RuntimeError('Enable assertions')
a='122111112212122131111'+'2312'+'1'*6
b='1113211232132112111111'+'3'+'1'*8
eps=F(1,50_000_000)
for w,r in zip((a,b),('12211','11132')):
    assert len(w)%2==1 and w.startswith(r) and v.legal(w+'1'*15)
    c,d=int(v.fden(w,1)-v.fden(w,0)),int(v.fden(w,0))
    assert all(abs(F(c,d)-g)<F('.005') for g in v.G)
q=max((v.fden(a,g)/v.fden(b,h))**2 for g,h in product(v.G,repeat=2))
assert q<F('1.15')
assert 2*F('.005')*F('.415')**2*(1+q)<F('.004')
D=1/max(v.fden(a,h)**2 for h in v.G)
alpha=v.G[0]**2,v.G[1]**2
assert F('.00229')<F('.006')*alpha[0]
assert F('3.13e-26')<D*F('.006')*alpha[0]**15
assert (eps+F('.004')*alpha[1]**15)/F('.00229')<F('1e-5')
# Every physical continuation used at n >= 15 lies in this outer hull.
lo,hi=(3+F(x+y,v.S) for x,y in zip(v.cf(a+'1'*15),v.cf(b+'1'*15)))
assert F('4.343461952988399153') < F('4.34354298332611') < lo <= hi < F('4.34354298332612')
print('physical chart, derivative, nonlinear remainder, and guard margin passed')
