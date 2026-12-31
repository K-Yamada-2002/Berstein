"""Find short all-2 padded rational heights by cancellation of sqrt(2) coefficients."""
from fractions import Fraction as F
from collections import defaultdict
import json,sys
B=('131','2132','2312','2313','3132')
N=int(sys.argv[1]);lo,hi=map(F,sys.argv[2:4])
nodes=0;kept=0;maps={};hits=0
def legal(w):return not any(w.endswith(b)for b in B)
def visit(w,M):
 global nodes,kept,hits
 a,b,c,d=M;nodes+=1
 if len(w)>=2 and w[-1]!='2' and all(legal(w+'2'*i)for i in range(1,5)):
  norm=(d-c)**2-2*c*c
  assert norm
  sign=a*d-b*c
  rat=F((b-a)*(d-c)-2*a*c,norm)
  recip=norm*sign
  kept+=1
  for ww,rr in maps.get(-recip,()):
   # Matching opposite coefficients exactly; first digits must differ
   # in the lower target range, but full pairs are considered.
   t=3+rat+rr
   if lo<=t<=hi:
    hits+=1
    print(json.dumps(dict(t=str(t),u=w,v=ww,den=t.denominator)),flush=True)
  maps.setdefault(recip,[]).append((w,rat))
 if len(w)==N:return
 for ch in ('12' if len(w)<2 else '123'):
  z=w+ch
  if not legal(z):continue
  k=int(ch);visit(z,(b,a+k*b,d,c+k*d))
visit('',(1,0,0,1))
print(json.dumps(dict(nodes=nodes,kept=kept,hits=hits,keys=len(maps))),file=sys.stderr)
