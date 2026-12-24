"""Independent shape-mask audit. Explicit rooted digit paths, reverse CF
matrix evaluation, closed support unions. Every shape from a reachable
history is in one checked path image (last K digits or shorter root prefix).
Intermediate restrictions can only remove digit choices; final zero-digit
restriction is checked separately in both 12/23 menus."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import json,sys
chart,mask,root=map(Path,sys.argv[1:4]);K=int(sys.argv[4]);ri,rj=map(int,sys.argv[5:7]);raw=list(map(int,chart.read_text().split()));N,W,D,T,Q=raw[:5];st=[raw[5+9*i:5+9*(i+1)]for i in range(N)];ext=raw[5+9*N+W*T+1:];assert len(ext)==2*N
m=mask.read_text().splitlines();assert int(m[0])==N and len(m)==N+1
cuts=[];bits=[]
for i,row in enumerate(m[1:]):
 v=row.split();n=int(v[0]);c=list(map(int,v[1:-1]));bit=v[-1];assert len(c)==n and len(bit)==n-1 and all(a<b for a,b in zip(c,c[1:])) and c[0]==st[i][3] and c[-1]==st[i][4] and set(bit)<=set('01')and '1'in bit
 cuts.append(c);bits.append(bit)
H=[(F(x[3],Q),F(x[4],Q))for x in st];menus=list(zip(ext[:N],ext[N:]));R=json.loads(root.read_text())
def image(word,a,b):
 # Matrix for r -> 1/(r+d) on append, composing newest digit on left.
 p,q,r,s=1,0,0,1
 for d in word:p,q,r,s=r,s,p+d*r,q+d*s
 f=lambda z:(p*z+q)/(r*z+s)
 return tuple(sorted((f(a),f(b))))
def cover(i,a,b):
 assert H[i][0]<=a<=b<=H[i][1]
 point=a
 for j in range(len(bits[i])):
  if bits[i][j]=='0':continue
  l=F(cuts[i][j],Q);h=F(cuts[i][j+1],Q)
  if l<=point<=h:
   point=max(h,point)
   if point>=b:return True
 return False
# Independent direct enumeration of all 3^K legal suffixes in all states.
count=0;early=0;restricted=0;edges=0
for i,x in enumerate(st):
 for d,j in enumerate(x[:3],1):
  if j>=0:a,b=image((d,),*H[i]);assert H[j][0]<=a<=b<=H[j][1];edges+=1
 for t in menus[i]:
  if t>=0:assert H[t][0]<=H[i][0]<H[i][1]<=H[t][1] and all(u<0 or u==v for u,v in zip(st[t][:3],x[:3]))
def test(i,word,a,b):
 global restricted
 start=i
 for d in word:
  i=st[i][d-1]
  if i<0:return False
 l,h=image(word,a,b);assert cover(i,l,h),(start,word,i,l,h)
 for t in menus[i]:
  if t>=0:assert cover(t,l,h),(start,word,t,l,h);restricted+=1
 return True
for i in range(N):
 for w in product((1,2,3),repeat=K):count+=test(i,w,*H[i])
for i,w in zip((ri,rj),R['pair']):
 a,b=image(tuple(map(int,w)),F(0),F(0));assert a==b
 for k in range(K):
  for z in product((1,2,3),repeat=k):early+=test(i,z,a,b)
print(json.dumps(dict(N=N,parts=sum(map(len,bits)),K=K,edges=edges,paths=count,early_paths=early,final_menu_images=restricted,marked=sum(w.count('1')for w in bits),unmarked=sum(w.count('0')for w in bits),root_states=[ri,rj]),indent=2))
