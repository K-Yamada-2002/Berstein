"""All-position supremum for a fixed outward marked root by regular-language extrema.

This reads only finite forbidden words and the fixed root, never a coverage mask.
"""
from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from math import isqrt
import json,sys,os
B=tuple(sys.argv[1].split(','))
ROOTS=[r.split('/') for r in sys.argv[2:]]
P=sorted({w[:i] for w in B for i in range(len(w))})
J=(Q(1,4),Q(4,5)); A='123'
def good(w):return all(s not in w for s in B)
def suffix(w):return max((p for p in P if w.endswith(p)),key=len)
def target(s,d):
    return suffix(s+d) if good(s+d) else None
live={s for s in P if good(s)}
while True:
    r={s for s in live if any(target(s,d) in live for d in A)}
    if r==live:break
    live=r
def step(s,d):
    t=target(s,d)
    return t if t in live else None
def norm(w,v):
    for n in range(1,len(v)+1):
        if len(v)%n==0 and v[:n]*(len(v)//n)==v:
            v=v[:n];break
    while w and w[-1]==v[-1]:
        w,v=w[:-1],v[-1]+v[:-1]
    return w,v
def lex(graph,starts,maximize=True):
    seen={};out=''; starts=frozenset(starts)
    while (starts,maximize) not in seen:
        seen[starts,maximize]=len(out)
        for a in (A if maximize else A[::-1]):
            dest=frozenset(t for s in starts for t in graph.get((s,a),()))
            if dest: break
        else:raise RuntimeError("dead trace")
        out+=a; starts=dest; maximize=not maximize
    n=seen[starts,maximize]
    return norm(out[:n],out[n:])

FWD={(s,d):{n} for s in live for d in A if (n:=step(s,d)) is not None}
@cache
def tail(s,maximize=True):return lex(FWD,{s},maximize)
def prepend(w,s):
    a,b=tail(s,len(w)%2==0)
    return norm(w+a,b)
def cutmodel(q,p):
    # s_q is the state after the fixed outward arm q. The forward
    # readable prefixes u can have any finite length; the competing
    # 3 lies immediately after u, and its outgoing state controls its other arm.
    s=suffix(q);t=suffix(p)
    assert good(q) and good(p) and s in live and t in live
    Qs=[s]; seen={s}
    back=defaultdict(set); candidates=defaultdict(set)
    for a in Qs:
        for d in A:
            b=step(a,d)
            if b is not None:
                if b not in seen:seen.add(b);Qs.append(b)
                back[(("rev",b),d)].add(("rev",a))
                if d=='3':candidates[b].add(("rev",a))
    for (a,d),bs in FWD.items():back[(("out",a),d)]|={("out",b) for b in bs}
    w=q[::-1]+'3'+p
    for i,d in enumerate(w):
        f=("rev",s) if i==0 else ("word",i)
        g=("out",t) if i+1==len(w) else ("word",i+1)
        back[(f,d)].add(g)
    out=[]
    verifier=bool(os.environ.get("GUARD_BELLMAN"))
    if verifier:
        certForward=verify_bounds(FWD)
        certBack=verify_bounds(back)
    for z,a in sorted(candidates.items()):
        x,y=lex(back,a),tail(z)
        if verifier:
            # Pointwise invariant check for every reverse start state.
            assert all(less_eq(certBack[j][1],x) for j in a)
            assert less_eq(certForward[z][1],y)
        out.append((q+"+@"+z,x,y))
    for i,d in enumerate(q):
        if d=='3':
            left=w=q[:i][::-1]+'3'+p
            right=q[i+1:]
            x,y=prepend(left,t),prepend(right,s)
            if verifier:
                for body,key,z in ((left,t,x),(right,s,y)):
                    a,b=certForward[key][int(len(body)%2==0)]
                    assert less_eq(norm(body+a,b),z)
            out.append((q+":"+str(i+1),x,y))
    return out

def mat(w):
    a,b,c,d=1,0,0,1
    for j in map(int,w):a,b,c,d=b,a+j*b,d,c+j*d
    return a,b,c,d
@cache
def expression(t):
    a,b,c,d=mat(t[1]);D=(a+d)**2-4*(a*d-b*c);s=1
    from sympy import factorint
    sf=1
    for p,k in factorint(D).items():sf*=p**(k%2);s*=p**(k//2)
    D=sf
    x,y=Q(a-d,2*c),Q(s,2*c)
    a,b,c,d=mat(t[0]);V,W=c*x+d,c*y;X,Y=a*x+b,a*y
    return (X*V-Y*W*D)/(V*V-W*W*D),(Y*V-X*W)/(V*V-W*W*D),D
@cache
def boxed(t):
    a,b=J
    for d in reversed((t[0]+t[1]*120)[:100]):
        a,b=1/(int(d)+b),1/(int(d)+a)
    return a,b
def add_expression(l,r):
    a,b,c=expression(l);d,e,f=expression(r)
    return (str(a+d+3),tuple(sorted((i,str((b if i==c else 0)+(e if i==f else 0))) for i in {c,f})))
def prefix(d, label):
    x,y=label
    return norm(d+x,y)

def less_eq(x,y):
    if x==y:return True
    a,b=boxed(x);c,d=boxed(y)
    if b<=c:return True
    if d<a:return False
    return expression(x)==expression(y)

def verify_bounds(graph):
    keys={s for s,_ in graph}
    assert all(t in keys for z in graph.values() for t in z)
    values={s:(lex(graph,{s},False),lex(graph,{s},True)) for s in keys}
    # The lex algorithm above is only to propose the bounds. This
    # verifier treats its output as untrusted: endpoint inclusions on
    # every transition imply a closed interval invariant by monotonicity
    # of the digit map and shrinking of finite cylinders.
    for s,(l,h) in values.items():
        assert less_eq(l,h)
        assert Q(1,4)<=boxed(l)[0] and boxed(h)[1]<=Q(4,5)
    for (s,d),targets in graph.items():
        for t in targets:
            lo,hi=values[t]
            assert less_eq(values[s][0],prefix(d,hi))
            assert less_eq(prefix(d,lo),values[s][1])
    return values

def summarize(p,q):
    raw=cutmodel(p,q)+cutmodel(q,p)
    entries=[]
    for family,x,y in raw:
        a,b=boxed(x);c,d=boxed(y)
        entries.append((3+a+c,3+b+d,family,x,y))
    A=max(a for a,_,*z in entries)
    W=[(b,f,x,y,add_expression(x,y)) for a,b,f,x,y in entries if b>=A]
    assert len({z[-1] for z in W})==1, (p,q,[(f,x,y,z) for b,f,x,y,z in W])
    return {"root":[p,q],"candidates":len(entries),"maxima":[[f,x,y]for _,f,x,y,z in W],
        "display":float(A),"lower":str(A),"upper":str(max(b for b,*_ in W)),
        "radicals":W[0][-1]}
for p,q in ROOTS:print(json.dumps(summarize(p,q)),flush=True)

