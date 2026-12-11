"""Independent rational verification of both 3-sites and each bin."""
from math import isqrt
from fractions import Fraction as F
from pathlib import Path
import json,sys
Q=10**38;t=isqrt(2*Q**2)
pad=(F(t-Q,Q),F(t-Q+1,Q))
def mat(w):
    a,b,c,d=1,0,0,1
    for x in map(int,w):a,b,c,d=b,a+x*b,d,c+x*d
    return a,b,c,d
def cf(w):
    a,b,c,d=mat(w)
    return sorted((a*x+b)/(c*x+d)for x in pad)
def height(w,i):
    al,ah=cf(w[:i][::-1]);bl,bh=cf(w[i+1:])
    return 3+al+bl,3+ah+bh
G={j['target']:j for j in map(json.loads,Path(sys.argv[1]).read_text().splitlines())}
for j in map(json.loads,Path(sys.argv[2]).read_text().splitlines()):
    z=G[j['target']];assert z['window']==j['window']
    lo,hi=map(F,j['window']);d=(hi-lo)/j['bins'];B=set()
    for b,k,x,y in j['witnesses']:
        a,c=z['roots'][k]['root'].split('/')
        assert x.startswith(a) and y.startswith(c)
        assert set(x[len(a):]+y[len(c):])<=set('12')
        w=x[::-1]+'3'+y
        assert set(w)<=set('123') and w.count('3')==2
        m=len(x);r=next(i for i,s in enumerate(w)if s=='3' and i!=m)
        l,h=height(w,m);_,cap=height(w,r)
        assert 0<=b<j['bins'] and b not in B and lo+b*d<l<=h<lo+(b+1)*d and max(cap,F(18,5))<l
        B.add(b)
    assert len(B)==j['found']
    print(json.dumps({'target':j['target'],'bins':j['bins'],'independently_checked':len(B)}))
