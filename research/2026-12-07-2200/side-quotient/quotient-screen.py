"""Exact bisimulation preserving all side geometry and labeled move entries."""
from pathlib import Path
import json,sys
def read(base):
 levels=Path(base+'.dat').read_text().splitlines()
 key=levels[0].split();n,e,L,H,T,P=map(int,key[1:7]);m=json.load(open(base+'.json'))
 j=1+T+P+H-L+2;full=levels[1:j]
 data=[]
 for s in range(n):
  z=int(levels[j+1].split()[-1]);k=j+2+z
  head=tuple(levels[j:k]);ts=[]
  for l in levels[k:k+e]:
   if l=='-1':ts.append(None)
   else:
    a,b=l.split(maxsplit=1);ts.append((int(a),b))
  j=k+e
  data.append((head,ts))
 assert j==len(levels) and len(data)==n
 return key,full,data,m
def refine(seq):
 D={};return [D.setdefault(k,len(D)) for k in seq]
def quotient(base):
 h,f,d,m=read(base)
 n=len(d);Q=refine([v[0] for v in d])
 rounds=[len(set(Q))]
 while 1:
  new=refine([(q,tuple(None if a is None else (Q[a[0]],a[1])for a in v[1]))for q,v in zip(Q,d)])
  if new==Q:break
  Q=new;rounds.append(len(set(Q)))
 assert max(Q)+1==rounds[-1]
 blocks=[[j for j in range(n)if Q[j]==k]for k in range(rounds[-1])]
 # Every equivalence class is exactly congruent, not just bisimilar
 # up to alphabet restarts: ordered extension labels are preserved.
 for a in range(n):
  b=blocks[Q[a]][0]
  assert d[a][0]==d[b][0] and len(d[a][1])==len(d[b][1])
  for x,y in zip(d[a][1],d[b][1]):
   assert (x is None and y is None) or (x is not None and y is not None and Q[x[0]]==Q[y[0]] and x[1]==y[1])
 return dict(source=base,old_states=n,rounds=rounds,new_states=len(blocks),
      eliminated_geometry_pairs=n*n-len(blocks)**2,
      largest_class=max(map(len,blocks)),merged_classes=[a for a in blocks if len(a)>1])
if __name__=='__main__':
 for base in sys.argv[1:]:
  print(json.dumps(quotient(base),separators=(',',':')))
