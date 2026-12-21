"""Check whether immediate both-sided choices fail even with outer hulls."""
from audit_backjump import *
from importlib.machinery import SourceFileLoader
A=SourceFileLoader("auditbal",str(Path(__file__).with_name("audit-balanced.py"))).load_module()
from itertools import product

def choices(w,n):
 T={w};out=set()
 for _ in range(n):
  T={v+d for v in T for d in '123' if legal(v+d)}
  out.update(T)
 return sorted(out)

def possible(w,z):
 a,b=A.den(w);c,d=A.den(z)
 return (b/c)**2>=1/A.P and (a/d)**2<=A.P

def main():
 D=json.loads(Path(sys.argv[1]).read_text())
 for j,k,w,z,a,b,U in D['tests']:
  if k!=9:continue
  lo,hi=Q(a,10**48),Q(b,10**48)
  top=lo
  for p,q,*_ in sorted(U):
   if Q(p,10**48)>top:break
   top=max(top,Q(q,10**48))
  if top==hi:continue
  balls=[];ct=0
  for u,v in product(choices(w,3),choices(z,3)):
   if len(u)+len(v)>len(w)+len(z)+4 or not possible(u,v):continue
   L,_,_,H=hull(u,v)
   if H<lo or hi<L:continue
   balls.append((max(lo,L),min(hi,H)));ct+=1
  top=lo;miss=[]
  for L,H in sorted(balls):
   if L>top:miss.append((top,L))
   top=max(H,top)
  if top<hi:miss.append((top,hi))
  print(j,'outer donors',ct,'miss pieces',len(miss),'uncovered fraction',float(sum(q-p for p,q in miss)/(hi-lo)))
if __name__=='__main__':main()
