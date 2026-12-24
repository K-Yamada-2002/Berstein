"""Determine the exact algebraic maximum of selected safe envelopes."""
import json,sys
from fractions import Fraction as F
from math import lcm
from exact_cap import periodic,outer,expression,equal
from scan import graph,base
from sft_envelope import reverse
from finite_type import compare
def calculate(bans):
 G=graph(bans); R=reverse(G)
 f={v:periodic(G,v) for v in G};b={v:periodic(R,v) for v in G}
 ff={v:outer(w) for v,w in f.items()};bb={v:outer(w) for v,w in b.items()}
 E=[(d+bb[v][1]+ff[u][1],v,d,u) for v,e in G.items() for d,S in e.items() for u in S]
 top=max(E);_,v,d,u=top;L,P=b[v],f[u]
 lo=d+bb[v][0]+ff[u][0];hi=top[0]
 ties=[]
 for h,s,a,t in E:
  if h<lo:continue
  assert a==d and ((equal(b[s],L) and equal(f[t],P)) or (equal(b[s],P) and equal(f[t],L)))
  ties.append([str(s),a,str(t)])
 def fmt(p):return [''.join(map(str,z)) for z in p]
 l,r=expression(L),expression(P)
 return dict(bans=bans,states=len(G),edges=len(E),lower=str(lo),upper=str(hi),cap=float(hi),exact=[str(d+l[0]+r[0]),[str(l[1]+r[1]),l[2]]] if l[2]==r[2] else [str(d+l[0]+r[0]),[str(l[1]),l[2]],[str(r[1]),r[2]]],left=fmt(L),right=fmt(P),digit=d,ties=ties)
if __name__=='__main__':
 # All nontrivial maximal masks and the cap-B-preserving main context.
 rows=list(map(json.loads,open('scan.jsonl')))
 for r in [s for s in rows if s['type']=='max']+[s for s in rows if s['type']=='test' and s['u']=='211213112' and s['mask'] in(187,191)]:
  z=calculate(r['bans']);print(json.dumps(dict(u=r['u'],mask=r['mask'],**z)),flush=True)
