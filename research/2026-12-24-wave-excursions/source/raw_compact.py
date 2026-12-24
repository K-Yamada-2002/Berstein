"""Independent all-length containment and safe-cap audit of 19-ban charts."""
import json
from pathlib import Path
from independent_switch import raw_graph,check
p=Path(__file__).resolve().parent
old=json.loads((p/'safe-envelope-9-sym.json').read_text())['bans'];A,_=raw_graph(0,old)
def accepts(G,w):
 S=set(G)
 for x in map(int,w):S={u for s in S for u in G[s].get(x,())}
 return bool(S)
for id,w in ((33,'21131212'),(72,'211213112')):
 r=json.loads((p/f'compact-{id}.json').read_text());H,R=raw_graph(0,r['bans'])
 assert all(not accepts(A,v)for v in r['bans']);assert set(r['bans'])=={v[::-1]for v in r['bans']}
 assert accepts(H,w) and not accepts(A,w)
 print(json.dumps(dict(id=id,strict_witness=w,reversal_closed=True,all_new_bans_absent_in_old=True,**check(H,R,24))),flush=True)
