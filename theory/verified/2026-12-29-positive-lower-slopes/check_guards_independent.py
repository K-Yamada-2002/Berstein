#!/usr/bin/env python3
"""Independent exact bridge/fan and unrestricted pressure audit.

No import from the owner's code.  Multiplication of integer Mobius matrices
instead of the source's recursive fractional spans.  The upper pressure
calculation uses an independently chosen 256-bin partition.
"""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
import json

SCALE = 10**12
I=(1,0,0,1)
BAN=("14","41","24","42","343","31313")
PAD="2"*60

def mul(M,N):
    a,b,c,d=M; e,f,g,h=N
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h

@lru_cache(None)
def mat(w):
    M=I
    for d in map(int,w):
        M=mul(M,(0,1,1,d))
    return M

def f(M,x):
    a,b,c,d=M
    return (a*x+b)/(c*x+d)

@lru_cache(None)
def span(w,alphabet):
    # Independent invariant hull.  For ternary use a slightly sharper
    # rational approximation than the owner.  Both contain the actual set.
    J=(F(2637,10000),F(3957,5000)) if alphabet==3 else (F(1,5),F(5,6))
    a,b=(f(mat(w),x) for x in J)
    return min(a,b),max(a,b)

def safety(w,alphabet,known=False):
    upper=2+2*span("",alphabet)[1]
    caps=[]
    for j,d in enumerate(w):
        if d=="3":
            for prev in ("3","4") if known else ("",):
                caps.append(3+span(w[:j][::-1]+prev,alphabet)[1]+span(w[j+1:]+PAD,alphabet)[1])
    return max([upper]+caps)

def allowed(w,alphabet):
    return alphabet==3 or not any(p in w for p in BAN)

def root_upper(x,a,b):
    # ceil SCALE*x^(a/b), via integer exponent comparison.
    target=SCALE**b*x.numerator**a
    denom=x.denominator**a
    lo,hi=0,SCALE
    assert hi**b*denom>=target
    while hi-lo>1:
        m=(lo+hi)//2
        if m**b*denom>=target:
            hi=m
        else:
            lo=m
    assert lo**b*denom<target<=hi**b*denom
    return hi

def check_fan(ws,alphabet):
    up=0
    for w in ws:
        # Denominator multiplier for appending w to any nonempty old
        # prefix is the bottom row applied to previous ratio in
        # [1/(alphabet+1),1]. The continuant recurrence is equivalent
        # to the product of reversed digit matrices.
        M=mat(w)
        a=F(1,alphabet+1)
        multiplier=M[1]*a+M[3]  # top right of M? see identity below
        # Derive independently: for row vector (a,1) multiplied by
        # M, last coordinate = a*M.b + M.d. This is the updated Q.
        r,s=a,F(1)
        for d in map(int,w):
            r,s=s,r+d*s
        assert multiplier==s
        up+=root_upper(1/multiplier,8,25)
    assert up<SCALE
    return up

def check(alphabet):
    J=span("",alphabet)
    digits="123" if alphabet==3 else "1234"
    for d in digits:
        a,b=span(d,alphabet)
        assert J[0]<=a<=b<=J[1]
    for a,b in zip(digits,digits[1:]):
        assert span(a,alphabet)[0]>span(b,alphabet)[1]
    threshold=F("4.082" if alphabet==3 else "4.49")
    direct=[("13","")] + ([] if alphabet==3 else [("14",""),("24","3")])
    # Strict witnesses for each adjacent-digit side outside the forced
    # prefix set. Classify by ordered closed hulls rather than assuming
    # the inequality orientation in advance.
    special=[("12","1133",("113",)),("12","23111",("231",))]
    if alphabet==3:
        special += [("23","2133",("213",)),("23","331",("331",))]
        fans=[("113","231"),("213","331")]
    else:
        special += [("23","21312",("2131",)),("23","331",("33","34")),("34","31312",("31312",))]
        fans=[("113","231"),("2131","33"),("2131","34"),("2131","331312","344"),("31312","4")]
    margins=[]
    slacks=[]
    for pair,w in direct:
        l,h=span(w+PAD,alphabet)
        high=span(pair[0],alphabet); low=span(pair[1],alphabet)
        gaps=(high[0]-h,l-low[1])
        assert min(gaps)>F(1,10000)
        margins.extend(gaps)
        slack=threshold-safety(w,alphabet,"4" in pair)
        assert slack>F(9,1000)
        slacks.append(slack)
    comparisons=0
    for pair,w,force in special:
        l,h=span(w+PAD,alphabet)
        other=pair[1] if w[0]==pair[0] else pair[0]
        a,b=span(other,alphabet)
        other_gap=max(l-b,a-h)
        assert other_gap>F(1,10000)
        margins.append(other_gap)
        slack=threshold-safety(w,alphabet,"4" in pair)
        assert slack>F(9,1000)
        slacks.append(slack)
        for tail in product(digits,repeat=len(force[0])-1):
            prefix=w[0]+"".join(tail)
            if prefix in force or not allowed(prefix,alphabet):
                continue
            p,q=span(prefix,alphabet)
            gaps=(p-h,l-q)
            # The bridge must genuinely be between both sides.
            gap=gaps[0] if l>b else gaps[1]
            assert gap>F(1,10000),(alphabet,prefix,w,gap)
            margins.append(gap)
            comparisons+=1
    # Allow arbitrary four-digit exterior on ternary bridge after both
    # 60-digit pads. On either side its effect is <=2^(1-60). Heights
    # of bridge sites change by at most twice this. Shrink tau to
    # 1/20000 to have explicit strict margins in that case as well.
    assert min(margins)-F(1,2**59)>F(1,20000)
    assert min(slacks)-F(1,2**58)>F(8,1000)
    return dict(alphabet=alphabet,comparisons=comparisons,
                margin_floor=int(min(margins)*SCALE),
                slack_floor=int(min(slacks)*SCALE),
                fans={" ".join(w):check_fan(w,alphabet) for w in fans})

def four_exclusions():
    J=span("",4)
    cap=F("4.52173")
    assert 4+span("2",4)[0]+J[0]>cap
    assert 4+span("1",4)[0]+J[0]>cap
    assert 4+2*span("3",4)[0]>cap
    assert 3+2*span("13",4)[0]>cap
    mixed=4+span("3",4)[0]+min(span(w,4)[0] for w in ("3","43","44"))
    assert mixed>F("4.49")
    return str(mixed)

def pressure(bins=256,steps=80):
    # Upper sum of relative ell^(.72) for words satisfying only four
    # forbidden neighbors.  Closed ratio cells; each upper weight
    # and transition-cell set is rounded outward by integers.
    # Use independent enumeration of all bins overlapping the image
    # interval, including point-contact cells.
    trans={}
    for j in range(bins):
        a,b=F(j,bins),F(j+1,bins)
        for d in range(1,5):
            lo,hi=F(1,d+b),F(1,d+a)
            # Find overlapping closed cells by integer rational comparisons.
            cells=[i for i in range(bins) if F(i,bins)<=hi and F(i+1,bins)>=lo]
            assert cells and F(cells[0],bins)<=lo<=hi<=F(cells[-1]+1,bins)
            trans[j,d]=(cells,root_upper(hi,36,25))
    v={d:[SCALE]*bins for d in range(1,5)}
    for _ in range(steps):
        W={d:[0]*bins for d in range(1,5)}
        for prev in range(1,5):
            for j in range(bins):
                for d in range(1,5):
                    if str(prev)+str(d) in BAN[:4]:
                        continue
                    cells,c=trans[j,d]
                    W[prev][j]+=(c*max(v[d][i] for i in cells)+SCALE-1)//SCALE
        v=W
    top=max(max(w) for w in v.values())
    assert top<SCALE
    return dict(bins=bins,steps=steps,upper=top)

if __name__=="__main__":
    print(json.dumps(dict(ranges=[check(3),check(4)],mixed_threshold=four_exclusions(),
                          pressure=pressure(),ternary_to_four_margin="tau=1/20000, slack>8/1000 after both pads"),indent=2))
