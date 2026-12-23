"""No Cantor subset of full ternary continued-fraction tails has thickness > 1.

Exact rational endpoints of the three digit hulls; all conjugating shapes
r in [0,1] are covered by monotone endpoint ratios. Repeated first-common-
prefix removal reduces any >=2-point subset to an occupied digit set.
"""
from fractions import Fraction as F
from itertools import combinations
import json

def outer(w):
    l,h=F(0),F(1)
    for d in w[::-1]: l,h=1/(int(d)+h),1/(int(d)+l)
    return l,h
m=outer('31'*20); M=outer('13'*20)
def f(d,x):return 1/(d+x)
H={d:(f(d,M[1]),f(d,m[0])) for d in (1,2,3)}

res=[]
for k in (2,3):
    for digits in combinations((3,2,1),k):
        a=H[digits[0]][0]; b=H[digits[-1]][1]
        best=F(0); stable=[]
        for r in range(100):
            lo,hi=F(r,100),F(r+1,100)
            candidates=[]
            for u,v in zip(digits,digits[1:]):
                L,R=H[u][1],H[v][0]
                assert R>L
                # left ratio <= endpoint r_hi (monotone increasing),
                # right ratio <= endpoint r_lo (monotone decreasing).
                left=(L-a)/(R-L)*(1+hi*R)/(1+hi*a)
                right=(b-R)/(R-L)*(1+lo*L)/(1+lo*b)
                candidates.append(min(left,right))
            best=max(best,min(candidates))
        res.append({'digits':digits,'bound':str(best),'decimal_upper':str((best*10**8).__ceil__()/10**8)})
print(json.dumps({'hulls':{d:[str(x) for x in H[d]] for d in H},'bounds':res},indent=2))
assert all(F(row['bound'])<F('0.884') for row in res)
