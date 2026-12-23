"""Third-party arithmetic audit for the uniform ternary/A/B thickness bounds."""
from fractions import Fraction as F
from itertools import product,combinations
from math import isqrt
from functools import cache
from collections import deque
import json
Q=2**72;n=isqrt(21*Q*Q)
assert n*n<21*Q*Q<(n+1)**2
m0=(F(n,Q)-3)/6;M1=(F(n+1,Q)-3)/2
# No state/CF implementation imported.
def simple_cap(hulls):
    result=F(0)
    for k in range(2,len(hulls)+1):
        for occupied in combinations(sorted(hulls,reverse=True),k):
            a=hulls[occupied[0]][0];b=hulls[occupied[-1]][1]
            # Use endpoints of r, with no r subdivision.
            caps=[]
            for u,v in zip(occupied,occupied[1:]):
                L=hulls[u][1];R=hulls[v][0];assert R>L
                caps.append(min((L-a)/(R-L)*(1+R)/(1+a),(b-R)/(R-L)))
            result=max(result,min(caps))
    return result
universal=simple_cap({j:(1/(j+M1),1/(j+m0)) for j in (1,2,3)})
assert universal<F('0.884')
print('universal coarse independent max',str(universal),float(universal))
