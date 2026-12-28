"""Independent interval recurrence audit: no matrix-window implementation reused."""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from itertools import product
import json
J=(F(1,5),F(5,6))
data={1:("", "1313122313121112331312121121"),
2:("131312113132","13131223131211"),
3:("","13131211313313121331"),
4:("","13131211313443131213121331")}
@lru_cache(None)
def tail(w):
    l,h=J
    for a in reversed(w):
        l,h=1/(int(a)+h),1/(int(a)+l)
    return l,h
def band(w,i,r=None):
    a=w[:i] if r is None else w[max(0,i-r):i]
    b=w[i+1:] if r is None else w[i+1:i+r+1]
    x,y=tail(a[::-1]),tail(b)
    return int(w[i])+x[0]+y[0],int(w[i])+x[1]+y[1]
def bracket(k):
    u,v=data[k]
    s="313"+"1213"*k+"31"+u+v*8
    a,b=tail(s);c,d=tail("4"*(2*k-1)+s)
    return 4+a+c,4+b+d
def mm(M,N):
    a,b,c,d=M;e,f,g,h=N
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def m(w):
    z=(1,0,0,1)
    for a in map(int,w):z=mm(z,(0,1,1,a))
    return z
B=(F(1,2),1,1,4);S=(1,F(1,2),0,1)
assert mm(m("313"),S)==mm(B,m("4"))
assert mm(m("1213"),S)==mm(S,m("44"))
assert mm((1,-F(1,2),0,1),m("13"))==B
d0,d1=1,4
for n in range(1,33):
    G=mm(B,m("4"*n))
    a,b,c,d=G
    assert c==d1 and a+d==F(9,2)*d1 and a*d-b*c==(-1)**n
    if n%2:
        spacer="313"+"1213"*((n-1)//2)+"13"
        assert spacer==spacer[::-1] and m(spacer)==mm(G,B)
    d0,d1=d1,4*d1+d0
results=[]
for k,(u,q) in data.items():
    pre="313"+"1213"*k+"31"
    lo,hi=bracket(k)
    scale=10**30
    flo=lo.numerator*scale//lo.denominator
    assert flo==hi.numerator*scale//hi.denominator
    cap=hi if k<4 else F(9,2)
    # Direct breadth frontier all extensions up to depth four, never
    # remove a candidate unless its own window proves a strict excess.
    past=pre[::-1]+"4"*(2*k)+pre if k<4 else pre[-18:]
    check=u+q*((20+len(q))//len(q)+1)
    check=check[:len(u)+20+len(q)]
    counts=[0]*5
    def reject(window):
        frontier=[window]
        for j in range(5):
            counts[j]+=len(frontier)
            bad=[w for w in frontier if all(band(w,i)[0]<=cap for i in range(len(w)))]
            if not bad:return
            if j<4:frontier=[w+a for w in bad for a in "1234"]
        assert not bad, bad[:1]
    for i,d in enumerate(map(int,check)):
        for x in (range(d+1,5) if i%2 else range(1,d)):
            reject((past+check[:i])[-20:]+str(x))
    before=(pre+u)[::-1]+"4"*(2*k)+"313"+"1213"*k if k<4 else "1213"*4
    word=before+"31"+u+q*8+"2"*50
    largest=max(band(word,i,25)[1] for i in range(len(before),len(word)-25))
    margin=lo-largest
    assert margin>F(5,10**9)
    results.append(dict(k=k,floor_height_E30=flo,first_deviations=counts[0],total_window_nodes=sum(counts),exit_and_period_checks=len(word)-25-len(before),margin_floor_E15=margin.numerator*10**15//margin.denominator))
print(json.dumps(dict(matrix_identity_controls=32,even=results),indent=2))
