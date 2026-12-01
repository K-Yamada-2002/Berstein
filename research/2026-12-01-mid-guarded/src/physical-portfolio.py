"""Fixed physical prefix test using exact outward intervals and every possibly hit bin.

Reported holes are exclusions for this table/mask/menu's one-step image only.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from bisect import bisect_left,bisect_right
from functools import cache
import numpy as np
import json,sys
D=2**48
I=lambda n:(F(n),F(n))
def env(z):
 z=list(z);return min(z),max(z)
def add(x,y):return x[0]+y[0],x[1]+y[1]
def neg(x):return -x[1],-x[0]
def mul(x,y):return env(a*b for a,b in product(x,y))
def div(x,y):assert y[0]>0;return env(a/b for a,b in product(x,y))
def square(x):assert x[0]>=0;return x[0]**2,x[1]**2
def cfmat(w):
 a,b,c,d=1,0,0,1
 for q in map(int,w):a,b,c,d=b,a+b*q,d,c+d*q
 return a,b,c,d
def intersection(x,y):return x[0]<=y[1] and y[0]<=x[1]
bas,bits,chain=sys.argv[1:4]
rowid=int(sys.argv[4] if len(sys.argv)>4 else 0)
# Use the demand row's first atom by default, or an explicit table atom.
u=json.loads(Path(chain).read_text())['chain'][rowid]
lo,hi,p,q,g,k,t,offset,last=u
if len(sys.argv)>5:t=int(sys.argv[5])
meta=json.loads(Path(bas+'.json').read_text())
data=iter(Path(bas+'.dat').read_text().split())
def i():return int(next(data))
def iv():return F(i(),D),F(i(),D)
assert next(data)=='FREIMAN_DYADIC_GRAPH_V1'
S,E,L,H,T,P,_=[i() for _ in range(7)]; B=H-L+1
band=[iv() for _ in range(T)]
pairs=[(i(),i(),i())for _ in range(P)]
grid=[iv()for _ in range(B+1)]
tables=[]
for s in range(S):
 width=iv()
 parity=i(); shape=iv(); anchor=i(); n=i()
 tails=[iv() for _ in range(n)]; ex=[]
 for _ in range(E):
  j=i();ex.append(None if j==-1 else (j,i(),i(),iv(),iv(),iv(),i(),i()))
 tables.append((parity,shape,tails,anchor,ex))
assert next(data,None) is None
mask=np.fromfile(bits,dtype='u1').reshape(S*S,B,T)
U,V=divmod(g,S); roots=(p,q); X,Y=tables[U],tables[V]
A=[]
for ix,W in zip((U,V),roots):
 parity,shape,tails,anchor,tr=tables[ix]
 _,_,c,d=cfmat(W); r=F(c,d)
 assert shape[0]<=r<=shape[1] and parity==len(W)%2
 A.append((r,tails[anchor],square(add(mul(I(c),tails[anchor]),I(d)))))
rat=div(A[0][2],A[1][2]);assert grid[k-L][1]<=rat[0]<=rat[1]<=grid[k-L+1][0]
print(json.dumps(dict(root=roots,g=g,k=k,t=t,shape=[str(x[0])for x in A],ratio=list(map(float,rat)))))
@cache
def endpoints(side,j):
 s=U if side==0 else V
 parity,shape,tails,anchor,tr=tables[s]
 r,a,_=A[side]
 C,sp,_,_,_,_,x,y=tr[j]
 proto=meta['ext'][j]; word=proto if type(proto)==str else proto[0]
 aa,b,c,d=cfmat(word)
 _,_,Tch,ach,_=tables[C]; z=Tch[ach]
 fac=square(div(add(I(1),mul(I(r),a)),add(I(d+r*b),mul(I(c+r*aa),z))))
 def z_at(tail):
  if tail==anchor:return I(0)
  x=tails[tail]; q=mul(add(x,neg(a)),div(add(I(1),mul(I(r),a)),add(I(1),mul(I(r),x))))
  return neg(q) if parity else q
 return C,sp,fac,z_at(x),z_at(y)
def affine(x,y,z):return add(mul(I(1-z),x),mul(I(z),y))

target=(F(lo),F(hi))
print("target:",target)
def im(w,v):
 a,b,c,d=cfmat(w)
 return env((a*z+b)/(c*z+d) for z in v)
@cache
def physical(side,j):
 v=X if side==0 else Y; w=roots[side]
 x=v[4][j];return im(w,v[2][x[6]]),im(w,v[2][x[7]])
def band_image(a,b,h,t):
 ua,ub=physical(0,a);va,vb=physical(1,b)
 return add(I(3),add(affine(ua,ub,h),affine(va,vb,h))),add(I(3),add(affine(ua,ub,t),affine(va,vb,t)))
lo_grid=[x[0]for x in grid];hi_grid=[x[1]for x in grid]
inner=[];outer=[]
for a,b,sp in pairs:
 if X[4][a] is None or Y[4][b] is None:continue
 x,y=endpoints(0,a),endpoints(1,b)
 if sp and not(x[1] and y[1]):continue
 rho=mul(rat,div(y[2],x[2]))
 first=max(0,bisect_left(hi_grid,rho[0])-1)
 last=min(B-1,bisect_right(lo_grid,rho[1])-1)
 if first>last:continue
 child=x[0]*S+y[0];t=mask[child,first:last+1]
 cover_b=rho[0]>=grid[first][1] and rho[1]<=grid[last+1][0]
 for is_inner,flags in [(False,t.any(axis=0)),(True,t.all(axis=0))]:
  if is_inner and not cover_b:continue
  j=0
  while j<T:
   if not flags[j]:j+=1;continue
   e=j+1
   while e<T and flags[e]:e+=1
   r,s=band_image(a,b,band[j][0],band[e-1][1])
   pad=F(__import__('os').environ.get('PHYS_PAD','1e-15'))
   v,w=(r[1]+pad,s[0]-pad) if is_inner else (r[0],s[1])
   if v<=w and intersection(target,(v,w)):
    cover=(v,w,a,b,child,first,last,j,e)
    (inner if is_inner else outer).append(cover)
   j=e
def walk(items,save):
 cur=target[0];used=set(); out=[]
 while cur<target[1]:
  cc=[x for x in items if x[0]<=cur<x[1]]
  if not cc:break
  v,w,a,b,c,l,r,i,j=max(cc,key=lambda x:(x[1],-(x[6]-x[5]+1)*(x[8]-x[7]),-x[4]))
  ids={(c*B+k)*T+z for k in range(l,r+1)for z in range(i,j)}
  used|=ids
  old=cur;cur=min(w,target[1]);out.append([str(old),str(cur),a,b,c,l+L,r+L,i,j])
 full=cur==target[1]
 ans=dict(full=full,start=str(target[0]),stop=str(cur),approx_stop=float(cur),target_end=str(target[1]),pieces=len(out),seed_size=len(used))
 if full and save:
  n=np.zeros(mask.size,dtype='u1');n[list(used)]=1
  prefix=sys.argv[6] if len(sys.argv)>6 else 'physical'
  n.tofile(prefix+'.bin');Path(prefix+'.json').write_text(json.dumps(dict(root=u,exact=ans,chain=out),indent=2)+'\n')
 return ans

all_options=[]
for v,w,a,b,c,l,r,i,j in inner:
 if v<=target[0] and target[1]<=w:
  ids=[(c*B+k)*T+z for k in range(l,r+1)for z in range(i,j)]
  step=[str(target[0]),str(target[1]),a,b,c,l+L,r+L,i,j]
  all_options.append(dict(ids=ids,root=u,exact=dict(start=str(target[0]),target_end=str(target[1])),chain=[step]))
path=sys.argv[6] if len(sys.argv)>6 else 'portfolio'
Path(path+'.options.json').write_text(json.dumps(all_options,indent=2)+'\n')
mask2=np.zeros(mask.size,dtype='u1')
for z in all_options:mask2[z['ids']]=1
mask2.tofile(path+'.bin')
print(json.dumps(dict(full_one_step_choices=len(all_options),distinct_adopted=int(mask2.sum()))))
print(json.dumps(dict(inner=walk(inner,True),outer=walk(outer,False),inner_pieces_total=len(inner),outer_pieces_total=len(outer))))

