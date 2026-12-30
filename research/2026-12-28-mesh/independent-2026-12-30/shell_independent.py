import sys,json
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
from itertools import product
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
import shell as s
# The same job input is audited through direct rational fixed-point identities.
G=1<<200; h=isqrt(5*G*G); a,b=F(h-G,2*G),F(h+1-G,2*G)
assert a*a+a<1<b*b+b
words=s.stems(); grid,config,specs,report=s.prepare(); done=0; min_guard=F(10)
J=(F(5,19),F(19,24)); DEN=2*10**11+1
for part,jobs in zip(s.PARTS,specs):
    lo,hi,B,n0=part
    for n,q,A,Z,budget,mask in jobs:
        q=F(q,s.V)
        def cf(w,x):
            for d in reversed(w):x=1/(int(d)+x)
            return x
        m=cf('1'*n,F(0)); mm=cf('1'*n,F(1)); eta=abs(q-m) if n<38 else max(abs(q-m),abs(q-mm))
        # Use the independent 200-bit root enclosure in both target corners.
        for z,t in product((lo,hi),(a,b)):
            y=(2*t+2*q*t*t-z)/(1+q*t)**2
            assert F(A,s.V)<=y<=F(Z,s.V)
        E=(1+q*b)**2/B+2*eta*max((a-J[1])**2,(b-J[0])**2)
        assert E*DEN<=lo
        lower=3+2*a-(hi+E)*b**(2*n) if n%2==0 or n==38 else 3+2*a
        for w,flag in zip(words,mask):
            if flag!='1':continue
            guard=F(165907,39346)
            for i,d in enumerate(w):
                if d=='3':
                    guard=max(guard,3+max(cf(w[:i][::-1]+'1'*n,x) for x in J)+max(cf(w[i+1:],x) for x in J))
            assert guard<lower
            min_guard=min(min_guard,lower-guard);done+=1
print(json.dumps(dict(windows=sum(map(len,specs)),active_stems_checked=done, min_guard=float(min_guard)),indent=2))
