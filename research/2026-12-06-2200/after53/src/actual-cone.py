"""Exact visible one-step coverage using actual prefixes, not uniform parent shape.
The child's admitted rows are still hypothetical until a fixed family is checked."""
from fractions import Fraction as Q
from pathlib import Path
from functools import cache
from bisect import bisect_right,bisect_left
import sys,json
chart,avail,chain,*rest=sys.argv[1:]
S=json.loads(Path(chart+'.json').read_text());E=json.loads(Path(chain).read_text())
row=E['chain'][int(rest[0]) if rest else 0]
l,h,a,b,g,k,t,idx,*extra=row;low,high=map(Q,(l,h));assert low<high
raw=Path(chart+'.dat').read_text().splitlines()
n,e,L,H,T,P,pad=map(int,raw[0].split()[1:]);assert pad==0
W=H-L+1;U=2**48
def box(s):return tuple(Q(int(x),U)for x in s.split())
bands=list(map(box,raw[1:1+T]))
pairs=[tuple(map(int,p.split()))for p in raw[1+T:1+T+P]]
gr=list(map(box,raw[1+T+P:1+T+P+W+1]));gl,gh=map(list,zip(*gr))
offset=1+T+P+W+1;sides=[]
for z in range(n):
 p,rl,rh,anc,tailn=map(int,raw[offset+1].split())
 offset+=2
 slots=list(map(box,raw[offset:offset+tailn]))
 offset+=tailn
 edges=[tuple(map(int,x.split()))for x in raw[offset:offset+e]]
 offset+=e
 s,t=edges[0][-2:];assert s==anc
 sides.append(dict(parity=p,shape=(Q(rl,U),Q(rh,U)),lo=slots[s],hi=slots[t],edges=edges))
assert offset==len(raw)
mask=Path(avail).read_bytes()
A=S.get('overlay_split',0);B=n-A;packed=len(mask)!=n*n*W*T
assert not packed or A>0 and len(mask)==A*B*W*T
@cache
def matrix(w):
 d,c,b,a=1,0,0,1
 for j in reversed(w):a,b,c,d=c,d,a+int(j)*c,b+int(j)*d
 return a,b,c,d
@cache
def side(w,i):
 s=sides[i];m,p,c,q=matrix(w)
 assert q>0 and p>0
 assert s['parity']==(len(w)&1)
 if not s['shape'][0]<=Q(c,q)<=s['shape'][1]:return None
 f=lambda t:(m*t+p)/(c*t+q)
 X,Y=(sorted(map(f,s[k]))for k in ['lo','hi'])
 V=tuple((q+c*t)**2 for t in s['lo'])
 return X,Y,V
def split(g):
 return divmod(g,n)
def G(i,j):
 if not packed:return i*n+j
 assert i<A<=j
 return i*B+j-A
def mapped(A0,B0):
 x,y=A0[2];u,v=B0[2]
 l,h=x/v,y/u
 if l<gh[0] or h>gl[-1]:return None
 i=min(len(gl)-2,bisect_right(gh,l)-1)
 j=max(i,bisect_left(gl,h)-1)
 assert gh[i]<=l<=h<=gl[j+1]
 return i,j
def mix(a,b,s):return a+(b-a)*s
def get_runs(i,j,first,last):
 p=G(i,j)
 A=[all(mask[(p*W+k)*T+t]for k in range(first,last+1)) for t in range(T)]
 i=0
 while i<T:
  if not A[i]:i+=1;continue
  j=i+1
  while j<T and A[j]and bands[j-1][1]==bands[j][0]:j+=1
  yield bands[i][0],bands[j-1][1],i,j-1
  i=j
def sumof(a,b):return tuple(3+x+y for x,y in zip(a,b))
def intersect(G,low,high):
 G=sorted((max(low,a),min(high,b))for a,b in G if a<=b and a<=high and low<=b)
 H=[]
 for x,y in G:
  if not H or x>H[-1][1]:H.append((x,y))
  elif y>H[-1][1]:H[-1]=(H[-1][0],y)
 cur=low;gaps=[]
 for a,b in H:
  if a>cur:gaps.append((cur,a))
  cur=max(cur,b)
 if cur<high:gaps.append((cur,high))
 return H,gaps
"""Finite actual-prefix cone with greedy sufficient covers; never a proof of closure."""
DEPTH=int(rest[1])
todo=[(low,high,a,b,split(g)[0],split(g)[1])]
stats=[];holes=[];touched=set()
def candidates(a,b,i0,j0,T0,T1):
 covered=[]; outer=[]
 for i,j,s in pairs:
  x,y=sides[i0]['edges'][i],sides[j0]['edges'][j]
  if x[0]<0 or y[0]<0 or s and not(x[1]and y[1]):continue
  l,r=a+S['ext'][i],b+S['ext'][j]
  A0,B0=side(l,x[0]),side(r,y[0])
  if A0 is None or B0 is None:continue
  z=mapped(A0,B0)
  if z is None:continue
  bot,top=sumof(A0[0],B0[0]),sumof(A0[1],B0[1])
  for v,w,t0,t1 in get_runs(x[0],y[0],*z):
   lo,hi=mix(bot[1],top[1],v),mix(bot[0],top[0],w)
   h0,h1=mix(bot[0],top[0],v),mix(bot[1],top[1],w)
   if h0<T1 and T0<h1:outer.append((h0,h1))
   if lo>=T1 or hi<=T0:continue
   if lo<hi:covered.append((lo,hi,l,r,x[0],y[0],z,t0,t1))
 return covered,outer
for d in range(DEPTH):
 Ns=[];attempts=0
 for T0,T1,l,r,i,j in todo:
  choices,outer=candidates(l,r,i,j,T0,T1);_,miss=intersect([(z[0],z[1])for z in choices],T0,T1)
  if miss:
   _,out=intersect(outer,T0,T1)
   holes.append(dict(level=d,arms=[l,r],target=list(map(str,[T0,T1])),
       gaps=[[str(a),str(b),float(b-a)]for a,b in miss],
       outer_gaps=[[str(a),str(b),float(b-a)]for a,b in out]))
   continue
  target=T0;attempts+=len(choices)
  while target<T1:
   z=max((q for q in choices if q[0]<=target<q[1]),key=lambda q:(min(q[1],T1),-len(q[2])-len(q[3])))
   hi=min(T1,z[1]);Ns.append((target,hi,*z[2:6]))
   target=hi
 stats.append(dict(depth=d,parents=len(todo),covered_children=len(Ns),distinct_children=len({(x[2],x[3])for x in Ns}),
  leaf_holes=sum(z['level']==d for z in holes),candidate_bands=attempts,unprocessed_after_budget=max(len(Ns)-200,0)))
 print(json.dumps(stats[-1]),file=sys.stderr)
 if len(Ns)>200 or not Ns: break
 todo=Ns
print(json.dumps(dict(target=[str(low),str(high)],scope='finite sufficient greedy cone only',
 stats=stats,holes=holes[:12]),indent=2))
