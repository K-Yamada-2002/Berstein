"""Integer tests for the projection and a bounded sample of the two graphs."""
from collections import Counter
from fractions import Fraction as F
from math import gcd
import json
from pathlib import Path
import sys

if not __debug__:
    raise SystemExit("enable assertions")
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-29-rational-contacts"))
from graphs import inputs, multiply, matrix, run

def exponents():
    out = {}
    for key,lo,rounded in (
        ("4.1",".24449384",".196460"),
        ("4.3",".31685944",".240617"),
        ("31/7",".5121916",".338708"),
        ("X",".649110741755",".787225"),
        ("cp35",".65070510173131",".788396")
    ):
        d = F(lo)
        k = d
        z = 2*d/(1+k)
        t = F(1)
        assert 2*k*t==2*d and 2*k+1-k==1+k
        u = 1/(2*d)
        while u>1:
            assert 2*d*u==d+2*d*(u-F(1,2))
            u-=F(1,2)
        assert 0<u<=1 and 0<2*d*u<=min(2*d,1)
        count = z if key in ("X","cp35") else z/2
        assert F(rounded)<count<F(rounded)+F(1,10**6)
        out[key]=dict(lower=lo,at_lower=str(count),rounded=rounded)
    return out


def stop(edges,lo,state):
    frontier=[(state,"",(1,0,0,1))]
    while frontier:
        i,w,h=frontier.pop()
        if h[3]>=lo:
            yield w,h
            continue
        for digit,j in enumerate(edges[i],1):
            if j>=0:
                frontier.append((j,w+str(digit),multiply(h,(0,1,1,digit))))


def sample(edges,o,lo):
    # This finite diagnostic concerns all words stopped from o.
    # For actual folds additionally check the loop condition and parity.
    base,weights=Counter(),Counter()
    col=set()
    slopes=Counter()
    folds=0
    for word,M in stop(edges,lo,o):
        assert M==matrix(word)
        a,b,c,d=M
        assert lo<=d<4*lo and abs(a*d-b*c)==1
        x,y=a+2*b,c+2*d
        assert gcd(x,y)==1 and (x,y) not in col
        col.add((x,y))
        h=(1,0,0,1)
        for j,dig in enumerate(word,1):
            h=multiply(h,(0,1,1,int(dig)))
            if h[3]**5>=lo**2:
                break
        assert h[3]**5>=lo**2
        k=matrix(word[j:])
        assert multiply(h,k)==M
        t,u,v,w=h
        slopes[(w,v)]+=1
        s,l=k[0]+2*k[1],k[2]+2*k[3]
        for p,q in ((0,1),(2,5),(1,1)):
            V,W=v*q+p*t,w*q+p*u
            assert V*s+W*l==p*x+q*y
            assert V==matrix(word[:j][::-1])[0]*p+matrix(word[:j][::-1])[1]*q
            assert 0<=V<=W
        base[y]+=1
        if len(word)%2==0 and run(edges,o,word)==o:
            P=word+"1112"+word[::-1]
            if all(legal(edges,o,q+"2") for q in (P,P[::-1])):
                assert matrix(P)==(2*x*x,2*x*y+1,2*x*y-1,2*y*y)
                folds+=1
                weights[y]+=1
    assert sum(base.values())==len(col)==sum(slopes.values())
    assert folds==sum(weights.values()) and folds
    return dict(stop=lo,paths=len(col),m=len(base),max_class=max(base.values()),
                prefixes=len(slopes),folds=folds,fold_m=len(weights),
                repeated_fold_m=sum(n>=2 for n in weights.values()))


def legal(edges,i,w):
    start=i
    for digit in w:
        i=edges[i][int(digit)-1]
        if i<0:return False
    return i==start


if __name__=="__main__":
    out={"bounds":exponents()}
    for name,edges,o in inputs():
        out[name]=[sample(edges,o,q) for q in (128,512,2048)]
    print(json.dumps(out,indent=2))
