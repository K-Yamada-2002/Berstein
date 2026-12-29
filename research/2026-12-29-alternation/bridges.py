"""All periods p = 68 + r + 24k. Only k=0 and a common k>=1 bound are compared."""
from collections import Counter
from functools import cache
from scope import HERE, DIGITS
from levels import (A,B,U,V,X,Y,F,hull,tails,shift,height,matrix,json,
                    CAP, OTHER)
import short

CORE = B[0][::-1]+"3"+U*2+A[0]
CYCLE = A[1],B[1]
HEAD = A[0],V*2+B[0]
TARGET = hull(A), hull(shift(B,V*2))
R = height(A,shift(B,V*2))
ERR = F("1e-6")
SMALL = F("1e-21")


def constants():
    assert len(CORE)==44
    assert R[1]+SMALL<CAP
    assert R[0]>F("4.5217474918")
    assert height(A,shift(B,V*4))[0]>R[1]+SMALL
    assert all(matrix(w)[3] <= 315000000 for w in HEAD)
    for j in "123":
        assert tails(j)[0] - tails(str(int(j)+1))[1] > F(1,50)
    assert 1 > 800*315000000**2*SMALL
    for w in CYCLE:
        a,b,c,d = matrix(w)
        assert a+d==5330 and a*d-b*c==1 and d>4100
    assert 4100*10 > 7*5330
    assert 2*10**6 < 5329**2-2
    assert F(1,1)-F(2,5329**2)>0 and F(4,5329**2-2)<ERR


@cache
def deviation(k,i,w):
    a,b = short.extent(HEAD[i]+CYCLE[i]*k+w)
    l,u = TARGET[i]
    return a-u,b-l


def bounds(k,a,b,complete):
    if complete:
        z = a+b[::-1]
        a = z + (CYCLE[1][::-1] if k else CORE)
        b = z[::-1] + (CYCLE[0][::-1] if k else CORE[::-1])
    l,s = deviation(k,0,a)
    u,t = deviation(k,1,b)
    return max(0,l)+max(0,u),max(0,s)+max(0,t), min(s,t)>=0


def compare(k,goal):
    # k=1 evaluates the comparison intervals for every positive k.
    n = len(goal)
    st = [("","")]
    _,m,_ = bounds(k,goal,"",True)
    assert m*5330**(2*k)*(1+ERR)<SMALL
    sums = Counter()
    while st:
        a,b = st.pop()
        done = len(a)+len(b)==n
        lower,_,ok = bounds(k,a,b,done)
        if not ok:
            sums["negative"] += 1
        elif lower*(1-ERR)>m*(1+ERR):
            sums["higher"] += 1
        elif done:
            assert a+b[::-1]==goal
            sums["winner"] += 1
        else:
            sums["split"] += 1
            st.extend([(a+d,b) if len(a)<=len(b)+8 else (a,b+d)
                       for d in DIGITS])
    assert sums["winner"]==1
    return sums


@cache
def window(w):
    j = len(w)//2
    a,b = short.extent(w[:j][::-1])
    c,d = short.extent(w[j+1:])
    return int(w[j])+a+c,int(w[j])+b+d


def check_word(k,z):
    p = CORE+CYCLE[0]*k+z+CYCLE[1][::-1]*k
    n = len(p)
    w = p*3
    center = n+len(B[0])

    def read(i,d):
        return window(w[center+i-d:center+i+d+1])

    l,h = read(0,23)
    assert short.LEFT[1]<l<h<short.RIGHT[0]
    assert read(9,23)[1]<F("4.5217474918")
    top = max(read(i,16)[1] for i in range(n) if i not in (0,9,18))
    assert top<OTHER
    shifted = p[8:]+p[:8]
    t,s,at,count = short.score(shifted)
    assert at==18 and count==1 and short.in_gap(s)
    assert R[1]**2<t<(R[0]+SMALL/5330**(2*k))**2
    return top


def check():
    constants()
    data = (HERE/"bridges.txt").read_text().splitlines()
    assert len(data)==24
    highest = F(0)
    sums = [Counter(),Counter()]
    for j,w in enumerate(data):
        assert len(w)==24+j and set(w)<=set(DIGITS)
        match = all(w[i]==CYCLE[0][i%12] for i in range(len(w)))
        assert (match and (len(w)%12==2))==(j in (2,14))
        for k in range(2):
            sums[k].update(compare(k,w))
        for k in range(4):
            highest = max(highest,check_word(k,w))
    return dict(count=len(data), bounds=list(map(dict,sums)),
                windows=window.cache_info().misses, upper=str(highest))


if __name__=="__main__":
    print(json.dumps(check(),indent=2))
