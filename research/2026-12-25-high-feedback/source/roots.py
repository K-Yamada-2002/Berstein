#!/usr/bin/env python3
from macro_exact import *
import argparse,bisect,heapq
def roots(graph,mask,bans,low,high,depth,limit):
 S,ga=readgraph(graph,bans);A,Q,Z,q0,M=bins(mask);assert len(S)==A
 _,B,R,_=S[0]
 qcuts=[q0+(1-2*q0)*F(k,Q) for k in range(Q+1)]
 # all-2 root from raw longest prefix; at least enough trailing 2s to synchronize
 P={''}|{w[:i]for w in bans for i in range(1,len(w))}
 def step(s,d):
  t=s+d
  if any(t.endswith(w)for w in bans):return None
  return max((w for w in P if t.endswith(w)),key=len)
 root=''
 for x in '2'*40:root=step(root,x)
 def state(w):
  s=root
  for x in w:
   s=step(s,x)
   if s is None:return None
  return s
 # We can use any binary prefix ending in root, but shape must fit actual chart state0.
 rows=[]
 for n in range(6,depth+1):
  for w in map(''.join,itertools.product('12',repeat=n)):
   if not w.endswith('222') or state(w)!=root:continue
   T=matrix(w);r=val(tr(T),0)
   if not R[0]<=r<=R[1]:continue
   a,b=sorted(val(T,x)for x in B);rows.append((w,a,b,r,n%2))
 rows.sort(key=lambda t:t[1]);mins=[float(a)for _,a,b,_,e in rows]
 maxw=max(float(b-a)for _,a,b,r,e in rows);lowF,highF=map(float,(low,high))
 H=[];serial=0;checked=0
 for u,a,b,r,e in rows:
  L=bisect.bisect_left(mins,lowF-3-float(b)-maxw-1e-12);R1=bisect.bisect_right(mins,highF-3-float(a)+1e-12)
  for v,c,d,t,f in rows[L:R1]:
   if u>v:continue
   checked+=1
   lo=3+a+c;hi=3+b+d
   if hi<=low or lo>=high:continue
   q=(d-c)/(hi-lo)
   if not qcuts[0]<=q<=qcuts[-1]:continue
   qidx=min(Q-1,bisect.bisect_right(qcuts,q)-1);s=e^f
   row=s*Q+qidx
   if not any(M[row]):continue
   for zl,zh in runs(M[row]):
    if e:zi,zj=Z-zh,Z-zl
    else:zi,zj=zl,zh
    v0=lo+(hi-lo)*F(zi,Z);v1=lo+(hi-lo)*F(zj,Z)
    l=max(v0,low);h=min(v1,high)
    if h<=l:continue
    # select one whole lattice cell after clipping target.
    if not e:
     zlo=max(zl,-(-((l-lo)*Z/(hi-lo)).numerator//((l-lo)*Z/(hi-lo)).denominator))
     zhi=min(zh,((h-lo)*Z/(hi-lo)).numerator//((h-lo)*Z/(hi-lo)).denominator)
    else:
     x=(hi-h)*Z/(hi-lo);y=(hi-l)*Z/(hi-lo)
     zlo=max(zl,-(-x.numerator//x.denominator));zhi=min(zh,y.numerator//y.denominator)
    if zlo>=zhi:continue
    # exact central cell range; rank longest, larger supporting run.
    mid=(zlo+zhi)//2;z=min(zhi-1,mid)
    ll=lo+(hi-lo)*F(Z-z-1 if e else z,Z);hh=lo+(hi-lo)*F(Z-z if e else z+1,Z)
    assert low<=ll<hh<=high and M[row][z]
    data=dict(left=u,right=v,row=row,q=str(q),z=z,active_run=[zl,zh],target=[str(ll),str(hh)],target_decimal=list(map(float,(ll,hh))),shape=[str(r),str(t)])
    score=float(hh-ll)*(1+min(20,zhi-zlo)/100);serial+=1;heapq.heappush(H,(score,serial,data))
    if len(H)>limit:heapq.heappop(H)
 out=dict(graph=hsh(graph),mask=hsh(mask),prefixes=len(rows),checked_pairs=checked,roots=[x[2]for x in sorted(H,reverse=True)])
 print(json.dumps(out,indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('graph');p.add_argument('mask');p.add_argument('bans');p.add_argument('lo');p.add_argument('hi');p.add_argument('--depth',type=int,default=10);p.add_argument('--limit',type=int,default=20);a=p.parse_args()
 roots(a.graph,a.mask,json.load(open(a.bans))['bans'],F(a.lo),F(a.hi),a.depth,a.limit)
