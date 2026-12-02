from functools import cache
from fractions import Fraction as F
import json,sys
T=F(sys.argv[1]); radius=int(sys.argv[2])
B='1313,21312,311131213,312131113,3131,131212131'.split(',')
A='123'; J=(F(1,4),F(4,5))
prefix={w[:i] for w in B for i in range(len(w))}
def good(w):return all(v not in w for v in B)
@cache
def ctx(w):return max((p for p in prefix if w.endswith(p)),key=len)
@cache
def box(w):
 a,b=J
 for d in reversed(w):a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
@cache
def forced_ext(w):
 s=ctx(w);n=len(w)
 for i in range(34):
  d=next(x for x in (A if (n+i)%2==0 else A[::-1]) if good(s+x))
  s=ctx(s+d);w+=d
 return w
@cache
def U(w):return box(forced_ext(w))[1]
# Unfold from both sides; separately maximized legal extensions give a safe upper bound.
stack=[('','')];result=[];visits=0
while stack:
 a,b=stack.pop();visits+=1
 if 3+U(a)+U(b)<=T:continue
 if len(a)==len(b)==radius:result.append((a,b,a[::-1]+'3'+b));continue
 if len(a)==radius or (len(b)<radius and box(a)[1]-box(a)[0]<box(b)[1]-box(b)[0]):
  stack.extend((a,b+c) for c in A if good(a[::-1]+'3'+b+c))
 else:stack.extend((a+c,b) for c in A if good((a+c)[::-1]+'3'+b))
print(json.dumps(dict(radius=radius,goal=str(T),visits=visits,words=result)))
