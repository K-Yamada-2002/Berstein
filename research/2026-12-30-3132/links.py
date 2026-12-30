"""Exits from a palindrome chain at spacing 23. All fractions are exact."""
from fractions import Fraction as F
from itertools import product
import json

from threshold import (CORE, BRIDGE, STEM, LOOP, BOUND, bounds, direct,
                       force, completion)


STEP = BRIDGE+CORE
EXIT = BRIDGE+"312132"
TAIL = "113231"
MORE = ("32*13","121*23","111*1","1*112")


def frac(word,x):
    for d in map(int,reversed(word)):
        x = 1/(d+x)
    return x


def apply(word,x):
    return tuple(sorted(frac(word,z) for z in x))


def derivative(word):
    c,d = 0,1
    for v in map(int,word):
        c,d = d,c+v*d
    return F(1,(c+d)**2),F(1,d*d)


def cf(u,w):
    return bounds(u+w*17)


def peak(x,y):
    a,b = apply(CORE[1:],y)
    return 3+x[0]+a,3+x[1]+b


def text(x,n=72):
    a,b = (v*10**n//1 for v in x)
    assert a==b
    return f"{a//10**n}.{a%10**n:0{n}d}"


def departure():
    assert BRIDGE==BRIDGE[::-1] and CORE==CORE[::-1]
    assert len(STEP)==23 and len(CORE)==6 and len(EXIT)==23
    banned = force()[0]
    for w in MORE:
        assert direct(w)>BOUND
        b = w.replace("*","3")
        banned.update((b,b[::-1]))
    h = max(map(len,banned))
    # Matching twenty digits forces a new core by the trailing 2313.
    assert STEP[:20]==BRIDGE+"313" and STEP[16:]+"2"=="23133132"
    assert EXIT[:19]==STEP[:19] and EXIT[19]=="2"
    assert (STEM+LOOP)[:20]!=STEP[:20]
    assert STEM==STEP[:18] and EXIT[:18]==STEM
    site = "2"+CORE+"2"
    run = "2"+CORE+STEM
    assert all(run[i:i+8]!=site[:len(run)-i] for i in range(1,23))
    assert TAIL[::-1] in TAIL*2 and LOOP[::-1] in LOOP*2
    p = cf("",STEP)
    guard = min(bounds(STEP[:j]+d)[0]-p[1] for j in range(1,20) for d in "123"
                if (d>STEP[j] if j%2 else d<STEP[j]))
    assert guard>F(1,10**13)
    # Once below the period it is enough to maximize after the 312 branch.
    w = EXIT+TAIL*8
    assert completion("3"+w,banned,0)
    tests = []
    for j in range(20,len(EXIT)+h+len(TAIL)):
        for d in "123":
            if not (d>w[j] if j%2 else d<w[j]):
                continue
            v = "3"+w[:j]+d
            depth = next(t for t in range(2) if not completion(v,banned,t))
            if j>=len(EXIT)+h:
                assert not completion(v[-h:],banned,1)
            tests.append(depth)
    return dict(guard_lower=text((guard,guard),23),blocked=tests.count(0),blocked_next=tests.count(1))


def competitors():
    # Diameter 16 windows. Check the outside, both interfaces, and one
    # interior period by putting three cores between the two exits.
    arm = EXIT+TAIL*6
    k = 8
    z = arm[::-1]+CORE+STEP*2+arm
    omit = {len(arm)+23*i+j for i,j in product(range(3),(0,5))}
    idx = [i for i in range(k,len(z)-k) if i not in omit and z[i]=="3"]
    hi = max(3+bounds(z[i-k:i][::-1])[1]+bounds(z[i+1:i+1+k])[1]
             for i in idx)
    assert hi<F(4125,1000)
    assert len(arm)-len(EXIT)>=2*k+len(TAIL)
    return dict(tests=len(idx),bound=str(hi))


def run():
    a,b = derivative(CORE[1:])
    _,u = derivative(STEP)
    assert a>F(1,10000) and b<F(1,2) and u<F(1,10**17)
    r = cf(STEM,LOOP)
    s = cf(EXIT,TAIL)
    p = cf("",STEP)
    assert r[1]<s[0]<s[1]<p[0]
    assert p[1]-s[0]<F(1,10**15)
    t = peak(p,p)
    end = peak(p,s)
    x = apply(STEP,s)
    two = peak(x,s)
    three = peak(apply(STEP,x),s)
    delta = three[0]-t[1],three[1]-t[0]
    assert F(4126,1000)<t[0]<t[1]<three[0]<three[1]<end[0]<end[1]<two[0]
    assert two[1]<BOUND and two[1]-t[0]<F(1,10**18)
    return dict(exit_checks=departure(),other_sites=competitors(),
                periodic=text(t),infinite=text(end),two=text(two),three=text(three),
                separation=text(delta))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(run(),indent=2))
