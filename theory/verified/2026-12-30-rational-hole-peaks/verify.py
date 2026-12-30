"""Exact Fraction checker for finite barrier certificates, no import from author code."""
from fractions import Fraction as F
from pathlib import Path
import json
T=F(169,40) # 4.225
P=10**15
U=(F(414213562373095,P), F(414213562373096,P))
assert (1+U[0])**2<2<(1+U[1])**2
def mob(w): # evaluate linear fractional map at bounding endpoints via convergent matrix
    a,b,c,d=1,0,0,1
    for k in w:
        a,b,c,d=b,a+int(k)*b,d,c+int(k)*d
    v=[(a*t+b)/(c*t+d) for t in U];return min(v),max(v)
def side(q,lo,hi,sg,w,t):
    digits='3'+w
    # denominator and reverse ratio as functions of initial reverse ratio theta
    # B_j = q*(C*theta+D), A_j = q*(A*theta+B), A_j previous denominator
    a,b,c,d=1,0,0,1
    for j,k in enumerate(digits):
        th=[F(a*x+b,c*x+d) for x in (lo,hi)]
        den=q*min(c*lo+d,c*hi+d)
        tails=mob(digits[j+1:])
        L=int(k)+min(th)+tails[0]
        H=int(k)+max(th)+tails[1]
        # For j>=1 and any denominator >=den, + sign is conservative.
        corr=F(1,den*den) if j or sg>0 else -F(1,q*q)
        assert max(L*L-t*L,H*H-t*H)+corr<0,(q,lo,hi,sg,w,j)
        if j==0: dist=1/L
        a,b,c,d=c,d,a+int(k)*c,b+int(k)*d
    # The remaining infinite 2 run: ratio <1, tail U; denom >=3.
    assert q*min(c*lo+d,c*hi+d)>=3
    assert max(x*x-t*x for x in (2+U[0],3+U[1]))+F(1,9)<0
    return dist
def exact_rows(rows,t):
    assert [(x[0],F(x[1]),F(x[2])) for x in rows[:3]]==[(1,F(0),F(0)),(2,F(1,2),F(1,2)),(3,F(1,3),F(1,3))]
    assert [(x[0],F(x[1]),F(x[2])) for x in rows[3:]]==[(4,F(i,1000),F(i+1,1000)) for i in range(210,500)]
    maxima=[];distances=[];mins=[]
    for q,ll,hh,a,b,*_ in rows:
        l,h=F(ll),F(hh)
        p=side(q,l,h,+1,a,t)
        r=side(q,1-h,1-l,-1 if q==1 else +1,b,t)
        maxima.append(p+r);distances.extend((p,r))
        for L,H,D in ((l,h,p),(1-h,1-l,r)):
            mins.append(9*min(s-D*s*s for s in (3+L,3+H+F(1,3))))
    return max(maxima),max(distances),min(mins),max(maxima[3:]), max(distances[2:])
if __name__=='__main__':
    rows=json.loads(Path('candidate-4225.json').read_text())
    W,B,C,W4,B2=exact_rows(rows,T)
    assert W<F(4901,10000) and B<F(265,1000)
    assert C>W+B
    # Uniform slack round outward with rational arithmetic.
    print('n charts',len(rows),'two-sided barriers',len(rows)*2)
    def outward(x,up):
        t=x*10**9
        return (-(-t.numerator//t.denominator) if up else t.numerator//t.denominator)
    print('W upper',outward(W,True),'B upper',outward(B,True),'C lower',outward(C,False),'W4 upper',outward(W4,True),'B2 upper',outward(B2,True),'scale 10^9')
