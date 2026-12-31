'''Independent direct literal eight-block graph, verify both switch graphs by
reachable product equivalence from all-2 hub. Exact dyadic all-edge cap.
Does not use the future-minimization/synchronizing pair algorithm.'''
import json,itertools,sys
from fractions import Fraction as F
S=json.load(open(sys.argv[1]));bans=S['bans'];assert set(bans)=={w[::-1]for w in bans};K=7;A={w for w in map(''.join,itertools.product('123',repeat=8))if not any(b in w for b in bans)};U=sorted({w[:-1]for w in A});I={w:i for i,w in enumerate(U)};E=[{int(d):I[(w+d)[1:]]for d in '123'if w+d in A}for w in U];R=[[]for _ in U];hub=I['2'*K]
for i,e in enumerate(E):
 for d,j in e.items():R[j].append((d,i))
def reach(E):
 S={hub};todo=[hub]
 for i in todo:
  for d,j in E[i]:
   if j not in S:S.add(j);todo.append(j)
 return S
V=[list(e.items())for e in E];assert len(reach(V))==len(reach(R))==len(U)
D=2**144;N=len(U)
def dp(E):
 l=[0]*N;h=[D]*N
 for _ in range(144):
  a=[min(D*D//(d*D+h[j])for d,j in e)for e in E];b=[max((D*D+d*D+l[j]-1)//(d*D+l[j])for d,j in e)for e in E];assert all(p<=q<=r<=s for p,q,r,s in zip(l,a,b,h));l,h=a,b
 return h
p,q=dp(R),dp(V);cap=max(F(3*D+p[i]+q[j],D)for i,e in enumerate(V)for d,j in e if d==3);assert cap<F('4.307062127506085')
receipts=[]
for f in sys.argv[2:]:
 X=json.load(open(f));G=[dict(e)for e in X['edges']];P={(hub,X['root'])};todo=list(P)
 for i,j in todo:
  assert set(E[i])==set(G[j]),(U[i],j,E[i],G[j]);
  for d,k in E[i].items():
   x=(k,G[j][d]);
   if x not in P:P.add(x);todo.append(x)
 assert {i for i,j in P}==set(range(N)) and {j for i,j in P}==set(range(len(G)));receipts.append(dict(graph=f,pairs=len(P),all_literal_and_switch_states_reached=True))
print(json.dumps(dict(blocks=len(A),states=N,cap=str(cap),cap_decimal=float(cap),products=receipts,reversal_invariant=True),indent=2))
