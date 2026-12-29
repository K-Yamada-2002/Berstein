"""Independent exact dyadic verifier of the variable-period separator cells.
No search heuristic accepted: checks every leaf, first improvement and phase."""
import sys
from pathlib import Path
from collections import Counter
from math import isqrt
from functools import lru_cache
U=1<<126
U2=U*U
R=48
K=32
J=(263*U//1000,(792*U+999)//1000)
two=(isqrt(2*U2)-U,isqrt(2*U2)-U+1)
assert (U+two[0])**2<2*U2<(U+two[1])**2
stats=Counter()

def ceilq(n,d):
    assert d>0
    return -((-n)//d)

def image(i,d):
    l,h=i
    return U2//(d*U+h), ceilq(U2,d*U+l)
assert all(J[0]<=image(J,d)[0]<=image(J,d)[1]<=J[1] for d in (1,2,3))
assert image(J,3)[1]<image(J,2)[0] and image(J,2)[1]<image(J,1)[0]

def advance(st,d,t):
    if st is None:return None
    p,z=st
    a=max(J[0],U2//z[1]-d*U)
    b=min(J[1],ceilq(U2,z[0])-d*U,t-d*U-p[0])
    if a>b:return None
    return image(p,d),(a,b)

def walk(s,t,state=None):
    x=(J,J) if state is None else state
    for c in s:
        x=advance(x,int(c),t)
        if x is None:return None
    return x

sys.setrecursionlimit(10000)
# A plain exhaustive finite tree check, no favorable return on budget.
# Return whether any depth-n sequence has a surviving necessary box.
def possible(x,t,n):
    stats["necessary_visits"]+=1
    if x is None:return False
    if n<=0:return True
    for d in (2,1,3):
        if possible(advance(x,d,t),t,n-1):return True
    return False

def preferred(d,small):
    return range(d+1,4) if small else range(1,d)

def check_lex(x,k,small,h,a,p,t):
    # The candidate has an even periodic tail, with at least R periodic
    # digits in its finite checked prefix before the final full period.
    assert len(p)%2==0 and h-len(a)>=R+len(p)
    seq=(a+p*((h-len(a)+len(p)-1)//len(p)))[:h]
    assert int(seq[0])==k
    x=advance(x,k,t)
    for i in range(1,len(seq)):
        if x is None:break
        d=int(seq[i])
        # First differing preferred digit, then every possible continuation
        # for the rest of the generator's greedy horizon (h+32).
        for e in preferred(d,small^(i%2)):
            stats["prefix_comparisons"]+=1
            assert not possible(advance(x,e,t),t,h+32-i-1),(seq[:i],e,h)
        x=advance(x,d,t)
    # Every later first difference occurs in a periodic phase preceded by
    # >=R digits of p; start that R-digit history with unconstrained hulls.
    before=(p*((R+len(p)-1)//len(p)))[-R:]
    x=walk(before,t)
    for i,c in enumerate(p):
        if x is None:break
        d=int(c)
        for e in preferred(d,small^((len(a)+i)%2)):
            stats["phase_comparisons"]+=1
            assert not possible(advance(x,e,t),t,K),(p,i,e)
        x=advance(x,d,t)

def outward(s,x):
    for c in s:
        x=image(x,int(c))
    return x

def maxheight(w,left,right):
    hi=[]
    for c in reversed(w):
        hi.append(right[1])
        right=image(right,int(c))
    ans=2*U+2*J[1]
    for c,r in zip(w,reversed(hi)):
        d=int(c)
        if d==3:ans=max(ans,d*U+left[1]+r)
        left=image(left,d)
    return ans

def check_guard(a,p,e,back,l):
    r=p*((R+len(p)-1)//len(p))
    x=outward(r,J);y=outward(r[::-1],J)
    cert=(maxheight(a+r,back,y),maxheight(p,x,y),maxheight(r+e,x,two))
    assert max(cert)<l,(cert,l,a,p,e)
    stats["strict_guards"]+=3

def parse(lines):
    rows=iter(lines)
    while True:
        s=next(rows,None)
        if s is None:break
        tag,*z=s.split();assert tag=="CELL"
        a,b,d,mp,ms,mc=map(int,z);assert a<b and d in (1,2)
        lower=a*U//10**12
        upper=ceilq((10**6*b+2)*U,10**18)
        local=Counter()
        def context(s):
            cmd=next(rows).split()
            state=walk(s,upper)
            if cmd[0]=="S":
                assert len(cmd)==1
                for x in '321':context(x+s)
            elif cmd[0]=="N":
                _,k,H=cmd;k,H=int(k),int(H)
                if k==0:assert state is None
                else:
                    assert state is not None and k in (d,d+1)
                    assert not possible(advance(state,k,upper),upper,max(0,H-1))
                local["N"]+=1
            elif cmd[0]=="Y":
                _,k,H,w,p,e=cmd;k,H=int(k),int(H)
                w='' if w=='-' else w
                e='' if e=='-' else e
                assert k in (d,d+1) and state is not None
                check_lex(state,k,k==d,H,w,p,upper)
                check_guard(w,p,e,state[0],lower)
                local["Y"]+=1
                local["maxperiod"]=max(local["maxperiod"],len(p))
                local["maxstem"]=max(local["maxstem"],len(w))
                local["maxcontext"]=max(local["maxcontext"],len(s))
            else:raise AssertionError(cmd)
        context('')
        assert local["maxperiod"]<=mp and local["maxstem"]<=ms and local["maxcontext"]<=mc
        print(a,b,d,sorted(local.items()),flush=True)
        stats["cells"]+=1
    print(sorted(stats.items()))
if __name__=="__main__":
    assert __debug__
    parse(Path(sys.argv[1]).read_text().splitlines())
