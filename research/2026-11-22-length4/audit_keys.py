"""Independent finite partition audit. All longer legal histories are represented
by their legal suffix of length 4 or 5 according to parity, since matching
proper forbidden prefixes has length at most four."""
from collections import defaultdict
from itertools import product
import json,sys
for name in sys.argv[1:]:
    m=json.load(open(name))
    digits='123'
    bad=tuple(''.join(map(str,x)) for x in m['forbidden'])
    assert all(len(w)==5 and w==w[::-1] and w[0]!='2' and w[-1]!='2' and '22' not in w for w in bad)
    prefixes=set(w[:i] for w in bad for i in range(5))
    def legal(w): return all(b not in w for b in bad)
    def full(w): return max((p for p in prefixes if w.endswith(p)),key=len)
    def key(w): return len(full(w)),len(w)%2,w[-2:]
    state=defaultdict(set)
    histories=0
    for n in range(2,6):
        for w in map(''.join,product(digits,repeat=n)):
            if legal(w):
                state[key(w)].add(full(w))
                histories+=1
    keys=[(a,b,''.join(map(str,c))) for a,b,c in m['keys']]
    assert set(keys)==set(state) and len(keys)==len(state)
    assert all(len(s)==1 for s in state.values())
    assert all(key(''.join(map(str,w)))==k for k,w in zip(keys,m['prototypes']))
    print(name, histories, len(keys), 'pass unique full suffix key')
