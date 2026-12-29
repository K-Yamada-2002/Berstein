"""Recompute the inequalities via a differential equation and longer series."""
from fractions import Fraction as F
from math import ceil, floor
import residual as aux


def alternate(rows, v, s, rate, sign):
    m = len(v[0])-1
    N,B = aux.N,aux.B
    assert N>m and sign in (1,-1)
    tables = [None]+[aux.columns(d,4*s,m) for d in (1,2,3)]
    A,D = rate.numerator, rate.denominator
    power = [3**i*10**(N-i) for i in range(N+1)]
    sizes = [sum(abs(x)*F(5,2)**k for k,x in enumerate(z)) for z in v]
    margins = []
    for i,row in enumerate(rows):
        z = v[i]
        assert z[0]*power[0]>sum(abs(x)*w for x,w in zip(z[1:],power[1:]))
        val = [-A*B*x for x in z]+[0]*(N-m)
        err = [0]*(N+1)
        cost = F(0)
        for d,j in row:
            if d==0:
                for h,x in enumerate(v[j]):
                    val[h] += B*D*x
                continue
            for x,col in zip(v[j],tables[d]):
                c = D*x
                for h,(a,e) in enumerate(col):
                    val[h] += c*a
                    err[h] += abs(c)*e
            cost += sizes[j]
        tail = ceil(8*cost*B*D*3**(N+1)/7)
        margin = (sign*val[0]-err[0])*power[0]-tail
        margin -= sum((abs(x)+e)*k for x,e,k in zip(val[1:],err[1:],power[1:]))
        assert margin>0
        margins.append((F(margin,B*D*z[0]*power[0]),i))
    y,i = min(margins)
    return dict(order=N,min_times_10_16=floor(y*10**16),worst=i)
