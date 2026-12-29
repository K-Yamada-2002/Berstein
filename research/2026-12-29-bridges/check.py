"""Cross-check the signs at joins by first differing digits."""
from itertools import product
from pathlib import Path
from collections import Counter
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"2026-12-29-phase"))
from phase import cases, digits, matrix

if not __debug__:
    raise SystemExit("Run with assertions enabled")


def sign(x):
    assert x
    return 1 if x>0 else -1


def coeff(arm):
    # Sign of the radical coefficient after the fractional-linear head.
    head,p = arm
    a,b,c,d = matrix(p)
    A,B,C,D = matrix(head)
    delta = (d-a)**2+4*b*c
    norm = (C*(a-d)+2*D*c)**2-C*C*delta
    return sign((A*D-B*C)*norm)


def first(arm,word):
    ref = digits(arm,len(word))
    i = next(i for i,(x,y) in enumerate(zip(ref,word)) if x!=y)
    return (-1)**i*sign(int(ref[i])-int(word[i]))


def join(u,v,k):
    # k complete periods in addition to a possible proper prefix.
    (a,p),(b,h)=u,v
    assert len(p)==len(h)
    j = (2*p).index(h[::-1])
    middle = a+p*k+p[:j]+b[::-1]
    assert middle[::-1].startswith(b+h*k)
    return middle


def check(u,v,k,ext1,ext2):
    middle = join(u,v,k)
    p,q,r,s = matrix(middle)
    sigma = p*s-q*r
    expected = -sigma*coeff(v),-sigma*coeff(u)
    actual = first(u,middle+ext2),first(v,middle[::-1]+ext1)
    assert actual==expected
    return actual


def main():
    artificial,actual = Counter(),Counter()
    for p in ("1","2","12","112","1212","12113","13312112"):
        heads = ("","1","2","3","31","121","3121")
        for a,b in product(heads,repeat=2):
            # The central digit 4 has height >4. All other digits
            # here are <=3. Only the two sign identities are tested.
            for k in (8,9):
                artificial[check((a,p),(b,p[::-1]),k,"4","4")]+=1
    assert len(artificial)==4
    for name,e,pair,*_ in cases():
        if name=="1L":
            continue
        for a,b in product((pair,pair[::-1]),repeat=2):
            result = check(a[1],b[0],8,"3"+digits(a[0],30),"3"+digits(b[1],30))
            assert result==(-e,-e)
            actual[result]+=1
    for label,tests in (("synthetic",artificial),("large gaps",actual)):
        print(label,sum(tests.values()),sorted(tests.items()))


if __name__=="__main__":
    main()
