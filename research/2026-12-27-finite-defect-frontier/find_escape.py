"""Find an explicit radius-r ternary defect with binary tails and exact
max near target. Search exact rational cylinder hulls (short_marker)
and exact padded quadratic witness enclosures.
"""
from short_marker import *
from time import monotonic
def const2(word):
 N=10**40;s=isqrt(2*N*N)
 a,b=F(s,N)-1,F(s+1,N)-1
 for x in word[::-1]:a,b=1/(int(x)+b),1/(int(x)+a)
 return a,b
def find(r,ta,tb,dep):
 A=arm(r);B=sorted(arm(r)); lows=[z[0][0]for z in B]; highs=[z[0][1]for z in B]
 queue=[];checked=0
 for (lo,hi),u in A:
  for k in range(bisect_left(highs,ta-3-hi),bisect_right(lows,tb-3-lo)):
   v=B[k][1]
   if '3'not in u+v:continue
   queue.append((u,v,(lo,hi),B[k][0]))
 while queue:
  u,v,L,R=queue.pop();checked+=1
  h,H=3+L[0]+R[0],3+L[1]+R[1]
  if H<ta or h>tb:continue
  w=u[::-1]+'3'+v
  G=[(3+interval(w[:i][::-1])[0]+interval(w[i+1:])[0],3+interval(w[:i][::-1])[1]+interval(w[i+1:])[1])for i,z in enumerate(w)if z=='3'and i!=len(u)]
  if any(x[0]>tb for x in G):continue
  # need padded center strictly within window and every other 3 below it.
  a,b=const2(u);c,d=const2(v);l,H=3+a+c,3+b+d
  if l>ta and H<tb and all(3+const2(w[:i][::-1])[1]+const2(w[i+1:])[1]<l for i,z in enumerate(w) if z=='3'and i!=len(u)):
   return dict(radius=r,target=[str(ta),str(tb)],left=u,right=v,center=len(u),word=w,tail='2',central=[str(l),str(H)],checked=checked)
  if len(u)>=r+dep and len(v)>=r+dep:continue
  if len(u)>=r+dep:choice=1
  elif len(v)>=r+dep:choice=0
  else:choice=L[1]-L[0]<R[1]-R[0]
  for x in '12':
   if choice==0:queue.append((u+x,v,interval(u+x),R))
   else:queue.append((u,v+x,L,interval(v+x)))
  if checked>200000:break
 return dict(radius=r,target=[str(ta),str(tb)],checked=checked,failed=True)
if __name__=='__main__':
 t,e=F(sys.argv[1]),F(sys.argv[2])
 for r in range(5,int(sys.argv[3])+1): print(json.dumps(find(r,t-e,t+e,18)),flush=True)
