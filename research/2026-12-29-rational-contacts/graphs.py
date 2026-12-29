"""Finite graphs in the contact calculations. Standard-library Python."""
from collections import Counter
from math import gcd
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("enable assertions")

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-20-levels"))
from levels import graph, words


def inputs():
    short = "131 21322 21323 2313 123121".split()
    cases = {"X":sorted(set(short+[w[::-1] for w in short])), "cp35":words("cp35")}
    for name,bans in cases.items():
        assert all("3" in b and b[::-1] in bans for b in bans)
        edges,o = graph(bans)
        assert (len(bans),len(edges),o)=={"X":(9,20,11),"cp35":(41,128,75)}[name]
        yield name,edges,o


def roots(m,k):
    n = m*m
    h = n//k
    for a in range(n-h,n+h+1):
        for b in range(-h,h+1):
            g = gcd(a,b)
            if n*n%g:
                continue
            period = a//g
            c0 = (-n*n//g * pow(b//g,-1,period))%period if period>1 else 0
            for c in range((c0+h)%period-h,h+1,period):
                d,r = divmod(n*n+b*c,a)
                assert not r
                if abs(d-n)<=h and gcd(a,b,c,d)==1:
                    yield a,b,c,d


def multiply(u,v):
    a,b,c,d=u
    p,q,r,s=v
    return (a*p+b*r,a*q+b*s,c*p+d*r,c*q+d*s)


def det(m):
    return m[0]*m[3]-m[1]*m[2]


def inverse(u):
    a,b,c,d=u
    assert abs(det(u))==1
    return tuple(t*det(u) for t in (d,-b,-c,a))


def digit(k):
    return (0,1,1,k)


def matrix(u):
    h=(1,0,0,1)
    for k in u:
        h=multiply(h,digit(int(k)))
    return h


def run(edges,i,u):
    for k in u:
        i=edges[i][int(k)-1]
        assert i>=0
    return i


def move(h,i,j,t,edges):
    v = int(t)
    if v<0:
        return multiply(inverse(digit(-v)),h),i,run(edges,j,[-v])
    return multiply(h,digit(v)),run(edges,i,[v]),j


def certificate(h,edges,o,start,cycle):
    current=h,o,o
    for u in start:
        current=move(*current,u,edges)
    before=current
    assert any(t<0 for t in cycle) and any(t>0 for t in cycle)
    for u in cycle:
        current=move(*current,u,edges)
    assert current[1:]==before[1:]
    assert current[0] in (before[0],tuple(-x for x in before[0]))


def corner(h):
    a,b,c,d=h
    l,r=5*(a+4*b)-4*(c+4*d),4*(a+4*b)-(c+4*d)
    p,q=5*(4*a+5*b)-4*(4*c+5*d),4*(4*a+5*b)-(4*c+5*d)
    return min(l,r,p,q)<=0<=max(l,r,p,q)


def solve(h,edges,o,total=60000,branch=False):
    """Depth first with path and failed suffix memoization."""
    loops={}
    ix={}
    stack=[]
    # Stack frames record state, denominators, choices, arrival.
    def arrive(v,i,j,a,b,t):
        if i<0 or j<0 or not corner(v):
            return False
        if next(x for x in v if x)<0:
            v=tuple(-x for x in v)
        key=(v,i,j)
        if key in ix:
            idx=ix[key]
            if idx<0:
                return False
            whole=[z[-1] for z in stack[1:]]+[t]
            if branch:
                # Rotate a closed path to each of its vertices.
                # Keep two rotations on distinct outgoing digits.
                word=whole[idx:]
                for k in range(idx,len(stack)):
                    state=stack[k][:3]
                    if state in loops:
                        prev,pos=loops[state]
                        if prev[pos]!=whole[k]:
                            return whole[:k],prev[pos:]+prev[:pos],whole[k:]+whole[idx:k]
                    else:
                        loops[state]=word,k-idx
                return False
            certificate(h,edges,o,whole[:idx],whole[idx:])
            return (idx,len(whole)-idx)
        ix[key]=len(stack)
        stack.append((v,i,j,a,b,iter((2,1,3)),t))
        return False
    arrive(h,o,o,(0,1),(0,1),0)
    while stack:
        v,i,j,a,b,choices,t=stack[-1]
        k=next(choices,None)
        if k is None:
            stack.pop()
            ix[(v,i,j)]=-1
            continue
        p,q,r,s=v
        if a[1]<=b[1]:
            out=arrive((q,p+k*q,s,r+k*s),edges[i][k-1],j,(a[1],a[0]+k*a[1]),b,k)
        else:
            out=arrive((r-k*p,s-k*q,p,q),i,edges[j][k-1],a,(b[1],b[0]+k*b[1]),-k)
        if out:
            return ("pair" if branch else "hit"),len(ix),out
        if len(ix)>total:
            return "UNKNOWN",len(ix),None
    return ("UNKNOWN" if branch else "miss"),len(ix),None


def search(m,k,limit):
    values=list(roots(m,k))
    result=[]
    for name,edges,o in inputs():
        counts=Counter()
        cost=peak=pre=cycle=0
        fail=[]
        for h in values:
            status,states,path=solve(h,edges,o,limit)
            cost+=states
            peak=max(peak,states)
            counts[status]+=1
            if path:
                pre=max(pre,path[0])
                cycle=max(cycle,path[1])
            else:
                fail.append([status,h])
        result.append(dict(name=name,m=m,order=k,total=len(values),counts=counts,
                           states=cost,peak=peak,head=pre,period=cycle,exceptions=fail))
    return result


if __name__=="__main__":
    import json
    top,k,limit=map(int,sys.argv[1:])
    for m in range(1,top+1):
        for row in search(m,k,limit):
            print(json.dumps(row,sort_keys=True),flush=True)
