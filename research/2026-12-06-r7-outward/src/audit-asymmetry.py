import json,sys
from fractions import Fraction as Q
from pathlib import Path
d=json.loads(Path(sys.argv[1]).read_text())
a,b=d['outward_factors'];W=d['bans'];x=W[-1]
assert x!=x[::-1] and d['reverse_present']==x[::-1] and x[::-1] in a
assert a.startswith('11133') and b.startswith('12132')
assert all(set(w)!={'2'} for w in W)
radius=max(map(len,W))
assert all(v not in w+'2'*radius for v in W for w in [a,b])
def ev(w,x):
 for d in reversed(w):x=1/(int(d)+x)
 return x
X,Y=[sorted(ev(w,t) for t in [Q(1,4),Q(4,5)])for w in [a,b]]
l,h=map(Q,d['verified_central_bracket'])
assert Q('4.37347670336')<l<3+X[0]+Y[0]<=3+X[1]+Y[1]<h<Q('4.3734768351665')
print('Exact asymmetric-tail witness in the newly certified target')
