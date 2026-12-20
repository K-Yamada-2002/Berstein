"""Outer and inner projections along finite paths back to the central band."""
from math import isqrt
from pathlib import Path
import json
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from check import levels
sys.path.pop(0)

Q = 10**32
ERR = 10**10
LO, HI = 474*Q//1000, 502*Q//1000
r = isqrt(2*Q*Q)-Q
bans = levels.words("cp35")
lang = levels.Language([1,2,3],map(levels.digits,bans))
hub = lang.scan([2]*max(map(len,bans)))


def endpoints(state):
    out = []
    for low in (True,False):
        tail = lang.extremal_tail(state,low)
        a,b = tail.outer(100)
        assert 0 < a < b < 1 and (b-a)*Q < 1
        out.append(int(a*Q))
    return out


ends = {s:endpoints(s) for s in lang.states}
m, M = ends[hub]
assert M-m > Q//3


def coord(x):
    return Q*(x-m)*(Q*Q+r*M)//((M-m)*(Q*Q+r*x))


class Node:
    __slots__ = "s","f","a","b","w","children"

    def __init__(self,s,f):
        self.s,self.f = s,f
        a,b,c,d = f
        x,y = [coord(Q*(a*t+b*Q)//(c*t+d*Q)) for t in ends[s]]
        self.a,self.b = min(x,y),max(x,y)
        self.w = abs(x-y)
        self.children = None

    def next(self):
        if self.children is None:
            a,b,c,d = self.f
            self.children = [Node(lang.step(self.s,k),(b,a+k*b,d,c+k*d))
                             for k in lang.allowed_digits(self.s)]
        return self.children


def candidates(root, digits, count, both=False, cap=None):
    # Cost is max(physical width ratio, reciprocal) in thousandths.
    stack = [(root,root,count,LO-ERR,HI+ERR,1000,1000)]
    result = []
    visited = 0
    while stack:
        x,y,left,low,high,lower,upper = stack.pop()
        pending = [(x,y,0,0)]
        while pending:
            a,b,i,j = pending.pop()
            visited += 1
            assert visited <= 6000000
            if (a.b+b.b < 2*(low-ERR) or a.a+b.a > 2*(high+ERR)):
                continue
            if i+j < digits:
                if not j:
                    pending.extend((z,b,i+1,0) for z in a.next())
                pending.extend((a,z,i,j+1) for z in b.next())
            if not i+j or (both and not i*j):
                continue
            start = ((a.a+b.a)*1000+474*(a.w+b.w))//2000
            stop = ((a.a+b.a)*1000+526*(a.w+b.w))//2000
            left_lo,right_hi = max(low,start),min(high,stop)
            if left_lo-ERR>right_hi+ERR:
                continue
            v,w = max(a.w,b.w),min(a.w,b.w)
            lo = max(lower, (1000*(v-ERR)+w+ERR-1)//(w+ERR))
            if cap is not None and lo>cap:
                continue
            hi = max(upper, (1000*(v+ERR)+w-ERR-1)//(w-ERR)) if w>ERR else None
            assert hi is not None
            if left==1:
                result.append((left_lo,right_hi,lo,hi))
            else:
                stack.append((a,b,left-1,left_lo,right_hi,lo,hi))
    return sorted(result),visited


def merge(items, inner, cap=None):
    rows=[]
    err = ERR if inner else -ERR
    for a,b,lo,hi in items:
        if cap is not None and (hi if inner else lo)>cap:
            continue
        # The root interval itself is exact.
        l,h = max(LO,a+err),min(HI,b-err)
        if l>h:
            continue
        if rows and rows[-1][1]>=l:
            rows[-1][1] = max(rows[-1][1],h)
        else:
            rows.append([l,h])
    return rows


def threshold(items, inner):
    low, high = 999, max(row[3] for row in items)
    if merge(items,inner,high)!=[[LO,HI]]:
        return None
    while high>low+1:
        k=(low+high)//2
        if merge(items,inner,k)==[[LO,HI]]:
            high=k
        else:
            low=k
    return high


def trial(d,k,both=False,cap=None):
    items,n=candidates(Node(hub,(1,0,0,1)),d,k,both,cap)
    least=None if cap else threshold(items,False)
    assert cap or least==threshold(items,True)
    inner,outer=[merge(items,b,cap) for b in (True,False)]
    peak=max(inner,key=lambda v:v[1]-v[0])
    size=lambda v:sum(y-x for x,y in v)
    return dict(digits=d,steps=k,both=both,cap=cap,visits=n,paths=len(items),
                least_milli=least,
                length_ppm=[10**6*size(inner)//(HI-LO),-(-10**6*size(outer)//(HI-LO))],
                inner_components=len(inner),outer_components=len(outer),
                longest_inner=[-(-peak[0]*10**12//Q),peak[1]*10**12//Q])


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    results=[trial(d,1) for d in (5,6,7,8)]
    results+=[trial(6,2),trial(6,2,True)]
    results+=[trial(6,k,False,2000) for k in (1,2,3)]
    print(json.dumps(results,indent=2))
