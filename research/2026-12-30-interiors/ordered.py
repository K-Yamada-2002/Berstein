"""Validate ordered four-digit exits with rational interval bounds."""
from fractions import Fraction as F
from pathlib import Path
import json
from wide import q

BANDS=((452079,452300),(452300,452310),(452390,452420),
       (452510,452655),(452655,452763),(452763,452800))
UNIT=10**5
EXTRA=F(1,10**17)
ALPHABET="4321"
TRIAL=16
INIT=(q.J,q.J)
DATA=Path(__file__).resolve().with_name("exits.txt")


def step(state,ch,cap):
    if state is None:
        return None
    (a,b),(l,h)=state
    k=int(ch)
    l,h=max(q.J[0],1/h-k),min(q.J[1],1/l-k,cap-k-a)
    if l<=h:
        return ((1/(k+b),1/(k+a)),(l,h))
    return None


def read(word,cap):
    u=INIT
    for c in word:
        u=step(u,c,cap)
    return u


def dead(s,n,cap):
    return s is None or n>0 and all(dead(step(s,c,cap),n-1,cap) for c in ALPHABET)


def compare(past,word,offset,lower,cap):
    # offset refers only to parity. Zero also means testing from the first digit.
    s=read(past,cap)
    n=0
    for j,d in enumerate(word,offset):
        if s is None:
            break
        if j:
            more=lower^(j%2==1)
            for c in ALPHABET:
                if c!=d and (c>d)==more:
                    assert dead(step(s,c,cap),TRIAL,cap),(past,word,j,d,c,lower,cap)
                    n+=1
        s=step(s,d,cap)
    return n


def height(past,word,after):
    return max([2+2*q.J[1]]+
               [int(d)+q.span((past+word[:i])[::-1])[1]+q.span(word[i+1:]+after)[1]
                for i,d in enumerate(word) if d>="3"])


def verify(tokens,low,high):
    cap=F(high,UNIT)+EXTRA
    bottom=F(low,UNIT)
    num=excluded=checks=0
    maximum=F(0)
    def node(past,split):
        nonlocal num,excluded,checks,maximum
        token=next(tokens)
        if token=="S":
            for d in ALPHABET:
                node(d+past,split)
            return
        num+=1
        assert len(token)==2 and token[0] in "NY"
        first=token[1]
        if token=="N0":
            assert read(past,cap) is None
        else:
            assert int(first) in (split,split+1)
        if token.startswith("N"):
            if first!="0":
                assert dead(read(past+first,cap),TRIAL,cap)
            excluded+=1
            return
        stem,p,e=next(tokens),next(tokens),int(next(tokens))
        a=stem if stem!="-" else ""
        assert 0<=e<len(p) and len(p)%2==0 and set(a+p)<=set(ALPHABET)
        assert (a+p)[0]==first
        lower=int(first)==split
        b=p*((32+len(p)-1)//len(p))
        checks+=compare(past,a+b,0,lower,cap)
        checks+=compare(b,p,len(a+b),lower,cap)
        maximum=max(maximum,height(past,a+b,b),height(b,p,b),
                    height(b,b+p[:e],"2"*40))
        assert maximum<bottom,(past,split,token,a,p,e,low,maximum)

    assert next(tokens)==str(low)
    for split in range(1,4):
        assert next(tokens)==str(split)
        node("",split)
    return dict(low=low,high=high,leaves=num,excluded=excluded,
                comparisons=checks,slack=(bottom-maximum)*q.SCALE//1)


def check():
    tokens=iter(DATA.read_text().split())
    rows=[verify(tokens,*pair) for pair in BANDS]
    assert next(tokens,None) is None
    return dict(unit=UNIT,extra=str(EXTRA),slack_scale=q.SCALE,trial=TRIAL,bands=rows)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(),indent=2))
