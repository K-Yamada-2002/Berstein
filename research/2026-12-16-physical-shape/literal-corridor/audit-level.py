"""Independent audit of copied prefixes and of the ten-round partial forest."""
from audit_backjump import *

def audit_transplants(flat,out):
 T=json.loads(Path(flat).read_text());X=json.loads(Path(out).read_text());n=0
 for row in X:
  i=row['target'];w,z,a,b,P=T[i]
  assert row['target_pair']==[w,z]
  assert tuple(map(Q,row['band']))==(Q(a,10**48),Q(b,10**48))
  assert row['replayed']==len(row['moves'])
  for l,r in row['moves']:
   L,A,B,H=hull(l,r)
   assert l.startswith(w) and r.startswith(z)
   assert 0<len(l)+len(r)-len(w)-len(z)
   assert len(l)+len(r)-len(w)-len(z)<=4
   assert (63*A+H)/64<=Q(a,10**48)<=Q(b,10**48)<=(L+63*B)/64
   w,z=l,r
  n+=row['replayed']>0
 print('validated physical transplants',n)

def audit_level(flat,out):
 T=json.loads(Path(flat).read_text());X=json.loads(Path(out).read_text())
 counts=Counter();covered=set(); mass=0
 S=10**48
 for j,d,w,z,a,b,R in X['regions']:
  l,r,A,B,P=T[j]
  assert j not in covered and len(P)==9
  assert (a,b)==(A,B) and (w,z)==(tuple(P[-d]) if d else (l,r))
  verifier(w,z,Q(a,S),Q(b,S),R,d+X['extra'],X['total'],X['trim'],S,counts)
  covered.add(j);mass+=b-a
 assert set(X['missing'])==set(range(len(T)))-covered
 print('10-round regions',len(covered),'unresolved',len(X['missing']),
       'target coverage fraction',float(Q(mass,sum(b-a for _,_,a,b,_ in T))),dict(counts))
if __name__=='__main__':
 assert __debug__
 (audit_transplants if sys.argv[1]=='transplant' else audit_level)(*sys.argv[2:])
