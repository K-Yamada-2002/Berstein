"""Independent exact arithmetic proof checker for rational 4.1001 returns."""
from fractions import Fraction as F
from itertools import product
from collections import deque
from pathlib import Path
import json,sys
R=json.load(open(sys.argv[1]))
t=F(R['t']);assert t==F(41001,10000)
B=['131','2132','2312','2313','3132'];assert set(B)=={b[::-1]for b in B}
J=F(5,19),F(19,24)
def M(w):
 a,b,c,d=1,0,0,1
 for k in w:
  assert k in '123';a,b,c,d=b,a+int(k)*b,d,c+int(k)*d
 return a,b,c,d
def mm(X,Y):
 a,b,c,d=X;e,f,g,h=Y
 return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def tr(M):a,b,c,d=M;return a,c,b,d
def det(M):a,b,c,d=M;return a*d-b*c
def legal(w):return not any(b in w for b in B)
P={b[:i]for b in B for i in range(len(b))}
def suffix(w):return max((p for p in P if w.endswith(p)),key=len)
def inv_interval(w):
 lo,hi=J
 for d in reversed(w):lo,hi=1/(int(d)+hi),1/(int(d)+lo)
 return lo,hi
assert all(J[0]<=1/(int(d)+J[1])<=1/(int(d)+J[0])<=J[1]for d in '123')
# Noncentral height bound: every 3's physical radius-two window
# lies entirely in one arm, because the first two digits are binary.
guards=[]
for u,v in product(map(''.join,product('123',repeat=2)),repeat=2):
 if legal(u[::-1]+'3'+v):guards.append(3+inv_interval(u)[1]+inv_interval(v)[1])
bound=max(guards);assert bound==F(139957,34155)<F('4.097702')<t
# Every legal suffix admits a short padding to the all-2 state,
# ensuring finite copies can be joined without any new high sites.
pads={}
for s in P:
 queue=deque(['']);seen={s}
 while queue:
  w=queue.popleft()
  if legal(s+w+'2222'):
   pads[s]=w;break
  for k in '123':
   if not legal(s+w+k):continue
   q=suffix(s+w+k)
   if q not in seen:seen.add(q);queue.append(w+k)
 assert s in pads
# Main exact return identities and literal guard.
u,v=R['prefix'];returns=R['returns'];assert len(returns)==2
assert all(legal(w) and len(w)>=2 and set(w[:2])<={'1','2'}for w in (u,v))
A,C=M(u),M(v);K=(0,t.denominator,t.denominator,3*t.denominator-t.numerator)
H=mm(mm(tr(A),K),C)
assert abs(det(H))==t.denominator**2
loop_bounds=[];loop_mats=[]
for p,q in returns:
 assert p and q
 for w,z in ((u,p),(v,q)):
  assert legal(suffix(w)+z)
  assert suffix(suffix(w)+z)==suffix(w)
 U,V=M(p),M(q);Hnew=mm(mm(tr(U),H),V)
 assert Hnew in (H,tuple(-h for h in H))
 loop_bounds.append(max((U[2]+U[3])**2,(V[2]+V[3])**2).bit_length())
 loop_mats.append([len(p),len(q)])
assert returns[0][0][0]!=returns[1][0][0]
# Distinct possible first digits give strictly distinct tail values.
# All mixed heights remain above the ordinary guard.
lo,hi=inv_interval(u);assert hi-lo<t-bound
print(json.dumps(dict(t=str(t),prefix_lengths=[len(u),len(v)],loop_lengths=loop_mats,
 suffix_states=[suffix(u),suffix(v)],matrix=H,guard_bound=str(bound),
 guard_patterns=len(guards),max_pad=max(map(len,pads.values())),pads=pads,
 loops_different_first_left_digits=[z[0][0]for z in returns],
 dimension_lower_reciprocal=max(loop_bounds),cross_pair_guard=True),indent=2))
