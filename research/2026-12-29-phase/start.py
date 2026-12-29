"""Check that all finite test solutions on each half obey the initial cuts."""
from math import isqrt
from phase import *

M = 10**38


def entry(label,e,pair,lo,hi):
    starts = [initial(label,a) for a in pair]
    X,Y = [F(*convergent(a,k)) for a,k in zip(pair,starts)]
    Q = max(X.denominator,Y.denominator)
    low,high = lo*M//1,-(-hi*M//1)

    @lru_cache(None)
    def radii(q):
        # Inner approximations to the two open radii at high/M.
        u = (high*q)**2
        return ((high*q-isqrt(u-4*M*M)-1)//(2*q),
                (isqrt(u+4*M*M)-high*q)//(2*q))

    def start():
        a,b = radii(1)
        return a,M-b,0,1,1,1

    def correct(x,r):
        z = x[1] if e==1 else x[0]
        return e*(z*r.denominator-r.numerator*M)<=0

    stack = [(start(),start(),j) for j in (3,4)]
    count = accept = used = 0
    while stack:
        count += 1
        x,y,j = stack.pop()
        if j*M+x[0]+y[0]>high or j*M+x[1]+y[1]<low:
            continue
        if j==3 and (correct(x,X) and correct(y,Y) or correct(x,Y) and correct(y,X)):
            accept += 1
            continue
        if x[3]+x[5]>y[3]+y[5]:
            x,y = y,x
        xl,xu,xp,xq,xr,xs = x
        assert xr*xq-xp*xs==1
        assert xp*M<=xq*xl<=xq*xu and xs*xu<=xr*M
        p,q = xp+xr,xq+xs
        assert q<=Q
        used = max(used,q)
        a,b = radii(q)
        l,r = min(xu,-(-p*M//q)-b),max(xl,p*M//q+a)
        if xl<=l:
            stack.append(((xl,l,xp,xq,p,q),y,j))
        if r<=xu:
            stack.append(((r,xu,p,q,xr,xs),y,j))
    assert accept==2
    return dict(entries=starts,fractions=[str(X),str(Y)],cutoff=Q,
                boxes=count,accepted=accept,largest_test=used)


if __name__=="__main__":
    print(json.dumps({v[0]:entry(*v) for v in cases()},indent=2))
