"""Weaker four-letter cuts requiring just four two-letter exclusions."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent.parent/"theory"/"verified"/"2026-12-28-component-dichotomy"))
import four as q

H=F("4.529")
LOW=F("4.49")
PAD="2"*60
BANS=("14","24","41","42")


def height(b,past):
    cap=2+2*q.J[1]
    for i,d in enumerate(b):
        if d=="3":
            for p in past:
                a=q.span(b[:i][::-1]+p)[1]
                c=q.span(b[i+1:]+PAD)[1]
                cap=max(cap,3+a+c)
    return cap


def cuts():
    assert 4+q.span("2")[0]+q.J[0]>H
    assert q.J[0]<=q.span("4")[0] and q.J[1]>=q.span("1")[1]
    assert all(q.span(str(i))[0]>q.span(str(i+1))[1] for i in (1,2,3))
    # previous digits are listed in outward order
    tests=[("13","",""),("14","",""),("24","3",""),
           ("12","1133","113"),("12","23111","231"),
           ("23","21312","2131"),("34","31312","3131")]
    out=[]
    for pair,word,forced in tests:
        cap=height(word,("3","4") if pair.endswith("4") else ("",))
        assert cap<LOW
        a,b=q.span(word+PAD)
        md=[]
        if not forced:
            md.extend((q.span(pair[0])[0]-b,a-q.span(pair[1])[1]))
        else:
            first=word[0]==pair[0]
            assert word[0] in pair and word.startswith(forced)
            md.append(a-q.span(pair[1])[1] if first else q.span(pair[0])[0]-b)
            for extra in product("1234",repeat=len(forced)-1):
                w=word[0]+''.join(extra)
                if w==forced or any(ban in w for ban in BANS):
                    continue
                l,h=q.span(w)
                md.append(l-b if first else a-h)
        assert min(md)>F(1,10000)
        out.append(dict(split=pair,bridge=word,forced=forced,tests=len(md),
                        separation=int(q.SCALE*min(md)),slack=int(q.SCALE*(LOW-cap))))
    return out


def weights():
    result={}
    for pair in (("113","231"),("2131","3"),("3131","4")):
        total=0
        for w in pair:
            a,b=F(1,5),1
            for k in map(int,w):
                a,b=b,a+b*k
            total+=q.upper_power(1/b,2,5)
        assert total<q.SCALE
        result[' '.join(pair)]=total
    return result


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(dict(scale=q.SCALE,rows=cuts(),at_one_fifth=weights(),
                          at_eighteen_over_25=q.pressure()),indent=2))
