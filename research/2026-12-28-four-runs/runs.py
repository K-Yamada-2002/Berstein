"""Exact certificates for the extremal exterior of an even 4-run."""
from fractions import Fraction as Q
from functools import lru_cache
import json

J = Q(1,5),Q(5,6)
DATA = {
    1: ("", "1313122313121112331312121121"),
    2: ("131312113132", "13131223131211"),
    3: ("", "13131211313313121331"),
    4: ("", "13131211313443131213121331"),
}


def arm(k):
    prefix, period = DATA[min(k,4)]
    return "313"+"1213"*k+"31"+prefix, period


@lru_cache(None)
def span(w):
    a,b,c,d = 1,0,0,1
    for x in map(int,w):
        a,b,c,d = b,a+x*b,d,c+x*d
    u,v = ((a*t+b)/(c*t+d) for t in J)
    return (u,v) if u<v else (v,u)


def value(k,places=30):
    p,q = arm(k)
    l,h = span(p+q*7)
    f,e = span("4"*(2*k-1)+p+q*7)
    a,b = 4+l+f, 4+h+e
    low = int(a*10**places)
    assert low == int(b*10**places)
    return Q(low,10**places), Q(low+1,10**places)


def height(word,i,radius=25):
    return (int(word[i]) + span(word[max(0,i-radius):i][::-1])[1]
            + span(word[i+1:i+1+radius])[1])


def earlier(k):
    # The suffix of the arm AFTER the forced 31 must be maximal.
    u,q = DATA[k]
    cap = value(k)[1] if k<4 else Q(9,2)
    assert len(q)%2==0
    past = arm(k)[0][:-len(u)] if u else arm(k)[0]
    if k<4:
        past = past[::-1]+"4"*(2*k)+past
    else:
        past = past[-18:]

    nodes = [0]*5
    def reject(w,n=0):
        nodes[n] += 1
        for i,d in enumerate(w):
            if d in "34":
                lo = int(d)+span(w[:i][::-1])[0]+span(w[i+1:])[0]
                if lo>cap:
                    return True
        return n<4 and all(reject(w+x,n+1) for x in "1234")

    memory = 20
    digits = (u+q*(memory+1))[:len(u)+memory+len(q)]
    for i,d in enumerate(map(int,digits)):
        for x in (range(d+1,5) if i%2 else range(1,d)):
            test = (past+digits[:i])[-memory:]+str(x)
            assert reject(test), (k,i,d,x,test)
    return nodes


def attainment(k):
    # From the 3 of the forced 31 through a periodic tail and exit.
    u,q = DATA[k]
    p = arm(k)[0]
    if k<4:
        before = p[::-1]+"4"*(2*k)+"313"+"1213"*k
    else:
        before = "1213"*4
    radius = 25
    copies = 8
    assert copies*len(q)>=2*radius+len(q)
    w = before+"31"+u+q*copies+"2"*(2*radius)
    bounds = [height(w,i,radius)
              for i in range(len(before),len(w)-radius)]
    margin = value(k)[0]-max(bounds)
    assert margin > Q(5,10**9)
    return len(bounds), int(margin*10**15)


def main():
    assert __debug__
    out = []
    assert min(span("31"))>=Q(6,23)
    assert max(span("31"))==Q(11,39)
    assert min(span("32"))==Q(11,38)
    assert min(span("312"))>Q(267,1000)
    assert max(span("121"))==Q(17,23)
    assert (4+Q(267,1000)+Q(6,23))**2 > Q(41,2)
    assert Q(266,1000)+1/(4+Q(266,1000))>Q(5001,10000)
    for k in DATA:
        lo,hi = value(k)
        assert Q(4498,1000)<lo<hi<Q(9,2)
        edges, gap = attainment(k)
        out.append({"k":k,"prefix":arm(k)[0],"period":arm(k)[1],
                    "floor_height_E30":int(lo*10**30),
                    "deviation_nodes":earlier(k),
                    "exit_and_period_checks":edges,
                    "margin_floor_E15":gap})
    print(json.dumps(out,indent=2))


if __name__=="__main__":
    main()
