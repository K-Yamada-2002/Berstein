"""Classify marked heights with at least one additional 3 within radius r,
all outside digits binary; no other height constraints imposed."""
from binary_gap import *
from bisect import bisect_left,bisect_right
def all_arms(r,d,binary):
 A=[]
 for u in product('123',repeat=r):
  if ('3'not in u)!=binary:continue
  A.extend(cylinders(''.join(u),d))
 return sorted(A)
def run(t,r,d):
 t=t-Q3(F(3));lower=upper=None; k=0
 B0=all_arms(r,d,True);B1=all_arms(r,d,False)
 for A,B in [(B1,sorted(B0+B1)),(B0,B1)]:
  lows=[a for a,b,w in B];highs=[b for a,b,w in B];assert highs==sorted(highs)
  for a,b,u in A:
   i=bisect_left(highs,t-b);j=bisect_right(lows,t-a)
   if i<j:k+=j-i
   if i>0:
    l=b+B[i-1][1]
    if lower is None or l>lower[0]:lower=(l,u,B[i-1][2])
   if j<len(B):
    h=a+B[j][0]
    if upper is None or h<upper[0]:upper=(h,u,B[j][2])
 print(d,k,len(B0),len(B1),file=sys.stderr)
 if not k:
  return dict(depth=d,radius=r,target=(t+Q3(F(3))).exact(),binary_arms=len(B0),nonbinary_arms=len(B1),left={"height":(lower[0]+Q3(F(3))).exact(),"decimal":(lower[0]+Q3(F(3))).dec(),"prefixes":lower[1:]},right={"height":(upper[0]+Q3(F(3))).exact(),"decimal":(upper[0]+Q3(F(3))).dec(),"prefixes":upper[1:]})
if __name__=='__main__':
 t=Q3(F(sys.argv[1]));r=int(sys.argv[2])
 for d in range(int(sys.argv[3])+1):
  h=run(t,r,d)
  if h:print(json.dumps(h,indent=2));break
