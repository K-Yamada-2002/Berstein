"""Separate exact Perron rival control for ultimately periodic two-arm points."""
from fractions import Fraction as F
from functools import cache
from itertools import product
from pathlib import Path
import json,sys
from audit_rational_lasso import witness,mat
J=(F(5,19),F(19,24))
@cache
def hull(w):
    a,b,c,d=mat(w)
    return sorted((a*x+b)/(c*x+d) for x in J)
def arm(p,q):
    return lambda j:int(p[j]if j<len(p)else q[(j-len(p))%len(q)])
def check_center(d,k,r):
    c=d(k)
    if c<=2:return F(0),F(2)+2*J[1]
    a=''.join(str(d(k+i))for i in range(1,r+1));b=''.join(str(d(k-i))for i in range(1,r+1))
    l,h=hull(a);u,v=hull(b)
    return 3+l+u,3+h+v
def run(row,r):
    proof=witness(row)
    if proof is None:return None
    t=F(row['height'])
    p,q=row['prefixes'];x,y=row['periods']
    L,R=arm(p,x),arm(q,y)
    def d(k):return 3 if not k else L(-k-1) if k<0 else R(k-1)
    allpos=list(range(-len(p)-r-len(x),0))+list(range(1,1+len(q)+r+len(y)))
    lower,upper=F(0),F(0);ext=[];non=[]
    for k in allpos:
        l,h=check_center(d,k,r);lower=max(lower,l);upper=max(upper,h)
        if l>t:ext.append(k)
        elif h>t:non.append(k)
    result=dict(height=row['height'],radius=r,positions=len(allpos),lower=float(lower),upper=float(upper),
                violations=len(ext),inconclusive=len(non),sample_rivals=ext[:5]+non[:5])
    if upper>t:return result
    # A separator between arbitrary long copies of the same marked block.
    # The integer phases are choices of cut, repeated by a lcm increment
    # or by varying the two arm lengths independently.
    for rx,ly in product(range(len(y)),range(len(x))):
        for sep in ('222222222','1222222222','2222222221','12222222221','222222222222'):
            k=len(sep)
            def S(i):
                if i<0:return int(y[(rx+i+1)%len(y)])
                if i>=k:return int(x[(ly-(i-k))%len(x)])
                return int(sep[i])
            hi=F(0)
            for i in range(-r,r+k):
                hi=max(hi,check_center(S,i,r)[1])
                if hi>t:break
            if hi<=t:
                result['separator']=sep
                result['right_cut_phase']=rx;result['left_cut_phase']=ly;result['seam_upper']=float(hi)
                return result
    return result
if __name__=='__main__':
    for l in Path(sys.argv[1]).read_text().splitlines():
        r=run(json.loads(l),int(sys.argv[2]))
        if r: print(json.dumps(r),flush=True)
