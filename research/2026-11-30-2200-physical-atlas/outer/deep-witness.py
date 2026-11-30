from pathlib import Path
from decimal import Decimal,localcontext
from fractions import Fraction as Q
from functools import cache
import sys,json,heapq
source,tag,depth,T=sys.argv[1:];depth=int(depth);T=Q(T)
# Independent field arithmetic from proof checker, no floating-point selection of final point.
ns={}
code=Path('../gap4080/verify.py').read_text()
exec(code[code.index('@dataclass(frozen=True)'):code.index('W1=witness')],{'dataclass':__import__('dataclasses').dataclass,'Q':Q},ns) if False else None
from dataclasses import dataclass
part=code[code.index('@dataclass(frozen=True)'):code.index('W1=witness')]
exec(part)
def dig(x):
 a=''
 for _ in range(depth):a=str(x%3+1)+a;x//=3
 return a
def vals():
 for l in Path(source).open():
  u,v,lo,hi=map(int,l.split())
  if u>v:continue
  yield (hi if tag=='left' else -lo,u,v)
probe=heapq.nlargest(1200,vals())
best=None
cf=cache(cf)
want=R(T)
for _,u,v in probe:
 p,q=dig(u),dig(v)
 tau=R(Q(3))+cf(p)+cf(q)
 if (tag=='left' and not tau<want) or (tag=='right' and not want<tau):continue
 if best is not None and ((tag=='left' and tau<=best[0])or(tag=='right' and best[0]<=tau)):continue
 w=p[::-1]+'3'+q
 if any((R(Q(3))+cf(w[:j][::-1])+cf(w[j+1:]))>tau for j,d in enumerate(w) if d=='3' and j!=depth):continue
 best=tau,p,q
 with localcontext()as z:
  z.prec=79
  a=Decimal(tau.a.numerator)/Decimal(tau.a.denominator);b=Decimal(tau.b.numerator)/Decimal(tau.b.denominator)
  print(json.dumps(dict(left=p,right=q,approx=str(a+b*Decimal(2).sqrt()),rational=[str(tau.a),str(tau.b)])),flush=True)
