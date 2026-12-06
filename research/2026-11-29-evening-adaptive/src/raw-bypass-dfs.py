from functools import cache
from fractions import Fraction as Q
from pathlib import Path
import importlib.util,sys,json
p=Path(__file__).with_name('raw-316-cover-dyadic.py')
s=importlib.util.spec_from_file_location('m',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
hi,lo=Q('4.128222908945686')-3,Q('4.128222908932552')-3
child=cache(m.child)
if len(sys.argv)>1 and sys.argv[1].startswith("bans="):
 m.B=set(sys.argv.pop(1)[5:].split(",")); assert all(any(m.good(a+b+j) for j in m.D) for a in m.D for b in m.D)
for root in sys.argv[1:]:
 p,q=root.split('/'); todo=[(p,q,0)]; n=0; unresolved=0
 while todo and n<60000:
  a,b,k=todo.pop();n+=1
  (al,ah,_),(bl,bh,_)=child(a),child(b)
  if ah[1]+bh[1]<=lo or al[0]+bl[0]>=hi:continue
  for tag,A,B in [('lower',al,bl),('upper',ah,bh)]:
   if lo<A[0]+B[0] and A[1]+B[1]<hi:
    print(root,'ATTAINED',a,b,tag,float(3+A[0]+B[0]),'checked',n);break
  else:
   if k>=36:unresolved+=1;continue
   if ah[1]-al[0]>=bh[1]-bl[0]:todo.extend((a+j,b,k+1) for j in m.D if m.good(a+j))
   else:todo.extend((a,b+j,k+1) for j in m.D if m.good(b+j))
   continue
  break
 else:
  print(root,'unresolved',unresolved,len(todo),'visited',n,'excluded',not unresolved and not todo)
