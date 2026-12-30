from fractions import Fraction as F
from math import gcd
from collections import Counter
from pathlib import Path
import json,time,sys
# Each witness is checked exactly; all float work only chooses a witness or bisection direction.
cases=[('1/2','49/200','4.5509'),('51/100','17/60','4.6561'),('53/100','41/120','4.6365'),('7/10','27/125','4.1917'),('5/7','9/40','4.179'),('143/200','223/1000','4.1828')]
def solve(case,cap=50000):
 d,a,T=map(F,case);assert T<5 and T*d*d<4
 tf=float(T);df=float(d);af=float(a);P=1/(df*df)
 basis=((F(1),F(0),a,F(1)),(F(0),d,1/d,d*a))
 def vec(color,p,q):
  a,b,c,d=basis[color];return a*p+c*q,b*p+d*q
 def corners(q,w):
  A,B=vec(*q);return all(x+y>T*abs((A-B*x)*(A+B*y))for x in w[:2] for y in w[2:])
 def candidates(x,y):
  z=set()
  for i in range(2):
   z.add((i,1,0))
   for r in (x-af,-y-af) if i==0 else (P/x-af,-P/y-af):
    for m in (1,2,3,4,6,9,12,16,24,32,48,64,96,128,192,256,384,512,768,1024):
     rr=F(r).limit_denominator(m);p,q=rr.numerator,rr.denominator;z.add((i,p,q))
  return z
 def score(q,w):
  i,p,r=q
  A,B=(p+af*r,r) if i==0 else (r/df,df*(p+af*r))
  a,b,c,d=w
  return max(tf*abs((A-B*x)*(A+B*y))/(x+y) for x in (a,b) for y in(c,d))
 leaves=[];calls=maxdep=0;stack=[((F(1,4),F(5),F(1,4),F(5)), '')];start=time.monotonic()
 while stack:
  rect,path=stack.pop();calls+=1
  assert calls<cap and len(path)<90,(case,rect,path,calls)
  maxdep=max(maxdep,len(path));a,b,c,d=rect;w=tuple(map(float,rect));x,y=(w[0]+w[1])/2,(w[2]+w[3])/2
  cand=sorted(candidates(x,y),key=lambda q:score(q,w))
  if score(cand[0],w)<1 and corners(cand[0],rect):
   leaves.append((path,*cand[0]));continue
  # Compare children under the current candidate to choose which dimension to split.
  # Tree codes x/X,y/Y encode first/second halves.
  def children(i):
   if i==0:
    m=(a+b)/2;return ((a,m,c,d),(m,b,c,d))
   m=(c+d)/2;return ((a,b,c,m),(a,b,m,d))
  # Split near the endpoint closest to the candidate site if balanced, else larger interval.
  i0=0 if (b-a)>2*(d-c) else 1 if (d-c)>2*(b-a) else None
  if i0 is None:
   # choose based on improvement in max violation at children.
   def s(i):
    return sum(min(score(q,tuple(map(float,r)))for q in cand[:6])for r in children(i))
   i0=0 if s(0)<s(1) else 1
  p0,p1=children(i0);chars='xX' if i0==0 else 'yY';stack.append((p1,path+chars[1]));stack.append((p0,path+chars[0]))
 assert calls==2*len(leaves)-1
 return dict(case=case,nodes=calls,leaves=len(leaves),max_depth=maxdep,unique=len(set(tuple(x[1:])for x in leaves)),max_q=max(x[3]for x in leaves),seconds=time.monotonic()-start,certificate=leaves)
if __name__=='__main__':
 for j,case in enumerate(cases):
  if len(sys.argv)>1 and int(sys.argv[1])!=j:continue
  r=solve(case);Path(f'case-{j}.json').write_text(json.dumps(r,indent=1)+'\n');print({k:v for k,v in r.items()if k!='certificate'},flush=True)
