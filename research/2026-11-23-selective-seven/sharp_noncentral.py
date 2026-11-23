"""Exact all-position upper bound using a feasibility DP across a finite core.

No enumeration of 3**radius tails: at a tested 3 fix the six neighbors on
one side, then take each conditional tail's parity-greedy exact upper
bracket. Retained prefixes may begin in a fixed core with defects.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from sys import flags
assert not flags.optimize
F=("31313","13131","31213","1212131","1312121")
A="123"
assert all(w[::-1] in F and w[0]!="2" and "22" not in w for w in F)
MEM=max(map(len,F))-1
R=25
N=59
def height_upper(w):
    def v(t):
        for x in reversed(w): t=1/(int(x)+t)
        return t
    return max(v(Q(0)),v(Q(1)))
def evaluate(fixed,j):
    if fixed.get(j,"3")!="3": return Q(4),None
    def arm(d):
        horizon=(max(fixed) if d==1 else min(fixed)) if fixed else j
        def domain(i): return fixed.get(i,A)
        def legal(i,h,x):
            return all(len(h)+1<len(w) or (bool(fixed) and i*(i-(len(w)-1)*d)<=0) or not (h+x).endswith(w) for w in F)
        @lru_cache(None)
        def viable(i,h):
            if (i-horizon)*d>0:return True # indefinitely extend by 2
            return any(legal(i,h,x) and viable(i+d,(h+x)[-MEM:]) for x in domain(i))
        def start(preset, h):
            i=j+d
            for x in preset:
                if x not in domain(i) or not legal(i,h,x):return None
                h=(h+x)[-MEM:];i+=d
            return (i,h) if viable(i,h) else None
        def complete(preset,h):
            result=start(preset,h)
            if result is None:return None
            i,h=result
            out=preset
            while len(out)<N:
                q=domain(i)
                if len(out)%2: q=q[::-1]  # maximum uses least digit first, then greatest
                for x in q:
                    if legal(i,h,x) and viable(i+d,(h+x)[-MEM:]):
                        out+=x;h=(h+x)[-MEM:];i+=d;break
                else:raise AssertionError("greedy missing extension")
            return height_upper(out),out
        return complete
    left,right=arm(-1),arm(1)
    best=(Q(4),None)
    for v in product(A,repeat=MEM):
        w="".join(v)
        l=left(w,"3")
        if l is None:continue
        r=right("",(w[::-1]+"3")[-MEM:])
        if r is None:continue
        u=3+l[0]+r[0]
        if u>best[0]:best=(u,(j,l[1],r[1]))
    return best
def inward(o,c,t):
    return {i-len(o):s for i,s in enumerate(o[::-1]+c+t)}
def upperstr(q,den):
    s=-(-q.numerator*den//q.denominator)
    return f"{s//den}.{s%den:0{len(str(den))-1}d}"
def main():
    bulk, witness=evaluate({},0)
    fib=[0,1]
    while len(fib)<=R+1:fib.append(sum(fib[-2:]))
    far=bulk+Q(2,fib[R+1]**2)
    print("bulk",upperstr(bulk,10**15),witness,flush=True)
    print("far",R,upperstr(far,10**15),flush=True)
    fixed=inward("1211","3","1311")
    u,v=max((evaluate(fixed,j) for j in range(-R,R+1) if j),key=lambda t:t[0])
    print("near",upperstr(u,10**15),v,flush=True)
    U=max(far,u)
    print("all",upperstr(U,10**15),flush=True)
    assert U<Q(450527928,100000000), "target 4.50527928 not established"
if __name__=="__main__":main()
