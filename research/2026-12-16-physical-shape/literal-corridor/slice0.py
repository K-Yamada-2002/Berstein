"""Discovery on physically realized old g251 / bin -106 / slice 0.
Floating point only schedules candidate arms; bin/slice and reported
exclusions are certified by rational tests and lattice outward bounds.
"""
from corridor import *
from bisect import bisect_right,bisect_left
from fractions import Fraction as F
from itertools import product
import math,sys

PITCH=F(509,500)
SMIN=float(PITCH)**(-1696/16)
SMAX=float(PITCH)**(-1695/16)
WIN=tuple(map(lattice,("4.34350056","4.3437003")))

def candidates(w,par,n):
 q=[(w,context(w),matrix(w))]
 ans=[]
 while q:
  W,s,m=q.pop()
  a,b,c,d=m
  if len(W)%2==par and s=="111":
   anchor=tail(s,not bool(par),64)
   e=arm(W,s,m,64)
   if 3*S+e.ends[0]+lattice('.5')<=WIN[1]:
    ans.append(((c*(sum(anchor)/2/S)+d),e))
  if len(W)<n:
   q.extend((W+j,t,step(m,int(j))) for j,t in D[s])
 return sorted(ans,key=lambda x:x[0])

def denom(arm):
 _,_,c,d=arm.mat
 z=tail(arm.state,len(arm.word)%2==0,64)
 return F(c*z[0]+d*S,S),F(c*z[1]+d*S,S)

def exact_ratio(a,b):
 A,B=denom(a),denom(b)
 l=(A[0]/B[1])**2;h=(A[1]/B[0])**2
 return PITCH**-1696<l**16<h**16<PITCH**-1695

def atom(a,b,j):
 l,u,v,h=heights(a,b)
 return ((64-j)*u+j*h+63)//64,((63-j)*l+(j+1)*v)//64

def test(a,b,j,desired='2e-22'):
 lo,hi=atom(a,b,j)
 lo=max(lo,WIN[0]);hi=min(hi,WIN[1])
 if lo>=hi:return None,0
 d=(len(a.word)+6,len(b.word)+6)
 try:
  c,x=scan((a.word,b.word),None,(dec(lo),dec(hi)),d,
    limit=170000,width=0)
 except RuntimeError:return None,1
 xs=union(((l,h) for l,_,_,h,_,_ in x),lo,hi)
 if not xs:
  targets=sorted(set((a,b) for l,_,_,h,_,_ in x
                      for a,b in ((l,l),(h,h))))
  if len(targets)<2:return None,0
  gaps=sorted(((b[0]-a[0],(b[0]+a[0])//2) for a,b in zip(targets,targets[1:])
              if lo<=a[0]<b[0]<=hi),reverse=True)[:8]
  deeper=(len(a.word)+13,len(b.word)+13)
  for gap,m in gaps:
   e=max(lattice(desired),gap//1000)
   band=(dec(m-e),dec(m+e))
   try:rr,tt=scan((a.word,b.word),None,band,deeper,limit=25000,width=e//4)
   except RuntimeError: continue
   if not tt:
    return dict(left=a.word,right=b.word,atom=j,band=band,
      negative_nodes=rr["nodes"],depth=deeper,pilot="midpoint"),0
  return None,0
 p,q=max(xs,key=lambda t:t[1]-t[0])
 inset=lattice(desired)
 if q-p<4*inset:return None,0
 band=(dec(p+inset),dec(q-inset))
 # Negative check on the entire sub-band independently of projection union code.
 c0,x0=scan((a.word,b.word),None,band,d,limit=170000)
 assert not x0
 return dict(left=a.word,right=b.word,atom=j,band=band,negative_nodes=c0["nodes"],depth=d),0

def main():
 cap=int(sys.argv[1]) if len(sys.argv)>1 else 15
 L=candidates(ROOT[0],1,cap);R=candidates(ROOT[1],0,cap)
 X=[x for x,_ in R];pairs=[]
 for x,a in L:
  for y,b in R[bisect_left(X,x/math.sqrt(SMAX)):bisect_right(X,x/math.sqrt(SMIN))]:
   l,_,_,h=heights(a,b)
   if h<WIN[0] or l>WIN[1]:continue
   if not exact_ratio(a,b):continue
   pairs.append((a,b))
 print('exact pairs',len(pairs),'arms',len(L),len(R),flush=True)
 for j in (36,50):
  n=0; cap=0; found=[]
  for a,b in sorted(pairs,key=lambda x:(max(len(x[0].word),len(x[1].word)),x[0].word,x[1].word))[:24]:
   if not atom(a,b,j)[0]<atom(a,b,j)[1]:continue
   r,c=test(a,b,j)
   cap+=c;n+=1
   if r:found.append(r)
  print(json.dumps(dict(atom=j,tried=n,capped=cap,found=found[:5],count=len(found))),flush=True)
if __name__=="__main__":main()
