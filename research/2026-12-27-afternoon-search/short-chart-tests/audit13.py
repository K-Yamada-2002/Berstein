from pathlib import Path
import sys,json
from fractions import Fraction as F
src=Path(sys.argv[1]).resolve();sys.path.insert(0,str(src/'2026-12-26-low-union-guards'))
from audit_literal import graph,distances,integer_cap,compare
p=Path(__file__).parent
C=json.load(open(p/'union13.json'))['bans'];R=json.load(open(p.parent/'shorter-union/union26.json'))['bans']
W,E,G=graph(C);hub=W.index('2'*len(W[0]));a,_=distances(E,hub);b,_=distances(G,hub);assert len(a)==len(b)==len(W)
cap=integer_cap(W,E,G);assert F(cap['upper'])<F('4.311667731')
cmp=[compare(R,C,'R26','R13'),compare(C,R,'R13','R26')]
assert cmp[0]['included'] and not cmp[1]['included']
print(json.dumps(dict(bans=C,states=len(W),edges=sum(map(len,E)),cap=cap,max_out=max(a.values()),max_back=max(b.values()),inclusion=cmp),indent=2))
