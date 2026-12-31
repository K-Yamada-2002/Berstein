"""Independent nested reciprocal test for 32 branch: exact fractions, no matrix."""
from fractions import Fraction as F
from math import isqrt
import json,sys
T=F(17,4);TM=F(539,125) # 4.312
Q=1<<100;n=isqrt(2*Q*Q);U=F(n-Q,Q),F(n+1-Q,Q)
rows=json.load(open('barriers-4250.json'))
wanted=[(1,F(0),F(0)),(2,F(1,2),F(1,2)),(3,F(1,3),F(1,3))]+[(4,F(i,1000),F(i+1,1000))for i in range(210,500)]
assert [(q,F(l),F(h))for q,l,h,a,b in rows]==wanted
def tail(w,ends):
 l,h=ends
 for d in reversed(w):l,h=1/(int(d)+h),1/(int(d)+l)
 return l,h
boxes=[];B=W=F(0)
for q,ll,hh,a,b in rows:
 l,h=F(ll),F(hh);p=[]
 for L,H,w,sg in ((l,h,a,1),(1-h,1-l,b,-1 if q==1 else 1)):
  z=tail(w,U)[0];boxes.append((q,L,H,z));p.append(1/(3+L+z))
  den=F(q);x,y=L,H
  for j,d in enumerate('3'+w):
   a1,b1=tail(('3'+w)[j+1:],U)
   hlow,hhigh=int(d)+x+a1,int(d)+y+b1
   assert max(hlow*hlow-T*hlow,hhigh*hhigh-T*hhigh)+(-1 if j==0 and sg<0 else 1)/den**2<0
   den*=int(d)+x;x,y=1/(int(d)+y),1/(int(d)+x)
  assert den>=3
  assert max(z*z-T*z for z in (2+U[0],3+U[1]))+F(1,9)<0
 if q>=3:B=max(B,*p);W=max(W,sum(p))
assert B+W < F(740,1000)
def denominator(w):
 n,m=1,0
 for d in w:n,m=int(d)*n+m,n
 return n
def prev_ratio(u,v,e):
 # Given theta of previous convergence, direct reciprocal update and
 # product bound for q_start/q_end.
 p=F(1)
 for d in e:
  p*=int(d)+v
  u,v=1/(int(d)+v),1/(int(d)+u)
 return 1/p
def test(w,terminal):
 e='3'+w;end=(F(0),F(0))if terminal else (F(1,4),F(5,6))
 ds=denominator(w if terminal else w+'2');z=tail(w,end)[1]
 for q,L,H,s in boxes:
  if ds*ds*((3+L+z)-(3+L+z)**2/(3+L+s))>F(740,1000):continue
  l,h=L,H;n=F(q);ok=True
  for j,d in enumerate(e):
   A=int(d)+l+tail(e[j+1:],end)[0]
   if A>TM/2 and A*A-TM*A-1/n**2>0:ok=False;break
   if terminal:
    f=prev_ratio(l,h,e[j:]);C=F(228,1000) if n>=2 else F(22,100)
    if A*(C+F(228,1000)*f*f)>1:ok=False;break
   n*=int(d)+l;l,h=1/(int(d)+h),1/(int(d)+l)
  if ok:return True
 return False
depth=int(sys.argv[1]); stack=['2']; terminal=[];leaves=[];reject=[];count=0
while stack:
 w=stack.pop();count+=1
 if w[-1]!='1' and test(w,True):terminal.append(w)
 if not test(w,False):reject.append(w);continue
 if len(w)==depth:leaves.append(w);continue
 stack.extend(w+d for d in '123')
print(json.dumps(dict(depth=depth,nodes=count,terminal=terminal,open=leaves,rejected=reject)))
