"""Screen a binary-tail chart with one additional 3 in its fixed collar."""
from functools import cache
from itertools import product
from json import dumps
from fractions import Fraction as F
import sys
J=F(366,1000),F(733,1000)
@cache
def box(w):
    l,h=J
    for d in w[::-1]:l,h=1/(int(d)+h),1/(int(d)+l)
    return l,h
@cache
def denominator(w):
    x,y=0,1
    for d in w:x,y=y,x+int(d)*y
    return y
def vals(n):
    return tuple(''.join(z) for z in product('12',repeat=n))
def scan(target,n):
    lower,upper=target-F(1,200000),target+F(1,200000)
    z=vals(n); zs=sorted((box(b)[0],box(b)[1],b)for b in z)
    out=[]; considered=0
    for i in range(n-2):
        # At least two binary digits still follow the extra 3.
        for a in vals(n-1):
            a=a[:i]+'3'+a[i:]
            al,ah=box(a)
            ratio=denominator(a)
            for bl,bh,b in zs:
                if 3+al+bl>lower:break
                if 3+ah+bh<upper:continue
                considered+=1
                rival=3+box(a[i+1:])[1]+box(a[:i][::-1]+'3'+b)[1]
                if rival>=lower:continue
                q=F(ratio,denominator(b))
                Q=max(q,1/q)
                out.append((Q,rival,a,b,i+1))
    out.sort()
    roots=[dict(root=a+'/'+b,ratio=str(q),offcenter_cap=str(v),rival_offset=-i,
                approx_cap=round(float(v),12))for q,v,a,b,i in out[:10]]
    return dict(target=str(target),window=[str(lower),str(upper)],prefix_depth=n,
                width_enclosure_screen=considered,rival_guard_passed=len(out),roots=roots)
for v in sys.argv[2:]:print(dumps(scan(F(v),int(sys.argv[1]))))
