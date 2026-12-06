"""Heuristic warm mask from a wider legal grammar; no proof premise.

Maps midpoint backwards shapes and ratio bins to the old anchor coordinates.
Keep with two old type/bin neighbors as slack. Never infer nonexistence from
a removed row or from failing to close a warm start.
"""
import sys
from pathlib import Path
from roots import read
import numpy as np

old,mask,new,out=sys.argv[1:5]
om,L,H,ob,oc,os=read(old);nm,l,h,nb,nc,ns=read(new)
s,t=len(os),len(ns);B=H-L+1;b=h-l+1
assert len(ob)==len(nb)==32 and om['pitch']==nm['pitch']
oldid={tuple(k):i for i,k in enumerate(om['geometry'])}
parent=[oldid[tuple(k)] for k in nm['geometry']]
assert len(set(parent))==len(parent)
frozen=np.frombuffer(Path(mask).read_bytes(),np.uint8).reshape((s,s,B,32))
target=np.ones((t,t,b,32),np.uint8)
grid=np.array([float((x+y)/2)for x,y in oc])
ngrid=np.array([float((x+y)/2)for x,y in nc])
rho=(ngrid[:-1]+ngrid[1:])/2
theta=np.array([float((x+y)/2)for x,y in nb])
prior=[]
for i,j in enumerate(parent):
 parity=int(nm['geometry'][i][1])
 shape,a0,a1=os[j];r0,X,Y=ns[i]
 r=float((r0[0]+r0[1])/2)
 a=float((a0[0]+a0[1])/2);b0=float((a1[0]+a1[1])/2)
 x=float((X[0]+X[1])/2);y=float((Y[0]+Y[1])/2)
 def norm(h0):return (-1 if parity else 1)*(h0-a)*(1+r*a)/(1+r*h0)
 prior.append((norm(b0),norm(x),norm(y),((1+r*x)/(1+r*a))**2))
for i,j in enumerate(parent):
 a,x,y,f=prior[i]
 for k,m in enumerate(parent):
  aa,xx,yy,ff=prior[k]
  r=rho*(ff/f)
  table=np.searchsorted(grid,r,side='right')-1
  # Convert the actual corrected new physical anchor interpolation.
  V=r[:,None]
  u=(x+V*xx)*(1-theta)+(y+V*yy)*theta
  to=np.floor(32*u/(a+V*aa)).astype(np.int64)
  allowed=np.zeros_like(to,dtype=bool)
  outside=(table<0)|(table>=B)
  for dr in range(-2,3):
   rr=np.clip(table+dr,0,B-1)
   for dt in range(-2,3):
    pp=np.clip(to+dt,0,31)
    allowed |= frozen[j,m,rr[:,None],pp]>0
  target[i,k]=allowed|outside[:,None]
p=Path(out);p.write_bytes(target.tobytes())
print('old rows',int(frozen.sum()),'new ambient',int(target.size),'warm seed',int(target.sum()))
