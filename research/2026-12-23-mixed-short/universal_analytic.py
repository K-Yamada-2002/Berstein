"""Independent calculation of the elementary three-branch thickness cap."""
from fractions import Fraction as F
# m=(sqrt21-3)/6 and M=(sqrt21-3)/2.
assert (3+6*F('0.263'))**2 < 21 < (3+2*F('0.792'))**2
I={d:(1/(d+F('.792')),1/(d+F('.263'))) for d in (1,2,3)}
for u,v in ((3,2),(3,1),(2,1)):
    a,b=I[u]; c,_=I[v]
    # p_r(b)-p_r(a) over p_r(c)-p_r(b) is increasing in r;
    # r=1 suffices to bound across r∈[0,1].
    assert c>b
    cap=(b-a)*(1+c)/((c-b)*(1+a))
    assert cap < F(9,10)
    print(u,v,str(cap))
