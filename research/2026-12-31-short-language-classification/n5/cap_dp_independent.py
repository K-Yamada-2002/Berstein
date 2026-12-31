'''Independent exact universal height upper replay for stored actual n-block
SCCs via dyadically rounded interval DP. No greedy tails or extremal witnesses.
'''
from fractions import Fraction as F
from itertools import product
import json,sys
G=2**128;V=json.load(open(sys.argv[1]));V=V['final']if isinstance(V,dict)else V;T=F(sys.argv[2]);Aout=[]
def mat(w):
 a,b,c,d=1,0,0,1
 for k in map(int,w):a,b,c,d=b,a+k*b,d,c+k*d
 return a,b,c,d
def value(A,t):a,b,c,d=A;return (a*t+b)/(c*t+d)
for x in V:
 A=set(x['edges']);K=len(next(iter(A)))-1;S={w[:-1]for w in A};E={s:[(int(d),(s+d)[1:])for d in '123'if s+d in A]for s in S};assert all(E.values());assert A=={w[::-1]for w in A}
 # Reachability independently check all states connect to an all-2 SCC.
 todo=['2'*K];seen=set(todo)
 for s in todo:
  for _,t in E[s]:
   if t not in seen:seen.add(t);todo.append(t)
 assert seen==S
 # Reversal plus reachable implies all return.
 L={s:0 for s in S};H={s:G for s in S}
 for _ in range(128):
  L0={s:min(G*G//(d*G+H[t])for d,t in E[s])for s in S};H0={s:max((G*G+d*G+L[t]-1)//(d*G+L[t])for d,t in E[s])for s in S}
  assert all(L[s]<=L0[s]<=H0[s]<=H[s]for s in S)
  L,H=L0,H0
 # Every state carries an outer enclosure of all its legal future tails.
 U={s:max(value(mat(s),F(L[s],G)),value(mat(s),F(H[s],G)))for s in S}
 maxn=F(0);windows=0
 for l in S:
  for r in S:
   w=l[::-1]+'3'+r
   if all(w[i:i+K+1]in A for i in range(len(w)-K)):
    windows+=1;maxn=max(maxn,3+U[l]+U[r])
 cap=max(F(4),maxn);assert cap<=T,(x['mask'],cap)
 Aout.append(dict(mask=x['mask'],states=len(S),edges=len(A),windows=windows,upper=str(cap),dyadic_bits=128,iterations=128))
print(json.dumps(Aout,indent=2))
