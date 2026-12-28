#!/usr/bin/env python3
"""Independent audit of PR #152 largest-gap data. No imported repository proof code.

Method 1: enumerate all oriented central windows with rational matrix hulls.
At sufficient depth, every remaining window has an endpoint prefix. To improve
past that endpoint toward the gap, at least one tail must first differ in the
increasing/decreasing CF direction. Verify every such first deviation by local
height exclusion, allowing two additional digits. Finite context repeats by
even periodicity. Method 2: each pure periodic witness is computed by two
quadratic fixed points at every phase (no trace/rotation minimum formula).
"""
from fractions import Fraction as F
from math import isqrt
from functools import lru_cache
from pathlib import Path
from time import monotonic
import json,sys
D='1234'; J=(F(1,5),F(5,6)); SCALE=2**180
@lru_cache(None)
def mat(w):
    A,B,C,E=1,0,0,1
    for k in map(int,w):
        assert 1<=k<=4
        A,B,C,E=B,A+k*B,E,C+k*E
    assert A*E-B*C == (-1)**len(w)
    return A,B,C,E
def apply(w,x):
    A,B,C,E=mat(w);return (A*x+B)/(C*x+E)
@lru_cache(None)
def hull(w):
    a,b=map(lambda z:apply(w,z),J)
    return min(a,b),max(a,b)
def height(w,j):
    a,b=hull(w[:j][::-1]);c,d=hull(w[j+1:]);n=int(w[j])
    return n+a+c,n+b+d
def rts(r):
    t=isqrt(r*SCALE*SCALE);assert t*t<=r*SCALE*SCALE<(t+1)**2
    return F(t,SCALE),F(t+1,SCALE)
@lru_cache(None)
def fixed_bounds(w):
    a,b,c,d=mat(w);assert b>0 and c>0
    delta=(d-a)**2+4*b*c
    l,h=rts(delta)
    return (a-d+l)/(2*c),(a-d+h)/(2*c)
def arm_exact_bounds(h,p):
    # Monotone/falling Mobius map applied to outward quadratic bracket.
    a,b=map(lambda t:apply(h,t),fixed_bounds(p));return min(a,b),max(a,b)
def arm_algebraic(h,p,r):
    # Returns two rational coefficients in Q(sqrt(r)), positive fixed point.
    a,b,c,d=mat(p);delta=(d-a)**2+4*b*c
    m=isqrt(delta//r);assert delta==m*m*r
    x,y=F(a-d,2*c),F(m,2*c)
    A,B,C,D0=mat(h)
    u,v=A*x+B,A*y
    z,t=C*x+D0,C*y
    den=z*z-r*t*t
    assert den
    return (u*z-r*v*t)/den,(v*z-u*t)/den
def qsign(a,b,r):
    # Sign of a+b sqrt(r), with exact rational arithmetic.
    if a>=0 and b>=0:return int(a>0 or b>0)
    if a<=0 and b<=0:return -int(a<0 or b<0)
    n=a*a-r*b*b
    return (1 if a>0 else -1)*(1 if n>0 else -1 if n<0 else 0)
def periodic_exact(w,r):
    out=[]
    for j,d in enumerate(w):
        a,b=arm_algebraic('',w[:j][::-1]+w[j:][::-1],r)
        c,e=arm_algebraic('',w[j+1:]+w[:j+1],r)
        out.append((int(d)+a+c,b+e))
    return out
def periodic_value(w):
    lo=[];hi=[]
    for j,d in enumerate(w):
        a,b=fixed_bounds(w[:j][::-1]+w[j:][::-1])
        x,y=fixed_bounds(w[j+1:]+w[:j+1])
        lo.append(int(d)+a+x);hi.append(int(d)+b+y)
    return max(lo),max(hi)
def window_search(lo,hi,r):
    rows=['3','4'];counts=[]
    for n in range(1,r+1):
        new=[]
        for w in rows:
            for a in D:
                for b in D:
                    z=a+w+b;l,h=height(z,n)
                    if l>hi or h<lo:continue
                    if any(height(z,j)[0]>min(hi,h) for j in range(len(z)) if j!=n):continue
                    new.append(z)
        rows=new;counts.append(len(rows))
    return rows,counts
# Independent literal inputs read from PR table (head,period), not parsed code.
DATA=[
 ((('','12121313'),('','13121213')),(('1213444311','313121313111'),('13123131','213131113131'))),
 ((('1213443113','131213131113'),('1312311313','121313111313')),(('1213313121','313111313121'),('1312313121','313111313121'))),
 ((('12133313','121313111313'),('13123313','121313111313')),(('12132131312133313','121313111313'),('13123131','213131113131'))),
 ((('1213443113','131213131113'),('1312312313','121313111313')),(('1213444311','313121313111'),('1312311131','312131311131')))
]
def exact_bound(pair):
    a,b=arm_exact_bounds(*pair[0]);c,d=arm_exact_bounds(*pair[1]);return 3+a+c,3+b+d
def arm_text(h,p,n=220):
    return (h+p*((n+len(p)-1)//len(p)))[:n]
def deviation_check(arm,side,high):
    h,p=arm; assert len(p)%2==0
    w=arm_text(h,p)
    # Context length 16. The first changed digit appears after prefix >= 12.
    bydepth=[0,0,0]; choices=0
    def closing(word,k=0):
        if any(height(word,j)[0]>high for j in range(len(word))):
            bydepth[k]+=1;return True
        return k<2 and all(closing(word+d,k+1) for d in D)
    for n in range(12,len(h)+16+len(p)):
        for d in D:
            # even next-index lower digit increases fractional value.
            improves=(d<w[n]) if n%2==0 else (d>w[n])
            decreases=(d>w[n]) if n%2==0 else (d<w[n])
            if (side==0 and improves) or (side==1 and decreases):
                choices+=1
                assert closing(w[max(0,n-16):n]+d)
    return choices,bydepth
def seam_guard(pair,lower,k=18):
    h,p=pair[0];g,q=pair[1]
    # Enough periods to include every phase away from each marker and splice.
    L=h+p*(2*k+3);R=g+q*(2*k+3);pad='2'*(2*k+3)
    word=pad+L[::-1]+'3'+R+pad;center=len(pad)+len(L)
    vmax=F(0);checked=0
    for j in range(k,len(word)-k):
        if j==center:continue
        v=height(word[j-k:j+k+1],k)[1];vmax=max(vmax,v);checked+=1
    assert vmax<lower
    return checked,str(vmax)
def main(path):
    p=Path(path)
    rec=json.loads((p/'order.json').read_text())
    rows,core=window_search(F('4.521041'),F('4.521263'),12);assert not rows
    prev=(F('4.521263'),)*2;ss=[]
    for w in (p/'periods.txt').read_text().split():
        l,h=periodic_value(w);assert prev[1]<l;ss.append(h-prev[0]);prev=l,h
    ss.append(F('4.528')-prev[0]);ss.append(F('4.521041')-F('4.521'))
    assert len(ss)==33 and max(ss)<F('0.00021996')<F('0.000222')
    out=[];ints=[];prev_width=F(1)
    for rank,pair in enumerate(DATA,1):
        lo,hi=exact_bound(pair[0]);l2,h2=exact_bound(pair[1])
        assert prev_width>h2-lo>=l2-hi>F('0.00001');prev_width=l2-hi
        checks=[]
        for side,end in enumerate(pair):
            r=103037 if (rank,side)==(1,0) else 49321
            a,b=arm_algebraic(*end[0],r);c,d=arm_algebraic(*end[1],r)
            radical=[str(3+a+c),str(b+d),r]
            assert radical==rec['gaps'][rank-1]['radicals'][side]
            for arm in end:checks.append(deviation_check(arm,side,h2))
        targets=set()
        for end in pair:
            u,v=(arm_text(*a,12) for a in end);t=u[::-1]+'3'+v
            targets.update((t,t[::-1]))
        rows,counts=window_search(lo,h2,17)
        assert {w[5:-5]for w in rows}<=targets
        # Attainment: first left a pure periodic case, others via finite marker
        # with all remote phases+seam positions strictly below the mark.
        if rank==1:
            a,b=periodic_value('31312121'); assert a<=hi and lo<=b
            values=periodic_exact('31312121',103037)
            assert values[0]==(F(0),F(1,71))
            assert all(qsign(values[0][0]-v[0],values[0][1]-v[1],103037)>=0 for v in values)
            x=arm_text(*pair[0][0],64);y=arm_text(*pair[0][1],63)
            assert x[::-1]+'3'+y=='31312121'*16
            rival0='periodic'
        else:rival0=seam_guard(pair[0],lo)
        rival1=seam_guard(pair[1],lo)
        out.append(dict(rank=rank,oriented_counts=counts,depth17=len(rows),deviations=checks,endpoint_guards=[rival0,rival1]))
        ints.append(((lo,hi),(l2,h2)))
    chain=[periodic_value(w)for w in (p/'chain.txt').read_text().split()]
    assert len(chain)==847
    idx=0;prev=(F('4.52'),)*2;seg=[]
    for end,nxt in sorted(ints)+[((F('4.528'),)*2,(F('4.528'),)*2)]:
        gaps=[];j=0
        while idx<len(chain) and chain[idx][1]<end[0]:
            point=chain[idx];assert prev[1]<point[0];gaps.append(point[1]-prev[0]);prev=point;idx+=1;j+=1
        assert prev[1]<end[0]
        gaps.append(end[1]-prev[0]);mx=max(gaps);assert mx<F('0.00000999')
        seg.append([j,str((mx*10**10).__ceil__())]);prev=nxt
    assert idx==len(chain)
    print(json.dumps(dict(core_counts=core,comparison_upper_1e8=(max(ss)*10**8).__ceil__(),gaps=out,chain_count=idx,segments=seg),indent=2))
if __name__=='__main__':main(sys.argv[1])
