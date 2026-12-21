"""Hub returns. A branching construction and an upper bound for interval closure."""
from bisect import bisect_left, bisect_right
from math import isqrt
from itertools import accumulate
from dataclasses import dataclass
import json
from returns import Q, m, M, hub, lang, coord, r, LO, HI

LOW,HIGH = 4117*Q//10000,4167*Q//10000
# A change of shape is a logistic map with derivative in [1/K,K].
K = 10015
U = 10000
assert LOW < r < HIGH and (M-m+2)*2<Q
assert max(HIGH-r,r-LOW)*U <= 2*(K-U)*Q
assert hub == (2,2,2) and all(s==hub or s[-3:]!=hub for s in lang.states)
E = 10**5


@dataclass
class Arc:
    word: str
    a: int
    b: int
    low: int
    high: int


def make(word,f):
    a,b,c,d=f
    x,y=sorted(coord(Q*(a*t+b*Q)//(c*t+d*Q)) for t in (m,M))
    lo=(y-x-2*E)*U//K
    hi=(y-x+2*E)*K//U+1
    assert 0<lo<=hi
    return Arc(word,x,y,lo,hi)


def step(f,k):
    a,b,c,d=f
    return b,a+k*b,d,c+k*d


def words(limit):
    maxq=[1,3]
    while len(maxq)<=limit:
        maxq.append(3*maxq[-1]+maxq[-2])
    groups=[]
    for n in range(limit+1):
        row=[]
        def extend(s,w,f):
            if len(w)==n:
                if s==hub:
                    row.append(make(w,f))
                return
            if f[3]>12*maxq[limit-n]:
                return
            for k in ((2,) if n-len(w)<=3 else (1,2,3)):
                t=lang.step(s,k)
                if t is not None:
                    extend(t,w+str(k),step(f,k))
        extend(hub,"",(1,0,0,1))
        groups.append(row)
    return groups


def obstruction(rows,den):
    # Allowed ratios [den/1000,1000/den]. Sum using a sorted window.
    assert 400<=den<=1000
    count=total=0
    blocks=[]
    for row in rows:
        # Both bounds increase with b-a.
        items=sorted(row,key=lambda x:x.high)
        low=[x.low for x in items]
        high=[x.high for x in items]
        assert low==sorted(low)
        sums=list(accumulate((1+isqrt(x.high*Q) for x in items),initial=0))
        blocks.append((low,high,sums))
    for i,row in enumerate(rows):
        for j in range(i,len(rows)-i):
            if not i+j:
                continue
            low,high,sums=blocks[j]
            for x in row:
                a=bisect_left(high,(x.low*den**2+10**6-1)//10**6)
                b=bisect_right(low,x.high*10**6//den**2)
                assert a<=b
                mult=1 if i==j else 2
                total+=mult*(1+isqrt(x.high*Q))*(sums[b]-sums[a])
                count+=mult*(b-a)
    return dict(min_ratio=den,pairs=count,upper_ppm=1+10**6*total//(Q*Q))


def eligible(row,p,second):
    # A whole rectangle lands in B. The next ratio stays in [p/1000,1000/p].
    ordered=sorted(second,key=lambda x:x.low)
    low=[x.low for x in ordered]
    result=[]
    for x in row:
        j=bisect_left(low,x.high)
        for k in range(j,len(ordered)):
            y=ordered[k]
            if y.high*p>x.low*1000:
                break
            for t in (p,1000):
                if ((1000*(x.a-E)+t*(y.a-E))*U <= LO*(1000+t)*K or
                    (1000*(x.b+E)+t*(y.b+E))*K >= HI*(1000+t)*U):
                    break
            else:
                result.append((x,y))
    return sorted(result,key=lambda a:a[0].a+a[1].a)


def before(a,b,p):
    def diff(x,y):
        z=y.a-x.b-2*E
        return z*(U*U if z>=0 else K*K)
    u,v=map(diff,a,b)
    return 1000*u+min(p*v,1000*v)>0


def lower_weight(v):
    # Floor of 10^8 times the 3/10 power.
    z=v**3*10**80//Q**3
    l,h=0,10**8
    while h>l+1:
        m=(l+h)//2
        if m**10<=z:
            l=m
        else:
            h=m
    return l


def chain(rows,p):
    items=[]
    for i in range(2,len(rows),2):
        for j in range(2,len(rows)-i,2):
            items+=eligible(rows[i],p,rows[j])
    items.sort(key=lambda a:a[0].a+a[1].a)
    score=[]
    prev=[]
    for i,a in enumerate(items):
        j=max((j for j in range(i) if before(items[j],a,p)),
              key=lambda j:score[j],default=-1)
        prev.append(j)
        val=min(x.low for x in a)
        score.append((score[j] if j>=0 else 0)+lower_weight(val))
    best=max(range(len(score)),key=lambda j:score[j])
    out=[]
    j=best
    while j>=0:
        out.append(items[j])
        j=prev[j]
    out.reverse()
    assert all(before(a,b,p) for a,b in zip(out,out[1:]))
    return out,score[best],len(items)


def main():
    if not __debug__:
        raise SystemExit("Enable assertions")
    groups=words(20)
    chosen,score,number=chain(groups,920)
    assert len(chosen)==130 and score>10**8
    no=obstruction(groups,420)
    assert no["upper_ppm"]<10**6
    print(json.dumps(dict(by_length=list(map(len,groups)),obstruction=no,
                          considered=number,score=score,branches=len(chosen),
                          words=[[x.word,y.word] for x,y in chosen]),indent=2))


if __name__=="__main__":
    main()
