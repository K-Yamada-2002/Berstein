"""Rigorous two-sided bracket for the maximal unmarked height of the original mid grammar."""
from fractions import Fraction as F
from pathlib import Path
import json,subprocess
C=Path(__file__).with_name("guard-background.mjs")
S=("1313","3131","21312","1113121","1213111")
capunit=10**12
def test(k):
    a=F(k,capunit)
    return subprocess.run(["node",str(C),','.join(S),"","","17",f"{a.numerator}/{a.denominator}"],
                          text=True,capture_output=True,timeout=20)
l,h=4350706790000,4350706800000
assert test(l).returncode and test(h).returncode==0
while h-l>1:
    m=(h+l)//2
    if test(m).returncode:l=m
    else:h=m
p,q=next(z.split()[-2:] for z in test(l).stderr.splitlines() if z.startswith('Error: unsafe background'))
cap=F(h,capunit)
P={w[:k] for w in S for k in range(len(w))}
def good(w):return all(w.find(d)<0 for d in S)
def ctx(w):return max((u for u in P if w.endswith(u)),key=len)
def optimal(w):
    r=ctx(w);sign=len(w)%2==0
    at={};out=""
    while (r,sign) not in at:
        at[r,sign]=len(out)
        j=next(a for a in ("123" if sign else "321") if good(r+a))
        r,sign=ctx(r+j),not sign
        out+=j
    k=at[r,sign]
    return w+out[:k],out[k:]
def fold(w):
    a,b=F(1,4),F(4,5)
    for z in reversed(w):a,b=1/(int(z)+b),1/(int(z)+a)
    return a,b
a,b=optimal(p);c,d=optimal(q)
x=(a+b*100)[:80];y=(c+d*100)[:80]
assert good(x[::-1]+"3"+y)
# Local finite test of period wrap and seams is enough for the infinite word.
assert good(a+b*(max(map(len,S))+1))
assert good(c+d*(max(map(len,S))+1))
u=3+fold(x)[0]+fold(y)[0]
v=3+fold(x)[1]+fold(y)[1]
assert F(l,capunit)<u<=v<=cap
print(json.dumps({"possible":[a,b,c,d],"lower":str(F(l,capunit)),"upper":str(cap),
                  "floor":l/capunit,"ceil":h/capunit,"exact":True}))
