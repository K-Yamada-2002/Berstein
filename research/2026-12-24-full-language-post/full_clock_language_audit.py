#!/usr/bin/env python3
"""Independent raw suffix graph round-trip for every branching continuation.
No import of full_clock.py. Trim dead raw contexts, compare shortest
positive ordinary blocks from each reachable (graph,raw) pair to exact
forced stretches. Together with trie_audit's superset legality this binds
the branch clock language to the entire live X language from all-2.
"""
from pathlib import Path
import sys,json
from collections import deque
def main():
 bans=json.loads(Path(sys.argv[1]).read_text())['bans'];prefixes={''}|{w[:k]for w in bans for k in range(1,len(w))}
 def step(s,d):
    v=s+d
    if any(v.endswith(w)for w in bans):return None
    return max((p for p in prefixes if v.endswith(p)),key=len)
 root=''
 for d in '2'*20:root=step(root,d);assert root is not None
 seen={root};todo=[root];E={}
 for u in todo:
    V={d:step(u,d)for d in '123'};V={d:v for d,v in V.items()if v is not None};E[u]=V
    for v in V.values():
       if v not in seen:seen.add(v);todo.append(v)
 live=set(seen)
 while True:
    V={u for u in live if any(v in live for v in E[u].values())}
    if live==V:break
    live=V
 E={u:{d:v for d,v in E[u].items()if v in live}for u in live}
 assert root in E and len(E[root])>=2
 # Every live context is reachable from the all-2 root by construction.
 # Reverse reachability independently confirms one recurrent core.
 reverse={u:[]for u in E}
 for u,V in E.items():
    for v in V.values():reverse[v].append(u)
 back={root};todo=[root]
 for u in todo:
    for v in reverse[u]:
       if v not in back:back.add(v);todo.append(v)
 assert back==set(E)
 lines=iter(Path(sys.argv[2]).read_text().splitlines());N,U=map(int,next(lines).split());G=[]
 for i in range(N):
    name,a,b,pl,ph,n=next(lines).split();A=[]
    for _ in range(int(n)):
       j,w,*M=next(lines).split();A.append((int(j),w))
    G.append((name,A))
 assert next(lines,None) is None
 pairs={(0,root)};todo=[(0,root)];checks=0
 for i,u in todo:
    assert G[i][0].endswith('_all')
    blocks={}
    for j,w in G[i][1]:
       if w=='~' or not G[j][0].endswith('_all'):continue
       if w[0] not in blocks or len(w)<len(blocks[w[0]][1]):blocks[w[0]]=(j,w)
       elif len(w)==len(blocks[w[0]][1]):assert (j,w)==blocks[w[0]]
    assert set(blocks)==set(E[u])
    for d,v in E[u].items():
       w=d;visited=set()
       while len(E[v])==1:
          assert v not in visited;visited.add(v)
          (d,v),=E[v].items();w+=d
       j,x=blocks[w[0]];assert x==w,(i,u,x,w)
       if (j,v)not in pairs:pairs.add((j,v));todo.append((j,v))
       checks+=1
 assert {i for i,u in pairs}=={i for i,(name,_)in enumerate(G)if name.endswith('_all')}
 print(json.dumps({'graph':Path(sys.argv[2]).name,'live_raw_contexts':len(live),'strongly_connected':True,'reachable_branch_context_pairs':len(pairs),'shortest_block_checks':checks,'complete_root_future_language':True}))
if __name__=='__main__':main()
