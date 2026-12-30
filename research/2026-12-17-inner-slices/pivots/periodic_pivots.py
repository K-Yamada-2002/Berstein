"""Verify three uniquely represented pivots and their exact renormalizations."""
import json
import bottlenecks as t
from fractions import Fraction as F
from itertools import product
from bottlenecks import (S,glo,ghi,qlo,qhi,mm,BANS,context,step,C,opts,side,transform)
G=F(glo,S),F(ghi,S)
Q=F(qlo,S), F(qhi,S)
J=F(1,4),F(4,5)
Cases=(('232','13',3),('2','12',-1),('23','132',-1))

def rn(f,*xs):
    vs=[f(*t) for t in product(*xs)]
    return min(vs),max(vs)
def add(x,y):return x[0]+y[0],x[1]+y[1]
def cf(w,x):
    a,b,c,d=mm(w)
    return rn(lambda t:(a*t+b)/(c*t+d),x)
def turn(x):
    return rn(lambda x,g:(x-g)*(1+g*g)/(1+g*x), x,G)
def scale(x,y):return rn(lambda a,b:a*b,x,y)
def grid(x):return x[0]*S//1,-(-x[1]*S//1)
def pvalue(w,z,q):return add(turn(cf(w,G)),scale(q,turn(cf(z,G))))

def isolate(w,z,stop,exact,root,q,alternate=False):
    L,U=grid(pvalue(w,z,q));todo=[root]
    visited=0;survive=[];margin=S
    while todo:
        a,b=todo.pop();visited+=1
        l,h=side(0,a,False,exact); j,k=side(1,b,False,exact)
        if h+k<L or l+j>U:
            margin=min(margin,max(L-h-k,l+j-U))
            continue
        if a.startswith(stop[0]) and b.startswith(stop[1]):
            survive.append((a,b));continue
        assert len(a)+len(b)<90,(a,b,stop)
        i=int(len(a)>len(b)) if alternate else int(h-l<k-j)
        todo.extend(((a,t) for t in opts(b)) if i else ((t,b) for t in opts(a)))
    assert survive
    return visited,len(survive),margin

# Exact Z[g], with g²=1-g; all denominator comparisons reduce to this ring.
def plus(x,y): return x[0]+y[0],x[1]+y[1]
def times(x,y):
    a,b=x;c,d=y
    return a*c+b*d,a*d+b*c-b*d
def sq(x):return times(x,x)
def hden(w):
    a,b,c,d=mm(w)
    return a+d, b+c-a

def hdata(w):
    # In the H-coordinate, the w map subtracting its value at g
    # equals D_w * H(x)/(1+B_w*H(x)).
    # This comes from x=(g*(1+g²)+H(x))/(1+g²-g*H(x)).
    a,b,c,d=mm(w)
    A=rn(lambda g:c*g+d+g*(a*g+b),G) # nonnegative coefficients
    GG=rn(lambda g:1+g*g,G)
    DW=rn(lambda x,y:(x/y)**2,GG,A)
    BW=rn(lambda x,y,g,h:x/y-g/h,rn(lambda g:c+g*a,G),A,G,GG)
    return DW, BW

def run(cases,root,q):
    t.qlo,t.qhi=grid(q)
    t.side.cache_clear()
    # On first departure from 1 the H-coordinate is negative with
    # absolute value > .188 and < .423. The uniform tail domain
    # invariant and all three-digit language continuations suffice.
    v=[turn(cf(''.join(w),J)) for w in product('23','123','123') if context(''.join(w)) is not None]
    assert all(-F('.416')<l<=h<-F('.191') for l,h in v)
    assert context('1'*9)=='111' and step('111','1')=='111'
    assert turn(J)[0]>-F('.45') and turn(J)[1]<F('.45')
    rows=[]
    for w,z,k in cases:
        m=8+max(0,-k);n=8+max(0,k)
        a,b=w+'1'*m,z+'1'*n
        assert context(a)==context(b)=='111' and len(a)%2==len(b)%2
        X,Y=hdata(a);Z,W=hdata(b)
        R=rn(lambda p,r,s:p*r/s,q,Z,X)
        assert F('.90')<R[0]<=R[1]<F('1.15')
        assert max(abs(x) for x in Y+W)<F('.000064')
        assert F('2.15')*F('.45')**2*F('.000064')/(1-F('.45')*F('.000064'))<F('.000028')
        # If one tail first departs earlier, its contribution dominates
        # the later tail even after perturbation and a ratio on either side.
        assert F('.191')*F('.90')/F('1.00003') - F('.416')*F('.382')/F('.99997') > F('.007')
        assert F('.191')/F('1.00003') - F('1.15')*F('.416')*F('.382')/F('.99997') > F('.007')
        rr=isolate(w,z,(a,b),False,root,q)
        er=isolate(w,z,(a,b),True,root,q)
        alt=isolate(w,z,(a,b),True,root,q,alternate=True)
        assert rr[:2]==er[:2] and min(rr[2],er[2],alt[2])>0
        D=grid(X)[1]
        assert F(min(rr[2],er[2],alt[2]), S)>F('.006')*F(D,S)*G[1]**30
        returns_input=(hden(a)==hden(b))
        assert returns_input or (w,z)==('232','13')
        rows.append(dict(left=w,right=z,offset_right_minus_left=k,
                         value=grid(pvalue(w,z,q)),ratio=grid(R),returns_input=returns_input,
                         stop=[a,b],paths=rr[:2],alternate_paths=alt[:2],margin=min(rr[2],er[2],alt[2])))
    return rows

def new_ratio():
    return rn(lambda p,r,s:p*r/s,Q,hdata('1311111111111')[0],hdata('23211111111')[0])

if __name__=='__main__':
    print(json.dumps(dict(C21=run(Cases,('2','1'),Q),
                          C12=run((('12','2',1),('112','2',2)),('1','2'),new_ratio())),indent=2))
