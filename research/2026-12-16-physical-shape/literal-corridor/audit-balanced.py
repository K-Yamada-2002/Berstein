"""Independently verify accepted chart-bounded alternatives."""
from audit_backjump import *

@cache
def den(w):
 def m(s):
  a,b,c,d=1,0,0,1
  for v in s:
   j=int(v);a,b,c,d=b,a+j*b,d,c+j*d
  return a,b,c,d
 _,_,c,d=m(w)
 p,q,r,s=m(suffix(w[-MEM:],len(w)%2==0))
 A,B=sorted((p*x+q)/(r*x+s) for x in J)
 return c*A+d,c*B+d
P=Q(509,500)**155
def keep(l,r):
 a,b=den(l);c,d=den(r)
 return P**-1<=(a/d)**2 and (b/c)**2<=P
def main():
 assert __debug__
 T=json.loads(Path(sys.argv[1]).read_text());D=json.loads(Path(sys.argv[2]).read_text())
 side=Counter()
 def verify(w,z,a,b,U,n):
  if not n:
   assert not U
   return
  top=a
  for p,q,l,r,V in sorted(U):
   assert a<=p<q<=b and p<=top
   assert l.startswith(w) and r.startswith(z)
   dl,dr=len(l)-len(w),len(r)-len(z)
   assert 1<=dl+dr<=4
   if D['mode']=='both': assert dl and dr
   assert keep(l,r)
   L,X,Y,H=hull(l,r)
   assert (63*X+H)/64<=Q(p,10**48) and Q(q,10**48)<=(L+63*Y)/64
   side[(dl,dr)]+=1
   verify(l,r,p,q,V,n-1)
   top=max(top,q)
  assert top==b
 ok=0; nmass=0; covered=set(); seen=set()
 for j,k,w,z,a,b,U in D['tests']:
  assert j not in seen
  seen.add(j)
  l,r,A,B,path=T[j]
  assert (a,b)==(A,B) and [w,z]==path[k-1]
  assert all(keep(u,v) for u,v in path[:k])
  if not U:continue
  # A partial cover is a search artifact, never claimed as success.
  top=a
  for p,q,*_ in sorted(U):
   if p>top:break
   top=max(top,q)
  if top!=b:continue
  verify(w,z,a,b,U,10-k);ok+=1;nmass+=b-a;covered.add(j)
 print(D['mode'],'complete',ok,'of',len(D['tests']),'digit allocation',dict(side))
 if '--full' in sys.argv[3:]:
  allbad={j for j,(w,z,a,b,P) in enumerate(T) if any(not keep(u,v) for u,v in P+[[w,z]])}
  assert allbad=={t[0] for t in D['tests']}
  denom=sum(b-a for _,_,a,b,_ in T)
  base=sum(T[j][3]-T[j][2] for j in allbad)
  left=sorted(allbad-covered)
  print('full chart test',len(allbad),'bad starting paths',len(left),'unresolved',
        'exact uncovered width units',base-nmass,'fraction',float(Q(base-nmass,denom)))
  if len(left)<=30: print('unresolved IDs',left)
  if D['mode']=='unconstrained': assert not left
if __name__=='__main__':main()
