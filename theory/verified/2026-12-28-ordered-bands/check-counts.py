from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
p=Path(__file__).resolve().parent/"bands.txt"
rows=p.read_text().splitlines()
pairs=[tuple(map(int,w.split())) for w in rows[1:]]
assert int(rows[0])==len(pairs)==14526
prior=4127328000000
miss=0; largest=0
for a,b in pairs:
    assert prior<=a<b<=4216371000000
    assert (a-4127328000000)%125000==(b-4127328000000)%125000==0
    miss=max(miss,a-prior)
    largest=max(largest,b-a)
    prior=b
miss=max(miss,4216371000000-prior)
length=Q(sum(b-a for a,b in pairs),10**12)
assert length==Q("0.03691975")
assert miss==693625000 and largest==1749000000
covered=length+Q("4.127328")-Q("4.1")+Q("4.52")-Q("4.216371")
assert covered==Q("0.36787675")
assert covered/Q(".42")==Q(1471507,1680000)
# Independent exact pressure lower bound for the full binary Cantor set.
S=Q(0)
for d in product([1,2],repeat=5):
    a,b=0,1
    for k in d:a,b=b,a+b*k
    S+=Q(1,a+b)
assert S==Q(162451897816017197,158312406030292800)>1
print(json.dumps(dict(bands=len(pairs),length=str(length),
    covered=str(covered),fraction=str(covered/Q(".42")),max_unclassified=str(Q(miss,10**12)),
    binary_weight=str(S)),indent=2))
