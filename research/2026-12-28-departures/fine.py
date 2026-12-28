"""Directed departures with finer arithmetic near the periodic height."""
from math import isqrt
import sys
from collections import Counter

Q = 10**60
S = Q*Q
K = 263*Q//1000, 792*Q//1000
Z = isqrt(2*S)-Q
assert (Q+Z)**2 < 2*S < (Q+Z+1)**2
LOW,HIGH = (x*(Q//10**6) for x in (4127328,4216371))
R = 104
ORDER = ('123','321')
stats = Counter()

def up(x):
    return (S-1)//x+1

def cf(x, d):
    return S//(x[1]+d*Q), up(x[0]+d*Q)

def along(w, x=K):
    for c in w:
        x=cf(x,int(c))
    return x

def step(state,d,h,inner=False):
    (l,r),(a,b)=state
    e=d*Q
    if inner:
        a,b=max(K[0],up(b)-e), min(K[1],S//a-e,h-e-r)
    else:
        a,b=max(K[0],S//b-e), min(K[1],up(a)-e,h-e-l)
    if a<=b:
        return cf((l,r),d),(a,b)

def walk(w,r,t,inner):
    z=r,K
    for c in w:
        z=step(z,int(c),t,inner)
        if not z: break
    return z

def finish(z,t,n):
    budget=1200
    def go(z,depth):
        nonlocal budget
        if not z: return False
        a,b=z[1]
        if a<=Z and Z+1<=b: return True
        if not depth or budget<=0: return False
        budget-=1
        return any(go(step(z,d,t,True),depth-1) for d in (2,3,1))
    return go(z,n)

def safe(a,p,r,l):
    w=p*((R+len(p)-1)//len(p))
    x=along(w)
    y=along(w[::-1])
    for prefix,r0 in ((a+w,r),(p,x)):
        u=walk(prefix,r0,l,True)
        if not u or u[1][0]>y[0] or u[1][1]<y[1]:
            return False
    q=walk(w,x,l,True)
    return finish(q,l,max(150,len(p)+90))

def possible(z,t,n):
    if not z: return False
    if not n or z[1][0]<=Z<=z[1][1]: return True
    return any(possible(step(z,d,t),t,n-1) for d in (2,1,3))

def check_cycle(p,t,minimum):
    z=walk((p*(1+R//len(p)))[-R:],K,t,False)
    for c in p:
        if not z: return True
        for v in ORDER[minimum]:
            if c==v: break
            if possible(step(z,int(v),t),t,76): return False
        minimum=not minimum
        z=step(z,int(c),t)
    return True

def greedy(z,t,d,minimum,n):
    prefix=[str(d)]
    def go(z,want_min):
        if not z: return False
        if len(prefix)==n: return True
        for c in ORDER[want_min]:
            v=step(z,int(c),t)
            if not v: continue
            prefix.append(c)
            if go(v,not want_min): return True
            prefix.pop()
        return False
    if go(step(z,d,t),not minimum):
        return ''.join(prefix)

def check(z,d,minimum,a,t,n):
    u=greedy(z,t,d,minimum,n+76)
    if not u:
        stats['pruned']+=1
        return True
    u=u[:n]
    for size in range(2,n//2+1,2):
        p=u[-size:]
        if u[-size*2:-size]!=p: continue
        i=n-2*size
        while i and u[i-1]==u[i-1+size]: i-=1
        if n-i<R+size: continue
        p=u[i:i+size]
        if safe(u[:i],p,z[0],a) and check_cycle(p,t,minimum^(i%2)):
            stats['bound']+=1
            stats['stem']=max(stats['stem'],i)
            stats['period']=max(stats['period'],size)
            return True
        return False
    return False

def test(w):
    n=len(w)
    s=w*((180+n-1)//n)
    r=along(s)
    q=along(s[::-1])
    low=LOW
    v=[]
    for i,c in enumerate(w):
        low=max(low,int(c)*Q+r[0]+along(w[i+1:][::-1],q)[0])
        x=w[i:]+w[:i]
        v.append((x*(1+n%2),r))
        r=cf(r,int(c))
    assert low<=HIGH
    def direct(t):
        return any(finish(walk(x,r,t,True),t,100) for x,r in v)
    def solve(a,b,level):
        stats['visits']+=1
        if direct(a):
            stats['direct']+=1
            return True
        t=b+1
        for x,r in v:
            z=walk(x,r,t,False)
            if not z: continue
            k=int(x[0])
            for d in (k-1,k+1):
                if not 1<=d<=3: continue
                if not possible(step(z,d,t),t,30): continue
                if check(z,d,d<k,a,t,348) or check(z,k,k<d,a,t,348):
                    continue
                if check(z,d,d<k,a,t,1536): continue
                if b-a<=1 or level>=210:
                    print('miss',w,x,d,a,b,flush=True)
                    return False
                mid=(a+b)//2
                return solve(a,mid,level+1) and solve(mid,b,level+1)
        return True
    h=min(HIGH,low+Q//10**16)
    while h<HIGH and not direct(h):
        h=min(HIGH,low+10000*(h-low))
    return solve(low,h,0)

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    sys.setrecursionlimit(10000)
    for row in sys.stdin:
        data=row.split()
        if not data or data[0]!='defer':
            continue
        _,w=data
        if not test(w):
            raise SystemExit('incomplete')
        stats['words']+=1
    for name in sorted(stats):
        print(name,stats[name])
