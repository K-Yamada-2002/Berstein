"""Independent finite words and tableaux check for a W25 refined suffix monitor."""
from pathlib import Path
from collections import deque
import json,sys
orig,new=sys.argv[1:]
def read(stem):
 D=Path(stem+'.dat').read_text().splitlines()
 k,e,l,h,t,p=map(int,D[0].split()[1:7]); j=1+t+p+h-l+2
 out=[]; common=D[1:j]
 for i in range(k):
  m=int(D[j+1].split()[-1]); data=D[j:j+2+m]
  j+=2+m
  out.append((data,[tuple(map(int,d.split())) for d in D[j:j+e]]))
  j+=e
 assert j==len(D)
 return common,out,json.load(open(stem+'.json'))
p,A,M=read(orig);q,B,N=read(new)
assert p==q and M['ext']==N['ext']
P=[tuple(c)for c in M['geometry']]
x=N['additional_bans'];y=M['forbidden']
part=N['copied_base_states'];v=int(len(P[0][2]))
# Independently build full simultaneous product graph for canonical longest legal
# suffixes of both languages, using singleton suffix prototypes, all digit edges,
# two starting parities, and suffix/legal checks at each edge.
Q1={w[:k] for w in y for k in range(len(w))}
Q2={w[:k] for w in x for k in range(len(w))}
def first(S,w):return next(t for t in sorted(S,key=lambda t:(-len(t),t)) if w.endswith(t))
def allowed(w,E):return all(u not in w for u in E)
S={g:set() for g in P}; pending=deque([('',0,'',''),('',1,'','')]);seen=set(pending)
while pending:
 a,e,h,k=pending.popleft();g=a,e,h
 if g in S:S[g].add(k)
 for digit in '123':
  if allowed(a+digit,y) and allowed(k+digit,x):
   nxt=first(Q1,a+digit),1-e,(h+digit)[-v:],first(Q2,k+digit)
   if nxt not in seen:seen.add(nxt);pending.append(nxt)
def labels(j):
 a,s=part[j]
 t=S[P[a]]-set(N.get("unallowed_terminal_contexts",[]))
 assert s is None or s in t
 return t if s is None else {s}
cnt=0; redirects=0; fine=0
for j,((orig_index,tag),(data,rows)) in enumerate(zip(part,B,strict=True)):
 old,ed=A[orig_index]; assert data==old
 for k,W in enumerate(M['ext']):
  if rows[k]==(-1,):continue
  new_dst,*coeff=rows[k];old_dst,*other=ed[k]
  assert coeff==other and part[new_dst][0]==old_dst
  if k==0:assert j==new_dst and W==''
  es=labels(j);ds=labels(new_dst)
  assert es
  assert all(allowed(z+W,x) and first(Q2,z+W) in ds for z in es)
  if tag is not None:fine+=1
  if part[new_dst][1] is not None:redirects+=1
  cnt+=1
print(json.dumps(dict(states=len(B),product_states=len(seen),proved_edges=cnt,fine_source_edges=fine,fine_destination_edges=redirects)))
