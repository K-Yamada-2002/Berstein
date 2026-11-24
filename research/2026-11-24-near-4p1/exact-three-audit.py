#!/usr/bin/env python3
"""Exact point certificates requiring at least three digits 3 in a Markov realization."""
import json
from functools import lru_cache
from fractions import Fraction as Q
from itertools import product
from math import isqrt

CASES=[
 ('4.10007383579918','4.10007383628780',12,'12112212112121','21113231112121'),
 ('4.10007386913829','4.10007386962496',13,'121221111221121','212213312112121'),
]
I=(Q(1,4),Q(4,5))
def squarebox(n):
    den=10**45; num=isqrt(n*den*den)
    assert num*num<n*den*den<(num+1)**2
    return Q(num,den),Q(num+1,den)
r,s=squarebox(2)
P=(r-1,s-1)
@lru_cache(maxsize=8192)
def cf(w,I):
    a,b=I
    for k in w[::-1]:a,b=1/(int(k)+b),1/(int(k)+a)
    return a,b
for k in '123':
    a,b=cf(k,I)
    assert I[0]<=a<=b<=I[1]
assert I[0]<=P[0]<=P[1]<=I[1]
def bound(word,j,I):
    a,b=cf(word[:j][::-1],I);c,d=cf(word[j+1:],I)
    return 3+a+c,3+b+d
def exclude(lo,hi,depth):
    before=['3']; counts=[]
    for k in range(1,depth+1):
        after=[]
        for w in before:
            for a,b in product('123',repeat=2):
                v=a+w+b
                n=v.count('3')
                if n>2:continue
                J=I
                al,au=bound(v,k,J)
                if au<lo or hi<al:continue
                U=min(hi,au)
                if any(j!=k and c=='3' and bound(v,j,J)[0]>U for j,c in enumerate(v)):
                    continue
                after.append(v)
        counts.append(len(after));before=after
        if not after:break
    assert not before
    return counts

report=[]
for i,(l,h,depth,p,q) in enumerate(CASES):
    lo,hi=Q(l),Q(h)
    # For m<4.4, digit ≥5 impossible, then a digit 4 gives ≥4+2/5.
    # Digits 1,2 cannot attain the maximum in any of these ranges.
    assert 2+2*I[1]<lo<hi<Q(22,5)
    census=exclude(lo,hi,depth)
    w=p[::-1]+'3'+q
    assert set(w)<={'1','2','3'} and w.count('3')==3
    a,b=bound(w,len(p),P)
    assert lo<a<=b<hi
    caps=[bound(w,j,P)[1] for j,k in enumerate(w) if k=='3' and j!=len(p)]
    assert len(caps)==2 and all(c<a for c in caps)
    d=10**18
    outward=[str(Q(int(a*d),d)),str(Q(int(b*d)+1,d))]
    report.append(dict(excluded_window=[l,h],census=census,arms=[p,q],markov_witness_bounds=outward,
       markov_display=float((a+b)/2),other_3_upper_approx=list(map(float,caps))))
print(json.dumps(report,indent=2))
