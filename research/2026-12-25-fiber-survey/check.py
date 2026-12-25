#!/usr/bin/env python3
"""Exact replay of all 25 rational upper dimension bounds.
Frozen rational exponents and ban lists; no floating search."""
import sys,json
from fractions import Fraction as F
from pathlib import Path
from fiber import graph,history_graph,pressure,hit,weight,hull as ratio_hull
from fiber_context_blocks import build,certify
from fiber_alt_history import expand,factor
import gc
FREE=F(1,4),F(4,5)
def bound(w):
 l,h=FREE
 for d in reversed(w):l,h=1/(int(d)+h),1/(int(d)+l)
 return l
def audit_bans(q,bans):
 assert set(bans)=={w[::-1]for w in bans}
 assert len(set(bans))==len(bans)
 for w in bans:
  assert any(w[i]=='3'and 3+bound(w[:i][::-1])+bound(w[i+1:])>q
             for i in range(len(w))), (q,w)
def run(path,mode):
 rows=json.loads(Path(path).read_text())
 a,b=F('4.29'),F('4.31189')
 expected={F(p,n)for n in range(1,61)for p in range((a*n).__ceil__(),(b*n).__floor__()+1)}
 assert len(rows)==len(expected)==25
 results=[]
 for r in rows:
  q=F(r['q']);assert q in expected;expected.remove(q)
  bans=r['bans'];s=F(r['pressure']['power']);m=r['history'];audit_bans(q,bans)
  if mode=='original':
   B,stats=graph(q,bans,('',''),500000)
   assert {k:v for k,v in stats.items()if k!='gradient_K'}==r['base']
   H=history_graph(B,m,500000)
   cert=pressure(H,s,True,500)
   assert cert==r['pressure']and cert.get('min_slack')
   results.append(dict(q=str(q),base=stats,history=m,pressure=cert))
  elif mode=='alternate':
   B,ctx,stats=build(q,bans,('',''),500000)
   H=expand(B,ctx,m,s,True,500000)
   cert=certify(H,s,True);assert cert.get('min_gap'),(q,s,cert)
   results.append(dict(q=str(q),base=stats,history=m,vertices=len(H),power=str(s),pressure=cert))
  else:raise RuntimeError(mode)
  hit.cache_clear();weight.cache_clear();ratio_hull.cache_clear();factor.cache_clear();gc.collect()
  print('checked',q,s,file=sys.stderr,flush=True)
 assert not expected
 return dict(mode=mode,checked=len(results),max_power=str(max(F(r['pressure']['power'])for r in rows)),results=results)
if __name__=='__main__':print(json.dumps(run(sys.argv[1],sys.argv[2]),indent=2))
