"""Strict inclusion for two compact excursion-generated SFTs, and exact cap
for the same-B variant; independent raw DP invoked separately.
"""
from pathlib import Path
from fractions import Fraction as F
import json
from switch_graph import Language,alphabet,cf_outer,cap
from finite_type import suffix_graph,compare
from exact_cap import check,periodic,expression,outer,equal
from sft_envelope import reverse
from excursions import enlarge,G0
p=Path(__file__).resolve().parent;R=json.loads((p/'excursion-small-safe.json').read_text())
for id in (33,72):
 rec=next(x for x in R if x['id']==id);bans=rec['bans'];assert set(bans)=={w[::-1]for w in bans}
 G=enlarge(rec['words']);H=suffix_graph(Language(alphabet,[tuple(map(int,w))for w in bans]));a,b,c=compare(G0,H),compare(G,H),compare(H,G0);assert a[0]and b[0]and not c[0]
 print(json.dumps(dict(id=id,old_in_new=a,excursion_in_new=b,new_in_old=c,strict_witness=''.join(map(str,c[1])),reversal_closed=True)),flush=True)
 if id==72:check(H,reverse(H),'10-local 19-ban compact excursion SFT')
 else:
  rev=reverse(H);L=(tuple(map(int,'112113121233')),tuple(map(int,'1323')));P=(tuple(map(int,'121233')),tuple(map(int,'1323')))
  e1,e2=expression(L),expression(P);assert e1[2]==e2[2]==10 and 3+e1[0]+e2[0]==F(1402196390,325041723) and e1[1]+e2[1]==F(-269621,325041723)
  reflo=3+outer(L)[0]+outer(P)[0];refhi=3+outer(L)[1]+outer(P)[1];assert refhi<F('4.3113')
  strict=0;ties=[]
  for v,E in H.items():
   for digit,S in E.items():
    for u in S:
     left,right=periodic(rev,v),periodic(H,u)
     if digit+outer(left)[1]+outer(right)[1]<reflo:strict+=1
     else:
      assert digit==3 and ((equal(left,L)and equal(right,P))or(equal(left,P)and equal(right,L)))
      ties.append([str(v),digit,str(u),left,right])
  assert len(ties)==2
  print(json.dumps(dict(label='9-local 19-ban compact excursion SFT',states=len(H),strict_edges=strict,tied_edges=len(ties),ties=ties,max_expression=['1402196390','-269621','10','325041723'],cap_lower=str(reflo),cap_upper=str(refhi))),flush=True)
 (p/f'compact-{id}.json').write_text(json.dumps(dict(n=rec['n'],symmetric=True,bans=bans),indent=2))
