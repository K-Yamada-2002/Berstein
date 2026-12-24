"""Exact eventual-all-2 witness: center max and inside a specified window."""
from fractions import Fraction as F
from decimal import Decimal,localcontext
import json,sys
from pathlib import Path
w,v=sys.argv[1:3];a,b=map(F,sys.argv[3:5]);assert set(w+v)<=set('123')
def tail(word):
    p,r,q,s=0,1,1,0
    for d in word:p,r,q,s=int(d)*p+r,p,int(d)*q+s,q
    # residual is sqrt(2)-1; rationalize the denominator exactly.
    A,B,C,D=p-r,r,q-s,s
    d=C*C-2*D*D;assert d!=0
    return F(A*C-2*B*D,d),F(B*C-A*D,d)
def add(x,y):return x[0]+y[0],x[1]+y[1]
def sub(x,y):return x[0]-y[0],x[1]-y[1]
def sign(z):
    A,B=z
    if A==0:return (B>0)-(B<0)
    if B==0:return (A>0)-(A<0)
    if A>0 and B>0:return 1
    if A<0 and B<0:return -1
    # A=-B*sqrt(2) impossible for nonzero rationals.
    q=A*A-2*B*B
    assert q!=0
    return ((A>0)-(A<0)) if q>0 else ((B>0)-(B<0))
def value(z):
    with localcontext()as c:
        c.prec=70
        p,q=z;return Decimal(p.numerator)/p.denominator+Decimal(q.numerator)/q.denominator*Decimal(2).sqrt()
def rec(z):return dict(rational=str(z[0]),sqrt2coeff=str(z[1]),approx=str(value(z)))
seq=w[::-1]+'3'+v;center=len(w)
def height(i):return add((F(int(seq[i])),F(0)),add(tail(seq[:i][::-1]),tail(seq[i+1:])))
target=height(center)
assert sign(sub(target,(a,F(0))))>0 and sign(sub((b,F(0)),target))>0
assert sign(sub(target,(F(4),F(0))))>0
checks=[]
for i,d in enumerate(seq):
    if i==center or d!='3':continue
    z=height(i);margin=sub(target,z);assert sign(margin)>0
    checks.append(dict(offset=i-center,height=rec(z),strict_margin=rec(margin)))
languages=[]
for path in sys.argv[5:]:
    B=tuple(Path(path).read_text().split());padding='2'*(max(map(len,B))+1)
    assert not any(t in w+padding or t in v+padding for t in B)
    crossing=[t for t in B if t in padding+seq+padding]
    languages.append(dict(bans=B,arms_legal=True,forbidden_across_center=crossing))
print(json.dumps(dict(left_prefix=w,right_prefix=v,period='2',center_height=rec(target),window=[str(a),str(b)],
    center_inside=True,all_noncentral_3_below=True,all_1_2_below=4,checks=checks,arm_languages=languages),indent=2))
