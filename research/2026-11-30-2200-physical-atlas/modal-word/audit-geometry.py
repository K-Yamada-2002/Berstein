from fractions import Fraction as F
from itertools import product
from pathlib import Path
from functools import cache
from math import lcm
import json,sys
f=sys.argv[1];m=json.loads(Path(f+'.json').read_text());bs=list(map(set,m['modes']));ambient=set(m['ambient'])
def legal(B,s):return not any(w in s for w in B)
J=(F(1,4),F(4,5)); D=2**48
def dm(w):
 a,b,c,d=1,0,0,1
 for k in w:
  k=int(k)
  a,b,c,d=b,a+b*k,d,c+d*k
 return a,b,c,d
def image(w,I):
 a,b,c,d=dm(w);return tuple(sorted((a*x+b)/(c*x+d) for x in I))
def contains(A,B):return A[0]<=B[0]<=B[1]<=A[1]
def periodic(pair,n):
 p,q=pair; assert q
 return (p+q*(n//len(q)+1))[:n]
def same(a,b):
 k=max(len(a[0]),len(b[0]))+lcm(len(a[1]),len(b[1]))
 return periodic(a,k)==periodic(b,k)
@cache
def tail(p,q):
 return image(periodic((p,q),93),J)
I=iter(Path(f+'.dat').read_text().split()); assert next(I)=='FREIMAN_DYADIC_GRAPH_V1'
i=lambda:int(next(I)); qb=lambda:(F(i(),D),F(i(),D))
N,E,L,H,n,P,root=[i() for _ in range(7)]
bands=[qb() for _ in range(n)];pairs=[(i(),i(),i()) for _ in range(P)]
assert all(m['ext'][a][0] or m['ext'][b][0] for a,b,_ in pairs)
grid=[qb() for _ in range(H-L+2)]; p=F(m['pitch'])
assert all(a<=p**k<=b for k,(a,b) in zip(range(L,H+2),grid))
assert ambient==set.intersection(*bs)
def state(j):
 W=qb(); p=i(); R=qb(); a=i(); n=i();x,r,par=m['geometry'][j]
 assert p==par and a==0
 assert contains(R,image(r[::-1],J))
 q=[qb() for _ in range(n)]
 raw=m['details'][j]['tails'];assert n==len(raw)
 for B,(pre,rep) in zip(q,raw):
  assert contains(B,tail(pre,rep))
 return R,raw
# Parse all state records before reading any child assertions.
states=[];moves=[]
for j in range(N):
 states.append(state(j)); cur=[]
 for _ in range(E):
  x=i()
  cur.append(None if x<0 else (x,i(),i(),qb(),qb(),qb(),i(),i()))
 moves.append(cur)
assert next(I,None) is None
switched=0; normal=0; crossings=set()
for j,(model,s,par) in enumerate(m['geometry']):
 R,labels=states[j]; Rp=image(s[::-1],J); A=tail(*labels[0])
 for num,record in enumerate(moves[j]):
  if record is None:continue
  u,flip=m['ext'][num]; k,flag,tag,Scale,_,_,al,ah=record
  assert flag==0 and bool(tag)==(not u)
  new,last,bpar=m['geometry'][k]
  assert (new,last,bpar)==(model^flip,(s+u)[-2:],(par+len(u))%2)
  assert legal(ambient,s+u) # Old-mode path audited independently by audit-fusion.py.
  assert not flip or u
  assert contains(image(last[::-1],J),image(u[::-1],Rp))
  Ends=m['details'][k]['endpoints']
  for rid,(pre,period) in zip((al,ah),Ends):
   ext=(u+pre,period)
   assert same(ext,labels[rid])
   assert legal(bs[new],last+pre+period*3)
   assert legal(ambient,s+u+pre+period*3)
  a,b,c,d=dm(u); Y=tail(*Ends[0]); xb=[]
  for r,z,y in product(Rp,A,Y):
   xb.append(((1+r*z)/(d+r*b+(c+r*a)*y))**2)
  if not u: assert Scale==(1,1)
  else: assert min(xb)>=Scale[0] and max(xb)<=Scale[1]
  if flip: switched+=1;crossings.add((model,new))
  else:normal+=1
# Uniform ambient guard away from marked neighborhoods when first three digits on both sides are binary.
maxima=[]
for a0,b0 in product(product("123",repeat=3),repeat=2):
 a,b="".join(a0),"".join(b0)
 if not legal(ambient,a[::-1]+"3"+b):continue
 maxima.append(3+image(a,J)[1]+image(b,J)[1])
cap=max(maxima)
assert cap<F("4.09999")
print(json.dumps(dict(states=N,switches=switched,ordinary=normal,links=sorted(crossings),ambient_radius3_cap=str(cap),spectral_interval=False)))
