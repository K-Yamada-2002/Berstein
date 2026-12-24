"""Exact asymmetric-window maxima, independent width-order and active-prefix
DP checks, for target thresholds requested during root search. The finite
formula.py ingredients (equal arm languages, 4-phase variants, nonextremal
edge bound) apply unchanged; inspect both modified sides for unique core."""
import json
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
from exact_cap import expression
from active_prefix import Automaton
L='1123';R='121123';P='1323';B=json.loads(Path('hazel-cap.json').read_text())['bans'];core='211312112'
V=[('2','3132'),('12131133','1323'),('1333','1323'),('132213112','3132')]
def E(s,t):
 a,b,c=expression((tuple(map(int,s)),tuple(map(int,t))));assert c==10;return a,b
l,r=E(L,P),E(R,P)
def sign(a,b):
 if not a:return (b>0)-(b<0)
 if not b:return (a>0)-(a<0)
 if a*b>0:return (a>0)-(a<0)
 z=a*a-10*b*b;assert z;return ((a>0)-(a<0))if z>0 else ((b>0)-(b<0))
def cap(stem,m):
 q,e=divmod(m-1,4);D,T=V[e];a,b=E(stem+P*q+D,T);x,y=r if stem==L else l;return 3+a+x,b+y
def greatest(stem,t):
 a=[]
 for m in range(1,65):
  x,y=cap(stem,m)
  if sign(x-t,y)<0:a.append(m)
  else:break
 assert a and m==max(a)+1 and sign(cap(stem,m)[0]-t,cap(stem,m)[1])>0
 return max(a)
# Independent direct finite-window check of the left-modified candidate.
# Same seam pumping argument as in formula.py for right-modified candidate.
left=[]
for e,(d,t)in enumerate(V,1):
 for q in range(4):
  a=L+P*q+d+t*6;b=R+P*6;z=a[::-1]+'3'+b;c=len(a)
  occ=[(i-c,z[i:i+9])for i in range(len(z)-8)if z[i:i+9]in(core,core[::-1])]
  assert occ==[(-3,core)]and all(w not in z for w in B)
  left.append(dict(e=e,r=q,core=occ))
def window(mL,mR):
 return (L+P*20)[:4+mL][::-1]+'3'+(R+P*20)[:6+mR]
def blocks(n):
 def once(k):
  z=(L+P*k)[::-1]+'3'+R+P*k
  return {z[i:i+n]for i in range(len(z)-n+1)}
 k=n//4+3;a=once(k);assert a==once(k+1);return sorted(a)
def bounds(a,b):
 s=10**100;u=isqrt(10*s*s);z=F(u,s);Z=F(u+1,s)
 return min(a+b*z,a+b*Z),max(a+b*z,a+b*Z)
for t in map(F,['4.31189951363354','4.3118997','4.3118997824499431300111733']):
 mL,mR=greatest(L,t),greatest(R,t);u=window(mL,mR);b=sorted(B+[u,u[::-1]])
 aL,bL=cap(L,mL);aR,bR=cap(R,mR);a,c=(aL,bL)if sign(aL-aR,bL-bR)>0 else(aR,bR)
 lo,hi=bounds(a,c);g=Automaton(b);glo,ghi=g.cap()
 assert ghi<t and glo<=lo and hi>=glo and lo<=ghi and hi>=glo
 # Compare to maximal safe same-m symmetric single-window.
 m=min(mL,mR);old=window(m,m);sym=Automaton(B+[old,old[::-1]])
 assert g.has(old) and not sym.has(u) and (old in u or old[::-1]in u)
 W=blocks(len(u)-1);missing=[w for w in W if not g.has(w)];assert not missing
 # In either direction an extra digit alone gives cap above t.
 nextL=cap(L,mL+1);nextR=cap(R,mR+1)
 assert sign(nextL[0]-t,nextL[1])>0 and sign(nextR[0]-t,nextR[1])>0
 print(json.dumps(dict(threshold=str(t),mL=mL,mR=mR,extra_pair=sorted([u,u[::-1]]),length=len(u),exact_cap=[str(a),str(c),10],cap_minus_threshold=float(lo-t),left_component=[str(aL),str(bL)],right_component=[str(aR),str(bR)],next_left=[str(x)for x in nextL],next_right=[str(x)for x in nextR],states=len(g.f),edges=sum(map(len,g.f.values())),dp_lower=str(glo),dp_upper=str(ghi),strict_contains_symmetric=old,all_old_windows_nminus1_occur=len(W),all_left_finite_checks=left)),flush=True)
