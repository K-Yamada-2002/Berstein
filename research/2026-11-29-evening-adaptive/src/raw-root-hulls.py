from fractions import Fraction as Q
from bisect import bisect_right
from functools import cache
import sys,json
B=set(sys.argv[1].split(','));Lo,Hi=map(Q,sys.argv[2:4]);a0,b0=sys.argv[4].split('/');depth=int(sys.argv[5])
D='123';S=1<<100;Z=3*S
P={w[:i] for w in B for i in range(len(w))}
def okay(w):return all(x not in w for x in B)
@cache
def ctx(w):return max((x for x in P if w.endswith(x)),key=len)
@cache
def jump(s,c):return ctx(s+c) if okay(s+c) else None
V={s for s in P if okay(s)}
while (W:={s for s in V if any(jump(s,c) in V for c in D)})!=V:V=W
@cache
def tail(s,p):
 a=''
 for _ in range(40):
  j=next(c for c in (D[::-1] if p else D) if jump(s,c) in V)
  a+=j;s=jump(s,j);p^=1
 return a
def bound(w):
 a,b=Q(0),Q(1)
 for c in w[::-1]:a,b=1/(int(c)+b),1/(int(c)+a)
 return a,b
def fl(x):return x.numerator*S//x.denominator
def ce(x):return -fl(-x)
def hull(w):
 l=bound(w+tail(ctx(w),len(w)%2^1));h=bound(w+tail(ctx(w),len(w)%2))
 return ce(l[1]),fl(h[0]),fl(l[0]),ce(h[1]),w
def arms(w,n):
 A=[w]
 for _ in range(n):A=[w+j for w in A for j in D if jump(ctx(w),j) in V]
 return sorted(map(hull,A))
a,b=arms(a0,depth),arms(b0,depth)
for rr in a,b:assert all(x[3]<y[2] for x,y in zip(rr,rr[1:]))
r=[l for l,h,u,v,w in b]; r0=[u for l,h,u,v,w in b]
c=fl(Lo);goal=ce(Hi);chain=[];m=0
while c<goal:
 top=c;row=None
 for l,h,u,v,w in a:
  i=bisect_right(r,c-Z-l)-1
  if i>=0:
   e=h+b[i][1]+Z
   if e>top:top=e;row=(w,b[i][-1],v+b[i][3]-u-b[i][2])
 if row is None:break
 m=max(m,row[-1]);chain.append((*row[:2],str(Q(c,S)),str(Q(min(top,goal),S))))
 c=top
print(json.dumps(dict(arms=[len(a),len(b)],covered_until=float(Q(c,S)),target=[float(Lo),float(Hi)],covered=c>=goal,chain=len(chain),width_max=m/S)))
if c<goal:
 # Probe just right of the outer right edge of every hull meeting the stop coordinate.
 test=c
 for _ in range(10):
  left=0;right=goal;covered=0
  for l,h,u,v,w in a:
   i=bisect_right(r0,test-Z-u)-1
   if i>=0:
    end=Z+v+b[i][3]
    if end>=test:covered=max(covered,end)
    else:left=max(left,end)
   if i+1<len(b):right=min(right,Z+u+b[i+1][2])
  if not covered:
   print(json.dumps(dict(raw_gap=[str(Q(left,S)),str(Q(right,S))],gap_display=[left/S,right/S],gap_size=(right-left)/S)));break
  test=covered+1
