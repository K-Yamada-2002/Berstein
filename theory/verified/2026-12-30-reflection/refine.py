"""Exact finite branch diagnostics for the remaining six low-parity rational endpoint cases.
A finite accepted outgoing word improves an upper bound; a fully exhausted
incoming search proves a lower bound; depth/visit cap is NOT infeasibility."""
import sys,heapq,json,time
from pathlib import Path
from math import isqrt
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
from checks import D,UP,FLOORS,SCALE,past,bound,starts,reverse,ceil_cap,floor_cap
from arithmetic import heights
P=['11311231','122132333132','12233132','13313231','21323133','2231223123']
def outgoing(p,tab):
 i0,s0=UP[p]; hi0=bound(past(p,i0),s0,1);best=hi0;bi,bs=i0,s0
 # Fix priority by necessary lower bound. Every accepted upper candidate
 # uses exactly the already reviewed all-3 ending and old-site guard.
 heap=[]; visits=0;maxlen=0; counter=0
 for i,w,s in starts(p,0):
  h=bound(w,s,0)
  if h<best:heapq.heappush(heap,(h,len(s),i,s,w))
 while heap and visits<40000:
  h,n,i,s,w=heapq.heappop(heap)
  if h>=best:continue
  visits+=1;maxlen=max(maxlen,n)
  for v in (s,s+'2'*10):
   t=bound(w,v,1)
   if t<best:best,bi,bs=t,i,v
  if n==28:continue
  for d in '123':
   v=s+d;t=bound(w,v,0)
   if t<best:heapq.heappush(heap,(t,n+1,i,v,w))
 return dict(old_cap=ceil_cap(hi0),new_cap=ceil_cap(best),raw=best,phase=bi,word=bs,visits=visits,queued=len(heap),out_depth=maxlen,table_cap=ceil_cap(tab[p][1]))
def inward(p,cap,depth=34,limit=150000):
 # all first mismatches of the reversal; no low-parity hypothesis on inward branch.
 stk=list(starts(reverse(p),0));n=0;deep=0
 while stk:
  i,w,s=stk.pop();n+=1;deep=max(deep,len(s))
  if SCALE*bound(w,s,0)>D*cap:continue
  if len(s)==depth or n>=limit:return False,n,deep,s
  stk.extend((i,w,s+d)for d in '123')
 return True,n,deep,''
def floor_refine(p,upper):
 # b >= period max + epsilon. a > cap if every incoming branch is
 # impossible. Start at the already proved floor (if any); binary
 # search the finite tree rejection threshold below outward cap.
 lo=FLOORS.get(p,0)
 # lower cap for proof can start at 4.0 (trivial a>=4.1); both exact.
 lo=max(lo,4100000000000); hi=upper
 exact,vis,dep,word=inward(p,hi)
 if exact:return dict(floor=hi,excluded=True,last_nodes=vis,in_depth=dep,trial_count=1)
 best_nodes=0;best_dep=0;trials=1
 while hi-lo>1:
  mid=(lo+hi)//2
  exact,vis,dep,word=inward(p,mid);trials+=1
  if exact:lo=mid;best_nodes=vis;best_dep=dep
  else:hi=mid
 return dict(floor=lo,excluded=False,last_nodes=best_nodes,in_depth=best_dep,trial_count=trials)
if __name__=='__main__':
 tab={p:(int(a),int(b))for p,a,b in map(str.split,(Path(sys.argv[1])/'periods.txt').read_text().splitlines())}
 for p in P:
  a=outgoing(p,tab)
  b=floor_refine(p,min(a['new_cap'],a['table_cap']))
  g,m,_=heights(p)
  period_floor=floor_cap(max(tab[p][0],isqrt(g*D*D)//m+D//10000))
  print(json.dumps(dict(period=p,period_floor=period_floor,**a,**b)),flush=True)
