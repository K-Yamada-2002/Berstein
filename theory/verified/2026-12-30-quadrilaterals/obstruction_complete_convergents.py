from fractions import Fraction as F
from math import gcd
from collections import Counter
from pathlib import Path
import json,time,sys
# Each witness is checked exactly; all float work only chooses a witness or bisection direction.
cases=[('1/2','49/200','4.5509'),('51/100','17/60','4.6561'),('53/100','41/120','4.6365'),('7/10','27/125','4.1917'),('5/7','9/40','4.179'),('143/200','223/1000','4.1828')]
def solve(case,cap=50000):
 d,a,b,T=map(F,case);assert T<5 and T*d*d<4
 tf=float(T);df=float(d);af=float(a);bf=float(b);P=1/(df*df)
 basis=((F(1),F(0),a,F(1)),(F(0),d,1/d,d*b))
 def vec(color,p,q):
  a,b,c,d=basis[color];return a*p+c*q,b*p+d*q
 def corners(q,w):
  A,B=vec(*q);return all(x+y>T*abs((A-B*x)*(A+B*y))for x in w[:2] for y in w[2:])
 def candidates(x,y):
  z=set()
  for i in range(2):
   z.add((i,1,0))
   for r in (x-af,-y-af) if i==0 else (P/x-bf,-P/y-bf):
    # Complete convergent enumeration from the dyadic binary approximation.
    q0=0;q1=1;p0=1;p1=0;n,d0=F(r).as_integer_ratio()
    while d0:
     k,n,d0=n//d0,d0,n%d0
     p0,p1=p1,p0+k*p1;q0,q1=q1,q0+k*q1
     if q1>8192:break
     z.add((i,p1,q1))
    for q in range(1,13):
     p=round(r*q);g=gcd(p,q);z.add((i,p//g,q//g))
  return z
 def score(q,w):
  i,p,r=q
  A,B=(p+af*r,r) if i==0 else (r/df,df*(p+bf*r))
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
 for dt in ("3/4","39/50","4/5","41/50","17/20","9/10"):
  for a,b in ((.22,.22),(.23,.23),(.24,.24),(.25,.25),(.26,.26),(.27,.27),(.2,.25),(.2,.3),(.15,.3),(.3,.3),(.35,.35),(.4,.4),(.45,.45),(.5,.5)):
   case=(dt,str(a),str(b),"4.1")
   try:
    z=solve(case,cap=6000)
    name=f'new-{dt.replace("/","_")}-{a}-{b}.json'
    Path(name).write_text(json.dumps(z,indent=1)+'\n')
    print("proved",name,z["nodes"],z["seconds"],flush=True)
   except (AssertionError,RecursionError) as e:
    print("unknown",case,str(e)[:100],flush=True)
