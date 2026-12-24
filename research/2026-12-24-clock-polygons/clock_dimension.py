#!/usr/bin/env python3
"""Independent exact lower bound of Hausdorff dimension for the unchanged return alphabet."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
def matrix(w):
    a,b,c,d=1,0,0,1
    for x in map(int,w):a,b,c,d=b,a+x*b,d,c+x*d
    return a,b,c,d
def ev(m,x):
    a,b,c,d=m
    return (a*x+b)/(c*x+d)
def root(n,k):
    a=0;b=1<<((n.bit_length()+k-1)//k + 1)
    while a+1<b:
        c=(a+b)//2
        if c**k<=n:a=c
        else:b=c
    assert a**k<=n<(a+1)**k
    return a
for p in sys.argv[1:]:
    data=json.load(open(p+'.json'));W=data['wordlist'];Q=data['unit']
    a,b=[F(v,Q) for v in data['tail'][0]]
    assert len(W)==len(set(W))
    assert not any(w[:i] in W for w in W for i in range(1,len(w)))
    E=[matrix(w) for w in W];J=[]
    for m in E:
        c,d=m[2:];l,h=sorted(ev(m,x) for x in (a,b));assert a<=l<h<=b
        assert abs(m[0]*d-m[1]*c)==1
        J.append((l,h))
    J.sort();assert all(y<u for (x,y),(u,v) in zip(J,J[1:]))
    exponent={18:F(1,2),40:F(53,100),80:F(14,25),225:F(29,50)}[len(W)]
    u,v=exponent.numerator,exponent.denominator;unit=10**15
    sumlow=0
    for _,_,c,d in E:
        x=c*b+d
        n=(unit**v*x.denominator**(2*u))//x.numerator**(2*u)
        k=root(n,v);assert k**v*x.numerator**(2*u)<=unit**v*x.denominator**(2*u)
        sumlow+=k
    assert sumlow>unit
    past=[F(y-x,Q) for x,y in data['past']]
    print(json.dumps({'graph':Path(p).name,'return_words':len(W),'tail':[str(a),str(b)],
      'dim_H_strictly_greater_than':str(exponent),'sum_lower':str(F(sumlow,unit)),
      'ordinary_states':data['states'],'including_partial':data['groups'],'max_shape_width':str(max(past)),
      'mean_shape_width':str(sum(past)/len(past)),'separated_invariant_first_returns':True},sort_keys=True))
