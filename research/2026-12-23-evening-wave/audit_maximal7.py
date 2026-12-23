"""Independent exact audit of a candidate greatest recurrent 7-word language.
All new paths between vertices of the candidate are enumerated without a
length cutoff (interior vertices distinct). Check every negative witness by
raw k-window membership and continued fractions, without importing discovery.
"""
from itertools import product
from fractions import Fraction as F
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import json,sys
p=Path(sys.argv[1]);j=json.loads(p.read_text());B=j['bans'];assert set(B)=={w[::-1]for w in B};T=F(j['target']);k=j['k'];n=k-1
raw=lambda l:map(''.join,product('123',repeat=l))
E={w for w in raw(k)if all(b not in w for b in B)};V={w[:-1]for w in E};assert V=={w[1:]for w in E};assert len(E)==j['edges'];NEW=set(raw(n))-V
allnew=defaultdict(list)
for w in raw(k):
 if w not in E:allnew[w[:-1]].append(w)
# Backward enumeration from exits to a known vertex, unlike discovery.
reverse=defaultdict(list)
for u,ws in allnew.items():
 for w in ws:reverse[w[1:]].append(w)
paths=set();longest=0
for v in V:
 todo=[(v,(),frozenset())]
 while todo:
  a,path,seen=todo.pop()
  for w in reverse[a]:
   x=w[:-1];q=path+(w,)
   if x in V:
    longest=max(longest,len(q));paths.add(frozenset(q+tuple(w[::-1]for w in q)))
   elif x not in seen:todo.append((x,q,seen|{x}))
receipts={frozenset(x['add']):x for x in j['rejections']};assert len(receipts)==len(j['rejections']);assert paths==set(receipts)
def cf(w):
 lo,hi=F(0),F(1)
 for d in map(int,w[::-1]):lo,hi=1/(d+hi),1/(d+lo)
 return lo,hi

def extension(w,C):
 for i in range(74):
  choices='123' if len(w)%2==0 else '321'
  d=next(d for d in choices if w[-n:]+d in C)
  w+=d
 return w

minimum=F(10);witnesses=0
for a,x in receipts.items():
 assert 'witness' in x and F(x['lower'])>T
 l,r=x['witness'];assert len(l)==len(r)==n;C=E|a
 L,R=extension(l,C),extension(r,C);center=L[::-1]+'3'+R
 assert all(center[i:i+k]in C for i in range(len(center)-k+1))
 lo=3+cf(L)[0]+cf(R)[0];assert lo>T
 minimum=min(minimum,lo);witnesses+=1
# Independent full enumeration of central windows for the safe candidate.
# Every exact admissible height with central digit 3 must lie in one of
# these windows; extrema for the independent external arms are greedy.
@lru_cache(None)
def e(w):return cf(extension(w,E))
maxhi=F(18,5);maxlo=F(18,5);windows=0;arg=None
for l in sorted(V):
 if l+'3' not in E:continue
 # Read the left context in tape order, then the central 3, then six digits.
 stack=[(l+'3','')];left=e(l[::-1])
 while stack:
  s,r=stack.pop()
  if len(r)==n:
   right=e(r);lo=3+left[0]+right[0];hi=3+left[1]+right[1]
   if hi>maxhi:maxhi=hi;arg=(l[::-1],r)
   maxlo=max(maxlo,lo);windows+=1
  else:
   for d in '123':
    if s[-n:]+d in E:stack.append((s+d,r+d))
assert maxlo<=maxhi<T
# Reachability check: every candidate vertex lies in the same SCC as all-2.
def reach(reverse=False):
 a={'2'*n}
 while True:
  b=a|{(w[:-1]if reverse else w[1:])for w in E if (w[1:]if reverse else w[:-1])in a}
  if len(b)==len(a):return a
  a=b
assert reach()==reach(True)==V
print(json.dumps(dict(edge_count=len(E),vertices=len(V),outside_vertices=len(NEW),paths=len(paths),longest_path=longest,negative_witnesses=witnesses,minimum_negative_lower=str(minimum),minimum_negative_decimal=float(minimum),safe_windows=windows,safe_lower=str(maxlo),safe_upper=str(maxhi),safe_upper_decimal=float(maxhi),argmax=arg),indent=2))
