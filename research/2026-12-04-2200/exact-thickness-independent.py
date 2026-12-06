"""Independent full-context check. No DFA construction or greedy replay."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
J=(F(1,4),F(4,5))
C3=(F(9,31),F(19,62),F(5,14))
C2=(F(5,14),F(4,9),F(5,9))
def exterior(triple):
 l,a,b=triple
 return (a-l)/(b-a)*(1+b)/(1+l)
assert exterior(C3)==F(589,1760)
assert exterior(C2)==F(154,171)
# Correct ordering of cylinders is independent of a finite prefix or its parity.
base={d:(1/(d+J[1]),1/(d+J[0]))for d in (1,2,3)}
assert all(base[d][1]<base[d-1][0] for d in (2,3))
def run(B,A,mode):
 m=max(map(len,B)); D=6
 def legal(w):return not any(b in w for b in B)
 active=[''.join(w) for r in range(m+1)for w in product(A,repeat=r) if legal(''.join(w))]
 # Nonempty one-step successor in every legal full context, so every
 # finite word examined below is genuinely extendable to an infinite one.
 assert all(any(legal(w+d)for d in A)for w in active)
 candidates=[''.join(p)for p in product(A,repeat=D)]
 order=lambda w:tuple(int(d)*(1 if i%2==0 else -1)for i,d in enumerate(w))
 candidates.sort(key=order)
 bad=[]; both=Counter(); pos=0
 for s in active:
  W=[]
  for rev in (False,True):
   word=next(c for c in (reversed(candidates) if rev else candidates) if legal(s+c))
   one=[]
   for i,d in enumerate(word):
    p=s+word[:i]
    choice=[e for e in A if legal(p+e)]
    if d=='3' and set(choice)&set('12') and not legal(p+'31'):
     one.append((i+1,exterior(C3),'thin3'))
    if mode=='mixed' and d=='2' and '1' in choice and '3' not in choice:
     one.append((i+1,exterior(C2),'thin2'))
   W.append(one)
  if not any(W):
   bad.append(s)
  else:
   g=min([x for z in W for x in z],key=lambda x:x[1])
   pos=max(pos,g[0])
   both[g[2]]+=1
 U=None if bad else str(max((exterior(C3) if u=='thin3' else exterior(C2))for u in both))
 return dict(bans=B,alphabet=A,context_length=m,contexts=len(active),both_endpoints_examined=len(active)*2,
             labels=dict(both),bad=len(bad),counterexamples=bad[:8],horizon=D,maximum_witness_position=pos,
             upper=U)
cases=[('131',),('131','12121'),('131','21212'),('131','313'),('131','323'),
 ('131','333'),('131','12121','21212')]
res=[run(B,'123','thin3')for B in cases]
res+=[run(B,A,'mixed')for B,A in [(('13','31'),'123'),(('13','31','33'),'123'),(('12121',),'12')]]
assert all(r['upper']=='589/1760' for r in res[:len(cases)])
print(json.dumps(res,indent=2))
