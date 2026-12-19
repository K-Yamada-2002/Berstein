"""Independent controls for the thickness bound and endpoint-language transfer."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
B=tuple(json.loads((HERE.parent/'2026-12-15-wide-step'/'ridge.json').read_text())['bans'])
assert '131' not in B and len(B)==17 and all('131' in b for b in B)
N=max(map(len,B))-1

def next_digits(s,bans):
    return [i for i in '123' if all(not (s+i).endswith(b) for b in bans)]

def greed(s,bans,small):
    out=[]
    for _ in range(80):
        a=next_digits(s,bans)
        d=(max if small else min)(a)
        out.append(d)
        small=not small
        s=(s+d)[-N:]
    return ''.join(out)

def cf(w,x):
    for d in reversed(w): x=1/(int(d)+x)
    return x

def box(w):
    return sorted(cf(w,x) for x in (Q(1,4),Q(4,5)))

def root(d):
    n=10**70
    a=isqrt(d*n*n)
    return Q(a,n),Q(a+1,n)

def thickness(all3):
    bans=() if all3 else ('131',)
    ml,mh=box(greed('',bans,True)[:48]); Ml,Mh=box(greed('',bans,False)[:48])
    s,S=root(21 if all3 else 10)
    if all3:
        m,M=((s-3)/6,(S-3)/6),((s-3)/2,(S-3)/2)
        limit=(9-S)/5
    else:
        m,M=(-1+2*s/5,-1+2*S/5),((-4+2*s)/3,(-4+2*S)/3)
        limit=(10+s)/16
    assert ml<m[0]<m[1]<mh and Ml<M[0]<M[1]<Mh
    h={3:(m, (1/(3+m[1]),1/(3+m[0]))),2:((1/(2+M[1]),1/(2+M[0])),(1/(2+m[1]),1/(2+m[0]))),1:((1/(1+M[1]),1/(1+M[0])),M)}
    high=[]
    for k,j in ((3,2),(2,1),(3,1)):
        a,b=h[k];d=h[j][0]
        assert d[0]>b[1]
        upper=(b[1]-a[0])*(1+d[1])/((d[0]-b[1])*(1+a[0]))
        if (k,j)==(3,2):
            assert upper-limit<Q(1,10**60)
        else:assert upper<limit
        for e in '123':
            p=min(cf(str(j)+e,m[0]),cf(str(j)+e,M[0]))
            q=max(cf(str(j)+e,m[1]),cf(str(j)+e,M[1]))
            assert p>b[1] and (q-p)/(p-b[1])<limit
            high.append((q-p)/(p-b[1]))
    # Weak independent decimal controls remain strictly above the exact bounds.
    assert max(high)<limit<Q('.884')
    return str(Q(int(limit*10**15)+1,10**15))

def transfer():
    states=['']
    for _ in range(N): states += [w+d for w in states if len(w)==_ for d in next_digits(w,('131',))]
    assert len(states)==len(set(states))
    maxstem=0
    for s in states:
        for small in (False,True):
            u=greed(s,('131',),small)
            for k in range(24):
                v=greed((s+u[:k])[-N:],B,small^(k%2==1))
                if u[k:k+40]==v[:40]:
                    # No later split: the identical tail repeats a 3231 rotation,
                    # and 2 periods after memory flush the full context, phase,
                    # and next 4 digits repeat in both languages.
                    j=k+N+4
                    a=u[j:j+4]
                    assert a in ('3231','2313','3132','1323')
                    assert u[j-4:j+8]==a*3
                    maxstem=max(maxstem,k)
                    break
            else:raise AssertionError((s,small))
    return len(states),2*len(states),maxstem

if __name__=='__main__':
    print(json.dumps(dict(thickness_upper_controls=[thickness(False),thickness(True)],
                          full_suffixes_and_directions=transfer()),sort_keys=True))
