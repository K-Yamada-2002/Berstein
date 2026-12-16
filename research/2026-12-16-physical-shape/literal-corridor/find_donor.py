from corridor import *

def witness_cover(xs,lo,hi,eps):
 z=sorted((u-eps,l+eps,a,b,which) for x,y,p,q,a,b in xs for l,u,which in
  ((x,y,0),(p,q,1)) if u-eps<=hi and l+eps>=lo and u-eps<=l+eps)
 out=[]; k=0; current=lo
 while current<hi:
  best=None
  while k<len(z) and z[k][0]<=current:
   if z[k][1]>current and (best is None or z[k][1]>best[1]):best=z[k]
   k+=1
  if best is None:return current,out
  out.append(best);current=best[1]
 return current,out

