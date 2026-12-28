"""Upper weights at every cut-free fork by one-sided continuant iteration."""
from collections import Counter
from functools import lru_cache
from math import isqrt
import json

UNIT = 10**35
SQUARED = UNIT*UNIT
SCALE = 10**10
DELTA = UNIT//10**17
STOP = isqrt(2*SQUARED)-UNIT
assert (STOP+UNIT)**2 < 2*SQUARED < (STOP+1+UNIT)**2
POWERS = {3:(3,25),4:(4,25)}  # two times the dimension exponent
DEPTH, EXTRA = 17, 7
MAX_PAST, MAX_DIV = 11, 32
HORIZON = {3:10,4:7}
LIMIT = 800
RANGES = ((3,411500,421710), (3,431900,449010), (4,449000,452173))


@lru_cache(None)
def hull(x):
    lo = UNIT//(x+1)
    hi = (SQUARED-1)//(UNIT+lo)+1
    assert lo*(x*UNIT+hi) <= SQUARED
    assert hi*(UNIT+lo)>=SQUARED and hi-lo<UNIT
    return lo,hi


def advance(r,k):
    a,b = r
    k *= UNIT
    return SQUARED//(k+b), (SQUARED-1)//(k+a)+1


def residual(j,limit,cut,r,w,k):
    # Read digit k, keeping the allowed interval for the new tail.
    a,b = w
    assert a > 0
    k *= UNIT
    if cut:
        l,h = (SQUARED-1)//b+1, SQUARED//a
    else:
        l,h = SQUARED//b, (SQUARED-1)//a+1
    return max(j[0],l-k), min(j[1],h-k,limit-k-r[cut])


class GiveUp(Exception):
    pass


def extreme(x,limit,past,owed,first,minimum,cut,stats):
    j = hull(x)
    orders = (tuple(range(1,x+1)),tuple(range(x,0,-1)))
    def visit(path,r,u):
        nonlocal visits
        visits += 1
        if visits>LIMIT:
            raise GiveUp
        n=len(path)
        stop = cut and n and u[0]<=STOP and STOP+1<=u[1]
        if n>=DEPTH and stop:
            return path
        if n==DEPTH+EXTRA:
            return None if cut else path
        for k in (orders[minimum^(n%2)] if n else (first,)):
            v=residual(j,limit,cut,r,u,k)
            if v[0]<=v[1]:
                ans=visit(path+(k,),advance(r,k),v)
                if ans is not None:
                    return ans
        return path if stop else None
    visits=0
    try:
        return visit((),past,j if cut else owed)
    finally:
        stats['visits']+=visits


@lru_cache(maxsize=120000)
def weight(x,r,w):
    NUM,DEN = POWERS[x]
    a,b = r,UNIT
    for d in w:
        a,b=b,a+d*b
    # The floating estimate is only a starting guess for integer tests.
    f=int(SCALE*(UNIT/b)**(NUM/DEN))
    upper=SCALE**DEN*UNIT**NUM
    den=b**NUM
    while f**DEN*den<upper:
        f+=1
    while (f-1)**DEN*den>=upper:
        f-=1
    assert 0<f<=SCALE and (f-1)**DEN*den<upper<=f**DEN*den
    return f


def bound(x,d,l,h,p,steps,stats):
    j=hull(x)
    # p is already in chronological order, backwards when testing
    # the other direction. q includes p and the extension so far.
    @lru_cache(None)
    def weak(q):
        if not q:
            return j,j
        state=weak(q[:-1])
        if state is None:
            return None
        r,u=state
        v=residual(j,h,False,r,u,q[-1])
        if v[0]>v[1]:
            return None
        return advance(r,q[-1]),v

    # Every uncut child has the common prefix of a necessary-test
    # extremum and a sufficient bridge to the constant 2 word.
    @lru_cache(None)
    def forced(q,k,m):
        state=weak(q)
        if state is None:
            return None
        r,u=state
        try:
            a=extreme(x,h,r,u,k,m,False,stats)
            if not a:
                return None
            b=extreme(x,l,r,u,k,m,True,stats)
        except GiveUp:
            stats['fallback']+=1
            return (k,)
        if not b:
            return (k,)
        assert a[0]==b[0]==k
        b=b+(2,)*len(a)
        n=1
        while n<len(a) and a[n]==b[n]:
            n+=1
        stats['cuts']+=1
        return a[:n]

    def split(w,f,L):
        a=forced(p+w,f,True)
        if a is None:
            return 0
        b=forced(p+w,f+1,False)
        if b is None:
            return 0
        return cost(w+a,L)+cost(w+b,L)

    @lru_cache(None)
    def cost(w,L):
        if weak(p+w) is None:
            return 0
        c=weight(x,r[0],w)
        if len(w)>=L:
            return c
        worst=0
        for f in range(1,x):
            worst=max(worst,split(w,f,L))
            if worst>=c:
                return c
        for digit in range(1,x+1):
            worst=max(worst,cost(w+(digit,),L))
        return min(c,worst)

    state=weak(p)
    if state is None:
        return 0,0,None
    r,u=state
    for L in (0,*range(2,steps+1)):
        v=split((),d,L)
        if v<SCALE:
            return v,L,r
    return v,-1,r

def verify(x,d,lo,hi):
    stats=Counter()
    def rec(p,a,b,z):
        step=min(HORIZON[x], 2+z//2+len(p))
        v,L,r=bound(x,d,a,b+DELTA,p,step,stats)
        if L>=0:
            stats['leaves']+=1
            stats['past']=max(stats['past'],len(p))
            stats['halves']=max(stats['halves'],z)
            stats['horizon']=max(stats['horizon'],L)
            stats['psum']=max(stats['psum'],v)
            return
        assert z<MAX_DIV or len(p)<MAX_PAST,(x,d,p,a,b,v)
        if len(p)<MAX_PAST and ((x==4 and not p) or z>=MAX_DIV or
                   (b-a)*1000<(r[1]-r[0])*(400 if d==3 else 85)):
            for k in range(1,x+1):
                rec((k,)+p,a,b,z)
        else:
            middle=(a+b)//2
            assert a<middle<b
            rec(p,a,middle,z+1)
            rec(p,middle,b,z+1)
    rec((),lo*(UNIT//100000),hi*(UNIT//100000),0)
    return dict(alphabet=x,first=d,lower=lo,upper=hi,weight_power=POWERS[x],**stats)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    results=[verify(x,d,l,h) for x,l,h in RANGES for d in range(1,x)]
    print(json.dumps(dict(unit=UNIT,scale=SCALE,margin=DELTA,
                          depth=DEPTH,extra=EXTRA,checks=results),indent=2))
