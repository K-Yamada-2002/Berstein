from fractions import Fraction as Q
from itertools import product
from math import isqrt

lo,hi=Q(365,1000),Q(733,1000)
a,b=Q(736,1000),Q(737,1000)
assert (3+2*a)**2 < 20 < (3+2*b)**2
for d in (1,2):
    assert lo<=1/(d+hi)<=1/(d+lo)<=hi
assert 3+2*lo>Q(18,5)
assert (b-lo)/(a-hi)*(1+hi/3)/(1+lo/3) < 150
def mat(w):
    a,b,c,d=1,0,0,1
    for i in w:a,b,c,d=b,a+i*b,d,c+i*d
    return a,b,c,d

a,b,c,d=mat((1,2,1,3))
assert (a,b,c,d)==(3,11,4,15)
assert a*d-b*c==1 and a+d==18 and d*d==225
assert b*c>0 and (d-a)**2+4*b*c==320
branches=list(map(mat,product((1,2),repeat=3)))
pressure=sum(1/(d+c*hi) for _,_,c,d in branches)
assert pressure>1
print('binary half-dimensional pressure lower sum:',pressure)
for n in range(1,41):
    a,b,c,d=mat((1,2,1,3)*n)
    assert 0<=3*c<=d and a*d-b*c==1
print('Binary guard constants, matrix identity and strict pressure: PASS')
