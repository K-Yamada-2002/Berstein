from fractions import Fraction as F
from itertools import product
from pathlib import Path
from collections import deque
import json,sys
base=json.load(open(sys.argv[1]));t=F(base['t']);u,v=base['prefix']
raw=[list(map(int,x.split()))for x in Path(sys.argv[2]).read_text().splitlines()];N=raw[0][0];assert len(raw)==N+1
R=raw[1:];C=json.load(open(sys.argv[3]));s=F(C['s']);Q=C['Q'];weights=C['vector'];BN=C['nodes'];CE=C['edges'];assert s>0 and Q>0
J=(F(5,19),F(19,24));B=('131','2132','2312','2313','3132')
S=sorted({''}|{w[:i]for w in B for i in range(1,len(w))})
def phi(w):return max((x for x in S if w.endswith(x)),key=len)
def go(z,w):
 for k in w:
  if any((z+k).endswith(b)for b in B):return None
  z=phi(z+k)
 return z
def mul(X,Y):return tuple(sum(X[i*2+k]*Y[k*2+j]for k in range(2))for i in range(2)for j in range(2))
def tr(X):return X[0],X[2],X[1],X[3]
def mat(w):
 a,b,c,d=1,0,0,1
 for z in reversed(w):
  k=int(z);a,b,c,d=c,d,a+k*c,b+k*d
 return a,b,c,d
def canon(H):
 return tuple(H)if next(x for x in H if x)>0 else tuple(-x for x in H)
def evalp(H,x,y):
 a,b,c,d=H;return a*x*y+b*x+c*y+d
H=mul(mul(tr(mat(u)),(0,t.denominator,t.denominator,3*t.denominator-t.numerator)),mat(v))
assert canon(H)==tuple(R[0][:4]);assert go('',u)==S[R[0][4]] and go('',v)==S[R[0][5]]
E=[];rev=[[]for _ in R];padding={};seen=set();maxcoeff=0
for i,x in enumerate(R):
 assert len(x)==12;h=tuple(x[:4]);l,r=x[4:6];assert h==canon(h)
 assert abs(h[0]*h[3]-h[1]*h[2])==t.denominator**2
 assert 0<=l<len(S)and 0<=r<len(S)
 assert tuple(x[:6])not in seen;seen.add(tuple(x[:6]))
 signs=[evalp(h,a,b)for a,b in product(J,repeat=2)];assert min(signs)<=0<=max(signs)
 for z in (l,r):
  if z not in padding:
   p=next((q for q in ('','1','2','3','11','12','21','22','23','31','32','33')if go(S[z],q+'2222')is not None),None)
   assert p is not None;padding[z]=p
 maxcoeff=max(maxcoeff,*map(abs,h))
 row=[];arms=set()
 for k in range(3):
  j,a=x[6+2*k:8+2*k]
  if j<0:assert a==0;continue
  assert 0<=j<N and 1<=a<=6
  arm=a>=4;z=a-3*arm;assert z==k+1
  m=mat(str(z));hh=mul(h,m)if arm else mul(tr(m),h)
  L,Rr=S[l],S[r]
  if arm:Rr=go(Rr,str(z))
  else:L=go(L,str(z))
  assert L is not None and Rr is not None
  assert canon(hh)==tuple(R[j][:4])and S[R[j][4]]==L and S[R[j][5]]==Rr
  row.append((j,a));rev[j].append(i);arms.add(arm)
 assert row and len(arms)==1
 E.append(row)
def reachable(E):
 seen={0};todo=[0]
 for i in todo:
  for j in E[i]:
   if j not in seen:seen.add(j);todo.append(j)
 return len(seen)
assert reachable([[j for j,a in e]for e in E])==N and reachable(rev)==N
# Check all encoded compressed paths, and that they exhaust the branch
# edges in the raw finite graph rather than skipping any required transitions.
b=[i for i,e in enumerate(E)if len(e)>1 or i==0];assert b==BN
ids={i:j for j,i in enumerate(b)};assert len(b)==len(weights)==len(CE) and all(x>0 for x in weights)
min_margin=None;total=0
for i,z in enumerate(b):
 assert len(E[z])==len(CE[i])
 for (j,a),(k,wL,wR,zweight)in zip(E[z],CE[i]):
  seq=[a];used=set()
  while j not in ids:
   assert len(E[j])==1 and j not in used;used.add(j);j,a=E[j][0];seq.append(a)
  assert ids[j]==k
  assert wL==''.join(str(a)for a in seq if a<=3)and wR==''.join(str(a-3)for a in seq if a>=4)
  c,d=mat(wL)[2:];D=(19*c+24*d)**2
  assert 0<zweight<=Q and zweight**s.denominator*D**s.numerator<=Q**s.denominator*576**s.numerator
  total+=1
 margin=sum(zweight*weights[d]for d,wL,wR,zweight in CE[i])-Q*weights[i]
 assert margin>0;min_margin=margin if min_margin is None else min(min_margin,margin)
# Noncentral height and mixed entrance guard as in the literal two-loop audit.
assert u[:2]in ('11','12','21','22')and v[:2]in ('11','12','21','22')
def hull(w):
 a,b,c,d=mat(w);return sorted((a*x+b)/(c*x+d)for x in J)
windows=[w for w in map(''.join,product('123',repeat=5))if w[2]=='3'and go('',w)is not None]
assert len(windows)==60
G=max(3+hull(w[:2][::-1])[1]+hull(w[3:])[1]for w in windows)
assert G==F(139957,34155)
lo=3+hull(u[:16])[0]+hull(v[:16])[0];hi=3+hull(u[:16])[1]+hull(v[:16])[1]
assert F('4.082')<G<lo<t<hi<F('4.52173') and lo-G>F('0.00239')
print(json.dumps(dict(states=N,raw_edges=sum(map(len,E)),compressed_nodes=len(BN),compressed_edges=total,s=str(s),strict_pressure_margin=min_margin,all_states_have_J_zero=True,strongly_connected=True,all_transitions_replayed=True,padding_by_literal_state={S[z]:p for z,p in padding.items()},ordinary_guard=str(G),max_residual_coefficient=maxcoeff),indent=2))
