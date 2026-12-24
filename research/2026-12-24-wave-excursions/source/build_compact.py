"""Recreate the two small SFT envelopes from fixed synchronized excursions."""
import json
from pathlib import Path
from switch_graph import Language,alphabet,cap
from finite_type import suffix_graph,min_absent
from sft_envelope import reverse
from excursions import enlarge,G0,threshold
p=Path(__file__).resolve().parent
expected=json.loads((p/'excursion-small-safe.json').read_text());out=[]
for item in expected:
 G=enlarge(item['words']);n=item['n']
 _,absent,_=list(min_absent(G,n))[-1];S=set(absent);words=[w for w in absent if w[::-1]in S];bans=[''.join(map(str,w))for w in words];assert bans==item['bans']
 H=suffix_graph(Language(alphabet,words));l,h,e,w=cap(H,reverse(H));assert h<threshold and (len(H),e,str(l),str(h))==(item['states'],item['edges'],item['lower'],item['upper'])
 out.append(dict(id=item['id'],n=n,bans=len(bans),states=len(H),edges=e,cap_lower=str(l),cap_upper=str(h)))
print(json.dumps(out))
