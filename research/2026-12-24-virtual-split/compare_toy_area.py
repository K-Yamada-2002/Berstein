from collections import Counter
from fractions import Fraction as F
import json
def area(path):
 with open(path)as f:
    h=next(f).split();n=int(h[-1]);sh=int(h[-2]);keys=[int(next(f))for _ in range(n)]
    assert len(set(keys))==n and not f.read().strip()
 C=Counter()
 for k in keys:
    d=0;x=k%(1<<sh)
    while x>1:x//=4;d+=1
    assert x==1
    C[d]+=1
 return {'rows':n,'depth_counts':dict(C),'area':str(sum(F(v,2*4**d)for d,v in C.items()))}
print(json.dumps({'baseline':area('toy-sym.sym.closed'),'proactive':area('toy-virtual.sym.closed')},sort_keys=True))
