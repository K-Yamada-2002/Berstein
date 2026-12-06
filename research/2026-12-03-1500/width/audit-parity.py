"""Check that the shape and exact width chart admits simultaneous parity reversal.
No success claim about recursion. The same flipped atom uses the same ratio bin.
"""
import sys,json
from pathlib import Path
u=1<<48
p=Path(sys.argv[1]+'.dat').read_text().splitlines()
m=json.loads(Path(sys.argv[1]+'.json').read_text())
N,E,L,H,T,P,G=map(int,p[0].split()[1:])
B=[tuple(map(int,x.split())) for x in p[1:T+1]]
assert B==[(u-y,u-x) for x,y in B[::-1]]
assert all(tuple(map(int,x.split()))[2]==0 for x in p[T+1:T+1+P])
k=1+T+P+H-L+2
Q=[]
for n in range(N):
 w=p[k]; parity,x,y,anchor,t=map(int,p[k+1].split())
 k+=2;tav=p[k:k+t];k+=t
 rows=[list(map(int,s.split())) for s in p[k:k+E]];k+=E
 Q.append((parity,w,(x,y),tav[anchor],tav,rows))
assert k==len(p)
keys={tuple(x):i for i,x in enumerate(m['geometry'])}
F=[keys[(c,1-v,w)] for c,v,w in m['geometry']]
assert all(F[j]==i and i!=j for i,j in enumerate(F))
moves=0
for i,j in enumerate(F):
 a,w,r,_,x,M=Q[i]; b,v,s,_,y,U=Q[j]
 assert a==1-b and w==v and r==s
 for A,B in zip(M,U):
  assert (A[0]<0)==(B[0]<0)
  if A[0]<0:continue
  assert F[A[0]]==B[0]
  assert A[1:-2]==B[1:-2]
  assert (x[A[-2]],x[A[-1]])==(y[B[-1]],y[B[-2]])
  moves+=1
print(json.dumps({'flip':F,'states':N,'certified_chart_transition_equalities':moves}))
if len(sys.argv)>2:Path(sys.argv[2]).write_text(' '.join(map(str,F))+'\n')
