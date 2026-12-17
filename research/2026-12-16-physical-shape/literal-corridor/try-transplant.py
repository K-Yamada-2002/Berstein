"""Try an actual prefix transplant after the necessary-condition screen."""
from reuse_tree import *
from verify_cert import bound,legal
from fractions import Fraction as Q
from collections import defaultdict,Counter
from functools import lru_cache
from pathlib import Path
import sys
from importlib.machinery import SourceFileLoader
keep=SourceFileLoader("auditbal",str(Path(__file__).with_name("audit-balanced.py"))).load_module().keep

@lru_cache(100000)
def orientation(w,z):
 A=denom(make(w,72));B=denom(make(z,72))
 assert A[1]<B[0] or B[1]<A[0]
 return A[0]>B[1]

def transpose_pair(P,flip):
 return tuple(reversed(P)) if flip else tuple(P)

def check(w,z,a,b,chain):
 moves=[]
 for u,v in chain:
  if not legal(u) or not legal(v):break
  if "--balanced" in sys.argv and not keep(u,v):break
  L=3+bound(u,0)[0]+bound(v,0)[0]
  A=3+bound(u,0)[1]+bound(v,0)[1]
  B=3+bound(u,1)[0]+bound(v,1)[0]
  R=3+bound(u,1)[1]+bound(v,1)[1]
  if (63*A+R)/64>Q(a,S) or Q(b,S)>(L+63*B)/64:break
  moves.append([u,v])
 return moves

def main():
 P=json.loads(Path(sys.argv[1]).read_text());B=defaultdict(list)
 for j,(l,r,a,b,anc) in enumerate(P):
  for k,(w,z) in enumerate(anc):
   g,x,y=chart(w,z,a,b)
   B[g].append((j,k,x,y))
 out=[]; trials=0; bins=0
 loose='--all' in sys.argv
 for i,(l,r,a,b,anc) in enumerate(P):
  g,x,y=chart(l,r,a,b)
  bins+=bool(B[g])
  best=None
  for j,k,L,R in B[g]:
   if not loose and not (L[1]<=x[0] and y[1]<=R[0]):continue
   trials+=1
   l0,r0,c,d,path=P[j];w,z=path[k]
   source=[tuple(p) for p in path[k+1:]]+[(l0,r0)]
   flip=orientation(w,z)!=orientation(l,r)
   suffix=[transpose_pair((u[len(w):],v[len(z):]),flip) for u,v in source]
   moves=check(l,r,a,b,[(l+u,r+v) for u,v in suffix])
   rec=dict(target=i,source=j,ancestor=k,flip=flip,replayed=len(moves),
              tested=len(source),moves=moves,target_pair=[l,r],band=[dec(a),dec(b)])
   if best is None or rec['replayed']>best['replayed']:best=rec
  if best is not None:out.append(best)
 Path(sys.argv[2]).write_text(json.dumps(out,indent=2)+'\n')
 print('bin-matched targets',bins,'trials',trials,'positive',sum(p['replayed']>0 for p in out),'hop histogram',dict(Counter(p['replayed'] for p in out)))
if __name__=='__main__':main()
