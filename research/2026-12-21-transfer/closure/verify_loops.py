"""Check only the selected words with rational enclosures, without the search."""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import json
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from check import levels
sys.path.pop(0)

HERE=Path(__file__).resolve().parent
lang=levels.Language([1,2,3],map(levels.digits,levels.words("cp35")))
o=lang.scan([2]*10)
m,M=[lang.extremal_tail(o,b).outer(64) for b in (True,False)]
r,s=F("0.4117"),F("0.4167")
p=F("0.92")
assert m[1]<M[0] and 1/(2+s)>r and 1/(2+r)<s


def image(word,x):
    for k in reversed(word):
        x=1/(int(k)+x)
    return x


@lru_cache(None)
def arm(word):
    assert word and len(word)%2==0 and set(word)<=set("123")
    assert lang.scan((2,)*10+levels.digits(word))==o
    assert r<=image(word[::-1],r)<image(word[::-1],s)<=s
    return tuple(tuple(image(word,x) for x in t) for t in (m,M))


knots=[r+(s-r)*i/8 for i in range(9)]


@lru_cache(None)
def difference(x,y):
    values=[part(x,y,a,b) for a,b in zip(knots,knots[1:])]
    return min(a for a,b in values), max(b for a,b in values)


def part(x,y,r,s):
    # Enclose A(y)-A(x) directly, including negative gaps.
    lo,hi=y[0]-x[1],y[1]-x[0]
    a=(1+r*m[0])*(1+r*M[0])/((M[1]-m[0])*(1+s*x[1])*(1+s*y[1]))
    b=(1+s*m[1])*(1+s*M[1])/((M[0]-m[1])*(1+r*x[0])*(1+r*y[0]))
    assert 0<a<=b
    return (lo*a if lo>=0 else lo*b,hi*b if hi>=0 else hi*a)


def main():
    if not __debug__:
        raise SystemExit("Enable assertions")
    data=json.loads((HERE/"loops.json").read_text())
    assert len(data["words"])==130
    last=None
    score=0
    gap=F(1)
    for u,v in data["words"]:
        assert len(u)+len(v)<=20
        a,b=arm(u)
        c,d=arm(v)
        low,high=difference(a,b)
        small,big=difference(c,d)
        assert 0<low<=high<=small<=big and p*big<=low
        for t in (p,1):
            assert difference(m,a)[0]+t*difference(m,c)[0] > F("0.474")*(1+t)
            assert difference(m,b)[1]+t*difference(m,d)[1] < F("0.502")*(1+t)
            if last is not None:
                delta=(difference(last[0],a)[0]+t*difference(last[1],c)[0])/(1+t)
                gap=min(gap,delta)
        last=b,d
        l,h=0,10**8
        while h>l+1:
            k=(l+h)//2
            if F(k,10**8)**10<=low**3:
                l=k
            else:
                h=k
        score+=l
    assert gap>0 and score>10**8
    print(json.dumps(dict(branches=130, score=score, min_gap_floor_1e15=int(gap*10**15))))


if __name__=="__main__":
    main()
