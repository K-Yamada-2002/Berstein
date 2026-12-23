"""Independent verification of exact monotone-search classification.
No project arithmetic imports. Verifies saved unsafe periodic witnesses
and the five safe languages by raw memory-seven graph, proves coverage
of 2^12 masks combinatorially, tests actual language strict additions.
"""
from fractions import Fraction as F
from audit_six import A,F4,F6,words,legal,cf_box,matrix_value
from pathlib import Path
import json
D=json.loads(Path('opt-8-4.275.json').read_text()); L=D['length']; CAP=F(D['cap'])
orbits=sorted({min(w,w[::-1])for w in words(L)if legal(w,F4)and not legal(w,F6)})
assert orbits==D['orbits']
def bans(mask):return F4|{x for j,w in enumerate(orbits)if mask>>j&1 for x in(w,w[::-1])}
def raw_graph(B,m):
 S={w for w in words(m)if legal(w,B)}
 E={w:{d:(w+d)[-m:]for d in A if legal(w+d,B)}for w in S}
 assert all(set(row.values())<=S for row in E.values())
 while True:
  T={s for s in S if any(t in S for t in E[s].values())}&{t for s in S for t in E[s].values() if t in S}
  if T==S:break
  S=T
 E={s:{d:t for d,t in E[s].items()if t in S}for s in S}
 assert S and all(E.values())
 # Assert strong connectivity of the two-sided relevant graph.
 for reverse in (False,True):
  found={min(S)}
  while True:
   new=found|({s for s in S if set(E[s].values())&found}if reverse else {t for s in found for t in E[s].values()})
   if new==found:break
   found=new
  assert found==S
 return S,E
records={a['mask']:a for a in D['certificate']}
valid=set(D['maximal_masks'])
# Independent unsafe witnesses. Infinite legality follows from checking
# enough copies on both ends that every periodic transition is included.
for n,a in records.items():
 if a['safe']:
  continue
 B=bans(n)
 (s,p),(t,q)=a['witness']
 left=s+p*max(L,30);right=t+q*max(L,30)
 seq=left[::-1]+'3'+right
 assert legal(seq,B)
 lo,hi=cf_box(left);u,v=cf_box(right)
 assert 3+lo+u>CAP
 hit={j for j,w in enumerate(orbits)if w in seq or w[::-1]in seq}
 assert hit==set(a['hit']) and not any(n>>j&1 for j in hit)
# Every mask either contains a safe forbidden set or still admits a
# concrete unsafe witness from a subset of its forbidden set.
unsafe=[]
for n in range(2**len(orbits)):
 if any(n&m==m for m in valid):continue
 hit=[i for i,r in records.items()if not r['safe'] and i&n==i and all(not n>>j&1 for j in r['hit'])]
 assert hit,n
 unsafe.append(n)
out=[]
for n in sorted(valid):
 B=bans(n);states,E=raw_graph(B,L-1)
 ends={}
 for s in states:
  seq=s; seen={}
  while (seq[-(L-1):],len(seq)%2)not in seen:
   seen[seq[-(L-1):],len(seq)%2]=len(seq)
   seq+=max(E[seq[-(L-1):]]) if len(seq)%2 else min(E[seq[-(L-1):]])
  k=seen[(seq[-(L-1):],len(seq)%2)]
  stem,period=seq[:k],seq[k:]
  end=cf_box(stem+period*70)
  ends[s]=(end,stem,period)
 # S6's known maximizing word occurs in all these languages. This gives
 # a rigorous lower bound. Only compare candidate pairs with higher upper.
 z='1112132'+'3132'*70
 lo,hi=cf_box(z)
 best=3+2*lo
 order=sorted(states,key=lambda s:ends[s][0][1],reverse=True)
 win=[]
 for l in order:
  x=ends[l][0][1]
  if 3+x+ends[order[0]][0][1]<best:break
  for r in order:
   y=ends[r][0][1]
   if 3+x+y<best:break
   if legal(l[::-1]+'3'+r,B):win.append((l,r))
 assert win
 for l,r in win:
  al,bl=matrix_value(*ends[l][1:],10)
  ar,br=matrix_value(*ends[r][1:],10)
  assert 3+al+ar==F(80,18) and bl+br==F(-1,18),(n,l,r)
 # Actual 8-words (rather than local syntactic ban list) reveal possible
 # equal languages. Strong connectivity ensures every edge occurs.
 same={s+d for s in states for d in E[s] if not legal(s+d,F6)}
 # Construct a periodic strict-inclusion witness when nonempty.
 witness=None
 if same:
  from collections import deque
  w=min(same);u,v=w[:-1],w[1:]
  Q=deque([(v,'')]);seen={v}
  while Q:
   s,extra=Q.popleft()
   if s==u:
    witness=w[-1]+extra;break
   for d,t in E[s].items():
    if t not in seen:seen.add(t);Q.append((t,extra+d))
  assert witness and legal(witness*L,B) and not legal(witness*L,F6)
 actual=sorted(s+d for s in states for d in E[s])
 out.append(dict(mask=n,states=len(states),winners=win,maximum='(80-sqrt(10))/18',actual_words=len(actual),additional_words=len(same),strict_witness=witness))
# Remove redundant masks representing included languages; actual word sets
# characterize a length-eight SFT exactly.
print(json.dumps(dict(total_masks=2**len(orbits),unsafe_masks=len(unsafe),safe_masks=2**len(orbits)-len(unsafe),safe_minimal_masks=list(sorted(valid)),results=out),indent=2))
