import sys,json
sys.path.insert(0,'../../theory/verified/2026-12-26-all-path-gap-sieve')
from all_paths import graph
num=0
for l in open('rank_graphs.jsonl'):
 r=json.loads(l); (rev,g),_=graph(set(r['bans']))
 S=sorted(g);d={s:i for i,s in enumerate(S)}
 G=[[[int(a),d[v]] for a,v in g[s]] for s in S]
 assert G==r['fw'],(r['bans'],G,r['fw'])
 num+=1
print(num,'independent automata exact adjacency match')
