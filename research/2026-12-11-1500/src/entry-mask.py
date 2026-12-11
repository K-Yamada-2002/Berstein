from fractions import Fraction as F
from pathlib import Path
from functools import cache
from json import load,dumps
from itertools import product
from bisect import bisect_right
import os
import sys
graph,meta,rootSpec,lo,hi,maxdepth,bits,out,every=sys.argv[1:]
maximum=int(os.getenv("MAX_ATOMS","32")); mx=int(maxdepth);l0,h0=map(F,(lo,hi));assert l0<h0
J=F(1,4),F(4,5); Q=2**48
S=load(open(meta)); rows=Path(graph).read_text().splitlines(); n,e,L,H,t,P,_=map(int,rows[0].split()[1:])
def linebox(row):
 a,b=map(int,row.split());return F(a,Q),F(b,Q)
bands=list(map(linebox,rows[1:1+t]))
j=1+t+P
grid=list(map(linebox,rows[j:j+H-L+2]));j+=H-L+2
QGRID=[x[1]for x in grid]
G=[]
for _ in range(n):
 tok=rows[j+1].split(); k=int(tok[-1]);j+=2
 tail=list(map(linebox,rows[j:j+k]));j+=k
 end=rows[j].split()
 G.append((int(tok[0]),(F(int(tok[1]),Q),F(int(tok[2]),Q)),tail[int(end[-2])],tail[int(end[-1])]))
 j+=e
assert j==len(rows)
m=Path(bits).read_bytes(); assert len(m)==n*n*(H-L+1)*t
B=S['forbidden']+S.get('additional_bans',[])
PREF=[sorted({w[:i]for w in T for i in range(len(w))}|{''},key=lambda s:(-len(s),s))
 for T in (S['forbidden'],S.get('additional_bans',[]))]
state={}
for i in range(n):
 k=tuple(S['geometry'][i])
 z=S['copied_base_states'][i][1] if S.get('filter_mode')=='split' else ''
 state[(k,z)]=i
def legal(w,arm):return not any(b in w for b in B)
@cache
def cf(w,x):
 for d in reversed(w):x=1/(int(d)+x)
 return x
@cache
def rough(w):
 return tuple(sorted(cf(w,x)for x in J))
@cache
def side(w,arm):
 a,b,c,d=1,0,0,1
 for z in reversed(w):a,b,c,d=c,d,a+int(z)*c,b+int(z)*d
 if len(w)<2:return
 extra=next(p for p in PREF[1] if w.endswith(p)) if S.get('filter_mode')=='split' else ''
 s=state.get(((next(x for x in PREF[0] if w.endswith(x)),len(w)%2,w[-2:]),extra))
 if s is None:return
 _,r,x,y=G[s]
 if not(r[0]<=F(c,d)<=r[1]):return
 return s,sorted(cf(w,z)for z in x),sorted(cf(w,z)for z in y),[(d+c*z)**2 for z in x]
def mix(a,b,z):return a+(b-a)*z
todo=[]
for spec in rootSpec.split(','):
 a,b=spec.split('/');assert legal(a,'L')and legal(b,'R')
 todo.append((a,b,0,0))
seen=set(); entries=[];single=[];v=0
while todo:
 a,b,pa,pb=todo.pop()
 if (a,b) in seen:continue
 seen.add((a,b));v+=1
 X,Y=rough(a),rough(b)
 if 3+X[0]+Y[0]>h0 or 3+X[1]+Y[1]<l0:continue
 u,z=side(a,'L'),side(b,'R')
 if u and z:
  i,u0,u1,r=u;j,z0,z1,s=z
  R=(F(1),F(1)) if a==b and i==j else (r[0]/s[1],r[1]/s[0])
  k0=L+bisect_right(QGRID,R[0])-1
  for k in range(max(L,k0-1),min(H,k0)+1):
   if R[0]<grid[k-L][1] or R[1]>grid[k-L+1][0]:continue
   g=i*n+j
   u=u0[1]+z0[1]+3;p=u1[1]+z1[1]+3
   z=u0[0]+z0[0]+3;q=u1[0]+z1[0]+3
   for i in range(t):
    idx=(g*(H-L+1)+k-L)*t+i
    if not m[idx]:continue
    h=i
    while h<t-1 and h<i+maximum-1 and m[idx+h+1-i]:h+=1
    if os.getenv('MIN_DEMAND'):
     while h>i and mix(z,q,bands[h-1][1])>=h0:h-=1
    lower=mix(u,p,bands[i][0]);upper=mix(z,q,bands[h][1])
    if mix(z,q,bands[i][1])>=h0 and lower<h0: single.append((lower,a,b,g,k,i))
    if lower<upper and lower<h0 and upper>l0:entries.append((lower,upper,a,b,g,k,i,idx,h))
 if pa>=mx and pb>=mx:continue
 if pb>=mx or pa<mx and X[1]-X[0]>=Y[1]-Y[0]:todo.extend((a+d,b,pa+1,pb)for d in '123' if legal(a+d,'L'))
 else:todo.extend((a,b+d,pa,pb+1)for d in '123' if legal(b+d,'R'))
if sel:=os.getenv('EXACT_ATOM'):
 g,k,t0=map(int,sel.split(','));entries=[z for z in entries if (z[4],z[5],z[6],z[8])==(g,k,t0,t0)]
if path:=os.getenv('ALL_ENTRY_CHARTS'):
 all0=[]
 for l,h,*rest in sorted(entries):
  a,b=max(l0,l),min(h0,h)
  if a<b:all0.append([str(a),str(b),*rest])
 Path(path).write_text(dumps(all0,indent=2))
chain=[]; cur=h0
while l0<cur:
 good=[z for z in entries if z[0]<cur<=z[1]]
 if not good:break
 if os.getenv('PREFER_BALANCE'):
  full=[q for q in good if q[0]<=l0]
  if full:good=full
  if full and os.getenv('MIN_DEMAND'):
   l,h,*r=min(good,key=lambda q:(q[8]-q[6],abs(q[5]),q[0]))
  else:l,h,*r=min(good,key=lambda q:(abs(q[5]),q[8]-q[6],q[0])if full else(q[0],abs(q[5]),q[8]-q[6]))
 else:l,h,*r=min(good)
 # Force an actual requested physical floor on denominator grid if requested.
 x=max(l,l0); mid=(x+h)/2
 if x!=l0:
  den=10**15
  x=F((x.numerator*den+x.denominator-1)//x.denominator,den)
 if x>=cur:break
 chain.append([str(x),str(min(h,h0)),*r]);cur=x
D=dict(guard_floor=str(cur),upper=str(h0),chain=chain)
Path(out).write_text(dumps(D,indent=2)+'\n')
print(dumps(dict(visited=v,entries=len(entries),chain=len(chain),floor=str(cur),floor_approx=float(cur),total_physical_chain=cur==l0,singles=[(float(z[0]),)+z[1:]for z in sorted(single)[:12]])))
if every=='yes':
 demand=bytearray(len(m))
 for *_,i,h in chain:
  k=_[6]
  for a in range(i,i+h-k+1):demand[a]=1
 Path(out+'.demand').write_bytes(demand)
