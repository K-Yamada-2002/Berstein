"""Verify finite rollback certificates without the search or lattice evaluator."""
from verify_cert import *
from collections import Counter,deque

def leaves(D):
 def walk(l,r,a,b,t,anc):
  op,*p=t
  if op=='leaf':yield (l,r,a,b,anc)
  elif op=='split':
   m,L,R=p;c=Q(m,D['scale'])
   assert a<c<b
   yield from walk(l,r,a,c,L,anc);yield from walk(l,r,c,b,R,anc)
  elif op=='move':
   u,v,T=p
   yield from walk(u,v,a,b,T,anc+[(l,r)])
  else:raise ValueError(op)
 return list(walk(*D['root'],*map(Q,D['band']),D['tree'],[]))

@cache
def hull(l,r):
 A,B=bound(l,0),bound(r,0)
 C,D=bound(l,1),bound(r,1)
 return (3+A[0]+B[0],3+A[1]+B[1],3+C[0]+D[0],3+C[1]+D[1])

def verifier(w,z,lo,hi,seq,depth,total,trim,S,stats,full=True):
 assert lo<hi
 if depth==0:
  assert not seq
  stats['leaves']+=1
  return hi-lo
 balls=[]
 for a,b,u,v,T in seq:
  stats['rows']+=1
  a,b=Q(a,S),Q(b,S)
  assert lo<=a<b<=hi
  assert u.startswith(w) and v.startswith(z)
  dl,dr=len(u)-len(w),len(v)-len(z)
  assert 1<=dl<=4 and 1<=dr<=4 and dl+dr<=total
  L,A,B,R=hull(u,v)
  assert ((64-trim)*A+trim*R)/64<=a
  assert b<=(trim*L+(64-trim)*B)/64
  verifier(u,v,a,b,T,depth-1,total,trim,S,stats)
  balls.append((a,b))
 top=lo;span=Q(0)
 for a,b in sorted(balls):
  if full:assert a<=top
  span+=max(Q(0),b-max(a,top))
  top=max(top,b)
 if full:assert top==hi
 return span

def gap_check(l,r,a,b):
 todo=deque([(l,r,0)])
 k=0
 while todo:
  w,z,i=todo.popleft()
  k+=1
  assert k<30000
  A,_,_,B=hull(w,z)
  if B<a or b<A:continue
  j=i%2
  ds=[d for d in '123' if legal((z if j else w)+d)]
  assert ds
  for d in ds:todo.append((w,z+d,i+1) if j else (w+d,z,i+1))
 return k

def main():
 assert __debug__
 D=json.loads(Path(sys.argv[1]).read_text())
 V=leaves(D);S=D['scale'];stats=Counter()
 mode=sys.argv[2]
 X=json.loads(Path(sys.argv[3]).read_text())
 if mode=='gap':
  for ix,l,r,a,b,old in X:
   w,z,A,B,anc=V[ix]
   assert (w,z)==(l,r) and A<=Q(a,S)<Q(b,S)<=B
   print(ix,gap_check(l,r,Q(a,S),Q(b,S)))
  return
 if mode=='look':
  assert len(X['leaves'])==len(V)
  width=Q(0);full=0
  for (w,z,a,b,rows),(l,r,A,B,_) in zip(X['leaves'],V):
   assert (w,z,Q(a,S),Q(b,S))==(l,r,A,B)
   n=verifier(w,z,A,B,rows,X['depth'],X['total'],X['trim'],S,stats,False)
   width+=n;full+=(n==B-A)
  assert full==X['complete']
  print('complete',full,'of',len(V),'width fraction',float(width/(W[1]-W[0])),dict(stats))
  return
 gap_records=json.loads(Path(sys.argv[4]).read_text()) if mode=='jump' else None
 success=0;area=Q(0);counts=Counter();seen=set()
 for row in X['regions']:
  if mode=='jump':
   i,j,d,w,z,a,b,T=row
   j0,l0,r0,a0,b0,_=gap_records[i]
   assert (j,a,b)==(j0,a0,b0) and i not in seen and d>=1
   seen.add(i);depth=X['depth']
  else:
   j,d,w,z,a,b,T=row
   if mode=='lift':assert j not in seen
   seen.add(j);depth=X['extra']+d
  l,r,A,B,p=V[j]
  if mode=='jump':assert (l,r)==(l0,r0)
  a,b=Q(a,S),Q(b,S)
  assert A<=a<b<=B
  if mode=='lift':assert (a,b)==(A,B)
  assert (w,z)==(p[-d] if d else (l,r))
  area+=verifier(w,z,a,b,T,depth,X['total'],X['trim'],S,stats)
  success+=1;counts[d]+=1
 print('regions',success,'area',float(area),'rollback',dict(counts),'rows',dict(stats))
if __name__=='__main__':main()
